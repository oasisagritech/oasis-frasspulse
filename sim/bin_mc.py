"""Virtual build of FrassPulse: a simulated frass or compost bin read by modelled sensors, run through
the kit's own summary (src/frasspulse/core.py).

    python sim/bin_mc.py                # 300 simulated 7-day bins per setting
    python sim/bin_mc.py --runs 1000

For each bin it compares the summary from the logger's readings with the summary of the true
temperature at the chosen probe depth and the true headspace ammonia, and checks how often the
field protocol's probe-versus-hand-thermometer comparison flags a good or a faulty probe.
Bin behaviour and sensor errors are assumptions (see sim/README.md); nothing here is measured.
"""
import argparse
import json
import sys
from dataclasses import asdict, dataclass
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "src"))
from frasspulse.core import summarise  # noqa: E402

STEP_MIN, DAYS = 10, 7                 # field protocol: every 10 minutes for at least 7 days
N = DAYS * 24 * 60 // STEP_MIN
BIN_DEPTH_CM = 40.0


@dataclass(frozen=True)
class Logger:
    depth_cm: float = 20.0             # where the probe is meant to sit
    depth_sd_cm: float = 0.0           # placement error each time the probe goes back in after turning
    temp_offset_u: float = 0.5         # DS18B20 datasheet bound (uniform ±), °C
    glitch_rate: float = 0.0           # share of reads that return the DS18B20 power-on value, 85 °C
    nh3_gain_range: tuple = (1.0, 1.0) # unit-to-unit and humidity error, multiplicative (log-uniform)
    nh3_drift_per_day: float = 0.0     # sensitivity lost per day
    nh3_sd_ppm: float = 0.5


SETTINGS = {
    "probe at mid-depth (20 cm), placed exactly": Logger(),
    "probe at mid-depth, reinserted after turning (±3 cm)": Logger(depth_sd_cm=3.0),
    "probe at 10 cm, reinserted after turning (±3 cm)": Logger(depth_cm=10.0, depth_sd_cm=3.0),
    "mid-depth, 1 read in 2000 returns 85 °C": Logger(depth_sd_cm=3.0, glitch_rate=1 / 2000),
    "electrochemical NH3 cell, ±10%, no drift": Logger(depth_sd_cm=3.0, nh3_gain_range=(0.9, 1.1)),
    "electrochemical NH3 cell, ±10%, -2%/day drift": Logger(depth_sd_cm=3.0, nh3_gain_range=(0.9, 1.1),
                                                          nh3_drift_per_day=0.02),
    "metal-oxide NH3 sensor, clean-air calibration, x0.6-x1.6": Logger(depth_sd_cm=3.0,
                                                                       nh3_gain_range=(0.6, 1.6)),
}


def profile(core_c, ambient_c, depth_cm):
    """Temperature at a depth: ambient at the surface and the floor, hottest at mid-depth."""
    return ambient_c + (core_c - ambient_c) * np.sin(np.pi * np.clip(depth_cm, 0, BIN_DEPTH_CM) / BIN_DEPTH_CM)


def bin_run(rng):
    """True mid-depth temperature, ambient, headspace ammonia and turning times for one bin-week."""
    t_h = np.arange(N) * STEP_MIN / 60.0
    ambient = rng.uniform(20, 32) + 4 * np.sin((t_h % 24 - 9) / 24 * 2 * np.pi)
    peak = rng.uniform(45, 70)                          # bins differ; some sit near the 60 °C line
    rise = 1 - np.exp(-t_h / rng.uniform(8, 30))        # heats up over the first day or so
    fade = 1 - 0.25 * t_h / (DAYS * 24) * rng.uniform(0, 1)
    turns = np.sort(rng.choice(np.arange(24, DAYS * 24 - 6), size=rng.integers(2, 4), replace=False))
    since = np.full(N, np.inf)
    for h in turns:
        since = np.where(t_h >= h, t_h - h, since)
    drop = rng.uniform(8, 15) * np.exp(-since / 8.0)    # turning cools the bin; it recovers in hours
    core = ambient + (peak - ambient) * rise * fade - drop + rng.normal(0, 0.3, N)
    nh3 = (rng.uniform(3, 20) * np.exp(0.08 * (core - 50)) * (1 + 2 * np.exp(-since / 2.0))
           + rng.normal(0, 0.3, N))
    return t_h, core, ambient, np.clip(nh3, 0, None), turns


def read(rng, lg: Logger, t_h, core, ambient, nh3, turns):
    # The probe comes out for turning and goes back in at a slightly different depth each time.
    segment = np.searchsorted(turns, t_h, side="right")
    depths = lg.depth_cm + rng.normal(0, lg.depth_sd_cm, len(turns) + 1)
    temp = profile(core, ambient, depths[segment]) + rng.uniform(-lg.temp_offset_u, lg.temp_offset_u)
    temp = np.round(temp / 0.0625) * 0.0625             # 12-bit resolution
    glitches = rng.random(N) < lg.glitch_rate
    temp[glitches] = 85.0
    lo, hi = np.log(lg.nh3_gain_range[0]), np.log(lg.nh3_gain_range[1])
    gain = np.exp(rng.uniform(lo, hi)) * (1 - lg.nh3_drift_per_day * t_h / 24)
    nh3_m = np.clip(nh3 * gain + rng.normal(0, lg.nh3_sd_ppm, N), 0, None)
    return temp, nh3_m


def summary(temp, nh3):
    return summarise([float(x) for x in temp], [float(x) for x in nh3])


def evaluate(lg: Logger, runs: int, seed: int) -> dict:
    """Error of each summary value (logger minus truth at the chosen depth), over many bin-weeks."""
    bin_rng, rng = np.random.default_rng(seed), np.random.default_rng(seed + 1)
    keys = ("share_above_hot_c", "share_above_nh3_high", "max_core_temp_c", "max_nh3_ppm")
    err = {k: [] for k in keys}
    for _ in range(runs):
        t_h, core_c, ambient, nh3, turns = bin_run(bin_rng)
        truth = summary(profile(core_c, ambient, lg.depth_cm), nh3)
        shown = summary(*read(rng, lg, t_h, core_c, ambient, nh3, turns))
        for k in keys:
            err[k].append(abs(shown[k] - truth[k]))
    out = {}
    for k, v in err.items():
        v = np.array(v) * (100 if k.startswith("share") else 1)  # shares in percentage points
        out[k] = {"mean_abs_error": float(v.mean()), "p90_abs_error": float(np.quantile(v, 0.9)),
                  "share_of_bins_off_by_5_or_more": float(np.mean(v >= 5))}
    return out


def calibration_check(tolerance_c, probe_bias_c, depth_cm=20.0, hand_offset_u=1.0, hand_depth_sd_cm=3.0,
                      runs=300, seed=7):
    """Field protocol step 5: twice a day a hand thermometer is read 'at the same depth' and the row
    is flagged when it differs from the probe by more than the tolerance. Returns the share of
    comparisons flagged. probe_bias_c = 0 is a good probe; 3 is a faulty one."""
    bin_rng, rng = np.random.default_rng(seed), np.random.default_rng(seed + 1)
    flagged = total = 0
    lg = Logger(depth_cm=depth_cm, depth_sd_cm=3.0)
    for _ in range(runs):
        t_h, core_c, ambient, nh3, turns = bin_run(bin_rng)
        probe, _ = read(rng, lg, t_h, core_c, ambient, nh3, turns)
        idx = np.searchsorted(t_h, [d * 24 + h for d in range(DAYS) for h in (8, 17)])
        hand = (profile(core_c[idx], ambient[idx], depth_cm + rng.normal(0, hand_depth_sd_cm, len(idx)))
                + rng.uniform(-hand_offset_u, hand_offset_u, len(idx)))
        flagged += int(np.sum(np.abs(probe[idx] + probe_bias_c - hand) > tolerance_c))
        total += len(idx)
    return flagged / total


TOLERANCES = (1.0, 2.0, 3.0, 4.0)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--runs", type=int, default=300)
    parser.add_argument("--seed", type=int, default=20261208)
    parser.add_argument("--output", type=Path, default=HERE / "results" / "bin_mc.json")
    args = parser.parse_args(argv)
    report = {"note": "Predicted from assumed bin behaviour and sensor errors; not measured.",
              "runs": args.runs, "seed": args.seed, "kit_defaults": {"hot_c": 60.0, "nh3_high_ppm": 25.0},
              "settings": {}, "calibration_check": {}}
    for name, lg in SETTINGS.items():
        r = evaluate(lg, args.runs, args.seed)
        report["settings"][name] = {"logger": asdict(lg), "errors": r}
        print(f"\n{name}")
        for k, v in r.items():
            print(f"  {k:22s} mean |err| {v['mean_abs_error']:6.2f}   p90 {v['p90_abs_error']:6.2f}   "
                  f"bins off by >=5 {v['share_of_bins_off_by_5_or_more']:5.0%}")
    print("\nprobe vs hand thermometer, share of twice-daily checks flagged")
    for depth in (20.0, 10.0):
        for tol in TOLERANCES:
            good = calibration_check(tol, 0.0, depth, runs=args.runs // 3 or 1, seed=args.seed)
            bad = calibration_check(tol, 3.0, depth, runs=args.runs // 3 or 1, seed=args.seed)
            report["calibration_check"][f"{depth:.0f} cm, tolerance {tol:.0f} C"] = {
                "good_probe_flagged": good, "probe_3C_off_flagged": bad}
            print(f"  depth {depth:4.0f} cm  tolerance {tol:3.0f} °C   good probe {good:5.0%}   3 °C-off probe {bad:5.0%}")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"\nwrote {args.output}")
    return report


if __name__ == "__main__":
    main()

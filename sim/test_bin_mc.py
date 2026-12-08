"""Checks on the FrassPulse bin simulation."""
import inspect
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bin_mc  # noqa: E402
from frasspulse.core import summarise  # noqa: E402

S = bin_mc.SETTINGS
RUNS = 60


def run(name):
    return bin_mc.evaluate(S[name], RUNS, 5)


def test_exact_placement_keeps_the_summary_close():
    r = run("probe at mid-depth (20 cm), placed exactly")
    assert r["share_above_hot_c"]["mean_abs_error"] < 1.5
    assert r["max_core_temp_c"]["p90_abs_error"] < 1.0


def test_reinserting_the_probe_after_turning_adds_error():
    exact = run("probe at mid-depth (20 cm), placed exactly")
    moved = run("probe at mid-depth, reinserted after turning (±3 cm)")
    assert moved["share_above_hot_c"]["mean_abs_error"] > 1.5 * exact["share_above_hot_c"]["mean_abs_error"]


def test_85c_power_on_reads_no_longer_reach_the_summary():
    s = summarise([55.0, 56.0, 85.0, 57.0], [5, 5, 5, 5])
    assert s["max_core_temp_c"] == 57.0 and s["share_above_hot_c"] == 0.0
    glitchy = run("mid-depth, 1 read in 2000 returns 85 °C")
    assert glitchy["max_core_temp_c"]["share_of_bins_off_by_5_or_more"] < 0.02


def test_metal_oxide_ammonia_sensor_is_much_worse_than_an_electrochemical_cell():
    ec = run("electrochemical NH3 cell, ±10%, no drift")
    mos = run("metal-oxide NH3 sensor, clean-air calibration, x0.6-x1.6")
    assert mos["share_above_nh3_high"]["mean_abs_error"] > 2 * ec["share_above_nh3_high"]["mean_abs_error"]


def test_hand_thermometer_check_separates_good_and_faulty_probes_only_at_mid_depth():
    good = bin_mc.calibration_check(2.0, 0.0, 20.0, runs=20)
    bad = bin_mc.calibration_check(2.0, 3.0, 20.0, runs=20)
    assert good < 0.25 and bad > 0.6
    good10 = bin_mc.calibration_check(2.0, 0.0, 10.0, runs=20)
    bad10 = bin_mc.calibration_check(2.0, 3.0, 10.0, runs=20)
    assert good10 > 0.5 and bad10 - good10 < 0.15


def test_uses_the_kits_own_defaults():
    params = inspect.signature(summarise).parameters
    assert (params["hot_c"].default, params["nh3_high_ppm"].default) == (60.0, 25.0)

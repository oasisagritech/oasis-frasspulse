# FrassPulse virtual build

FrassPulse has no device code yet, so the virtual build tests the part that exists: the summary in
`src/frasspulse/core.py` and the field protocol. A simulated 40 cm bin heats up over the first day,
is turned two or three times a week (each turn cools it by 8–15 °C for a few hours and lets off
ammonia), and has its hottest layer at mid-depth. A modelled logger reads it every 10 minutes for 7
days. Its readings go through the kit's own `summarise`, and the result is compared with the summary
of the true temperature at the chosen probe depth and the true headspace ammonia. Bins differ in
peak temperature (45–70 °C) and ammonia, so the kit's 60 °C and 25 ppm placeholders are often near
the line.

Nothing here is measured. It shows where the design is weak before parts are bought.

    python -m pytest -q          # includes sim/test_bin_mc.py
    python sim/bin_mc.py         # 300 bin-weeks per setting, a few seconds

## What it found (2026-12-08)

Error of each summary value, 300 simulated bin-weeks ("share" values in percentage points):

| Setting | Share above 60 °C: mean / p90 error | Max temperature: share of bins ≥5 °C off | Share above 25 ppm: mean / p90 error |
| --- | --- | --- | --- |
| Probe at mid-depth, placed exactly | 0.6 / 2.1 | 0% | 0.1 / 0.5 (perfect NH₃ sensor) |
| Mid-depth, probe reinserted after each turning (±3 cm) | 2.8 / 7.5 | 0% | — |
| Same, and 1 read in 2,000 returns 85 °C | 2.8 / 7.5 | 0% (was **39%** before the fix below) | — |
| Electrochemical NH₃ cell, ±10% | — | — | 1.5 / 4.3 |
| Electrochemical NH₃ cell, ±10%, losing 2%/day | — | — | 3.0 / 11.5 |
| Metal-oxide NH₃ sensor calibrated in clean air (×0.6–×1.6 in bin air) | — | — | **6.9 / 26.8** |

Field protocol step 5 (probe versus hand thermometer twice a day), share of checks flagged:

| Probe depth | Tolerance | Good probe flagged | Probe 3 °C off flagged |
| --- | --- | --- | --- |
| 20 cm (mid-depth) | 1 °C | 41% | 94% |
| 20 cm | 2 °C | 15% | 79% |
| 20 cm | 3 °C | 7% | 47% |
| 10 cm | 2 °C | **72%** | **75%** |

1. **Put the probe at mid-depth.** The temperature changes least with depth there, so a few
   centimetres of placement error matter little. At 10 cm the same ±3 cm error moves the maximum by
   5 °C or more in 18% of bins, and the hand-thermometer check cannot tell a good probe from a faulty
   one (72% versus 75% flagged): the two thermometers disagree because they sit at slightly
   different depths. The probe holder should set the depth with a stop, so it goes back to the same
   depth after turning.
2. **Set the protocol's tolerance at about 2 °C**, with the hand thermometer pushed in next to the
   probe to the same mark. That flags a good probe 15% of the time and a probe 3 °C off 79% of the
   time. A 1 °C tolerance flags a good probe on 41% of checks.
3. **Drop the DS18B20's 85 °C power-on value before summarising.** The sensor returns exactly
   85.0 °C when it resets mid-reading (a brown-out or a long, noisy cable). One such read becomes the
   bin's "maximum" and counts as hot. At an assumed 1 read in 2,000, 39% of bin-weeks reported a
   maximum 5 °C or more too high. **Fixed:** `summarise` now leaves 85.0 °C reads out of the
   temperature values and reports how many it dropped (`power_on_reads_dropped`); with the fix,
   no bin-week was 5 °C off. The field protocol now also sets mid-depth with the holder's stop
   and a 2 °C tolerance (findings 1 and 2).
4. **Choose an electrochemical ammonia cell, not a metal-oxide (MQ-type) sensor.** Metal-oxide
   sensors calibrated in clean air respond differently in warm, near-saturated bin air; with an
   assumed ×0.6 to ×1.6 error, the share of time above 25 ppm was off by 27 points or more in one
   bin in ten. An electrochemical cell at ±10% kept that to about 4 points, but a cell losing
   2%/day roughly tripled the error within a week: check it against a reference (a gas tube or a
   calibration gas) at the start and end of each run.

## Assumptions

| Item | Value | Basis |
| --- | --- | --- |
| Bin | 40 cm deep; temperature highest at mid-depth, ambient at the surface and floor (half-sine profile); peak 45–70 °C | assumed |
| Turning | 2–3 times a week; cools the bin by 8–15 °C, recovering with an 8 h time constant | assumed |
| Ammonia | 3–20 ppm at 50 °C, ×2.2 per 10 °C, tripled just after turning, fading over 2 h | assumed |
| Temperature probe | DS18B20, ±0.5 °C (uniform), 0.0625 °C steps | datasheet |
| Placement | ±3 cm (SD) each time the probe goes back in after turning | assumed |
| 85 °C read | 1 in 2,000 reads | assumed; the value itself is the DS18B20 power-on register |
| Hand thermometer | ±1 °C (uniform), read at the same nominal depth ±3 cm | assumed |
| NH₃ sensors | electrochemical ±10%; metal-oxide ×0.6–×1.6 in bin air | assumed; neither type is chosen yet |

The 60 °C and 25 ppm limits are the kit's own placeholders in `core.py`.

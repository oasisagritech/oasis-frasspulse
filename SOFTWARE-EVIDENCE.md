# FrassPulse · software checks

15 December 2026 · Stage: Concept (TRL 2). These are software checks on synthetic data, not a hardware or field result.

**Tested function** — Bin summary and CSV export. All inputs are synthetic.

## Result

10 automated tests passed. A synthetic 85 °C power-on value was flagged and excluded from the running maximum. The final peak was 62 °C. The existing model also ran 50 repeats per setting with seed 20261215.

## Repeat the run

Run from this project directory using Python 3.13 and pytest. Use NumPy for sensor models and signal simulations, Pillow for AquaGreen, Node.js for browser parity and Drumline, and a C++17 compiler for firmware replay. The combined package includes the tested versions.

```
python -m pytest -q
python sim/replay_export.py synthetic-export.csv
python sim/bin_mc.py --runs 50 --seed 20261215 --output model.json
```

## Evidence still needed

Check sensor resets, placement, ammonia drift and humidity response.

Base revision before this release: [8311c688ec](https://github.com/oasisagritech/oasis-frasspulse/commit/8311c688ecf6dcf6775863d37d9e9cf3f1307b8c). See [test log](software-evidence/run.txt).

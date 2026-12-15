"""Repeatable synthetic measurements through the existing calculation and CSV writer."""
import csv
from datetime import datetime, timedelta, timezone
import math
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from frasspulse import core, export


def readings():
    temps = [38, 51, 85, 62, 56]
    gas = [2, 7, 12, 26, 9]
    for i, (temp, nh3) in enumerate(zip(temps, gas)):
        summary = core.summarise(temps[:i+1], gas[:i+1])
        yield {"core_temp_c": temp, "nh3_ppm": nh3,
               "quality_flag": "CALIBRATION_CHECK" if temp == 85 else "OK",
               "running_max_c": summary["max_core_temp_c"],
               "resets": summary["power_on_reads_dropped"]}


def verify(rows):
    assert rows[2]["quality_flag"] == "CALIBRATION_CHECK"
    assert rows[2]["running_max_c"] == "51"
    assert rows[-1]["resets"] == "1" and rows[-1]["running_max_c"] == "62"


def replay(path):
    start = datetime(2026, 1, 1, tzinfo=timezone.utc)
    citation = (ROOT / "CITATION.cff").read_text(encoding="utf8")
    doi = re.search(r"^doi: (10\.5281/zenodo\.\d+)", citation, re.M)[1]
    version = re.search(r"^version: ([\d.]+)", citation, re.M)[1]
    rows = []
    for i, metrics in enumerate(readings()):
        stamp = start + timedelta(minutes=i*10)
        rows.append({"site_id":"SIM", "entity_id":"SIM01", "batch_id":"SIM01",
                     "kit_slug":"frasspulse", "kit_version":version, "kit_doi":doi,
                     "operator_id":"REPLAY", "quality_flag":"OK", "data_origin":"SYNTHETIC",
                     "timestamp_utc":stamp.strftime("%Y-%m-%dT%H:%M:%SZ"), **metrics})
    columns = [key for key in rows[0] if key not in export.ENVELOPE]
    export.write_export(path, rows, columns)
    with path.open(encoding="utf8", newline="") as stream:
        saved = list(csv.DictReader(stream))
    assert len(saved) == len(rows)
    assert all(row["data_origin"] == "SYNTHETIC" for row in saved)
    assert len({row["timestamp_utc"] for row in saved}) == len(saved)
    verify(saved)
    print(len(saved), "synthetic rows checked after export")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run Python with assertions enabled")
    replay(Path(sys.argv[1]))

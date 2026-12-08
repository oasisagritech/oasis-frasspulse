import pytest
from frasspulse.core import summarise


def test_summary():
    s = summarise([40, 50, 70, 80], [5, 10, 30, 40], hot_c=60, nh3_high_ppm=25)
    assert s["n"] == 4 and s["max_core_temp_c"] == 80
    assert s["share_above_hot_c"] == 0.5 and s["share_above_nh3_high"] == 0.5


def test_bad_input():
    with pytest.raises(ValueError):
        summarise([1, 2], [1])


def test_ds18b20_power_on_reads_are_dropped():
    s = summarise([55.0, 56.0, 85.0, 57.0], [5, 30, 5, 5])
    assert s["power_on_reads_dropped"] == 1 and s["max_core_temp_c"] == 57.0
    assert s["share_above_hot_c"] == 0 and s["share_above_nh3_high"] == 0.25   # NH3 read kept
    assert summarise([85.0, 50.0], [1, 1], drop_power_on=False)["max_core_temp_c"] == 85.0
    with pytest.raises(ValueError):
        summarise([85.0], [1])

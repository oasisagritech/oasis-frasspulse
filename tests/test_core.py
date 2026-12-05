import pytest
from frasspulse.core import summarise


def test_summary():
    s = summarise([40, 50, 70, 80], [5, 10, 30, 40], hot_c=60, nh3_high_ppm=25)
    assert s["n"] == 4 and s["max_core_temp_c"] == 80
    assert s["share_above_hot_c"] == 0.5 and s["share_above_nh3_high"] == 0.5


def test_bad_input():
    with pytest.raises(ValueError):
        summarise([1, 2], [1])

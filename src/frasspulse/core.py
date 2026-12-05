"""Bin summaries. Thresholds are placeholders: set them from your own bins."""
from statistics import mean


def summarise(core_temp_c, nh3_ppm, hot_c=60.0, nh3_high_ppm=25.0):
    """Return simple counts for one batch of readings (lists of equal length)."""
    if len(core_temp_c) != len(nh3_ppm) or not core_temp_c:
        raise ValueError("need two non-empty lists of equal length")
    return {
        "n": len(core_temp_c),
        "mean_core_temp_c": mean(core_temp_c),
        "max_core_temp_c": max(core_temp_c),
        "share_above_hot_c": sum(t > hot_c for t in core_temp_c) / len(core_temp_c),
        "max_nh3_ppm": max(nh3_ppm),
        "share_above_nh3_high": sum(x > nh3_high_ppm for x in nh3_ppm) / len(nh3_ppm),
    }

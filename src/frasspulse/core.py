"""Bin summaries. Thresholds are placeholders: set them from your own bins."""
from statistics import mean

# A DS18B20 that resets mid-reading (a brown-out, or a long or noisy cable) returns its power-on
# register, exactly 85.0 °C. A compost bin does not reach 85 °C, so such reads are dropped: one of
# them would otherwise become the bin's maximum and count as hot (sim/README.md, finding 3).
DS18B20_POWER_ON_C = 85.0


def summarise(core_temp_c, nh3_ppm, hot_c=60.0, nh3_high_ppm=25.0, drop_power_on=True):
    """Return simple counts for one batch of readings (lists of equal length).

    Temperature reads of exactly 85.0 °C are left out of the temperature values (their ammonia
    reads are kept) and counted in `power_on_reads_dropped`."""
    if len(core_temp_c) != len(nh3_ppm) or not core_temp_c:
        raise ValueError("need two non-empty lists of equal length")
    temps = [t for t in core_temp_c if not (drop_power_on and t == DS18B20_POWER_ON_C)]
    if not temps:
        raise ValueError("every temperature read is the DS18B20 power-on value (85.0 °C)")
    return {
        "n": len(core_temp_c),
        "power_on_reads_dropped": len(core_temp_c) - len(temps),
        "mean_core_temp_c": mean(temps),
        "max_core_temp_c": max(temps),
        "share_above_hot_c": sum(t > hot_c for t in temps) / len(temps),
        "max_nh3_ppm": max(nh3_ppm),
        "share_above_nh3_high": sum(x > nh3_high_ppm for x in nh3_ppm) / len(nh3_ppm),
    }

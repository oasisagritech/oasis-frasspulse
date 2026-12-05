# Wiring (draft, not yet built)
- Temperature probe -> 1-wire GPIO on the Pi, with the pull-up resistor the probe's datasheet asks for.
- Ammonia sensor -> the interface its datasheet specifies (analog sensors need an ADC board).
- RTC -> I2C.
Mount the electronics outside the bin; only the probe stem goes into the material. Check the sensor and every cable for corrosion resistance before leaving them in a bin.

# Wiring (draft, not yet built)
- Temperature probe -> 1-wire GPIO on the Pi, with the pull-up resistor the probe's datasheet asks for.
- Ammonia sensor (DFRobot SEN0469) -> I2C on the Pi, powered from 3.3 V; leave its analog output unconnected.
- RTC -> I2C.
Mount the electronics outside the bin; only the probe stem goes into the material. Check the sensor and every cable for corrosion resistance before leaving them in a bin.

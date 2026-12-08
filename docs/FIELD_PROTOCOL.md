# Field protocol (first test)
Goal: see whether the logger records sensible, steady readings in one real bin. It does not test any claim about larvae or product quality.
1. Put the probe at mid-depth (20 cm in a 40 cm bin), set by the holder's stop so it goes back to the same depth after every turning; write the depth down.
2. Log every 10 minutes for at least 7 days.
3. Twice a day, push a separate hand thermometer in next to the probe to the same mark and write both values on the sheet.
4. Note feeding, turning and watering events with the time.
5. Flag rows `CALIBRATION_CHECK` when the probe and hand thermometer differ by more than 2 °C. In the simulated bin that flagged a good probe on about 15% of checks and a probe 3 °C off on about 79%; a 1 °C tolerance flagged a good probe on 41%.
Report the probe versus hand-thermometer differences before reporting anything else. Reads of exactly 85.0 °C are the sensor's power-on value, not the bin: the summary drops them and reports how many it dropped.

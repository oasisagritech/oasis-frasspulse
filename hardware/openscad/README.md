# FrassPulse: 3D-printable parts

Holder that sets the temperature probe depth, and a hood for the ammonia sensor.

**Status:** CAD available: drafted in OpenSCAD and rendered to STL. Not sliced, printed or fit-checked.

Source: `probe_holder.scad` (OpenSCAD 2021.01 or later). Board and sensor sizes are nominal: measure yours and edit the source before printing.

| File | Size X × Y × Z (mm) | Solid volume, before (cm³) | Revision 3 (cm³) | Saved |
|---|---|---|---|---|
| `stl/probe_holder.stl` | 40 × 40 × 24 | 6.5 | 5.4 | see note |
| `stl/sensor_hood.stl` | 70.7 × 41.8 × 35 | n/a | 20.5 | see note |

**Revision 3 (2026-12-18):** the flange is a 2.4 mm closed web (was 4 mm) stiffened by four rounded gussets and a fillet that blend into the tube; chamfered bed edge, softened flange edge and tube top. The probe bore, flange diameter and overall height (which sets the probe depth) are unchanged. Volumes are solid volumes; actual filament depends on infill. Checks: `parts_check.json` with the Oasis parts checker (`tools/parts_check/parts_check.py` in the oasisagritech-site repo).

## Printing

- Stage 1, bench and demo: PLA+, indoors only. It softens at about 55–60 °C: never outdoors or in a barn, and never left in a parked vehicle or closed trunk in a warm climate.
- Stage 2, field trial, once the geometry is settled: ASA for sun and barns, or PETG for shade. Set `material_profile` to `ASA_FIELD` or `PETG_FIELD` and export again; the STL files are `PLA_BENCH`.
- Guide: https://oasisagritech.org/designs/print-guide/

3D view: https://oasisagritech.org/designs/frasspulse/

Licence: CERN-OHL-P-2.0 (hardware).

**Added 2026-12-22 (CAD only, not printed):** `sensor_hood.stl`, a vented hood for the DFRobot SEN0469 ammonia sensor, screwed over a 30 mm hole in the bin lid, sensor facing down. The sensor reads 0 to 100 ppm and is rated for 15 to 90% humidity without condensation: a hot wet bin can exceed both, so treat readings at the limit as over range and check the board for moisture.

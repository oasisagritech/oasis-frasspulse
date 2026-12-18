# FrassPulse: 3D-printable parts

Holder that sets the temperature probe depth and keeps the gas sensor above the frass.

**Status:** CAD available: drafted in OpenSCAD and rendered to STL. Not sliced, printed or fit-checked.

Source: `probe_holder.scad` (OpenSCAD 2021.01 or later). Board and sensor sizes are nominal: measure yours and edit the source before printing.

| File | Size X × Y × Z (mm) | Solid volume, before (cm³) | Revision 3 (cm³) | Saved |
|---|---|---|---|---|
| `stl/probe_holder.stl` | 40 × 40 × 24 | 6.5 | 5.4 | 17% |

**Revision 3 (2026-12-18):** the flange is a 2.4 mm closed web (was 4 mm) stiffened by four rounded gussets and a fillet that blend into the tube; chamfered bed edge, softened flange edge and tube top. The probe bore, flange diameter and overall height (which sets the probe depth) are unchanged. Volumes are solid volumes; actual filament depends on infill. Checks: `parts_check.json` with the Oasis parts checker (`tools/parts_check/parts_check.py` in the oasisagritech-site repo).

3D view: https://oasisagritech.org/designs/frasspulse/

Licence: CERN-OHL-P-2.0 (hardware).

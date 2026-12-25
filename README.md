# FrassPulse

**Concept (TRL 2)** · Bin summary and CSV export: software checked on synthetic data only ([checks and limits](SOFTWARE-EVIDENCE.md)). No physical build, real data or field trial yet.

FrassPulse logs the temperature inside a bin of black soldier fly frass (or compost) and the ammonia in the air above it, so a farmer can see when a bin is running hot or giving off a lot of ammonia.

**Stage: concept. No physical build, no real data, no field trial yet.** All numbers in the tests are made up to check the arithmetic. Only the ammonia sensor has a price so far (DigiKey search listing on 2026-12-22); the other part prices are blank because they have not been checked. The OpenSCAD file has not been rendered, sliced or printed.

## Contents
- `src/frasspulse/core.py` - the calculation
- `src/frasspulse/export.py` - writes the shared Oasis export format (checked by [oasis-discovery](https://github.com/oasisagritech/oasis-discovery))
- `bom/parts_list.csv` - parts; only the ammonia sensor has a price so far
- `hardware/openscad/probe_holder.scad` - editable mount, CAD drafted only
- `hardware/wiring.md` - how the parts connect
- `docs/FIELD_PROTOCOL.md` - how to run a first honest test
- `tests/` - `pytest -q`
- `sim/` - virtual build: a simulated bin run through the summary, with findings (`sim/README.md`)

## Known limits
- Alert thresholds in `core.py` are placeholders to be set from your own bins, not published limits.
- The ammonia sensor chosen for the study kit is the DFRobot SEN0469 (electrochemical, 0 to 100 ppm). It has not been tested in a bin; electrochemical sensors drift and need checking against a reference.
- Nothing here says what temperature or ammonia level is good for the larvae or the product.

Author: Hicham Haddad (ORCID 0009-0006-3958-1190), Oasis Agritech. Works offline; no cloud service.

## Cite
Haddad H. (2026). FrassPulse v0.2.0 [Software]. Oasis Agritech. https://doi.org/10.5281/zenodo.24876737

## License

- Software: MIT, see [LICENSE](LICENSE).
- Hardware design (the CAD in [hardware/](hardware/) and the parts list in [bom/](bom/)): CERN Open Hardware Licence Version 2, Permissive (CERN-OHL-P-2.0), see [LICENSE-HARDWARE.txt](LICENSE-HARDWARE.txt).
- Documentation (this README and the other written guides, protocols and data sheets): Creative Commons Attribution 4.0 (CC BY 4.0), see [LICENSE-DOCS.txt](LICENSE-DOCS.txt).

## 3D-printable parts

OpenSCAD source and STL files are in [`hardware/openscad/`](hardware/openscad/). [Turn them in 3D](https://oasisagritech.org/designs/frasspulse/). CAD only: not yet sliced, printed or fit-checked.

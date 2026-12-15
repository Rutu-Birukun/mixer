# Mixer

Mixer is a standalone, battery-powered dual-deck digital turntable and music mixer
with independent stereo master and headphone cue outputs. This repository is the
authoritative development workspace for V1, V2, and V3.

## Status

The project is in **requirements and feasibility stage**. No component selection,
mechanical dimension, firmware build, or test result is presented as physically
validated unless it has an entry in the testing register.

## Repository layout

- `docs/requirements/` - governing requirements and traceability
- `docs/architecture/` - processing, audio, storage, and interface decisions
- `docs/mechanical/` - platter, enclosure, and assembly decisions
- `docs/electronics/` - schematics and component compatibility
- `docs/power/` - battery and power-distribution design
- `docs/firmware/` - embedded software architecture and build documentation
- `docs/testing/` - acceptance tests and validation records
- `docs/business/` - market and manufacturing analysis
- `bom/` - versioned bills of materials
- `schematics/` - electrical schematics
- `wiring/` - wiring diagrams and pin tables
- `cad/` - mechanical CAD and drawings
- `datasheets/` - primary manufacturer documents
- `firmware/` - compiled and source firmware where applicable
- `src/` - host-independent source code
- `test/` - automated and bench-test tooling
- `render/` - approved product visualizations
- `build-instructions/` - assembly and calibration procedures
- `archive/` - superseded revisions

Start with `docs/requirements/MASTER_REQUIREMENTS.md`, then review
`docs/electronics/COMPONENT_COMPATIBILITY.md` for the current unverified V1
candidate matrix and architecture gates.

# Project Status

**Current phase:** V1 audio-path verification planning
**Revision:** 0.6
**Date:** 2026-12-15

## Completed

- Repository structure created
- Governing requirements baseline recorded
- Candidate V1 processing architecture recorded
- Candidate dual-bus audio routing recorded
- Initial requirements traceability registered
- Preliminary component compatibility matrix drafted; candidates remain unverified
- Independent master/cue bench test procedure defined
- User-supplied UMC404HD guide screenshots confirm four playback line outputs
- Ideal digital master/cue routing model and unit tests added
- Six software routing unit tests pass; physical audio path remains untested
- Four-channel identification WAV generator and tests added for a future ALSA check

## Not yet completed

- Manufacturer datasheet review and component dimensional verification
- UMC404HD Linux/ALSA channel mapping is not confirmed; audio hardware tests not run
- Digital routing tests do not represent analog hardware performance
- Four-channel output mapping has not been tested on an actual interface
- CAD and enclosure layout
- Exact BOM and sourcing
- Complete firmware
- Schematics and wiring
- Manufacturing build instructions
- Physical, bench, or software test results

## Current next action

Verify UMC404HD four-channel playback under Linux/ALSA before purchase or test-rig
acceptance. Then execute `docs/testing/V1_AUDIO_ROUTING_BENCH_TEST.md`; no audio
hardware is available in the current development environment.

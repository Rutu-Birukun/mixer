# Project Status

**Current phase:** V1 audio-path verification planning
**Revision:** 0.7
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
- Floating-cartridge platter/click mechanism and V1 test gates documented

## Not yet completed

- Manufacturer datasheet review and component dimensional verification
- UMC404HD Linux/ALSA channel mapping is not confirmed; audio hardware tests not run
- Digital routing tests do not represent analog hardware performance
- Four-channel output mapping has not been tested on an actual interface
- Platter mechanism has not been built or physically tested
- CAD and enclosure layout
- Exact BOM and sourcing
- Complete firmware
- Schematics and wiring
- Manufacturing build instructions
- Physical, bench, or software test results

## Current next action

Advance the platter fixture by screening motor, bearing, and encoder candidates
against the mechanical test gates. The UMC404HD Linux/ALSA check remains pending
until an interface and Linux host are available.

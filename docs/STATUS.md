# Project Status

**Current phase:** V1 audio-path verification planning
**Revision:** 1.0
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
- Nine software tests pass (six routing, three stimulus); physical audio path remains untested
- Four-channel identification WAV generator and tests added for a future ALSA check
- Floating-cartridge platter/click mechanism and V1 test gates documented
- Conditional separate deck-select button fallback recorded with user authorization
- Parametric platter inertia and preliminary motor torque screen calculated
- Motor-drive trade study completed; low-speed direct-drive BLDC is the leading test path
- GM3506 and Maxon A-max candidate evidence captured from user screenshots
- DCX 10 S and 60-90 mm frameless brushless candidate evidence captured
- GM3506 promoted to leading compact fixture candidate; still untested

## Not yet completed

- Manufacturer datasheet review and component dimensional verification
- UMC404HD Linux/ALSA channel mapping is not confirmed; audio hardware tests not run
- Digital routing tests do not represent analog hardware performance
- Four-channel output mapping has not been tested on an actual interface
- Platter mechanism has not been built or physically tested
- Platter mass, drag torque, motor torque, and thermal behavior remain unmeasured
- No exact motor/driver datasheet or part has been verified
- GM3506 torque interpretation is ambiguous; Maxon exact orderable model is unresolved
- Separate select button remains an unselected fallback; no layout change made
- CAD and enclosure layout
- Exact BOM and sourcing
- Complete firmware
- Schematics and wiring
- Manufacturing build instructions
- Physical, bench, or software test results

## Current next action

Obtain manufacturer datasheets for low-speed direct-drive BLDC candidates and
compare torque/current/dimensions against the inertia screen and fixture gates. The
UMC404HD Linux/ALSA check remains pending until an interface and Linux host are
available.

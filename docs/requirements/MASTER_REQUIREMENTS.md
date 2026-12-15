# Mixer Master Requirements

**Revision:** 0.2
**Status:** Proposed baseline
**Approval state:** Governing prompt accepted; engineering decisions pending

## 1. Purpose

Mixer shall be a self-contained, portable dual-deck digital music player and mixer.
No computer, phone, network connection, or external application is required during
normal operation.

## 2. Locked product controls

The baseline top panel shall contain:

| Area | Required controls |
|---|---|
| Left deck | Motorized platter with integrated push-to-click; vertical pitch slider; monochrome display |
| Center mixer | Left 3-band EQ (high/mid/low), right 3-band EQ (high/mid/low), master volume knob, horizontal crossfader |
| Right deck | Motorized platter with integrated push-to-click; vertical pitch slider; monochrome display |

No dedicated cue button, headphone-volume knob, play/pause button, pad, or touchscreen
is approved for the baseline. Cue and headphone volume shall initially be implemented
through the platter/display interface.

The integrated platter press remains the baseline selection mechanism. The user has
authorized evaluating one independent select button per deck as a conditional
substitute only if mechanical or usability testing shows the platter press cannot
meet the acceptance criteria. The substitute must replace the platter press function,
not duplicate it; do not add buttons now. Any proposed placement and resulting control
layout revision must be documented before implementation. This allowance does not
authorize a cue button, play/pause button, or headphone-volume control.

## 3. Mandatory functional requirements

| ID | Requirement |
|---|---|
| FR-001 | Store and access a local music library without external playback infrastructure |
| FR-002 | Independently browse, load, play, pause, seek, and scratch both decks |
| FR-003 | Decode MP3; WAV/FLAC may be added without reducing MP3 reliability |
| FR-004 | Support forward and reverse playback and variable speed |
| FR-005 | Provide physical continuous platter rotation while played |
| FR-006 | Independently sense platter angle and angular velocity |
| FR-007 | Convert platter manipulation to low-latency audio control |
| FR-008 | Provide independent three-band EQ per deck |
| FR-009 | Route the crossfader and master volume only to the public master bus |
| FR-010 | Provide simultaneous independent stereo master and headphone cue outputs |
| FR-011 | Cue either deck independently while preserving the public mix |
| FR-012 | Allow independent headphone volume through the existing UI |
| FR-013 | Prevent cue selection, cue volume, or headphone connection from altering the master mix |
| FR-014 | Run on battery and recharge through USB-C where technically feasible |
| FR-015 | Support music transfer using standard removable storage or USB mass storage |
| FR-016 | Provide one deliberate deck-selection action per deck; use the integrated platter press by default, with a separate select button only as an evidence-backed substitute |

## 4. Interface and safety requirements

| ID | Requirement |
|---|---|
| SAF-001 | Boot and track loading shall mute or ramp outputs to avoid pops |
| SAF-002 | Startup headphone level shall be limited to a safe configurable value |
| SAF-003 | Motor stalls, sudden reversals, and rapid acceleration shall be fault bounded |
| SAF-004 | Loading on an on-air deck shall require an explicit confirmation |
| SAF-005 | A cued deck shall never enter the master bus solely due to cue selection |
| SAF-006 | Display/menu rotation shall not seek or scratch a playing deck unless playback manipulation mode is active |
| SAF-007 | Low battery shall limit or shut down motor/audio safely |
| SAF-008 | Ordinary scratching shall not trigger deck selection; selection actuation shall not disturb platter sensing or damage the drive assembly |

## 5. Target measurable acceptance limits

These are proposal targets, not verified results:

- Platter control audio latency: less than 12 ms end-to-end target
- Cue/master crosstalk: less than -80 dB at 1 kHz target
- Audio dropout-free 10-minute scratch test target
- Master and cue simultaneous output: physically independently addressable
- Pitch slider range: ±16% nominal candidate
- Audio format: 44.1 kHz/16-bit minimum internal processing
- Cue startup level: initially -20 dBFS equivalent or lower

## 6. Verification states

Every requirement shall use one of:

- **UNT** - untested
- **SIM** - simulated
- **BEN** - bench-tested
- **PV** - physically validated
- **FAIL** - failed
- **AWAIT** - awaiting further development

# Motorized Clickable Platter — V1 Feasibility

**Revision:** 0.1
**Status:** Concept and test gates; not dimensioned or validated
**Scope:** Preserve the locked platter count and top-panel layout while addressing
rotation, angular sensing, manual manipulation, and integrated push selection

## 1. Requirements that constrain the mechanism

- Two independent platters; 76.2 mm preferred diameter, 88.9 mm maximum.
- Continuous rotation during normal playback, with independent speed control.
- Angular position, direction, and velocity must be sensed for scratch control.
- The platter assembly must tolerate deliberate vertical selection pressure.
- The press load must not damage or misalign the motor, shaft, bearing, or sensor.
- Ordinary scratching must not trigger the selection switch.
- The menu interface must not turn ordinary playback manipulation into a seek.
- Provide one selection action per deck. The baseline is the integrated platter
  press; a separate button is an explicitly authorized conditional substitute.

No enclosure dimensions, motor part, sensor part, press force, or axial travel is
approved by this concept.

## 2. V1 mechanism hypothesis: floating platter cartridge

Evaluate a vertically guided cartridge carrying the platter's rotary support,
drive, and angle sensor as one aligned assembly:

```text
Rotating platter / record surface
    -> independent platter hub and load-bearing rotary support
    -> motor torque coupling
    -> encoder target fixed to platter hub
    -> encoder sensor mounted on the same cartridge

Cartridge
    -> three-point vertical guide / return springs
    -> hard travel stops that bypass the switch
    -> normally-open click switch fixed to the chassis
```

Pressing the platter moves the cartridge through a short, controlled axial stroke.
The sensor and its target move together, so their relative alignment should remain
constant. The switch is actuated by cartridge travel, while a hard stop routes excess
press force into the chassis rather than the switch or motor shaft.

The platter hub requires a separate load path for axial press force; the motor shaft
must not be the structural press stop. A motor mounted on the moving cartridge
requires flexible wiring and creates a moving mass. Both are explicit test risks.

This is a mechanical hypothesis only. It does not assert that a particular motor,
encoder, bearing, or switch can fit the target enclosure.

## 3. Conditional fallback: independent select button

The user has authorized evaluating a separate select button **only if necessary**.
It is a substitute for the platter's press-to-click function, not an additional
button alongside it. The platter continues to rotate for audio manipulation and
rotary menu navigation; the button provides the selection action.

Consider this fallback only if the integrated mechanism still causes sensor
misalignment/dropout, motor or bearing loading, or false selections after reasonable
mechanical tuning, or if user testing finds the press action too unreliable. Record
the failed test and rationale first. The exact button location and revised top-panel
drawing remain subject to a documented layout review. No cue, play/pause, or
headphone-volume control is authorized by this exception.

## 4. Drive concepts to compare

| Drive concept | Potential advantage | Main risk | V1 disposition |
|---|---|---|---|
| Direct drive / direct torque coupling | Low transmission backlash and immediate response to manual platter motion | Motor cogging, stall current, vibration, and bearing load may compromise feel or audio | Build/test candidate |
| Belt or compliant friction coupling | Can reduce motor vibration and cogging at the platter | Belt wind-up, slip, delayed reverse response, and speed recovery after scratching | Compare in a simple fixture |
| Geared drive | Positive torque transfer and compact motor choices | Backlash, gear noise, and rough manual reversal are poor fits for scratching | Do not prioritize for V1 |

Select based on measured scratch feel, recovery, noise, and safe stall behavior—not
motor price or nominal RPM alone.

## 5. Sensor and menu-state implications

- Prefer a sensor arrangement whose measured angle is not materially changed by the
  platter's click stroke. A sensor and target mounted on the same floating cartridge
  is one candidate arrangement.
- Characterize total angle error, sample/update latency, and direction detection at
  both normal playback speed and abrupt manual reversal.
- In playback state, platter rotation manipulates audio; it must not navigate menus.
- Entering browse/menu state must explicitly inhibit scratch/seek interpretation.
- In menu state, the motor may stop or enter a low-torque state. The final choice
  remains open pending user-feel tests.
- A press should be debounced and accepted only after stable travel past its
  actuation threshold. A press alone must never start or stop public playback unless
  the confirmed interaction design explicitly defines that action.

## 6. Prototype test fixture

Build an open mechanical fixture before designing the enclosure:

1. Mount one candidate motor and a platter-sized inertial disc on a rigid base.
2. Add the independently supported hub, encoder target/sensor, and adjustable
   axial guides/return springs.
3. Add a replaceable switch and adjustable hard-stop position.
4. Instrument motor voltage/current, platter angle, carrier displacement, press
   force, and temperature.
5. Connect the encoder and switch to a controller that timestamps raw readings.
6. Feed recorded platter motion into the software audio model first; connect to a
   real audio path only after the separate audio interface is available.

Use the fixture to compare drive concepts and adjust spring rate, axial travel, switch
force, and motor torque. Do not infer the final mechanical fit from the fixture.

## 7. Proposed acceptance tests

All numeric limits below are development targets to refine; none has been measured.

| Test | Proposed criterion |
|---|---|
| Nominal rotation | Reach and hold 33 1/3 RPM as a baseline candidate; record steady-state speed error and ripple |
| Manual manipulation | Detect forward, reverse, stationary hold, and rapid acceleration without sign ambiguity or controller reset |
| Audio-control response | Measure encoder-to-audio response end-to-end against the provisional <12 ms target |
| Click stroke isolation | Complete click travel without binding, sensor dropout, or loss of angular alignment; quantify any angle error |
| Accidental activation | Zero switch activations during a defined set of vigorous scratch trials; record force and movement traces |
| Stall protection | Hold the platter stationary under motor drive for a controlled interval; confirm current limiting and safe recovery |
| Thermal/noise | Record motor/driver temperature and audible/electrical noise at normal rotation, start, stall, and repeated scratch |
| Durability | Cycle the click mechanism and platter rotation; define cycle life after switch and bearing candidates are selected |

The required force, maximum axial stroke, cycle count, speed tolerance, and thermal
limits must be set after component datasheets and initial user testing. No pass result
may be claimed until a physical fixture is tested.

## 8. Open questions and stop gates

- Can the floating-cartridge bearing take repeated axial load without transferring
  damaging force to the motor shaft?
- Does moving the motor and encoder together give acceptable scratch feel and
  sufficiently low sensor latency?
- Does motor wiring flex survive repeated platter presses and rotation?
- Is the platter's normal rotational resistance satisfying while still allowing
  fast manual reversal?
- What switch force and axial travel distinguish deliberate selection from
  scratching?
- If the integrated press fails, can one dedicated select button per deck preserve
  fast menu operation without adding other controls?
- Does the control gesture remain usable while the opposite deck is on-air?

Do not freeze the drive, encoder, switch, battery, or enclosure until the fixture
answers the relevant questions.

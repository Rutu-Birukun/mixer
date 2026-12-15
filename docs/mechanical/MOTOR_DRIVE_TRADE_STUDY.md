# V1 Platter Motor-Drive Trade Study

**Revision:** 0.1
**Status:** Architecture comparison; no motor or driver selected
**Evidence note:** This is a qualitative engineering screen. No supplier torque curve,
part dimensions, current rating, or availability has been verified in this revision.

## 1. Requirements

The drive must rotate the platter continuously, permit forward and reverse hand
manipulation, recover smoothly, tolerate stalls and rapid reversals, and avoid
excessive cogging, backlash, noise, heat, and electrical interference. The motor
must not carry the platter's vertical click load; a separate bearing and chassis
load path are required.

The first-pass inertia estimate is in
`PLATTER_INERTIA_AND_MOTOR_SCREEN.md`. Its largest example requires about 0.55 mN·m
for an ideal 80 g, 76.2 mm disk to reach 45 RPM in 0.5 s. This is only the inertial
component: real bearing/coupling drag and all other rotating mass must be added.

## 2. Drive architecture comparison

| Candidate architecture | Potential fit | Main risks | V1 recommendation |
|---|---|---|---|
| Low-speed direct-drive BLDC with current/torque control | No belt or gear backlash; platter angle and motor control can be coordinated directly | Requires a suitable low-speed motor and commutation/control design; torque ripple, cogging, EMI, and stall current must be measured | Primary evaluation path if a suitable manufacturer's torque-speed data can be obtained |
| Coreless brushed DC motor with direct or compliant coupling | Simple voltage/current control; can avoid iron-slot cogging | Brush wear and electrical noise; motor may operate inefficiently or with poor control at turntable speed; coupling and shaft load still need isolation | Useful comparison prototype if supplier data shows a suitable low-speed torque range |
| Belt/compliant friction drive | Can isolate some motor vibration and allow a slip/compliance element | Torsional wind-up, slip, delayed response, and poor reverse recovery can compromise scratch feel | Keep as a fallback comparator, not the initial preferred architecture |
| Geared DC motor | High output torque from a small motor | Gear backlash, audible gear noise, and rough reverse hand motion | Do not prioritize for scratch-sensitive V1 |
| Stepper motor | Straightforward position/speed commands and holding torque | Detent/step torque and acoustic/electrical ripple may be perceptible during manual scratching | Reject unless a test demonstrates acceptably smooth hand feel |

These are architectural judgments only. A motor type is not selected by this table.

## 3. Motor/driver data required before a part can pass screening

For each exact motor and driver combination, collect:

- Manufacturer part number, revision, datasheet, and dimensioned drawing/CAD
- Torque-speed curve at the intended supply voltage, especially at the required
  low-speed operating point
- Continuous torque and peak torque duration; do not substitute stall torque for
  continuous operating capability
- Winding resistance, rated current, startup current, stall current, and thermal
  limits
- Cogging or detent torque or an equivalent measured low-speed ripple characterization
- Required commutation method, pole count, Hall/encoder requirements, and controller
  compatibility
- Driver current limit, braking/reversal behavior, protection features, and heat
- Mechanical load path, shaft/bearing axial rating, and compatibility with the
  platter's press stroke
- Supplier stock, exact orderable code, price, and acceptable replacement

An unloaded RPM rating alone is not evidence that a motor can drive this platter.

## 4. Fixture comparison

Compare at least one direct-drive candidate and one compliant/belt candidate using
the same measured platter inertia and encoder arrangement. Record:

1. Startup and speed-recovery time at 33⅓ RPM, with 45 RPM as an optional test.
2. Steady-speed error and ripple without hand contact.
3. Encoder-derived audio-control direction and response during forward/reverse
   scratching and stationary holds.
4. Hand torque/drag feel at slow speed and during sudden manipulation.
5. Motor voltage, current, driver temperature, and platter speed during normal spin,
   startup, stall, and repeated reverse.
6. Audible and recorded electrical noise with the audio path active.
7. Any false platter click, sensor dropout, or axial interference during the same
   trials.

All tests must use an external bearing/load path so the platter press does not apply
structural force through the motor shaft. Set safe stall duration and current limits
from the selected motor/driver datasheets before powered trials.

## 5. Selection rule

Choose the candidate with the best measured combination of:

- controlled low-speed rotation and recovery,
- low cogging and hand resistance,
- scratch response without backlash,
- safe current/temperature under stall and reversal,
- acceptable acoustic/electrical noise,
- mechanically isolated platter-click load,
- documented dimensions and orderability.

If no candidate passes, revise the drive/mechanical concept rather than reducing
scratch or cue functionality.

## 6. Current result and blocker

- **Architecture recommendation:** evaluate low-speed direct-drive BLDC first, with a
  coreless brushed motor and belt drive as test comparators.
- **Not selected:** no exact motor, driver, bearing, encoder, or coupling.
- **Not validated:** no motor has been physically tested.
- Manufacturer pages could not be retrieved in this environment, so no exact
  manufacturer torque, current, dimension, or availability claims are made here.

The next evidence step is to obtain candidate motor manufacturer datasheets and
compare their low-speed torque/current/size data against the measured platter
assembly, then update the compatibility register before ordering.

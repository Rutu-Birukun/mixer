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
- Cogging/detent torque or an equivalent measured low-speed ripple characterization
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

## 7. User-supplied candidate evidence

### iFlight GM3506 gimbal motor

User-supplied product screenshots report:

- Model: GM3506
- Outer diameter: 40 ± 0.05 mm
- Height: 17.8 ± 0.2 mm
- Configuration: 24 N / 22 P
- Weight: 64 g
- Supply/load figures: 12 V, 1 A load
- Listed load torque: 600-1000 g·cm
- Listed no-load current: 0.17 ± 0.05 A
- Listed no-load voltage: 16 V
- Listed no-load speed: 2149-2375 rpm
- Listed internal resistance: 5.6 ohm
- Maximum power: 25 W
- Hollow shaft sizes shown: 12 mm outside / 8.6 mm inside

The 600-1000 g·cm listing is not yet a confirmed tested continuous torque range.
The seller page does not by itself establish torque-speed behavior at 33⅓/45 RPM,
stall duty, cogging, motor/shaft suitability for a clickable platter, or availability
of an exact control interface.

If interpreted as a direct shaft rating, 600 g·cm is 0.588 Nm and 1000 g·cm is
0.981 Nm. Those values are far above the ideal platter acceleration estimate and
suggest torque may need substantial limiting. They must not be used as verified
platter-shaft torque until a datasheet or bench test confirms the rating.

### Maxon A-max 9 candidate

User-supplied screenshots from a manufacturer specifications page report:

- 9 V nominal voltage
- 1250 rpm no-load speed
- 14.7 mA no-load current
- 3990 rpm nominal speed
- 0.907 mN·m nominal torque
- 0.152 A nominal current
- 1.38 mN·m stall torque
- 0.215 A stall current
- 56% maximum efficiency
- 41.8 ohm terminal resistance
- 0.488 mH terminal inductance
- 6.4 mN·m/A torque constant
- 1490 rpm/V speed constant
- 7.27 ms mechanical time constant
- 0.0712 g·cm² rotor inertia
- 6 g weight
- 14300 rpm maximum speed

These figures are manufacturer-like, but the exact orderable model number was not
visible in the supplied crop. A torque constant and current limit may make this motor
interesting for a highly controlled fixture, but 1.38 mN·m stall torque is not enough
evidence for a 76.2 mm platter without measured bearing/coupling drag and driver
torque control.

## 8. Preliminary ranking

At this evidence point:

1. **GM3506** is the stronger candidate for high direct-drive torque margin and the
   intended 40 mm diameter, but the listing's torque definition is ambiguous and the
   exact speed/cogging/regulation behavior is unverified.
2. **Maxon A-max 9** is better evidenced for electrical constants and low inertia,
   but its torque is much lower and the exact model must be identified.

The GM3506 should be evaluated in a current-limited, encoder-closed-loop fixture
before any purchase; the Maxon candidate needs a matching exact part number and
datasheet before sourcing.

## 9. User-supplied motor comparison update

### Maxon DCX 10 S configuration

User-supplied screenshots identify a visible configuration named:

- DCX 10 S Ø10 mm
- Precious Metal Brushes
- Ball bearings
- 9 V nominal voltage
- 1250 rpm no-load speed
- 14.7 mA no-load current
- 3990 rpm nominal speed
- 0.907 mN·m nominal torque
- 0.152 A nominal current
- 1.38 mN·m stall torque
- 0.215 A stall current

This is too low for direct 76.2 mm platter torque only as a practical final design
without a substantial reduction ratio or a compliant low-inertia coupling. It may
still be useful in a small geared fixture if backlash and noise pass the tests.
The exact configurable model/orderable code remains unresolved.

### 60–90 mm frameless brushless candidates

The supplied comparison table also shows brushless candidates with much larger
mechanical envelopes and published peak/nominal torque values:

- 60 mm diameter, 250 W, 48 V: about 5530 rpm and 472 mN·m
- 60 mm diameter, 270 W, 48 V: about 4640 rpm and 612 mN·m
- 90 mm diameter, 550 W, 48 V: about 3050 rpm and 1790 mN·m
- 90 mm diameter, 670 W, 48 V: about 2490 rpm and 2750 mN·m

These values are only visible as catalogue rows or rough-list data. They are not
exactly identified/orderable part numbers and must not be assumed to fit the
mechanical envelope or be safely limited to platter torque.

As scratch platters, these motors have ample torque but are likely too large,
heavy, noisy, hot, and expensive for the intended 76.2 mm miniature design. They
could serve as an oversized development fixture or as a source of torque-control
experience, not an enclosure-constrained V1 product candidate.

## 10. Revised evidence ranking

1. **GM3506-style 40 mm gimbal BLDC**: first compact direct-drive test candidate,
   but the 600-1000 g·cm product listing is ambiguous and must be confirmed.
2. **60–90 mm frameless BLDC**: excellent torque evidence but poor size, power,
   cost, and enclosure fit; retain only for a fixture or V2/V3 reconsideration.
3. **DCX 10 S**: low direct-shaft torque and likely suitable only with a tested
   gear/belt reduction.
4. **Maxon A-max 9/DCX alternatives**: preserve as precise control-mechanism
   comparators, not current leading production candidates.

No motor is ready for purchase or design freeze. The GM3506, once exact torque
definition and controller behavior are confirmed, should precede a 60–90 mm
frameless motor for a compact prototype.

## 11. GM3506 fixture decision

The iFlight GM3506 is the leading compact V1 fixture candidate at the current
evidence level. It is dimensionally plausible: approximately 40 mm diameter,
17.8 mm height, 64 g, with a hollow shaft shown in the product screenshots.

Strengths:

- Direct-drive footprint is compatible with the 76.2 mm platter concept.
- Seller-listed load torque is extremely large relative to the ideal platter
  inertia estimate.
- Listed 12 V/1 A load and 25 W maximum power appear manageable for an initial
  electronics bench.
- Low motor mass and 40 mm diameter may fit beside the deck assembly.

Risks requiring bench confirmation:

- The 600-1000 g·cm listing may describe load torque, a different operating point,
  or a broad/ambiguous product range; it must not be assumed as exact continuous
  platter torque.
- At 2149-2375 rpm no-load at 16 V, 33⅓ rpm is an unusually low operating speed.
  The controller must limit torque and smooth commutation while maintaining control.
- The motor may not include Hall sensors. It can still be used with external angular
  sensing, but commutation startup and closed-loop control need a compatible
  sensorless or encoder-assisted controller.
- The listed resistance, no-load current, and speed may vary across production
  batches or be measured under a different supply point.
- The hollow-shaft coupling and axial click load require a separate bearing/hard
  stop. The motor shaft must not become the platter's vertical load path.
- The driver must isolate motor PWM and current transients from the audio electronics
  and storage system.

The GM3506 is now a suitable candidate for **one or two motor test fixtures**, but
it is not approved for enclosure or BOM freeze. Buy only enough hardware to validate
torque limiting, low-speed commutation, encoder response, noise, heat, and physical
coupling. Two motors should not be ordered until the first fixture demonstrates safe
control and repeatable scratch feel.

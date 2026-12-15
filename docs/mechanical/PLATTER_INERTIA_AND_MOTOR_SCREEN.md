# Platter Inertia and Motor Screening

**Revision:** 0.1
**Status:** Parametric estimate; no motor selected or measured

## 1. Purpose

Set a transparent first-pass torque screen for the preferred 76.2 mm platter so
candidate motors can be compared on acceleration requirements. This estimate covers
only platter-disk inertia. It does not establish a motor, motor driver, tactile feel,
steady-speed regulation, or scratch performance.

## 2. Assumptions and equations

Assume a uniform solid disk with radius `r = 38.1 mm`. For disk mass `m`:

- Rotational inertia: `I = 0.5 * m * r^2`
- Angular velocity: `omega = 2 * pi * RPM / 60`
- Inertial acceleration torque for a linear speed ramp over time `t`:
  `T = I * omega / t`

The calculation excludes the hub, slip surface/record, encoder target, coupling,
bearing friction, air drag, and any external hand force. Rotating mass near the rim
raises inertia more than the same mass near the spindle. A real assembly should be
calculated from its measured component masses and radii.

## 3. Estimated inertial torque

Values below are millinewton-metres (mN·m) for an ideal platter disk only.

| Assumed disk mass | Inertia (kg·m²) | 33⅓ RPM, 0.5 s ramp | 33⅓ RPM, 1.0 s ramp | 45 RPM, 0.5 s ramp | 45 RPM, 1.0 s ramp |
|---:|---:|---:|---:|---:|---:|
| 30 g | 2.177 × 10⁻⁵ | 0.152 | 0.076 | 0.205 | 0.103 |
| 50 g | 3.629 × 10⁻⁵ | 0.253 | 0.127 | 0.342 | 0.171 |
| 80 g | 5.806 × 10⁻⁵ | 0.405 | 0.203 | 0.547 | 0.274 |

These are lower bounds for the stated mass/radius assumptions, not motor ratings.
Add measured bearing/coupling drag and include all rotating parts before screening
real motors. Do not select by stall torque alone: check torque at operating speed,
thermal duty, current limit, and repeated reverse/stall behavior.

## 4. Motor candidate screening gates

For any proposed motor and driver, obtain or measure:

1. Torque-speed curve at the chosen supply voltage, especially at 33⅓ and 45 RPM.
2. Continuous and peak current, startup current, stall current, and winding/driver
   thermal limits.
3. Cogging or detent torque and torque ripple at slow speed.
4. Ability to recover after hand acceleration, deceleration, stall, and reversal.
5. Electrical noise and audible/mechanical noise under motor PWM/commutation.
6. Motor, bearing, and coupling dimensions and a load path that bypasses the motor
   shaft during the platter click stroke.
7. Whether the drive can be torque-limited sufficiently to preserve manual control.

A candidate that reaches 33⅓ RPM unloaded is not sufficient. The decision requires
measured platter speed, scratch response, recovery, noise, and current on the fixture
described in `PLATTER_CLICK_FEASIBILITY.md`.

## 5. Fixture measurements to replace the assumptions

- Weigh the platter, hub, slip surface, and any permanently rotating parts.
- Estimate each part's inertia from its geometry or use a measured inertia fixture.
- Measure breakaway and running drag torque with a force gauge applied tangentially
  at a known radius: `T = force * radius`.
- Record steady speed error and ripple at both nominal speeds.
- Record startup/recovery time, motor current, and temperature.
- Repeat with controlled hand-scratch and stall/reversal trials.

## 6. Status and limits

- Calculated values above are repeatable mathematical estimates from stated assumed
  masses and geometry.
- No physical platter mass, motor torque, current, speed stability, or thermal result
  has been measured.
- The 45 RPM value is an evaluation point, not a confirmed product requirement.
- Motor and bearing selection remains open until datasheet review and fixture tests.

# V1 Component Compatibility and Architecture Gate

**Revision:** 0.1
**Status:** Preliminary candidate matrix — no parts selected
**Evidence boundary:** The UMC404HD Quick Start Guide specifications below were
read from user-supplied screenshots. Other product candidates remain unverified;
current manufacturer pages could not be fetched in this environment.

## Summary recommendation

For V1, prototype with two processing domains:

1. A Linux single-board computer for the library, two MP3 decoders, PCM caches, audio
   DSP, and UI state.
2. A dedicated real-time microcontroller for platter sensing, motor control,
   integrated click switches, and the ten analog controls.

Keep the master and cue outputs as four independent audio channels from the audio
engine through the converters. A four-output USB audio interface is the least risky
V1 integration path if it is verified to expose all four playback channels under
Linux/ALSA. A multichannel codec on a custom carrier is a later integration option,
not yet a proven Pi-compatible design.

This is an architecture recommendation, not a component selection or build-ready
design. No motor, battery, exact audio board, or encoder may be ordered from this
matrix alone.

## Compatibility matrix

| Subsystem | Candidate(s) | Preliminary fit | Main compatibility issue / gate | Decision |
|---|---|---|---|---|
| V1 audio/library processor | Raspberry Pi 4 Model B, development-board configuration | Linux, local filesystem, dual software decoders, and USB host make it a practical V1 research platform | Benchmark two MP3 decoders, reverse/variable-rate PCM access, EQ and mixing under the actual ALSA device; measure dropout and end-to-end control latency. Validate thermal and battery draw. | Preferred V1 evaluation platform; not frozen |
| Integrated compute option | Raspberry Pi Compute Module 4 with a custom carrier | Could reduce assembly volume after architecture proof | Carrier must expose storage, power, USB audio, and required real-time MCU links; availability and lifecycle also require checking | V2/V3 candidate only |
| Platter/control real-time MCU | Teensy 4.1 | Suitable candidate to own deterministic GPIO, motor PWM, encoder capture, click sensing, and ADC acquisition | Confirm timer/PWM allocation, interrupt load, ADC performance/noise, control-link latency, and library support. It should not be assumed to provide the complete dual-deck MP3/audio engine. | Recommended companion-controller candidate |
| Four-channel audio conversion, V1 | Behringer U-PHORIA UMC404HD | User-supplied Behringer Quick Start Guide screenshots specify four 1/4-inch TRS playback line outputs (channels 1/2 and 3/4), plus separate main outputs. This maps naturally to master and cue test pairs. | The guide lists Mac OS X and Windows support but does not establish Linux/ALSA compatibility. Verify one synchronized four-channel playback stream, output mapping, current device revision, availability, and simultaneous operation before purchase or acceptance. Use outputs 3/4 into a separate headphone amplifier; do not rely on its headphone selector/output. | Leading V1 bench candidate; Linux validation pending |
| Multichannel codec, integrated design | TI PCM3168A | Multi-channel codec family is a plausible way to implement independent DAC paths on a custom board | Do not connect directly to a Pi based on channel count alone. Verify serial audio format, clocking, channel mapping, Linux driver/device-tree support, board layout, output conditioning, and headphone amplifier. | Candidate for custom electronics; interface unverified |
| Pi audio HAT alternative | HiFiBerry DAC8x | Potential multi-output Pi development board | Verify it exposes four independent channels to the selected Pi/software stack and that master/cue can be routed simultaneously; still needs a separate headphone amp and independent line circuitry. | Candidate to investigate against USB path |
| Angle sensing | Magnetic SPI absolute encoder, e.g. ams OSRAM AS5048A family | Absolute angle and direction can be useful for scratch recovery and startup position | Verify update rate, sensor latency, magnet/air-gap tolerance, eccentricity error, vertical motion tolerance, and SPI timing in the actual floating platter assembly. | Candidate; do not freeze |
| Angle sensing alternative | ams OSRAM AS5600 family | Compact magnetic absolute angle sensing | If read over I2C, verify bus and sensor update/filter latency against fast scratch response; require a measured sensor-to-audio latency test. Also verify the axially moving platter does not change the magnetic gap beyond tolerance. | Lower-priority candidate pending timing test |
| Analog controls | Teensy native ADC initially; external simultaneous/high-rate ADC only if measured necessary | Ten controls are a modest input count, but crossfader and pitch controls need low-latency, low-noise reads | Scan all ten controls at the chosen update rate under motor switching; characterize quantization, filtering, ground noise, and crosstalk. | Start with MCU ADC; validate before adding an ADC |
| ADS1115 ADC | TI ADS1115 | Useful low-rate precision measurement candidate | Its multiplexed input architecture and conversion rate must be evaluated across ten live controls; one device cannot service ten channels, and multiple I2C devices add scan latency. Not recommended as the assumed sole control ADC. | Do not select without measured scan-rate proof |
| Local music storage | Removable microSD, independent library partition/device access | Standard file transfer and replaceability support standalone use | Select filesystem only after confirming Linux support, safe removal, library scanning, card endurance, and two-deck random-read behavior while cache refills occur. | V1 candidate; card and filesystem TBD |
| Motor and platter | Low-cogging DC or BLDC drive with closed-loop platter feedback; mechanically decouple axial click stroke | Direct coupling can avoid belt backlash, but motor feel and click mechanics are tightly coupled | No motor selected. Measure required torque, platter inertia, stall current, cogging, acoustic noise, braking, reverse-manipulation force, and heat using a mechanical test jig. Demonstrate axial click travel without disturbing encoder alignment. | Open critical design gate |
| Battery and charging | Protected rechargeable pack with separate regulated logic/audio and motor rails | Separate rails can limit motor transients reaching audio and compute | No capacity or cell configuration can be selected before measuring both-motor startup/stall current, peak audio load, conversion efficiency, thermal limits, and charging behavior. USB-C negotiation/charger/protection must be designed as one system. | Defer exact pack and charger |
| Displays | Small monochrome display per deck | Low information density can suit track/title/status display | Verify viewability, module dimensions, interface/pin budget, refresh interference, low-temperature/aging behavior, and standby power. | Candidate class only |

## Audio route and interface requirements

```text
Deck A PCM -> EQ -> +-----------------> crossfader -> master gain -> DAC ch 1/2
                         +------------> cue selector -- cue gain -> DAC ch 3/4
Deck B PCM -> EQ -> +-----------------> crossfader
                         +------------> cue selector
```

- DAC channels 1/2 carry only the public master.
- DAC channels 3/4 carry the independently selected cue mix.
- Crossfader and master gain must not affect cue.
- Cue source and cue gain must not affect master.
- A separate headphone amplifier and separate line-output stage/connectors are
  required; a single stereo output split to two jacks is not acceptable.
- Loading and source changes must use output mute/ramp logic.
- Prototype acceptance must measure channel routing and cue-to-master crosstalk,
  not infer isolation from the software graph.

## Control and timing targets for prototype verification

These are engineering test targets to evaluate, not device capability claims:

- Read each analog control at no less than 200 samples/second during active use.
- Capture platter angle/velocity at an effective rate of at least 1 kHz.
- Measure platter-to-audio response end-to-end; retain the provisional <12 ms target
  only if the listening and instrumented tests support it.
- Test repeated scratching, stall, reverse, and abrupt stop without MCU reset,
  audio underrun, or unintended platter-click activation.
- Run both MP3 engines, EQ, mixing, simultaneous independent outputs, storage
  cache-refill, display updates, and motor control together for at least 30 minutes
  without dropout.

## Power selection gate

Do not size the battery from processor-only estimates. First log:

1. Each motor's running, startup, and stall current at candidate supply voltages.
2. Both motors starting simultaneously while both decks play.
3. Linux compute, audio conversion, display, and headphone amplifier loads.
4. Voltage sag and conducted audio noise on motor start/scratch/stall.
5. Runtime at a documented master line level and representative headphone load.

Then choose cell count, protection, charging, rail topology, and capacity. Runtime
claims remain calculated until a complete prototype is measured.

## Primary-source links to verify and archive

| Candidate | Manufacturer/product source |
|---|---|
| Behringer U-PHORIA UMC404HD | [Behringer Quick Start Guide mirrored by Full Compass](https://www.fullcompass.com/common/files/24700-BehringerUMC404HDDatasheet.pdf) — user supplied screenshots of specifications and setup pages |
| Raspberry Pi 4 Model B | https://www.raspberrypi.com/products/raspberry-pi-4-model-b/ |
| Raspberry Pi Compute Module 4 | https://www.raspberrypi.com/products/compute-module-4/ |
| Teensy 4.1 | https://www.pjrc.com/store/teensy41.html |
| TI PCM3168A | https://www.ti.com/product/PCM3168A |
| ams OSRAM AS5048A | https://ams-osram.com/products/sensor-solutions/position-sensors/ams-as5048a-high-resolution-position-sensor |
| ams OSRAM AS5600 | https://ams-osram.com/products/sensor-solutions/position-sensors/ams-as5600-position-sensor |
| TI ADS1115 | https://www.ti.com/product/ADS1115 |
| HiFiBerry DAC8x | https://www.hifiberry.com/shop/boards/hifiberry-dac8x/ |

For each retained part, archive the current datasheet, revision/date, exact ordering
code, dimensions, and verified supplier availability in `datasheets/` and `bom/`.
Until that review is complete, the linked parts are comparison candidates only.

## Evidence and status

- The supplied guide identifies four playback line outputs and a USB 2.0 Type-B
  connection, and lists supported sample rates through 192 kHz. Its software support
  table names Mac OS X and Windows, not Linux; this is not evidence of ALSA support.
- These details were inspected in screenshots, not independently downloaded from
  Behringer. All remaining candidate data requires primary-source verification.
- No product has been bench-tested, dimension-checked, or physically validated.
- All selections remain **proposed** or **open**.

## Next design gate

Obtain accessible primary documents and build a short bench test around the audio
I/O candidate and Linux ALSA channel mapping. In parallel, create a platter motor
test fixture before committing to a motor, encoder, battery, enclosure dimensions,
or a complete order-ready BOM.

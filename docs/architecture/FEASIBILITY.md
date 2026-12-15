# Engineering Feasibility Assessment

**Revision:** 0.1
**Status:** Proposed candidate architecture
**Evidence level:** Engineering analysis; no manufacturer verification performed

## 1. Highest-risk challenges

1. Real-time MP3 reverse and scratch behavior
2. Compact, low-noise motorized platter with axial push selection
3. Independent master and cue digital audio routing
4. Real-time motor and audio deadline isolation
5. Packing 14 controls and dual 76 mm platters into the target enclosure

## 2. Candidate V1 processing architecture

### Audio and library controller

Use an embedded Linux platform with local MP3 decoding, PCM caching, and an ALSA
audio graph. Candidate: Raspberry Pi 3 A+ or Raspberry Pi Zero 2 W. The Pi 3 A+
has more GPIO and thermal margin but is larger; Zero 2 W is compact and lower power.
Final selection requires actual power, thermal, boot-time, and I/O verification.

The controller shall maintain per-deck playback positions in decoded PCM and implement
bidirectional resampling. Reverse playback shall use random-access PCM rather than
attempting reverse MP3 frame decode.

### Real-time electromechanical controller

Use a separate microcontroller to own motor PWM, encoder capture, platter switches,
analog inputs, and display communications. Candidate: Teensy 4.1 for V1, replaced
or integrated in V2 only after GPIO, motor, ADC, and audio timing requirements are
fully verified.

The processor shall communicate deck position and control events to the Linux audio
controller over UART/SPI. The audio controller shall never wait on display or storage
tasks for audio-block timing.

## 3. Candidate audio hardware

A 4-channel or 6-channel 24-bit I2S audio codec is preferred. The PCM3168A is a
candidate only; it requires:

- Manufacturer datasheet and availability verification
- Independent master/cue routing implementation
- External headphone amplifier
- Active line-output stage
- A verified clock topology
- PCB/layout and EMI review

Two independent stereo DAC boards are not preferred because shared-clock routing,
output isolation, and independent control become harder to qualify. A headphone
jack that merely duplicates master is prohibited.

## 4. MP3 manipulation architecture

Decoded PCM is the baseline representation. For scratch reliability:

1. Decode ahead and cache a circular decoded segment per deck.
2. Index MP3 frames to file offsets and estimateable timestamps.
3. Seek to nearest frame boundary, decode, and transfer PCM to the deck cache.
4. Resample in the forward or reverse direction according to platter velocity.
5. Apply EQ and crossfade/mix in the real-time audio callback.
6. Protect storage latency by never issuing blocking reads in the callback.

Candidate memory target: at least 4-8 seconds of stereo PCM per deck at 44.1 kHz,
subject to benchmarked latency and platform memory. These are estimates, not validated
values.

## 5. Platter architecture

Candidate V1:

- 76 mm aluminum or dense polymer platter
- Direct-drive brushless or high-torque DC motor
- Separate lower bearing for radial support
- Magnetic angular encoder isolated from axial switch travel
- Spring-supported top switch or axial mechanism

AS5600 is a candidate encoder but is unsuitable unless its sampling bandwidth,
magnet/shaft tolerances, axial offset sensitivity, and I2C throughput are verified.
SPI encoders or a custom dual-readout arrangement may be more suitable.

A belt or geared drive may reduce direct motor cogging but adds backlash and width.
The candidate preference is a slip-clutch or magnetic-coupled direct drive if torque
and acoustic tests demonstrate adequate performance.

## 6. Playback and platter relationship

Nominal platter speed is 33 1/3 RPM candidate. The pitch slider shall modify nominal
playback rate in the range ±16%. Scratch shall combine:

`digital rate = pitch-slider rate * relative-platter-velocity`

Absolute forward/reverse platter direction shall determine audio direction. At zero
platter velocity, the intended behavior is:

- normal playback: freeze audio
- paused state: remain frozen
- menu mode: motor remains controlled and no audio seek occurs

Motor target velocity shall remain coupled to deck playback intent, with a bounded
manual-resistance override. A motor at 33 1/3 RPM should not turn an unchanged track
audibly at an unintended rate.

## 7. Storage

MicroSD is the V1 candidate for standard USB-to-device music loading. The card shall
be a replaceable FAT32/exFAT medium after filesystem compatibility testing. Internal
flash or USB mass storage may be used for firmware. A single card should not block
both deck caches.

## 8. UI

Candidate gesture scheme:

- Short press: select item or enter current menu
- Long press: cue toggle for the contextual deck
- Double press: toggle pause/play
- Rotation: browse/seek only after entering library or cue-seek mode
- In playback mode: rotation manipulation controls audio only

This scheme is a proposal and shall be user-tested before firmware freeze.

## 9. Dimensional feasibility

The 190.5 mm x 127 mm envelope is plausible for V1 components but tight for a
production enclosure. No dimensions can be claimed until actual component dimensions
and clearances are collected. V1 may be larger. V2 shall target the stated envelope
using verified CAD. V3 shall resolve manufacturing tolerance stack and service access.

## 10. Primary unresolved decisions

- Final processor and memory platform
- Exact multichannel codec
- Motor type and coupling
- Platter magnetic encoder architecture
- Display size and interface
- Battery chemistry and capacity
- USB-C role and charge negotiation
- ±16% pitch range confirmation
- Cue menu gesture confirmation

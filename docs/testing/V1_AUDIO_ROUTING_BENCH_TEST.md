# V1 Independent Master/Cue Audio Bench Test

**Revision:** 0.1
**State:** Test procedure defined; hardware test not run
**Scope:** Verify simultaneous stereo master and independently routed stereo cue
outputs, including off-air deck isolation

## 1. Pass criteria

| Test ID | Requirement | Acceptance target |
|---|---|---|
| ART-01 | Four independently addressable playback channels | ALSA exposes four playback channels in one synchronized stream; each maps to its own physical output |
| ART-02 | Simultaneous outputs | Master and cue carry distinct stereo test signals at the same time without interruption |
| ART-03 | Off-air deck isolation | At either crossfader endpoint, the excluded deck's 1 kHz test signal is at or below -80 dBc at the master output |
| ART-04 | Cue independence | With the other deck on-air, the selected off-air deck is audible in headphones while master leakage remains within ART-03 |
| ART-05 | Control independence | Sweeping cue source/level changes master level by no more than 0.1 dB; sweeping crossfader/master level changes the selected cue level by no more than 0.1 dB |
| ART-06 | Crossfader endpoints | Each endpoint selects its intended deck; the excluded deck meets ART-03; center position contains both decks |
| ART-07 | Cue selection safety | Cue changes do not start, stop, seek, or change the public deck's playback |
| ART-08 | Switching behavior | Measure source-change and startup transients; provisional target is no transient above -60 dBFS-equivalent at the converter output, with muted/ramped startup |
| ART-09 | Output isolation measurement quality | Analyzer/loopback noise floor is at least 10 dB below the applicable crosstalk limit |

These are proposed bench acceptance targets, not measured performance. ART-08's
digital-equivalent target must be translated to a calibrated analog output level
before the test is run.

## 2. Required equipment

- Linux host running the intended V1 audio stack
- Behringer U-PHORIA UMC404HD as the leading candidate, subject to Linux/ALSA
  four-channel playback verification
- Separate master line-output stage and headphone amplifier for the prototype
- Two-channel or multichannel audio analyzer/recording interface with sufficient
  dynamic range for ART-03 and ART-09
- Calibrated loads appropriate to the line output and headphone amplifier
- Oscilloscope or transient recorder for switching/startup checks
- Four-channel identification WAV from
  `test/generate_four_channel_stimulus.py`; its default output is -18 dBFS
- Headphones for listening confirmation; use the calibrated load/analyzer for level
  and isolation measurements

Do not connect headphones directly to DAC/line outputs. Do not use a splitter or
master-output loopback as the cue path.

## 3. Required routing

```text
Deck A PCM -> EQ -> crossfader/master mix -> master gain -> DAC/USB ch 1-2 -> line out
                 \\-> pre-crossfader cue tap -- cue select/gain -> DAC/USB ch 3-4
Deck B PCM -> EQ -> crossfader/master mix
                 \\-> pre-crossfader cue tap
```

Channels 1/2 must form the public stereo master. Channels 3/4 must form the
independent stereo cue bus. Connect the latter to a separate headphone amplifier and
headphone jack. No routing control or gain stage may be shared in a way that lets
cue affect master or master controls affect cue.

## 4. Procedure

### A. Verify device and channel mapping

1. Enumerate audio devices and confirm the UMC404HD reports at least four
   simultaneous playback channels under Linux/ALSA at the intended sample rate. If
   it does not, stop: reject this interface for the Linux V1 test rig and select a
   verified alternative.
2. Generate and play the four-channel identification WAV, one distinct tone per
   output channel. Begin at a low monitor level and raise only after confirming the
   expected channel-to-connector mapping.
3. Measure all physical outputs. Confirm channels 1/2 are the master pair and 3/4
   the cue pair, with no swapped, duplicated, or missing channels.
4. Repeat after reboot and after disconnect/reconnect. Record device identity,
   driver, sample rate, buffer size, channel map, and measured latency.

### B. Verify master endpoints and cue isolation

1. Load a distinct test tone on each deck; use the same nominal level and document
   frequency and RMS reference.
2. Put Deck A on-air with the crossfader fully toward A. Select Deck B for cue.
3. Measure master L/R and cue L/R simultaneously. Confirm master contains only A,
   cue contains B, and B leakage at master satisfies ART-03.
4. Without interrupting A, change B's cue selection/level and prepare B as a private
   track. Confirm A continues uninterrupted and master remains unchanged.
5. Reverse the decks: B on-air, A cued. Repeat all measurements.
6. Play both decks at center and confirm the master contains both; confirm cue source
   remains independently selectable.

### C. Prove control independence

1. Hold both deck test tones constant. Sweep headphone cue level from minimum to its
   documented maximum; measure master RMS throughout.
2. Sweep master volume across its calibrated range; measure cue RMS throughout.
3. Sweep the crossfader from end to end while cueing the off-air deck; measure cue
   RMS throughout.
4. Switch cue source while master is stable. Measure master level and capture any
   transient.
5. Compare against ART-05 and ART-08. Repeat with silence to reveal switching noise.

### D. Startup, loading, and recovery

1. Start the unit with master and headphone outputs connected to calibrated loads.
   Verify both outputs remain muted until the audio engine and routing are ready.
2. Start playback, load a track on the off-air deck, and repeat in the opposite
   direction. Confirm loading does not change master source or cause an unintended
   cue-to-master route.
3. Switch cue sources and perform controlled shutdown/restart while recording both
   outputs.
4. Record any pop, transient, dropout, unintended playback-state change, or unsafe
   headphone level. A listening-only check does not replace measurement.

## 5. Evidence to retain

For each run, save:

- Hardware model/revision, firmware, OS/audio-stack version, and driver
- ALSA device name, channel count, sample rate, buffer configuration, and routing map
- Test signal files, digital level, frequencies, and channel assignments
- Output load and instrument details, calibration date, and noise floor
- RMS levels, crosstalk calculations, latency, transient captures, and pass/fail
- Photos or diagram of the physical test wiring
- Defects, mitigations, and retest references

Crosstalk is calculated as `20 * log10(V_leak / V_reference)` for same-band RMS
measurements, with the signal path and analyzer noise floor recorded.

## 6. Current result

**Not run.** The current development environment has no ALSA audio device listing
(`aplay` is unavailable and `/proc/asound/cards` is absent). Therefore, no
hardware-level compatibility, crosstalk, latency, or cue-isolation claim is made.
The next physical gate is to obtain a four-output candidate interface and execute
sections 4A-4C before committing to a custom codec or production audio design.

The ideal software routing model and its unit tests are in `test/audio_route_sim.py`
and `test/test_audio_route_sim.py`; the six software-level unit tests pass. Their
results do not replace this bench test.

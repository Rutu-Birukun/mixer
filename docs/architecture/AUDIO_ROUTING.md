# Master and Cue Audio Routing

**Status:** Proposed  
**Physical requirement:** Two simultaneous independent stereo outputs

## Signal flow

```text
Storage
  -> Deck A MP3/PCM engine -> post-EQ stereo -> [crossfader branch A] -> master mixer
                                                  \\-> cue tap A --------\\
Storage                                          /                       \\
  -> Deck B MP3/PCM engine -> post-EQ stereo -> [crossfader branch B] -> master mixer
                                                  \\-> cue tap B --------\\
                                                                             -> cue selector
Master mixer -> master volume -> 2-channel line-DAC -> line-output buffer -> 3.5 mm TRS
Cue selector -> independent headphone volume -> 2-channel cue-DAC -> headphone amp -> 3.5 mm TRS
```

Both deck post-EQ signals must be split before the crossfader. Cue routing must be independent of master volume and crossfader state.

## Endpoint behavior

- Crossfader left: Deck A full contribution, Deck B zero, except Deck B remains independently cueable in headphones.
- Crossfader right: Deck B full contribution, Deck A zero.
- Crossfader center: both decks blended with a selected crossfade curve.

## Safety

- Master and cue DAC outputs shall begin muted.
- Output switching shall use short ramp/mute transitions.
- Loading a track shall not alter cue/master routing without an explicit confirmation.
- Master output shall not receive cue-only activity.
- Cue selection shall not start or stop public playback.

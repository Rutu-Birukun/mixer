# Design Decision Log

| ID | Decision | Rationale | Status |
|---|---|---|---|
| DD-001 | Maintain the locked physical control layout | Governing project requirement | Approved |
| DD-002 | Use separate post-EQ master and cue buses | Independent private monitoring cannot be achieved with a master headphone split | Approved as requirement |
| DD-003 | Use an embedded Linux audio/controller platform with a separate real-time microcontroller for V1 | Separates decoding/storage from motor deadlines | Proposed |
| DD-004 | Use decoded PCM caching for reverse and scratch playback | MP3 frame decoding is unsuitable for arbitrary random access | Proposed |
| DD-005 | Start at ±16% pitch candidate and 33 1/3 RPM nominal speed | Consistent with miniature digital turntable interaction | Proposed |
| DD-006 | Baseline cue interaction uses platter-display gestures with no added hardware | Preserves locked controls until user testing proves insufficiency | Proposed |
| DD-007 | Prefer a multichannel codec over two independent stereo DAC boards | Simpler clock and routing verification for four-addressable outputs | Proposed |

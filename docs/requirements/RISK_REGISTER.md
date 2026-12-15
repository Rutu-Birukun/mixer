# Technical Risk Register

| ID | Risk | Likelihood | Impact | Mitigation / decision gate | State |
|---|---|---:|---:|---|---|
| R-001 | MP3 scratch latency/quality unacceptable | Medium | Critical | Implement decoded PCM cache and benchmark seek/scratch latency | Open |
| R-002 | Platter encoder axial movement desynchronizes angle | Medium | Critical | Mechanical isolation and encoder gap stack analysis | Open |
| R-003 | Push mechanism activates accidentally | Medium | High | Separate spring travel and axial switch threshold | Open |
| R-004 | Motor EMI corrupts audio/storage | Medium | High | Separate supplies, grounding, shielding, and bench EMC-like testing | Open |
| R-005 | Compact enclosure cannot fit V2 parts | High | Critical | Dimensioned CAD stack before PCB/layout freeze | Open |
| R-006 | Battery runtime inadequate | Medium | High | Instrumented simultaneous-load runtime test | Open |
| R-007 | Cue gesture too slow or ambiguous | Medium | High | Prototype UI; user-test short/long/double press | Open |
| R-008 | Single codec cannot provide clean independent outputs | Medium | Critical | Verify codec channel routing and measure crosstalk | Open |

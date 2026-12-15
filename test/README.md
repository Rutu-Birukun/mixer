# Software-only audio routing simulation

Run the ideal digital routing tests with Python 3.10 or later:

```sh
python3 -m unittest discover -s test -p 'test_*.py'
```

`audio_route_sim.py` models two stereo post-EQ deck signals and returns separate
master and cue buses. Its linear crossfader is only a test assumption; it does not
lock the product's crossfade curve.

Passing these tests verifies only the reference routing math. It does not validate
Linux/ALSA channel mapping, DAC behavior, analog crosstalk, headphone safety,
electrical noise, output latency, or physical hardware. Use the independent
master/cue bench test under `docs/testing/V1_AUDIO_ROUTING_BENCH_TEST.md` for those.

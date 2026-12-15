"""Ideal digital master/cue router used for software-level checks.

This model does not simulate a DAC, analog crosstalk, device drivers, or latency.
"""

from collections.abc import Sequence
from typing import Literal, TypeAlias

StereoFrame: TypeAlias = tuple[float, float]
StereoSignal: TypeAlias = Sequence[StereoFrame]
CueSource: TypeAlias = Literal["A", "B"]


def route_audio(
    deck_a: StereoSignal,
    deck_b: StereoSignal,
    *,
    crossfader: float,
    master_gain: float,
    cue_source: CueSource,
    cue_gain: float,
) -> tuple[list[StereoFrame], list[StereoFrame]]:
    """Return separate master and cue stereo signals.

    The crossfader is linear for this reference model only. The physical
    crossfade curve remains an open product decision.
    """
    _validate_gain("crossfader", crossfader)
    _validate_gain("master_gain", master_gain)
    _validate_gain("cue_gain", cue_gain)
    if cue_source not in ("A", "B"):
        raise ValueError("cue_source must be 'A' or 'B'")
    if len(deck_a) != len(deck_b):
        raise ValueError("deck signals must contain the same number of frames")

    master: list[StereoFrame] = []
    cue: list[StereoFrame] = []
    gain_a = 1.0 - crossfader
    gain_b = crossfader
    cue_deck = deck_a if cue_source == "A" else deck_b

    for frame_a, frame_b, cue_frame in zip(deck_a, deck_b, cue_deck, strict=True):
        _validate_frame(frame_a)
        _validate_frame(frame_b)
        _validate_frame(cue_frame)
        master.append(
            (
                (gain_a * frame_a[0] + gain_b * frame_b[0]) * master_gain,
                (gain_a * frame_a[1] + gain_b * frame_b[1]) * master_gain,
            )
        )
        cue.append((cue_frame[0] * cue_gain, cue_frame[1] * cue_gain))

    return master, cue


def _validate_gain(name: str, value: float) -> None:
    if not 0.0 <= value <= 1.0:
        raise ValueError(f"{name} must be between 0.0 and 1.0")


def _validate_frame(frame: StereoFrame) -> None:
    if len(frame) != 2:
        raise ValueError("each audio frame must contain left and right samples")

"""Generate distinct low-level tones for checking four physical audio outputs."""

import argparse
import math
import struct
import wave
from pathlib import Path

CHANNEL_FREQUENCIES_HZ = (997, 1201, 1499, 1801)
DEFAULT_SAMPLE_RATE = 44_100
DEFAULT_DURATION_SECONDS = 10.0
DEFAULT_LEVEL_DBFS = -18.0


def write_stimulus(
    path: Path,
    *,
    sample_rate: int = DEFAULT_SAMPLE_RATE,
    duration_seconds: float = DEFAULT_DURATION_SECONDS,
    level_dbfs: float = DEFAULT_LEVEL_DBFS,
) -> None:
    if sample_rate <= 0:
        raise ValueError("sample_rate must be positive")
    if duration_seconds <= 0:
        raise ValueError("duration_seconds must be positive")
    if not -60.0 <= level_dbfs <= -1.0:
        raise ValueError("level_dbfs must be between -60 and -1 dBFS")

    frame_count = round(sample_rate * duration_seconds)
    if frame_count < 2:
        raise ValueError("duration must produce at least two frames")

    amplitude = 10.0 ** (level_dbfs / 20.0)
    fade_frames = min(round(sample_rate * 0.01), frame_count // 2)

    with wave.open(str(path), "wb") as output:
        output.setnchannels(4)
        output.setsampwidth(2)
        output.setframerate(sample_rate)

        for frame_index in range(frame_count):
            fade_in = min(1.0, frame_index / max(fade_frames, 1))
            fade_out = min(1.0, (frame_count - 1 - frame_index) / max(fade_frames, 1))
            envelope = min(fade_in, fade_out)
            samples = (
                round(
                    32767
                    * amplitude
                    * envelope
                    * math.sin(2.0 * math.pi * frequency * frame_index / sample_rate)
                )
                for frequency in CHANNEL_FREQUENCIES_HZ
            )
            output.writeframesraw(struct.pack("<hhhh", *samples))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "output",
        nargs="?",
        type=Path,
        default=Path("four_channel_identification.wav"),
    )
    parser.add_argument("--sample-rate", type=int, default=DEFAULT_SAMPLE_RATE)
    parser.add_argument(
        "--duration",
        type=float,
        default=DEFAULT_DURATION_SECONDS,
        help="duration in seconds",
    )
    parser.add_argument(
        "--level",
        type=float,
        default=DEFAULT_LEVEL_DBFS,
        help="peak level in dBFS; accepted range is -60 to -1",
    )
    args = parser.parse_args()

    write_stimulus(
        args.output,
        sample_rate=args.sample_rate,
        duration_seconds=args.duration,
        level_dbfs=args.level,
    )
    print(f"Wrote {args.output}")
    for channel, frequency in enumerate(CHANNEL_FREQUENCIES_HZ, start=1):
        print(f"  channel {channel}: {frequency} Hz")


if __name__ == "__main__":
    main()

import tempfile
import unittest
import wave
from pathlib import Path

from generate_four_channel_stimulus import (
    CHANNEL_FREQUENCIES_HZ,
    write_stimulus,
)


class FourChannelStimulusTests(unittest.TestCase):
    def test_writes_four_channel_16_bit_pcm_with_expected_duration(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "stimulus.wav"
            write_stimulus(path, sample_rate=44_100, duration_seconds=0.1)

            with wave.open(str(path), "rb") as audio:
                self.assertEqual(audio.getnchannels(), 4)
                self.assertEqual(audio.getsampwidth(), 2)
                self.assertEqual(audio.getframerate(), 44_100)
                self.assertEqual(audio.getnframes(), 4_410)

    def test_each_output_channel_has_a_distinct_tone_assignment(self) -> None:
        self.assertEqual(len(CHANNEL_FREQUENCIES_HZ), 4)
        self.assertEqual(len(set(CHANNEL_FREQUENCIES_HZ)), 4)

    def test_rejects_unsafe_level_and_invalid_duration(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "stimulus.wav"
            with self.assertRaises(ValueError):
                write_stimulus(path, level_dbfs=0.0)
            with self.assertRaises(ValueError):
                write_stimulus(path, duration_seconds=0.0)


if __name__ == "__main__":
    unittest.main()

import unittest

from audio_route_sim import route_audio


class AudioRouteSimulationTests(unittest.TestCase):
    def setUp(self) -> None:
        self.deck_a = [(0.2, -0.2), (0.4, -0.4)]
        self.deck_b = [(-0.3, 0.3), (-0.5, 0.5)]

    def test_left_endpoint_routes_a_to_master_and_b_to_cue(self) -> None:
        master, cue = route_audio(
            self.deck_a,
            self.deck_b,
            crossfader=0.0,
            master_gain=1.0,
            cue_source="B",
            cue_gain=1.0,
        )

        self.assertEqual(master, self.deck_a)
        self.assertEqual(cue, self.deck_b)

    def test_right_endpoint_routes_b_to_master_and_a_to_cue(self) -> None:
        master, cue = route_audio(
            self.deck_a,
            self.deck_b,
            crossfader=1.0,
            master_gain=1.0,
            cue_source="A",
            cue_gain=1.0,
        )

        self.assertEqual(master, self.deck_b)
        self.assertEqual(cue, self.deck_a)

    def test_master_controls_do_not_change_cue(self) -> None:
        _, cue_at_left = route_audio(
            self.deck_a,
            self.deck_b,
            crossfader=0.0,
            master_gain=0.0,
            cue_source="B",
            cue_gain=0.75,
        )
        _, cue_at_right = route_audio(
            self.deck_a,
            self.deck_b,
            crossfader=1.0,
            master_gain=1.0,
            cue_source="B",
            cue_gain=0.75,
        )

        self.assertEqual(cue_at_left, cue_at_right)

    def test_cue_controls_do_not_change_master(self) -> None:
        master_a, _ = route_audio(
            self.deck_a,
            self.deck_b,
            crossfader=0.25,
            master_gain=0.6,
            cue_source="A",
            cue_gain=0.0,
        )
        master_b, _ = route_audio(
            self.deck_a,
            self.deck_b,
            crossfader=0.25,
            master_gain=0.6,
            cue_source="B",
            cue_gain=1.0,
        )

        self.assertEqual(master_a, master_b)

    def test_center_crossfader_blends_both_decks_linearly(self) -> None:
        master, _ = route_audio(
            self.deck_a,
            self.deck_b,
            crossfader=0.5,
            master_gain=1.0,
            cue_source="A",
            cue_gain=1.0,
        )

        expected = [(-0.05, 0.05), (-0.05, 0.05)]
        for actual_frame, expected_frame in zip(master, expected, strict=True):
            for actual_sample, expected_sample in zip(
                actual_frame, expected_frame, strict=True
            ):
                self.assertAlmostEqual(actual_sample, expected_sample)

    def test_invalid_controls_and_mismatched_decks_are_rejected(self) -> None:
        with self.assertRaises(ValueError):
            route_audio(
                self.deck_a,
                self.deck_b,
                crossfader=1.1,
                master_gain=1.0,
                cue_source="A",
                cue_gain=1.0,
            )

        with self.assertRaises(ValueError):
            route_audio(
                self.deck_a,
                self.deck_b[:1],
                crossfader=0.5,
                master_gain=1.0,
                cue_source="A",
                cue_gain=1.0,
            )


if __name__ == "__main__":
    unittest.main()

"""`speech`: where speech is, from a level envelope alone. The envelope here is built by hand, so every expected stretch is worked from the rule in the docstring rather than read back from the code."""

from __future__ import annotations

import pytest

from video import speech


def envelope(*runs: tuple[float, int]) -> list[float]:
    """(level in dBFS, samples) runs, one sample per 10 ms."""
    return [level for level, n in runs for _ in range(n)]


# 5 s at 10 ms: room tone at -60, loud speech at -20 with a 0.1 s dip to -50, and quieter speech at -40.
# Sorted, 360 samples sit at -60, 10 at -50, 40 at -40 and 90 at -20: the 10th percentile (index 49) is -60 and the 95th (index 474) is -20, so the threshold is -60 + 0.3 x 40 = -48.
ROOM = envelope((-60, 100), (-20, 50), (-50, 10), (-20, 40), (-60, 100), (-40, 40), (-60, 160))


def test_a_stretch_above_the_threshold_is_speech_and_a_short_dip_does_not_split_it():
    """The dip lasts 10 samples, shorter than the 0.12 s join; the quieter -40 stretch is above -48, so it counts too."""
    assert speech.spans(ROOM, 0.01) == [pytest.approx((1.0, 2.0)), pytest.approx((3.0, 3.4))]


def test_measured_also_says_how_long_the_sound_runs():
    found, seconds = speech.measured(ROOM)
    assert found == speech.spans(ROOM, speech.MEASURE_HOP) and seconds == pytest.approx(5.0)


def test_a_dip_as_long_as_the_join_splits_the_stretch():
    split = envelope((-60, 100), (-20, 50), (-50, 12), (-20, 40), (-60, 300))
    assert speech.spans(split, 0.01) == [pytest.approx((1.0, 1.5)), pytest.approx((1.62, 2.02))]


def test_a_level_too_flat_to_tell_speech_from_room_tone_gives_nothing():
    """Less than 6 dB between the floor and the speech level."""
    assert speech.spans(envelope((-60, 100), (-56, 100)), 0.01) == []
    assert speech.spans([], 0.01) == []


def test_digital_silence_does_not_drag_the_floor_below_minus_70():
    """A floor of -100 (digital silence) would put the threshold at -76 and count the -68 hiss as speech; floored at -70 the threshold is -55."""
    assert speech.spans(envelope((-100, 300), (-68, 100), (-20, 100)), 0.01) == [pytest.approx((4.0, 5.0))]

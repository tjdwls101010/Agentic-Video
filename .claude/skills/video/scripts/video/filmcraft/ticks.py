"""FilmCraft's unit of time: integer ticks, 254 016 000 000 a second. Everything filmcraft-cli reads or writes counts in ticks; the rest of the skill works in seconds, so the unit stops in this package."""

from __future__ import annotations

from fractions import Fraction

TICKS_PER_SECOND = 254_016_000_000


def ticks(seconds: float | Fraction) -> int:
    return round(Fraction(seconds) * TICKS_PER_SECOND)


def seconds(t: int) -> Fraction:
    """Exact: a tick count read back as seconds loses nothing, so frame arithmetic on it lands where FilmCraft's does."""
    return Fraction(t, TICKS_PER_SECOND)

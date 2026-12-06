"""Time at a frame rate: frames at a rational rate, SMPTE timecode, and seconds read exactly. Times are held on an exact grid of 1/254 016 000 000 s, on which the frame boundaries of every common rate (23.976 to 120) fall on whole steps; a frame holds the instants from its start to the next frame's, and a frame starts at the first grid instant at or after its rational boundary, so `frame_of_seconds(start_of(f)) == f` at every rate. FilmCraft counts in the same unit, so its times land on the grid as they are."""

from __future__ import annotations

import re
from dataclasses import dataclass
from fractions import Fraction

_TC = re.compile(r"^(\d+):(\d{2}):(\d{2})([:;])(\d{2,3})$")

_GRID = 254_016_000_000  # steps a second


def exact(seconds: float | Fraction) -> Fraction:
    """The grid instant nearest `seconds`: a float such as 1.001, which binary cannot hold, becomes the instant it names."""
    return Fraction(round(Fraction(seconds) * _GRID), _GRID)


@dataclass(frozen=True)
class Rate:
    num: int
    den: int = 1

    @classmethod
    def parse(cls, text: str) -> "Rate":
        """`30000/1001`, `29.97`, `30`: decimal NTSC spellings map to their exact x/1001 rate."""
        if "/" in text:
            n, d = text.split("/", 1)
            return cls(int(n), int(d))
        f = float(text)
        for n in (24000, 30000, 60000, 120000):
            if abs(f - n / 1001) < 0.005:
                return cls(n, 1001)
        fr = Fraction(text).limit_denominator(1001)
        return cls(fr.numerator, fr.denominator)

    @property
    def fps(self) -> Fraction:
        return Fraction(self.num, self.den)

    def label(self) -> str:
        if self.den == 1:
            return str(self.num)
        return f"{self.num / self.den:.3f}".rstrip("0").rstrip(".")

    def frame_of_seconds(self, s: float | Fraction) -> int:
        """The frame holding the instant `s` seconds in."""
        return (round(Fraction(s) * _GRID) * self.num) // (_GRID * self.den)

    def start_of(self, frame: int) -> Fraction:
        """The first instant of `frame`, exactly."""
        n = frame * _GRID * self.den
        return Fraction(-((-n) // self.num), _GRID)

    def seconds_of(self, frame: int) -> float:
        return float(self.start_of(frame))

    def middle_of(self, frame: int) -> float:
        """The instant halfway through `frame`, as float seconds that cannot round into a neighbour."""
        a, b = self.start_of(frame), self.start_of(frame + 1)
        return (a.numerator * (_GRID // a.denominator) + b.numerator * (_GRID // b.denominator)) / 2 / _GRID

    @property
    def timecode_base(self) -> int:
        """Frames counted per timecode second: 30 for 29.97, 24 for 23.976."""
        return -((-self.num) // self.den)

    @property
    def supports_drop_frame(self) -> bool:
        return self.den == 1001 and self.timecode_base % 30 == 0

    def timecode(self, frame: int, drop: bool = False) -> str:
        """`HH:MM:SS:FF`, or `HH:MM:SS;FF` drop-frame (SMPTE 12M: skip the first 2 numbers per 30 of base each minute except every tenth)."""
        base = self.timecode_base
        sign = "-" if frame < 0 else ""
        frame = abs(frame)
        sep = ":"
        if drop and self.supports_drop_frame:
            sep = ";"
            d = 2 * (base // 30)
            per_min = base * 60 - d
            per_10 = per_min * 10 + d
            tens, rem = divmod(frame, per_10)
            frame += d * 9 * tens + (d * ((rem - d) // per_min) if rem > d else 0)
        ff = frame % base
        total = frame // base
        return f"{sign}{total // 3600:02d}:{total // 60 % 60:02d}:{total % 60:02d}{sep}{ff:02d}"

    def frame_of_timecode(self, text: str, drop: bool = False) -> int:
        """The frame a `HH:MM:SS:FF` (or drop-frame `HH:MM:SS;FF`) label names; a `;` reads as drop-frame on rates that support it, as does `drop`. Raises ValueError for anything else."""
        m = _TC.match(text.strip())
        if not m:
            raise ValueError(f"not a timecode: {text!r}")
        h, mi, s, sep, f = m.groups()
        h, mi, s, f = int(h), int(mi), int(s), int(f)
        base = self.timecode_base
        frames = ((h * 60 + mi) * 60 + s) * base + f
        if (drop or sep == ";") and self.supports_drop_frame:
            d = 2 * (base // 30)
            minutes = h * 60 + mi
            frames -= d * (minutes - minutes // 10)
        return frames

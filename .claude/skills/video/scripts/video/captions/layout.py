"""Words with times → caption cues: where each cue ends (a least-cost search over word boundaries), how its text splits into lines, and when it shows. Pure; widths come in as a `fits(line)` predicate."""

from __future__ import annotations

import bisect
import math
from dataclasses import dataclass, replace
from fractions import Fraction
from typing import Callable

from video.subrip import Cue
from video.timecode import TICKS_PER_SECOND, ticks

from .rules import Rules, chars, clean_line, is_clause_end, is_sentence_end, units


@dataclass
class Word:
    text: str
    start: float
    end: float
    speaker: str | None = None
    clip: int | None = None
    group: int = 0


Fits = Callable[[str], bool]

HARD_PAUSE = 1.5
CUE_COST = 3.0


def _boundary_cost(ws: list[Word], j: int, rules: Rules) -> float:
    """Cost of ending a cue after word j (0-based)."""
    w, nxt = ws[j], ws[j + 1]
    if is_sentence_end(w.text):
        return 0.0
    gap = nxt.start - w.end
    cost = 6.0
    if is_clause_end(w.text, nxt.text, rules):
        cost = 2.0
    if gap >= 0.3 or (w.clip is not None and nxt.clip != w.clip):
        cost = min(cost, 1.0)
    return cost


def _hard(ws: list[Word], j: int) -> bool:
    w, nxt = ws[j], ws[j + 1]
    return w.speaker != nxt.speaker or w.group != nxt.group or nxt.start - w.end >= HARD_PAUSE


def split_lines(texts: list[str], rules: Rules, fits: Fits) -> tuple[list[str], float] | None:
    """Best 1- or 2-line layout of these words, with its cost; None when no split fits."""
    one = clean_line(" ".join(texts), rules.keep_end_punct)
    if units(one) <= rules.max_units and fits(one):
        return [one], 0.0
    if rules.lines < 2 or len(texts) < 2:
        return None
    best = None
    for k in range(1, len(texts)):
        top, bottom = clean_line(" ".join(texts[:k]), rules.keep_end_punct), clean_line(" ".join(texts[k:]), rules.keep_end_punct)
        ut, ub = units(top), units(bottom)
        if ut > rules.max_units or ub > rules.max_units or not fits(top) or not fits(bottom):
            continue
        quality = 0.0 if is_sentence_end(texts[k - 1]) else 0.5 if is_clause_end(texts[k - 1], texts[k], rules) else 2.0
        balance = 1.0 + (ut - ub) * 0.15 if ut > ub else (ub - ut) * 0.05
        cost = quality + balance
        if best is None or cost < best[1]:
            best = ([top, bottom], cost)
    return best


def _cue_cost(ws: list[Word], i: int, j: int, rules: Rules, fits: Fits):
    """Cost of words i..j (inclusive) as one cue, with its lines; None when it cannot be one cue."""
    if any(_hard(ws, k) for k in range(i, j)):
        return None
    dur = ws[j].end - ws[i].start
    if j > i and dur > rules.max_s:
        return None
    laid = split_lines([w.text for w in ws[i:j + 1]], rules, fits)
    if laid is None:
        if j > i:
            return None
        laid = ([clean_line(ws[i].text, rules.keep_end_punct)], 10.0)  # one word too long for a line: unavoidable, reported later
    lines, cost = laid
    cost += CUE_COST + 4.0 * sum(1 for k in range(i, j) if is_sentence_end(ws[k].text))
    speed = chars(lines) / max(dur, 1e-3)
    if speed > rules.cps:
        cost += min(speed - rules.cps, 20.0) * 0.5
    if j + 1 < len(ws):
        cost += _boundary_cost(ws, j, rules)
    return cost, lines


def group(ws: list[Word], rules: Rules, fits: Fits) -> list[tuple[int, int, list[str]]]:
    n = len(ws)
    best = [math.inf] * (n + 1)
    back: list[tuple[int, list[str]] | None] = [None] * (n + 1)
    best[0] = 0.0
    for j in range(1, n + 1):
        for i in range(j - 1, -1, -1):
            if j - 1 > i and ws[j - 1].end - ws[i].start > rules.max_s:
                break
            r = _cue_cost(ws, i, j - 1, rules, fits)
            if r is None:
                if any(_hard(ws, k) for k in range(i, j - 1)):
                    break
                continue
            c = best[i] + r[0]
            if c < best[j]:
                best[j], back[j] = c, (i, r[1])
    out = []
    j = n
    while j > 0:
        i, lines = back[j]
        out.append((i, j - 1, lines))
        j = i
    return out[::-1]


def time_cues(ws: list[Word], groups, rules: Rules, fps: Fraction, caps: dict[int, tuple[float, float]] | None = None) -> list[Cue]:
    """Frame-aligned times: a cue starts on its first word and stays up long enough to read (and at least `min_s`), but not past the next cue less a small gap. With `caps` ({group: (start, end)}), a cue starts on the first frame inside its group's span and ends by its last; a span holding no whole frame still gets one, and `violations` reports it as short."""
    f = float(fps)
    starts = []
    for i, _, _ in groups:
        s = math.floor(ws[i].start * f + 1e-6)
        if caps and ws[i].group in caps:
            s = max(s, math.ceil(caps[ws[i].group][0] * f - 1e-6))
        if starts and s <= starts[-1]:
            s = starts[-1] + 1
        starts.append(s)
    cues = []
    for k, (i, j, lines) in enumerate(groups):
        s = starts[k]
        want = max(ws[j].end, s / f + chars(lines) / rules.cps, s / f + rules.min_s)
        want = min(want, s / f + rules.max_s)
        e = math.ceil(want * f - 1e-6)
        if k + 1 < len(groups):
            nxt = starts[k + 1]
            if e > nxt - rules.gap_frames or nxt - e < round(rules.close_gap_s * f):
                e = nxt - rules.gap_frames
        if caps and ws[j].group in caps:
            e = min(e, math.floor(caps[ws[j].group][1] * f + 1e-6))
        e = max(e, s + 1)
        cues.append(Cue(s / f, e / f, lines))
    return cues


def linger(cues: list[Cue], speech_ends: list[float | None], rules: Rules, fps) -> list[Cue]:
    """Each cue's end, never its start, lines or count: it stays up `linger_s` after `speech_ends[k]` (its speech's end, None for a cue with none of its own), and when that leaves less than `close_gap_s` before the next cue it runs on to `gap_frames` before it; never past `max_s` from its start or `gap_frames` before the next cue, and never earlier than it was. Cues in start order, on whole frames of `fps`; applying it again with the same speech ends changes nothing."""
    if rules.linger_s <= 0:
        return list(cues)
    f = float(Fraction(fps))
    close = round(rules.close_gap_s * f)
    out = []
    for k, c in enumerate(cues):
        if speech_ends[k] is None:
            out.append(c)
            continue
        s, e = round(c.start * f), round(c.end * f)
        span = rules.max_s * f  # inf for a huge --max, as target is for a huge --linger: an end left inf is make's to refuse
        hi = s + math.floor(span + 1e-6) if math.isfinite(span) else math.inf
        target = (speech_ends[k] + rules.linger_s) * f
        want = max(e, math.ceil(target - 1e-6) if target < hi else hi)
        if k + 1 < len(cues):
            nxt = round(cues[k + 1].start * f)
            hi = min(hi, nxt - rules.gap_frames)
            if nxt - want < close:
                want = nxt - rules.gap_frames
        new = min(want, hi)
        out.append(replace(c, end=new / f) if new > e else c)
    return out


def _without_short_turns(ws: list[Word], min_s: float) -> list[Word]:
    """A speaker turn shorter than the shortest cue cannot be a caption of its own, so its words take the speaker before them (the one after, for the very first turn) and the turn stops being a boundary. A longer turn stays one, even a brief real answer."""
    turns: list[list[Word]] = []
    for w in ws:
        if turns and turns[-1][-1].speaker == w.speaker:
            turns[-1].append(w)
        else:
            turns.append([w])
    if len(turns) < 2:
        return ws
    out: list[Word] = []
    for k, turn in enumerate(turns):
        short = turn[-1].end - turn[0].start < min_s - 1e-6
        speaker = turn[0].speaker if not short else out[-1].speaker if out else turns[1][0].speaker
        out += [replace(w, speaker=speaker) for w in turn]
    return out


def _timed(words: list[Word], rules: Rules, fps, fits: Fits | None = None, caps: dict[int, tuple[float, float]] | None = None) -> tuple[list[Cue], list[float]]:
    """The cues `layout` makes before `linger`, with the end of each cue's own speech (its last word's end)."""
    ws = sorted((w for w in words if w.text.strip()), key=lambda w: (w.start, w.end))
    if not ws:
        return [], []
    ws = _without_short_turns(ws, rules.min_s)
    fits = fits or (lambda line: True)
    groups = group(ws, rules, fits)
    return time_cues(ws, groups, rules, Fraction(fps), caps), [max(w.end for w in ws[i:j + 1]) for i, j, _ in groups]


def layout(words: list[Word], rules: Rules, fps, fits: Fits | None = None, caps: dict[int, tuple[float, float]] | None = None) -> list[Cue]:
    """Cues from words, each staying up after its speech as `linger` says; with `caps` (spans the cues must stay inside) they end as timed."""
    cues, speech_ends = _timed(words, rules, fps, fits, caps)
    return cues if caps is not None else linger(cues, speech_ends, rules, fps)


def _own_lines(cue: Cue, rules: Rules, fits: Fits) -> list[str] | None:
    """The lines this cue was written with, when they and its time already meet the rules; None when it has to be laid out again."""
    lines = [clean_line(line, rules.keep_end_punct) for line in cue.lines]
    if len(lines) > rules.lines or cue.end - cue.start > rules.max_s + 1e-6:
        return None
    return lines if all(line and units(line) <= rules.max_units and fits(line) for line in lines) else None


def _frame_time(t: float, f: float) -> float:
    """SubRip holds whole milliseconds, so a time within half of one of a frame is that frame."""
    nearest = round(t * f) / f
    return nearest if abs(t - nearest) <= 0.0005 + 1e-9 else t


def relayout(cues: list[Cue], rules: Rules, fps, fits: Fits | None = None) -> list[Cue]:
    """Cues written elsewhere (a translation): one that already meets the rules keeps its lines, and any other is laid out again with its words sharing its time in proportion to their length. Every new cue stays inside the old cue it came from, on whole frames (a cue too short to read is reported, not stretched)."""
    return _relayout_with_sources(cues, rules, fps, fits)[0]


def _relayout_with_sources(cues: list[Cue], rules: Rules, fps, fits: Fits | None = None) -> tuple[list[Cue], list[int]]:
    """`relayout`'s cues, with the index in `cues` of the cue each came from."""
    fits = fits or (lambda line: True)
    words: list[Word] = []
    groups: list[tuple[int, int, list[str]]] = []
    caps: dict[int, tuple[float, float]] = {}
    order = sorted(range(len(cues)), key=lambda k: cues[k].start)
    for g, c in enumerate(cues[k] for k in order):
        c = replace(c, start=_frame_time(c.start, float(fps)), end=_frame_time(c.end, float(fps)))
        caps[g] = (c.start, c.end)
        toks = [tok for tok in " ".join(c.lines).split() if clean_line(tok, rules.keep_end_punct)]
        if not toks:
            continue
        weights = [max(units(t), 0.5) for t in toks]
        total, t = sum(weights), c.start
        own: list[Word] = []
        for tok, wgt in zip(toks, weights):
            d = (c.end - c.start) * wgt / total
            own.append(Word(tok, t, t + d, group=g))
            t += d
        lines = _own_lines(c, rules, fits)
        laid = [(0, len(own) - 1, lines)] if lines else group(own, rules, fits)
        groups += [(len(words) + i, len(words) + j, ls) for i, j, ls in laid]
        words += own
    groups.sort(key=lambda laid: words[laid[0]].start)  # source cues can overlap, and time_cues keeps starts in order
    return time_cues(words, groups, rules, Fraction(fps), caps), [order[words[i].group] for i, _, _ in groups]


def _speech_ends(cues: list[Cue], laid: list[int], speech: list[Word]) -> list[float | None]:
    """For cues `relayout` laid out from `cues` (`laid[n]`: the index in `cues` of the one cue n came from), the end of each source cue's speech: the latest end of a word starting within its written time, half a millisecond early included as SubRip rounds to milliseconds. Only the last cue from each source gets it; the earlier pieces of a cue laid out again already end at the next piece, and get None."""
    # 성진: times arrive as float seconds, exact to the tick for the first two hours or so and possibly a tick off after that, at the window's very edge; carry SubRip milliseconds and transcript ticks through Cue and TranscriptWord if an exact edge ever matters there.
    by_start = sorted(speech, key=lambda w: w.start)
    starts = [ticks(w.start) for w in by_start]  # whole ticks, as the transcript holds them, so the window's edges compare exactly
    half_ms = TICKS_PER_SECOND // 2000
    ends = []
    for c in cues:
        lo, hi = bisect.bisect_left(starts, ticks(c.start) - half_ms), bisect.bisect_left(starts, ticks(c.end))
        ends.append(max((w.end for w in by_start[lo:hi]), default=None))
    last = {src: n for n, src in enumerate(laid)}
    return [ends[src] if last[src] == n else None for n, src in enumerate(laid)]


def violations(cues: list[Cue], rules: Rules, fits: Fits | None = None) -> list[dict]:
    out = []
    for n, c in enumerate(cues, 1):
        dur = c.end - c.start
        speed = chars(c.lines) / max(dur, 1e-6)
        if speed > rules.cps + 1e-9:
            out.append({"cue": n, "kind": "cps", "value": round(speed, 1), "text": " / ".join(c.lines)})
        if dur < rules.min_s - 1e-6:
            out.append({"cue": n, "kind": "short", "value": round(dur, 3), "text": " / ".join(c.lines)})
        if len(c.lines) > rules.lines or any(units(l) > rules.max_units or (fits is not None and not fits(l)) for l in c.lines):
            out.append({"cue": n, "kind": "long_line", "value": max(units(l) for l in c.lines), "text": " / ".join(c.lines)})
    return out

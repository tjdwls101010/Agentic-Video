"""The entry point's protocol shared by every command: one JSON document on stdout whatever happens, the exit codes the root `--help` defines, and an earlier result never overwritten by a later call."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from support import TICKS, fc, make_av, needs_ffmpeg, needs_filmcraft, skill


def transcript(path: Path) -> Path:
    words = [{"text": t, "start": round(a * TICKS), "end": round(b * TICKS)} for t, a, b in (("Hello", 1.0, 1.4), ("there.", 1.5, 2.0))]
    path.write_text(json.dumps({"id": "transcript.set", "params": {"item": None, "transcript": {"language": "en", "source": "t", "speakers": [], "words": words}}}) + "\n")
    return path


def test_an_output_that_cannot_be_written_is_reported_as_json_with_exit_1(tmp_path):
    """/dev/null is a file, so nothing can be made under it: the system refuses, not the command line."""
    code, out, raw, err = skill("captions", "--transcript", str(transcript(tmp_path / "t.jsonl")), "--out", "/dev/null/c.srt", cwd=tmp_path)
    assert code == 1 and out is not None, raw + err
    assert "/dev/null" in out["error"] and "Traceback" not in err   # names the path the system refused (here the folder that cannot be made)

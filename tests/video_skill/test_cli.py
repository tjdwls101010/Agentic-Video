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


def kept(path: Path) -> Path:
    path.write_text("an earlier result\n")
    return path


@needs_ffmpeg
@pytest.mark.parametrize("command", ["captions", "waveform", "frames"])
def test_an_existing_out_is_refused_and_left_as_it_was(tmp_path, command):
    """What an earlier call returned stays what it names: a SubRip the user corrected, a sheet already read."""
    movie = make_av(tmp_path / "m.mp4", 3, rate="30", size="320x180")
    args = {"captions": ["captions", "--transcript", str(transcript(tmp_path / "t.jsonl")), "--out", str(kept(tmp_path / "c.srt"))],
            "waveform": ["waveform", str(movie), "--at", "0.5-2", "--out", str(kept(tmp_path / "w.png"))],
            "frames": ["frames", "--media", str(movie), "--at", "1", "--out", str(kept(tmp_path / "f.png"))]}[command]
    code, out, raw, err = skill(*args, cwd=tmp_path)
    assert code == 2 and "already exists" in out["error"] and out["help"].endswith(f"{command} --help"), raw + err
    assert Path(args[args.index("--out") + 1]).read_text() == "an earlier result\n"


@needs_filmcraft
@needs_ffmpeg
def test_an_existing_timeline_detail_is_refused(tmp_path):
    make_av(tmp_path / "m.mp4", 2, rate="30", size="320x180")
    p = tmp_path / "p.fcproj"
    fc("--save-as", str(p), "import", str(tmp_path / "m.mp4"), cwd=tmp_path)
    fc("--save", "exec", "file.newSequenceFromClip", '{"items":[1]}', project=p, cwd=tmp_path)
    code, out, raw, err = skill("timeline", "--project", str(p), "--out", str(kept(tmp_path / "d.json")), cwd=tmp_path)
    assert code == 2 and "already exists" in out["error"] and (tmp_path / "d.json").read_text() == "an earlier result\n"
    code, out, raw, err = skill("timeline", "--project", str(p), "--out", str(tmp_path / "d2.json"), cwd=tmp_path)
    assert code == 0 and (tmp_path / "d2.json").exists()   # control: a new name is written


@needs_ffmpeg
@pytest.mark.parametrize("sibling", ["x.txt", "x.review.json"])
def test_transcribe_refuses_before_recognising_when_a_sibling_it_writes_exists(tmp_path, sibling):
    """`transcribe` writes X.jsonl, X.txt, sometimes X.review.json and the raw reply; any of them already there may hold the user's corrections."""
    movie = make_av(tmp_path / "m.mp4", 12, rate="30", size="320x180")   # the fixture's words run to about 10 s
    fixture = Path(__file__).parent / "fixtures/say_ko.scribe.json"
    code, out, raw, err = skill("transcribe", str(movie), "--out", str(tmp_path / "x.jsonl"), "--from-json", str(fixture), "--snap", "off", cwd=tmp_path)
    assert code == 0, raw + err   # control: from a clean folder it writes
    for f in tmp_path.glob("x.*"):
        f.unlink()
    kept(tmp_path / sibling)
    code, out, raw, err = skill("transcribe", str(movie), "--out", str(tmp_path / "x.jsonl"), "--from-json", str(fixture), "--snap", "off", cwd=tmp_path)
    assert code == 2 and sibling in out["error"] and not (tmp_path / "x.jsonl").exists()
    assert (tmp_path / sibling).read_text() == "an earlier result\n"


@needs_ffmpeg
@pytest.mark.parametrize("args, flag", [(["--engine", "local", "--diarize"], "--diarize"), (["--engine", "local", "--no-zdr"], "--no-zdr"),
                                        (["--from-json", "RAW", "--chunk", "5"], "--chunk")])
def test_transcribe_refuses_openrouter_only_flags_with_another_source(tmp_path, args, flag):
    """Only OpenRouter receives a request, so a flag that shapes the request means nothing to Whisper here or to a reply read again; nothing is written."""
    movie = make_av(tmp_path / "m.mp4", 2, rate="30", size="320x180")
    args = [str(Path(__file__).parent / "fixtures/say_ko.scribe.json") if a == "RAW" else a for a in args]
    code, out, raw, err = skill("transcribe", str(movie), "--out", str(tmp_path / "x.jsonl"), *args, cwd=tmp_path)
    assert code == 2 and flag in out["error"] and "openrouter" in out["error"] and not list(tmp_path.glob("x.*"))

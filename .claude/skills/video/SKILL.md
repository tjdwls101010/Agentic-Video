---
name: video
description: >-
  Make and edit video with FilmCraft, the open-source Premiere-style editor installed locally, driven through `filmcraft-cli` headless or in the running app: cuts and transcript-based edits, vertical Shorts/Reels/TikTok, montages, titles, sound effects, audio mix and loudness, color, a blur or mosaic that follows a face, QC-checked exports, and handoff to Premiere or Resolve. Speech becomes word-timed transcripts and captions, with or without an edit, from Whisper on this machine or a model through OpenRouter. Graphics and motion graphics are designed in code (HTML/CSS/SVG/Canvas, with sound from Web Audio) or as FilmCraft's own text and shapes, and rendered onto the edit. Use whenever the user wants a video cut, transcribed, captioned, reframed, graded, mixed, given graphics or exported, or brings a FilmCraft project or a .fcproj to work on. Triggers include: 영상 편집, 컷편집, 자막, 전사, 받아쓰기, 화자 구분, SRT, 쇼츠, 릴스, 몽타주, 모션 그래픽, 타이틀, 효과음, 색보정, 모자이크, 내보내기, .fcproj, FilmCraft. Not for downloading a video or summarizing one as text, still images such as thumbnails or posters, slide decks, or developing FilmCraft's own source code.
allowed-tools:
  - Bash(filmcraft-cli *)
  - Bash(uv run "${CLAUDE_SKILL_DIR}/scripts/cli.py" *)
  - Bash(ffprobe *)
  - Bash(ffmpeg -i * -c copy -movflags +faststart *)
---

# Making video with FilmCraft

`filmcraft-cli commands <filter>` and `filmcraft-cli describe <id>` own FilmCraft's commands and parameters. This skill holds what those do not say, and tools FilmCraft lacks, called as `uv run "${CLAUDE_SKILL_DIR}/scripts/cli.py" <tool> …`; its `--help` lists them and each `<tool> --help` owns its numbers, outputs and exit codes. `doctor` says what blocks them on this machine. A CLI newer than its app saves a newer schema without a warning, and the user meets it later, when the app refuses the project.

## The pieces and their record

- `${CLAUDE_SKILL_DIR}/data/`, when it exists, is the user's record of earlier pieces: each one's project, the pages in its `graphics/` and the exported video are what they chose, so it is where their taste can be read. An earlier piece shows what that piece needed, not a rule for the next one.
- By the user's convention a new piece goes in `data/<piece>/` unless they name another folder, and every piece has the same shape, which is how a later session finds its way in: the project and its deliverables at the root; `assets/` for material brought in, copied in with `cp -c` (a clone on the same volume, so gigabytes of footage are not written twice); `graphics/` for pages and their renders; `etc/` for the rest worth keeping, such as tool outputs, transcripts and caption drafts; throwaway files such as frame sheets are not kept. A file written elsewhere on the user's machine is one they did not ask for and will not find, and one in `/tmp` may be unreadable in a restricted session.
- FilmCraft stores media by absolute path, so a piece opens in place; moved elsewhere, FilmCraft reports the media offline and refuses to render until `media.autoRelink` reconnects it (`media.findMissing` lists what is missing). `FilmCraft Previews/` beside a saved project is FilmCraft's render cache, and the empty `.<name>.lock` beside it is filmcraft-cli's: neither is an output.

## What costs more to undo

- Which segments a highlight or summary keeps: what matters in it is something the user knows and the footage does not. A list of candidate segments is read in a moment, while captions, graphics and a mix built on a rejected selection are redone.
- Saving over a project you were handed: `--save` has no undo across calls.
- Rebuilding a project from a script: it throws away everything done to the project since, the user's own edits in the app included.
- A download stays on the user's machine, outside the piece: `transcript.downloadModel` fetches a model this FilmCraft build cannot use, and the local Whisper engine fetches a large one on first use.

## Headless or the running app

- Headless calls (`filmcraft-cli --project P.fcproj --save …`) change the file on disk and show nothing on screen; the running app (bridge) shows each change to whoever is watching. Headless has no autosave: what a call did without `--save` is gone when it ends.
- A project open in the app and changed on disk is overwritten by whichever saves later, losing the other's changes. Working headless does not rule it out, since the user may have the project open, and the file on disk can lag the app's unsaved edits.

## Working in the running app

When: the user wants to watch or work along, or the project is open in the app.

- `nc -z 127.0.0.1 9876` tells whether the app is listening. Only a fresh launch takes arguments, so `open -a FilmCraft --args --control 9876` opens the port only when the app is not running, and quitting it discards its unsaved edits. The project's `filmcraft` MCP server appears once approved at session start.
- Commands go through `filmcraft-cli --bridge 127.0.0.1:9876 …`. `render` is headless only; in the app, MCP `render_frame {seconds}` draws one frame.
- `--save` or `file.save` on a project that has no path opens a macOS save dialog, and every request then times out after 60 s with no reason given; only Cancel in that dialog frees it. `file.saveAs {path}` saves without the dialog.
- A project open in the app holds the user's unsaved, half-made edits: saving it over the bridge commits them to their file, and the version they last saved does not come back. The MCP `ui_*` tools move the visible window, so what they send while the user types mixes with the user's input.

## How filmcraft-cli fails quietly

- Every headless call is a fresh session: selection, track targeting and the Source monitor do not carry over, so `clip.speedDuration` and `effects.apply` without `clips` are refused ("no clips selected"), `timeline.razor` without `track` or `clip` cuts every track, and `trim.*` and `source.*` work on a selection and a Source monitor a headless call does not have. A failing line stops a `run` before the project is saved, unless it was given `--keep-going`.
- Unknown keys and unknown CLI options are ignored without an error. A float in `time` (ticks are integers; `seconds` takes a float) or a misspelt key gives `cuts:0`; a misspelt `--bridge` or an unsplit `$OPTS` (zsh does not split) runs on an empty "Untitled" session and exits 0. Success and exit 0 do not mean anything changed; the signs are `cuts:0`, an unchanged `durationFrames`, `path:null`, or a `null` where an id or path belongs.
- `timeline.place` puts a clip's sound on the targeted audio track (A1 by default), overwriting the speech there: pass `"audioTrack": "new"` or a free track. `graphics.newFromFile` leaves the sound out.
- `graphics.*` take `track` as a 0-based index, and a string like `"V2"` is silently ignored. `timecode` ignores the sequence's start timecode; Mark Out includes its frame.
- `clip.speedDuration` without `reverse` turns reverse playback off. Time-remapping keyframes do not render.
- Narration (`tts.*`) has English voices only; Korean text is refused with a message that does not say why.
- Text layers default to Inter, which has no Hangul, so Korean text needs an installed Korean family (`fonts.list`); a render shows whether it drew.
- A HEIC still is refused with a container error that does not name the format.
- Lumetri and FilmCraft-only effects do not travel in a handoff. An FCP7 XML from `file.exportInterchange` reports a native graphic it leaves out but leaves the captions out without a word. Importing an FCP7 XML merges it into the open project and makes its sequence the active one.

## Seeing and hearing the edit

- You cannot play anything. Pictures come from `frames`; sound from `waveform`, which draws its signal and timing, not how it sounds, so how a cut's audio flows stays unverified. `timeline` summarises the edit; `inspect sequence` holds everything and grows with every clip.

## Speech as material

- `transcribe` turns speech into a word-timed transcript. Unless told `--engine local` or reusing a reply with `--from-json`, it sends the audio to OpenRouter and costs money; its `--help` compares the engines and covers correcting and applying the result.
- A transcript's times are a claim about the audio, and nothing in `transcribe` proves them. When a decision turns on timing and there is a reason to doubt it, `waveform` shows the words over the sound.
- `transcript.removeFillers` removes English fillers only unless given a list (Korean ones such as 음, 어, 아, 뭐; markers such as 그러니까 or 이제 are words a speaker may mean), and still reports success. A list removes every word that matches it, whatever the word does in the sentence, so 그 and 저 would turn 그 사람은 into 사람은; a word that only starts with one, such as 그러니까, stays. A filler the engine left out of the transcript cannot be removed this way, and removing pauses first leaves a gap where each filler was.
- `transcript.removePauses` keeps `keepSeconds` on each side of every pause it cuts, snapped inward to whole frames.
- Speaker labels are the engine's clustering and nothing here checks them: a wrong one puts words in someone else's mouth once captions name or colour a speaker.
- `captions` lays lines out to subtitle rules and measures them in the burn-in font. FilmCraft's own ways fail differently: `transcript.createCaptions` runs a short sentence into the next and does not measure width, and `captions.add`/`setTimes` refuse overlaps, while import is lenient.
- `captions` breaks lines by length and cannot tell a phrase, so a break can part a modifier from its noun; corrected in the SubRip and passed back with `--cues`, the lines that fit are kept.

## Where a picture is made

When: a title, lower third, callout, number or chart, how an inserted image is shown, an intro, an effect on the footage itself, or a motion graphic on its own.

Where it is made decides what the user can change later and what can see the footage.

- FilmCraft's native text and shapes stay editable element by element in FilmCraft, are dropped from an FCP7 XML handoff (`file.exportInterchange`), and take repeated test renders to keyframe.
- A page rendered with `graphic` can lay itself out around its text, and changes only by editing its code and rendering again; inside FilmCraft it is a rendered clip that FilmCraft can place, time and filter. `graphic` captures the frames in any order, so each must depend on its time alone: the contract in `graphic --help` (time from `seek` or frozen animations, no wall clock, no CSS transitions, local files only) decides how a page is written, and a page written before reading it may need its timing rewritten.
- A page sees only the files given to it, not the edit underneath it. What works on the footage's own pixels is FilmCraft's: its effects, a blur or mosaic in a mask that follows a subject (`masks.track`), keying, stabilising, and pushing in on the person speaking (Motion); pushing in on one spot of an image shown on screen is movement inside the graphic.
- FilmCraft blends in linear light, so a partly transparent layer looks different over the picture than in a browser or an ffmpeg composite: a dark layer weaker and a light one stronger. A FilmCraft render of the edit shows it.

## Meaning and what covers the frame

- An answer cut away from its question can read as answering something else.
- Added text can land on burned-in subtitles or broadcast supers, and text and faces under the target platform's UI (`frames --overlay <platform>` draws the platforms' estimated UI zones on a vertical frame); moving, covering or restyling either is a choice of style.
- Placement and export follow the sequence's current size and frame rate (`sequence.settings` changes them): converting 60p to 30p throws motion away, and a sequence of another size than the delivery is scaled on export.

## Before you hand something over

- FilmCraft's export checks no platform requirement or `moov` placement, and encoding to AAC can raise the true peak past the mix's; `qc` measures them in the finished file for a target. Passing says nothing about the piece itself, and a file that is not a deliverable for that target (a silent graphic, another size) fails checks that do not apply to it.
- A cut can end a sentence early or join words into something nobody said, and no frame shows it: the final cut's words (`transcript.inspect`), read with what comes before and after them, do, though the transcript itself can be wrong.
- A graphic can look right in its own frame and different over the edit, and one that moves differs entering, at its fullest and leaving: `frames --project` shows it where FilmCraft composites it, from the project as saved (for the app's unsaved state, `frames --help` says how).
- What the user can open and change again is the edit as its `.fcproj` and a graphic as its page. A change ffmpeg makes to picture or sound leaves a file but is recorded in no project, so the user cannot open it to adjust it; the lossless remux `qc` names changes no picture or sound.

## Delivery

- With marks set, an export's default range is In to Out; `range: "entire"` takes everything. A render shows captions, but whether an export burns them or writes a sidecar is set by `burnCaptions` and `captionSidecar`.

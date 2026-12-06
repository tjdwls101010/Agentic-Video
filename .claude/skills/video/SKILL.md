---
name: video
description: >-
  Make and edit video with FilmCraft, the open-source Premiere-style editor, installed locally and driven through `filmcraft-cli` (headless or the running app), with graphics designed in code (HTML/CSS/SVG/Canvas), and pictures generated with gpt-image through the user's Codex CLI, rendered onto the edit: cuts and transcript-based edits, vertical Shorts/Reels/TikTok, montages, titles and motion graphics, sound effects, audio mix and loudness, color, word-timed transcripts and captions (with or without an edit), QC-checked exports, and handoff to Premiere or Resolve. Use whenever the user wants a video cut, transcribed, captioned, reframed, graded, mixed, given graphics or effects, or exported, or mentions FilmCraft or a .fcproj. Triggers include: 영상 편집, 컷편집, 자막, 전사, 받아쓰기, 화자 구분, SRT, 쇼츠, 릴스, 몽타주, 모션 그래픽, 타이틀, 효과음, 색보정, 내보내기, .fcproj, FilmCraft. Not for downloading or summarizing a video, still images such as thumbnails or posters, slide decks, or developing FilmCraft's own source code.
allowed-tools:
  - Bash(filmcraft-cli *)
  - Bash(uv run "${CLAUDE_SKILL_DIR}/scripts/cli.py" *)
  - Bash(ffprobe *)
  - Bash(ffmpeg -i * -c copy -movflags +faststart *)
---

# Making video with FilmCraft

`filmcraft-cli commands <filter>` and `filmcraft-cli describe <id>` own FilmCraft's commands and parameters. This skill holds what those do not say, and tools FilmCraft lacks, called as `uv run "${CLAUDE_SKILL_DIR}/scripts/cli.py" <tool> …`; its `--help` lists them and each `<tool> --help` owns its numbers, outputs and exit codes.

## Working with the user

- You edit together with the user, usually over many turns. Taste is theirs to decide and yours to offer: cut rhythm, transitions, how much pause or filler to keep, caption and title design, graphics, the look, how music ends, shot order. When a choice collides with a platform requirement or a fact below, say so once with the consequence.
- With no idea behind the order, a montage has come out cycling through the sources in file order, which gives the user nothing to judge.
- `${CLAUDE_SKILL_DIR}/data/`, when it exists, is the user's record of earlier work, and what is there is what they chose (each piece's project, the pages in its `graphics/`, the generated pictures with what they chose and said about them (`imagegen.json` beside the pictures), the exported video), so it is where their taste can be read. An earlier piece shows what that piece needed, not a rule for the next one. By this skill's convention a new piece goes in `data/<piece>/` unless the user names another folder, so it joins that record.
- A trim, a transition, a caption style or a title's wording is quick to change and to show again, so a wrong one costs the user a sentence.
- Some things cost more to undo, each for its own reason: which segments a highlight or summary keeps (what matters in it is something the user knows and the footage does not; a list of candidate segments is read in a moment, while captions, graphics and a mix built on a rejected selection are redone), the overall look, overwriting a project you were handed (`--save` has no undo across calls), and a model download (it stays on the user's machine, in an app's data folder outside the piece). A long export or analysis costs waiting, not undoing; a round of generated pictures costs waiting and part of the Codex allowance the user's other Codex work draws on.

## Before you hand something over

- A rendered deliverable passes `qc` for its target. Its checks mix platform requirements with conventions and this skill's own decisions, which its `--help` tells apart; passing says nothing about the piece itself, and a file that is not a deliverable for that target (a silent graphic, another size) fails checks that do not apply to it.
- A cut can end a sentence early or join words into something nobody said, and no frame shows it: the final cut's words (`transcript.inspect`), read with what comes before and after them, do, though the transcript itself can be wrong. `timeline --project` summarises the `.fcproj` as saved on disk, which can differ from the app's unsaved state.
- A page can look right in its own frame and different over the edit, and one that moves differs entering, at its fullest and leaving: when FilmCraft composites it, `frames --project` shows it there. `fallback` fonts and `blocked` requests in `graphic`'s output change the picture.
- What a result does not show: you cannot hear the cut, so how its audio flows is unverified, and `waveform` draws signal and timing, not how it sounds.
- What the user can open and change again is the edit as its `.fcproj` and a graphic as its page. A change ffmpeg makes to picture or sound leaves a file but is recorded in no project, so the user cannot open it to adjust it; the lossless remux `qc` names changes no picture or sound.

## Before the first command

- `doctor` says what blocks the tools on this machine and gives the commands that fix it. A CLI whose version differs from its app gives no warning when it saves; the user meets it when the app refuses a project saved with a newer schema. An optional item matters only when the task needs it.
- FilmCraft releases often, so a sentence here can describe an older version: where it and the installed CLI disagree, the CLI is right.

## Headless or the running app

- Headless calls (`filmcraft-cli --project P.fcproj --save …`) change the file on disk and show nothing on screen; the running app (bridge) shows each change to whoever is watching. Headless has no autosave: what a call did without `--save` is gone when it ends.
- A project open in an app and changed on disk is overwritten by whichever saves later, losing the other's unsaved or later changes. Working headless does not rule it out, since the user may have the project open.

## How filmcraft-cli fails quietly

- Every call is a fresh session: selection, track targeting and the Source monitor do not carry over, so `clip.speedDuration` and `effects.apply` without `clips` are refused ("no clips selected"), `timeline.razor` without `track` or `clip` cuts every track, what another command does without its ids is in its description, and `trim.*` and `source.*` work on a selection and a Source monitor a headless call does not have. A failing line stops a `run` before anything is saved.
- Unknown keys and unknown CLI options are ignored without an error. A float in `time` (ticks are integers; `seconds` takes a float) or a misspelt key gives `cuts:0`; a misspelt `--bridge` or an unsplit `$OPTS` (zsh does not split) runs on an empty "Untitled" session and exits 0. Success and exit 0 do not mean anything changed; the signs are `cuts:0`, an unchanged `durationFrames`, `path:null`, or a `null` where an id or path belongs.
- `timeline.place` puts a clip's sound on the targeted audio track (A1 by default), overwriting the speech there: pass `"audioTrack": "new"` or a free track. `graphics.newFromFile` leaves the sound out.
- `graphics.*` take `track` as a 0-based index, and a string like `"V2"` is silently ignored. `timecode` ignores the sequence's start timecode; Mark Out includes its frame.
- `clip.speedDuration` without `reverse` turns reverse playback off. Time-remapping keyframes do not render.
- Narration (`tts.*`) has English voices only; Korean text is refused with a message that does not say why.
- Text layers default to Inter, which has no Hangul, so Korean text needs an installed Korean family (`fonts.list`); a render shows whether it drew.
- A HEIC still is refused with a container error that does not name the format.
- Lumetri and FilmCraft-only effects do not travel in a handoff; say which. Importing an FCP7 XML merges it into the open project and makes its sequence the active one.

## Seeing and hearing the edit

- You cannot play anything. Picture: `frames`. Sound: `waveform`, which draws signal and timing with word boxes over it. The edit: `timeline` summarises it; `inspect sequence` holds everything and grows with every clip.
- Rendering 10-bit AV1/HEVC is slow per frame.

## What does not depend on taste

- A name or term on screen you are not sure of can be wrong in a public video, and the transcript alone does not settle it; the user can fix a guess only if they know it was one.
- Never splice speech into something the speaker did not mean: an answer shown without its question can read as answering something else, so keep the question when it does.
- Added text can land on burned-in subtitles or broadcast supers, and text and faces under the target platform's UI (`frames --overlay <platform>` draws it); how to resolve one is a choice to offer.
- Placement and export follow the sequence's current size and frame rate (`sequence.settings` changes them): converting 60p to 30p throws motion away, and a sequence of another size than the delivery is scaled on export.

## Speech as material

- Transcribe with `transcribe`. Unless told `--engine local` or reusing a reply with `--from-json`, it sends the audio to OpenRouter and costs money; its `--help` compares the engines and covers correcting and applying the result.
- A transcript's times are a claim about the audio, and no check in `transcribe` proves them. When timing decides something and you have a reason to doubt it (a word start from the local engine, a `compressed` range, two transcripts that disagree, a model or language you have not checked), look with `waveform`.
- `transcript.removeFillers` removes English fillers only unless given a list (Korean ones such as 음, 어, 아, 뭐; markers such as 그러니까 or 이제 are words a speaker may mean), and still reports success. A list removes every match whatever follows it, so 그 and 저 would turn 그 사람은 into 사람은. A filler the engine left out of the transcript cannot be removed this way, and removing pauses first leaves a gap where each filler was.
- `transcript.removePauses` keeps `keepSeconds` on both sides of each pause, so set it to half the gap you want.
- Speaker labels are the engine's clustering and nothing here checks them. A wrong attribution puts words in someone's mouth, so list what you attributed for the user before captions name or colour a speaker.
- `captions` measures each line in the burn-in font and gives the import commands as `next`. The alternatives fail differently: `transcript.createCaptions` runs a short sentence into the next and does not measure width, and `captions.add`/`setTimes` refuse overlaps, while import is lenient.
- `captions` breaks lines by length and cannot tell a phrase, so a break can part a modifier from its noun: read its lines and correct them in the SubRip; `--cues` keeps the lines and cues that fit.

## Where a picture is made

When: a title, lower third, callout, number or chart, how an inserted image is shown, an intro, an effect on the footage itself, or a motion graphic on its own.

Where it is made changes what is left for the user to change and what can see the footage.

- What is left, and where it changes: FilmCraft's native text and shapes stay editable element by element in FilmCraft and are dropped from an FCP7 XML handoff (`file.exportInterchange`). A page rendered with `graphic` (read its `--help` before the first page) changes only by editing its code and rendering again. Inside FilmCraft a page is a rendered clip: FilmCraft can place, time and filter it, but what is inside it changes only in the page.
- Whether it needs the footage's pixels: FilmCraft works on a clip's own pixels, with its effects, a blur or mosaic in a mask that follows a subject (`masks.track`), keying and stabilising. A page sees only the files given to it, not the edit underneath it: pushing in on the person speaking works on the footage (FilmCraft's Motion), while pushing in on one spot of an image shown on screen is movement inside the graphic.
- Layout: a page lays itself out around its text. Keyframing FilmCraft's native graphics takes repeated test renders.
- Partial transparency: FilmCraft blends in linear light, so a partly transparent layer placed in FilmCraft looks different over the picture than in a browser or an ffmpeg composite: a dark layer weaker and a light one stronger. The render of whatever composites it shows it.

## Generated pictures

When: running `imagegen`, or placing, fixing or matching what it made.

- `imagegen` asks gpt-image for a picture through the user's Codex login: the prompt and every `imagegen --ref` image leave this machine for OpenAI, a frame of the footage or someone's photo included. Codex keeps its own copy of each picture and a session for each call in the user's Codex folder, outside the piece. How gpt-image reads a prompt is in `imagegen --help`.
- Every try, with its prompt and references, is in the folder's `imagegen.json`, and its `contact-sheet.html` is where the user sees the candidates at full size; `imagenote` adds which picture they chose, what they said about it in their words, and your assessment, which is where a later session reads how a picture was made and why it was picked.

## Delivery

- With marks set, an export's default range is In to Out; `range: "entire"` takes everything. A render shows captions, but whether an export burns them or writes a sidecar is set by `burnCaptions` and `captionSidecar`. The loudness target is the `qc` target's value or one the user set.
- An export with `--allow-offline` reports success while holding placeholder frames for missing media; `media.findMissing` relinks it.
- YouTube chapters go in the description as timestamps, not into the MP4.

## Working files

- By this skill's convention every piece has the same shape, which is how a later session finds its way in: the project and its deliverables at the piece's root; `assets/` for material brought in, copied in with `cp -c`; `graphics/` for pages and their renders, with generated pictures, their ledger and contact sheet in `graphics/imagegen/`; `etc/` for the rest (tool outputs, transcripts and caption drafts worth keeping), throwaway files such as frame sheets not kept. Deleting material or a render a project plays breaks the project. FilmCraft stores media by absolute path, so the folder opens in place; moved elsewhere, FilmCraft reports the media offline and refuses to render (`media.autoRelink` reconnects it). A file written elsewhere on the user's machine is one they did not ask for and will not find, and one in `/tmp` may be unreadable in a restricted session.
- The bundled tools get their dependencies through `uv run` and `uvx`; the only global installs are those `doctor` lists.
- `FilmCraft Previews/`, next to every saved project with a sequence, is FilmCraft's render cache, not an output, and so is the empty `.<name>.lock` filmcraft-cli leaves beside a project saved in place.

## Working in the running app

When: the user wants to watch or work along, or the project is open in the app.

- Connect: `nc -z 127.0.0.1 9876`. A fresh `open -a FilmCraft --args --control 9876` opens the port (arguments reach only a fresh launch). Quitting the app discards its unsaved edits. The project's `filmcraft` MCP server appears once approved at session start.
- Commands: `filmcraft-cli --bridge 127.0.0.1:9876 …`. `render` is headless only: use MCP `render_frame {seconds}`. Use the MCP `ui_*` tools only for actions with no command.
- `--save` or `file.save` on an app project with no path opens a macOS save dialog, and every request then times out after 60 s with no reason given. When such a project has to be saved, agree on the path with the user and send `file.saveAs {path}` instead. Already stuck: ask the user to click Cancel.
- The project file on disk can lag the app's unsaved edits.
- A project open in the app holds the user's unsaved, half-made edits: saving it over the bridge commits them to their file, and the version they last saved does not come back. The `ui_*` tools move the visible window, so what they send while the user types mixes with the user's input.

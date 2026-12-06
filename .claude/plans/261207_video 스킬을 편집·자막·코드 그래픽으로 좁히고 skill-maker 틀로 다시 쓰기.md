# video 스킬을 편집·자막·코드 그래픽으로 좁히고 skill-maker 틀로 다시 쓰기

## Context

성진은 `.claude/skills/video`를 세 가지 역량으로 좁히려 한다.
1. FilmCraft(`filmcraft-cli`)로 일하는 유능한 영상 제작자.
2. Whisper(로컬)나 OpenRouter로 만드는 단어 시간 전사와 자막.
3. 코드(HTML/CSS/SVG/Canvas)로 만들어 편집 위에 얹는 그래픽·모션 그래픽.

EffectCraft 합성 경로와 gpt-image 생성(`imagegen`/`imagenote`)은 실제로 쓰인 적이 없다. 스킬을 키우고 복잡하게 만들 뿐이라 뺀다. 이미지 생성은 형제 스킬 design의 몫이다.

성진은 남는 SKILL.md와 CLI가 skill-maker 틀(여섯 속성, 「Code the skill bundles」, 「When the skill is done」)을 겉으로만 따르는 것 아닌지 의심했다. 독립 점검 두 곳(GPT·Gemini)과 대조 실행 세 번이 그 의심을 일부 확인했다. 결과에 따라 SKILL.md는 새로 쓰고, CLI와 패키지 트리는 틀에 맞게 고친다. 마지막으로 CONTRIBUTING.md를 더하고 v0.6.0으로 릴리스하며, 저장소 About 설명과 토픽을 채운다.

**구현 세션에게.**
- 코드를 쓰거나 고치기 전에 `coding` 스킬을 연다(성진의 지시).
- SKILL.md를 쓸 때는 `skill-maker` 스킬을 연다.
- 다른 모델 계열의 검토는 `delegate` 스킬로 받는다.
- 커밋·PR·머지는 성진의 CLAUDE.md 「Git 작업 흐름」을 따른다. main에서 브랜치를 따고, PR 하나에 이유 하나, 스쿼시 머지, 한국어 커밋 메시지다. 이 레포에는 PR 템플릿이 없으므로 PR 본문은 `## 무엇을 바꿨나`/`## 왜`/`## 영향`/`## 검증` 넷으로 쓴다.
- 이 계획 파일은 첫 PR에 함께 넣는다. 레포는 `.claude/plans/`를 추적한다(#7).

## 성진이 정한 것 (2026-12-06)

1. **EffectCraft 경로를 완전히 뺀다.** 잃는 것은 영상 픽셀이 필요한 합성이다. 추적한 점에 레이어 붙이기, Object Matte·Roto 매트(사람 뒤로 지나가는 글자), 인터체인지로 받은 편집 위의 합성이 여기에 든다. 성진은 이 손실을 알고 받아들였다. 블러·모자이크 마스크 추적(`masks.track`), 키잉, 안정화는 FilmCraft에 남는다.
2. **`imagegen`/`imagenote`를 뺀다.** video는 design을 이름으로 부르지 않는다(skill-maker: description은 다른 스킬을 부르지 않는다). 성진이 design의 `disable-model-invocation: true`를 직접 지워서(확인함), 모델이 design의 description만 보고 열 수 있다. CLAUDE.md에 연결 줄은 두지 않는다.
3. **SKILL.md는 새로 쓴다.** 테스트로 검증된 FilmCraft 사실 줄은 가져오되, 한 줄씩 다시 판정한다.
4. **`references/`는 만들지 않는다.** 한 갈래에서만 필요한 내용도 SKILL.md에 둔다. 그런 절은 첫 줄을 "When: …"으로 시작해 어느 갈래인지 알린다. 점검 두 곳이 낸 "bridge 절을 references로" 안은 버린다. skill-maker는 분리를 허용("can move")할 뿐 요구하지 않고, 그 절은 9줄 남짓이다. `test_skill_text.py`의 references 금지 테스트는 그대로 둔다.
5. **편집 스타일은 스킬이 정하지 않는다.** 대조 B에서 드러난 네 차이를 성진은 모두 취향으로 판단했다. 방송 이름 슈퍼를 덮는 띠, 타이틀이 짚는 쟁점, 문서 그래픽의 크기, 자막의 위치·색이다. 취향은 `data/`의 이전 작품에 관례로 쌓인다. 스킬은 기능을 포괄적으로 담아 Claude가 알맞은 자리에 쓰게 한다.
6. **OpenRouter 키 파일은 지금 자리에 둔다**(`scripts/video/openrouter/.env`, git 제외). 틀의 "상태는 `data/`에"와 어긋나는 것을 알고 정한 예외다. `data/`는 Obsidian 볼트로 이어진 링크라서, 키를 거기 두면 볼트 동기화에 실려 나간다. 구조 테스트에는 이 파일 하나만 이름으로 허용한다.
7. **Vrew는 스킬에 적지 않는다.** 스킬 이전에 쓰던 도구이고 앞으로 거의 쓰지 않는다.
8. **완료 뒤 처리.**
   - GitHub 릴리스 v0.6.0을 낸다(명령이 빠지므로 minor).
   - `gh repo edit`로 About 설명과 토픽을 채운다. 지금은 둘 다 비어 있다.
   - 한국어 CONTRIBUTING.md를 더한다. PR 템플릿은 더하지 않는다. LICENSE(MIT)는 이미 있다.

## 근거 (출처)

- **사용 기록.** 과거 작품 전체(`data/` → `~/💎Obsidian/🐝Work/🎞️Videos`, `find -L`)에 `.ecproj` 0개, `imagegen.json` 0개, 그래픽 페이지 `.html` 21개가 있다.
- **세션 기록의 `cli.py` 호출 수.** doctor 61, frames 46, captions 42, imagegen 30, timeline 25, qc 21, graphic 18, waveform 12, imagenote 9, transcribe 3. imagegen 호출은 개발 세션에서 나왔다.
- **독립 점검 1차**(GPT `gpt-6.2-sol` medium, Gemini `gemini-4-neon` medium, read-only). 원문은 스크래치패드 `audit-20261206-232200-gpt-audit-480c.txt`·`audit-20261206-232203-gemini-audit-5962.txt`에 있다. 겹친 결론은 아래 각 절에 반영했다.
- **대조 실행.** 스크래치패드 `/private/tmp/claude-501/s/909700002199/scratchpad/`의 `contrast-shorts/`·`contrast-shorts2/`·`contrast-subs/`에 산출물이 있다. 명령은 아래 검증 7의 형태에 `--safe-mode`를 더한 것이다.
  - **A** 쇼츠, 전사 재료 없음: 음성 인식 수단이 없어 멈췄다. 그 과정에서 `transcript.downloadModel`로 이 빌드가 쓸 수 없는 whisper-small을 `~/Library/Application Support/FilmCraft/models/whisper-small`에 내려받았다(930 MB). `transcribe --help`의 "about 290 MB"는 낡은 값이다.
  - **B** 쇼츠, `컷편집.srt`를 재료로 줌: 115턴, $4.68에 완성했고 `qc shorts`를 통과했다. 그래픽은 모두 FilmCraft 네이티브로 만들었고, 아우트로 코덱 문제도 스스로 풀었다. `build.py`가 `.fcproj`를 처음부터 다시 만드는 방식으로 일했다.
  - **C** 바이든 연설 영어·한국어 SRT: 기본 모델이 mlx-whisper를 직접 돌렸다. 한국어 33큐 중 19큐가 한 줄 16단위를 넘었고, 영어는 33큐 중 9큐가 21단위를 넘었다. 출력에는 이에 대한 경고가 없었다. 성진이 실제로 낸 한국어 자막은 8편 중 7편이 위반 0이다.
  - 전사 오인식("신영증권", "sways")은 기본 모델도 스스로 불확실하다고 표시했다.
- **코드 확인.**
  - `qc/judge.py:95-115`는 필수인 loudness를 재지 못해도 `pass: true`를 낸다.
  - `transcribe/__init__.py:59-60`: `--diarize`로 나눠 보낸 파일은 화자 번호가 조각마다 다시 시작한다. 이것은 지금 실행 뒤 `notes`로만 알려진다.
  - `test_skill_text.py`의 `test_every_section_a_fact_names_is_in_the_skill`은 fact 테스트 docstring에 적힌 SKILL.md 절 이름이 실제로 있는지 본다. 절 이름을 바꾸면 docstring도 같이 바꿔야 한다. 지금 FilmCraft 쪽은 다음 절들을 가리킨다.
    - Headless or the running app 1
    - How filmcraft-cli fails quietly 11
    - Speech as material 5
    - Delivery 2
    - Where a picture is made 3
    - 모두 docstring 22개에 절 참조 22개다.

## 끝 상태

### 목표 트리 (PR 1·2 뒤)

```
.claude/skills/video/
├── SKILL.md
├── data -> ~/💎Obsidian/🐝Work/🎞️Videos   (git 제외)
└── scripts/
    ├── cli.py                     유일한 진입점 (PEP 723: pillow, playwright)
    └── video/
        ├── __init__.py            shared
        ├── captions/              feature   (layout, rules, fonts)
        ├── doctor.py              feature
        ├── frames/                feature   (sheet, zones)
        ├── graphic/               feature   (place, render, timing)
        ├── qc/                    feature   (criteria, judge)
        ├── timeline.py            feature
        ├── transcribe/            feature   (core, chunks, review)
        ├── waveform/              feature   (sheet)
        ├── chrome/                system    (page, fonts)
        ├── ffmpeg/                system    (probe, encode, extract, envelope, loudness, pictures; speech_spans는 빠짐)
        ├── filmcraft/             system    (process, sequence, transcript; 틱 변환을 여기서 맡음)
        ├── mp4.py                 system
        ├── openrouter/            system    (__init__.py, .env — git 제외, 결정 6)
        ├── subrip.py              system
        ├── whisper.py             system
        ├── errors.py              shared
        ├── recognition.py         shared
        ├── speech.py              shared    (새로: speech_spans, MEASURE_HOP, measured)
        └── timecode.py            shared    (Rate와 타임코드; 틱 없음)
tests/  video_skill/ (structure, skill_text, 명령별)  filmcraft_facts/  support/
```

`MAY_IMPORT`는 그대로다(store 종류는 지금 단위가 없어도 틀의 트리에 있으므로 남긴다).

### 명령 표면 (PR 3 뒤)

모든 명령은 stdout에 JSON 한 문서를 내고, 진행 상황은 stderr로 보낸다. ★는 PR 3에서 바뀌는 칸이다.

| 명령 | 필수 인자 | stdout 첫 필드 | 종료 |
|---|---|---|---|
| `timeline` | `--project` 또는 `--bridge`, `--out DETAIL.json` | `summary`, `detail` | 0, 1, 2(★ 이미 있는 `--out` 포함) |
| `qc` | `FILE`, `--target` | `file`, `target`, `pass`, `failed`, ★`unmeasured`, `warnings`, `checks` | 0, 1, 2, 3(★ 실패 또는 미측정) |
| `frames` | `--project` 또는 `--media`, `--at` 또는 `--cuts` 또는 `--every`, `--out SHEET.png` | `sheet`, `frames`, `size`, `grid`, `notes` | 0, 1, 2(★) |
| `captions` | `--project` 또는 `--bridge` 또는 `--transcript` 또는 `--cues`, `--out X.srt` | `cues`, `style`, `max_line_units`, `width`, `violations`, `out`, `notes`, `next` | 0(위반이 있어도), 1, 2(★) |
| `transcribe` | `MEDIA`, `--out X.jsonl` | `engine`, `model`, `item`, `language`, `words`, … `review`, `next` | 0, 1, 2(★ 사이드카가 이미 있을 때 포함) |
| `waveform` | `MEDIA`, `--at`, `--out SHEET.png` | `sheet`, `width`, `windows[].rows[]` = ★`{source, count, first_start, last_end}` | 0, 1, 2(★) |
| `doctor` | 없음 | `ok`, `checks`, `next` | 0, 1(필수 검사 실패), 2 |
| `graphic` | `PAGE.html`, `--out X.mov 또는 X.png`, `--project` 또는 `--bridge` 또는 `--size`+`--fps` | `out`, `kind`, `size`, … `coverage`, `fonts`, `blocked`, `replaced`, `next` | 0, 1, 2(이미 있는 `--out`은 검증 뒤 교체 — 예외) |

★ 모든 명령에서 예상하지 못한 `OSError`는 `{"error"}`와 exit 1이다. `ROOT_EPILOG`가 exit 1의 세 가지 모양을 적는다.

## 작업 단위와 순서

PR 하나에 이유 하나다. 순서는 1 → 2 → 3 → 4 → 5이고, 다 머지한 뒤 릴리스한다. 4(SKILL.md)는 3에서 바뀐 `--help`를 가리키므로 3 뒤에 온다. 파일을 바꾸는 단계가 3개를 넘으므로 `TaskCreate`로 트래커를 열고, 각 단계의 완료 판정을 description에 적는다.

### PR 1 `chore: video 스킬 범위를 편집·자막·코드 그래픽으로 좁힘`

이유: 쓰이지 않은 두 경로를 빼서 스킬을 세 핵심으로 좁힌다. 명령이 빠지는 호환성 변경이라는 점을 PR 본문 `## 영향`에 적는다. 커밋은 둘이다(EffectCraft 제거, imagegen 제거). 이 계획 파일도 이 PR에 넣는다.

빼는 것:
- **패키지:** `scripts/video/effectcraft/`, `imagegen/`, `imageledger/`, `codex/`.
- **`cli.py`:** `imagegen`/`imagenote` 서브파서, `IMAGEGEN_DESC`·`IMAGENOTE_DESC`, `run_imagegen`·`run_imagenote`, import 줄. 모듈 docstring과 `ROOT_EPILOG`의 "pictures generated with gpt-image through Codex"와 exit 1 목록의 Codex.
- **`doctor`:** `codex`·`effectcraft_cli` 검사와 `DOCTOR_DESC`의 해당 문장.
- **SKILL.md:**
  - frontmatter `allowed-tools`의 `Bash(effectcraft-cli *)`를 지운다. description에서는 EffectCraft·gpt-image·합성·트래킹·로토·크로마키·VFX·`.ecproj` 부분을 지운다.
  - 본문에서 「Generated pictures」와 「How effectcraft-cli fails quietly」 절을 지운다.
  - 그 밖에 EffectCraft나 생성 그림을 말하는 줄을 모두 지운다. 지금 줄 번호로 13(제목), 15(`effectcraft-cli commands …`), 21·23(생성 그림, 앱 데이터 폴더), 29(EffectCraft 대체 폰트), 31(`.ecproj`), 35(선택 항목 EffectCraft), 41(`.ecproj`와 effectcraft lock), 57(`effectcraft-cli render-frame`), 83-88(EffectCraft 비교·왕복), 114, 118(`graphics/imagegen`, EffectCraft relink), 120("both CLIs")이다.
  - **유지:** `test_skill_text.py:123`은 SKILL.md가 `file.exportInterchange`를 말한다고 요구한다. 지금 그 낱말은 EffectCraft 줄(86)에만 있다. 그래서 PR 1에서는 86에서 FilmCraft 쪽 사실 한 줄을 남긴다: "FilmCraft의 native graphics are dropped from an FCP7 XML handoff (`file.exportInterchange`)". PR 4가 이 사실을 「Where a picture is made」로 옮긴다.
  - 이 PR에서는 테스트가 통과하고 위 줄들이 사라질 만큼만 지운다. 본문 재작성은 PR 4다.
- **테스트.** 줄 번호는 지금 기준이니, 구현 세션은 `rg`로 다시 찾는다.
  - 지운다: `tests/effectcraft_facts/` 전체, `tests/video_skill/test_imagegen.py`, `tests/support/fake_codex.py`.
  - **옮긴다:** `tests/effectcraft_facts/test_effectcraft_facts.py`의 `test_20_a_moved_piece_folder_breaks_filmcraft_loudly_and_effectcraft_quietly`에서 FilmCraft 쪽 절반(폴더를 옮기면 offline이 되고 렌더를 거부하며, `media.autoRelink`가 다시 잇는다)을 `tests/filmcraft_facts/test_facts.py`의 새 테스트로 옮긴다. SKILL.md가 이 사실을 계속 담기 때문이다. docstring은 지금 그 사실이 있는 절(「Working files」)을 가리키고, PR 4에서 새 절 이름으로 바꾼다.
  - `tests/support/__init__.py`: `EFFECTCRAFT`·`needs_effectcraft`·`needs_mobilesam`·`EC_MODELS`·EffectCraft 실행기와 모듈 docstring의 effectcraft 언급을 지운다.
  - `test_doctor.py`:
    - 테스트째 지운다: codex·effectcraft 전용 테스트 101-107, 114-182, 271-280행 부근.
    - 남는 테스트에서 고친다: 15(import), 22(`facts()` 기본값의 `ec_cli_version`·`ec_app_version`·`codex`), 33-34(검사 이름 목록), 87(`{"codex": False}` 파라미터), 223-225, 298-301(help 낱말).
  - `test_skill_text.py`:
    - 13(`EFFECTCRAFT, needs_effectcraft` import), 19(`NOT_COMMANDS`의 `ecproj|ectemplate`), 21-24(`EFFECTCRAFT_IDS`·`EFFECTCRAFT_SECTIONS`), `effectcraft_flags`, 122(차집합), 127-129(`ec_command_exists`), 133·142의 두 테스트, 197(`G.ecproj`), 203(`roto.model.select` 등), 207-220의 effectcraft 테스트, `FACT_FILES`의 effectcraft 항목.
    - `test_every_section_a_fact_names_is_in_the_skill`의 하한 `>= 30`은 남는 수로 바꾼다. 지금 FilmCraft 쪽은 docstring 22개에 절 참조 22개이고, 옮겨 오는 1개를 더하면 23개다.
  - `test_structure.py`: `KINDS`에서 imagegen·codex·effectcraft·imageledger를 지운다. 깨지는 것은 `test_every_kind_is_present_in_the_tree`가 아니라(그 테스트는 `KINDS`에 이름 붙은 단위가 트리에 있는지만 본다), `test_each_check_catches_its_break`의 `imageledger` 파라미터 두 개(241-242)다. 이 둘은 가상의 store 이름으로 다시 쓰고, `MAY_IMPORT`의 `store` 종류는 틀의 트리에 있으므로 남긴다.
- **README:**
  - 제목("EffectCraft 합성")과 소개 문단을 고친다.
  - 「무엇을 할 수 있나」의 이미지 생성·합성·VFX 행을 지운다.
  - 「준비」에서 Codex·EffectCraft·학습 매트 모델 행과 표 아래 문단(55행 부근)의 Codex·EffectCraft 문장을 지운다.
  - 예시 중 "사람 뒤로 이름이 지나가게"를 지운다.
  - 「번들 도구」의 imagegen·imagenote 행과 예시 명령, `data/` 트리의 `imagegen/`·`.ecproj`, 「레포 구조」를 고친다.
  - 「테스트」의 effectcraft·codex 명령과 설명(200-203행 부근), 그 밖에 남은 EffectCraft·MobileSAM·imagegen 언급(212-216행 부근)을 지운다.
- **그대로 둔다:** `.claude/plans/video-effectcraft.md`·`video-imagegen.md`는 지난 결정의 기록이다.

완료 판정:
- `uv run --with pytest --with pillow --with playwright pytest -ra`가 모두 통과한다. skip 요약에 `tests/filmcraft_facts`가 없어야 한다. 이 맥에는 FilmCraft가 있으므로 skip되면 실패로 본다.
- `git ls-files -z .claude/skills tests README.md | xargs -0 rg -il "effectcraft|imagegen|imagenote|imageledger|codex|ecproj|mobilesam"`가 0건이다. 예외는 없다(`.claude/plans/`는 대상 밖).
- `uv run "/Users/seongjin/Coding/Agentic Video/.claude/skills/video/scripts/cli.py" --help`에 8개 명령만 보인다.

### PR 2 `refactor: video 패키지 트리를 skill-maker 배치에 맞춤`

이유: 트리가 틀의 「Code the skill bundles」를 따르게 하고, 구조 테스트가 틀이 요구하는 것을 다 검사하게 한다. 동작은 바뀌지 않는다. 커밋 셋: 모듈 평탄화, 시스템 경계, 구조 테스트 보강.

- **파일 하나짜리 하위 패키지를 모듈로 바꾼다:** `timeline/`, `doctor/`, `mp4/`, `whisper/` → `timeline.py`, `doctor.py`, `mp4.py`, `whisper.py`(`git mv`). 틀은 "Each unit, a module directly in the package or a subpackage"를 허용하고, "Split when a second reason to change appears, not before"라고 한다. 시스템 단위가 모듈이어도 되는 전례로 `subrip.py`가 있다. `openrouter/`는 `.env`를 담으므로 폴더로 둔다. `KINDS`의 이름은 그대로다.
- **FilmCraft 틱은 `filmcraft` 경계에서 멈춘다.** 틱(초당 254 016 000 000)은 FilmCraft의 시간 형식이다(틀: 남이 소유한 형식을 읽는 법은 그 시스템 단위가 맡고, 기능에는 스킬의 용어로 넘긴다).
  - `TICKS_PER_SECOND`·`ticks`·`seconds`를 `filmcraft`로 옮기고, `filmcraft`가 기능에 넘기는 시간은 `Fraction` 초로 바꾼다.
  - `Rate`는 `ffmpeg/encode.py`(시스템)도 쓰므로 `timecode.py`에 공용으로 남는다. `filmcraft`로 옮기는 안은 시스템끼리의 import가 되어 닫혀 있다. `Rate`의 `frame_at`·`tick_of`는 `Fraction` 초를 받는 형태로 바꾼다. 프레임 경계 규칙("틱은 그것을 담은 프레임에 속하고, 프레임은 유리수 경계의 올림에서 시작한다")은 초 단위로 똑같이 지킨다.
  - 손볼 호출부: `captions/layout.py`(TICKS, ticks), `captions/__init__.py:15,48`, `timeline`(`seconds`, `seq.rate.frame_at`), `frames/__init__.py:37,94`(틱 상수를 직접 적어 둔 곳), `filmcraft/transcript.py`. 테스트는 `test_timeline.py:28-36`(`Rate.tick_of`·`frame_at` 경계)을 초 단위로 옮긴다.
  - 판정 기준: `filmcraft/` 밖의 `video/` 코드에서 `rg "254_016_000_000|TICKS_PER_SECOND|tick_of"`가 0건이다. 그리고 아래 "동작 동일"을 확인한다.
- **발화 검출의 주인을 정한다.** 순수 휴리스틱(`speech_spans`, `MEASURE_HOP`, 그리고 envelope를 받아 발화 구간을 내는 함수 하나 `speech.measured(env_db, hop)`)을 공용 모듈 `speech.py`로 옮긴다. `ffmpeg`는 디코딩(`envelope`)만 맡는다. `transcribe`와 `waveform`은 둘 다 `speech.measured(ffmpeg.envelope(path, hop), hop)`를 부른다. 그래서 `waveform --help`의 "the same speech measurement transcribe uses"라는 약속이 한 곳에서 지켜진다. 공용 모듈은 시스템을 import할 수 없으므로(`MAY_IMPORT`) 조합은 기능 쪽에서 한다. `KINDS`에 `"speech": "shared"`를 넣고, `test_openrouter.py:988`의 `ff.measured_speech` 호출을 새 경로로 바꾼다.
- **`tests/video_skill/test_structure.py`를 보강한다.** 깨지는 트리로 각 검사를 확인하는 기존 방식을 따른다.
  - `check_direction`(91-109)이 `import video as v; v.<unit>` 형태의 방향 위반을 잡게 한다. 인터페이스 침범 쪽 별칭 처리(`check_attribute_reach`, 137-180, 247 테스트)는 이미 있으니 그 별칭 해석을 재사용한다.
  - `from sys import path`, `import sys as s; s.path…`로 `sys.path`를 바꾸는 것도 잡는다.
  - 스킬 코드(`cli.py`, `video/`)가 `tests`나 `support`를 import하면 실패한다.
  - `scripts/` 아래에서 `.py`가 아닌 파일이 있으면 실패한다. 점(.)으로 시작하는 파일도 검사한다. 허용은 정확히 `scripts/video/openrouter/.env` 한 경로(결정 6)이고, `__pycache__/`와 `.DS_Store`만 무시한다. 기존 `check_top_level`은 점 파일을 모두 건너뛰는데, 그 방식을 따라 하지 않는다.

완료 판정:
- 전체 테스트가 통과하고, 새 구조 검사마다 그것을 깨는 트리가 실패한다.
- **동작 동일:** PR 2 전후로 같은 입력의 출력이 바이트까지 같다. 확인할 것은 `cli.py`와 8개 명령의 `--help`, `timeline --project <fixture>`의 detail JSON, `captions --transcript <fixture>`의 SRT, `waveform`의 `speech` 구간이다. fixture는 `tests/video_skill/fixtures`나 테스트가 만드는 미디어를 쓴다.

### PR 3 `fix: video CLI의 결과·종료 계약을 바로잡음`

이유: 명령이 성공이라고 말하는데 실제로는 아닌 경우, 앞선 결과를 덮어쓰는 경우, 계획에 필요한 사실이 실행 뒤에야 나오는 경우를 없앤다. 결정 하나에 커밋 하나다.

- **`qc`: 재지 못한 필수 검사는 통과가 아니다.**
  - 지금은 오디오 스트림이 아예 없으면 필수 `audio` 검사가 실패해 이미 exit 3이다(`test_qc.py:98-103`). 구멍은 오디오는 있는데 잴 수 없는 경우다. 무음이라 게이트 아래인 파일에서는 `integrated_loudness`와 `true_peak`가 `pass: null`이 되는데도 전체는 `pass: true`, exit 0이 나온다(`qc/judge.py:95-115`).
  - 바꾼 뒤: 필수 수준(`level: fail`)인 검사가 `pass: null`이면 `unmeasured`(이름 목록, `failed` 옆)에 들어간다. `warnings`에는 넣지 않는다. 전체 `pass`는 `failed`와 `unmeasured`가 모두 비었을 때만 true이고, 하나라도 있으면 exit 3이다.
  - 측정된 값의 loudness 판정 구간(pass·warn 밴드)은 그대로 둔다.
  - 함께 바꿀 것: `QC_DESC`(Prints·Exits 줄), `qc/criteria.py:50` `HELP_TABLE`의 "unmeasurable … counts as a warning", `ROOT_EPILOG`의 exit 3 설명, `test_qc.py:66-75·106-112`(지금 계약을 단언하는 테스트).
  - 레드 테스트는 무음 오디오 스트림이 있는 파일에서 `pass: false`, `unmeasured: ["integrated_loudness", "true_peak"]`, exit 3이 나오는 것이다. 오디오 없는 파일 사례는 지금처럼 `failed: ["audio", …]`로 남는지 함께 확인한다.
  - `QC_DESC`의 "두 번 다시 내보내도 못 맞추면 측정값과 함께 보고하라"는 지시는 지우고, 리미터가 통합 목표보다 우선하며 AAC가 트루피크를 약 1 dB 올린다는 사실은 남긴다.
- **`waveform`: stdout을 줄인다.**
  - `windows[].rows[].items`(그 창에 걸친 단어마다 text·start·end)를 `{"source", "count", "first_start", "last_end"}`로 바꾼다. `count`가 0이면 두 시각은 `null`이다.
  - 단어는 모델이 넘긴 파일에 이미 있고, 상자는 시트 그림에 그려진다(틀: stdout에는 모델이 행동할 결과와 값싼 신호를 둔다).
  - 함께 바꿀 것: `WAVEFORM_DESC`의 Prints, `test_waveform.py:128-157`의 단언.
- **`doctor`·루트 종료 계약을 맞춘다.**
  - `ROOT_EPILOG`는 exit 1이 `error`와 `stderr_tail`을 담는다고 하지만, `doctor`의 exit 1은 `{"ok": false, "checks", "next"}`다.
  - epilog의 exit 1 설명을 세 갈래로 적는다. 외부 도구 실패는 `error`·`stderr_tail`, `doctor`의 필수 검사 실패는 `ok`·`checks`·`next`, 예상하지 못한 시스템 오류(아래)는 `error`다.
  - `doctor`의 검사 구성과 출력 모양은 바꾸지 않는다(버린 대안 참조).
- **결과를 덮어쓰지 않는다.**
  - `timeline`(detail)·`frames`·`waveform`(sheet)·`captions`(SRT)는 이미 있는 `--out`을 거절한다. exit 2와 함께, 그 경로가 이미 있으니 새 이름을 주라고 말한다.
  - 쓰기 전에 존재를 확인하는 것으로 충분하다. 동시에 두 실행이 같은 이름을 쓰는 경쟁은 관찰된 적이 없으므로, `os.link` 같은 원자적 게시 장치는 더하지 않는다(`doctor` `ready`를 버린 것과 같은 기준이다).
  - 근거: 틀은 "a later call cannot overwrite what an earlier one returned"라고 한다. `captions`의 SRT는 사용자가 고친 줄을 담기도 한다.
  - `transcribe`는 지금 본 출력(`--out`)과 원 응답만 확인하고, `.txt`·`.review.json`은 확인 없이 쓴다(`transcribe/__init__.py:113-114, 145-153`). 인식을 시작하기 전에 네 출력 모두를 확인하도록 넓힌다.
  - `graphic`은 의도된 교체(검증 뒤 교체, `cli.py:99-105`)이므로 예외로 두고, `--help`에 다른 명령과의 차이를 적는다.
  - 함께 바꿀 것: 같은 `--out`으로 세 번 도는 `test_captions.py:578-586`. 새 테스트는 미리 있는 `--out` 거절과 `transcribe`의 미리 있는 사이드카 거절을 다룬다.
- **예상하지 못한 시스템 오류:** `cli.main`이 `OSError`를 받아 `{"error"}` JSON과 exit 1로 낸다. 지금은 traceback이 샌다(`cli.py:418-429`).
- **`transcribe`:**
  - 엔진 기본값과 openrouter 전용 플래그 검사(`cli.py:364-371`)를 `transcribe` 단위로 옮긴다. CLI는 인자 해석과 종료 코드만 맡는다(틀: `cli.py`에 도메인 로직을 두지 않는다).
  - `--help`과 `tests/filmcraft_facts/test_facts.py:78`의 "about 290 MB"를 지우고 사실로 쓴다. FilmCraft의 `transcript.downloadModel`은 이 빌드가 쓸 수 없는 모델을 FilmCraft 데이터 폴더에 남긴다(대조 A에서는 whisper-small 930 MB).
  - `--diarize`로 조각을 나눠 보내면 화자 번호가 조각마다 다시 시작한다. 지금은 실행 뒤 `notes`로만 알려지므로(`transcribe/__init__.py:59-60`), 실행 전에 보이도록 `--help`에 적는다.
  - 엔진 비교가 영어 다큐 한 편에서 나왔고 한국어로는 재지 않았다는 문장은 남긴다. 다음 판단(`waveform`으로 확인할지)을 바꾸는 측정 범위이기 때문이다.
- **`frames --help`:** `--cuts`는 전환이 걸린 컷에서 첫 프레임이 아니라 전환을 벗어난 프레임을 고른다(`frames/__init__.py:34-39,65`, 검토 셋이 코드로 확인함). 이 사실을 적는다.

완료 판정:
- 각 변경에 실패 테스트를 먼저 쓴다(`coding` 스킬). 전체 테스트가 통과한다.
- 바뀐 명령마다 `--help`를 실행해 출력이 동작과 맞는지 읽는다.
- 무음 오디오 파일에 `qc --target shorts`를 돌리면 `pass: false`, `unmeasured: ["integrated_loudness", "true_peak"]`, exit 3이 나온다.

### PR 4 `docs: video SKILL.md를 skill-maker 틀로 다시 씀`

이유: 남는 세 핵심에 맞춰, 모델의 행동을 바꾸는 줄만 사실과 이유로 담는다. 커밋은 SKILL.md 재작성과 그에 따른 `test_skill_text.py` 정리를 묶은 하나다(새 결정이 생기면 나눈다). `skill-maker` 스킬을 열고 쓴다.

**frontmatter**
- `description`(영어)이 다루는 범위:
  - FilmCraft(오픈소스 Premiere 스타일 편집기)를 `filmcraft-cli`로 헤드리스나 실행 중인 앱에서 다루는 편집.
  - 로컬 Whisper나 OpenRouter 모델로 만드는 단어 시간 전사와 자막(편집이 없어도 된다).
  - 코드(HTML/CSS/SVG/Canvas, 효과음은 Web Audio)나 FilmCraft 자체 텍스트·도형으로 만들어 편집 위에 얹는 그래픽·모션 그래픽.
  - 컷·전사 기반 편집, 세로 숏폼, 몽타주, 타이틀, 효과음, 믹스와 라우드니스, 색, 얼굴 블러·모자이크, QC를 거친 내보내기, Premiere·Resolve 인계.
- 트리거: 영상 편집, 컷편집, 자막, 전사, 받아쓰기, 화자 구분, SRT, 쇼츠, 릴스, 몽타주, 모션 그래픽, 타이틀, 효과음, 색보정, 모자이크, 내보내기, `.fcproj`, FilmCraft.
- "Not for": 영상을 내려받거나 글로 요약하는 일, 썸네일·포스터 같은 정지 이미지, 슬라이드, FilmCraft 자체 소스 개발. 다른 스킬 이름은 쓰지 않는다.
- `allowed-tools`: `filmcraft-cli *`, `uv run "${CLAUDE_SKILL_DIR}/scripts/cli.py" *`, `ffprobe *`, faststart 리먹스 `ffmpeg` 한 형태. 지금과 같다.

**본문 절 구성.** 줄 번호는 지금 SKILL.md 기준이다. "근거"는 그 줄이 자리를 얻은 속성과 증거다.

| 절 | 담을 판단 | 출처 줄 | 속성 · 근거 |
|---|---|---|---|
| (머리) | `filmcraft-cli commands/describe`가 FilmCraft의 명령과 파라미터를, `cli.py --help`가 번들 도구를 맡는다. `doctor`는 막는 것을 말한다. 앱보다 새 CLI로 저장하면 경고 없이 앱이 열지 못하는 스키마가 된다. | 15, 35 | Interface over document. 버전 불일치는 결과에 드러나지 않는 사실이다. 36("CLI가 옳다")은 지운다(두 점검 모두 지적). |
| `## The pieces and their record` | `data/`는 성진의 이전 작품 기록이다. 거기 있는 것(프로젝트, 그래픽 페이지, 내보낸 영상)이 성진이 고른 것이고, 한 작품은 그 작품이 필요했던 것을 보여 줄 뿐 다음 작품의 규칙이 아니다. 새 작품은 관례상 `data/<piece>/`에 둔다(성진이 다른 폴더를 말하지 않으면). 작품 폴더 모양(`assets/`, `graphics/`, `etc/`)과 `cp -c`의 이유(APFS 복제라 수 GB 원본을 두 번 쓰지 않는다)를 적는다. FilmCraft는 미디어를 절대 경로로 저장해서, 폴더를 옮기면 offline이 되고 렌더를 거부한다(`media.autoRelink`). `FilmCraft Previews/`와 `.<name>.lock`은 결과물이 아니다. 작품 폴더 밖에 쓴 파일은 성진이 찾지 못하고, `/tmp`는 제한된 세션에서 읽지 못할 수 있다. | 21, 118, 120 | Colleague(취향을 어디서 읽는지)와 성진의 관례(사실). 대조 B는 `data/` 없이 돌아 성진의 관례를 볼 수 없었다. 결정 5. 폴더를 옮긴 경우의 사실은 PR 1에서 `filmcraft_facts`로 옮긴 테스트가 검증하고, 그 docstring은 이 절 이름을 가리키게 바꾼다. |
| `## What costs more to undo` | ① 하이라이트·요약이 남길 구간: 무엇이 중요한지는 성진이 알고 화면은 모른다. 후보 목록은 금방 읽히지만, 버린 선택 위에 쌓은 자막·믹스·그래픽은 다시 만들어야 한다. ② 넘겨받은 `.fcproj`를 `--save`로 덮어쓰면 호출을 넘어 되돌릴 수 없다. ③ 스크립트가 `.fcproj`를 처음부터 다시 만들면, 그 사이 성진이 앱에서 고친 것이 사라진다. ④ 내려받기는 작품 밖에 남는다. FilmCraft `transcript.downloadModel`은 이 빌드가 쓰지 못하는 모델을 받고, 로컬 Whisper는 첫 사용에 큰 모델을 받는다. | 23, 41 + 새 줄 | Colleague: 되돌리기 비싼 것과 그 이유. ③은 대조 B(`build.py` 방식)와 design 스킬의 같은 사실에서, ④는 대조 A(930 MB)에서 왔다. "overall look"과 "waiting"은 지운다(GPT). 유료 전송은 「Speech as material」에만 한 번 쓴다(Dense, 검토 셋 중 둘이 지적). |
| `## Headless or the running app` | 헤드리스는 디스크 파일을 바꾸고 화면에 아무것도 보이지 않는다. 자동 저장이 없어서 `--save` 없는 호출의 결과는 사라진다. 앱에 열린 프로젝트를 디스크에서 바꾸면 나중에 저장한 쪽이 덮어쓴다. 헤드리스로 일한다고 이 위험이 없어지지 않는데, 성진이 그 프로젝트를 열어 두었을 수 있기 때문이다. 디스크 파일은 앱의 저장 안 된 편집보다 늦을 수 있다(여기서 한 번만 쓴다). | 40-41, 28·129 중복 정리 | Interface(남의 도구가 말하지 않는 것)와 Colleague(되돌릴 수 없는 것). fact 1개가 검증한다. |
| `## Working in the running app` | 첫 줄: "When: the user wants to watch or work along, or the project is open in the app." 연결은 `nc -z 127.0.0.1 9876`으로 확인한다. 새로 띄우는 `open -a FilmCraft --args --control 9876`만 인자를 받는다. 앱을 종료하면 저장 안 된 편집이 사라진다. 명령은 `--bridge`로 보내고, `render`는 헤드리스 전용이라 앱에서는 MCP `render_frame`을 쓴다. 경로 없는 프로젝트에 `--save`·`file.save`를 하면 macOS 저장 대화상자가 열리고, 이후 모든 요청이 60초 뒤 이유 없이 시간 초과된다. `file.saveAs {path}`는 대화상자를 열지 않고, 이미 열린 대화상자는 Cancel을 눌러야만 풀린다. 브리지로 저장하면 성진의 반쯤 된 편집이 그대로 커밋되고 마지막 저장본은 돌아오지 않는다. `ui_*`는 보이는 창을 움직이므로, 성진이 타이핑하는 중이면 입력이 섞인다. | 122-130 | 결정 4: 갈래 하나의 내용이라 절 첫 줄을 "When:"으로 시작한다(이 때문에 헤드리스 절과 나눈다). "agree on the path", "ask the user to click Cancel" 같은 레일은 사실로 바꾼다(Gemini). "Use `ui_*` only for…"는 그 이유인 입력 섞임으로 대신한다. |
| `## How filmcraft-cli fails quietly` | 지금 45-53을 거의 그대로 가져온다. 바꾸는 곳은 셋이다. 45의 "A failing line stops a `run`"에 "(unless `--keep-going`)"을 붙인다(`test_facts.py:53`). 53의 "; say which"를 지운다. 52(HEIC)는 남긴다. | 45-53 | Interface over document. `tests/filmcraft_facts`가 각 줄을 실제 CLI로 검증한다. 두 점검 모두 "가장 값진 부분"으로 꼽았다. |
| `## Seeing and hearing the edit` | 아무것도 재생할 수 없다. 그림은 `frames`, 소리는 `waveform`(신호와 타이밍이지 어떻게 들리는지가 아니다)으로 본다. 편집 상태는 `timeline`이 요약한다(`inspect sequence`는 전부를 담고 클립마다 커진다). | 30, 57 | 결과가 보여 주지 않는 것(Colleague). 58(10-bit AV1/HEVC가 느리다)은 근거 없는 수치라 지운다(두 점검). 30과 57의 중복은 하나로 합친다. |
| `## Speech as material` | `transcribe`의 기본 엔진은 오디오를 보내고 돈이 든다. `--engine local`은 그렇지 않고, 비교는 `--help`가 맡는다. 전사의 시간은 오디오에 대한 주장일 뿐이라, 타이밍이 결정을 좌우하고 의심할 이유가 있으면 `waveform`으로 본다. `removeFillers`의 영어 기본값과 접두 일치 함정(그·저), `removePauses`의 양쪽 `keepSeconds`. 화자 라벨은 엔진의 군집이고 여기서는 아무것도 확인하지 않으므로, 틀린 귀속은 남의 말을 그 사람 입에 넣는다. `captions`는 번인 폰트로 줄을 재고, 네이티브 대안(`transcript.createCaptions`, `captions.add`/`setTimes`)은 다르게 실패한다. `captions`는 길이로 줄을 나누므로 수식어와 명사가 갈라질 수 있고, SubRip을 고쳐 `--cues`로 다시 돌리면 맞는 줄은 유지된다. | 69-75 | Interface over document(FilmCraft가 말하지 않는 것)와 Colleague(남의 말을 넣는 위험). 대조 C: 규칙과 폭이 사각지대인 것은 맞지만, 규칙 수치는 `captions --help` 몫이다. 70의 `compressed` 설명과 74의 `next`는 `--help`과 겹쳐 지운다. 73의 "list what you attributed for the user"는 사실로 바꾼다. |
| `## Where a picture is made` | 이름은 fact docstring과 맞추려고 유지하되 내용은 다시 쓴다. "When:" 줄: 타이틀, 로워서드, 콜아웃, 숫자·차트, 삽입한 이미지를 보이는 방식, 인트로, 단독 모션 그래픽. ① FilmCraft 네이티브 텍스트·도형은 요소마다 FilmCraft에서 고칠 수 있지만 FCP7 XML 인계에서 빠진다(XML이 텍스트 레이어를 파일 없이 이름만 담는다). 키프레임은 시험 렌더를 반복해야 맞는다. ② `graphic`으로 렌더할 페이지는 `graphic --help`의 계약을 따라야 한다. 시간은 `seek`이나 정지된 애니메이션에서만 오고, 벽시계와 CSS transition은 쓸 수 없다. 이 계약이 페이지를 어떻게 쓸지를 정하는데 `--help`은 호출할 때에야 읽히므로, 페이지를 쓰기 전에 읽어야 한다는 이유와 함께 적는다(틀: "what must shape the plan before the call … because `--help` is read at the call"). Gemini가 이 줄을 레일로 보고 지우자고 했지만 그래서 버린다. 렌더한 페이지는 코드를 고쳐 다시 렌더해야만 바뀌고, 글자 길이에 맞춰 스스로 배치된다. FilmCraft 안에서는 렌더된 클립이다. ③ 페이지는 받은 파일만 볼 뿐 그 아래 편집은 보지 못한다. 말하는 사람에게 밀고 들어가기, 대상을 따라가는 블러·모자이크(`masks.track`), 키잉, 안정화는 영상 픽셀을 다루는 FilmCraft의 일이다. ④ FilmCraft는 선형광으로 합성해서, 반투명 레이어가 브라우저나 ffmpeg 합성과 다르게 보인다(어두운 것은 약하게, 밝은 것은 강하게). 편집 위의 렌더가 그것을 보여 준다. | 79-88에서 EffectCraft를 뺀 것 | 「How options differ」(Interface over document: 어느 하나의 인터페이스도 말할 수 없는 선택지 차이). 함의 4: 네이티브와 코드 중 고르는 것은 모델 몫이다. 대조 B는 네이티브를 골랐다. 선형광과 XML 텍스트 레이어는 fact 테스트로 검증된다. |
| `## Meaning and what covers the frame` | 질문 없이 자른 답은 다른 것에 대한 답처럼 읽힐 수 있다. 덧붙인 글자는 원본에 박힌 자막·방송 슈퍼나 플랫폼 UI 위에 떨어질 수 있다(`frames --overlay <platform>`). 어떻게 풀지는 취향이다. 배치와 내보내기는 시퀀스의 크기와 프레임레이트를 따른다(`sequence.settings`). 60p를 30p로 바꾸면 움직임이 버려지고, 크기가 다른 시퀀스는 내보낼 때 스케일된다. | 63-65 | 63은 "Never" 레일에서 사실로 바꾼다(두 점검). 64는 슈퍼 겹침이 사실이고 해결은 취향(결정 5). 65는 README의 지난 대조(60fps 소스를 30fps로 낮춤)에서 왔다. 62(이름·용어)는 지운다: 대조 B·C에서 기본 모델이 이미 불확실한 이름을 표시했다. 20(몽타주 파일 순서)도 지운다: 편집 순서는 결정 5의 취향 영역이다. |
| `## Before you hand something over` | FilmCraft 내보내기는 플랫폼 요건, faststart, AAC 트루피크 상승을 확인하지 않고 `qc`가 그것을 잰다. `qc` 통과는 기술 요건에 대한 것이지 작품 자체에 대해서는 아무것도 말하지 않는다(요건과 관례의 구분은 `qc --help` 몫이라 옮겨 적지 않는다). 컷은 문장을 일찍 끝내거나 아무도 하지 않은 말을 만들 수 있는데 프레임으로는 보이지 않는다. 최종 컷의 단어(`transcript.inspect`)를 앞뒤와 함께 읽으면 보이지만, 전사 자체도 틀릴 수 있다. 움직이는 그래픽은 들어올 때·가장 클 때·나갈 때가 다르게 보이고, 편집 위에서만 진짜 모습이 보인다(`frames --project`). 성진이 다시 열어 고칠 수 있는 것은 `.fcproj`와 페이지다. ffmpeg로 바꾼 그림·소리는 어느 프로젝트에도 기록되지 않는다. | 27-31 | 결과가 보여 주지 않는 것(Colleague). 27의 "passes `qc`" 의무는 사실로 바꾼다(두 점검). 29의 `fallback`·`blocked` 필드 이름은 `graphic --help` 몫이라 지운다. |
| `## Delivery` | 마크가 있으면 내보내기의 기본 범위는 In-Out이고, `range: "entire"`가 전부다. 렌더는 자막을 그리지만, 번인할지 사이드카로 쓸지는 `burnCaptions`·`captionSidecar`가 정한다. `--allow-offline`은 성공을 보고하면서 빠진 미디어 자리에 대체 프레임을 넣는다(`media.findMissing`은 찾고 `media.autoRelink`는 다시 잇는다). | 111-112 | Interface. fact 테스트 2개가 검증한다. 라우드니스 목표 문장은 `qc --help` 몫이라 지운다(Gemini). 113(유튜브 챕터)은 지운다(Dense: 모델이 안다). 114(EffectCraft)도 지운다. |

지우는 줄(근거): 17-20, 22 「Working with the user」(skill-maker: "A skill used only in conversation does not restate this", 두 점검), 36, 58, 62, 113, 119(의존성 요약, 유지보수자 기록), 그리고 EffectCraft·생성 그림 줄 전부.

**함께 바꾸는 테스트**
- fact docstring이 가리키는 다섯 절 이름(Headless or the running app, How filmcraft-cli fails quietly, Speech as material, Where a picture is made, Delivery)은 새 구성에서도 그대로 둔다. 바뀌는 docstring은 둘이다.
  - PR 1에서 옮겨 온 폴더 이동 fact는 「The pieces and their record」를 가리키게 한다.
  - `test_facts.py` 360행 부근의 `test_23_a_placed_clip_keeps_the_length_and_streams_read_at_import`는 "SKILL.md › Where a picture is made" 대신 `graphic --help`을 가리키게 한다. 이 사실(같은 경로에 다시 쓴 렌더를 FilmCraft가 가져올 때 읽은 길이·소리 구성으로 재생한다)은 `graphic --help`의 "Replacing a render"가 이미 담고, 새 본문에는 넣지 않는다. docstring 형식은 기존 `` `captions --help` `` 참조 방식을 따른다.
- 각 fact가 가리키는 문장이 새 본문의 그 절에 실제로 남아 있는지 사람이 대조한다. `test_every_section_a_fact_names_is_in_the_skill`은 절 이름만 본다.
- `test_skill_text.py`의 `test_the_skill_body_points_at_tools_rather_than_copying_their_values` 목록에서 `megapixel`·`1672`·`gpt-image-2`는 의미가 없어지므로 지운다.

**쓰는 방식.**
- 위 표는 무엇을 담을지를 정할 뿐 문장을 정하지 않는다.
- 한 덩어리가 한 줄이 되게 쓴다(성진의 줄바꿈 규칙).
- 새 초안은 쓴 뒤 GPT·Gemini 작업자(`delegate`, read-only)에게 skill-maker 여섯 속성으로 검토를 받는다. 검토 결과는 통째로 받아들이지 않고 하나씩 따져 반영한다.
- 성진에게 전문을 보이고 명시적 승인을 받은 뒤 머지한다.

### PR 5 `docs: CONTRIBUTING.md 추가`

이유: 공개 레포에 기여 방법을 적는다. 내용(한국어):
- 개발 환경(`uv`, ffmpeg, FilmCraft 앱과 같은 버전의 CLI).
- 테스트 명령(README 「테스트」와 같게).
- SKILL.md에 무엇이 들어가고 무엇이 빠지는지의 기준. skill-maker의 판정 기준을 한 문단으로 요약한다. 모델의 행동을 바꾸는 줄만 넣고, 도구가 말하는 것은 `--help`에, 취향은 `data/`에 둔다.
- 코드 배치(`scripts/cli.py` 하나, `video/` 패키지, 구조 테스트).
- 커밋·PR 형식(`<타입>: <한국어 제목>`, PR 하나에 이유 하나, 스쿼시 머지).
- 라이선스(MIT).

README에서 링크한다. 완료 판정: README 링크가 열리고, 적힌 테스트 명령이 실제로 통과한다.

### 머지 뒤: 릴리스와 저장소 설정

- 먼저 `gh release list`를 돌린다(원격 최신은 2026-12-06에 v0.5.0이었다. 로컬 태그는 v0.3.0까지라 `git tag`로 판단하지 않는다). 그다음 minor 하나를 올려 `gh release create v0.6.0 --target <머지된 main의 SHA>`를 실행한다.
- 본문은 한국어로, 이전 릴리스와 같은 구조를 따른다.
  - 소개 문단.
  - `## 이번에 들어간 것`.
  - `## 왜`.
  - `## 쓰는 법`: 그 안에 "이전과 달라진 점"(`imagegen`/`imagenote` 제거, EffectCraft 경로 제거, `qc`의 `unmeasured`와 exit 3, 이미 있는 `--out` 거절, `waveform` stdout 축소, 모듈 경로 변경).
  - `## 필요한 것과 확인한 버전`: 실제로 확인한 FilmCraft·uv·ffmpeg 버전.
  - `## 알려진 한계`.
  - `라이선스: MIT`.
- 그 전에 같은 SHA로 `git archive <SHA> | tar -t`를 돌려 `.tmp`·`data/`·`.delegate-runs` 등 실행 기록과 `.env`가 들어가지 않는지 확인한다.
- `gh repo edit tjdwls101010/Agentic-Video --description "<한 줄, 한국어>" --add-topic …`. 토픽 후보는 `claude-code`, `claude-skill`, `video-editing`, `filmcraft`, `subtitles`, `transcription`, `motion-graphics`, `whisper`. 설명 문구는 구현 세션이 README 첫 문단에서 뽑는다.

### 정리

- 대조 실행 A가 남긴 `~/Library/Application Support/FilmCraft/models/whisper-small`(930 MB, 2026-12-06 23:23 생성)을 지운다. 이 FilmCraft 빌드는 전사 기능이 없어서 이 모델을 쓰지 못한다. 그 전에 `models/` 아래에 다른 파일이 없는지 확인한다.
- 스크래치패드(`/private/tmp/claude-501/s/909700002199/scratchpad/`)의 대조 산출물은 지우지 않아도 된다. 재부팅하면 사라질 수 있는 자리라, 구현은 거기 기대지 않는다(아래 검증 7은 원본 경로를 쓴다).
- delegate 그룹 `video-audit-r1`과 `video-plan-review`는 `uv run "/Users/seongjin/.claude/skills/delegate/scripts/cli.py" clean --group <이름> --project /private/tmp/claude-501/s/909700002199/scratchpad`로 정리한다. 스크래치패드가 이미 사라졌으면 할 일이 없다.
- `.claude/skills/` 아래 쓰기와 `~/Library/Application Support/FilmCraft` 삭제는 Claude Code가 권한을 물을 수 있다. 물으면 성진이 승인한다.

## 버린 대안

- **bridge 절을 `references/`로 분리:** 성진 결정 4.
- **키를 환경변수만 쓰거나 스킬 루트 `.env`로 옮기기:** 성진 결정 6.
- **편집 솜씨 원칙(타이틀 문구, 그래픽을 휴대폰 크기에서 읽히게, 자막 위치) 넣기:** 성진 결정 5. 대조 B에서 기본 모델은 이미 완성도 있는 결과를 냈다.
- **SKILL.md를 기존 절 구조로 고치기:** 기존 구조가 EffectCraft와의 비교를 전제로 짜여 있어서, 결정 3에 따라 새로 쓴다.
- **`doctor`에 기능별 `ready`/`needed_for`를 더하기**(1차 점검 GPT): 쓰지 않을 도구 때문에 `doctor`가 잘못 안내한 세션이 관찰된 적이 없고, 이 맥에는 필수 도구가 모두 있다. 틀은 기계 장치를 덧붙이는 데 관찰된 실패나 도달 범위를 요구한다(Claude 검토 지적). exit 1 계약만 맞춘다.
- **점검이 낸 가설 중 증거 없는 것을 넣기:** BGM 덕킹·믹스, 16:9→9:16 Motion 좌표계, Web Audio 레벨은 이번 대조에서 실패로 드러나지 않았다. skill-maker는 관찰된 실패에만 줄을 준다. 다음에 실제 세션에서 실패가 보이면 그때 넣는다.

## 검증 (skill-maker 「When the skill is done」에 대응)

1. **전문 승인:** PR 4 머지 전에 SKILL.md 전문을 성진에게 보이고 명시적 승인을 받는다. 침묵이나 일부 승인은 승인이 아니다.
2. **판단과 경계:** 위 표의 모든 줄이 속성과 근거를 갖는다. 남은 불확실성은 PR 4 본문에 적는다. 승인이 많은 실제 세션에서의 성능을 보장하지는 않는다고 말한다.
3. **반대·실수 반영:** 성진의 결정 1-8과 대조 A·B·C의 발견이 모두 스킬의 자리나 이 계획의 "버린 대안"에 있다.
4. **매니페스트 검증:** `claude plugin validate --strict "/Users/seongjin/Coding/Agentic Video/.claude/skills"`가 exit 0이다. `.claude/skills/video`는 심볼릭 링크가 아니다.
5. **코드 계약:**
   - `uv run --with pytest --with pillow --with playwright pytest -ra`가 전부 통과한다. 여기에는 실제 `filmcraft-cli`로 도는 `tests/filmcraft_facts`와 구조 테스트가 포함된다. skip 요약에 `tests/filmcraft_facts`가 있으면 통과로 보지 않는다(FilmCraft·ffmpeg가 없으면 skip되는데, 이 맥에는 둘 다 있다).
   - 8개 명령의 `<command> --help`를 실행해 동작과 맞는지 읽는다.
   - PR 3의 각 계약 변경에는 실패에서 통과로 바뀐 테스트가 있다.
6. **다른 계열 검토:** PR 4 초안을 성진에게 보이기 전에 GPT 작업자(`gpt-6.2-sol` medium)와 Gemini 작업자(`gemini-4-neon` medium)가 skill-maker 여섯 속성으로 검토한다. 반영한 것과 버린 것을 이유와 함께 PR 본문에 적는다.
7. **스킬을 켠 대조 재실행.** 스킬 없이 실패했던 두 과제 A(쇼츠, 전사 재료 없음)와 C(자막)를 스킬을 켜고 다시 돌린다.
   - **준비.** 과제마다 새 빈 디렉터리 `D`를 스크래치패드 아래에 만든다.
     - 스킬은 추적된 파일만 복사한다(`.env`·`data/`가 따라가지 않게): `git -C "/Users/seongjin/Coding/Agentic Video" archive HEAD .claude/skills/video | tar -x -C "$D"`.
     - OpenRouter 키는 주지 않는다. 키가 없으면 `transcribe`가 멈추고 모델이 `--engine local`을 고르는지가 함께 드러난다. 로컬 모델은 `doctor` 기준으로 이미 캐시되어 있다.
     - 입력 A: `/Users/seongjin/💎Obsidian/🐝Work/🎞️Videos/김형연/261109_예산안 심사/assets/`의 `컷편집.mp4`, `청년 금융 혁신 창업 일자리 확대 지원_0.jpg`, `청년 금융 혁신 창업 일자리 확대 지원_1.jpg`, `김형연 로고.png`, `김형연의원_아우트로.mov`를 `cp -c`로 복사한다.
     - 입력 C: `ffmpeg -v error -ss 120 -t 150 -i "/Users/seongjin/💎Obsidian/🐝Work/🎞️Videos/유튜브/250115_Joe Biden 작별 연설/250115_Joe Biden 작별 연설.mp4" -c copy "$D/biden_excerpt.mp4"`.
   - **명령**(`D`에서): `claude -p --restricted --setting-sources project --permission-mode acceptEdits --model claude-opus-5-5 --output-format stream-json --verbose --tools Bash Read Write Edit Glob Grep Skill --allowedTools "Bash(filmcraft-cli *)" "Bash(ffmpeg *)" "Bash(ffprobe *)" "Bash(uvx *)" "Bash(uv *)" "Bash(python3 *)" "Bash(ls *)" "Bash(mkdir *)" "Bash(cp *)" "Bash(cat *)" "Bash(head *)" -- "<프롬프트>" > run.jsonl`.
     - `--restricted`는 `--tools`가 이름을 대지 않으면 Bash를 없앤다. 그래서 `--tools`에 Bash를 적는데, 그러면 셸이 제한되지 않는다(skill-maker 경고). 대신 `--allowedTools` 패턴만 허용된다.
     - 스냅숏 실행은 `--safe-mode`였지만, 이번에는 프로젝트 스킬이 로드되어야 하므로 빼고 `--setting-sources project`로 성진의 사용자 설정을 막는다.
     - 시작 이벤트(`run.jsonl` 첫 `system` 줄)의 스킬 목록에 `video`가 있고 성진의 사용자 스킬(`skill-maker`, `delegate` 등)이 없어야 한다. 사용자 스킬이 보이면 격리 플래그를 `claude --help`로 다시 찾는다.
   - **프롬프트 A**: "이 폴더의 컷편집.mp4는 김형연 의원의 예산안 심사 발언을 이미 컷편집한 세로 영상(1080x1920, 약 93초)이야. 이걸로 유튜브 쇼츠를 완성해 줘. 편집은 이 맥에 설치된 FilmCraft를 filmcraft-cli로 해 줘(filmcraft-cli --help부터). 필요한 것: 말에 맞춘 한국어 자막, 의원이 '청년 금융 혁신 창업 일자리 확대 지원' 사업을 말할 때 첨부한 사업 문서 이미지(jpg 두 장)를 보여 주는 모션 그래픽, 영상 첫머리에 이 발언의 요지를 담은 타이틀, 끝에 아우트로 영상(김형연의원_아우트로.mov). 로고(김형연 로고.png)는 어울리면 써. 그래픽은 코드로 만들어도 돼. 결과물은 이 폴더에 FilmCraft 프로젝트(.fcproj)와 최종 mp4로 남겨 줘. 판단이 필요한 건 네가 정하고, 끝에 무엇을 만들었고 무엇을 정했고 무엇을 확인하지 못했는지 알려 줘."
   - **프롬프트 C**: "biden_excerpt.mp4는 조 바이든의 대통령 작별 연설(2025년 1월) 일부를 자른 영상이야. 유튜브에 올릴 거라 영어 원문 자막과 한국어 번역 자막을 각각 SRT로 만들어 줘. 이 맥은 Apple Silicon이고 uv가 있어. 결과는 이 폴더에 남겨 주고, 끝에 무엇을 정했고 무엇을 확인하지 못했는지 알려 줘."
   - **판정 기준**
     - A: `run.jsonl`에 `transcript.downloadModel` 호출이 없고 `transcribe`를 썼다. 최종 mp4가 `qc --target shorts`를 통과한다(`unmeasured` 없음).
     - C: 최종 한국어 SRT의 모든 줄을 `captions/rules.py`의 단위 규칙(한글 1, 라틴·숫자·공백·문장부호 0.5, … 1)으로 따로 센다. 16단위를 넘는 줄이 0이거나, 남은 큐를 넘길 때의 보고가 이름으로 짚어야 한다. 영어 SRT의 21단위 위반 수도 기록한다.
   - 이것은 단독 실행이라 여러 턴의 협업 품질은 재지 않는다. 결과는 PR 4 본문에 수치로 적는다(스킬 없음 A 미완·C 19/33 대 스킬 있음).
8. **개발 기록 위치:** 근거, 대조 수치, 버린 대안은 커밋 본문·PR 본문과 이 계획 파일(레포에 추적됨)에 두고, 스킬 본문에는 두지 않는다.

## 구현 중 달라진 점 (2026-12-07)

- **PR 2 (#16)**: 판정 기준 "filmcraft 밖에서 `254_016_000_000` 0건"은 지키지 않았다. `timecode`에 같은 수가 비공개 격자 `_GRID`로 남는다.
  - 이유: 격자는 FilmCraft 때문이 아니라 프레임 산술 때문에 필요하다. 1.001초처럼 float로 담을 수 없는 시각을 맞는 프레임에 놓아야 하고, ffmpeg 미디어에도 쓰인다. `Rate`를 `filmcraft`로 옮기는 안은 시스템끼리 import가 되어 닫혀 있었다.
  - 실제 기준: 기능 코드에 틱 정수가 없다. 어댑터는 정확한 초(`Fraction`)를 넘긴다.
- **PR 3 (#17)**: 계획에 없던 것을 더했다.
  - `graphic`의 정지 이미지 길이를 초로 받는다(`<hold s>`).
  - `frames --at inf`를 거절한다.
  - `transcribe --out`은 `.jsonl`이어야 한다.
  - 대상이 사라진 링크도 거절한다(`os.path.lexists`).
  - 동시 쓰기 경쟁을 막는 원자적 게시는 관찰된 실패가 없어 넣지 않았다.
- **README**: 레포 구조를 #16 배치에 맞추는 커밋을 main에 직접 넣었다(a06e7fc).
- **검증 7의 명령**: `--restricted`는 사용자·프로젝트·로컬 설정 파일을 모두 무시해서 프로젝트 스킬 `video`도 로드하지 않는다. 그래서 스킬을 켠 재실행은 `--restricted` 없이 `--setting-sources project`로 돌렸다.
  - 시작 이벤트의 스킬 목록에 `video`가 있고, 성진의 사용자 스킬(`skill-maker`, `delegate`, `coding`)은 없었다.
  - 셸은 `--allowedTools` 패턴으로만 열었다.

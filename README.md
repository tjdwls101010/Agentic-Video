# Agentic-Video: FilmCraft 편집 + EffectCraft 합성 + 코드 그래픽 스킬

이 맥에 설치된 [FilmCraft](https://github.com/storytold/filmcraft)(어도비 프리미어 프로를 클론한 오픈소스 편집기)와 같은 팀의 합성 도구 [EffectCraft](https://github.com/storytold/effectcraft)(애프터 이펙트를 클론한 오픈소스 합성기)를 Claude Code가 직접 다루게 하는 프로젝트 스킬입니다. 사람 편집자가 프리미어와 애프터 이펙트를 오가듯, Claude가 일에 맞는 쪽을 골라 씁니다. "이 영상으로 ○○ 만들어줘"라고 하면, Claude가 사용자와 의논하며 편집합니다. 타이틀·자료 화면·인트로 같은 그래픽과 효과음은 Claude가 코드(HTML/CSS/SVG/Canvas, Web Audio)로 디자인하거나 EffectCraft 컴포지션으로 만들어 투명 영상으로 렌더하고 타임라인에 얹습니다. 결과물은 검수를 통과한 영상과, 사용자가 다시 열어 고칠 수 있는 FilmCraft `.fcproj`·EffectCraft `.ecproj` 프로젝트, 그리고 다시 고쳐 렌더할 수 있는 그래픽 페이지입니다.

- 스킬 본문: [`.claude/skills/video/SKILL.md`](.claude/skills/video/SKILL.md)(영어, 모델이 읽는 글)
- 번들 도구: [`.claude/skills/video/scripts/cli.py`](.claude/skills/video/scripts/cli.py)
- 개발 기록(대조 실험 수치, 버린 대안, 리뷰 내역): 편집은 [PR #1](https://github.com/tjdwls101010/Agentic-Video/pull/1), 그래픽·효과음은 [PR #3](https://github.com/tjdwls101010/Agentic-Video/pull/3), 전사 엔진과 스킬 정비는 [PR #5](https://github.com/tjdwls101010/Agentic-Video/pull/5)

## 무엇을 할 수 있나

| 작업 | 예 |
|---|---|
| 말 중심 편집 | 공백·필러 정리, 전사를 보며 문장 단위로 자르기, 긴 대담을 핵심 질의응답만 남긴 요약본으로 |
| 전사 | 로컬 Whisper 또는 OpenRouter 모델로 단어 시간이 있는 전사, 화자 구분, 음파와 단어 시간 대조 |
| 자막 | 넷플릭스 한국어 규칙(줄당 16자, 2줄, 초당 12자, 5/6~7초, 말 끝 뒤 0.5초)이나 영어 규칙(줄당 42자, 2줄, 초당 20자)과 실제 화면 폭에 맞춘 자막, 영어 대담의 번역 자막, 편집 없이 전사만으로 만든 SRT |
| 세로 숏폼 | 쇼츠·릴스·틱톡용 리프레이밍(말하는 사람 따라가기), 플랫폼 UI 세이프존 확인 |
| 몽타주·B-roll | 클립 훑어보기, 장면 전환 감지, 음악 박자 측정과 컷 맞춤, 배경음악 더킹 |
| 그래픽·모션 그래픽 | 타이틀, 로워서드, 콜아웃, 숫자·데이터 그래픽, 기사 캡처 같은 자료 화면 연출, 그라디언트 바 같은 레이아웃 요소, 인트로를 코드로 디자인해 얹기 |
| 효과음 | 그래픽과 같은 페이지에서 Web Audio로 합성해 그 프레임에 붙여 넣기 |
| 이미지 생성 | 소품·아이콘·일러스트·배경을 gpt-image로 만들어(사용자의 Codex 로그인) 페이지나 타임라인에 얹기. 후보는 컨택트 시트에서 고르고, 고른 것과 사용자의 말, Claude의 평가를 함께 남김 |
| 단독 모션 그래픽 | 원본 영상 없이 코드나 EffectCraft 컴포지션으로 만든 모션 그래픽 영상(인트로, 스팅 등) |
| 합성·VFX(EffectCraft) | 대상을 따라가는 이름표(모션 트래킹), 사람 뒤로 지나가는 글자(Object Matte·Roto Brush 매트), 키잉, 레이어 합성. 편집을 인터체인지 XML로 넘겨 받아 작업하고 알파 렌더나 교체 클립으로 돌려놓기 |
| 색보정 | 스코프 수치로 중립 보정, S-Log3 등 로그 소스에 입력 LUT 적용 |
| 납품·검수 | 유튜브·쇼츠·릴스·틱톡·한국 방송 기준 기술 검수(라우드니스·트루피크·해상도·fps·길이·faststart), 유튜브 챕터 |
| 다른 편집기로 넘기기 | Premiere·Resolve용 FCP7 XML, OTIO, AAF/OMF, EDL |
| 실행 중인 앱과 함께 | 사용자가 FilmCraft 앱을 보며 작업할 때, 앱의 저장 안 된 편집 상태까지 읽고 그려 보기 |

## 일하는 방식

이 스킬의 Claude는 혼자 끝까지 만드는 편집자가 아니라, 사용자와 의논하며 만드는 동료입니다.

- 컷 리듬, 전환, 필러를 얼마나 남길지, 자막·타이틀 디자인, 그래픽을 얼마나·어떻게 넣고 얼마나 움직일지, 룩, 음악을 어떻게 끝낼지 같은 취향은 사용자가 정합니다. Claude는 자기 판단으로 제안하고 이유를 한 줄로 말합니다.
- 취향을 따로 적어 두지 않습니다. 사용자의 `data/`에 쌓인 이전 작품(프로젝트, 그래픽 페이지, 최종 영상)이 그 사람이 고른 것의 기록이라, 비슷한 작품이 있으면 Claude가 거기서 취향을 읽고 제안합니다.
- 바꾸기 쉬운 것은 먼저 해 보이고 프레임 시트로 보여 줍니다.
- 어느 구간을 살릴지처럼 사용자가 아는 것에 달린 결정은 후보와 근거를 보여 주고 고르게 합니다. 전체 룩, 넘겨받은 프로젝트 덮어쓰기, 모델 다운로드처럼 되돌리기 비싼 것은 그 이유와 함께 다룹니다.
- 사용자가 자기 방식을 말하면 그쪽이 스킬보다 우선합니다.
- 결과를 넘길 때는 바꾼 것, 사용자 대신 내린 결정, 확인하지 못한 것을 보고합니다. Claude는 소리를 들을 수 없으므로 컷의 청감은 늘 미확인으로 남습니다.

## 준비

| 필요한 것 | 확인 방법 |
|---|---|
| macOS와 FilmCraft 앱 | `/Applications/FilmCraft.app` |
| 앱과 같은 버전의 `filmcraft-cli` | `filmcraft-cli --version`이 앱 버전과 같음 |
| [uv](https://docs.astral.sh/uv/) | `uv --version` (번들 도구와 mlx-whisper를 격리 실행) |
| ffmpeg, ffprobe | `brew install ffmpeg` (측정, 그리고 렌더한 그래픽의 인코딩) |
| Google Chrome | `/Applications/Google Chrome.app` (그래픽 렌더. 없으면 `graphic`이 설치 방법을 알려 주고, Claude는 Chromium 다운로드 전에 먼저 묻습니다) |
| Apple Silicon | 로컬 음성 인식(`--engine local`, mlx-whisper)에 필요 |
| OpenRouter 키 | 기본 전사 엔진에 필요. 없으면 `--engine local`. 아래 참고 |
| 한글 폰트 | `filmcraft-cli exec fonts.list`에 Apple SD Gothic Neo 또는 Noto Sans KR |
| [Codex CLI](https://developers.openai.com/codex)와 ChatGPT 로그인 (선택) | 이미지 생성(`imagegen`)에만. `codex login`(브라우저로 로그인). 생성은 사용자의 다른 Codex 작업과 같은 사용 한도를 씁니다 |
| EffectCraft 앱과 같은 버전의 `effectcraft-cli` (선택) | 합성·추적·매트가 필요할 때만. macOS의 CLI는 앱에 들어 있지 않고 릴리스 자산(`effectcraft-cli-<버전>-macos-universal.zip`)으로 따로 받습니다. `doctor`가 명령을 줍니다 |
| 학습 매트 모델 (선택) | 사람 같은 대상을 화면에서 깨끗하게 분리할 때. 내장 엔진은 모양으로만 구분되는 대상에서 빈 매트를 냅니다. MobileSAM(약 40 MB)은 `effectcraft-cli exec roto.model.download --params '{"id":"mobilesam","wait":true}'`로 받고(SAM 2는 가중치 파일로만 설치), 작품 폴더 밖 EffectCraft 데이터 폴더에 남습니다 |

`doctor`가 이 표의 대부분을 점검하고, 고칠 명령을 버전까지 채워 줍니다. 설치는 하지 않습니다. 앱보다 새 CLI로 저장한 프로젝트는 앱이 열지 못할 수 있어 CLI 버전이 앱과 다르면 실패로 봅니다. Codex는 설치 여부만 봅니다(codex 명령은 실행할 때마다 사용자의 Codex 폴더에 쓰므로 `doctor`가 부르지 않고, 로그인은 `imagegen`이 실행 때 확인합니다). EffectCraft는 선택 항목이라 전체 판정을 실패로 만들지 않지만, 앱 옆에 CLI가 없거나 버전이 다르면 설치 명령을 줍니다.

```bash
uv run .claude/skills/video/scripts/cli.py doctor
```

### 전사 엔진

`transcribe`의 기본 엔진은 `openrouter`입니다. `--engine`을 주지 않아도 오디오가 전송되고 비용이 듭니다. 맥 밖으로 내보내면 안 되는 소재에는 `--engine local`을 씁니다. 키가 없으면 로컬로 넘어가지 않고 멈춥니다.

| | `--engine local` | `--engine openrouter` (기본) |
|---|---|---|
| 모델 | `mlx-community/whisper-large-v3-turbo` (약 1.6GB, 처음 쓸 때 `~/.cache/huggingface`로 받음) | `elevenlabs/scribe-v2` (`--model`로 변경) |
| 오디오 | 이 맥을 떠나지 않음 | OpenRouter와 모델 공급자에게 전송(`--no-zdr`를 주지 않으면 무보존 경로만) |
| 비용 | 없음 | 있음. 86분 다큐 약 $0.32(측정 당시). 결과의 `cost_usd` |
| 단어 시간 | 말 중간의 시작이 이른 편. 무음과 맞닿은 경계만 보정 | 음성에 붙음 |
| 화자 구분 | 없음 | `--diarize` |

영어 다큐 1편(86분)에서 구절 시작이 0.5초 넘게 어긋난 비율은 Whisper+보정이 21.3%였습니다. 기준은 사람이 정답 처리한 값이 아니라 Scribe와 Nemotron 두 시스템의 합의이고, 일부 구간은 스펙트로그램으로 눈으로 확인했습니다. 실제 한국어 음성으로는 재지 않았습니다.

OpenRouter 키는 환경변수 `OPENROUTER_API_KEY`가 있으면 그것을, 없으면 `.claude/skills/video/scripts/video/openrouter/.env`(git 제외)를 읽습니다. 대화에 키를 붙이지 않도록, 키를 클립보드에 복사한 뒤 레포 루트에서 다음을 실행합니다.

```bash
(umask 077; { printf 'OPENROUTER_API_KEY='; pbpaste; echo; } > .claude/skills/video/scripts/video/openrouter/.env)
```

## 쓰기

이 레포에서 Claude Code를 열고 평소처럼 요청하면 `video` 스킬이 열립니다.

- "`영상.mp4`에서 공백이랑 군더더기 잘라서 한국어 자막 넣고 유튜브용으로 뽑아줘"
- "이 40분 대담에서 핵심만 5분으로 요약하고 한국어 번역 자막 달아줘"
- "가장 임팩트 있는 장면 골라 50초 쇼츠로. 후보부터 보여줘"
- "이 클립들이랑 음악으로 30초 하이라이트 만들어줘"
- "S-Log로 찍은 거 자연스럽게 보정해서 마스터 뽑아줘"
- "아기 발진 얘기 나오는 대목에 이 기사 캡처 띄우고, 말하는 타이밍에 헤드라인에 형광펜 그어줘"
- "채널 로고로 3초짜리 인트로 만들어 줘. 효과음도"
- "이 인터뷰에서 말하는 사람 뒤로 이름이 지나가게 해 줘"

다른 프로젝트 폴더에서 쓰려면 그 프로젝트의 `.claude/skills/video`를 이 레포의 스킬 폴더로 심볼릭 링크합니다. 이름으로 부르려면 `/video`.

앱 창 없이 CLI(헤드리스)로 작업하면 디스크의 프로젝트 파일이 바뀌고 화면에는 아무것도 보이지 않습니다. 앱을 보며 같이 작업하려면 앱을 제어 포트로 띄웁니다. 이미 실행 중인 앱에는 인자가 전달되지 않으니, 저장 후 종료한 뒤 띄웁니다.

```bash
open -a FilmCraft --args --control 9876
```

레포의 [`.mcp.json`](.mcp.json)은 이 앱에 붙는 MCP 서버 `filmcraft`를 등록합니다. 새 세션 시작 때 한 번 승인하면 Claude가 앱 화면 스크린샷과 Program 모니터를 볼 수 있습니다. 앱이 꺼져 있으면 그 도구 호출만 실패하고 세션은 정상입니다.

## 번들 도구

FilmCraft에 없는 일만 합니다. 모두 `uv run .claude/skills/video/scripts/cli.py <명령>`으로 실행합니다. 각 `<명령> --help`가 인자, 출력(JSON 한 문서), 종료 코드, 기준 수치를 설명합니다.

| 명령 | 하는 일 |
|---|---|
| `transcribe` | 로컬 Whisper나 OpenRouter 모델의 단어 시간을 `transcript.set` JSONL로 씁니다. 확인할 단어(낮은 확신, 무음 위 단어, 배경음악 위 반복 환각, 말이 될 수 없이 빠른 구간)를 review로 주고, 단어 목록이 잘린 응답은 거부합니다 |
| `waveform` | 지정한 구간의 파형과 스펙트로그램에 단어·자막 칸을 같은 시간축으로 겹쳐 그립니다. 소리를 못 듣는 Claude가 싱크를 눈으로 확인하는 도구입니다 |
| `captions` | 시퀀스 전사, 프로젝트 없는 전사 파일(`--transcript`), 또는 직접 쓴 번역 SRT(`--cues`)를 한국어나 영어 자막 규칙(`--rules`)과 FilmCraft 번인 폭에 맞춰 SRT로 씁니다. `--cues`는 규칙에 맞는 큐의 줄바꿈을 유지합니다 |
| `doctor` | 환경을 점검하고 고칠 명령을 줍니다. 설치와 네트워크 사용, 파일 쓰기를 하지 않습니다 |
| `timeline` | 시퀀스를 요약합니다(클립 수와 무관하게 짧음). 클립별 TC 상세는 파일로 줍니다 |
| `frames` | 렌더하거나 추출한 프레임을 TC 라벨 시트 한 장으로 만듭니다. 세로 영상이면 쇼츠·릴스·틱톡 세이프존을 겹쳐 그립니다 |
| `qc` | 결과 파일을 대상별 기준으로 검수합니다. 기준표와 각 기준의 근거(규정/플랫폼 사양/측정/관행/결정)는 `qc --help`에 있습니다. 실패가 있으면 종료 코드 3입니다 |
| `imagegen` | 사용자의 Codex CLI로 gpt-image 그림을 만듭니다(프롬프트는 stdin, 참조 그림 `--ref`, 투명 배경 `--transparent`). 한 실행에 최대 6장을 동시에 돌리고, 모든 시도를 폴더의 장부 `imagegen.json`과 컨택트 시트 `contact-sheet.html`에 남깁니다. 그림 파일은 한 번 쓰이면 바뀌지 않습니다. Codex가 프롬프트를 바꾸지 않고 넘겼는지 Codex 자신의 세션 기록으로 확인합니다 |
| `imagenote` | 사용자가 고른 그림, 사용자가 한 말, Claude의 평가를 장부와 시트에 기록합니다 |
| `graphic` | HTML 페이지를 시퀀스 크기·정확한 fps의 투명 ProRes 4444 MOV(효과음 포함) 또는 투명 PNG로 렌더합니다. 프레임마다 페이지 시간을 맞춰 캡처하고, 색 태그·프레임 수를 검증한 뒤에만 기존 파일을 바꿉니다. 실제로 글자를 그린 폰트, 차단한 네트워크 요청, 타임라인에 얹는 명령을 함께 줍니다. 페이지 작성 규칙은 `graphic --help`에 있습니다 |

```bash
uv run .claude/skills/video/scripts/cli.py qc out/final.mp4 --target shorts
uv run .claude/skills/video/scripts/cli.py frames --project out/edit.fcproj --cuts --overlay all --out sheet.png
uv run .claude/skills/video/scripts/cli.py graphic graphics/title.html --out graphics/title.mov --project edit.fcproj --duration 3
uv run .claude/skills/video/scripts/cli.py waveform talk.mp4 --at 137.5-140 --words talk.jsonl --out sheet.png
uv run .claude/skills/video/scripts/cli.py imagegen mic --dir graphics/imagegen --transparent --n 4 < prompt.txt
uv run .claude/skills/video/scripts/cli.py imagenote mic-2 --dir graphics/imagegen --choose --note "이게 제일 낫다"
```

## 작업 폴더 `data/`

`.claude/skills/video/data`는 사용자마다 자기 작업 폴더를 가리키는 자리입니다(git 제외, 보통 심볼릭 링크). 작품마다 같은 모양을 지켜서 다음 작업에서 이전 작품을 찾아 읽을 수 있게 합니다.

```
data/
├── assets/                  여러 작품이 같이 쓰는 재료(로고, BGM, 아웃트로)
└── <작품>/                  예: 261013_국정감사 4일차
    ├── <이름>.fcproj         FilmCraft 프로젝트
    ├── <결과물>.mp4          내보낸 결과물(딸린 자막·인계 파일도 여기)
    ├── assets/              가져온 재료. 공용 재료도 복사(APFS 복제)해 와서 작품에 필요한 것이 모두 폴더 안에 있음(두 앱 모두 미디어를 절대 경로로 저장해, 폴더를 옮기면 다시 이어야 함)
    ├── graphics/            그래픽의 원본(HTML 페이지, EffectCraft `.ecproj`)과 렌더. 프로젝트가 재생하므로 지우지 않음
    │   └── imagegen/        생성한 그림(`<이름>-<번호>.png`), 그 장부 `imagegen.json`과 컨택트 시트
    ├── etc/                 그 밖: 다른 도구 파일, 다시 쓸 전사·자막 원고. 일회용 파일은 끝날 때 지움
    └── FilmCraft Previews/  FilmCraft가 자동으로 만드는 렌더 캐시(결과물 아님)
```

## 스킬이 있을 때와 없을 때

편집 도구에 대해, 같은 과제를 스킬 없이, 그리고 스킬을 켜고 격리된 `claude -p`로 돌린 결과입니다(Opus 5.5, FilmCraft 0.7.2, 2026-10-14). 과제는 한 번 입력하고 끝까지 가는 단독 실행이라, 여러 턴에 걸친 협업 품질은 재지 않았습니다.

| 항목 | 스킬 없음 | 스킬 있음 |
|---|---|---|
| 음성 인식 | 비활성화된 FilmCraft 내장 모델 다운로드를 시도(2/2건) | 처음부터 `transcribe` 사용 |
| 단어 시간 오차(구절 경계) | 평균 약 0.34초 | 0.05초 미만 |
| 한국어 자막 규칙 위반 | 6큐 중 7건, 35큐 중 8건 | 0건, 0건 |
| 번역 자막 규칙 위반 | 47큐 중 110건 | 65큐 중 5건 |
| 납품 검수(qc) 통과 | 7건 중 3건(+1.0 dBTP 클리핑 포함) | 9건 중 7건(나머지 2건은 원인을 측정해 보고) |
| faststart | 5/5건 누락 | 검수 후 무손실 리먹스 |
| 60fps 소스 | 30fps로 낮춤 | 60fps 유지 |
| 작업 폴더 밖 쓰기 | 22회 | 0회 |
| 사용자에게 맡길 결정 보고 | 한 일만 보고 | 따로 정리(예: 몽타주 6건) |
| 비용 | 기준 | 평균 약 33% 증가(검수·프레임 확인 증가분) |

## 레포 구조

```
.claude/skills/video/
├── SKILL.md                 모델이 읽는 스킬 본문
├── data/                    사용자 작업 폴더(git 제외)
└── scripts/
    ├── cli.py               유일한 진입점(파서·도움말·종료 코드)
    └── video/               유일한 패키지
        ├── transcribe/ waveform/ captions/ timeline/ frames/ qc/ graphic/ imagegen/ doctor/   기능
        ├── filmcraft/ effectcraft/ whisper/ openrouter/ codex/ ffmpeg/ mp4/ chrome/ subrip.py   외부 시스템·형식
        ├── imageledger/                                                             상태(생성 그림 장부)
        └── recognition.py timecode.py errors.py                                     공용
tests/
├── video_skill/             번들 도구 테스트(명령 프로토콜, 순수 코어, 구조 규칙)
├── filmcraft_facts/         스킬이 기대는 FilmCraft 동작
├── effectcraft_facts/       스킬이 기대는 EffectCraft 동작과 두 앱 사이 왕복
└── support/                 테스트 공용 도우미
.mcp.json                    실행 중인 앱용 브리지 MCP
```

기능 유닛은 시스템·상태 유닛과 공용 모듈만, 시스템·상태 유닛은 공용 모듈만 가져다 쓰고, 유닛 밖에서는 `__init__.py`의 `__all__`만 씁니다. 이 규칙은 `tests/video_skill/test_structure.py`가 지킵니다.

## 테스트

```bash
uv run --with pytest --with pillow --with playwright pytest      # 전부
uv run --with pytest --with pillow pytest tests/filmcraft_facts # FilmCraft 사실만
uv run --with pytest --with pillow pytest tests/effectcraft_facts  # EffectCraft 사실만(매트는 -m slow, 1분 남짓)
FILMCRAFT_TEST_WHISPER=1 uv run --with pytest --with pillow pytest -k real_whisper  # 실제 Whisper 경로
FILMCRAFT_TEST_OPENROUTER=1 uv run --with pytest --with pillow pytest -k real_openrouter  # 실제 OpenRouter 경로(약 1센트)
FILMCRAFT_TEST_CODEX=1 uv run --with pytest --with pillow pytest -k real_codex  # 실제 Codex로 1장(Codex 사용 한도)
```

- 테스트 미디어는 ffmpeg와 macOS `say`로 그때그때 만듭니다. 기대값은 생성 조건이나 표준(EBU Tech 3341, SMPTE 드롭프레임)에서 옵니다. 공급자 응답 픽스처는 합성 음성에서만 기록했습니다.
- OpenRouter 테스트는 항상 가짜 키와 로컬 서버를 쓰므로 실제 키가 쓰이지 않습니다. 게이트 테스트만 실제 API를 부릅니다.
- `imagegen` 테스트는 실제 Codex 0.167.1에서 측정한 이벤트·세션 기록 모양을 쓰는 가짜 `codex`와 가짜 `open`을 PATH 앞에 두고, `CODEX_HOME`을 임시 폴더로 바꿉니다. 사용자의 Codex 폴더나 브라우저에 닿지 않습니다. Codex 업데이트 뒤에는 `real_codex` 게이트 테스트를 한 번 돌려 보세요.
- filmcraft-cli나 effectcraft-cli가 없으면 해당 테스트는 이유를 출력하며 건너뜁니다. 매트 테스트는 이 맥에 설치된 MobileSAM을 쓰고 내려받지 않으며, 모델이 없으면 건너뜁니다. `test_chrome.py`는 Chrome을 테스트 프로세스 안에서 구동하므로 `--with playwright`가 없으면 건너뜁니다. `graphic` 테스트는 진입점을 `uv run`으로 부르므로 PEP 723 헤더가 Playwright를 공급합니다.

**FilmCraft와 EffectCraft는 1~2일마다 업데이트됩니다.** 업데이트 뒤 `tests/filmcraft_facts`나 `tests/effectcraft_facts`가 실패하면, 실패한 테스트의 docstring이 가리키는 SKILL.md 문장(또는 `--help` 문구)을 고치거나 지우세요. 테스트를 느슨하게 고치는 것으로 해결하면 안 됩니다.

## 한계

- Claude는 소리를 들을 수 없습니다. 컷의 청감, 음악과 박자가 맞는지는 직접 들어 확인해야 합니다.
- 화자 구분은 `--engine openrouter --diarize`에서만 되고, 번호는 엔진의 군집화 결과입니다. 맞는지 확인하는 도구가 없어, 이름을 붙이기 전에 사용자에게 보여 줘야 합니다.
- 전사 엔진 비교의 근거는 영어 다큐 1편입니다. 실제 한국어 음성, 음악 위 단어 시간, Gemini 계열 모델은 검증하지 않았습니다.
- 이 FilmCraft 빌드는 자체 음성 인식이 없고, 내레이션(TTS)은 영어만 됩니다.
- 세이프존 수치는 플랫폼의 광고 가이드 기준입니다. 일반 게시물 UI와는 조금 다를 수 있습니다.
- EffectCraft는 스스로 알파 단계라고 밝힌 젊은 앱이고, 이 스킬은 헤드리스(`effectcraft-cli`)로만 씁니다. 실행 중인 EffectCraft 앱을 보며 함께 작업하는 브리지는 지원하지 않습니다.
- HLG 같은 HDR 원본은 EffectCraft 기본 설정에서 FilmCraft와 다르게 해석되어, EffectCraft를 거쳐 돌아온 클립의 색이 바뀝니다.
- 생성 그림의 픽셀 크기는 모델이 정하고 요청으로 바꿀 수 없습니다(약 1.6메가픽셀, 16:9면 1672×941). 1080p 화면 전체를 덮으면 조금, 푸시인하면 더 많이 확대됩니다.
- `imagegen`이 프롬프트가 그대로 넘어갔는지 확인하는 근거는 Codex의 내부 세션 기록(rollout)입니다. 공식 인터페이스가 아니라 Codex 업데이트로 예고 없이 바뀔 수 있고, 그때는 그림이 `unverified`로 남습니다.
- Codex는 생성한 그림의 사본과 호출마다의 세션을 사용자의 Codex 폴더(`~/.codex`)에 남깁니다. 이 스킬은 그것을 지우지 않습니다.
- 그래픽의 색은 FilmCraft 안에서 왕복이 맞도록 BT.709로 태그합니다. Premiere 같은 다른 플레이어에서의 미세한 감마 차이는 확인하지 않았습니다.

## 라이선스

[MIT](LICENSE)

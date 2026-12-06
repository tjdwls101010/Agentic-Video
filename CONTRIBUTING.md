# 기여 안내

이 레포는 Claude Code가 FilmCraft로 영상을 편집하게 하는 `video` 스킬입니다. 스킬 본문(`.claude/skills/video/SKILL.md`)은 모델이 읽는 글이고, 번들 도구(`.claude/skills/video/scripts/cli.py`)는 모델이 부르는 명령입니다. 고치려는 것이 어느 쪽이든, 아래 기준은 "이 변경으로 스킬을 쓰는 모델이 더 잘 일하는가"에서 나옵니다.

## 개발 환경

- macOS, FilmCraft 앱과 **같은 버전의** `filmcraft-cli`. 버전이 다르면 CLI로 저장한 프로젝트를 앱이 열지 못할 수 있습니다.
- [uv](https://docs.astral.sh/uv/), ffmpeg·ffprobe, Google Chrome(`graphic`과 그 테스트).
- 무엇이 빠졌는지는 `uv run .claude/skills/video/scripts/cli.py doctor`가 알려 줍니다. 설치는 하지 않고 고칠 명령만 줍니다.

## 테스트

```bash
uv run --with pytest --with pillow --with playwright pytest -ra   # 전부(약 6분, 실제 filmcraft-cli와 ffmpeg로 돕니다)
uv run --with pytest --with pillow pytest tests/filmcraft_facts   # FilmCraft 사실만
```

- 전부 돌린 결과의 skip 요약에 `tests/filmcraft_facts`가 보이면 FilmCraft 사실을 검사하지 못한 것입니다. 실제 API·모델을 부르는 게이트 테스트(`FILMCRAFT_TEST_WHISPER=1`, `FILMCRAFT_TEST_OPENROUTER=1`)만 기본으로 건너뜁니다.
- 기대값은 테스트가 만든 입력의 조건, 표준, 손으로 계산한 예에서 옵니다. 코드의 현재 출력을 복사해 기대값으로 삼지 않습니다.
- 새 동작은 실패하는 테스트를 먼저 보고 나서 만듭니다. 구조만 바꾸는 변경은 동작을 바꾸는 변경과 다른 커밋으로 나눕니다.
- FilmCraft가 업데이트된 뒤 `tests/filmcraft_facts`가 실패하면, 실패한 테스트의 docstring이 가리키는 SKILL.md 문장(또는 `--help` 문구)을 고치거나 지웁니다. 테스트를 느슨하게 고치지 않습니다.

## SKILL.md에 무엇을 넣나

스킬은 유능한 모델이 기본으로 하는 일과, 이 일을 아는 사람이 할 일 사이의 차이만 담습니다. 한 줄을 더하거나 고칠 때는 그 줄 때문에 모델이 다르게 행동하는지를 봅니다.

- **사실과 이유를 씁니다.** "~하지 마라"는 그 경우 하나만 막습니다. 무엇이 왜 그렇게 되는지를 쓰면 모델이 적히지 않은 경우도 맞게 판단합니다.
- **도구가 소유한 것은 도구에 둡니다.** 명령의 인자·출력·실패·수치는 그 명령의 `--help`에 있고, SKILL.md에 옮겨 적지 않습니다(`tests/video_skill/test_skill_text.py`가 일부를 검사합니다). SKILL.md에는 FilmCraft의 인터페이스가 말하지 않는 것, 선택지가 어떻게 다른지, 호출 전에 계획을 바꿔야 하는 것을 둡니다.
- **취향은 넣지 않습니다.** 타이틀 문구, 자막 위치, 그래픽 크기 같은 것은 사용자가 정하고, 그 기록은 사용자의 이전 작품(`.claude/skills/video/data/`)에 쌓입니다.
- **개발 기록은 본문 밖에 둡니다.** 어디서 알게 됐는지, 어떤 실험을 했는지, 버린 대안은 커밋 메시지와 PR 본문, `.claude/plans/`에 남깁니다.
- 모델이 이미 잘하는 것을 적은 줄은 지우는 것이 개선입니다.

## 번들 도구의 코드

```
.claude/skills/video/scripts/
├── cli.py        유일한 진입점: 파서, --help, 종료 코드. 도메인 로직은 두지 않습니다
└── video/        유일한 패키지
```

- `video/` 안의 단위는 기능(명령 하나의 목적), 시스템(FilmCraft·ffmpeg·OpenRouter처럼 남이 소유한 것과 말하는 법), 상태, 공용 가운데 하나입니다. 기능은 시스템·상태·공용을, 시스템과 상태는 공용만 가져다 쓰고, 단위 밖에서는 그 단위의 인터페이스(`__init__.py`의 `__all__`, 모듈이면 밑줄 없는 이름)만 씁니다. `tests/video_skill/test_structure.py`가 이 규칙을 지킵니다. 새 단위는 그 테스트의 `KINDS`에 종류를 적어야 들어옵니다.
- 남이 소유한 형식은 그 시스템 단위 안에서 스킬의 용어로 바뀝니다. 예: FilmCraft의 틱은 `filmcraft/` 안에서 초가 됩니다.
- 하위 패키지는 두 번째 변경 이유가 생길 때 만듭니다. 그 전에는 모듈 하나로 둡니다.
- 명령의 출력 계약: stdout에는 JSON 한 문서(값싼 신호 먼저), stderr에는 진행과 진단. 0 성공, 1 외부 도구나 시스템 실패, 2 명령줄을 고쳐야 함, 3 `qc`의 필수 검사 실패·미측정. 이미 있는 `--out`은 덮어쓰지 않습니다(`graphic`의 의도된 교체만 예외). 계약이 바뀌면 그 명령의 `--help`를 같은 커밋에서 고칩니다.

## 커밋과 PR

- 커밋 메시지와 PR 제목은 `<타입>: <한국어 제목>` 형식입니다. 타입은 `feat` `fix` `docs` `chore` `refactor` `test` `perf` `build` `ci` 가운데 하나입니다.
- **PR 하나는 이유 하나입니다.** 크기가 아니라 이유로 나눕니다. PR 안의 커밋은 결정 하나에 하나이고, 본문에 결정과 이유, 버린 대안을 씁니다.
- PR 본문은 `## 무엇을 바꿨나` / `## 왜` / `## 영향` / `## 검증` 순서이고, `## 검증`에는 실제로 실행한 명령과 결과 수치를 적습니다.
- `main`에는 스쿼시 머지합니다.

## 라이선스

기여한 내용은 이 레포의 [MIT 라이선스](LICENSE)를 따릅니다.

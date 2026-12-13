# agentic-research-lab

**연구 자동화** · 공개 가능한 데이터로 분석을 재현하고, 검증한 모델을 시각화 제작에 전달합니다.

## 공개 기본값과 개인 설정

[기본 사용법과 스킬](HARNESS.md) · 설정 없이 바로 시작할 수 있습니다. 선택적으로 `python3 scripts/harness.py init`을 실행하면 Git에서 제외되는 개인 설정 파일이 생깁니다.

## 시작하기

1. [공통 지침](AGENTS.md), [설계 기준](DESIGN.md)과 [현재 상태](HANDOFF.md)를 읽습니다.
2. [감쇠진동 실습](projects/damped-oscillation/README.md)을 확인합니다. 초와 밀리초로 기록한 합성 자료를 비교합니다.
3. 저장소 루트에서 `python3 scripts/check_setup.py`로 지침 연결과 필수 파일을 검사합니다. Python 3 표준 라이브러리만 사용합니다.

Codex는 AGENTS.md를 읽습니다. Claude Code와 Gemini CLI는 각각 CLAUDE.md와 GEMINI.md에서 같은 파일을 가져옵니다. 규칙 변경은 AGENTS.md에서만 합니다.

## 자료 관리

[Wiki](wiki/index.md)에 검증된 지식을 모읍니다. runs/는 로컬 작업 공간이고 archive/는 공개 가능한 과거 기록을 선별해 두는 곳입니다.

[연구](https://github.com/kimyoungjin06/agentic-research-lab) → [시각화](https://github.com/kimyoungjin06/agentic-visualization-lab) → [강의 백업](https://github.com/kimyoungjin06/agentic-workshop-studio)

[MIT 라이선스](LICENSE) · 외부 자료는 각 출처의 이용 조건을 확인하세요.

[연구 분석과 독립 검토 요청문](.agents/skills/model-fitting/prompt.md)

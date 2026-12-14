# agentic-research-lab

**반복하는 연구 분석을 다음 데이터에도 다시 쓸 수 있도록 정리합니다.** AI 에이전트와 함께 연구 질문을 정하고, 원자료를 점검하고, 코드를 다시 실행해 결과를 검증하는 작업 공간입니다.

## 내 연구로 시작하기

저장소를 Codex에서 열고 연구 질문과 사용이 허용된 데이터의 위치를 알려 주세요. 첫 작업에서는 분석을 진행할 조건과 보류할 조건부터 정합니다. 미공개 데이터와 개인정보는 공개 저장소에 올리지 마세요.

아래는 파일 없이 시도할 수 있는 **가상 설문 요청 예시**입니다.

```text
두 집단의 설문 응답률을 분석해 줘. A는 100명 중 80명, B는 300명 중 60명이 응답했어.
집단별 응답률과 전체 응답률을 구하고, 집단별 비율의 단순 평균과 비교해 줘.
초대 인원이 없거나 0이면 그 집단의 계산을 보류해 줘.
계산 코드와 검산표를 남기고 새 대화에서 재실행할 방법도 적어 줘.
```

검산할 때는 전체 응답자 140명을 전체 초대 인원 400명으로 나눕니다. 전체 응답률은 **35%**이고, 두 집단의 응답률을 같은 비중으로 평균하면 50%입니다.

| 작업 | 사용할 지침 |
|---|---|
| 분석할 자료의 출처·단위·결측 확인 | [데이터 점검](.agents/skills/data-audit/SKILL.md) |
| 가설과 모형 비교, 결과 검산 | [분석과 독립 검토 요청문](.agents/skills/model-fitting/prompt.md) |
| 다음 대화에서 재현하거나 교보재로 전달 | [세션 인계](.agents/skills/session-handoff/SKILL.md) · [연구 결과 내보내기](.agents/skills/research-export/SKILL.md) |

## 실행해 볼 수 있는 연구 예제

- [뉴턴의 냉각 법칙](projects/cooling/README.md) — 앞부분의 관측값으로 냉각 계수를 구하고 남겨 둔 온도를 예측합니다.
- [감쇠진동](projects/damped-oscillation/README.md) — 초와 밀리초로 기록한 합성 자료에서 같은 추정값이 나오는지 확인합니다.

공개 가능한 분석 결과와 단위, 검산 기준을 정리했다면 [시각화·교보재](https://github.com/kimyoungjin06/agentic-visualization-lab) 저장소에서 그래프나 인터랙티브 실험으로 이어갈 수 있습니다.

## 함께 쓰는 저장소

[연구 분석](https://github.com/kimyoungjin06/agentic-research-lab) · [시각화·교보재](https://github.com/kimyoungjin06/agentic-visualization-lab) · [강의 제작](https://github.com/kimyoungjin06/agentic-workshop-studio)

각 저장소는 따로 사용할 수 있습니다. 위의 설문 예시는 한 주제를 연구 분석, 교보재 제작, 강의 설계로 이어 가는 방법을 보여 줍니다.

## 작업 환경

Codex는 [AGENTS.md](AGENTS.md)를 읽습니다. Claude Code와 Gemini CLI도 같은 지침을 가져옵니다. [스킬과 개인 설정](HARNESS.md) · [설계 기준](DESIGN.md) · [현재 상태](HANDOFF.md)

- **시작 전 확인** — 저장소 루트에서 `python3 scripts/check_setup.py`로 지침 연결과 필수 파일을 검사합니다. 이 검사는 Python 3.9 이상 표준 라이브러리만 사용합니다. 개별 예제의 실행 환경은 해당 안내서를 따릅니다.
- **개인 설정** — 선택 사항입니다. `python3 scripts/harness.py init`으로 Git에서 제외되는 로컬 설정을 만듭니다.
- **기록** — 초안과 로그는 로컬 `runs/`에, 검증된 지식은 [Wiki](wiki/index.md)에 남깁니다. 공개 가능한 이전 자료는 `archive/`에 선별해 보관합니다.

[MIT 라이선스](LICENSE) · 외부 자료는 각 출처의 이용 조건을 확인하세요.

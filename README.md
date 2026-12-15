# agentic-research-lab

**가지고 있는 데이터로 연구 질문에 답하고, 결과를 검산 가능한 형태로 남깁니다.** Codex에서 데이터의 단위와 결측을 점검하고, 해법을 비교하고, 새 데이터에서도 같은 절차를 실행합니다.

## 실행 사례 · 앞 5초로 뒤 3초의 변위 예측하기

합성 감쇠진동 [06.csv](projects/damped-oscillation/data/06.csv)의 401점 중 처음 251점으로 후보 모델을 적합하고, 남은 150점으로 예측력을 비교합니다. 검증 RMSE는 진폭 일정 모델 **1.80107 mm**, 역수 모델 **0.52724 mm**, 지수 감쇠 모델 **0.04002 mm**였습니다.

```sh
python -m pip install -r projects/damped-oscillation/requirements.txt
python projects/damped-oscillation/analysis/compare.py projects/damped-oscillation/data/06.csv
```

[문제, 기준값과 Machine Scientist 입력](projects/damped-oscillation/README.md#뒤-3초의-변위-예측)

## 내 데이터로 시작하기

Codex에서 이 저장소를 열고 사용이 허용된 데이터와 해결할 질문을 지정하세요. 결과를 평가할 자료와 방법도 함께 적으면 됩니다.

```text
이 CSV의 시간과 변위 단위, 결측을 먼저 확인해 줘.
처음 5초로 후보 모델을 적합하고 남은 구간의 변위를 예측해 줘.
검증 RMSE와 잔차를 보고하고, 단위가 불명확하면 분석을 보류해 줘.
```

[데이터 점검](.agents/skills/data-audit/SKILL.md) · [모델 비교와 검산](.agents/skills/model-fitting/prompt.md) · [연구 결과 전달](.agents/skills/research-export/SKILL.md)

[냉각 예측](projects/cooling/README.md)과 [시간 단위 검산](projects/damped-oscillation/README.md)은 더 작은 문제로 시작할 수 있는 사례입니다. 모델과 검산값은 [교보재·웹 보고서 제작](https://github.com/kimyoungjin06/agentic-visualization-lab)에서 사용합니다.

## 작업 환경

Codex는 [AGENTS.md](AGENTS.md)를 읽습니다. Claude Code와 Gemini CLI도 같은 지침을 가져옵니다. [스킬과 개인 설정](HARNESS.md) · [설계 기준](DESIGN.md) · [현재 상태](HANDOFF.md)

- **시작 전 확인** — 저장소 루트에서 `python3 scripts/check_setup.py`로 지침 연결과 필수 파일을 검사합니다. 이 검사는 Python 3.9 이상 표준 라이브러리만 사용합니다. 개별 예제의 실행 환경은 해당 안내서를 따릅니다.
- **개인 설정** — 선택 사항입니다. `python3 scripts/harness.py init`으로 Git에서 제외되는 로컬 설정을 만듭니다.
- **기록** — 초안과 로그는 로컬 `runs/`에, 검증된 지식은 [Wiki](wiki/index.md)에 남깁니다. 이전 공개 판은 Git 이력에서 확인합니다.

[MIT 라이선스](LICENSE) · 외부 자료는 각 출처의 이용 조건을 확인하세요.

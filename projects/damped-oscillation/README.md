# 시간 단위가 바뀌어도 감쇠율은 같을까?

같은 합성 관측값 401개를 초와 밀리초로 각각 적합한다. 세 번째 파일에서는 단위가 없을 때 추정을 보류하는지 확인한다.

![합성 관측점, 적합 곡선, 진폭 포락선과 아래쪽 잔차 그래프](results/fit.png)

## 재현

저장소 루트에서 Python 3.12 가상환경을 사용한다.

```bash
python3 -m venv .venv
source .venv/bin/activate
cd projects/damped-oscillation
python -m pip install -r requirements.txt
python analysis/run.py
python -m unittest discover -s analysis -v
```

원본 CSV는 읽기만 한다. 별도 경로에 복원하려면 같은 위치에서 `python analysis/generate.py ../../runs/recreated`를 실행한다. 생성기는 기존 파일을 덮어쓰지 않는다.

## 수업에서 비교할 세 입력

| 파일 | 시간 열 | 결과 |
|---|---|---|
| [01](data/01.csv) | time_s | γ = 0.299895 s⁻¹ |
| [02](data/02.csv) | time_ms | 1,000으로 나눈 뒤 γ = 0.299895 s⁻¹ |
| [05](data/05.csv) | time | 단위 확인 전 보류 |

강의 초안의 파일 번호를 유지했다. 01과 02는 같은 표본이므로 두 결과의 일치는 단위 변환을 검증한다. 추정 정확도는 별도로 생성값과 비교한다.

## 모델과 판정 기준

[생성기](analysis/generate.py)는 0~8초를 0.02초 간격으로 샘플링한다. 위치 열은 position_mm이다. x(t) = A exp(−γt) cos(ωt + φ) + c 에 독립 정규 잡음(표준편차 0.04 mm, 시드 42)을 더한다. A = 8 mm, γ = 0.30 s⁻¹, ω = 2π × 1.25 rad/s, φ = 0.1 rad, c = 0.4 mm이다.

[분석기](analysis/run.py)는 등간격을 확인하고 FFT로 초기 각진동수를 구한 뒤 다섯 변수를 비선형 최소제곱법으로 추정한다. 잔차는 관측값에서 적합값을 뺀 값이다. 결측값, 비유한값 또는 두 입력의 불일치가 있으면 실행을 중단한다.

| 검사 | 허용 상한 | 실행 결과 |
|---|---:|---:|
| 단위 환산 후 γ 차이 | 10⁻⁸ s⁻¹ | 0 s⁻¹ |
| 생성값과 γ 차이 | 0.005 s⁻¹ | 0.000105 s⁻¹ |
| 생성 주기와 차이 | 0.002 s | 0.000023 s |
| 잔차 RMSE | 0.06 mm | 0.03797 mm |

이 기준은 해당 합성 실습에 맞췄다. 실제 실험에는 기기 오차와 모델 가정을 따로 검토한다. 검증 실패 시 기존 성공본은 유지되므로 실행 종료 코드와 [검증 기록](../../exports/damped-oscillation/validation.json)의 입력 해시를 함께 확인한다.

## 새 세션에서 사용할 프롬프트

> HANDOFF.md와 Wiki에서 감쇠율의 정의와 단위를 찾아 근거 경로를 밝혀줘. 01과 02를 같은 코드로 다시 적합하고 시간 환산 과정과 감쇠율 차이를 보여줘. 05의 시간 단위는 추측하지 마. 잔차와 검사 결과를 확인한 뒤 통과한 모델의 진폭 반감기를 계산해줘.

[시각화 전달 자료](../../exports/damped-oscillation/references.md)

## 뒤 3초의 변위 예측

> 앞 5초의 관측값으로 모델을 적합한다. 남은 3초의 위치를 예측할 때 어느 모델의 오차가 가장 작을까?

[06.csv](data/06.csv)는 0~8초를 0.02초 간격으로 기록한 합성 변위다. 프로젝트 폴더에서 아래 명령을 실행한다. `time_s` 또는 `time_ms`와 `position_mm` 두 열을 가진 등간격 CSV로 바꿔 실행할 수 있다. `--train-seconds`는 첫 관측부터 학습에 쓸 구간의 길이를 정한다. 학습에 10점 이상, 이후 검증에 1점 이상 필요하며, 단위나 값이 불명확한 CSV는 보류한다.

```sh
python analysis/compare.py data/06.csv --train-seconds 5
```

위치 모델은 c + E(t) cos(ωt + φ)이다. 각 후보의 계수는 0~5초의 251점으로 적합하고, 5.02~8초의 150점으로 예측 RMSE를 구한다.

| 진폭 E(t) | 학습 RMSE (mm) | 예측 RMSE (mm) |
|---|---:|---:|
| A | 1.44750 | 1.80107 |
| A/(1+kt) | 0.35277 | 0.52724 |
| A exp(−γt) | 0.04030 | 0.04002 |

이 CSV의 지수 감쇠율 추정치는 0.54763 s⁻¹이다. 이 결론은 생성식을 후보에 포함한 합성 자료에서의 예측 성능에 적용된다.

### Machine Scientist 입력과 검산

[06.csv](data/06.csv)의 `time_s`를 독립변수로, `position_mm`를 목표값으로 쓴다. 수식 탐색에는 처음 251점만 제공한다. 후보식을 결정한 뒤 남은 150점에서 RMSE를 계산해 위의 기준과 비교한다. [비교 코드](analysis/compare.py)는 세 후보식을 최소제곱법으로 적합한다. [Bayesian Machine Scientist 논문](https://pmc.ncbi.nlm.nih.gov/articles/PMC6994216/)은 적합도와 수식의 사전확률을 이용한 구조 탐색을 설명한다.

이 입력은 [ERICA 실습의 06번 합성 자료](https://github.com/kimyoungjin06/agentic-workshop-studio/blob/d353ea9d08a3101732019fbe2a7e211a5d8157399fc9b76568b4d075186d7a52/workshops/hanyang-erica-ai/lab/tools/inputs/06.csv)로, SHA-256은 `4854c68acde5ea046f4a36a8371344e4a785575c511b14097bbc087249b5280b`이다. 생성 시 감쇠율은 0.55 s⁻¹이고, 잡음은 시드 42에서 두 번째로 생성한 401점 표본이다. 나머지 생성 조건은 01과 같다.

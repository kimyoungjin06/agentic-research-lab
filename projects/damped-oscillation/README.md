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

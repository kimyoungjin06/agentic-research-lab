# 감쇠진동

## 비교 실험

같은 관측값에 대해 시간 열만 초와 밀리초로 달리 표기한다. 모델은 x(t) = A exp(−γt) cos(ωt + φ) + c 이고 γ의 단위는 s⁻¹이다.

1. data/에 공개 가능한 합성 입력과 생성 조건을 기록한다.
2. analysis/에서 시간 열을 초로 환산한 뒤 같은 방법으로 두 파일을 적합한다.
3. results/에 두 γ의 차이, 사전에 정한 허용 오차와 잔차 그림을 남긴다. 단위 누락 파일은 별도로 보류한다.
4. 통과하면 exports/damped-oscillation/에 model.json, data.csv, validation.json, references.md를 묶는다.

# 감쇠진동 교보재 입력 v1

[연구 예제와 생성 조건](../../projects/damped-oscillation/README.md) · [검증 기록](validation.json) · [모델](model.json)

공개 실습용 합성 자료다. data.csv는 01.csv의 사본이며 SHA-256은 모델에 기록했다. 시각화에서는 t를 초로 입력하고 변위 x를 mm로 표시한다. 평형 위치 c를 중심으로 포락선 c ± A exp(−γt)를 그린다. 반감기는 진폭 기준이다.

γ를 변경해도 이 비교에서는 감쇠 각진동수 ω를 고정한다. γ가 0이면 반감기는 무한대다. 원래 관측점은 고정하고 변경된 곡선은 가상 조건으로 구분한다.

적합 도구는 [SciPy curve_fit](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.curve_fit.html)이다.

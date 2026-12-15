# 감쇠진동 교보재 입력 v1

[연구 예제와 생성 조건](../../projects/damped-oscillation/README.md) · [검증 기록](validation.json) · [모델](model.json) · [전달 기준 커밋](https://github.com/kimyoungjin06/agentic-research-lab/tree/5cd7be8/exports/damped-oscillation)

공개 실습용 합성 자료다. data.csv는 01.csv의 사본이며 SHA-256은 모델에 기록했다. 시각화에서는 t를 초로 입력하고 변위 x를 mm로 표시한다. 평형 위치 c를 중심으로 포락선 c ± A exp(−γt)를 그린다. 반감기는 진폭 기준이다.

γ를 변경해도 이 비교에서는 감쇠 각진동수 ω를 고정한다. γ가 0이면 반감기는 무한대다. 원래 관측점은 고정하고 변경된 곡선은 가상 조건으로 구분한다.

적합 도구는 [SciPy curve_fit](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.curve_fit.html)이다.

## 수업 전 대조

연구 저장소, 시각화 저장소와 강의 저장소를 같은 상위 폴더에 놓으면 연구 저장소 루트에서 다음 검사를 실행할 수 있다.

```sh
python3 scripts/check_transfer.py --lab ../agentic-workshop-studio/workshops/hanyang-erica-ai/lab --model ../agentic-visualization-lab/examples/physics/damped-oscillation/model.json
```

연구 원본과 배포용 01·02·05·06의 바이트, 교보재 모델의 단위·계수·수식과 진폭 반감기를 비교한다. [실습실](https://kimyoungjin06.github.io/agentic-visualization-lab/erica/)의 시작 ZIP을 풀었다면 --lab에 그 안의 lab 경로를 넣는다. 다른 연구에 적용할 때는 이 예제의 파일 이름과 비교 기준부터 바꾼다.

# 연구 예제 인계

- [냉각](projects/cooling/README.md)은 처음 세 온도로 계수를 적합하고 180초 온도를 예측한다. 루트에서 `python3 projects/cooling/fit.py`로 예측과 [공개 모델](exports/cooling/model.json)을 대조한다.
- [감쇠진동](projects/damped-oscillation/README.md)은 01·02의 시간을 초로 맞춰 같은 추정치를 확인한다. 두 파일의 감쇠율은 0.299895 s⁻¹이며 05는 시간 단위 확인 전 보류한다. 프로젝트 폴더에서 의존성을 설치하고 `python analysis/run.py`와 `python -m unittest discover -s analysis -v`를 실행한다.
- [교보재와 강의 전달 검사](exports/damped-oscillation/references.md)는 원본 바이트, 단위, 모델 계수와 반감기를 대조한다. 반감기는 약 2.311299초다. [검증 근거](wiki/damping.md)

- [예측 비교](projects/damped-oscillation/README.md#뒤-3초의-변위-예측)는 06.csv의 앞 251점으로 적합하고 뒤 150점을 검증한다. 지수 감쇠의 검증 RMSE는 0.04002 mm다.

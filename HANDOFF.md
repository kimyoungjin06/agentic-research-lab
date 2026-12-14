# 세션 인계

[감쇠진동 v1](projects/damped-oscillation/README.md)의 합성 데이터 세 파일을 검증했다. 01과 02의 γ는 모두 0.299895 s⁻¹이다. 05는 단위 누락을 보여 주는 보류 사례다.

- 재실행은 프로젝트 폴더에서 의존성을 설치한 뒤 `python analysis/run.py`와 `python -m unittest discover -s analysis -v`로 진행한다.
- [반감기 근거](wiki/damping.md)와 [시각화 전달 자료](exports/damped-oscillation/references.md)를 확인한다.
- 다음 작업은 시각화 저장소에서 모델의 원본 커밋을 기록하고 감쇠율에 따른 포락선과 반감기를 비교하는 것이다.

- 심화 실습은 프로젝트에서 `python analysis/compare.py`로 합성 자료 06의 앞 5초를 학습하고 뒤 3초를 평가한다. 지수 모델의 예측 RMSE는 0.04002 mm였다. BMS는 후속 탐색 주제다.

## 설계 기준 인계

[설계 기준](DESIGN.md)을 추가하고 지침 연결과 필수 파일 검사를 확인했다. 다음 그림 변경 시 단위 환산 결과와 잔차를 대조한다.

- 새 본문은 Pretendard의 부분 굵기로 강조한다. DESIGN.md의 예시와 지침 연결을 확인했다. 기존 화면과 발표 원본은 변경하지 않았다.

## 공개 기본값과 개인화

[사용 안내](HARNESS.md)에서 시작한다. 공통 스킬 네 개와 분야별 절차를 연결했다. 설정 유무와 중복 생성 방지를 별도 복사본에서 검사했다. 다음 프로젝트는 scripts/harness.py new로 작업 기록을 만들고 원본 예제를 보존한다.

## 강의 연동

scripts/check_transfer.py로 실습실 시작 파일의 01·02·05와 교보재 모델을 대조했다. 진폭 반감기는 약 2.311299초다. 사용법은 exports/damped-oscillation/references.md에 있다.

## 분석 요청문 개정

[연구 요청문](.agents/skills/model-fitting/prompt.md)에 단위 보류, 교차 검산, 신규 세션 복원, 검토 결과 공개 순서를 반영했다. 기존 데이터와 내보내기 모델은 유지한다.

## 재현 검사와 공개 전 검토

[냉각 예제](projects/cooling/README.md)로 주제가 바뀌어도 단위와 검산값을 인계하는지 확인한다. [독립 검토](HARNESS.md#독립-검토)는 스테이지에 올린 파일을 기준으로 한다. 로컬 검토 기록은 커밋하지 않는다.

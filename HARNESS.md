# 공개 기본값과 선택적 개인 설정

저장소를 열면 루트 AGENTS.md에서 작업을 시작한다. Claude와 Gemini는 같은 지침을 가져온다. 기본 기능은 Python 3.9 이상 표준 라이브러리로 확인한다. 개별 분석과 브라우저 실습은 해당 README의 환경을 따른다.

## 시작

```sh
python3 scripts/check_setup.py
python3 scripts/harness.py status
python3 scripts/harness.py new first-study
```

새 작업의 개요, 간단한 YAML 명세와 인계 양식은 runs/first-study/에 생긴다. 기존 이름은 덮어쓰지 않는다. 원본을 먼저 확인하고 합격 기준을 기록한 뒤 실행한다. 검증된 지식은 wiki/에, 선별한 과거 공개 자료는 archive/에 둔다.

## 개인화

원할 때만 `python3 scripts/harness.py init`을 실행하고 .local/profile.md를 편집한다. 에이전트는 AGENTS.md의 지시에 따라 이 파일을 읽는다. status는 파일 유무만 표시한다. 세션이 바뀌어도 같은 복사본에서 유지된다. 파일을 저장소 밖으로 옮기면 기본값으로 돌아간다.

개인 스킬은 .agents/skills/local-이름/SKILL.md에 둔다. 공식 [Ouroboros](https://github.com/Q00/ouroboros)의 인터뷰와 Seed는 선택 사항이다. 로컬 ouroboros-* 스킬은 공개 배포본에 포함하지 않는다. 외부 MCP 서버나 API 키 없이 아래 기본 절차를 사용할 수 있다.

Git 제외는 암호화가 아니다. .local/, runs/, private/, 개인 스킬은 직접 압축하거나 강제 추가하지 않는다. 비밀키나 개인 식별 자료를 프로필에 쓰지 않는다. 공유 전 git status와 내보내기 목록을 대조한다.

## 제공 스킬

- [research-brief](.agents/skills/research-brief/SKILL.md) — 새 작업의 목적과 제약을 정리하고 실제로 필요한 질문만 고른다.
- [quality-review](.agents/skills/quality-review/SKILL.md) — 완료 보고 전에 결과와 근거를 대조한다.
- [session-handoff](.agents/skills/session-handoff/SKILL.md) — 세션이 바뀌어도 작업을 재현할 인계 기록을 만든다.
- [knowledge-management](.agents/skills/knowledge-management/SKILL.md) — 실행 기록에서 검증한 지식만 위키로 옮긴다.
- [data-audit](.agents/skills/data-audit/SKILL.md) — 분석 전에 출처와 열, 단위, 결측을 확인한다.
- [model-fitting](.agents/skills/model-fitting/SKILL.md) — 물리 모델의 계수와 잔차를 검증한다.
- [research-export](.agents/skills/research-export/SKILL.md) — 검증한 공개 모델을 교보재 제작에 인계한다.

[데이터 명세](templates/dataset.yaml)로 출처, 사용 권한과 변수 단위를 전달한다.

## 검증

`python3 tests/test_harness.py`는 임시 복사본에서 기본 설정, 개인 설정, 중복 작업명, 경로 이탈, 개인정보 복사 여부를 검사한다. Git이 있으면 제외 규칙도 검사한다. 공통 스킬을 바꾸면 다른 두 저장소의 동명 스킬과 차이를 검토한다.

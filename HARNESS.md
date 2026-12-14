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

개인 스킬은 .agents/skills/local-이름/SKILL.md에 둔다. 공식 [Ouroboros](https://github.com/Q00/ouroboros)의 인터뷰와 Seed는 선택 사항이다. [인터뷰](.agents/skills/ouroboros-interview/SKILL.md)와 [명세](.agents/skills/ouroboros-seed/SKILL.md)는 출처와 MIT 라이선스를 포함해 고정했다. MCP를 사용할 수 없으면 각 스킬의 Path B와 동봉된 역할 문서를 쓴다. 정식 명세와 간단한 templates/seed.yaml을 구별한다. 외부 MCP 서버나 API 키 없이 아래 기본 절차를 사용할 수 있다.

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

## 독립 검토

1. `python scripts/harness.py new 작업명`으로 시작한다. 명확한 요청은 바로 수행한다. 정식 인터뷰가 필요할 때만 미결 조건을 질문하고 이미 합의한 범위와 중단 기준은 명세에 보존한다.
2. 대표 결과를 먼저 점검하고 전체 작업 후 `python scripts/check_setup.py`, `python -m unittest discover -s tests`와 분야별 검사를 실행한다. 변경 파일만 선별해서 스테이지에 올리고 `git diff --cached --check`와 `git write-tree`로 대상을 확정한다.
3. 새 대화 세 개에 동일한 원래 요구와 검토할 파일, 성공 기준을 준다. 내용 검토자는 근거와 반례, 설계 검토자는 화면이나 데이터 구조와 가독성, 실행 검토자는 새 환경에서 재현과 실패 처리를 확인한다. 서로의 결론과 제작자 해설은 공유하지 않는다.
4. 각 검토자가 직접 확인한 파일·관찰값과 미해결 항목을 기록한다. 지적을 수정하면 새 트리로 세 역할의 검토를 다시 받는다. 아래 형태로 runs/작업명/review.json을 로컬에 작성한다. 예시의 보류 상태를 근거 없이 바꾸지 않는다.

```json
{
  "tree": "git write-tree 출력",
  "content": {"agent":"","independent":false,"decision":"pending","open":[],"evidence":""},
  "design": {"agent":"","independent":false,"decision":"pending","open":[],"evidence":""},
  "practice": {"agent":"","independent":false,"decision":"pending","open":[],"evidence":""}
}
```

5. 독립 검토가 끝나면 각 agent에 서로 다른 식별자, evidence에 검사와 관찰값, independent에 true, decision에 pass를 기록한다. open은 미해결 항목 목록이다. `python scripts/review.py 작업명 && git commit`으로 확인 후 커밋한다. 기록 누락, 보류, 트리 변경 시 중단한다. 이 검사는 기록의 형식과 대상만 확인한다. 검토자 신원이나 실제 수행 여부는 작업 책임자가 확인한다. CI는 로컬 기록을 공개하지 않고 코드와 반례를 재검사한다.

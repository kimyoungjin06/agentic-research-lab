"""Check instruction imports and required files without external packages."""
from pathlib import Path

root = Path(__file__).resolve().parents[1]
errors = []
for name in ("CLAUDE.md", "GEMINI.md"):
    path = root / name
    if not path.is_file() or path.read_text(encoding="utf-8").strip() != "@./AGENTS.md":
        errors.append(name)
for name in ("AGENTS.md", "DESIGN.md", "HANDOFF.md", "wiki/index.md", "templates/note.md",
             "projects/damped-oscillation/README.md"):
    path = root / name
    if not path.is_file() or not path.read_text(encoding="utf-8").strip():
        errors.append(name)
for name in ("AGENTS.md", "README.md"):
    path = root / name
    if not path.is_file() or "](DESIGN.md)" not in path.read_text(encoding="utf-8"):
        errors.append(name + " → DESIGN.md")
for item in ("HARNESS.md", "templates/profile.example.md", "templates/brief.md",
             "templates/seed.yaml", "templates/handoff.md", "templates/wiki-page.md",
             "scripts/harness.py", "tests/test_harness.py"):
    if not (root / item).is_file():
        errors.append(item)
for skill in ('research-brief', 'quality-review', 'session-handoff', 'knowledge-management', 'data-audit', 'model-fitting', 'research-export'):
    path = root / ".agents/skills" / skill / "SKILL.md"
    if not path.is_file() or f"name: {skill}\n" not in path.read_text(encoding="utf-8"):
        errors.append(skill)
for skill, role in (("interview", "socratic-interviewer"), ("seed", "seed-architect")):
    folder = root / ".agents/skills" / ("ouroboros-" + skill)
    for item in ("SKILL.md", "SOURCE.md", "LICENSE", f"references/agents/{role}.md"):
        if not (folder / item).is_file():
            errors.append(f"{skill}/{item}")
if errors:
    raise SystemExit("확인 필요 — " + ", ".join(errors))
print("지침 연결 및 필수 파일 확인 완료")

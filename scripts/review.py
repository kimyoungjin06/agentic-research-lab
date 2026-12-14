"""Check local independent review records against the exact Git index."""
import argparse
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
ROLES = ("content", "design", "practice")


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()


def check(data, tree):
    if not isinstance(data, dict) or data.get("tree") != tree:
        raise ValueError("검토한 Git 트리가 다릅니다")
    reviewers = set()
    for role in ROLES:
        item = data.get(role)
        if not isinstance(item, dict) or item.get("decision") != "pass":
            raise ValueError(f"{role} 검토 미통과")
        for field in ("agent", "evidence"):
            if not isinstance(item.get(field), str) or not item[field].strip():
                raise ValueError(f"{role} {field} 누락")
        if item.get("independent") is not True or item.get("open") != []:
            raise ValueError(f"{role} 독립 검토 또는 수정 확인 필요")
        reviewers.add(item["agent"].strip().casefold())
    if len(reviewers) != len(ROLES):
        raise ValueError("역할별로 다른 검토자를 지정하세요")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("task")
    name = parser.parse_args().task
    if not re.fullmatch(r"[가-힣a-zA-Z0-9][가-힣a-zA-Z0-9_-]{0,63}", name):
        parser.error("작업명을 확인하세요")
    file = ROOT / "runs" / name / "review.json"
    try:
        if any(path.is_symlink() for path in (file, file.parent, file.parent.parent)):
            raise ValueError("검토 기록 링크는 허용하지 않습니다")
        if git("diff", "--name-only") or git("ls-files", "--others", "--exclude-standard"):
            raise ValueError("스테이지 밖 변경을 먼저 확인하세요")
        tree = git("write-tree")
        check(json.loads(file.read_text(encoding="utf-8")), tree)
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        raise SystemExit(f"완료 보류 — {error}") from error
    print("독립 검토 기록 확인", tree)


if __name__ == "__main__":
    main()

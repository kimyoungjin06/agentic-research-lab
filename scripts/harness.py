"""Create optional preferences or a private working brief. Python 3.9+."""
import argparse
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def create(parent, name, template):
    folder = ROOT / parent
    if folder.is_symlink():
        raise SystemExit("연결된 경로에는 기록하지 않습니다.")
    folder.mkdir(exist_ok=True)
    target = folder / name
    if template is None:
        target.mkdir()
        for src, dest in [('brief.md', 'brief.md'), ('seed.yaml', 'seed.yaml'),
                          ('handoff.md', 'handoff.md')]:
            copy_template(src, target / dest)
    else:
        copy_template(template, target)
    print(target.relative_to(ROOT))


def copy_template(src, dest):
    content = (ROOT / 'templates' / src).read_text(encoding='utf-8')
    with dest.open('x', encoding='utf-8') as out:
        out.write(content)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='cmd', required=True)
    commands.add_parser('init', help='개인 설정 만들기')
    commands.add_parser('new', help='작업 기록 시작').add_argument('name')
    commands.add_parser('status', help='설정 모드만 표시')
    args = parser.parse_args()
    profile = ROOT / '.local/profile.md'
    try:
        if args.cmd == 'init':
            create('.local', 'profile.md', 'profile.example.md')
        elif args.cmd == 'new':
            if not re.fullmatch(r'[가-힣a-zA-Z0-9][가-힣a-zA-Z0-9_-]{0,63}', args.name):
                parser.error("작업명은 한글, 영문, 숫자로 시작하고 -와 _만 추가할 수 있습니다.")
            create('runs', args.name, None)
        else:
            if profile.is_symlink() or profile.parent.is_symlink():
                raise SystemExit("개인 설정 경로를 확인하세요.")
            print('개인 설정 있음' if profile.is_file() else '공개 기본값')
    except FileExistsError:
        raise SystemExit("이미 존재합니다. 기존 파일은 보존했습니다.")


if __name__ == '__main__':
    main()

"""Test personalization using an isolated copy, without reading user settings."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


class HarnessTest(unittest.TestCase):
    def test_workflow(self):
        base = Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            shutil.copytree(base / 'templates', root / 'templates')
            (root / 'scripts').mkdir()
            app = root / 'scripts/harness.py'
            shutil.copyfile(base / 'scripts/harness.py', app)
            def run(*args, ok=True):
                result = subprocess.run([sys.executable, str(app), *args], cwd=root,
                                        capture_output=True, text=True)
                self.assertEqual(result.returncode == 0, ok, result.stderr)
                return result.stdout
            self.assertIn('공개 기본값', run('status'))
            run('init')
            personal = root / '.local/profile.md'
            personal.write_text('test-private', encoding='utf-8')
            self.assertEqual(run('status').strip(), '개인 설정 있음')
            run('init', ok=False)
            self.assertEqual(personal.read_text(encoding='utf-8'), 'test-private')
            run('new', '../escape', ok=False)
            run('new', '실험-01')
            run('new', '실험-01', ok=False)
            files = list((root / 'runs/실험-01').iterdir())
            self.assertEqual({f.name for f in files}, {'brief.md','seed.yaml','handoff.md'})
            for f in files:
                self.assertNotIn('test-private', f.read_text(encoding='utf-8'))
            if shutil.which('git'):
                shutil.copyfile(base / '.gitignore', root / '.gitignore')
                subprocess.run(['git','init','-q'], cwd=root, check=True)
                for item in ['.local/profile.md','runs/실험-01/seed.yaml','private/raw.csv','.env']:
                    subprocess.run(['git','check-ignore','-q','--',item], cwd=root, check=True)


if __name__ == '__main__':
    unittest.main()

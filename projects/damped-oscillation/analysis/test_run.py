import json
from pathlib import Path
import tempfile
import unittest

from generate import generate
from run import DATA, EXPORT, evaluate, read, MissingUnit


class TeachingData(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        generate(self.folder)

    def test_reproduction(self):
        for path in self.folder.glob('*.csv'):
            self.assertEqual(path.read_bytes(), (DATA/path.name).read_bytes())
        _, _, p, report = evaluate(self.folder)
        self.assertAlmostEqual(p[1], 0.3, delta=0.005)
        self.assertLessEqual(report['metrics']['delta_gamma_per_s'], 1e-8)

    def test_export(self):
        _, _, p, report = evaluate(DATA)
        model = json.loads((EXPORT/'model.json').read_text())
        self.assertEqual((EXPORT/'data.csv').read_bytes(), (DATA/'01.csv').read_bytes())
        self.assertEqual(model['data_sha256'], report['sha256']['01.csv'])
        self.assertAlmostEqual(model['parameters']['gamma'], p[1], places=7)

    def test_unknown_unit(self):
        with self.assertRaises(MissingUnit):
            read(self.folder/'05.csv')

    def test_bad_values(self):
        path = self.folder/'02.csv'
        lines = path.read_text().splitlines()
        for value in ['nan', '', '99']:
            lines[1] = '0,' + value
            path.write_text('\n'.join(lines))
            with self.subTest(value=value), self.assertRaises(ValueError):
                evaluate(self.folder)

    def test_wrong_scale(self):
        path = self.folder/'02.csv'
        path.write_text(path.read_text().replace('time_ms', 'time_s'))
        with self.assertRaises(ValueError):
            evaluate(self.folder)


if __name__ == '__main__':
    unittest.main()

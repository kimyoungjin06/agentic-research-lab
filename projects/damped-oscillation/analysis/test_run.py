import json
from pathlib import Path
import tempfile
import unittest

import numpy as np

from compare import compare, training_rows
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

    def test_forecast_uses_only_training_data(self):
        t, x = read(DATA / '06.csv')
        baseline = list(compare(t, x))
        changed = x.copy()
        changed[t > 5] += 10
        shifted = list(compare(t + 3.3, changed))
        for (name, params, errors), (other_name, other_params, other_errors) in zip(baseline, shifted, strict=True):
            self.assertEqual(name, other_name)
            np.testing.assert_allclose(params, other_params, atol=1e-6, rtol=1e-6)
            self.assertAlmostEqual(errors[0], other_errors[0], places=7)
            self.assertGreater(other_errors[1], errors[1])
        self.assertAlmostEqual(dict((name, errors[1]) for name, _, errors in baseline)['지수'], 0.04002, places=5)

    def test_forecast_cutoff_includes_the_boundary_sample(self):
        t, _ = read(DATA / '06.csv')
        expected = t <= 5
        for origin in (3.05, 3.3, -4.9):
            times = [float(f'{point + origin:.2f}') for point in t]
            for elapsed in (np.array(times), np.round(np.array(times) * 1_000) / 1_000):
                with self.subTest(origin=origin):
                    np.testing.assert_array_equal(training_rows(elapsed, 5), expected)
                    self.assertEqual(training_rows(elapsed, 4.99).sum(), 250)

    def test_forecast_requires_a_held_out_interval(self):
        t, x = read(DATA / '06.csv')
        for cutoff in (0, 0.05, 8, float('nan')):
            with self.subTest(cutoff=cutoff), self.assertRaises(ValueError):
                list(compare(t, x, cutoff))


if __name__ == '__main__':
    unittest.main()

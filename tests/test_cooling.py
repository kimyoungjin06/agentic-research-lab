import json
import runpy
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'projects/cooling'
fit = runpy.run_path(str(SOURCE / 'fit.py'))['fit']


class CoolingTest(unittest.TestCase):
    def test_export(self):
        raw = (SOURCE / 'observations.csv').read_bytes()
        expected = json.loads((ROOT / 'exports/cooling/model.json').read_bytes())
        self.assertEqual(fit(raw), expected)
        for bad in [raw.replace(b'time_s', b'time'), raw.replace(b'180,28', b'180,34')]:
            with self.assertRaises(ValueError):
                fit(bad)

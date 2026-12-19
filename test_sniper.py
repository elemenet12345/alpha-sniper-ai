import csv
import unittest
from pathlib import Path
from sniper import scan

class ScannerTests(unittest.TestCase):
    def setUp(self):
        with Path(__file__).with_name('sample.csv').open(newline='') as f:
            self.rows = list(csv.DictReader(f))

    def test_synthetic_candidate(self):
        candidates = scan(self.rows)
        self.assertEqual(len(candidates), 1)
        self.assertEqual(candidates[0][0], 'DEMO')
        self.assertAlmostEqual(candidates[0][2], 5.0)

    def test_insufficient_bars(self):
        self.assertEqual(scan(self.rows[:20]), [])

    def test_low_volume_excluded(self):
        self.rows[-1]['volume'] = '1000'
        self.assertEqual(scan(self.rows), [])

if __name__ == '__main__':
    unittest.main()

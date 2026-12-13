import csv
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from clean_orders import calculate_average, parse_date, parse_number


ROOT = Path(__file__).resolve().parent


class CleanerTests(unittest.TestCase):
    def test_dates(self):
        for raw in ('2026-11-18', '18.11.2026', '2026/11/18', '18/11/2026'):
            self.assertEqual(parse_date(raw), '2026-11-18')
        for raw in ('', '31.02.2026', 'abc'):
            self.assertIsNone(parse_date(raw))

    def test_numbers(self):
        self.assertEqual(parse_number('-1 240,50'), -1240.5)
        self.assertEqual(parse_number('0'), 0.0)
        self.assertEqual(parse_number('3499.90'), 3499.9)
        for raw in ('', '12-34', 'abc'):
            self.assertIsNone(parse_number(raw))

    def test_average(self):
        self.assertIsNone(calculate_average([]))
        self.assertEqual(calculate_average([2.0, 3.0]), 2.5)
        self.assertEqual(calculate_average([0.0, 0.0]), 0.0)

    def test_export(self):
        with tempfile.TemporaryDirectory() as folder:
            raw = Path(folder) / 'orders_raw.csv'
            clean = Path(folder) / 'orders_clean.csv'
            shutil.copyfile(ROOT / raw.name, raw)
            original = raw.read_bytes()
            with (ROOT / clean.name).open(encoding='utf-8', newline='') as f:
                expected = list(csv.reader(f))
            for _ in range(2):
                subprocess.run(
                    [sys.executable, str(ROOT / 'clean_orders.py')],
                    cwd=folder, check=True, timeout=10,
                )
                self.assertEqual(raw.read_bytes(), original)
                with clean.open(encoding='utf-8', newline='') as f:
                    rows = list(csv.reader(f))
                self.assertEqual(rows, expected)
                self.assertEqual(len(rows), 13)
                self.assertEqual(sum(r[0] == '00041' for r in rows), 2)
                self.assertEqual(rows[5][3:5], ['3.0', '1373.6'])

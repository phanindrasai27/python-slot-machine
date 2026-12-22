import subprocess
import sys
import unittest
from pathlib import Path

from main import check_winnings, symbol_value


class GameTests(unittest.TestCase):
    def test_pays_each_matched_line_at_its_own_multiplier(self):
        columns = [["A", "B", "C"], ["A", "B", "C"], ["A", "D", "C"]]
        self.assertEqual(check_winnings(columns, 3, 2, symbol_value), (16, [1, 3]))

    def test_does_not_pay_for_unplayed_lines(self):
        columns = [["A", "B", "C"], ["D", "B", "C"], ["A", "B", "C"]]
        self.assertEqual(check_winnings(columns, 1, 4, symbol_value), (0, []))

    def test_play_and_quit_at_the_terminal(self):
        root = Path(__file__).resolve().parents[1]
        result = subprocess.run(
            [sys.executable, str(root / "main.py")], input="10\n\n1\n1\nq\n",
            text=True, capture_output=True, check=True, timeout=5,
        )
        self.assertIn("Total bet is equal to: $1", result.stdout)
        self.assertIn("You left with $", result.stdout)

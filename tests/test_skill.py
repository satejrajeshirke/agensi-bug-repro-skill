import unittest
from scripts.repro import parse_traceback


class TestBugReproSkill(unittest.TestCase):
    def test_parse_traceback(self):
        tb = 'Traceback (most recent call last):\n  File "app.py", line 42, in login\nValueError: bad token'
        info = parse_traceback(tb)
        self.assertEqual(info["file"], "app.py")
        self.assertEqual(info["line"], "42")
        self.assertIn("ValueError", info["exception"])


if __name__ == "__main__":
    unittest.main()

import os, re, subprocess, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))


def run_entry():
    out = os.path.join(tempfile.mkdtemp(), "entry.txt")
    env = dict(os.environ, ENTRY_OUTPUT=out)
    proc = subprocess.run([sys.executable, os.path.join(HERE, "main.py")],
                          env=env, capture_output=True, text=True, check=True)
    with open(out, encoding="utf-8") as f:
        return f.read(), proc.stdout


class TestEntry(unittest.TestCase):
    def setUp(self):
        self.line, self.stdout = run_entry()

    def test_length_and_single_line(self):
        self.assertTrue(1 <= len(self.line) <= 280, len(self.line))
        self.assertTrue(self.line.strip())
        self.assertNotIn("\n", self.line)
        self.assertEqual(self.stdout.strip(), self.line)

    def test_anchors(self):
        low = self.line.lower()
        self.assertRegex(low, r"\bboss\b")
        self.assertRegex(low, r"\b(late|missed|deadline|overdue)\b")
        self.assertRegex(low, r"\b(report|deck|draft|proposal|spreadsheet)\b")
        self.assertRegex(low, r"\b\d{1,2}(:\d\d)?\s?(am|pm)\b")
        self.assertRegex(low, r"(monday|tuesday|wednesday|thursday|friday|today|tomorrow)")


if __name__ == "__main__":
    unittest.main()

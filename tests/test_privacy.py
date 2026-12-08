"""Exercise the actual scanner against synthetic, non-personal samples."""

import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from paths import ROOT
from tools.check_privacy import findings


class PrivacyTests(unittest.TestCase):
    def test_reports_locations_and_categories(self):
        content = 'author = "demo' + '@example.org"\noutput = r"C:' + '\\Users' + '\\ExampleUser\\report.pdf"'
        self.assertEqual(findings(content, []), [(1, "personal email"), (2, "Windows home directory")])

    def test_local_terms_detect_an_unlabelled_signature(self):
        self.assertEqual(findings('NAME = "Synthetic Student"', ["Synthetic Student"]),
                         [(1, "local private term")])

    def test_noreply_and_generic_paths_are_allowed(self):
        self.assertEqual(findings('demo@users.noreply.github.com\nC:\\OrCAD\\tools\n%USERPROFILE%', []), [])

    def test_identifies_token_without_returning_its_value(self):
        result = findings('token = "ghp_' + 'x' * 32 + '"', [])
        self.assertEqual(result, [(1, "access token")])

    def test_staged_scan_reads_the_index(self):
        with tempfile.TemporaryDirectory() as work:
            subprocess.run(["git", "init", "-q", work], check=True)
            document = Path(work) / "example.txt"
            document.write_text("Synthetic Private Term", encoding="utf-8")
            subprocess.run(["git", "-C", work, "add", "example.txt"], check=True)
            document.write_text("Public example", encoding="utf-8")
            terms = Path(work) / ".git" / "private-terms.txt"
            terms.write_text("Synthetic Private Term", encoding="utf-8")
            script = ("import sys; from tools import check_privacy; "
                      "check_privacy.ROOT = sys.argv.pop(1); "
                      "raise SystemExit(check_privacy.main())")
            command = [sys.executable, "-c", script, work, "--private-terms", str(terms)]
            env = {**os.environ, "PYTHONPATH": ROOT}
            working = subprocess.run(command, env=env, capture_output=True, text=True)
            staged = subprocess.run(command + ["--staged"], env=env, capture_output=True, text=True)
            self.assertEqual(working.returncode, 0, working.stderr)
            self.assertEqual(staged.returncode, 1, staged.stderr)
            self.assertIn("example.txt:1: local private term", staged.stdout)
            self.assertNotIn("Synthetic Private Term", staged.stdout)


if __name__ == "__main__":
    unittest.main()

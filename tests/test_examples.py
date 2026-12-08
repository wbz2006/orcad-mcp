"""Verify real example preparation, including invocation from another directory."""

import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from paths import ROOT


class ExampleTests(unittest.TestCase):
    def test_prepare_both_examples_outside_the_checkout(self):
        for example, include in [("exp3_bjt_ce", "ce.inc"), ("exp4_mos", "mos.inc")]:
            with self.subTest(example=example), tempfile.TemporaryDirectory() as work:
                output = Path(work) / "simulation"
                env = {**os.environ, "PYTHONPATH": ROOT}
                result = subprocess.run(
                    [sys.executable, "-m", f"examples.{example}.run", "--prepare-only",
                     "--output-dir", str(output)], cwd=work, env=env, capture_output=True, text=True)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual((output / include).read_bytes(),
                                 (Path(ROOT) / "examples" / example / "netlists" / include).read_bytes())
                self.assertIn(f'.INC "{include}"', (output / "bias.cir").read_text())
                self.assertEqual(list(output.glob("*.out")), [])


if __name__ == "__main__":
    unittest.main()

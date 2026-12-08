"""Run with: python -m examples.exp4_mos.run [--prepare-only]."""

from pathlib import Path

from paths import EXP4_DIR
from tools.spice_example import run_example


if __name__ == "__main__":
    raise SystemExit(run_example(Path(__file__).parent / "netlists", EXP4_DIR))

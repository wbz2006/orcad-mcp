"""Local paths shared by tools and examples; no machine-specific user paths."""

import os
from pathlib import Path

ROOT = str(Path(__file__).resolve().parent)
ORCAD_DIR = os.environ.get("ORCAD_DIR", r"C:\OrCAD\OrCAD_16.6_Lite")
WORK_DIR = os.path.abspath(os.environ.get("ORCAD_WORK_DIR", os.path.join(ROOT, "outputs")))
EXP3_DIR = os.path.abspath(os.environ.get("ORCAD_EXP3_DIR", os.path.join(WORK_DIR, "exp3_bjt_ce")))
EXP4_DIR = os.path.abspath(os.environ.get("ORCAD_EXP4_DIR", os.path.join(WORK_DIR, "exp4_mos")))
OUTPUT_DIR = os.path.abspath(os.environ.get("ORCAD_OUTPUT_DIR", WORK_DIR))
SIGNATURE = os.environ.get("ORCAD_SIGNATURE", "")

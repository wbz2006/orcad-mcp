# -*- coding: utf-8 -*-
"""Evaluate a .tcl file in Capture without the GetActivePage pre-check."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from paths import ROOT


import os, time
BASE = ROOT
os.environ.setdefault("ORCAD_MCP_PORT", "5178")
import bridge as br

path = sys.argv[1]
tcl = open(path, encoding="utf-8-sig").read()
s = None
for _ in range(20):
    try:
        s = br.BRIDGE.session(); break
    except Exception:
        time.sleep(1)
if s is None:
    print("no agent"); sys.exit(1)
print(s.eval(tcl, int(sys.argv[2]) if len(sys.argv) > 2 else 120))

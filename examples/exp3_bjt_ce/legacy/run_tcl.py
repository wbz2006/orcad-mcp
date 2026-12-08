# -*- coding: utf-8 -*-

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from paths import EXP3_DIR, ROOT


import os
BASE = ROOT
os.chdir(EXP3_DIR)
os.environ.setdefault("ORCAD_MCP_PORT", "5178")
import bridge as br, draw_exp3 as dx
dx.ensure_capture()
s = br.BRIDGE.session()
print("page:", s.eval('GetActivePage', 30))
tcl = open(sys.argv[1], encoding='utf-8-sig').read()
try:
    print(s.eval(tcl, 180))
except Exception as e:
    print("ERR:", e)

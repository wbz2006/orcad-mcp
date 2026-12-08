# -*- coding: utf-8 -*-

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from paths import EXP3_DIR


import os, time
os.chdir(EXP3_DIR)
os.environ.setdefault("ORCAD_MCP_PORT", "5178")
import bridge as br, draw_exp3 as dx
dx.ensure_capture()
s = br.BRIDGE.session()
print("agent ok")
try:
    print(s.eval(f'Open {{{Path(EXP3_DIR).as_posix()}/exp3.opj}}', 300))
except Exception as e:
    print("open err:", e)
time.sleep(5)
print("done")

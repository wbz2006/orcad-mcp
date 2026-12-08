# -*- coding: utf-8 -*-

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from paths import EXP3_DIR, ROOT


import os, time
BASE = ROOT
sys.path.insert(0, BASE); sys.path.insert(0, os.path.join(BASE, "examples", "exp3_bjt_ce", "legacy"))
os.chdir(EXP3_DIR)
os.environ.setdefault("ORCAD_MCP_PORT", "5178")
import bridge as br, draw_exp3 as dx
dx.ensure_capture()
s = br.BRIDGE.session()
print("agent ok")
try:
    print("open:", s.eval((r'Open {@EXP3_DIR@\exp3.opj}').replace("@EXP3_DIR@", Path(EXP3_DIR).as_posix()), 300))
except Exception as e:
    print("open err:", e)
time.sleep(6)
import win32gui
print("frame:", win32gui.FindWindow("OrCaptureFrame", None), win32gui.GetWindowText(win32gui.FindWindow("OrCaptureFrame", None)))

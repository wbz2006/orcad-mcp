# -*- coding: utf-8 -*-

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from paths import EXP3_DIR, ROOT


import os, time
BASE = ROOT
os.chdir(EXP3_DIR)
os.environ.setdefault("ORCAD_MCP_PORT", "5178")
import bridge as br, draw_exp3 as dx

dx.ensure_capture()
s = br.BRIDGE.session()
print("del:", s.eval('Menu "Edit::Delete"', 60))
time.sleep(1.5)
COUNT = r"""
set pg [GetActivePage]
set st [DboState]
set n 0
set it [$pg NewPartInstsIter $st]
set i [$it NextPartInst $st]
while { $i != NULL } { incr n; set i [$it NextPartInst $st] }
catch { delete_DboPagePartInstsIter $it }
return $n
"""
print("parts:", s.eval(COUNT, 60))

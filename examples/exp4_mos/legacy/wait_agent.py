# -*- coding: utf-8 -*-
"""启动 bridge 并等待 Capture agent 连上(不启动新 Capture)。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))


import os, time
os.environ.setdefault("ORCAD_MCP_PORT", "5178")
import bridge as br

br.BRIDGE.ensure()
for i in range(45):
    ss = br.BRIDGE.all_sessions()
    if ss:
        print("connected:", [(p, s.alive) for p, s in ss])
        break
    time.sleep(1)
else:
    print("no agent after 45s")

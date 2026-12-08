# -*- coding: utf-8 -*-

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from paths import WORK_DIR


import os
from PIL import ImageGrab
im = ImageGrab.grab()
p = str(Path(WORK_DIR) / 'screen48.png')
im.save(p)
print("saved", im.size)

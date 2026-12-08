# -*- coding: utf-8 -*-

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from paths import EXP3_DIR, WORK_DIR


import os, shutil
from PIL import Image
SRC = str(Path(WORK_DIR) / 'fig31_new.png')
DST = EXP3_DIR
png = os.path.join(DST, "图3.1_共射极仿真电路原理图.png")
pdf = os.path.join(DST, "图3.1_共射极仿真电路原理图.pdf")
shutil.copyfile(SRC, png)
im = Image.open(SRC).convert("RGB")
im.save(pdf, "PDF", resolution=150.0)
print("png", os.path.getsize(png), "pdf", os.path.getsize(pdf), im.size)

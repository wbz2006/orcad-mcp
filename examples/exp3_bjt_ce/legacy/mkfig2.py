# -*- coding: utf-8 -*-

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from paths import SIGNATURE, WORK_DIR


sys.stdout.reconfigure(encoding="utf-8", errors="replace")
from PIL import Image, ImageDraw, ImageFont
im = Image.open(str(Path(WORK_DIR) / 'screen48.png')).convert("RGB")
box = (566, 452, 1940, 1152)
fig = im.crop(box)
d = ImageDraw.Draw(fig)
ox, oy = box[0], box[1]
d.rectangle([1398-ox, 1122-oy, fig.width, fig.height], fill="white")
d.rectangle([630-ox, 1098-oy, 810-ox, 1130-oy], fill="white")
f17 = ImageFont.truetype(r"C:\Windows\Fonts\simsun.ttc", 17)
d.text((582-ox, 466-oy), SIGNATURE, fill=(30,30,30), font=f17)
fig.save(str(Path(WORK_DIR) / 'fig31_new.png'))
print(fig.size)

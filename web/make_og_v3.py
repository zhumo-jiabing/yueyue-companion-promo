# -*- coding: utf-8 -*-
"""New paper-style OG card for the v3 promo page (1200x630)."""
import os
from PIL import Image, ImageDraw, ImageFont

WEB = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(WEB)
HERO = os.path.join(ROOT, '_r112-art', 'v23-recv-2026-10-28', 'F1-白外套藏青裙-20261028.png')
OUT = os.path.join(WEB, 'og-1200x630.png')

W, H = 1200, 630
BG = (247, 242, 232)
INK = (30, 27, 23)
INK2 = (86, 79, 68)
ACCENT = (166, 90, 46)
LINE = (216, 206, 188)

SERIF = 'C:/Windows/Fonts/simsun.ttc'
SANS = 'C:/Windows/Fonts/msyh.ttc'
SANSB = 'C:/Windows/Fonts/msyhbd.ttc'


def F(path, size):
    return ImageFont.truetype(path, size)


im = Image.new('RGB', (W, H), BG)
d = ImageDraw.Draw(im)

# subtle warm wash top-right
wash = Image.new('L', (W, H), 0)
wd = ImageDraw.Draw(wash)
for i in range(120, 0, -1):
    a = int(10 * (1 - i / 120))
    wd.ellipse([W - 560 - i * 4, -260 - i * 2, W + 120, 360 + i * 3], fill=a)
im = Image.composite(Image.new('RGB', (W, H), (252, 246, 235)), im, wash)
d = ImageDraw.Draw(im)

# left label
d.text((72, 92), '玥玥 · 心灵同行者', font=F(SANS, 22), fill=ACCENT, anchor='ls')
d.rectangle([72, 112, 238, 114], fill=ACCENT)

# headline
d.text((70, 250), '不是助手，', font=F(SERIF, 76), fill=INK, anchor='ls')
d.text((70, 344), '是坐在你旁边的', font=F(SERIF, 76), fill=INK, anchor='ls')
d.text((70, 438), '那个人。', font=F(SERIF, 76), fill=ACCENT, anchor='ls')

# rule + facts
d.rectangle([72, 496, 720, 497], fill=LINE)
d.text((72, 536), 'v0.3.0-beta.15  ·  Windows x64  ·  本地记忆与语音',
       font=F(SANS, 22), fill=INK2, anchor='ls')
d.text((72, 578), '群 1002686604 ｜ 三平台搜「竹箓」', font=F(SANS, 22), fill=INK2, anchor='ls')

# portrait card
AH = 470
art = Image.open(HERO).convert('RGB')
tw = int(art.width * AH / art.height)
art = art.resize((tw, AH), Image.LANCZOS)
x0 = W - tw - 74
y0 = 58
# card backing
d.rectangle([x0 - 14, y0 - 14, x0 + tw + 13, y0 + AH + 13], fill=(255, 253, 248), outline=LINE, width=1)
im.paste(art, (x0, y0))
d.text((x0 + tw // 2, y0 + AH + 38), '定稿立绘 · F1', font=F(SANS, 17), fill=INK2, anchor='ms')
d.text((x0 + tw // 2, y0 + AH + 62), '图像由 AI 生成', font=F(SANS, 15), fill=INK2, anchor='ms')

im.save(OUT, 'PNG', optimize=True)
print('og', im.size, os.path.getsize(OUT), 'B ->', OUT)

# -*- coding: utf-8 -*-
"""Link-preview card for the /solutions hub. usage: py -I -X utf8 tools/og_solutions.py"""
import os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); OG = os.path.join(os.path.dirname(HERE), 'ebook', 'og')
def font(p, size, w=None):
    f = ImageFont.truetype(p, size)
    if w:
        try: f.set_variation_by_axes([w])
        except Exception: pass
    return f
UNB = os.path.join(HERE, 'fonts', 'Unbounded.ttf'); INT = os.path.join(HERE, 'fonts', 'Inter.ttf')
im = Image.new('RGB', (1200, 630), (244, 240, 249)); d = ImageDraw.Draw(im, 'RGBA')
for (cx, cy, r, col) in [(1050, 40, 420, (124, 58, 237, 52)), (60, 600, 380, (189, 224, 69, 70))]:
    for k in range(r, 0, -6): d.ellipse([cx - k, cy - k, cx + k, cy + k], fill=(col[0], col[1], col[2], max(1, int(col[3] * (1 - k / r) ** 2 * .35))))
d.text((70, 70), 'CLASSCONNECT · FREE SOLUTIONS', font=font(INT, 28, 700), fill=(93, 58, 155))
d.text((70, 150), 'FREE BOARD', font=font(UNB, 78, 900), fill=(12, 12, 12))
d.text((70, 250), 'PYQ BOOKS', font=font(UNB, 78, 900), fill=(93, 58, 155))
d.rounded_rectangle([70, 480, 1130, 560], 40, fill=(255, 255, 255, 235), outline=(215, 207, 232), width=2)
d.text((110, 500), 'Class 10 and Class 12 Science · PDF', font=font(INT, 32, 600), fill=(12, 12, 12))
d.text((1110, 500), 'classconnects.vercel.app', font=font(INT, 30, 500), fill=(93, 58, 155), anchor='ra')
im.save(os.path.join(OG, 'solutions.jpg'), quality=90); print('ok')

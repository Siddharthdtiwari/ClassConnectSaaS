# -*- coding: utf-8 -*-
"""Light-style 1200x630 cards: the 10th PYQ book preview, plus the home-page cards for textbook solutions and the software.
usage: py -I -X utf8 tools/og_cards.py"""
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
def card(name, kicker, l1, l2, foot):
    im = Image.new('RGB', (1200, 630), (244, 240, 249)); d = ImageDraw.Draw(im, 'RGBA')
    for (cx, cy, r, col) in [(1050, 40, 420, (124, 58, 237, 52)), (60, 600, 380, (189, 224, 69, 70))]:
        for k in range(r, 0, -6): d.ellipse([cx - k, cy - k, cx + k, cy + k], fill=(col[0], col[1], col[2], max(1, int(col[3] * (1 - k / r) ** 2 * .35))))
    d.text((70, 70), kicker.upper(), font=font(INT, 28, 700), fill=(93, 58, 155))
    d.text((70, 150), l1.upper(), font=font(UNB, 78, 900), fill=(12, 12, 12))
    d.text((70, 250), l2.upper(), font=font(UNB, 78, 900), fill=(93, 58, 155))
    d.rounded_rectangle([70, 480, 1130, 560], 40, fill=(255, 255, 255, 235), outline=(215, 207, 232), width=2)
    d.text((110, 500), foot, font=font(INT, 32, 600), fill=(12, 12, 12))
    d.text((1110, 500), 'classconnect.madebygrads.me', font=font(INT, 30, 500), fill=(93, 58, 155), anchor='ra')
    im.save(os.path.join(OG, name), quality=90)
card('pyq-book.jpg', 'Maharashtra Board · SSC', '10th SSC', 'PYQ Book 2027', '3,039 questions · 9 subjects · Free PDF')
card('card-textbook.jpg', 'Class 5 to 10 · Maharashtra Board', 'Textbook', 'Solutions', 'Chapter-wise · Free to download')
card('card-software.jpg', 'For coaching and tuition classes', 'Coaching', 'Software', 'Attendance · Fees · Tests · Parent portal')
card('solutions.jpg', 'ClassConnect · Free solutions', 'Free Board', 'PYQ Books', 'Class 10 and Class 12 · Free PDFs')
print('ok')

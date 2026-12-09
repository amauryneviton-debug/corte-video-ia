#!/usr/bin/env python3
"""Gera banner.png (manchete estilo notícia) e cta.png (chamada para seguir) em <pasta>.
Uso: make_overlays.py <pasta> "LINHA1|LINHA2|LINHA3(vermelha)" "subtítulo da manchete" "CTA1|CTA2|rodapé CTA"
"""
import sys
from PIL import Image, ImageDraw, ImageFont
pasta, manchete, sub, cta = sys.argv[1:5]
F = lambda s, b=True: ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-%s.otf' % ('Bold' if b else 'Regular'), s)
b = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(b)
d.rectangle([40, 640, 300, 704], fill=(200, 16, 30, 255)); d.text((60, 650), 'VIRALIZOU', font=F(40), fill='white')
d.rectangle([40, 704, 1040, 1040], fill=(255, 255, 255, 255))
def ajusta(txt, tam, maxw):
    while tam > 30 and d.textlength(txt, font=F(tam)) > maxw: tam -= 2
    return tam
linhas = manchete.split('|'); y = 722
for i, l in enumerate(linhas):
    d.text((64, y), l, font=F(ajusta(l, 66, 920)), fill=(200, 16, 30, 255) if i == len(linhas) - 1 else (15, 15, 15, 255)); y += 74
d.text((64, 960), sub, font=F(40, False), fill=(90, 90, 90, 255))
b.save(f'{pasta}/banner.png')
c = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
l1, l2, rod = cta.split('|')
d.rectangle([60, 1440, 1020, 1690], fill=(200, 16, 30, 235))
d.text((100, 1470), l1, font=F(ajusta(l1, 66, 880)), fill='white'); d.text((100, 1550), l2, font=F(ajusta(l2, 66, 880)), fill='white')
d.text((100, 1630), rod, font=F(40, False), fill=(255, 230, 230))
c.save(f'{pasta}/cta.png')

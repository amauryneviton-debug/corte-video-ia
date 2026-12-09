#!/usr/bin/env python3
"""Queima legendas em PT-BR sobre a legenda original (caixa escura que a tampa).
Uso: legenda_pt.py <pasta> <legendas.txt> [offset_s=2.0] [y_base=1178]
legendas.txt: linhas "inicio|fim|texto" (segundos no vídeo reagido). Gera out/react_final_pt.mp4 a partir de out/react_final.mp4."""
import sys, subprocess
from PIL import Image, ImageDraw, ImageFont
pasta, arq = sys.argv[1:3]
off = float(sys.argv[3]) if len(sys.argv) > 3 else 2.0
yb = int(sys.argv[4]) if len(sys.argv) > 4 else 1178
F = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', 40)
segs = [l.rstrip('\n').split('|', 2) for l in open(arq, encoding='utf-8') if l.strip()]
d0 = ImageDraw.Draw(Image.new('RGBA', (10, 10)))
imgs = []
for i, (a, b, t) in enumerate(segs):
    ls = [t]
    if d0.textlength(t, font=F) > 940:
        w = t.split(); m = len(w) // 2; ls = [' '.join(w[:m]), ' '.join(w[m:])]
    w = max(d0.textlength(x, font=F) for x in ls) + 56
    h = 62 * len(ls) + 40
    im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x0 = (1080 - w) / 2
    d.rounded_rectangle([x0, yb - h, x0 + w, yb], 16, fill=(10, 10, 10, 255))
    for j, x in enumerate(ls):
        d.text((540, yb - h + 20 + 62 * j + 31), x, font=F, fill='white', anchor='mm')
    p = f'{pasta}/leg_pt/{i:02d}.png'; im.save(p); imgs.append(p)
inp = []; flt = []; last = '0:v'
for i, ((a, b, t), p) in enumerate(zip(segs, imgs)):
    inp += ['-i', p]
    flt.append(f"[{last}][{i+1}:v]overlay=0:0:enable='between(t,{float(a)+off:.2f},{float(b)+off+0.1:.2f})'[o{i}]"); last = f'o{i}'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{pasta}/out/react_final.mp4', *inp, '-filter_complex', ';'.join(flt),
                '-map', f'[{last}]', '-map', '0:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'copy', f'{pasta}/out/react_final_pt.mp4'], check=True)
print('LEGENDA OK')

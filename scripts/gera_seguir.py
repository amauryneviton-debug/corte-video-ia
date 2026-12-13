#!/usr/bin/env python3
"""Gera a animação do botão Seguir -> Seguindo com dedinho clicando e os sons (entrada, clique, saída).
Uso: gera_seguir.py <pasta>   (a cor do cartão segue <pasta>/estilo.txt, criado por make_overlays.py; FOLLOW_MSGS="a|b|c" troca os textos)
Saída: <pasta>/seguir_1..3.mov (RGBA, 3,6 s, 30 fps, tela 700x240) e <pasta>/seguir_sfx.wav (3,6 s)."""
import os, sys, math, shutil, subprocess
from PIL import Image, ImageDraw, ImageFont
pasta = sys.argv[1]
S = 2; W, H = 700, 330; FPS = 30; DUR = 3.6
FT = lambda s: ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', int(s * S))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from estilos import resolve, PAL
CARD = PAL[resolve(pasta, os.environ.get('ESTILO', ''))]['card']   # cor do cartão segue o estilo da pasta (estilo.txt)
AZUL = (0, 149, 246, 255); CINZA = (72, 72, 78, 255)
msgs = os.environ.get('FOLLOW_MSGS', 'SEGUE O PERFIL|NÃO PERCA OS PRÓXIMOS|GOSTOU? SEGUE').split('|')
ease_out = lambda u: 1 - (1 - max(0, min(1, u))) ** 3
ease_in = lambda u: max(0, min(1, u)) ** 2

def dedo(d, x, y, esc=1.0, alpha=255):
    """cursor de mão (indicador + dedos dobrados + polegar); (x,y) = ponta do indicador, já em escala S"""
    k = S * esc
    fill = (250, 250, 250, alpha); line = (25, 25, 25, alpha)
    def rr(a, b, c, e, r):
        d.rounded_rectangle([x + a * k, y + b * k, x + c * k, y + e * k], r * k, fill=fill, outline=line, width=int(3 * S))
    rr(11, 30, 28, 78, 8); rr(27, 36, 44, 82, 8); rr(43, 44, 60, 86, 8)   # dedos dobrados
    rr(-12, 54, 60, 108, 16)                                                # palma
    rr(-34, 58, -8, 90, 12)                                                 # polegar
    rr(-11, 0, 11, 74, 11)                                                  # indicador
    d.rectangle([x - 8 * k, y + 56 * k, x + 8 * k, y + 70 * k], fill=fill)  # emenda indicador/palma

def quadro(t, msg):
    im = Image.new('RGBA', (W * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    cx = 0.0
    if t < 0.4: cx = (1 - ease_out(t / 0.4)) * 720
    elif t > 3.2: cx = ease_in((t - 3.2) / 0.4) * 720
    cy = 100; cw, ch = 580, 84
    x0 = cx; y0 = cy
    d.rounded_rectangle([x0 * S, y0 * S, (x0 + cw) * S, (y0 + ch) * S], 42 * S, fill=CARD)
    tam = 32
    while tam > 18 and d.textlength(msg, font=FT(tam)) > 300 * S: tam -= 2
    d.text(((x0 + 34) * S, (y0 + ch / 2) * S), msg, font=FT(tam), fill='white', anchor='lm')
    seg = t >= 1.5
    esc = 1.0
    if 1.4 <= t < 1.5: esc = 1 - 0.08 * ((t - 1.4) / 0.1)
    elif 1.5 <= t < 1.7: esc = 1.08 - 0.08 * ((t - 1.5) / 0.2)
    bw, bh = 210 * esc, 60 * esc
    bcx, bcy = x0 + 350 + 105, y0 + ch / 2
    d.rounded_rectangle([(bcx - bw / 2) * S, (bcy - bh / 2) * S, (bcx + bw / 2) * S, (bcy + bh / 2) * S], 30 * S, fill=CINZA if seg else AZUL)
    if not seg:
        d.text((bcx * S, bcy * S), 'Seguir', font=FT(30), fill='white', anchor='mm')
    else:
        d.text(((bcx + 14) * S, bcy * S), 'Seguindo', font=FT(26), fill='white', anchor='mm')
        # check desenhado
        ck = [(bcx - 82, bcy), (bcx - 72, bcy + 10), (bcx - 54, bcy - 9)]
        d.line([(a * S, b * S) for a, b in ck], fill='white', width=int(5 * S), joint='curve')
    if 1.5 <= t < 1.95:  # onda do clique
        u = (t - 1.5) / 0.45; r = (14 + 62 * u) * S; a = int(150 * (1 - u))
        d.ellipse([(bcx) * S - r, bcy * S - r, bcx * S + r, bcy * S + r], outline=(255, 255, 255, a), width=int(4 * S))
    if 0.8 <= t < 2.2:  # dedinho
        tx, ty = bcx - 6, bcy - 2
        sx, sy = tx + 150, ty + 150
        if t < 1.4:
            u = ease_out((t - 0.8) / 0.6); px, py = sx + (tx - sx) * u, sy + (ty - sy) * u; al = int(255 * min(1, (t - 0.8) / 0.15))
        elif t < 1.6:
            px, py = tx, ty + (4 if t >= 1.45 else 0); al = 255
        else:
            u = ease_in((t - 1.6) / 0.6); px, py = tx + (sx - tx) * u, ty + (sy - ty) * u; al = int(255 * (1 - u))
        dedo(d, px * S, py * S, 1.0, max(0, min(255, al)))
    return im.resize((W, H), Image.LANCZOS)

for k, m in enumerate(msgs, 1):
    tmp = f'{pasta}/_seg{k}'; shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
    for i in range(int(DUR * FPS)):
        quadro(i / FPS, m).save(f'{tmp}/{i:03d}.png')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', f'{tmp}/%03d.png', '-c:v', 'qtrle', '-pix_fmt', 'argb', f'{pasta}/seguir_{k}.mov'], check=True)
    if k > 1 or os.environ.get('KEEP') != '1': shutil.rmtree(tmp, ignore_errors=True)

# sons: entrada (whoosh), clique (estalo + batida grave), saída (whoosh mais curto/grave)
fl = ("[0]highpass=f=500,lowpass=f=7000,afade=t=in:d=0.15,afade=t=out:st=0.15:d=0.2,volume=1.6[w1];"
      "[1]bandpass=f=3200:width_type=h:w=3000,afade=t=out:st=0.004:d=0.04,volume=3.2[c1];"
      "[2]afade=t=out:d=0.06,volume=1.2[c2];"
      "[3]bandpass=f=2200:width_type=h:w=2000,afade=t=out:st=0.003:d=0.03,volume=1.4[c3];"
      "[4]highpass=f=300,lowpass=f=4500,afade=t=in:d=0.08,afade=t=out:st=0.08:d=0.2,volume=1.3[w2];"
      "[w1]adelay=0:all=1[a1];[c1]adelay=1500:all=1[a2];[c2]adelay=1500:all=1[a3];[c3]adelay=1585:all=1[a4];[w2]adelay=3220:all=1[a5];"
      "[a1][a2][a3][a4][a5]amix=inputs=5:normalize=0,apad=whole_dur=3.6,aresample=48000,alimiter=limit=0.7")
subprocess.run(['ffmpeg', '-v', 'error', '-y',
    '-f', 'lavfi', '-i', 'anoisesrc=d=0.35:c=pink:a=0.4',
    '-f', 'lavfi', '-i', 'anoisesrc=d=0.05:c=white:a=0.9',
    '-f', 'lavfi', '-i', 'sine=f=170:d=0.07',
    '-f', 'lavfi', '-i', 'anoisesrc=d=0.04:c=white:a=0.7',
    '-f', 'lavfi', '-i', 'anoisesrc=d=0.3:c=pink:a=0.4',
    '-filter_complex', fl, '-t', '3.6', f'{pasta}/seguir_sfx.wav'], check=True)
print('SEGUIR OK')

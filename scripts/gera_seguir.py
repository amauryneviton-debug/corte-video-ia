#!/usr/bin/env python3
"""Gera a animação do botão Seguir -> Seguindo com dedinho clicando e os sons (entrada, clique, saída).
Uso: gera_seguir.py <pasta>   (a cor do cartão segue <pasta>/estilo.txt, criado por make_overlays.py; FOLLOW_MSGS="a|b|c" troca os textos)
Saída: <pasta>/seguir_1..3.mov (RGBA, 3,6 s, 30 fps) e <pasta>/seguir_sfx_1..3.wav (3 variações de som, 3,6 s; o render alterna) + seguir_sfx.wav (= variação 1)."""
import os, sys, math, shutil, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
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

def _sprite():
    """mão real: emoji 'indicador para cima' (Noto Color Emoji, tom de pele médio), inclinada, com sombra suave. Retorna (imagem RGBA, ponta (x,y))."""
    f = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109)
    base = Image.new('RGBA', (136, 128), (0, 0, 0, 0))
    ImageDraw.Draw(base).text((0, 0), '\U0001F446\U0001F3FD', font=f, embedded_color=True)
    bb = base.getbbox(); base = base.crop(bb)
    a = base.split()[3]
    top = next(y for y in range(base.height) if max(a.crop((0, y, base.width, y + 1)).getdata()) > 128)
    xs = [x for x in range(base.width) if a.getpixel((x, top + 3)) > 128]
    tip = (sum(xs) / len(xs), top + 2)
    k = 1.25 * S                                   # tamanho final da mão (~145 px em tela de 1080)
    base = base.resize((int(base.width * k), int(base.height * k)), Image.LANCZOS); tip = (tip[0] * k, tip[1] * k)
    ang = 16                                       # inclina: ponta do dedo para cima e para a esquerda
    pad = 40 * S
    cv = Image.new('RGBA', (base.width + 2 * pad, base.height + 2 * pad), (0, 0, 0, 0)); cv.paste(base, (pad, pad)); tip = (tip[0] + pad, tip[1] + pad)
    cx0, cy0 = cv.width / 2, cv.height / 2
    cv = cv.rotate(ang, resample=Image.BICUBIC, expand=True)
    th = math.radians(ang); dx, dy = tip[0] - cx0, tip[1] - cy0
    tip = (cv.width / 2 + dx * math.cos(th) + dy * math.sin(th), cv.height / 2 - dx * math.sin(th) + dy * math.cos(th))
    sh = Image.new('RGBA', cv.size, (0, 0, 0, 0)); sh.putalpha(cv.split()[3].point(lambda v: int(v * 0.45)))
    sh = sh.filter(ImageFilter.GaussianBlur(9 * S))
    out = Image.new('RGBA', cv.size, (0, 0, 0, 0)); out.alpha_composite(sh, (int(10 * S), int(14 * S))); out.alpha_composite(cv)
    return out, tip
SPR, TIP = _sprite()

def dedo(im, x, y, esc=1.0, alpha=255):
    """cola a mão com a ponta do indicador em (x,y) (já em escala S); esc<1 = dedo pressionando; alpha = transparência"""
    spr = SPR if esc == 1.0 else SPR.resize((int(SPR.width * esc), int(SPR.height * esc)), Image.LANCZOS)
    if alpha < 255:
        spr = spr.copy(); spr.putalpha(spr.split()[3].point(lambda v: int(v * alpha / 255)))
    im.alpha_composite(spr, (int(x - TIP[0] * esc), int(y - TIP[1] * esc)))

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
        tx, ty = bcx + 34, bcy + 8
        sx, sy = tx + 170, ty + 190
        if t < 1.4:
            u = ease_out((t - 0.8) / 0.6); px, py = sx + (tx - sx) * u, sy + (ty - sy) * u; al = int(255 * min(1, (t - 0.8) / 0.15))
        elif t < 1.6:
            px, py = tx, ty + (6 if t >= 1.45 else 0); al = 255
        else:
            u = ease_in((t - 1.6) / 0.6); px, py = tx + (sx - tx) * u, ty + (sy - ty) * u; al = int(255 * (1 - u))
        dedo(im, px * S, py * S, 0.94 if 1.45 <= t < 1.6 else 1.0, max(0, min(255, al)))
    return im.resize((W, H), Image.LANCZOS)

for k, m in enumerate(msgs, 1):
    tmp = f'{pasta}/_seg{k}'; shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
    for i in range(int(DUR * FPS)):
        quadro(i / FPS, m).save(f'{tmp}/{i:03d}.png')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', f'{tmp}/%03d.png', '-c:v', 'qtrle', '-pix_fmt', 'argb', f'{pasta}/seguir_{k}.mov'], check=True)
    if k > 1 or os.environ.get('KEEP') != '1': shutil.rmtree(tmp, ignore_errors=True)

# sons: 3 variações (o render alterna entre elas a cada lembrete, para não ficar estático). Cada uma = entrada (0 s), clique (1,5 s) e saída (3,22 s).
def sfx(nome, fontes, filtro, mix):
    cmd = ['ffmpeg', '-v', 'error', '-y']
    for f in fontes: cmd += ['-f', 'lavfi', '-i', f]
    cmd += ['-filter_complex', filtro + mix + ',apad=whole_dur=3.6,aresample=48000,alimiter=limit=0.7,volume=-3dB', '-t', '3.6', f'{pasta}/{nome}']
    subprocess.run(cmd, check=True)

# 1) swoosh + estalo (o original)
sfx('seguir_sfx_1.wav',
    ['anoisesrc=d=0.35:c=pink:a=0.4', 'anoisesrc=d=0.05:c=white:a=0.9', 'sine=f=170:d=0.07', 'anoisesrc=d=0.04:c=white:a=0.7', 'anoisesrc=d=0.3:c=pink:a=0.4'],
    "[0]highpass=f=500,lowpass=f=7000,afade=t=in:d=0.15,afade=t=out:st=0.15:d=0.2,volume=1.6,adelay=0:all=1[a1];"
    "[1]bandpass=f=3200:width_type=h:w=3000,afade=t=out:st=0.004:d=0.04,volume=3.2,adelay=1500:all=1[a2];"
    "[2]afade=t=out:d=0.06,volume=1.2,adelay=1500:all=1[a3];"
    "[3]bandpass=f=2200:width_type=h:w=2000,afade=t=out:st=0.003:d=0.03,volume=1.4,adelay=1585:all=1[a4];"
    "[4]highpass=f=300,lowpass=f=4500,afade=t=in:d=0.08,afade=t=out:st=0.08:d=0.2,volume=1.3,adelay=3220:all=1[a5]",
    ';[a1][a2][a3][a4][a5]amix=inputs=5:normalize=0')

# 2) sininho de notificação + "pop" de toque + blip descendo
sfx('seguir_sfx_2.wav',
    ["aevalsrc='0.55*sin(2*PI*1319*t)*exp(-8*t)+0.30*sin(2*PI*1976*t)*exp(-10*t)+0.12*sin(2*PI*2637*t)*exp(-14*t)':d=0.55:s=48000",
     "aevalsrc='0.9*sin(2*PI*(900*t-3500*t*t))*exp(-34*t)':d=0.14:s=48000",
     "aevalsrc='0.35*sin(2*PI*(1700*t-5000*t*t))*exp(-16*t)':d=0.25:s=48000",
     'anoisesrc=d=0.03:c=white:a=0.6'],
    "[0]volume=1.0,adelay=0:all=1[a1];[1]adelay=1500:all=1[a2];[2]adelay=3220:all=1[a3];"
    "[3]highpass=f=2500,afade=t=out:st=0.002:d=0.025,volume=1.2,adelay=1500:all=1[a4]",
    ';[a1][a2][a3][a4]amix=inputs=4:normalize=0')

# 3) deslize suave + toque na tela (batida grave + tique) + deslize curto
sfx('seguir_sfx_3.wav',
    ['anoisesrc=d=0.4:c=pink:a=0.5', "aevalsrc='0.9*sin(2*PI*135*t)*exp(-30*t)':d=0.12:s=48000", 'anoisesrc=d=0.02:c=white:a=0.9',
     "aevalsrc='0.5*sin(2*PI*2300*t)*exp(-90*t)':d=0.05:s=48000", 'anoisesrc=d=0.28:c=pink:a=0.5', "aevalsrc='0.28*sin(2*PI*(660*t+900*t*t))*exp(-9*t)':d=0.3:s=48000"],
    "[0]bandpass=f=1800:width_type=h:w=2500,afade=t=in:d=0.2,afade=t=out:st=0.2:d=0.2,volume=2.0,adelay=0:all=1[a1];"
    "[1]volume=1.6,adelay=1500:all=1[a2];[2]highpass=f=3500,afade=t=out:st=0.002:d=0.016,volume=1.8,adelay=1500:all=1[a3];"
    "[3]adelay=1500:all=1[a4];[4]bandpass=f=1400:width_type=h:w=2000,afade=t=in:d=0.08,afade=t=out:st=0.1:d=0.18,volume=1.7,adelay=3220:all=1[a5];"
    "[5]adelay=1650:all=1[a6]",
    ';[a1][a2][a3][a4][a5][a6]amix=inputs=6:normalize=0')
shutil.copy(f'{pasta}/seguir_sfx_1.wav', f'{pasta}/seguir_sfx.wav')   # compatibilidade com render antigo
print('SEGUIR OK')

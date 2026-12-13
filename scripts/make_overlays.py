#!/usr/bin/env python3
"""Gera banner.png (manchete estilo notícia) e cta.png (chamada para seguir) em <pasta>.
Uso: make_overlays.py <pasta> "LINHA1|LINHA2|LINHA3(vermelha)" "subtítulo da manchete" "CTA1|CTA2|rodapé CTA" ["PERGUNTA1 L1|L2||PERGUNTA2 L1|L2"]
A 5ª entrada (opcional) gera engage1.png, engage2.png... (pedidos de comentário no meio do vídeo).
"""
import sys, os
from PIL import Image, ImageDraw, ImageFont
pasta, manchete, sub, cta = sys.argv[1:5]
engage = sys.argv[5] if len(sys.argv) > 5 else ''
F = lambda s, b=True: ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-%s.otf' % ('Bold' if b else 'Regular'), s)

# --- estilo da manchete (ver scripts/estilos.py): cj1a vermelho/branco, cj1b preto/vermelho, cj2a branco/verde, cj2c sem caixa + marca-texto amarelo.
# ESTILO=cj1 ou cj2 reveza sozinho entre os dois do conjunto; ESTILO=cj1a|cj1b|cj2a|cj2c força; sem ESTILO = cj1a (clássico).
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from estilos import resolve, PAL
ESTILO = resolve(pasta, os.environ.get('ESTILO', ''))
P = PAL[ESTILO]
print('estilo da manchete:', ESTILO)
b = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(b)
def ajusta(txt, tam, maxw):
    while tam > 30 and d.textlength(txt, font=F(tam)) > maxw: tam -= 2
    return tam
linhas = manchete.split('|')
baixo = 1175 if os.environ.get('COBRE_BAIXO') else 1040   # COBRE_BAIXO=1: estende o painel até o degradê para tampar a legenda do original nos primeiros segundos
if ESTILO == 'cj2c':
    # sem caixa: degradê escuro + texto grande com contorno + última linha em marca-texto
    for yy in range(450, 1250):
        a = int(215 * min(1, (yy - 450) / 420)); d.line([(0, yy), (1080, yy)], fill=(0, 0, 0, 255 if (os.environ.get('COBRE_BAIXO') and yy > 900) else a))
    y = 690
    for l in linhas[:-1]:
        d.text((60, y), l, font=F(ajusta(l, 76, 960)), fill='white', stroke_width=3, stroke_fill=(0, 0, 0, 255)); y += 88
    l = linhas[-1]; t = ajusta(l, 88, 960); w = d.textlength(l, font=F(t))
    d.rectangle([50, y + 4, 60 + w + 16, y + t + 24], fill=P['acc']); d.text((60, y + 6), l, font=F(t), fill=(10, 10, 10, 255))
    if sub.strip(): d.text((60, y + t + 44), sub, font=F(38, False), fill=(225, 225, 225, 255), stroke_width=2, stroke_fill=(0, 0, 0, 255))
else:
    tag = os.environ.get('TAG') or P['tag']
    if os.environ.get('COBRE_TAG'): d.rectangle([40, 616, 1040, 704], fill=P['acc'])   # faixa na largura toda, para tampar a etiqueta/manchete do original
    else: d.rectangle([40, 640, 40 + int(d.textlength(tag, font=F(40))) + 40, 704], fill=P['acc'])
    d.text((60, 650 if not os.environ.get('COBRE_TAG') else 638), tag, font=F(40), fill=P['tagtxt'])
    d.rectangle([40, 704, 1040, baixo], fill=P['painel'])
    if P.get('barra'): d.rectangle([40, 704, 54, baixo], fill=P['acc'])
    y = 722
    for i, l in enumerate(linhas):
        d.text((64 + (10 if P.get('barra') else 0), y), l, font=F(ajusta(l, 66, 900 if P.get('barra') else 920)), fill=P['ult'] if i == len(linhas) - 1 else P['txt']); y += 74
    d.text((64 + (10 if P.get('barra') else 0), 960), sub, font=F(40, False), fill=P['sub'])
# lembretes de seguir (follow1..3.png): pílula pequena, animada no render; texto neutro de plataforma (mesmo vídeo vai pro Instagram e pro Facebook)
ACC = P['acc']; FUNDO = P['pilula']
msgs = os.environ.get('FOLLOW_MSGS', 'SEGUE O PERFIL|NÃO PERCA OS PRÓXIMOS|GOSTOU? SEGUE').split('|')
for k, m in enumerate(msgs, 1):
    f = Image.new('RGBA', (560, 84), (0, 0, 0, 0)); g = ImageDraw.Draw(f)
    g.rounded_rectangle([0, 0, 559, 83], 42, fill=FUNDO)
    g.ellipse([10, 10, 74, 74], fill=ACC)
    g.rectangle([32, 40, 52, 44], fill='white'); g.rectangle([40, 32, 44, 52], fill='white')
    tam = 34
    while tam > 20 and g.textlength(m, font=F(tam)) > 450: tam -= 2
    g.text((92, 42), m, font=F(tam), fill='white', anchor='lm')
    f.save(f'{pasta}/follow{k}.png')
b.save(f'{pasta}/banner.png')
c = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
l1, l2, rod = cta.split('|')
if P['cta'] == 'barra':
    d.rounded_rectangle([60, 1440, 1020, 1690], 26, fill=P['ctafundo']); d.rounded_rectangle([60, 1440, 78, 1690], 9, fill=P['acc'])
else:
    d.rectangle([60, 1440, 1020, 1690], fill=P['ctafundo'])
d.text((100, 1470), l1, font=F(ajusta(l1, 66, 880)), fill=P['ctatxt']); d.text((100, 1550), l2, font=F(ajusta(l2, 66, 880)), fill=P['ctatxt'])
d.text((100, 1630), rod, font=F(40, False), fill=P['ctarod'])
c.save(f'{pasta}/cta.png')

# pedidos de interação: pílula escura no alto da tela (longe das legendas do original e dos botões do Instagram)
for k, pergunta in enumerate([x for x in engage.split('||') if x.strip()], 1):
    e = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(e)
    ls = pergunta.split('|'); h = 110 + 66 * len(ls)
    d.rounded_rectangle([40, 110, 900, 110 + h], radius=34, fill=(15, 15, 15, 215))
    d.rounded_rectangle([64, 134, 392, 190], radius=18, fill=P['acc']); d.text((84, 140), 'COMENTA AQUI', font=F(34), fill=P['tagtxt'])
    y = 214
    for l in ls:
        d.text((68, y), l, font=F(ajusta(l, 56, 800)), fill='white'); y += 66
    e.save(f'{pasta}/engage{k}.png')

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
b = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(b)
if os.environ.get('ESTILO') == 'cj2':
    # estilo do conjunto 2 (doutor): painel azul-marinho com detalhe verde-água, mais clean e "clínico"
    AZUL, VERDE = (14, 38, 66, 255), (24, 190, 175, 255)
    d.rounded_rectangle([40, 650, 1040, 1040], 26, fill=AZUL)
    d.rounded_rectangle([40, 650, 58, 1040], 9, fill=VERDE)
    d.rounded_rectangle([84, 674, 372, 726], 26, fill=VERDE); d.text((228, 700), 'EM DESTAQUE', font=F(30), fill=(8, 28, 50, 255), anchor='mm')
    def ajusta(txt, tam, maxw):
        while tam > 30 and d.textlength(txt, font=F(tam)) > maxw: tam -= 2
        return tam
    linhas = manchete.split('|'); y = 752
    for i, l in enumerate(linhas):
        d.text((84, y), l, font=F(ajusta(l, 62, 900)), fill=VERDE if i == len(linhas) - 1 else (255, 255, 255, 255)); y += 70
    d.text((84, 968), sub, font=F(36, False), fill=(190, 205, 220, 255))
else:
    # COBRE_TAG=1: faixa vermelha na largura toda, para tampar a etiqueta/manchete do vídeo original nos primeiros segundos
    if os.environ.get('COBRE_TAG'):
        d.rectangle([40, 616, 1040, 704], fill=(200, 16, 30, 255)); d.text((60, 638), 'VIRALIZOU', font=F(40), fill='white')
    else:
        d.rectangle([40, 640, 300, 704], fill=(200, 16, 30, 255)); d.text((60, 650), 'VIRALIZOU', font=F(40), fill='white')
    # COBRE_BAIXO=1: estende a caixa branca até o degradê para tampar a legenda do original nos primeiros segundos
    d.rectangle([40, 704, 1040, 1175 if os.environ.get('COBRE_BAIXO') else 1040], fill=(255, 255, 255, 255))
    def ajusta(txt, tam, maxw):
        while tam > 30 and d.textlength(txt, font=F(tam)) > maxw: tam -= 2
        return tam
    linhas = manchete.split('|'); y = 722
    for i, l in enumerate(linhas):
        d.text((64, y), l, font=F(ajusta(l, 66, 920)), fill=(200, 16, 30, 255) if i == len(linhas) - 1 else (15, 15, 15, 255)); y += 74
    d.text((64, 960), sub, font=F(40, False), fill=(90, 90, 90, 255))
# lembretes de seguir (follow1..3.png): pílula pequena, animada no render; texto neutro de plataforma (mesmo vídeo vai pro Instagram e pro Facebook)
cj2 = os.environ.get('ESTILO') == 'cj2'
ACC = (24, 190, 175, 255) if cj2 else (200, 16, 30, 255)
FUNDO = (14, 38, 66, 255) if cj2 else (20, 20, 20, 255)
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
if os.environ.get('ESTILO') == 'cj2':
    d.rounded_rectangle([60, 1440, 1020, 1690], 26, fill=(14, 38, 66, 245)); d.rounded_rectangle([60, 1440, 78, 1690], 9, fill=(24, 190, 175, 255))
else:
    d.rectangle([60, 1440, 1020, 1690], fill=(200, 16, 30, 235))
d.text((100, 1470), l1, font=F(ajusta(l1, 66, 880)), fill='white'); d.text((100, 1550), l2, font=F(ajusta(l2, 66, 880)), fill='white')
d.text((100, 1630), rod, font=F(40, False), fill=(255, 230, 230))
c.save(f'{pasta}/cta.png')

# pedidos de interação: pílula escura no alto da tela (longe das legendas do original e dos botões do Instagram)
for k, pergunta in enumerate([x for x in engage.split('||') if x.strip()], 1):
    e = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(e)
    ls = pergunta.split('|'); h = 110 + 66 * len(ls)
    d.rounded_rectangle([40, 110, 900, 110 + h], radius=34, fill=(15, 15, 15, 215))
    d.rounded_rectangle([64, 134, 392, 190], radius=18, fill=(200, 16, 30, 255)); d.text((84, 140), 'COMENTA AQUI', font=F(34), fill='white')
    y = 214
    for l in ls:
        d.text((68, y), l, font=F(ajusta(l, 56, 800)), fill='white'); y += 66
    e.save(f'{pasta}/engage{k}.png')

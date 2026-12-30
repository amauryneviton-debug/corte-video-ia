# Bustos padronizados v3: foto melhorada (upscale Higgsfield) + recorte Higgsfield,
# todos com os olhos na mesma altura e o rosto do mesmo tamanho (pelos pontos do rosto em hd/landmarks.json).
# uso: python3 bust2.py [ids...]   -> bust_<id>.png (900x770, fundo transparente)
import json, sys, os, math, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
from bust import fill_bg, retouch

OW, OH = 900, 770        # mesma proporção dos bustos anteriores
EY = 262                 # altura da linha dos olhos no busto
EC = 168                 # distância olhos -> queixo no busto (define o tamanho do rosto)
LM = json.load(open('hd/landmarks.json'))
# ajustes finos por pessoa: z = escala extra, dx = desloca o centro (em múltiplos de EC, + = mostra mais à direita da foto)
ADJ = {
 'm3': {'z': 1.12, 'dx': 0.55},   # de perfil e com a cabeça inclinada: o olho-queixo vertical fica menor
 'p6': {'z': 1.04},               # olhando para cima
 'p3': {'wb': [1.0, 1.0, 0.90], 'lv': 0.8},   # foto com luz azul de palco e sem contraste: corrige cor e níveis
 's2': {'dx': 0.0},
}

def make(k, out=None):
    L = LM[k]; a = ADJ.get(k, {})
    ex = (L['le'][0] + L['re'][0]) / 2; ey = (L['le'][1] + L['re'][1]) / 2
    ec = math.dist((ex, ey), L['chin'])
    s = EC / ec * a.get('z', 1.0)
    cx = (ex + L['chin'][0] + L['nose'][0]) / 3 + a.get('dx', 0) * ec
    im = Image.open(f'hd/{k}.png').convert('RGBA')
    # recorte na foto: largura OW/s, olhos em EY/s
    x0 = cx - OW / s / 2; y0 = ey - EY / s
    box = (x0, y0, x0 + OW / s, y0 + OH / s)
    bi = tuple(int(round(v)) for v in box)
    cr = Image.new('RGBA', (bi[2] - bi[0], bi[3] - bi[1]), (0, 0, 0, 0)); cr.paste(im.crop(bi), (0, 0))
    ca = np.array(cr)
    if 'wb' in a or 'lv' in a:
        f = ca[..., :3].astype(np.float32)
        if 'wb' in a: f = f * np.array(a['wb'])[None, None, :]
        if 'lv' in a:   # níveis: estica 1%..99.5% dos pixels da pessoa, misturado com a força lv
            m = ca[..., 3] > 200; lo = np.percentile(f[m], 1, axis=0); hi = np.percentile(f[m], 99.5, axis=0)
            g = (f - lo) / np.maximum(hi - lo, 1) * 255; f = f * (1 - a['lv']) + g * a['lv']
        ca[..., :3] = np.clip(f, 0, 255).astype(np.uint8)
    ca[..., :3] = fill_bg(ca[..., :3], ca[..., 3], 1)
    cr = Image.fromarray(ca).resize((OW, OH), Image.LANCZOS)
    ar = np.array(cr)
    # tira pedaços soltos (mão ou objeto cortado pela borda, sem ligação com o corpo)
    import cv2
    n, lab, st, _ = cv2.connectedComponentsWithStats((ar[..., 3] > 25).astype(np.uint8), connectivity=8)
    if n > 2:
        big = st[1:, 4].max(); keep = np.zeros(n, bool); keep[1:] = st[1:, 4] >= 0.2 * big
        ar[..., 3] = np.where(keep[lab], ar[..., 3], 0)
    sc = OW / (bi[2] - bi[0])
    top = (L['top'][1] - bi[1]) * sc - 0.35 * EC
    head = ((ex - bi[0]) * sc, top, (L['chin'][1] - bi[1]) * sc)
    rgb = retouch(ar[..., :3], ar[..., 3].astype(np.float32), head)
    al = ar[..., 3].astype(np.float32)
    xs = np.arange(OW); r = np.clip(np.minimum(xs, OW - 1 - xs) / (OW * a.get('side', 0.07)), 0, 1)
    ys = np.arange(OH); b = np.clip((OH - 1 - ys) / (OH * 0.22), 0, 1) ** 1.3
    al = al * r[None, :] * b[:, None]
    Image.fromarray(np.dstack([rgb, al.astype(np.uint8)])).save(out or f'bust_{k}.png')
    return round(s, 3), bi

if __name__ == '__main__':
    ks = sys.argv[1:] or list(LM)
    for k in ks: print(k, make(k))

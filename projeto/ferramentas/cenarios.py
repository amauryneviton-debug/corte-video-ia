"""Cenários imersivos que mudam com a fala (desenhados em código, sem internet).
uso: python cenarios.py <projeto> [--quadros]  -> <projeto>/cenas/fundo.mp4 (1080x1920, 30 fps, mesmo tempo do cortado)
--quadros: só grava 1 quadro de cada cenário em cenas/cenario-N.jpg para conferir."""
import sys, os, subprocess
import numpy as np
from PIL import Image, ImageFilter

P = sys.argv[1]
SO_QUADROS = '--quadros' in sys.argv
W, H, FPS = 1080, 1920, 30
w, h = 540, 960                                     # desenha em meia resolução (fundo fica levemente desfocado)
rng = np.random.default_rng(3)
Y = np.linspace(0, 1, h, dtype=np.float32)[:, None]
X = np.linspace(0, 1, w, dtype=np.float32)[None, :]


def fbm(ww, hh, oit=6, base=2):
    acc = np.zeros((hh, ww), np.float32); amp = 1.0; tot = 0
    for o in range(oit):
        s = base * 2 ** o
        r = rng.random((max(2, int(s * hh / ww) + 2), s + 2)).astype(np.float32)
        acc += np.asarray(Image.fromarray((r * 255).astype(np.uint8)).resize((ww, hh), Image.BICUBIC), np.float32) / 255 * amp
        tot += amp; amp *= 0.55
    return acc / tot


def degrade(paradas):
    out = np.zeros((h, 1, 3), np.float32)
    for c in range(3):
        out[:, 0, c] = np.interp(Y[:, 0], [p[0] for p in paradas], [p[1][c] for p in paradas])
    return np.repeat(out, w, axis=1)


def topo_escuro(img, forca=0.45):                    # escurece o topo para o título branco ler bem
    return img * (1 - forca * np.clip(1 - Y / 0.28, 0, 1) ** 1.5)[..., None]


def cor(*c):
    return np.array(c, np.float32)


# ---------- 1. luz do céu: nuvens douradas e raios descendo (entregue ao Senhor) ----------
NUV1 = fbm(int(w * 1.5), h, 7, 3)
def ceu_luz(t):
    img = degrade([(0, (150, 110, 60)), (0.35, (235, 190, 120)), (0.7, (255, 225, 170)), (1, (255, 240, 210))])
    off = int(t * 10)
    n = np.clip((NUV1[:, off:off + w] - 0.42) * 2.2, 0, 1)[..., None]
    img = img * (1 - n * 0.5) + cor(255, 248, 232) * n * 0.5
    dx = X - 0.5; dy = Y + 0.15
    ang = np.arctan2(dx, dy)
    raios = (0.5 + 0.5 * np.sin(ang * 22 + t * 0.4)) ** 4 * np.exp(-np.abs(ang) * 1.5) * np.clip(1.1 - Y, 0, 1)
    img = img + cor(255, 235, 180) * raios[..., None] * 0.55
    return topo_escuro(img, 0.5)


# ---------- 2. montanhas ao amanhecer (Ele o sustentará) ----------
def cume(seed, n=8):
    r = np.random.default_rng(seed)
    v = np.zeros(w * 2, np.float32); amp = 1
    for o in range(n):
        pts = r.random(2 ** o + 2)
        v += np.interp(np.linspace(0, 2 ** o + 1, w * 2), np.arange(2 ** o + 2), pts) * amp; amp *= 0.5
    return v / 2
CUMES = [(cume(11), 0.50, 0.22, cor(150, 140, 135)), (cume(12), 0.60, 0.22, cor(85, 90, 100)), (cume(13), 0.72, 0.20, cor(35, 40, 48))]
def montanha(t):
    img = degrade([(0, (70, 110, 160)), (0.20, (230, 170, 110)), (0.40, (255, 200, 120)), (0.55, (255, 230, 170)), (1, (255, 230, 170))])
    d = np.sqrt((X - 0.62) ** 2 + ((Y - 0.36) * 1.78) ** 2)
    img = img + cor(255, 230, 170) * (np.exp(-(d / 0.18) ** 2) * 0.8)[..., None]
    for k, (c, base, alt, col) in enumerate(CUMES):
        off = int(t * (6 + k * 8))
        topo = base - c[off:off + w] * alt
        m = (Y > topo[None, :]).astype(np.float32)
        nevoa = np.clip((Y - topo[None, :]) * 6, 0, 1) * 0.25
        col_ = col * (1 - nevoa[..., None]) + cor(255, 200, 150) * nevoa[..., None]
        img = img * (1 - m[..., None]) + col_ * m[..., None]
    return topo_escuro(img, 0.35)


# ---------- 3. farol firme na tempestade (o justo não cai) ----------
NUV3 = fbm(int(w * 1.5), h, 7, 3)
CHUVA = rng.random((h, w)).astype(np.float32)
def farol(t):
    img = degrade([(0, (15, 25, 35)), (0.5, (40, 60, 75)), (0.68, (55, 75, 85)), (0.70, (20, 35, 45)), (1, (10, 20, 28))])
    off = int(t * 30)
    n = np.clip((NUV3[:, off:off + w] - 0.45) * 2.5, 0, 1)[..., None] * (Y < 0.7)[..., None]
    img = img * (1 - n * 0.6) + cor(10, 15, 20) * n * 0.6
    mar = (Y > 0.69)
    ondas = 0.5 + 0.5 * np.sin(X * 60 + np.sin(Y * 90) * 2 + t * 3) * np.sin(Y * 180 - t * 4)
    img = img + (cor(120, 150, 160) * (ondas ** 6 * mar * 0.35)[..., None])
    fx, base_y, topo_y = 0.82, 0.70, 0.30                     # farol à direita (a pessoa cobre o centro)
    larg = 0.030 + (Y - topo_y) / (base_y - topo_y) * 0.02
    corpo = (np.abs(X - fx) < larg) & (Y > topo_y) & (Y < base_y)
    faixa = (np.floor((Y - topo_y) / 0.06) % 2 == 0)
    col_f = np.where(faixa[..., None], cor(220, 220, 215), cor(170, 30, 35))
    img = np.where(corpo[..., None], col_f * 0.55, img)
    lanterna = (np.abs(X - fx) < 0.028) & (Y > topo_y - 0.035) & (Y < topo_y)
    img = np.where(lanterna[..., None], cor(255, 240, 190), img)
    a = t * 1.6
    dx = X - fx; dy = (Y - (topo_y - 0.018)) * 1.78
    ang = np.arctan2(dy, dx); dif = np.angle(np.exp(1j * (ang - np.pi - 0.15 * np.sin(a))))
    feixe = np.exp(-(dif / 0.12) ** 2) * np.exp(-np.sqrt(dx ** 2 + dy ** 2) * 1.2) * (0.6 + 0.4 * np.sin(a * 2))
    brilho = np.exp(-((dx ** 2 + dy ** 2) / 0.003))
    img = img + cor(255, 235, 180) * (feixe * 0.9 + brilho * 1.2)[..., None]
    gotas = np.roll(CHUVA, int(t * 900) % h, axis=0)
    gotas = (gotas > 0.995).astype(np.float32)
    gotas = np.asarray(Image.fromarray((gotas * 255).astype(np.uint8)).filter(ImageFilter.BoxBlur(0)).resize((w, h)), np.float32) / 255
    img = img + cor(180, 200, 210) * (np.maximum(gotas, np.roll(gotas, 6, 0)) * 0.6)[..., None]
    raio_ = max(0.0, 1 - abs(t - 2.1) * 6)                     # relâmpago perto do "cair"
    img = img + cor(200, 220, 255) * raio_ * 0.6 * np.clip(1 - Y, 0, 1)[..., None]
    return topo_escuro(img, 0.2)


# ---------- 4. luzes quentes de coração (leva para o seu coração) ----------
BOK = [(rng.random(), rng.random(), 0.02 + rng.random() * 0.06, rng.random() * 6.28, 0.4 + rng.random() * 0.6) for _ in range(45)]
def coracao(t):
    img = degrade([(0, (40, 18, 12)), (0.5, (90, 40, 20)), (1, (50, 20, 12))])
    d = np.sqrt((X - 0.5) ** 2 + ((Y - 0.4) * 1.78) ** 2)
    img = img + cor(255, 150, 70) * (np.exp(-(d / 0.35) ** 2) * 0.5)[..., None]
    for bx, by, r, fase, lum in BOK:
        cx = bx + 0.02 * np.sin(t * 0.8 + fase); cy = (by - t * 0.02) % 1.0
        dd = np.sqrt((X - cx) ** 2 + ((Y - cy) * 1.78) ** 2) / r      # bokeh redondo
        m = np.clip((1 - dd) * 6, 0, 1) * (0.7 + 0.3 * (dd < 0.92)) * (0.5 + 0.5 * np.sin(t * 2 + fase)) * lum
        img = img + cor(255, 170, 90) * m[..., None] * 0.55
    return topo_escuro(img, 0.3)


# ---------- 5. estrada ao nascer do sol, andando para frente (movimento gera movimento) ----------
def estrada(t):
    hz = 0.50
    img = degrade([(0, (60, 110, 170)), (0.35, (250, 190, 120)), (hz, (255, 230, 170)), (hz + 0.001, (90, 110, 50)), (1, (50, 70, 30))])
    d = np.sqrt((X - 0.5) ** 2 + ((Y - hz) * 1.78) ** 2)
    img = img + cor(255, 230, 170) * (np.exp(-(d / 0.12) ** 2) * 0.9)[..., None] * (Y < hz + 0.02)[..., None]
    prof = np.clip(Y - hz, 1e-3, 1)
    meia = 0.03 + prof * 1.1
    pista = (np.abs(X - 0.5) < meia) & (Y > hz)
    img = np.where(pista[..., None], cor(55, 55, 60) * (0.6 + prof[..., :] * 0.8)[..., None] + 0, img)
    z = 1 / prof
    tracej = (np.sin(z * 0.8 + t * 9) > 0.3) & (np.abs(X - 0.5) < 0.004 + prof * 0.03) & (Y > hz)
    img = np.where(tracej[..., None], cor(250, 220, 120), img)
    campo = (~pista) & (Y > hz)
    linhas = (0.5 + 0.5 * np.sin(z * 2 + t * 9)) ** 8
    img = img + (cor(200, 180, 80) * (linhas * campo * 0.25)[..., None])
    luz = np.exp(-np.abs(X - 0.5) * 3) * np.clip(1 - (Y - hz) * 3, 0, 1) * (Y > hz)
    img = img + cor(255, 200, 120) * (luz * 0.35)[..., None]
    return topo_escuro(img, 0.35)


# trechos: (começa em s, cenário)  — tempos das palavras no cortado.mp4
CENAS = [(0.0, ceu_luz), (5.80, montanha), (7.00, farol), (10.20, coracao), (11.85, estrada)]
DUR = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0',
                                     os.path.join(P, 'cortado-original.mp4')]).decode()) + 0.3
FUSAO = 0.25


def quadro(t):
    k = max(i for i, (s, _) in enumerate(CENAS) if t >= s)
    s0, f = CENAS[k]
    im = f(t - s0)
    if k > 0 and t - s0 < FUSAO:                    # fusão com o cenário anterior
        sp, fp = CENAS[k - 1]; a = (t - s0) / FUSAO
        im = fp(t - sp) * (1 - a) + im * a
    zoom = 1 + 0.04 * (t - s0)                        # leve avanço de câmera em cada cenário
    pil = Image.fromarray(np.clip(im, 0, 255).astype(np.uint8))
    cw, ch = w / zoom, h / zoom
    pil = pil.resize((W, H), Image.BICUBIC, box=((w - cw) / 2, (h - ch) / 2, (w + cw) / 2, (h + ch) / 2))
    return pil.filter(ImageFilter.GaussianBlur(2))


os.makedirs(os.path.join(P, 'cenas'), exist_ok=True)
if SO_QUADROS:
    ims = [quadro(s + 1.0).resize((270, 480)) for s, _ in CENAS]
    tira = Image.new('RGB', (270 * len(ims), 480))
    for i, im in enumerate(ims):
        tira.paste(im, (270 * i, 0))
    tira.save(os.path.join(P, 'cenas', 'cenarios.jpg')); print('ok'); sys.exit()
saida = os.path.join(P, 'cenas', 'fundo.mp4')
enc = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', saida], stdin=subprocess.PIPE)
for i in range(int(DUR * FPS)):
    enc.stdin.write(quadro(i / FPS).tobytes())
enc.stdin.close(); enc.wait()
print('fundo:', saida)

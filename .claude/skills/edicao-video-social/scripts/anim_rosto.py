#!/usr/bin/env python3
"""Amostra da animacao no rosto (cena 'testa, glabela, canto de olho, nariz', bruto 191.3-200.5).
Marcacao manual no quadro de referencia (199.0) + rastreamento da pele (LK) + mistura so sobre pele.
Uso: anim_rosto.py <bruto.mov> <saida_dir>
"""
import json, math, os, subprocess, sys
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

BRUTO, OUT = sys.argv[1:3]
os.makedirs(OUT, exist_ok=True)
W, H, FPS = 1080, 1920, 30
T0, T1, TREF = 191.3, 200.5, 199.0
N = int(round((T1 - T0) * FPS))
IREF = int(round((TREF - T0) * FPS))
FONTS = "/usr/share/fonts/opentype/inter"
GOLD = (66, 197, 245)          # BGR
GOLDL = (150, 225, 255)        # dourado claro (nucleo da linha)

# ---------------------------------------------------------------- 1) quadros
dec = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(T0), "-t", str(T1 - T0), "-i", BRUTO,
                      "-vf", f"fps={FPS},scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"],
                     capture_output=True, check=True).stdout
frames = np.frombuffer(dec, np.uint8).reshape(-1, H, W, 3)[:N]
N = len(frames)
print("quadros:", N, flush=True)

def skin_mask(bgr):
    hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)
    h, s, v = hsv[..., 0], hsv[..., 1], hsv[..., 2]
    m = ((h >= 3) & (h <= 24) & (s >= 70) & (v >= 70)).astype(np.uint8) * 255
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((17, 17), np.uint8))
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    return m

# ---------------------------------------------------------------- 2) rastreamento da pele
grays = [cv2.cvtColor(f, cv2.COLOR_BGR2GRAY) for f in frames]
def passo(i, j):
    m = skin_mask(frames[i]); m[:1300] = 0
    pts = cv2.goodFeaturesToTrack(grays[i], 500, 0.01, 9, mask=m)
    if pts is None or len(pts) < 12: return np.eye(3)
    p1, st, _ = cv2.calcOpticalFlowPyrLK(grays[i], grays[j], pts, None, winSize=(31, 31), maxLevel=3)
    ok = st.ravel() == 1
    if ok.sum() < 12: return np.eye(3)
    M, inl = cv2.estimateAffinePartial2D(pts[ok], p1[ok], method=cv2.RANSAC, ransacReprojThreshold=2.0)
    if M is None: return np.eye(3)
    A = np.eye(3); A[:2] = M; return A

T = [np.eye(3) for _ in range(N)]
for i in range(IREF, N - 1): T[i + 1] = passo(i, i + 1) @ T[i]
for i in range(IREF, 0, -1): T[i - 1] = passo(i, i - 1) @ T[i]
desl = [float(np.hypot(t[0, 2], t[1, 2])) for t in T]
print(f"deslocamento max da camera vs referencia: {max(desl):.1f}px", flush=True)

# ---------------------------------------------------------------- 3) geometria (coordenadas do quadro 199.0)
def bez(p0, p1, p2, n=30):
    return [((1-t)**2*p0[0]+2*(1-t)*t*p1[0]+t*t*p2[0], (1-t)**2*p0[1]+2*(1-t)*t*p1[1]+t*t*p2[1]) for t in np.linspace(0, 1, n)]

TESTA_TOP = [(700, 1292), (775, 1274), (845, 1264)]
TESTA_END = [(690, 1512), (768, 1518), (840, 1524)]
testa = [bez(a, ((a[0] + b[0]) / 2 - 30, (a[1] + b[1]) / 2), b) for a, b in zip(TESTA_TOP, TESTA_END)]
testa_zona = TESTA_TOP + TESTA_END[::-1]
glab = [bez((572, 1360), (615, 1340), (655, 1336)), bez((588, 1392), (632, 1372), (676, 1372))]
glab_zona = [(572, 1352), (660, 1326), (682, 1380), (588, 1400)]
canto = [bez((600, 1492), (655, 1470), (708, 1466)), bez((600, 1494), (662, 1508), (724, 1522)),
         bez((598, 1498), (645, 1535), (694, 1570))]
canto_zona = [(598, 1470), (730, 1450), (740, 1590), (590, 1520)]
nariz = bez((522, 1372), (452, 1382), (386, 1420))
nariz_zona = [(530, 1360), (440, 1372), (372, 1408), (386, 1448), (470, 1428), (530, 1398)]

ZONAS = {  # nome: (inicio_s, rotulo, pos_rotulo, ponto_guia)
    "testa": (192.5, "Testa", (690, 1170), (772, 1268)),
    "glab": (194.5, "Glabela", (350, 1195), (585, 1362)),
    "canto": (196.0, "Canto dos olhos", (640, 1640), (655, 1535)),
    "nariz": (198.7, "Nariz", (60, 1300), (430, 1396)),
}
FIM_ZONAS = 200.2

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def estado(nome, t):
    """progresso do desenho (0-1) e intensidade (1 quando citada, 0.38 depois)."""
    t0 = ZONAS[nome][0]
    prog = clamp((t - t0) / 0.7)
    cheio = clamp((t - t0) / 0.35) * (1 - clamp((t - (t0 + 1.7)) / 0.5) * 0.62)
    fade = 1 - clamp((t - FIM_ZONAS) / 0.3)
    return prog, max(cheio, 0.0) * fade

def apply(M, pts):
    a = np.array(pts, np.float32).reshape(-1, 1, 2)
    return cv2.transform(a, M[:2]).reshape(-1, 2)

def pill(draw, xy, texto, alpha):
    f = ImageFont.truetype(f"{FONTS}/Inter-SemiBold.otf", 34)
    x0, y0, x1, y1 = draw.textbbox((0, 0), texto, font=f)
    pw, ph = x1 - x0 + 40, y1 - y0 + 26; x, y = int(xy[0]), int(xy[1])
    a = int(255 * alpha)
    draw.rounded_rectangle((x, y, x + pw, y + ph), 14, fill=(18, 18, 18, int(215 * alpha)))
    draw.rectangle((x, y, x + 6, y + ph), fill=(245, 197, 66, a))
    draw.text((x + 24, y + 12 - y0), texto, font=f, fill=(255, 255, 255, a))
    return pw, ph

# ---------------------------------------------------------------- 4) desenho por quadro
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
                        "-i", "-", "-an", "-c:v", "libx264", "-crf", "15", "-preset", "fast", "-pix_fmt", "yuv420p",
                        f"{OUT}/anim_marcas.mp4"], stdin=subprocess.PIPE)

def poly(canvas, pts, cor, esp, prog=1.0):
    n = max(2, int(len(pts) * prog))
    cv2.polylines(canvas, [np.round(pts[:n]).astype(np.int32).reshape(-1, 1, 2)], False, cor, esp, cv2.LINE_AA)

for i in range(N):
    t = T0 + i / FPS; M = T[i]; f = frames[i].astype(np.float32)
    skin = cv2.GaussianBlur(skin_mask(frames[i]), (0, 0), 3).astype(np.float32) / 255.0
    glow = np.zeros((H, W), np.uint8); core = np.zeros((H, W), np.uint8); zona = np.zeros((H, W), np.uint8)
    rotulos = []
    pulso = 0.92 + 0.08 * math.sin(t * 5.0)
    grupos = {"testa": (testa, testa_zona), "glab": (glab, glab_zona), "canto": (canto, canto_zona), "nariz": ([nariz], nariz_zona)}
    for nome, (linhas, zpts) in grupos.items():
        prog, inten = estado(nome, t)
        if inten <= 0.01 and prog <= 0: continue
        a = inten * pulso
        for ln in linhas:
            p = apply(M, ln)
            poly(glow, p, int(255 * a), 13, prog); poly(core, p, int(255 * a), 3, prog)
        cv2.fillPoly(zona, [np.round(apply(M, zpts)).astype(np.int32)], int(255 * a * clamp(prog * 1.3)))
        if inten > 0.05:
            rotulos.append((nome, inten, apply(M, [ZONAS[nome][2], ZONAS[nome][3]])))
    g = cv2.GaussianBlur(glow, (0, 0), 9).astype(np.float32) / 255.0 * skin
    z = cv2.GaussianBlur(zona, (0, 0), 16).astype(np.float32) / 255.0 * skin
    c = cv2.GaussianBlur(core, (0, 0), 0.8).astype(np.float32) / 255.0 * skin
    for k, cor in enumerate(GOLD):            # brilho "screen" na zona e nas linhas
        f[..., k] = f[..., k] + (255 - f[..., k]) * np.clip(g * 0.65 + z * 0.22, 0, 1) * (cor / 255.0)
    for k, cor in enumerate(GOLDL):           # nucleo fino e nitido
        f[..., k] = f[..., k] * (1 - c * 0.95) + cor * c * 0.95
    out = np.clip(f, 0, 255).astype(np.uint8)
    if rotulos:
        im = Image.fromarray(cv2.cvtColor(out, cv2.COLOR_BGR2RGB)); ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        for nome, inten, (pp, pg) in rotulos:
            al = clamp((inten - 0.3) / 0.7) if inten < 1 else 1.0
            al = clamp(inten * 1.2)
            d.line([tuple(pg), (pp[0] + 60, pp[1] + (45 if pp[1] < pg[1] else 0))], fill=(245, 197, 66, int(210 * al)), width=3)
            d.ellipse((pg[0] - 7, pg[1] - 7, pg[0] + 7, pg[1] + 7), fill=(255, 235, 170, int(255 * al)), outline=(245, 197, 66, int(255 * al)), width=2)
            pill(d, pp, ZONAS[nome][1], al)
        im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
        out = cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR)
    enc.stdin.write(out.tobytes())
enc.stdin.close(); enc.wait()
print("animacao ok", flush=True)

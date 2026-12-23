#!/usr/bin/env python3
"""Foto editorial 4K: destaca as pessoas e trata o fundo, sem recriar rosto.

Nenhuma etapa gera pixels por IA. A rede neural so faz o recorte (mascara);
o resto e optica, luz e cor, sem deformar a geometria da foto.

Uso: foto_editorial.py FOTO [--saida PASTA] [--pessoas N]
     [--desfoque 1.0] [--escurecer 1.0] [--rostos "x,y,w,h;x,y,w,h"]
     [--manter "x,y x,y x,y;..."] [--tirar "x,y x,y x,y;..."]
     [--mascara arq.npy]   (guarda o recorte e reaproveita nos ajustes)
Requer: numpy pillow onnxruntime "opencv-python-headless<5"
"""
import argparse, os, sys, urllib.request
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageCms, ImageOps

URL = ("https://github.com/danielgatis/rembg/releases/download/v0.0.0/"
       "BiRefNet-portrait-epoch_150.onnx")
MODELO = Path.home() / ".cache/foto-editorial/birefnet-portrait.onnx"
LADO_4K = 3840
# Aprovacao de cada rosto. Medido em 4 rostos, foto limpa e ruidosa: edicao boa da
# desloc <= .41 e textura >= .94; deformar 1,5% da >= 3; alisar pele da <= .83.
SSIM_MIN, DESLOC_MAX, TEXTURA_MIN = 0.94, 0.5, 0.88


def abrir(p):
    im = Image.open(p)
    icc = im.info.get("icc_profile")
    im = ImageOps.exif_transpose(im).convert("RGB")
    if icc:  # iPhone grava em Display P3
        import io
        try:
            im = ImageCms.profileToProfile(im, io.BytesIO(icc), ImageCms.createProfile("sRGB"))
        except ImageCms.PyCMSError as e:
            print(f"aviso: perfil de cor ignorado ({e})")
    return np.asarray(im)


def recortar(rgb):
    import onnxruntime as ort
    if not MODELO.exists():
        MODELO.parent.mkdir(parents=True, exist_ok=True)
        print("baixando modelo de recorte (970 MB, so na primeira vez)...", flush=True)
        parte = MODELO.with_suffix(".parte")
        urllib.request.urlretrieve(URL, parte)
        parte.rename(MODELO)
    op = ort.SessionOptions()  # sem reserva: a rede roda duas vezes e estourava 16 GB
    op.enable_cpu_mem_arena = op.enable_mem_pattern = False
    s = ort.InferenceSession(str(MODELO), op, providers=["CPUExecutionProvider"])

    def rede(img):
        x = cv2.resize(img, (1024, 1024), interpolation=cv2.INTER_AREA) / 255.0
        x = ((x - [.485, .456, .406]) / [.229, .224, .225]).transpose(2, 0, 1)[None]
        o = s.run(None, {s.get_inputs()[0].name: x.astype(np.float32)})[0][0, 0]
        if o.min() < 0 or o.max() > 1.01:
            o = 1 / (1 + np.exp(-o))
        return np.clip(cv2.resize(o.astype(np.float32), img.shape[1::-1], interpolation=cv2.INTER_CUBIC), 0, 1)

    m = rede(rgb)
    # Segunda passada so nas cabecas: em foto de corpo inteiro o cabelo fica
    # pequeno demais para a rede e a borda sai serrilhada.
    H, W = m.shape
    cx = achar_rostos(rgb, m)
    if cx:
        f = max(c[2] for c in cx)
        x0, y0 = max(min(c[0] for c in cx) - f, 0), max(min(c[1] for c in cx) - f, 0)
        x1 = min(max(c[0] + c[2] for c in cx) + f, W)
        y1 = min(max(c[1] + c[3] for c in cx) + 2 * f, H)
        if (x1 - x0) * (y1 - y0) < .6 * H * W:
            z = rede(rgb[y0:y1, x0:x1])
            p = np.zeros((H, W), np.float32)
            b = f // 3
            p[y0 + (b if y0 else 0):y1 - (b if y1 < H else 0), x0 + (b if x0 else 0):x1 - (b if x1 < W else 0)] = 1
            p = np.clip(cv2.blur(p, (b, b)), 0, 1)[y0:y1, x0:x1]
            m[y0:y1, x0:x1] = m[y0:y1, x0:x1] * (1 - p) + z * p
    return m


def refinar(m, guia, r, eps=1e-4):
    """Filtro guiado: encosta a borda da mascara na borda real (cabelo, oculos)."""
    b = lambda a: cv2.blur(a, (2 * r + 1, 2 * r + 1))
    mg, mm = b(guia), b(m)
    a = (b(guia * m) - mg * mm) / (b(guia * guia) - mg * mg + eps)
    return np.clip(b(a) * guia + b(mm - a * mg), 0, 1)


def disco(img, r):
    """Desfoque em disco, como a abertura de uma lente (gaussiano parece filtro)."""
    r = max(int(round(r)), 1)
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1,) * 2).astype(np.float32)
    return cv2.filter2D(img, -1, k / k.sum(), borderType=cv2.BORDER_REFLECT)


def achar_rostos(rgb, m):
    """Haar em varios ajustes; so aceita rosto dentro do recorte."""
    e = 1600 / max(rgb.shape[:2])
    g = cv2.cvtColor(cv2.resize(rgb, None, fx=e, fy=e, interpolation=cv2.INTER_AREA), cv2.COLOR_RGB2GRAY)
    cc = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    achados, _, pesos = cc.detectMultiScale3(g, 1.05, 6, minSize=(36, 36), outputRejectLevels=True)
    caixas = []
    for (x, y, w, h), p in sorted(zip(achados, pesos), key=lambda t: -float(np.max(t[1]))):
        x, y, w, h = (int(v / e) for v in (x, y, w, h))
        if m[y:y + h, x:x + w].mean() < .75:
            continue
        cx, cy = x + w / 2, y + h / 2
        if any(abs(cx - a - c / 2) < c * .6 and abs(cy - b - d / 2) < d * .6 for a, b, c, d in caixas):
            continue
        caixas.append((x, y, w, h))
    if caixas:  # descarta estampa/mao: tamanho muito fora do grupo
        med = np.median([c[2] for c in caixas])
        caixas = [c for c in caixas if .6 * med < c[2] < 1.7 * med]
    return sorted(caixas)


def ssim(a, b, onde):
    f = lambda i: cv2.GaussianBlur(i, (11, 11), 1.5)
    ma, mb = f(a), f(b)
    va, vb, cab = f(a * a) - ma * ma, f(b * b) - mb * mb, f(a * b) - ma * mb
    mapa = ((2 * ma * mb + 6.5) * (2 * cab + 58.5)) / ((ma * ma + mb * mb + 6.5) * (va + vb + 58.5))
    return float(mapa[onde].mean())  # so o rosto: o fundo em volta muda de proposito


def medir_rosto(a, b, grao=0):
    """Semelhanca, deslocamento dos tracos (px em rosto de 256) e textura da pele."""
    G = lambda i, sg: cv2.GaussianBlur(i, (0, 0), sg)
    a, b = (cv2.cvtColor(i, cv2.COLOR_RGB2GRAY).astype(np.float32) for i in (a, b))
    if grao:
        a, b = G(a, grao), G(b, grao)
    h, w = a.shape
    oval = np.zeros((h, w), np.uint8)
    cv2.ellipse(oval, (w // 2, h // 2), (int(w * .4), int(h * .5)), 0, 0, 360, 1, -1)
    ta, tb = (float(np.median(np.abs(i - G(i, h * .015))[oval > 0])) for i in (a, b))

    # luz normalizada: mudanca de brilho nao pode passar por movimento
    peq = [cv2.resize(i, (256, 256), interpolation=cv2.INTER_AREA) for i in (a, b)]
    norm = []
    for i in peq:
        d = i - G(i, 10)
        norm.append(np.clip(d / np.sqrt(G(d * d, 14) + 25) * 50 + 128, 0, 255).astype(np.uint8))
    fl = np.linalg.norm(cv2.calcOpticalFlowFarneback(*norm, None, .5, 3, 21, 3, 7, 1.5, 0), axis=2)
    # so onde ha traco (olho, boca, contorno); pele lisa nao da para rastrear
    p = G(peq[0], 1.5)
    borda = np.hypot(cv2.Sobel(p, -1, 1, 0), cv2.Sobel(p, -1, 0, 1))
    ov = cv2.resize(oval, (256, 256), interpolation=cv2.INTER_NEAREST) > 0
    tracos = ov & (borda > np.percentile(borda[ov], 75))
    return ssim(a, b, oval > 0), float(np.percentile(fl[tracos], 95)), tb / (ta + 1e-6)


def conferir(base, fim, caixas, destino, grao=0):
    """Compara cada rosto final com o original ampliado sem tratamento.

    grao: em foto ruidosa, borra os dois lados por igual (sigma em pixels) para
    comparar tracos e pele, nao o chuvisco. Os limites sao os mesmos.
    """
    ok, linhas = True, []
    for n, (x, y, w, h) in enumerate(caixas, 1):
        s, d, t = medir_rosto(base[y:y + h, x:x + w], fim[y:y + h, x:x + w], grao)
        passou = s >= SSIM_MIN and d <= DESLOC_MAX and t >= TEXTURA_MIN
        ok &= passou
        print(f"rosto {n}: semelhanca {s:.3f}, deslocamento {d:.2f}px, textura {t:.2f}"
              f" -> {'OK' if passou else 'REPROVADO'}")
        p = int(w * .3)
        y0, y1, x0, x1 = max(y - p, 0), y + h + p, max(x - p, 0), x + w + p
        linhas.append(np.vstack([cv2.resize(i[y0:y1, x0:x1], (520, 520), interpolation=cv2.INTER_AREA)
                                 for i in (base, fim)]))
    if linhas:
        Image.fromarray(np.hstack(linhas)).save(destino, quality=92)
    return ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("foto", type=Path)
    ap.add_argument("--saida", type=Path)
    ap.add_argument("--pessoas", type=int, help="quantos rostos a foto tem; reprova se achar outro numero")
    ap.add_argument("--desfoque", type=float, default=1.0)
    ap.add_argument("--escurecer", type=float, default=1.0)
    ap.add_argument("--rostos", help="caixas manuais em pixels do original: x,y,w,h;...")
    ap.add_argument("--manter", help="poligonos (pixels da foto) que o recorte perdeu, ex.: celular na mao")
    ap.add_argument("--tirar", help="poligonos de fundo que sobraram no recorte")
    ap.add_argument("--mascara", type=Path, help="recorte .npy: usa se existir, cria se nao")
    a = ap.parse_args()
    pasta = a.saida or a.foto.parent
    pasta.mkdir(parents=True, exist_ok=True)

    orig = abrir(a.foto)
    if a.mascara and a.mascara.exists():
        m0 = np.load(a.mascara).astype(np.float32)
    else:
        m0 = recortar(orig)
        if a.mascara:
            np.save(a.mascara, m0)
    if m0.mean() < .01:
        sys.exit("ERRO: nenhuma pessoa encontrada na foto")

    # Ruido: so limpa se existir, para nao alisar pele a toa
    g = cv2.cvtColor(orig, cv2.COLOR_RGB2GRAY).astype(np.float32)
    hf = np.abs(g - cv2.medianBlur(g.astype(np.uint8), 3))
    ruido = float(hf[cv2.GaussianBlur(np.abs(cv2.Laplacian(cv2.GaussianBlur(g, (0, 0), 3), -1)), (0, 0), 5) < .5].mean())
    limpa = orig
    if ruido > 1.2:
        f = min(ruido * 1.5, 5)
        limpa = cv2.fastNlMeansDenoisingColored(orig, None, f, f * 1.6, 5, 15)

    # 4K por Lanczos: amplia sem inventar detalhe. Foto maior que 4K fica como esta.
    H0, W0 = orig.shape[:2]
    esc = max(LADO_4K / max(H0, W0), 1)
    W, H = round(W0 * esc), round(H0 * esc)
    amp = lambda i: cv2.resize(i, (W, H), interpolation=cv2.INTER_LANCZOS4) if esc > 1 else i.copy()
    base = amp(orig)
    img = amp(limpa).astype(np.float32) / 255

    luz = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
    m = np.clip(cv2.resize(m0, (W, H), interpolation=cv2.INTER_CUBIC), 0, 1)
    m = refinar(m, luz, max(W // 500, 3))
    m = np.clip((m - .08) / .84, 0, 1)
    for texto, valor in ((a.tirar, 0), (a.manter, 1)):
        if texto:
            pol = np.zeros((H, W), np.float32)
            for t in texto.split(";"):
                pts = np.float32([p.split(",") for p in t.split()]) * esc
                cv2.fillPoly(pol, [pts.round().astype(np.int32)], 1, cv2.LINE_AA)
            pol = cv2.GaussianBlur(pol, (0, 0), 1.2)
            m = m * (1 - pol) + valor * pol

    if a.rostos:
        rostos = [tuple(round(float(v) * esc) for v in c.split(",")) for c in a.rostos.split(";")]
    else:
        rostos = achar_rostos(base, m)
    mr = np.zeros((H, W), np.float32)
    for x, y, w, h in rostos:
        cv2.ellipse(mr, (x + w // 2, y + h // 2), (int(w * .62), int(h * .78)), 0, 0, 360, 1, -1)
    mr = cv2.GaussianBlur(mr, (0, 0), W / 90)

    if limpa is not orig:  # no rosto, metade da limpeza: a pele guarda a textura
        img += (base.astype(np.float32) / 255 - img) * (.5 * mr[..., None])

    # O fundo ja veio tratado? Mede para nao desfocar nem escurecer em dobro.
    dentro, fora = m > .95, cv2.dilate(m, np.ones((25, 25))) < .05
    linhas_pe = np.where(dentro.mean(axis=1) > .01)[0]
    pe, topo = int(linhas_pe[-1]), int(linhas_pe[0])
    parede = fora.copy()
    parede[int(topo + (pe - topo) * .7):] = False
    if parede.sum() < 5000:
        parede = fora
    det = np.abs(luz - cv2.GaussianBlur(luz, (0, 0), W / 900))
    relacao = float(np.percentile(det[parede], 97) / (np.percentile(det[dentro], 97) + 1e-6)) if parede.any() else 1
    luz_f = float(np.median(luz[parede])) if parede.any() else .5
    f_desf = np.interp(relacao, [.15, .6], [.3, 1]) * a.desfoque

    # Fundo: desfoque de lente sem puxar a cor das pessoas (evita halo).
    # O chao perto dos pes continua nitido e perde foco com a distancia.
    q = .5
    bw, bh = round(W * q), round(H * q)
    pi = cv2.resize(img, (bw, bh), interpolation=cv2.INTER_AREA)
    peso = 1 - cv2.dilate(cv2.resize(m, (bw, bh), interpolation=cv2.INTER_AREA), np.ones((5, 5)))
    r = bw * .0052 * f_desf
    pw = np.clip(peso, 1e-3, 1)
    fundo = img
    if r >= 1:
        # luz linear: brilhos do fundo abrem como numa lente de verdade
        desf = disco((pi ** 2.2) * pw[..., None], r) / disco(pw, r)[..., None]
        desf = cv2.resize(np.clip(desf, 0, 1) ** (1 / 2.2), (W, H), interpolation=cv2.INTER_CUBIC)
        prof = np.interp(np.arange(H), [pe - (pe - topo) * .28, pe - (pe - topo) * .06], [1, 0])
        prof = prof.astype(np.float32)[:, None, None]
        fundo = img * (1 - prof) + desf * prof
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    dist = np.hypot((xx - W / 2) / (W / 2), (yy - H / 2) / (H / 2)) / 1.414
    # Escurece por area: cortina ou parede clara desce mais que painel ja escuro.
    lf = cv2.cvtColor(cv2.resize(fundo, (W // 8, H // 8), interpolation=cv2.INTER_AREA), cv2.COLOR_RGB2GRAY)
    lf = cv2.resize(cv2.GaussianBlur(lf, (0, 0), W / 8 / 40), (W, H), interpolation=cv2.INTER_LINEAR)
    f_esc = np.interp(lf, [.12, .35], [.25, 1]).astype(np.float32)
    claro = np.clip((lf - .4) / .35, 0, 1) * (np.arange(H) < topo + (pe - topo) * .5)[:, None]
    claro = cv2.GaussianBlur(claro.astype(np.float32), (0, 0), W / 60)
    f_esc *= a.escurecer
    fundo = fundo * ((1 - .20 * f_esc - .22 * claro * a.escurecer) * (1 - .22 * f_esc * dist ** 2))[..., None]
    cinza = fundo @ np.float32([.299, .587, .114])
    fundo = cinza[..., None] + (fundo - cinza[..., None]) * (1 - .12 * f_esc)[..., None]

    # Pessoas: brilho de flash, contraste local e nitidez, tudo mais leve no rosto.
    lab = cv2.cvtColor(img, cv2.COLOR_RGB2LAB)
    L = lab[..., 0]
    ycc = cv2.cvtColor(img, cv2.COLOR_RGB2YCrCb)
    pele = ((ycc[..., 1] > .53) & (ycc[..., 1] < .68) & (ycc[..., 2] > .30) & (ycc[..., 2] < .49)).astype(np.float32)
    pele = cv2.GaussianBlur(pele, (0, 0), W / 400) * m
    L = L - np.maximum(L - 66, 0) * .38 * pele                      # flash na pele
    L = L - np.maximum(L - 95, 0) * .30                              # branco sem estourar
    amplo = cv2.GaussianBlur(cv2.resize(L, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA), (0, 0), W / 240)
    amplo = cv2.resize(amplo, (W, H), interpolation=cv2.INTER_LINEAR)
    L = L + (L - amplo) * (.14 - .09 * mr)                           # volume e textura
    fino = L - cv2.GaussianBlur(L, (0, 0), max(W / 2300, .8))
    L = L + np.clip(fino * (.65 - .30 * mr), -5, 5)                  # nitidez
    t = np.clip(L / 100, 0, 1)
    L = 100 * (t + .035 * np.sin(2 * np.pi * (t - .5)) * (1 - .85 * np.maximum(mr, pele)))
    lab[..., 0] = np.clip(L, 0, 100)
    pessoas = np.clip(cv2.cvtColor(lab, cv2.COLOR_LAB2RGB), 0, 1)

    fim = pessoas * m[..., None] + fundo * (1 - m[..., None])
    grao = np.random.default_rng(7).normal(0, 1, (H, W)).astype(np.float32)
    fim += (cv2.GaussianBlur(grao, (0, 0), .7) * .010 * (1 - .5 * mr))[..., None]
    fim = (np.clip(fim, 0, 1) * 255 + .5).astype(np.uint8)

    print(f"original {W0}x{H0} -> final {W}x{H} | ruido {ruido:.2f}{' (limpo)' if limpa is not orig else ''}")
    print(f"fundo: nitidez relativa {relacao:.2f}, luz {luz_f:.2f} -> desfoque {f_desf:.2f}, escurecimento medio {f_esc[parede].mean() if parede.any() else 1:.2f}")
    if min(W0, H0) < 1000:
        print("AVISO: original pequeno; 4K por ampliacao nao cria detalhe que a foto nao tem")
    clarear = float((cv2.cvtColor(fim, cv2.COLOR_RGB2GRAY).astype(np.float32) - luz * 255)[mr > .8].mean()) if rostos else 0
    print(f"luz media nos rostos: {clarear:+.1f} (de 255)")
    ok = conferir(base, fim, rostos, pasta / f"{a.foto.stem}_conferencia_rostos.jpg",
                  grao=0 if limpa is orig else 1.6 * esc)
    if not rostos or (a.pessoas and len(rostos) != a.pessoas):
        print(f"REPROVADO: {len(rostos)} rosto(s) conferido(s), esperado {a.pessoas or 'ao menos 1'}. Use --rostos")
        ok = False
    destino = pasta / f"{a.foto.stem}_editorial4k{'' if ok else '_REPROVADO'}.jpg"
    if destino.resolve() == a.foto.resolve():
        sys.exit("ERRO: a saida sobrescreveria o original")
    Image.fromarray(fim).save(destino, quality=95, subsampling=0, dpi=(300, 300))
    print(("APROVADO" if ok else "REPROVADO"), destino)
    sys.exit(0 if ok else 2)


if __name__ == "__main__":
    main()

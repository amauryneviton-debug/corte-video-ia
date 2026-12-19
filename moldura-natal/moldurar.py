#!/usr/bin/env python3
"""Coloca a moldura de Natal da Riro's Café nas fotos.

Uso:  python3 moldurar.py foto1.jpg foto2.jpg ...  [-o pasta_saida] [--foco 0.4]
  - escolhe sozinho a moldura (retrato, paisagem ou stories 9:16, com urso e alce) conforme a foto
  - corta a foto para preencher a janela; --foco (0 = topo, 1 = base) define
    qual parte é mantida quando precisa cortar na vertical (padrão 0.38,
    pensado para não cortar rostos)
"""
import argparse, json, os, sys
import io
from PIL import Image, ImageOps, ImageCms

AQUI = os.path.dirname(os.path.abspath(__file__))
SRGB = ImageCms.createProfile('sRGB')
SRGB_BYTES = ImageCms.ImageCmsProfile(SRGB).tobytes()
META = json.load(open(os.path.join(AQUI, "meta.json")))

def cobrir(img, w, h, foco_x=0.5, foco_y=0.38):
    s = max(w / img.width, h / img.height)
    img = img.resize((round(img.width * s), round(img.height * s)), Image.LANCZOS)
    x = round((img.width - w) * foco_x)
    y = round((img.height - h) * foco_y)
    return img.crop((x, y, x + w, y + h))

def moldurar(caminho, saida, foco_y=0.38, png=False, foco_x=0.5, forcar=None):
    foto = Image.open(caminho)
    icc = foto.info.get("icc_profile")
    foto = ImageOps.exif_transpose(foto)
    if icc:  # iPhone grava em Display P3: converte para sRGB para não desbotar/amarelar
        try:
            origem = ImageCms.ImageCmsProfile(io.BytesIO(icc))
            foto = ImageCms.profileToProfile(foto.convert("RGB"), origem, SRGB, renderingIntent=1, outputMode="RGB")
        except Exception as e:
            print("aviso: perfil de cor ignorado:", e)
    foto = foto.convert("RGB")
    if foto.width > foto.height * 1.12: modo = "paisagem"
    elif foto.width < foto.height * 0.68: modo = "stories"   # fotos 9:16 (celular em pé)
    else: modo = "retrato"
    if forcar: modo = forcar
    m = META[modo]
    moldura = Image.open(os.path.join(AQUI, f"moldura_{modo}.png")).convert("RGBA")
    tela = Image.new("RGBA", (m["W"], m["H"]), (60, 7, 11, 255))
    margem = 16  # a foto entra um pouco por baixo da borda dourada
    janela = cobrir(foto, m["w"] + 2 * margem, m["h"] + 2 * margem, foco_x=foco_x, foco_y=foco_y)
    tela.paste(janela, (m["x"] - margem, m["y"] - margem))
    tela.alpha_composite(moldura)
    nome = os.path.splitext(os.path.basename(caminho))[0] + "_natal.jpg"
    destino = os.path.join(saida, nome)
    if png:
        destino = destino[:-4] + ".png"
        tela.convert("RGB").save(destino, dpi=(300, 300), compress_level=6, icc_profile=SRGB_BYTES)
    else:
        tela.convert("RGB").save(destino, quality=98, subsampling=0, dpi=(300, 300), optimize=True, icc_profile=SRGB_BYTES)
    return destino, modo

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("fotos", nargs="+")
    ap.add_argument("-o", "--saida", default="fotos_com_moldura")
    ap.add_argument("--foco", type=float, default=0.38)
    ap.add_argument("--foco-x", type=float, default=0.5, help="0 = mantém a esquerda, 1 = a direita")
    ap.add_argument("--modo", choices=["retrato","paisagem","stories"], help="força a moldura (ex.: stories para fotos 3:4)")
    ap.add_argument("--png", action="store_true", help="salva em PNG sem perdas")
    a = ap.parse_args()
    os.makedirs(a.saida, exist_ok=True)
    for f in a.fotos:
        d, modo = moldurar(f, a.saida, a.foco, a.png, a.foco_x, a.modo)
        print(f"{f} -> {d} ({modo})")

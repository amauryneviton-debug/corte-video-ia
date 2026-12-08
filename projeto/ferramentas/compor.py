"""Põe a pessoa (recorte-alpha.mp4) na frente do céu (cenas/fundo.mp4).
uso: python compor.py <projeto>  -> guarda o original em cortado-original.mp4 e grava o novo cortado.mp4 (mesmo tempo e áudio)"""
import sys, os, subprocess, shutil
import numpy as np
import cv2

P = sys.argv[1]
W, H, FPS = 1080, 1920, 30
orig = os.path.join(P, 'cortado-original.mp4'); cort = os.path.join(P, 'cortado.mp4')
if not os.path.exists(orig):
    shutil.copy(cort, orig)


def ler(arq, pix='rgb24', c=3):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', arq, '-vf', f'scale={W}:{H},fps={FPS}', '-f', 'rawvideo', '-pix_fmt', pix, '-'],
                         stdout=subprocess.PIPE)
    n = W * H * c
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            return
        yield np.frombuffer(b, np.uint8).reshape(H, W, c) if c > 1 else np.frombuffer(b, np.uint8).reshape(H, W)


tmp = os.path.join(P, 'cortado-tmp.mp4')
enc = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                        '-i', orig, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16',
                        '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-shortest', tmp], stdin=subprocess.PIPE)
quente = np.array([1.04, 1.0, 0.95], np.float32)          # leve tom quente na pessoa (luz do pôr do sol)
luz = np.array([255, 190, 150], np.float32)
_yy, _xx = np.mgrid[0:H, 0:W].astype(np.float32)
VINHETA = np.clip(1.15 - 0.75 * np.sqrt(((_xx / W - 0.5) * 1.6) ** 2 + ((_yy / H - 0.38) * 1.1) ** 2), 0.35, 1)[..., None]
for k, (fr, a, ceu) in enumerate(zip(ler(orig), ler(os.path.join(P, 'recorte-alpha.mp4'), 'gray', 1), ler(os.path.join(P, 'cenas', 'fundo.mp4')))):
    al = a.astype(np.float32) / 255
    al = cv2.GaussianBlur(al, (0, 0), 1.2)[..., None]       # borda macia
    borda = np.clip(al[..., 0] - cv2.erode(al[..., 0], np.ones((9, 9), np.uint8)), 0, 1)
    borda = cv2.GaussianBlur(borda, (0, 0), 4)[..., None]   # contraluz no contorno (o sol vem de trás)
    pessoa = fr.astype(np.float32) * quente
    f = cv2.GaussianBlur(ceu, (0, 0), 22).astype(np.float32)      # fundo distante: bem desfocado
    cinza = f.mean(axis=2, keepdims=True)
    f = (f * 0.55 + cinza * 0.45) * 0.55                            # menos cor e mais escuro
    f = f * VINHETA                                                 # bordas ainda mais escuras
    out = pessoa * al + f * (1 - al) + luz * borda * 0.08
    enc.stdin.write(np.clip(out, 0, 255).astype(np.uint8).tobytes())
enc.stdin.close(); enc.wait()
os.replace(tmp, cort)
print('composto:', cort)

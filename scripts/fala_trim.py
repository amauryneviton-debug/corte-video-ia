#!/usr/bin/env python3
"""Imprime 'inicio duracao' do trecho com fala de um clipe (A ou C), cortando o silêncio do começo e do fim.
Detecta pelo nível de áudio (quadros de 20 ms): fala = nível acima de (pico - 22 dB), sustentado por 100 ms.
Uso: fala_trim.py <clipe> [folga_inicio=0.05] [folga_fim=0.25]
"""
import sys, subprocess, numpy as np
clipe = sys.argv[1]
fi = float(sys.argv[2]) if len(sys.argv) > 2 else 0.05
ff = float(sys.argv[3]) if len(sys.argv) > 3 else 0.25
raw = subprocess.run(['ffmpeg','-v','error','-i',clipe,'-map','0:a:0','-vn','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout
a = np.frombuffer(raw, dtype=np.float32)
n = 320
r = np.sqrt((a[:len(a)//n*n].reshape(-1, n) ** 2).mean(1)); db = 20 * np.log10(r + 1e-9)
total = len(a) / 16000
if len(db) < 10: print(0.0, round(total, 3)); sys.exit()
lim = db.max() - 22
ok = np.array([db[i:i+5].mean() > lim and db[i] > lim for i in range(len(db) - 4)])
if not ok.any(): print(0.0, round(total, 3)); sys.exit()
ini = max(0.0, np.argmax(ok) * 0.02 - fi)
ult = len(ok) - 1 - np.argmax(ok[::-1])
fim = min(total, (ult + 5) * 0.02 + ff)
print(round(ini, 3), round(fim - ini, 3))

#!/usr/bin/env python3
"""Monta a trilha de baixo (1080x740, sem som) do FORMATO 2 do cj3 -> <pasta>/b_pp.mp4.
Uso: monta_reacoes.py <pasta> <duracao_s> [plano]    plano = "0:R1_pensativo,30:R3_serio" (inicio_s:reacao); padrao 0:R1_pensativo
Cada reação vai e volta (ping-pong) alternando zoom in (aberto->rosto) e zoom out (rosto->aberto), sem corte seco de pose."""
import sys, os, subprocess
pasta, dur = sys.argv[1], float(sys.argv[2])
plano = sys.argv[3] if len(sys.argv) > 3 else '0:R1_pensativo'
RD = os.environ.get('REACOES', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'trabalho', 'clipes', 'set3', 'reacoes'))
tmp = os.path.join(pasta, 'tmp_reacoes'); os.makedirs(tmp, exist_ok=True)
ENC = ['-an', '-c:v', 'libx264', '-crf', '16', '-preset', 'fast', '-pix_fmt', 'yuv420p', '-r', '30']
run = lambda a: subprocess.run(['ffmpeg', '-v', 'error', '-y'] + a, check=True)
def pingpong(src, dst):
    run(['-i', src, '-filter_complex', '[0:v]split[a][b];[b]reverse[r];[a][r]concat=n=2:v=1:a=0', *ENC, dst])
segs = []
for item in plano.split(','):
    t, nome = item.split(':'); segs.append((float(t), nome))
partes = []
for i, (t, nome) in enumerate(segs):
    fim = segs[i+1][0] if i+1 < len(segs) else dur + 1.0
    L = fim - t
    if nome.endswith('_src'):
        # reação em loop (ida e volta) com zoom contínuo que "respira" (1,0 a 1,6, período ~14 s) em torno do rosto; src = recorte 1280x720 sem som
        CX, CY = int(os.environ.get('CX', 650)), int(os.environ.get('CY', 330)); X0 = min(max(CX-525, 0), 229)
        pp = os.path.join(tmp, nome + '_pp.mp4')
        if not os.path.exists(pp):
            run(['-i', os.path.join(RD, nome + '.mp4'), '-filter_complex', '[0:v]split[a][b];[b]reverse[r];[a][r]concat=n=2:v=1:a=0', *ENC, pp])
        FX, FY = (CX-X0)*2, CY*2
        z = "1.3-0.3*cos(2*PI*on/420)"
        vf = ("crop=1051:720:%d:0,scale=2102:1440,zoompan=z='%s':x='min(max(%d-iw/zoom/2,0),iw-iw/zoom)':y='min(max(%d-ih/zoom/2,0),ih-ih/zoom)':d=1:s=1080x740:fps=30" % (X0, z, FX, FY))
        out = os.path.join(tmp, 'seg_%d.mp4' % i)
        run(['-stream_loop', '-1', '-i', pp, '-vf', vf, '-t', '%.3f' % L, *ENC, out]); partes.append(out); continue
    pin, pout = os.path.join(tmp, nome + '_ppin.mp4'), os.path.join(tmp, nome + '_ppout.mp4')
    if not os.path.exists(pin): pingpong(os.path.join(RD, nome + '_in.mp4'), pin)
    if not os.path.exists(pout): pingpong(os.path.join(RD, nome + '_out.mp4'), pout)
    lista = os.path.join(tmp, 'l_%d.txt' % i)
    d1 = float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',pin]))
    n = int(L // d1) + 2
    open(lista, 'w').write(''.join("file '%s'\n" % os.path.abspath(pin if k % 2 == 0 else pout) for k in range(n)))
    out = os.path.join(tmp, 'seg_%d.mp4' % i)
    run(['-f', 'concat', '-safe', '0', '-i', lista, '-t', '%.3f' % L, *ENC, out]); partes.append(out)
open(os.path.join(tmp, 'all.txt'), 'w').write(''.join("file '%s'\n" % os.path.abspath(x) for x in partes))
run(['-f', 'concat', '-safe', '0', '-i', os.path.join(tmp, 'all.txt'), *ENC, os.path.join(pasta, 'b_pp.mp4')])
print('b_pp.mp4 pronto', dur)

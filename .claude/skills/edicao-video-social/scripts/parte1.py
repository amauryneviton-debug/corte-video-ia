#!/usr/bin/env python3
"""Parte 1 completa: cortes (EDL), legenda Inter palavra a palavra, cartoes, margens seguras Instagram.
Uso: parte1.py <bruto.mov> <transcricao.json> <pasta_saida> [rascunho|final]
"""
import json, re, subprocess, sys, os

BRUTO, TRANSC, OUT = sys.argv[1:4]
MODO = sys.argv[4] if len(sys.argv) > 4 else "rascunho"
os.makedirs(OUT, exist_ok=True)
W, H, FPS = 1080, 1920, 30
FONTS = "/usr/share/fonts/opentype/inter"
SAFE_TOP, SAFE_BOTTOM, SAFE_L, SAFE_R = 290, 1500, 64, 130

# ------------------------------------------------------------------ cortes (tempo do bruto)
# (inicio, fim, velocidade, audio_mudo)
EDL = [
    (0.0, 90.1, 1, False),      # abertura: full face, proceiro, olhar cansado, blefaroplastia
    (126.4, 159.3, 1, False),   # toxina refrigerada, procedencia   (corta 90-126 regiao e 159-174 saude)
    (174.9, 179.6, 1, False),   # "vai trabalhar com agulha, assepsia"
    (179.6, 191.3, 3, True),    # assepsia em silencio, acelerada
    (191.3, 200.5, 1, False),   # areas: testa, glabela, canto dos olhos, nariz
    (205.4, 359.0, 1, False),   # conversa durante a aplicacao
    (389.88, 424.7, 1, False),  # corta 359-389.9: assunto da esposa do paciente
    (426.08, 436.1, 1, False),  # corta "dividi com minha esposa" e 436-470.7 (esposa)
    (476.2, 480.9, 1, False),   # "O que falta? Basicamente."
]
starts, acc = [], 0.0
for a, b, sp, _ in EDL:
    starts.append(acc); acc += (b - a) / sp
DUR = acc

def to_out(t, lado="ini"):
    """tempo do bruto -> tempo da saida (None se cortado). lado 'ini' pega o proximo trecho valido, 'fim' o anterior."""
    for (a, b, sp, _), o in zip(EDL, starts):
        if a <= t <= b: return o + (t - a) / sp
    if lado == "ini":
        for (a, b, sp, _), o in zip(EDL, starts):
            if t < a: return o
    else:
        last = None
        for (a, b, sp, _), o in zip(EDL, starts):
            if b < t: last = o + (b - a) / sp
        return last
    return None

# ------------------------------------------------------------------ palavras e correcoes
raw = []
for seg in json.load(open(TRANSC)):
    for w in seg["words"]:
        raw.append([w["s"], w["e"], w["w"].strip()])
raw.sort(key=lambda x: x[0])

def core(t): return re.sub(r"[^\wÀ-ÿ]", "", t.lower())
def pont(t): return re.sub(r"[\wÀ-ÿ]", "", t)

def corrigir(ws):
    out, i = [], 0
    tem_ponto = any(core(w[2]) == "ponto" and 355 < w[0] < 358 for w in ws)
    while i < len(ws):
        s, e, t = ws[i]; c = core(t)
        nxt = ws[i + 1] if i + 1 < len(ws) else None
        nc = core(nxt[2]) if nxt else ""
        if c == "o" and nc == "forface":
            out.append([s, nxt[1], ("Full face" if t[0].isupper() else "full face") + pont(nxt[2])]); i += 2; continue
        if c in ("forface", "fullface"):
            out.append([s, e, "full face" + pont(t)]); i += 1; continue
        if c in ("botoxo", "botóxio", "botóxia", "botoca", "botão"):
            out.append([s, e, "Botox" + pont(t)]); i += 1; continue
        if c == "próximo" and nc == "que" and s < 30:
            out.append([s, e, "Prócero,"]); i += 2; continue
        if c == "um" and abs(s - 347.75) < 0.2:
            out.append([s, e, "No"]); i += 1; continue
        if c == "homem" and abs(s - 347.95) < 0.2:
            out.append([s, e, "homem,"]); i += 1; continue
        if c == "cansado" and abs(s - 355.57) < 0.2 and not tem_ponto:
            out.append([s, e, t]); out.append([356.3, 356.9, "ponto."]); i += 1; continue
        out.append([s, e, t]); i += 1
    cap = True
    for w in out:
        if cap and w[2][:1].isalpha(): w[2] = w[2][0].upper() + w[2][1:]
        cap = bool(re.search(r"[.?!]$", w[2]))
    return out

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
def palavras_revisadas(path):
    from corr_p1 import CORR
    res = []
    for seg in json.load(open(path)):
        texto = CORR.get(f"{seg['start']:.1f}", seg["text"]).strip()
        ws = seg["words"]
        if not texto or not ws: continue
        toks = texto.split()
        if len(toks) == len(ws):
            tempos = [(w["s"], w["e"]) for w in ws]
        else:                      # distribui pelo tamanho das palavras entre o inicio e o fim do segmento
            s0, e0 = ws[0]["s"], ws[-1]["e"]; pesos = [len(t) + 1 for t in toks]; tot = sum(pesos); acc = s0; tempos = []
            for pz in pesos:
                d = (e0 - s0) * pz / tot; tempos.append((acc, acc + d)); acc += d
        for t, (a_, b_) in zip(toks, tempos): res.append([a_, b_, t])
    res.sort(key=lambda x: x[0])
    return res

words = palavras_revisadas(TRANSC) if "lv3" in TRANSC else corrigir(raw)

def chunks(ws):
    res, cur = [], []
    for w in ws:
        if cur and (len(cur) >= 4 or w[0] - cur[-1][1] > 0.7 or re.search(r"[.?!]$", cur[-1][2])):
            res.append(cur); cur = []
        cur.append(w)
        if re.search(r"[,.;?!]$", w[2]) and len(cur) >= 3:
            res.append(cur); cur = []
    if cur: res.append(cur)
    return res

def ts(t):
    t = max(t, 0); return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"

GOLD, WHITE = "&H0042C5F5&", "&H00FFFFFF&"
MV = H - SAFE_BOTTOM
ass = [f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Leg,Inter SemiBold,66,{WHITE},{WHITE},&H00101010&,&H80000000&,0,0,0,0,100,100,0,0,1,5,2,2,{SAFE_R},{SAFE_R},{MV},1
Style: LegAlta,Inter SemiBold,66,{WHITE},{WHITE},&H00101010&,&H80000000&,0,0,0,0,100,100,0,0,1,5,2,2,{SAFE_R},{SAFE_R},{MV + 300},1
Style: LegMarcas,Inter SemiBold,66,{WHITE},{WHITE},&H00101010&,&H80000000&,0,0,0,0,100,100,0,0,1,5,2,2,{SAFE_R},{SAFE_R},820,1
Style: Nome,Inter ExtraBold,56,{WHITE},{WHITE},&H00000000&,&H00000000&,0,0,0,0,100,100,1,0,1,0,0,7,0,0,0,1
Style: Cargo,Inter Medium,40,&H00F0F0F0&,&H00F0F0F0&,&H00000000&,&H00000000&,0,0,0,0,100,100,0,0,1,0,0,7,0,0,0,1
Style: Dest,Inter SemiBold,38,{GOLD},{GOLD},&H00000000&,&H00000000&,0,0,0,0,100,100,1,0,1,0,0,7,0,0,0,1
Style: Caixa,Inter,20,&H00000000&,&H00000000&,&H00000000&,&H00000000&,0,0,0,0,100,100,0,0,1,0,0,7,0,0,0,1

[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text"""]

def dlg(layer, a, b, style, text):
    ass.append(f"Dialogue: {layer},{ts(a)},{ts(b)},{style},,0,0,0,,{text}")

# ---- legendas: palavras dentro dos trechos mantidos, sem sobreposicao
cws = []
for (a, b, sp, mudo), o in zip(EDL, starts):
    if mudo: continue
    ws = [w for w in words if a - 0.01 <= w[0] < b]
    for i, (s, e, t) in enumerate(ws):
        nxt = ws[i + 1][0] if i + 1 < len(ws) else b
        e2 = min(max(e, s + 0.12), nxt if nxt > s else e, b)
        cws.append((o + (s - a) / sp, o + (e2 - a) / sp, t, s))
for ch in chunks(cws):
    pass
chs = chunks(cws)
for k, ch in enumerate(chs):
    lim = chs[k + 1][0][0] if k + 1 < len(chs) else ch[-1][1] + 0.25
    style = "Leg" if ch[0][3] < 190 else ("LegMarcas" if 191.3 <= ch[0][3] < 200.5 else "LegAlta")
    for i, (s_, e_, t_, _) in enumerate(ch):
        end = min(ch[i + 1][0] if i + 1 < len(ch) else e_ + 0.25, lim)
        txt = " ".join((f"{{\\c{GOLD}}}{x[2]}{{\\c{WHITE}}}" if j == i else x[2]) for j, x in enumerate(ch))
        dlg(1, s_, end, style, "{\\fad(40,40)}" + txt)

# ---- cartoes (tempos do bruto)
def card(a, b, titulo, linhas, destaque=None):
    oa, ob = to_out(a, "ini"), to_out(b, "fim")
    if oa is None or ob is None or ob - oa < 1.0: return
    n = len(linhas) + (1 if destaque else 0)
    h = 92 + 64 * n + 18
    wid = max(len(titulo) * 33, max([len(x) for x in linhas + ([destaque] if destaque else [])] + [0]) * 22) + 70
    wid = int(min(max(wid, 480), 820))
    x, y = SAFE_L, SAFE_TOP
    dlg(2, oa, ob, "Caixa", f"{{\\pos({x},{y})\\p1\\1c&H00141414&\\1a&H38&\\fad(280,320)}}m 0 0 l {wid} 0 {wid} {h} 0 {h}{{\\p0}}")
    dlg(3, oa, ob, "Caixa", f"{{\\pos({x},{y})\\p1\\1c{GOLD}\\fad(280,320)}}m 0 0 l 8 0 8 {h} 0 {h}{{\\p0}}")
    dlg(4, oa, ob, "Nome", f"{{\\pos({x+34},{y+18})\\fad(280,320)\\fs50}}{titulo}")
    dy = 92
    for l in linhas:
        dlg(4, oa, ob, "Cargo", f"{{\\pos({x+34},{y+dy})\\fad(280,320)\\fs40}}{l}"); dy += 64
    if destaque:
        dlg(4, oa, ob, "Dest", f"{{\\pos({x+34},{y+dy})\\fad(280,320)\\fs38}}{destaque}")

card(3.6, 8.4, "ANDERSON SANTOS", ["CEO do Ceará SC  ·  CFO do Botafogo"], "+32 anos em finanças")
card(8.6, 15.0, "FULL FACE", ["Face completa, a face inteira"], "Em homens expressivos: foco na testa")
card(15.4, 22.4, "PRÓCERO", ["Músculo entre as sobrancelhas,", "na raiz do nariz"])
card(24.4, 40.7, "BOTOX MASCULINO × FEMININO", ["Mulher: sobrancelha arqueada"], "Homem: efeito natural (99%)")
card(47.0, 55.0, "OLHAR CANSADO", ["Foco do tratamento no homem"])
card(78.0, 89.5, "BLEFAROPLASTIA", ["Cirurgia das pálpebras", "(retira o excesso de pele)"])
card(127.0, 145.0, "TOXINA BOTULÍNICA", ["Proteína sensível ao calor:", "precisa ficar refrigerada"])
card(179.8, 191.0, "ASSEPSIA", ["Limpeza da pele antes das agulhas"])
card(316.0, 326.5, "HOMEM CUIDANDO DE HOMEM", ["Quebrando um paradigma"])
card(357.3, 358.95, "PONTOS DE APLICAÇÃO", ["Testa · Pés de galinha"])

open(f"{OUT}/parte1.ass", "w").write("\n".join(ass) + "\n")

# ---- video: corte, aceleracao, concat, legenda, loudnorm
n = len(EDL)
fc = [f"[0:v]split={n}" + "".join(f"[v{i}]" for i in range(n)) + ";",
      f"[0:a]asplit={n}" + "".join(f"[a{i}]" for i in range(n)) + ";"]
cat = ""
for i, (a, b, sp, mudo) in enumerate(EDL):
    if a == 191.3:
        fc.append(f"[v{i}]nullsink;[1:v]fps={FPS},scale={W}:{H},setsar=1,format=yuv420p[vv{i}];")
        vf = None
    else:
        vf = f"trim={a}:{b},setpts=(PTS-STARTPTS)/{sp},fps={FPS},scale={W}:{H},setsar=1,format=yuv420p"
    if vf: fc.append(f"[v{i}]{vf}[vv{i}];")
    dur = (b - a) / sp
    if sp == 1:
        af = f"atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.03,afade=t=out:st={max(dur-0.03,0):.3f}:d=0.03"
    else:
        af = f"atrim={a}:{b},asetpts=PTS-STARTPTS,atempo=2.0,atempo={sp/2:.4f},volume=0.35,aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.05,afade=t=out:st={max(dur-0.05,0):.3f}:d=0.05"
    fc.append(f"[a{i}]{af}[aa{i}];")
    cat += f"[vv{i}][aa{i}]"
fc.append(f"{cat}concat=n={n}:v=1:a=1[v][a];")
PERF = os.environ.get("PERFIS_DIR", "perfis")
# (tempo do bruto em que o nome e falado, pessoa)
MEN = [(206.5, "mark"), (216.5, "alexandro"), (260.7, "alexandro"), (273.9, "amaury"),
       (284.4, "mark"), (303.1, "alexandro"), (426.8, "amaury"), (428.3, "mark")]
ov = []
for k, (t, nm) in enumerate(MEN):
    oa = to_out(t, "ini")
    if oa is None: continue
    nxt = to_out(MEN[k + 1][0], "ini") if k + 1 < len(MEN) else None
    d = 2.4 if nxt is None or nxt - oa > 2.7 else max(1.2, nxt - oa - 0.05)
    ov.append((oa, d, nm))
fc.append(f"[v]ass={OUT}/parte1.ass:fontsdir={FONTS}[vs];")
last = "vs"
for k, (oa, d, nm) in enumerate(ov):
    fc.append(f"[{k+2}:v]format=rgba,fade=t=in:st=0:d=0.25:alpha=1,fade=t=out:st={d-0.3:.2f}:d=0.3:alpha=1,setpts=PTS+{oa:.3f}/TB[pf{k}];")
    fc.append(f"[{last}][pf{k}]overlay=x={SAFE_L}:y={SAFE_TOP+10}:eof_action=pass:enable='between(t,{oa:.3f},{oa+d:.3f})'[vp{k}];")
    last = f"vp{k}"
fc.append(f"[{last}]null[vo];[a]loudnorm=I=-16:TP=-1.5:LRA=11[ao]")
ANIM = os.environ.get("ANIM_ROSTO", "anim_marcas.mp4")
INS = ["-i", ANIM]
for oa, d, nm in ov: INS += ["-loop", "1", "-framerate", "30", "-t", f"{d:.2f}", "-i", f"{PERF}/{nm}_badge.png"]
filt = "".join(fc)
open(f"{OUT}/filtro.txt", "w").write(filt)
enc = ["-preset", "veryfast", "-crf", "21"] if MODO == "rascunho" else ["-preset", "slow", "-crf", "16"]
cmd = ["ffmpeg", "-v", "error", "-y", "-i", BRUTO, *INS, "-filter_complex_script", f"{OUT}/filtro.txt",
       "-map", "[vo]", "-map", "[ao]", "-c:v", "libx264", *enc, "-pix_fmt", "yuv420p",
       "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"{OUT}/parte1_{MODO}.mp4"]
print(f"duracao prevista: {DUR:.1f}s ({int(DUR//60)}:{int(DUR%60):02d})", flush=True)
subprocess.run(cmd, check=True)
with open(f"{OUT}/legendas_parte1.txt", "w") as f:
    for ch in chs:
        f.write(f"{ch[0][0]:7.1f}  {' '.join(x[2] for x in ch)}\n")
print("ok", flush=True)

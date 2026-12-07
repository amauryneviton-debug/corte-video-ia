import json, subprocess, sys, os
SS = 0.0          # início no bruto
TAIL = 3.2        # congela o último quadro para o CTA
SRC_END = 23.4
D = SRC_END - SS  # duração do corte
TOTAL = D + TAIL
W = json.load(open('bruto/palavras.json'))
FIX = {'só': 'só'}
def t(x): return max(0, x - SS)
def ts(s):
    h = int(s // 3600); m = int(s % 3600 // 60); sec = s % 60
    return f"{h}:{m:02d}:{sec:05.2f}"

YEL = '&H0000E6FF&'   # amarelo (BGR)
WHT = '&H00FFFFFF&'
hdr = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Leg,Inter Black,78,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,7,0,2,100,100,680,1
Style: Tag,Inter Black,56,&H00FFFFFF,&H00FFFFFF,&H00000000,&HB0000000,0,0,0,0,100,100,0,0,3,16,0,8,100,100,330,1
Style: Big,Inter Black,130,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,9,0,5,60,60,0,1
Style: Part,Inter Black,34,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,2,0,3,12,0,7,100,100,450,1
Style: Cont,Inter Black,46,&H0000E6FF,&H0000E6FF,&H00000000,&H00000000,0,0,0,0,100,100,2,0,1,5,0,5,0,0,0,1
Style: Arr,DejaVu Sans,150,&H0000E6FF,&H0000E6FF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,1,8,0,5,0,0,0,1

[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
ev = []
# ---- legendas palavra a palavra (grupos de até 3, palavra atual em amarelo)
W = [w for w in W if not (w[0]=='lá,' )]
W = [['solar' if w[0]=='só' and abs(w[1]-14.32)<0.02 else w[0], w[1], w[2]] for w in W]
words = [(FIX.get(w[0], w[0]).strip(), w[1], w[2]) for w in W]
KEY = {'dois','carros','sexta','-feira,','confirmado,','diretoria','mesmo','ano,','interna','branca,','branca.','revisados,','limitada,','diferencial,','diferencial'}
groups, cur = [], []
for i, w in enumerate(words):
    cur.append(i)
    end_punct = w[0].endswith((',', '.')) 
    if len(cur) == 3 or end_punct or (i+1 < len(words) and words[i+1][1] - w[2] > 0.6):
        groups.append(cur); cur = []
if cur: groups.append(cur)
for gi, g in enumerate(groups):
    gend = t(words[g[-1]][2]) + 0.25
    if gi+1 < len(groups): gend = min(gend, t(words[groups[gi+1][0]][1]))
    for k, i in enumerate(g):
        s = t(words[i][1])
        e = t(words[g[k+1]][1]) if k+1 < len(g) else gend
        if e <= s: continue
        parts = []
        for j in g:
            txt = words[j][0].upper().rstrip(',.')
            if j == i:
                parts.append(r"{\c%s\fscx118\fscy118\t(0,110,\fscx100\fscy100)}%s{\r}" % (YEL, txt))
            else:
                parts.append(txt)
        ev.append(f"Dialogue: 1,{ts(s)},{ts(e)},Leg,,0,0,0,,{' '.join(parts)}")
# ---- etiquetas ligadas à fala (início, fim no bruto, texto)
TAGS = [
 (0.0, 1.8,  r"DENTRO TEM {\c%s}DIFERENCIAL" % YEL),
 (2.9, 5.3,  r"UMA TEM {\c%s}INTERNA BRANCA" % YEL),
 (5.5, 7.4,  r"OUTRA {\c%s}INTERNA PRETA" % YEL),
 (10.6, 13.4, r"{\c%s}✔{\c&HFFFFFF&} VERSÃO {\c%s}TOP DE LINHA" % (YEL, YEL)),
 (13.5, 15.2, r"SÓ NÃO VEM COM {\c%s}TETO SOLAR" % YEL),
 (19.9, 23.4, r"{\c%s}✔{\c&HFFFFFF&} OS DOIS {\c%s}COM 2027" % (YEL, YEL)),
]
for s, e, txt in TAGS:
    S, E = t(s), t(e)
    anim = r"{\fad(80,160)\fscx70\fscy70\t(0,160,\fscx108\fscy108)\t(160,300,\fscx100\fscy100)}"
    ev.append(f"Dialogue: 2,{ts(S)},{ts(E)},Tag,,0,0,0,,{anim}{txt}")
# ---- parte 1 de 3: selo fixo e aviso de continuação (sem CTA; ele fica na última parte)
ev.append(f"Dialogue: 5,{ts(0)},{ts(TOTAL)},Part,,0,0,0,,{{\\fad(150,0)}}PARTE 2/2")
cs = t(23.4)
ev.append(f"Dialogue: 3,{ts(cs)},{ts(TOTAL)},Big,,0,0,0,,{{\\pos(540,700)\\fad(120,0)\\fscx60\\fscy60\\t(0,200,\\fscx110\\fscy110)\\t(200,330,\\fscx100\\fscy100)}}COMENTE\\N{{\\c{YEL}}}\"EU QUERO\"")
ev.append(f"Dialogue: 3,{ts(cs+0.5)},{ts(TOTAL)},Big,,0,0,0,,{{\\pos(540,980)\\fad(120,0)\\fscx60\\fscy60\\t(0,200,\\fscx105\\fscy105)\\t(200,330,\\fscx100\\fscy100)\\fs96}}E CHAMA\\NNO DIRECT")
x = cs + 0.9
while x < TOTAL:
    ev.append(f"Dialogue: 4,{ts(x)},{ts(min(x+0.6,TOTAL))},Arr,,0,0,0,,{{\\move(540,1130,540,1170,0,300)}}▼")
    x += 0.6
open('entregas/legendas.ass', 'w').write(hdr + "\n".join(ev) + "\n")

# ---- zoom: punch-in suave nos destaques
BUMPS = [0.85, 3.1, 5.6, 10.7, 13.6, 21.7]
terms = []
for s in BUMPS:
    S = t(s)
    terms.append(f"0.06*between(t,{S:.2f},{S+0.2:.2f})*(t-{S:.2f})/0.2")
    terms.append(f"0.06*between(t,{S+0.2:.2f},{S+1.3:.2f})*(1-(t-{S+0.2:.2f})/1.1)")
Z = "1.06+" + "+".join(terms)
vf = (f"vidstabtransform=input=entregas/stab.trf:smoothing=12:zoom=0,"
      f"scale=w='trunc(1080*({Z})/2)*2':h=-2:eval=frame:flags=bicubic,"
      f"crop=1080:1920,eq=contrast=1.08:saturation=1.22:gamma=0.98,unsharp=5:5:0.5,"
      f"tpad=stop_mode=clone:stop_duration={TAIL},fps=30,"
      f"subtitles=entregas/legendas.ass:fontsdir=/usr/share/fonts/opentype/inter:force_style=,format=yuv420p")
open('entregas/vf.txt', 'w').write(vf)
src = 'bruto/video.mov'
run = lambda c: subprocess.run(c, check=True)
run(['ffmpeg','-v','error','-y','-ss',str(SS),'-i',src,'-vf','vidstabdetect=shakiness=6:result=entregas/stab.trf','-an','-f','null','-'])
af = f"highpass=f=90,afftdn=nr=12,loudnorm=I=-16:TP=-1.5:LRA=9,apad=pad_dur={TAIL}"
run(['ffmpeg','-v','error','-y','-ss',str(SS),'-i',src,'-filter_script:v','entregas/vf.txt','-af',af,
     '-t',f'{TOTAL:.2f}','-c:v','libx264','-crf','18','-preset','medium','-c:a','aac','-b:a','192k','-movflags','+faststart',
     'entregas/anuncio_compass_parte2_9x16.mp4'])

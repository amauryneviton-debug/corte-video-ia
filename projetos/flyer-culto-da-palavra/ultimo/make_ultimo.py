# Flyer "Último Culto da Palavra": mesma arte aprovada do Culto da Palavra (v4), com o título alterado. Formatos post 4:5 e stories 9:16.
import sys
fmt=sys.argv[1]
if fmt=='post':
    H=1350; logo_top=58; W=700; top=196; tt=846; bg=dict(w=1080,left=0,top=0)
else:
    H=1920; logo_top=150; W=860; top=330; tt=1270; bg=dict(w=1350,left=-135,top=150)
left=540-W/2
html=f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:{H}px;position:relative;overflow:hidden;background:#071226;font-family:'Inter',sans-serif;color:#fff}}
.bg{{position:absolute;left:{bg['left']}px;top:{bg['top']}px;width:{bg['w']}px;-webkit-mask-image:linear-gradient(transparent,#000 6%,#000 94%,transparent)}}
.scrim{{position:absolute;left:150px;top:{tt-34}px;width:780px;height:110px;background:radial-gradient(closest-side,rgba(7,18,38,.85),rgba(7,18,38,0))}}
.frame{{position:absolute;inset:34px;border:1px solid rgba(201,169,106,.45)}}
.logo{{position:absolute;top:{logo_top}px;left:0;width:100%;text-align:center}}
.logo img{{height:78px}}
.logo .ig{{margin-top:12px;font-size:15px;letter-spacing:.34em;padding-left:.34em;font-weight:500;color:#eef1f6}}
.logo .mi{{margin-top:6px;font-size:12px;letter-spacing:.28em;padding-left:.28em;color:#c9a96a;font-weight:500}}
.pastor{{position:absolute;left:{left}px;top:{top}px;width:{W}px}}
.title{{position:absolute;left:0;width:100%;top:{tt}px;text-align:center}}
.title .a{{font-size:22px;letter-spacing:.42em;color:#c9a96a;font-weight:500;padding-left:.42em;text-shadow:0 2px 14px rgba(0,0,0,.7)}}
.title .a b{{color:#fff;font-weight:700}}
.title .b{{font-family:'Caladea','Bitstream Charter',serif;font-size:132px;line-height:1;margin-top:4px;font-weight:700;letter-spacing:.01em;text-shadow:0 6px 30px rgba(0,0,0,.55)}}
.title .y{{margin-top:6px;font-size:22px;letter-spacing:.5em;padding-left:.5em;color:#c9a96a;font-weight:600}}
.name{{position:absolute;left:0;width:100%;top:{tt+204}px;text-align:center}}
.name .n{{font-size:20px;letter-spacing:.42em;font-weight:600;padding-left:.42em}}
.name .r{{margin-top:8px;font-size:13px;letter-spacing:.38em;color:#c9a96a;font-weight:500;padding-left:.38em}}
.rule{{position:absolute;left:50%;top:{tt+268}px;width:90px;height:1px;background:#c9a96a;transform:translateX(-50%)}}
.info{{position:absolute;left:110px;right:110px;top:{tt+290}px;display:flex;justify-content:center;align-items:center;gap:56px}}
.col{{text-align:center}}
.col .k{{font-size:12px;letter-spacing:.38em;padding-left:.38em;color:#c9a96a;font-weight:600;margin-bottom:9px}}
.col .v{{font-size:30px;font-weight:600;letter-spacing:.06em}}
.sep{{width:1px;height:66px;background:rgba(201,169,106,.5)}}
.addr{{position:absolute;left:0;width:100%;top:{tt+384}px;text-align:center;font-size:18px;letter-spacing:.14em;line-height:1.7;color:#dfe4ee}}
.addr b{{font-weight:600;color:#fff}}
</style></head><body>
<img class="bg" src="bg_v3.png">
<img class="pastor" src="pastor_v3.png">
<div class="scrim"></div><div class="frame"></div>
<div class="logo"><img src="logo_crisp.png"><div class="ig">IGREJA EVANGÉLICA ASSEMBLEIA DE DEUS</div><div class="mi">MINISTÉRIO ABENÇOADOS E ABENÇOADORES</div></div>
<div class="title"><div class="a"><b>ÚLTIMO</b> CULTO DA</div><div class="b">Palavra</div><div class="y">DE 2026</div></div>
<div class="name"><div class="n">PR. MARCOS VINICIO</div><div class="r">PASTOR PRESIDENTE</div></div>
<div class="rule"></div>
<div class="info"><div class="col"><div class="k">DATA</div><div class="v">HOJE</div></div><div class="sep"></div><div class="col"><div class="k">HORÁRIO</div><div class="v">19H</div></div></div>
<div class="addr"><b>RUA EUCLIDES RAMOS, LOTE 1179</b><br>JOAQUIM DE OLIVEIRA — CEP 24813-952</div>
</body></html>'''
open(f'ultimo_{fmt}.html','w').write(html)

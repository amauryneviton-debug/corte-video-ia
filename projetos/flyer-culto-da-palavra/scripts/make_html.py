import sys
W=float(sys.argv[1]); top=float(sys.argv[2]); title_top=float(sys.argv[3])
left=540-W/2
html=f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;position:relative;overflow:hidden;background:#071226;font-family:'Inter',sans-serif;color:#fff}}
.bg{{position:absolute;left:0;top:0;width:1080px;height:1350px}}
.scrim{{position:absolute;left:220px;top:{title_top-22}px;width:640px;height:88px;background:radial-gradient(closest-side,rgba(7,18,38,.82),rgba(7,18,38,0))}}
.frame{{position:absolute;inset:34px;border:1px solid rgba(201,169,106,.45)}}
.logo{{position:absolute;top:58px;left:0;width:100%;text-align:center}}
.logo img{{height:78px}}
.logo .ig{{margin-top:12px;font-size:15px;letter-spacing:.34em;padding-left:.34em;font-weight:500;color:#eef1f6}}
.logo .mi{{margin-top:6px;font-size:12px;letter-spacing:.28em;padding-left:.28em;color:#c9a96a;font-weight:500}}
.pastor{{position:absolute;left:{left}px;top:{top}px;width:{W}px}}
.title{{position:absolute;left:0;width:100%;top:{title_top}px;text-align:center}}
.title .a{{font-size:20px;letter-spacing:.7em;color:#c9a96a;font-weight:500;padding-left:.7em;text-shadow:0 2px 14px rgba(0,0,0,.6)}}
.title .b{{font-family:'Caladea','Bitstream Charter',serif;font-size:132px;line-height:1;margin-top:4px;font-weight:700;letter-spacing:.01em;text-shadow:0 6px 30px rgba(0,0,0,.55)}}
.name{{position:absolute;left:0;width:100%;top:{title_top+166}px;text-align:center}}
.name .n{{font-size:20px;letter-spacing:.42em;font-weight:600;padding-left:.42em}}
.name .r{{margin-top:8px;font-size:13px;letter-spacing:.38em;color:#c9a96a;font-weight:500;padding-left:.38em}}
.rule{{position:absolute;left:50%;top:{title_top+233}px;width:90px;height:1px;background:#c9a96a;transform:translateX(-50%)}}
.info{{position:absolute;left:110px;right:110px;top:{title_top+258}px;display:flex;justify-content:center;align-items:center;gap:56px}}
.col{{text-align:center}}
.col .k{{font-size:12px;letter-spacing:.38em;padding-left:.38em;color:#c9a96a;font-weight:600;margin-bottom:9px}}
.col .v{{font-size:30px;font-weight:600;letter-spacing:.06em}}
.sep{{width:1px;height:66px;background:rgba(201,169,106,.5)}}
.addr{{position:absolute;left:0;width:100%;top:{title_top+358}px;text-align:center;font-size:18px;letter-spacing:.14em;line-height:1.7;color:#dfe4ee}}
.addr b{{font-weight:600;color:#fff}}
</style></head><body>
<img class="bg" src="bg_v3.png">
<img class="pastor" src="pastor_v3.png">
<div class="scrim"></div><div class="frame"></div>
<div class="logo"><img src="logo_crisp.png"><div class="ig">IGREJA EVANGÉLICA ASSEMBLEIA DE DEUS</div><div class="mi">MINISTÉRIO ABENÇOADOS E ABENÇOADORES</div></div>
<div class="title"><div class="a">CULTO DA</div><div class="b">Palavra</div></div>
<div class="name"><div class="n">PR. MARCOS VINICIO</div><div class="r">PASTOR PRESIDENTE</div></div>
<div class="rule"></div>
<div class="info"><div class="col"><div class="k">DATA</div><div class="v">HOJE</div></div><div class="sep"></div><div class="col"><div class="k">HORÁRIO</div><div class="v">19H</div></div></div>
<div class="addr"><b>RUA EUCLIDES RAMOS, LOTE 1179</b><br>JOAQUIM DE OLIVEIRA — CEP 24813-952</div>
</body></html>'''
open('flyer_v3.html','w').write(html)

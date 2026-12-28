# Gera banner.html (story 1080x1920 ou post 1080x1350)
import sys
fmt=sys.argv[1]
CANT=[('s1','MORGANA','VIEIRA'),('s2','GABRIEL','DE JESUS'),('s3','NYCOLLE','SILVEIRA')]
PREG=[('s4','PR. MARCELO','RIBEIRO'),('p2','PR. LUCIEL','PORTELA'),('p3','PR. STEFANI','SANTOS'),('p4','PR. ROBSON','MALDONADO'),
      ('p5','EV. MILMER','ARAÚJO'),('p6','EV. ISAÍAS','SILVA'),('p7','EV. PAULO','JÚNIOR'),('p8','PR. R. V.','SILVA')]
if fmt=='story':
    W,H=1080,1920
    L=dict(logo=(70,70,110),tit_x=70,tit_y=210,tit_fs=128,date_y=490,addr_y=650,pres=(None,95,700),plate=(800,705),
           cant_y=830,cw=300,cimg=250,cfs=38,preg_y=1262,pw=240,pimg=170,pfs=30,foot_y=1862,lab=34,gap=16)
else:
    W,H=1080,1350
    L=dict(logo=(60,36,80),tit_x=60,tit_y=122,tit_fs=96,date_y=330,addr_y=442,pres=(None,8,470),plate=(850,388),
           cant_y=500,cw=240,cimg=150,cfs=27,preg_y=790,pw=240,pimg=125,pfs=24,foot_y=1262,lab=26,gap=14)
def tile(k,a,b,w,img,fs):
    bs='cover' if img>=w*0.68 else 'auto 200%'
    return f'''<div class="tile" style="width:{w}px"><div class="ph" style="height:{img}px;background-image:url(tile_{k}.png);background-size:{bs}"></div>
<div class="nm" style="font-size:{fs}px"><span>{a}</span><b>{b}</b></div></div>'''
cant=''.join(tile(k,a,b,L['cw'],L['cimg'],L['cfs']) for k,a,b in CANT)
preg=''.join(tile(k,a,b,L['pw'],L['pimg'],L['pfs']) for k,a,b in PREG)
lx,ly,lh=L['logo']; _,py,ph=L['pres']; px=W-int(ph*1122/1402)+10; plx,ply=L['plate']
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Anton;src:url(anton.woff2)}}@font-face{{font-family:Bebas;src:url(bebas.woff2)}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{W}px;height:{H}px;overflow:hidden;background:#0A1633;position:relative;font-family:Bebas,sans-serif;color:#fff}}
#bg{{position:absolute;inset:0;background:url(igreja_bg.jpg) center top/cover;opacity:.9}}
.glow{{position:absolute;border-radius:50%;filter:blur(60px)}}
#grain{{position:absolute;inset:0;background:url(grain.png);opacity:.06;mix-blend-mode:overlay}}
.rays{{position:absolute;left:{px-200}px;top:-200px;width:1100px;height:{ph+300}px;
 background:conic-gradient(from 200deg at 60% 0%,transparent 0deg,rgba(159,180,255,.14) 8deg,transparent 16deg,rgba(159,180,255,.10) 26deg,transparent 34deg,rgba(159,180,255,.12) 46deg,transparent 56deg);filter:blur(6px)}}
#logo{{position:absolute;left:{lx}px;top:{ly}px;height:{lh}px}}
.tit{{position:absolute;left:{L['tit_x']}px;top:{L['tit_y']}px;font-family:Anton;font-size:{L['tit_fs']}px;line-height:.98;letter-spacing:.01em;text-shadow:0 6px 30px rgba(0,0,0,.6)}}
.tit .b{{color:#9fb4ff}}
.date{{position:absolute;left:{L['tit_x']}px;top:{L['date_y']}px;font-size:{int(L['tit_fs']*.44)}px;letter-spacing:.06em;line-height:1.05}}
.date .h{{display:inline-block;margin-top:{int(L['tit_fs']*.1)}px;background:#1F3A93;border:2px solid #9fb4ff;padding:4px 18px 0;border-radius:8px;color:#fff}}
#pres{{position:absolute;left:{px}px;top:{py}px;height:{ph}px;filter:drop-shadow(0 10px 40px rgba(0,0,0,.55));
 -webkit-mask-image:linear-gradient(#000 78%,transparent 99%)}}
.plate{{position:absolute;left:{plx}px;top:{ply}px;text-align:center;transform:translateX(-50%)}}
.plate .r{{display:inline-block;background:#fff;color:#0A1633;font-size:{int(L['lab']*.95)}px;letter-spacing:.16em;padding:5px 18px 1px 22px;border-radius:6px}}
.plate .n{{font-family:Anton;font-size:{int(L['lab']*1.75)}px;line-height:1.1;margin-top:6px;text-shadow:0 4px 18px rgba(0,0,0,.8);white-space:nowrap}}
.sec{{position:absolute;left:0;width:{W}px;display:flex;flex-direction:column;align-items:center}}
.lab{{display:flex;align-items:center;gap:22px;font-size:{L['lab']}px;letter-spacing:.32em;color:#9fb4ff;margin-bottom:{int(L['lab']*.5)}px}}
.lab:before,.lab:after{{content:"";width:120px;height:2px;background:linear-gradient(90deg,transparent,#9fb4ff)}}
.lab:after{{transform:scaleX(-1)}}
.row{{display:flex;gap:{L['gap']}px;justify-content:center;flex-wrap:wrap;width:{W-60}px;row-gap:{L['gap']}px}}
.tile{{border-radius:16px;overflow:hidden;background:linear-gradient(#2a4bb0,#0f2259 70%);border:1.5px solid rgba(159,180,255,.45);box-shadow:0 10px 30px rgba(0,0,0,.45)}}
.ph{{background-repeat:no-repeat;background-position:center top;-webkit-mask-image:linear-gradient(#000 80%,transparent)}}
.nm{{background:#0A1633;text-align:center;font-family:Anton;line-height:1.08;padding:8px 4px 10px;border-top:3px solid #1F3A93}}
.nm span,.nm b{{display:block;font-weight:400;white-space:nowrap}}
.nm b{{color:#9fb4ff}}
.addr{{position:absolute;left:{L['tit_x']}px;top:{L['addr_y']}px;font-size:{int(L['tit_fs']*.27)}px;letter-spacing:.08em;line-height:1.15;color:#c9d5ff;padding-left:{int(L['tit_fs']*.27)}px;border-left:4px solid #9fb4ff}}
.foot{{position:absolute;left:0;top:{L['foot_y']}px;width:{W}px;text-align:center;font-size:{L['lab']+4}px;letter-spacing:.08em;line-height:1.2}}
.foot small{{display:block;font-size:{L['lab']-4}px;color:#9fb4ff;letter-spacing:.22em}}
</style></head><body>
<div id="bg"></div>
<div style="position:absolute;left:{px-250}px;top:{py-150}px;width:{ph+400}px;height:{ph+300}px;background:radial-gradient(closest-side,rgba(60,95,210,.55),rgba(31,58,147,.25) 55%,transparent)"></div>

<img id="pres" src="pres.png">
<img id="logo" src="logo.png">
<div class="tit">JANEIRO<br><span class="b">PROFÉTICO</span></div>
<div class="date">24 A 31 DE JANEIRO<br><span class="h">A PARTIR DAS 19H</span></div>
<div class="plate"><div class="r">PASTOR PRESIDENTE</div><div class="n">PR. MARCOS VINICIO</div></div>
<div class="sec" style="top:{L['cant_y']}px"><div class="lab">CANTORES</div><div class="row">{cant}</div></div>
<div class="sec" style="top:{L['preg_y']}px"><div class="lab">PREGADORES</div><div class="row">{preg}</div></div>
<div class="addr">RUA EUCLIDES RAMOS, LOTE 1179<br>JOAQUIM DE OLIVEIRA</div><div class="foot">VENHA E TRAGA A SUA FAMÍLIA!</div>
<div id="grain"></div>
</body></html>'''
open(f'banner_{fmt}.html','w').write(html)

# Banner v2: pessoas recortadas soltas no fundo (sem cards), pastor grande, data/hora/endereço no rodapé
import sys
fmt=sys.argv[1]
CANT=[('s1','MORGANA','VIEIRA'),('s2','GABRIEL','DE JESUS'),('m3','MARIANA','MELO')]
PREG=[('s4','PR. MARCELO','RIBEIRO'),('p2','PR. LUCIEL','PORTELA'),('p3','PR. STEFANI','SANTOS'),('p4','PR. ROBSON','MALDONADO'),
      ('p5','EV. MILMER','ARAÚJO'),('p6','EV. ISAÍAS','SILVA'),('p7','EV. PAULO','JÚNIOR'),('p8','PR. R. V.','SILVA')]
BR=900/770  # proporção do busto (largura/altura)
if fmt=='story':
    W,H=1080,1920
    L=dict(logo=(70,64,104),tit=(70,196,138),tag_y=486,plate_y=560,pres=(60,790),
           cant=dict(y=812,w=262,step=300,x0=540,fs=26,cols=3,rowh=0),
           preg=dict(y=1150,w=262,step=258,x0=540,fs=26,cols=4,rowh=272),
           foot_y=1792,lab=32)
else:
    W,H=1080,1350
    L=dict(logo=(56,36,76),tit=(56,124,96),tag_y=330,plate_y=372,pres=(0,500),
           cant=dict(y=478,w=232,step=250,x0=540,fs=22,cols=3,rowh=0),
           preg=dict(y=762,w=232,step=250,x0=540,fs=22,cols=4,rowh=200),
           foot_y=1234,lab=24)
def bust(k,a,b,cx,y,w,fs):
    h=int(w/BR)
    return f'''<div class="b" style="left:{cx-w/2:.0f}px;top:{y}px;width:{w}px">
<img src="bust_{k}.png" style="width:{w}px;height:{h}px">
<div class="nm" style="font-size:{fs}px;margin-top:-{int(h*0.13)}px">{a} <b>{b}</b></div></div>'''
def group(lst,g,label):
    out=[];cols=g['cols'];lab_h=int(L['lab']*1.75)
    out.append(f'<div class="lab" style="top:{g["y"]}px;left:{g["x0"]}px">{label}</div>')
    for i,(k,a,b) in enumerate(lst):
        r,c=divmod(i,cols); n=min(cols,len(lst)-r*cols)
        cx=g['x0']+(c-(n-1)/2)*g['step']
        out.append(bust(k,a,b,cx,g['y']+lab_h+r*g.get('rowh',0),g['w'],g['fs']))
    return ''.join(out)
lx,ly,lh=L['logo']; tx,ty,tfs=L['tit']; pt,ph=L['pres']; pw=int(ph*1122/1402); px=W-pw+int(pw*0.06)
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Anton;src:url(anton.woff2)}}@font-face{{font-family:Bebas;src:url(bebas.woff2)}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{W}px;height:{H}px;overflow:hidden;background:#0A1633;position:relative;font-family:Bebas,sans-serif;color:#fff}}
#bg{{position:absolute;inset:0;background:url(igreja_bg.jpg) center top/cover;opacity:.9;filter:blur(5px);transform:scale(1.03)}}
#shade{{position:absolute;inset:0;background:linear-gradient(transparent 38%,rgba(10,22,51,.55) 60%,rgba(8,16,40,.85))}}
#grain{{position:absolute;inset:0;background:url(grain.png);opacity:.05;mix-blend-mode:overlay}}
#logo{{position:absolute;left:{lx}px;top:{ly}px;height:{lh}px}}
.tit{{position:absolute;left:{tx}px;top:{ty}px;font-family:Anton;font-size:{tfs}px;line-height:.98;text-shadow:0 6px 30px rgba(0,0,0,.6)}}
.tit .b{{color:#9fb4ff}}
.tag{{position:absolute;left:{tx}px;top:{L['tag_y']}px;font-size:{int(tfs*.30)}px;letter-spacing:.12em;color:#dfe6ff}}
.plate{{position:absolute;left:{tx}px;top:{L['plate_y']}px}}
.plate .r{{display:inline-block;background:#fff;color:#0A1633;font-size:{int(tfs*.25)}px;letter-spacing:.16em;padding:5px 16px 1px 18px;border-radius:6px}}
.plate .n{{font-family:Anton;font-size:{int(tfs*.40)}px;line-height:1.1;margin-top:8px;text-shadow:0 4px 18px rgba(0,0,0,.8);white-space:nowrap}}
#presgl{{position:absolute;left:{px-int(pw*.35)}px;top:{pt-int(ph*.05)}px;width:{int(pw*1.6)}px;height:{int(ph*1.05)}px;
 background:radial-gradient(closest-side,rgba(70,110,225,.55),rgba(31,58,147,.22) 60%,transparent)}}
#pres{{position:absolute;left:{px}px;top:{pt}px;height:{ph}px;
 -webkit-mask-image:linear-gradient(#000 80%,transparent 99%)}}
.lab{{position:absolute;transform:translateX(-50%);display:flex;align-items:center;gap:20px;font-size:{L['lab']}px;letter-spacing:.32em;color:#9fb4ff;white-space:nowrap}}
.lab:before,.lab:after{{content:"";width:110px;height:2px;background:linear-gradient(90deg,transparent,#9fb4ff)}}
.lab:after{{transform:scaleX(-1)}}
.b{{position:absolute;text-align:center}}
.b img{{display:block;position:relative;filter:drop-shadow(0 8px 18px rgba(0,0,0,.45))}}
.gl{{position:absolute;left:0;top:0;width:100%;background:radial-gradient(closest-side at 50% 42%,rgba(80,120,235,.45),transparent 75%)}}
.nm{{position:relative;font-family:Anton;white-space:nowrap;text-shadow:0 3px 12px rgba(0,0,0,.9),0 0 3px rgba(0,0,0,.8)}}
.nm b{{font-weight:400;color:#9fb4ff}}
.foot{{position:absolute;left:0;top:{L['foot_y']}px;width:{W}px;text-align:center}}
.foot .d{{font-size:{int(L['lab']*1.6)}px;letter-spacing:.06em;line-height:1}}
.foot .d span{{display:inline-block;background:#1F3A93;border:2px solid #9fb4ff;border-radius:8px;padding:4px 16px 0;margin-left:12px}}
.foot .a{{font-size:{int(L['lab']*.95)}px;letter-spacing:.12em;color:#c9d5ff;margin-top:{int(L['lab']*.35)}px}}
</style></head><body>
<div id="bg"></div><div id="shade"></div>
<div id="presgl"></div><img id="pres" src="pres_rt.png">
<img id="logo" src="logo.png">
<div class="tit">JANEIRO<br><span class="b">PROFÉTICO</span></div>
<div class="tag">VENHA E TRAGA A SUA FAMÍLIA!</div>
<div class="plate"><div class="r">PASTOR PRESIDENTE</div><div class="n">PR. MARCOS VINICIO</div></div>
{group(CANT,L['cant'],'CANTORES')}
{group(PREG,L['preg'],'PREGADORES')}
<div class="foot"><div class="d">24 A 31 DE JANEIRO<span>A PARTIR DAS 19H</span></div>
<div class="a">RUA EUCLIDES RAMOS, LOTE 1179 · JOAQUIM DE OLIVEIRA</div></div>
<div id="grain"></div>
</body></html>'''
open(f'banner2_{fmt}.html','w').write(html)

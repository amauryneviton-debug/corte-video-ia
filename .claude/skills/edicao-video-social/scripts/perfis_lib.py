from PIL import Image, ImageDraw, ImageFont
F="/usr/share/fonts/opentype/inter/"
GOLD=(245,197,66)
def crop(n,box):
    pass
def selo(d,cx,cy,r):
    import math
    pts=[]
    for i in range(16):
        a=math.pi*2*i/16; rr=r if i%2==0 else r*0.82
        pts.append((cx+rr*math.cos(a),cy+rr*math.sin(a)))
    d.polygon(pts,fill=(29,155,240))
    d.line([(cx-r*.42,cy+r*.02),(cx-r*.1,cy+r*.34),(cx+r*.45,cy-r*.3)],fill="white",width=max(3,int(r*.2)),joint="curve")
def faz(foto,nome,saida):
    S=4  # supersample
    R=84; pad=10
    f=ImageFont.truetype(F+"Inter-SemiBold.otf",36*S)
    tmp=ImageDraw.Draw(Image.new("RGB",(10,10)))
    tw=tmp.textlength(nome,font=f)/S
    H=2*R+2*pad; wpill=int(tw+34+44+30)
    W=int(2*R+pad+wpill+pad)
    im=Image.new("RGBA",(W*S,H*S),(0,0,0,0)); d=ImageDraw.Draw(im)
    # pílula (atrás da foto)
    py0=H//2-38; py1=H//2+38
    px0=pad+R*2-30
    d.rounded_rectangle([px0*S,py0*S,(px0+wpill+30)*S,py1*S],radius=38*S,fill=(20,20,20,225))
    d.text(((px0+30+22)*S,(H//2)*S),nome,font=f,fill=(255,255,255,255),anchor="lm")
    selo(d,(px0+30+22+tw+26)*S,(H//2)*S,15*S,)
    # foto circular com anel dourado
    d.ellipse([pad*S,pad*S,(pad+2*R)*S,(pad+2*R)*S],fill=GOLD+(255,))
    ph=Image.open(foto).convert("RGB").resize(((2*R-12)*S,(2*R-12)*S),Image.LANCZOS)
    m=Image.new("L",ph.size,0); ImageDraw.Draw(m).ellipse([0,0,ph.size[0]-1,ph.size[1]-1],fill=255)
    im.paste(ph,((pad+6)*S,(pad+6)*S),m)
    im=im.resize((W,H),Image.LANCZOS); im.save(saida); return W,H

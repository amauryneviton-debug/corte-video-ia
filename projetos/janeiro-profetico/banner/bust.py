# Busto padronizado (ombros para cima) + tratamento de pele (tira brilho, suaviza, nitidez)
import json, os, sys, numpy as np, cv2
from PIL import Image
J='/tmp/claude-0/s/626983868610/scratchpad/jp/'
F={ # id: (arquivo, topo do cabelo, queixo, centro do rosto x) em pixels da foto original
'p0':('pres_src.png',37,375,530),
's1':(J+'dl/fotos/s1_f.png',253,512,403),
's2':(J+'dl/fotos/s2_f.png',160,311,350),
's3':(J+'dl/fotos/s3_f.png',212,405,395),
'm3':('mariana_recorte.png',426,685,280),   # Mariana Melo (substituiu a Nycolle, s3)
's4':(J+'dl/fotos/s4.png',224,410,415),
'p2':(J+'dl/fotos/p2.png',85,304,597),
'p3':('p3_cut.png',230,598,405),
'p4':(J+'dl/08/recorte.png',0,426,520),
'p5':(J+'dl/fotos/p5.png',10,383,583),
'p6':(J+'dl/10/recorte.png',109,382,520),
'p7':(J+'dl/fotos/p7_e.png',60,498,604),
'p8':(J+'dl/12/recorte.png',67,460,537)}
ADJ=json.load(open('badj.json')) if os.path.exists('badj.json') else {}
OW,OH=900,770           # saída: largura 2.7h, altura 2.31h  -> h = 333 px
def fill_bg(rgb, alpha, er=0):
    """preenche a área transparente (e a borda, se er>0) com a cor do interior: tira a franja escura do recorte"""
    m=(alpha>=250).astype(np.uint8)
    if er: m=cv2.erode(m,np.ones((2*er+1,2*er+1),np.uint8))
    img=rgb.astype(np.float32); acc=img*m[...,None]; w=m.astype(np.float32)
    for s in (2,4,8,16,32,64):
        A=cv2.GaussianBlur(acc,(0,0),s); Wt=cv2.GaussianBlur(w,(0,0),s)
        fill=A/np.maximum(Wt,1e-4)[...,None]
        img=np.where((w>0)[...,None],img,fill); 
        acc=img*np.maximum(w,Wt>1e-3)[...,None]; w=np.maximum(w,(Wt>1e-3).astype(np.float32))
    return np.clip(img,0,255).astype(np.uint8)

def retouch(rgb, alpha, head):
    """Tratamento discreto: só reduz reflexo de suor/oleosidade na pele, sem suavizar nem mudar feição.
    rgb uint8 RGB, head=(cx,top,chin) em px da imagem de trabalho"""
    cx,t,c=head; h=c-t
    rgb=fill_bg(rgb,alpha)
    H,W=alpha.shape
    yy,xx=np.mgrid[0:H,0:W]
    ell=((xx-cx)/(0.62*h))**2+((yy-(t+c)/2)/(0.64*h))**2
    region=np.clip((1.25-ell)/0.5,0,1)
    lab=cv2.cvtColor(rgb,cv2.COLOR_RGB2LAB).astype(np.float32)
    L,A,B=lab[...,0],lab[...,1],lab[...,2]
    ycc=cv2.cvtColor(rgb,cv2.COLOR_RGB2YCrCb).astype(np.float32)
    cr,cb=ycc[...,1],ycc[...,2]
    skin0=(cr>130)&(cr<180)&(cb>75)&(cb<135)&(L>60)
    sel=skin0&(region>0.8)&(alpha>250)
    ma,mb=np.median(A[sel]),np.median(B[sel])
    # pele = cor perto da cor típica do rosto (exclui cabelo, barba, óculos, lábios fortes)
    dist=np.sqrt((A-ma)**2+(B-mb)**2)
    skin=np.clip((16-dist)/8,0,1)*(L>50)
    skin=cv2.GaussianBlur(skin.astype(np.float32),(0,0),max(1,h*0.01))
    m=np.clip(region*skin*(alpha/255.0),0,1)
    # reflexo = ponto mais claro que a vizinhança E com pouca cor (branco/acinzentado)
    base=cv2.GaussianBlur(L,(0,0),h*0.08)
    chroma=np.sqrt((A-128)**2+(B-128)**2); cbase=cv2.GaussianBlur(chroma,(0,0),h*0.08)
    hl=np.clip(L-base-3,0,None)*np.clip((cbase-chroma+2)/6,0,1)
    hl=cv2.GaussianBlur(hl,(0,0),max(1,h*0.006))
    w=np.clip(hl/12,0,1)*m
    lab[...,0]=L-0.65*hl*m
    lab[...,1]=A*(1-w*0.5)+ma*(w*0.5)
    lab[...,2]=B*(1-w*0.5)+mb*(w*0.5)
    out=cv2.cvtColor(np.clip(lab,0,255).astype(np.uint8),cv2.COLOR_LAB2RGB).astype(np.float32)
    # nitidez leve (só detalhe fino), sem mexer na borda do recorte
    inner=cv2.erode((alpha>250).astype(np.uint8),np.ones((7,7),np.uint8)).astype(np.float32)
    inner=cv2.GaussianBlur(inner,(0,0),2)
    blur=cv2.GaussianBlur(out,(0,0),0.9)
    out=out+(out-blur)*(0.45*inner)[...,None]
    return np.clip(out,0,255).astype(np.uint8)

def make(k, ow=OW, oh=OH, wf=2.7, topf=0.22, out=None):
    f,t,c,cx=F[k]; h=c-t; a=ADJ.get(k,{}); fcx=cx
    z=a.get('z',1.0); cx+=a.get('dx',0)*h
    im=Image.open(f).convert('RGBA')
    cw=wf*h*z; ch=cw*oh/ow
    x0=cx-cw/2; y0=t-topf*h*z+a.get('dy',0)*h
    box=tuple(int(round(v)) for v in (x0,y0,x0+cw,y0+ch))
    cr=Image.new('RGBA',(box[2]-box[0],box[3]-box[1]),(0,0,0,0)); cr.paste(im.crop(box),(0,0))
    ca=np.array(cr); er=max(1,int(round(h*0.006)))
    if 'wb' in a: ca[...,:3]=np.clip(ca[...,:3]*np.array(a['wb'])[None,None,:],0,255).astype(np.uint8)
    ca[...,:3]=fill_bg(ca[...,:3],ca[...,3],er)      # defringe na resolução original
    cr=Image.fromarray(ca).resize((ow,oh),Image.LANCZOS)
    ar=np.array(cr); s=ow/cw
    head=((fcx-box[0])*s,(t-box[1])*s,(c-box[1])*s)
    rgb=retouch(ar[...,:3],ar[...,3].astype(np.float32),head)
    al=ar[...,3].astype(np.float32)
    # fades: lados e base
    xs=np.arange(ow); r=np.clip(np.minimum(xs,ow-1-xs)/(ow*0.07),0,1)
    ys=np.arange(oh); b=np.clip((oh-1-ys)/(oh*0.22),0,1)**1.3
    al=al*r[None,:]*b[:,None]
    Image.fromarray(np.dstack([rgb,al.astype(np.uint8)])).save(out or f'bust_{k}.png')
    return box

if __name__=='__main__':
    ks=sys.argv[1:] or [k for k in F if k!='p0']
    for k in ks: print(k,make(k))

def make_pres(out='pres_rt.png'):
    f,t,c,cx=F['p0']
    ca=np.array(Image.open(f).convert('RGBA'))
    ca[...,:3]=fill_bg(ca[...,:3],ca[...,3],2)
    rgb=retouch(ca[...,:3],ca[...,3].astype(np.float32),(cx,t,c))
    Image.fromarray(np.dstack([rgb,ca[...,3]])).save(out)

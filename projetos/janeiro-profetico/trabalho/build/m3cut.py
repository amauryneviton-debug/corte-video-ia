# ATENCAO: tentativa descartada (quadro do video). O usuario mandou uma foto: ver m4 / dl/fotos/m4_recorte_higgsfield.png
# Recorte da Mariana Melo (quadro 6,37 s do video dela) -> dl/fotos/m3_f.png
import cv2, numpy as np, os
from pymatting import estimate_alpha_cf, estimate_foreground_ml
D=os.path.join(os.environ.get('JP',os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),'dl','fotos')+'/'
S=2
im=cv2.imread(D+'m3.jpg'); H,W=im.shape[:2]
def r(x0,y0,x1,y1): return tuple(int(v*S) for v in (x0,y0,x1,y1))
mask=np.full((H,W),cv2.GC_PR_BGD,np.uint8)
def R(v,x0,y0,x1,y1): a=r(x0,y0,x1,y1); mask[a[1]:a[3],a[0]:a[2]]=v
def E(v,cx,cy,ax,ay): cv2.ellipse(mask,(cx*S,cy*S),(ax*S,ay*S),0,0,360,int(v),-1)
R(cv2.GC_BGD,0,0,576,272); R(cv2.GC_BGD,0,0,62,470); R(cv2.GC_BGD,372,250,576,432)
R(cv2.GC_BGD,492,432,576,680); R(cv2.GC_BGD,448,672,576,835); R(cv2.GC_BGD,0,835,576,1024)
R(cv2.GC_PR_FGD,88,288,352,570)
E(cv2.GC_FGD,282,405,42,58); R(cv2.GC_FGD,70,600,320,820); R(cv2.GC_FGD,350,560,420,800)
R(cv2.GC_FGD,150,330,300,520); R(cv2.GC_FGD,320,470,470,500)
bgm=np.zeros((1,65)); fgm=np.zeros((1,65))
cv2.grabCut(im,mask,None,bgm,fgm,8,cv2.GC_INIT_WITH_MASK)
m=((mask==1)|(mask==3)).astype(np.uint8)
n,lab,st,_=cv2.connectedComponentsWithStats(m); m=(lab==1+np.argmax(st[1:,4])).astype(np.uint8)
m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))
er=cv2.erode(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(13,13)))
di=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(13,13)))
# cabelo cacheado: faixa de incerteza maior na cabeca
hair=np.zeros_like(m); cv2.ellipse(hair,(220*S,420*S),(150*S,150*S),0,0,360,1,-1)
er2=cv2.erode(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(25,25))); di2=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(29,29)))
er=np.where(hair==1,er2,er); di=np.where(hair==1,di2,di)
tri=np.where(er==1,1.0,np.where(di==1,0.5,0.0))
tri[int(835*S):]=0; tri[:, :4]=np.where(tri[:, :4]>0,1.0,0)  # borda esquerda: blusa encosta no quadro
I=im[...,::-1].astype(np.float64)/255
a=estimate_alpha_cf(I,tri); a=np.clip(a,0,1); a[tri==1]=1; a[tri==0]=0; a=np.where(a<0.05,0,a)
F=estimate_foreground_ml(I,a)
out=np.dstack([np.clip(F*255,0,255).astype(np.uint8)[...,::-1],(a*255).astype(np.uint8)])
out=out[int(270*S):int(835*S)-8,0:int(500*S)]
# parede lilas que sobrou entre cabelo, queixo e mao do microfone
lab=cv2.cvtColor(out[...,:3],cv2.COLOR_BGR2Lab).astype(np.float32)
k=np.clip((lab[...,2]-112)/18,0,1); k=np.where(lab[...,0]>75,k,1.0)
box=np.zeros(k.shape,np.float32); box[380:650,600:820]=1; box=cv2.GaussianBlur(box,(0,0),6)
k=1-(1-k)*box
out[...,3]=(out[...,3]*k).astype(np.uint8)
cv2.imwrite(D+'m3_f.png',out)
nav=np.zeros_like(out[...,:3]); nav[:]=(90,50,25); al=out[...,3:]/255
cv2.imwrite(D+'m3_prev.jpg',(out[...,:3]*al+nav*(1-al)).astype(np.uint8))
print('ok',out.shape)

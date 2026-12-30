# ATENCAO: tentativa REPROVADA pelo usuario (cortou cachos/deformou o casaco). O recorte usado e o do Higgsfield: dl/fotos/m4_recorte_higgsfield.png
# Recorte da foto enviada da Mariana Melo (m4_orig.jpg) -> dl/fotos/m4_f.png
import cv2, numpy as np, os
from pymatting import estimate_alpha_cf, estimate_foreground_ml
D=os.path.join(os.environ.get('JP',os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),'dl','fotos')+'/'
im=cv2.imread(D+'m4_orig.jpg'); H,W=im.shape[:2]
Y0,Y1,X1=400,1092,820
mask=np.full((H,W),cv2.GC_PR_BGD,np.uint8)
def R(v,x0,y0,x1,y1): mask[y0:y1,x0:x1]=v
def E(v,cx,cy,ax,ay): cv2.ellipse(mask,(cx,cy),(ax,ay),0,0,360,int(v),-1)
R(0,0,0,W,418); R(0,600,400,W,600); R(0,0,400,205,598); R(0,800,400,W,H); R(0,0,725,78,H); R(0,0,Y1,W,H)
R(0,590,600,W,628); R(0,0,705,118,778); R(0,0,975,250,Y1); E(0,222,950,14,20)
cv2.fillPoly(mask,[np.array([(632,626),(W,626),(W,1010),(812,1010)])],0)
R(3,230,440,560,640); R(3,200,640,330,760)
E(1,285,585,32,60); R(1,330,485,465,615); R(1,300,760,620,1060); R(1,110,790,225,950); R(1,140,610,215,720)
cv2.line(mask,(18,692),(250,632),1,22)
LB=cv2.cvtColor(im,cv2.COLOR_BGR2Lab).astype(np.float32)
bk=(LB[...,1]>138)&(LB[...,2]<134)&(LB[...,0]>120)
bk=cv2.morphologyEx(bk.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8))>0
sub=np.zeros_like(bk); sub[418:800,430:820]=True
mask[bk&sub&(mask!=1)]=0
gy=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32)
sd=np.sqrt(np.maximum(cv2.blur(gy*gy,(7,7))-cv2.blur(gy,(7,7))**2,0))
sm=np.zeros_like(bk); sm[925:Y1,60:245]=True
mask[sm&(sd<9)&(mask!=1)]=0
bgm=np.zeros((1,65)); fgm=np.zeros((1,65))
cv2.grabCut(im,mask,None,bgm,fgm,10,cv2.GC_INIT_WITH_MASK)
m=((mask==1)|(mask==3)).astype(np.uint8)
n,lab,st,_=cv2.connectedComponentsWithStats(m); m=(lab==1+np.argmax(st[1:,4])).astype(np.uint8)
m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)))
cv2.imwrite(D+'m4_gc.png',m*255)
k=lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,)*2)
er=cv2.erode(m,k(5)); di=cv2.dilate(m,k(5))
hair=np.zeros_like(m); cv2.ellipse(hair,(400,560),(220,170),0,0,360,1,-1)
er=np.where(hair==1,cv2.erode(m,k(12)),er); di=np.where(hair==1,cv2.dilate(m,k(14)),di)
tri=np.where(er==1,1.0,np.where(di==1,0.5,0.0)); tri[Y1-4:]=np.where(tri[Y1-4:]>0,1.0,0)
tri[:, :3]=np.where(tri[:, :3]>0,1.0,0)
c=(slice(Y0,Y1),slice(0,X1))
I=im[c][...,::-1].astype(np.float64)/255; T=tri[c]
a=estimate_alpha_cf(I,T); a=np.clip(a,0,1); a[T==1]=1; a[T==0]=0; a=np.where(a<0.05,0,a)
F=estimate_foreground_ml(I,a)
out=np.dstack([np.clip(F*255,0,255).astype(np.uint8)[...,::-1],(a*255).astype(np.uint8)])
# tijolo rosado que sobrou na borda do cabelo e do ombro direito
lab=cv2.cvtColor(out[...,:3],cv2.COLOR_BGR2Lab).astype(np.float32)
brick=np.clip((lab[...,1]-137)/4,0,1)*np.clip((134-lab[...,2])/5,0,1)*np.clip((lab[...,0]-120)/10,0,1)
band=(cv2.erode((out[...,3]>250).astype(np.uint8),k(10))==0).astype(np.float32)
reg=np.zeros_like(band); reg[0:420,430:820]=1
sup=1-brick*band*reg
out[...,3]=(out[...,3]*sup).astype(np.uint8)
cv2.imwrite(D+'m4_f.png',out)
nav=np.zeros_like(out[...,:3]); nav[:]=(90,50,25); al=out[...,3:]/255
cv2.imwrite(D+'m4_prev.jpg',(out[...,:3]*al+nav*(1-al)).astype(np.uint8))
print('ok',out.shape)

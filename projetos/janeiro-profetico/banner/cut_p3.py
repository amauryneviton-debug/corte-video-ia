import numpy as np, cv2
from pymatting import estimate_alpha_cf, estimate_foreground_ml
src='/tmp/claude-0/s/626983868610/scratchpad/jp/dl/07/foto.jpg'
im=cv2.imread(src); H,W=im.shape[:2]
y1=1300; im=im[:y1]; H=y1
mask=np.full((H,W),cv2.GC_PR_BGD,np.uint8)
mask[:, :10]=cv2.GC_BGD; mask[:180,:]=cv2.GC_BGD; mask[:, 880:]=cv2.GC_BGD
# probable fg: body polygon
poly=np.array([[300,240],[560,230],[620,420],[640,600],[880,820],[900,1300],[30,1300],[20,1000],[100,700],[290,620]],np.int32)
cv2.fillPoly(mask,[poly],cv2.GC_PR_FGD)
cv2.ellipse(mask,(420,440),(110,150),0,0,360,cv2.GC_FGD,-1)
cv2.rectangle(mask,(200,700),(700,1300),cv2.GC_FGD,-1)
bg=np.zeros((1,65)); fg=np.zeros((1,65))
cv2.grabCut(im,mask,None,bg,fg,8,cv2.GC_INIT_WITH_MASK)
m=np.where((mask==1)|(mask==3),1,0).astype(np.uint8)
n,lab,st,_=cv2.connectedComponentsWithStats(m); m=(lab==1+np.argmax(st[1:,4])).astype(np.uint8)
m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))
k=np.ones((7,7),np.uint8); tri=np.full((H,W),0.5)
tri[cv2.erode(m,k,iterations=2)==1]=1; tri[cv2.dilate(m,k,iterations=2)==0]=0
sm=cv2.resize(im,(W//2,H//2),interpolation=cv2.INTER_AREA).astype(np.float64)/255
ts=cv2.resize(tri,(W//2,H//2),interpolation=cv2.INTER_NEAREST)
a=estimate_alpha_cf(sm[...,::-1],ts)
a=cv2.resize(a,(W,H),interpolation=cv2.INTER_CUBIC).clip(0,1)
a[tri==1]=1; a[tri==0]=0
F=estimate_foreground_ml(im[...,::-1].astype(np.float64)/255,a)
out=np.dstack([(F[...,::-1]*255).clip(0,255).astype(np.uint8),(a*255).astype(np.uint8)])
cv2.imwrite('p3_cut.png',out)
g=np.full_like(im,(51,22,10)); al=a[...,None]; comp=(out[...,:3]*al+g*(1-al)).astype(np.uint8)
cv2.imwrite('p3_chk.jpg',cv2.resize(np.hstack([im,comp]),(W,H//2)))

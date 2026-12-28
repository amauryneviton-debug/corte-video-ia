import numpy as np, cv2, sys
from pymatting import estimate_alpha_cf, estimate_foreground_ml
import os; D=os.path.join(os.environ.get('JP') or os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'dl','fotos')+'/'
cx,cy,ax,by=[float(t) for t in sys.argv[1:5]]
o=cv2.imread(D+'s1_f.png',cv2.IMREAD_UNCHANGED); src=cv2.imread(D+'s1.jpg')
hsv=cv2.cvtColor(src,cv2.COLOR_BGR2HSV); h=hsv[...,0].astype(int); s=hsv[...,1].astype(int); v=hsv[...,2].astype(int)
H,W=v.shape; Y,X=np.mgrid[0:H,0:W]
a0=o[...,3].astype(np.float32)/255
x0,x1,y0,y1=150,700,200,800
L=((X<281)&(Y>250)&(Y<462))|((X<352)&(Y>259)&(Y<277))|((X<290)&(Y>337)&(Y<364))|((X<272)&(Y>434)&(Y<461))
head=((X-cx)/ax)**2+((Y-cy)/by)**2<1
hairtop=(X>340)&(X<560)&(Y>256)&(Y<300)&(v<190)
wall=(v>130)&(s<75)&(h<40)&~head&~hairtop
fg=(cv2.erode((a0>0.95).astype(np.uint8),np.ones((5,5),np.uint8))==1)|head
dark=(v<75)&~L&(X>=268)&(Y>255)
fg|=dark&(cv2.dilate((a0>0.5).astype(np.uint8),np.ones((41,41),np.uint8))==1)
bg=L|(wall&~fg)
tri=np.full((H,W),0.5); tri[bg]=0; tri[fg]=1
tri[cv2.dilate(fg.astype(np.uint8),np.ones((25,25),np.uint8))==0]=0
I=src[...,::-1].astype(np.float64)/255
a=estimate_alpha_cf(I[y0:y1,x0:x1],tri[y0:y1,x0:x1]); a=np.clip(a,0,1)
A=a0.copy(); A[y0:y1,x0:x1]=a; A[L]=0; A[A<0.05]=0
F=estimate_foreground_ml(I,A)
rgb=o[...,:3].copy(); reg=np.zeros((H,W),bool); reg[y0:y1,x0:x1]=True
Fb=np.clip(F*255,0,255).astype(np.uint8)[...,::-1]; rgb[reg]=Fb[reg]
o[...,:3]=rgb; o[...,3]=(A*255).astype(np.uint8)
n,lab,st,_=cv2.connectedComponentsWithStats((o[...,3]>12).astype(np.uint8)); big=1+np.argmax(st[1:,4]); o[...,3][(lab!=big)&(lab>0)]=0
cv2.imwrite(D+'s1_g.png',o)
from PIL import Image
oo=Image.open(D+'s1.jpg'); m=Image.open(D+'s1_g.png'); g=Image.new('RGB',m.size,(255,0,255)); g.paste(m,(0,0),m); n2=Image.new('RGB',m.size,(10,22,51)); n2.paste(m,(0,0),m)
b=(250,220,650,600); c=Image.new('RGB',(1200,380)); c.paste(oo.crop(b),(0,0)); c.paste(g.crop(b),(400,0)); c.paste(n2.crop(b),(800,0)); c.save(D+'q.jpg')

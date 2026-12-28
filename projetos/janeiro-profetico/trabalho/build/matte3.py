import numpy as np, cv2
from pymatting import estimate_alpha_cf, estimate_foreground_ml
import os; D=os.path.join(os.environ.get('JP') or os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'dl','fotos')+'/'
img=cv2.imread(D+'s3.jpg'); H,W=img.shape[:2]
gc=(cv2.imread(D+'s3.png',cv2.IMREAD_UNCHANGED)[...,3]>128).astype(np.uint8)
P=[(240,40),(300,36),(355,66),(380,95),(385,130),(400,190),(420,260),(470,312),(505,358),(527,420),(542,500),(546,560),(532,612),(500,642),(470,662),(430,690),(430,720),(40,720),(36,600),(38,470),(48,360),(98,293),(190,278),(198,240),(188,190),(192,120),(208,70)]
P=np.array([(x+150,y+150) for x,y in P],np.int32)
poly=np.zeros((H,W),np.uint8); cv2.fillPoly(poly,[P],1)
hsv=cv2.cvtColor(img,cv2.COLOR_BGR2HSV); s=hsv[...,1].astype(int); v=hsv[...,2].astype(int)
inner=cv2.erode(poly,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(31,31)))
m=((poly==1)&((gc==1)|(inner==1))).astype(np.uint8)
gap=np.zeros_like(m); gap[450:880,530:720]=1
m[(gap==1)&(v>140)&(s<45)]=0
m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
n,lab,st,_=cv2.connectedComponentsWithStats(m); m=(lab==1+np.argmax(st[1:,4])).astype(np.uint8)
fg=cv2.erode(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)))
un=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)))&poly | cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(25,25)))*(np.arange(H)[:,None]<450)
tri=np.where(fg==1,1.0,np.where(un>0,0.5,0.0))
I=img[...,::-1].astype(np.float64)/255
a=estimate_alpha_cf(I,tri); a=np.clip(a,0,1); a[tri==1]=1; a[tri==0]=0; a[a<0.06]=0
F=estimate_foreground_ml(I,a)
out=np.dstack([np.clip(F*255,0,255).astype(np.uint8)[...,::-1],(a*255).astype(np.uint8)])
cv2.imwrite(D+'s3_m.png',out)

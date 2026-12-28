import sys, numpy as np, cv2
from pymatting import estimate_alpha_cf, estimate_foreground_ml
import os; D=os.path.join(os.environ.get('JP') or os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'dl','fotos')+'/'
cfg={'s1':dict(ymax=None,er=9,di=16),'s2':dict(ymax=None,er=7,di=12),'s3':dict(ymax=1000,er=9,di=18)}
for k in sys.argv[1:]:
    c=cfg[k]
    img=cv2.imread(D+k+'.jpg'); A=cv2.imread(D+k+'.png',cv2.IMREAD_UNCHANGED)[...,3]
    m=(A>128).astype(np.uint8)
    # keep the largest component, fill holes
    n,lab,st,_=cv2.connectedComponentsWithStats(m); big=1+np.argmax(st[1:,4]); m=(lab==big).astype(np.uint8)
    if k=='s3':
        m=cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(21,21)))
        n,lab,st,_=cv2.connectedComponentsWithStats(m); big=1+np.argmax(st[1:,4]); m=(lab==big).astype(np.uint8)
    fg=cv2.erode(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*c['er']+1,)*2))
    un=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*c['di']+1,)*2))
    tri=np.where(fg==1,1.0,np.where(un==1,0.5,0.0))
    if c['ymax']: tri[c['ymax']:]=np.where(tri[c['ymax']:]>0.6,1.0,0.0)
    I=img[...,::-1].astype(np.float64)/255
    s=0.5 if max(I.shape)>1300 else 1.0
    Is=cv2.resize(I,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); Ts=cv2.resize(tri,None,fx=s,fy=s,interpolation=cv2.INTER_NEAREST)
    a=estimate_alpha_cf(Is,Ts)
    a=cv2.resize(a,(I.shape[1],I.shape[0]),interpolation=cv2.INTER_CUBIC)
    a=np.clip(a,0,1); a[tri==1]=1; a[tri==0]=0
    a=np.where(a<0.06,0,a)
    F=estimate_foreground_ml(I,a)
    out=np.dstack([np.clip(F*255,0,255).astype(np.uint8)[...,::-1],(a*255).astype(np.uint8)])
    cv2.imwrite(D+k+'_m.png',out); print(k,'ok')

import numpy as np, cv2
import os; D=os.path.join(os.environ.get('JP') or os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'dl','fotos')+'/'
def band(a,w):
    b=(a>0.02).astype(np.uint8); inner=cv2.erode(b,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*w+1,)*2))
    return (b==1)&(inner==0)
def defringe(rgb,a,w=4):
    core=(a>0.97).astype(np.uint8); core=cv2.erode(core,np.ones((3,3),np.uint8))
    hole=((core==0)&(cv2.dilate((a>0.02).astype(np.uint8),np.ones((2*w+1,2*w+1),np.uint8))==1)).astype(np.uint8)
    fill=cv2.inpaint(rgb,hole,5,cv2.INPAINT_TELEA)
    # blend: edge pixels take interior colour, slightly mixed with own for detail
    k=np.where(hole[...,None]==1,0.8,0.0)
    return (rgb*(1-k)+fill*k).astype(np.uint8)
def smooth(a,reg,s=4):
    m=(a>0.5).astype(np.float32); sm=cv2.GaussianBlur(m,(0,0),s)
    m2=(sm>0.5).astype(np.float32); m2=cv2.GaussianBlur(m2,(0,0),1.2)
    a=a.copy(); a[reg]=np.minimum(a[reg],m2[reg]) if True else m2[reg]; return a
for k in ['s1','s2','s3']:
    o=cv2.imread(D+k+'_m.png',cv2.IMREAD_UNCHANGED); src=cv2.imread(D+k+'.jpg')
    rgb=o[...,:3].copy(); a=o[...,3].astype(np.float32)/255; H,W=a.shape
    hsv=cv2.cvtColor(src,cv2.COLOR_BGR2HSV); s=hsv[...,1].astype(int); v=hsv[...,2].astype(int)
    Y,X=np.mgrid[0:H,0:W]
    B=band(a,10)
    if k=='s2':
        wh=(v>205)&(s<30)
        kill=(B&wh&(((X<330)&(Y<318))|((X>360)&(Y<345))|(Y>450)))|(wh&(X>140)&(X<210)&(Y>530)&(Y<630))
        a[kill]=0
    if k=='s1':
        hh=hsv[...,0].astype(int); wall=(v>120)&(s<70)&(hh<40)
        kill=(B&wall&(Y<560))|(wall&(X>495)&(X<585)&(Y>380)&(Y<565))|(wall&(X>260)&(X<330)&(Y>290)&(Y<440))|(wall&(X>670)&(X<740)&(Y>930)&(Y<1080))
        a[kill]=0
    if k=='s3':
        reg=((X<300)&(Y>420))|((X>600)&(Y>560))|(Y>800)
        a=smooth(a,reg,5)
    a=cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    a=np.where(a<0.05,0,a)
    n,lab,st,_=cv2.connectedComponentsWithStats((a>0.05).astype(np.uint8))
    for i in range(1,n):
        if st[i,4]<800: a[lab==i]=0
    rgb=defringe(rgb,a)
    cv2.imwrite(D+k+'_f.png',np.dstack([rgb,(a*255).astype(np.uint8)])); print(k)

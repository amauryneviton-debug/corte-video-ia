import sys, json, cv2, numpy as np
from PIL import Image
U='/root/.claude/uploads/2b2cdd4a-d21b-5095-83a7-6661641fbfb7/'
W_css=float(sys.argv[1]); top_css=float(sys.argv[2]); f0=float(sys.argv[3]); f1=float(sys.argv[4]); dsf=3
src=np.asarray(Image.open(U+'c35e1c3a-image.png')).astype(np.float32)
rgb=src[...,:3]; a=src[...,3]
# 1) alpha: interior was 253 (slightly see-through) -> fully opaque; kill 1-2 noise
a=np.clip((a-2)*255.0/(253-2),0,255)
# 2) drop loose specks (keep the main silhouette)
n,lab,st,_=cv2.connectedComponentsWithStats((a>0).astype(np.uint8),connectivity=8)
main=1+np.argmax(st[1:,4])
for i in range(1,n):
    if i!=main and st[i,4]<400: a[lab==i]=0
# 3) premultiplied Lanczos resize to exact device pixels
Wd=int(round(W_css*dsf)); Hd=int(round(src.shape[0]*Wd/src.shape[1]))
pm=rgb*(a[...,None]/255.0)
pm=cv2.resize(pm,(Wd,Hd),interpolation=cv2.INTER_LANCZOS4)
ar=np.clip(cv2.resize(a,(Wd,Hd),interpolation=cv2.INTER_LANCZOS4),0,255)
rgbr=np.where(ar[...,None]>0.5,pm/np.maximum(ar[...,None]/255.0,1e-3),0)
rgbr=np.clip(rgbr,0,255)
# 4) gentle unsharp mask (no halos)
bl=cv2.GaussianBlur(rgbr,(0,0),1.3); rgbr=np.clip(rgbr+0.45*(rgbr-bl),0,255)
# 5) bottom fade (absolute css coords)
s=W_css/src.shape[1]
ys=top_css+np.arange(Hd)/dsf
t=np.clip((ys-f0)/(f1-f0),0,1); t=t*t*(3-2*t)
ar=ar*(1-t)[:,None]
out=np.dstack([rgbr,ar]).astype(np.uint8)
Image.fromarray(out,'RGBA').save('pastor_v3.png')
print(json.dumps({'w_css':W_css,'h_css':Hd/dsf,'scale':s,'head_top_css':top_css+24*s}))

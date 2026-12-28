import sys, cv2, numpy as np
from PIL import Image
U='/root/.claude/uploads/2b2cdd4a-d21b-5095-83a7-6661641fbfb7/'
S=float(sys.argv[1]); sx,sy,cx,cy=[float(v) for v in sys.argv[2:6]]; blur_src=float(sys.argv[6])
dsf=3; W,H=1080*dsf,1350*dsf; D=S*dsf
img=cv2.imread(U+'0b57cdf6-image.jpg').astype(np.float32)
img=cv2.GaussianBlur(img,(0,0),blur_src)              # depth of field, in source pixels
M=np.float32([[D,0,cx*dsf-sx*D],[0,D,cy*dsf-sy*D]])
ph=cv2.warpAffine(img,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
# coverage of the real photo (fade its bottom edge)
yy=np.arange(H)/dsf; xx=np.arange(W)/dsf
photo_bottom=cy+(img.shape[0]-sy)*S
# --- navy duotone keeping a touch of original colour
L=(0.114*ph[...,0]+0.587*ph[...,1]+0.299*ph[...,2])/255.0
stops=np.array([0,.30,.62,1.0]); cols=np.array([[22,10,4],[78,40,16],[170,108,58],[245,222,196]],np.float32) # BGR
duo=np.stack([np.interp(L,stops,cols[:,k]) for k in range(3)],-1)
gray=L[...,None]*255
orig=gray+(ph-gray)*0.45
col=duo*0.78+orig*0.22
col*=0.70
# --- overlays (navy #071226 in BGR)
navy=np.array([38,18,7],np.float32)
def smooth(t): t=np.clip(t,0,1); return t*t*(3-2*t)
top=0.93*(1-smooth((yy-150)/230))                       # header legibility
bot=smooth((yy-(photo_bottom-260))/230)                 # photo -> solid navy
k=np.maximum(top,bot)[:,None,None]
col=col*(1-k)+navy*k
# side vignette
vx=smooth((np.abs(xx-540)-300)/300)[None,:,None]*0.55
col=col*(1-vx)+navy*vx
# soft backlight behind pastor
gx,gy=np.meshgrid(xx,yy)
g=np.exp(-(((gx-540)/330)**2+((gy-450)/300)**2))[...,None]
col=col+g*np.array([120,70,30],np.float32)*0.55
# final dark ramp below everything (text area)
col=np.clip(col,0,255)
# grain against banding
rng=np.random.default_rng(3); col=col+rng.normal(0,2.2,col.shape[:2])[...,None]
cv2.imwrite('bg_v3.png',np.clip(col,0,255).astype(np.uint8))
print('photo_bottom_css',photo_bottom)

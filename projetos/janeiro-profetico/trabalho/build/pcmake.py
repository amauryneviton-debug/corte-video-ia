import sys, numpy as np
from PIL import Image
src,out=sys.argv[1],sys.argv[2]; sides=sys.argv[3] if len(sys.argv)>3 else ''
im=Image.open(src).convert('RGBA'); a=np.array(im)[...,3]
ys,xs=np.where(a>20); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
w=x1-x0; h=min(y1-y0,int(1.3*w))
im=im.crop((x0,y0,x1,y0+h)); H=round(h*640/w); im=im.resize((640,H),Image.LANCZOS)
A=np.array(im).astype(np.float32); yy=np.arange(H)[:,None]/H
navy=np.array([10,22,51],np.float32)
c=np.clip((yy-0.62)/0.38,0,1)*0.9
A[...,:3]=A[...,:3]*(1-c[...,None])+navy*c[...,None]
af=np.clip((1-yy)/0.08,0,1); A[...,3]*=af[:,0][:,None]
xx=np.arange(640)[None,:]
if 'l' in sides: A[...,3]*=np.clip(xx/70,0,1)
if 'r' in sides: A[...,3]*=np.clip((639-xx)/70,0,1)
Image.fromarray(A.clip(0,255).astype(np.uint8)).save(out)

# Mariana Melo: tira a legenda queimada "Levita / Mariana Melo" do trecho escolhido (14,5 s a 21,8 s do video dela)
# uso: cd build && mkdir -p s3m/raw s3m/clean && ffmpeg -ss 14.5 -t 7.3 -i ../dl/13/video_mariana.mov -vf fps=30 s3m/raw/%04d.png && python3 s3m_legenda.py
import numpy as np, cv2, glob, os
fs=sorted(glob.glob('s3m/raw/*.png'))
st=np.stack([cv2.imread(f)[800:930,150:450].astype(np.float32) for f in fs[::3]])
sd=st.std(0).mean(-1); md=np.median(st,0); mx=md.max(-1)
core=((sd<14)&((mx>150)|((md[...,2]>170)&(md[...,1]>60)))).astype(np.uint8)*255   # pixels parados e claros = legenda
st2=np.stack([cv2.imread(f)[800:930,150:450].astype(np.float32) for f in fs[::2]]); sd2=st2.std(0).mean(-1)
g=cv2.dilate(core,np.ones((3,3),np.uint8),iterations=4)
m=cv2.dilate(((g>0)&(sd2<30)).astype(np.uint8)*255,np.ones((3,3),np.uint8),iterations=3)
M=np.zeros((1024,576),np.uint8); M[800:930,150:450]=m
for f in fs: cv2.imwrite('s3m/clean/'+os.path.basename(f),cv2.inpaint(cv2.imread(f),M,9,cv2.INPAINT_NS))

import os, sys, numpy as np, shutil
from PIL import Image, ImageFilter, ImageEnhance
os.chdir(os.environ.get('JP') or os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def kb(src_img, out, N, fx, fy, z1=1.0, z2=1.15):
    shutil.rmtree(out,ignore_errors=True); os.makedirs(out)
    BW,BH=src_img.size
    full_w=min(BW,BH*1080/1920); full_h=full_w*1920/1080
    for i in range(N):
        t=i/(N-1); e=t*t*(3-2*t); z=z1+(z2-z1)*e
        cw,ch=full_w/z,full_h/z
        cx=BW/2+(fx*BW-BW/2)*(0.6+0.4*e); cy=fy*BH+ch*0.08
        l=min(max(cx-cw/2,0),BW-cw); tp=min(max(cy-ch*0.42,0),BH-ch)
        src_img.crop((l,tp,l+cw,tp+ch)).resize((1080,1920),Image.LANCZOS).save(f'{out}/{i+1:04d}.jpg',quality=93)
# Stefani
im=Image.open('dl/07/foto.jpg').convert('RGB'); im=im.resize((im.width*2,im.height*2),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,60,2))
kb(ImageEnhance.Contrast(im).enhance(1.05),'build/p3/b6',150,0.44,0.22,1.0,1.14)
# Isaias
im=Image.open('dl/10/foto.jpg').convert('RGB'); im=im.resize((im.width*2,im.height*2),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,60,2))
kb(ImageEnhance.Contrast(im).enhance(1.04),'build/p6/b6',150,0.40,0.18,1.0,1.12)
# Robson: reuse composite generator with 150 frames
cut=Image.open('dl/08/recorte.png').convert('RGBA'); bg=Image.open('build/igreja_bg.jpg').convert('RGB').resize((1300,2311),Image.LANCZOS)
s=1550/cut.height; sub=cut.resize((round(cut.width*s),round(cut.height*s)),Image.LANCZOS)
out='build/p4/b6'; shutil.rmtree(out,ignore_errors=True); os.makedirs(out)
for i in range(150):
    t=i/149; e=t*t*(3-2*t); bx=int(110-60*e); by=int(195-80*e)
    fr=bg.crop((bx,by,bx+1080,by+1920)).copy(); z=1.0+0.10*e
    ss=sub.resize((round(sub.width*z),round(sub.height*z)),Image.LANCZOS)
    fr.paste(ss,((1080-ss.width)//2+20,1920-ss.height+round(40*z)),ss); fr.save(f'{out}/{i+1:04d}.jpg',quality=93)
# Milmer zoom (face x .5 y .21, zoom 1.4)
out='build/p5/bz6'; shutil.rmtree(out,ignore_errors=True); os.makedirs(out)
W,H=1080,1920; Z=1.4; w,h=W/Z,H/Z
fs=sorted(os.listdir('build/p5/base'))
xs=np.interp(np.arange(len(fs))/30,[0,3,6,8,9,10.1],[.49,.52,.5,.47,.41,.42])
for i,f in enumerate(fs):
    l=min(max(xs[i]*W-w/2,0),W-w); tp=0
    Image.open(f'build/p5/base/{f}').crop((l,tp,l+w,tp+h)).resize((W,H),Image.LANCZOS).save(f'{out}/{i+1:04d}.jpg',quality=95)
print('ok')

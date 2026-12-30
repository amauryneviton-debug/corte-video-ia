# Pr. Robson: quadros do segmento (recorte sobre o fundo da igreja, movimento lento). Mesmo bloco do photos6.py.
import os, shutil
from PIL import Image
os.chdir(os.environ.get('JP',os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
cut=Image.open('dl/08/recorte.png').convert('RGBA'); bg=Image.open('build/igreja_bg.jpg').convert('RGB').resize((1300,2311),Image.LANCZOS)
s=1550/cut.height; sub=cut.resize((round(cut.width*s),round(cut.height*s)),Image.LANCZOS)
out='build/p4/b6'; shutil.rmtree(out,ignore_errors=True); os.makedirs(out)
for i in range(150):
    t=i/149; e=t*t*(3-2*t); bx=int(110-60*e); by=int(195-80*e)
    fr=bg.crop((bx,by,bx+1080,by+1920)).copy(); z=1.0+0.10*e
    ss=sub.resize((round(sub.width*z),round(sub.height*z)),Image.LANCZOS)
    fr.paste(ss,((1080-ss.width)//2+20,1920-ss.height+round(40*z)),ss); fr.save(f'{out}/{i+1:04d}.jpg',quality=93)
print('ok')

# Recorte retrato (cabeça e ombros) de cada convidado, a partir de: topo do cabelo, queixo, centro do rosto
import json
from PIL import Image
J='/tmp/claude-0/s/626983868610/scratchpad/jp/'
F={ # id: (arquivo, topo, queixo, centro_x)
'p0':('/home/user/corte-video-ia/flyer/pastor-tratado.png',37,421,530),
's1':(J+'dl/fotos/s1_f.png',253,547,400),
's2':(J+'dl/fotos/s2_f.png',160,311,350),
's3':(J+'dl/fotos/s3_f.png',212,437,400),
's4':(J+'dl/fotos/s4.png',224,410,420),
'p2':(J+'dl/fotos/p2.png',85,304,593),
'p3':('p3_cut.png',230,640,425),
'p4':(J+'dl/08/recorte.png',0,483,528),
'p5':(J+'dl/fotos/p5.png',10,383,583),
'p6':(J+'dl/10/recorte.png',109,382,527),
'p7':(J+'dl/fotos/p7_e.png',60,498,604),
'p8':(J+'dl/12/recorte.png',67,460,537)}
A=json.load(open('tadj.json')) if __import__('os').path.exists('tadj.json') else {}
for k,(f,t,c,cx) in F.items():
    im=Image.open(f).convert('RGBA'); h=c-t
    a=A.get(k,{}); z=a.get('z',1.0)
    cw=2.7*h*z; ch=cw*1.2
    x0=cx-cw/2+a.get('dx',0)*h; y0=t-0.32*h*z+a.get('dy',0)*h
    box=tuple(int(round(v)) for v in (x0,y0,x0+cw,y0+ch))
    c2=Image.new('RGBA',(box[2]-box[0],box[3]-box[1]),(0,0,0,0)); c2.paste(im.crop(box),(0,0))
    c2=c2.resize((600,720),Image.LANCZOS)
    import numpy as np
    ar=np.array(c2); r=np.clip(np.minimum(np.arange(600),599-np.arange(600))/60,0,1)
    ar[...,3]=(ar[...,3]*r[None,:]).astype(np.uint8); Image.fromarray(ar).save(f'tile_{k}.png')
    print(k,box,'h',h,'res',round(cw))

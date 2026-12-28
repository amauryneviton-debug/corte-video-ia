import sys
import sys, numpy as np
sys.path.insert(0,"/tmp/claude-0/s/626983868610/scratchpad/bn")
from PIL import Image
import bust
ks=sys.argv[1:]
rows=[]
orig=bust.retouch
for k in ks:
    bust.retouch=lambda rgb,al,head: rgb
    bust.make(k,out=f'raw_{k}.png'); bust.retouch=orig
    bust.make(k)
    a=Image.open(f'raw_{k}.png'); b=Image.open(f'bust_{k}.png')
    def face(im):
        bg=Image.new('RGB',im.size,(14,34,90)); bg.paste(im,(0,0),im); return bg.crop((225,40,675,420))
    r=Image.new('RGB',(900,380)); r.paste(face(a),(0,0)); r.paste(face(b),(450,0)); rows.append(r)
g=Image.new('RGB',(900,380*len(rows)))
for i,r in enumerate(rows): g.paste(r,(0,i*380))
g.save('ba.jpg',quality=92)

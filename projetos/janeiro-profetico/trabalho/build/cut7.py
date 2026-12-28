import numpy as np, cv2, sys
import os; D=os.path.join(os.environ.get('JP') or os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'dl','fotos')+'/'
def border_bg(cand):
    n,lab=cv2.connectedComponents(cand.astype(np.uint8),connectivity=4)
    b=set(np.unique(np.concatenate([lab[0],lab[:,0],lab[:,-1]])))-{0}
    return np.isin(lab,list(b))
def finish(name,im,fg,blur=1.4):
    fg=fg.astype(np.uint8)
    n,lab,st,_=cv2.connectedComponentsWithStats(fg); fg=(lab==1+np.argmax(st[1:,4])).astype(np.uint8)
    n,lab=cv2.connectedComponents((1-fg).astype(np.uint8),connectivity=4)
    b=set(np.unique(np.concatenate([lab[0],lab[:,0],lab[:,-1],lab[-1]])))-{0}
    fg=(~np.isin(lab,list(b))).astype(np.float32)
    a=cv2.GaussianBlur(fg,(0,0),blur)
    cv2.imwrite(D+name+'.png',np.dstack([im,(a*255).astype(np.uint8)]))
    nav=np.zeros_like(im); nav[:]=(90,50,25)
    h=500; w=int(im.shape[1]*h/im.shape[0])
    cv2.imwrite(D+name+'_prev.jpg',cv2.resize((im*a[...,None]+nav*(1-a[...,None])).astype(np.uint8),(w,h)))
def thr(name,mode):
    im=cv2.imread(D+name+'.jpg'); hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV)
    if mode=='white': cand=(hsv[...,2]>228)&(hsv[...,1]<30)
    else: cand=im.max(2)<40
    bg=border_bg(cand)
    k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7))
    fg=cv2.morphologyEx((~bg).astype(np.uint8),cv2.MORPH_OPEN,k)
    return im,fg
def gc(name,rect,fgshapes,bgshapes,top=None):
    im=cv2.imread(D+name+'.jpg'); H,W=im.shape[:2]
    mask=np.full((H,W),cv2.GC_BGD,np.uint8)
    x0,y0,x1,y1=rect; mask[y0:y1,x0:x1]=cv2.GC_PR_BGD
    for s in fgshapes: s(mask,cv2.GC_PR_FGD if s.__dict__.get('pr') else cv2.GC_FGD)
    for s in bgshapes: s(mask,cv2.GC_BGD)
    bgm=np.zeros((1,65)); fgm=np.zeros((1,65))
    cv2.grabCut(im,mask,None,bgm,fgm,6,cv2.GC_INIT_WITH_MASK)
    fg=((mask==1)|(mask==3)).astype(np.uint8)
    fg=cv2.morphologyEx(fg,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    return im,fg
which=sys.argv[1:]
if 's2' in which: im,fg=thr('s2','white'); finish('s2',im,fg)
if 'p7' in which: im,fg=thr('p7','white'); finish('p7',im,fg)
if 'p5' in which: im,fg=thr('p5','black'); finish('p5',im,fg)
if 's4' in which:
    im,fg=thr('s4','black'); fg[835:]=0; fg[:40]=0; finish('s4',im,fg)
def E(cx,cy,ax,ay,pr=False):
    f=lambda m,v: cv2.ellipse(m,(cx,cy),(ax,ay),0,0,360,v,-1)
    f.pr=pr; return f
def R(x0,y0,x1,y1,pr=False):
    f=lambda m,v: cv2.rectangle(m,(x0,y0),(x1,y1),v,-1)
    f.pr=pr; return f
if 'p2' in which:
    im,fg=gc('p2',(200,60,1010,1200),[E(600,200,85,120),R(280,320,900,1000,True),R(420,400,700,950),R(270,500,400,900),R(880,450,990,680,True)],[R(0,0,200,1438),R(1000,0,1094,1438),R(0,0,1094,60)])
    fg[1000:]=0; finish('p2',im,fg)
if 's1' in which:
    im,fg=gc('s1',(50,230,900,1280),[E(430,420,110,150),R(140,560,760,1200),R(280,320,560,700,True)],[R(0,0,60,1280),R(890,0,960,1280),R(0,0,960,235),R(570,230,960,470),R(0,230,250,520)])
    finish('s1',im,fg)
if 's3' in which:
    im,fg=gc('s3',(170,300,720,1000),[E(415,380,70,100),R(310,450,500,720),R(200,450,680,980,True)],[R(0,0,170,1600),R(730,0,900,1600),R(0,0,900,290)])
    fg[990:]=0; finish('s3',im,fg)
if 'p5b' in which:
    im=cv2.imread(D+'p5.jpg'); bg=border_bg(im.max(2)<8)
    fg=cv2.morphologyEx((~bg).astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); finish('p5',im,fg)
if 's1b' in which:
    im,fg=gc('s1',(55,240,800,1280),[E(430,420,105,140),R(200,620,700,1270),R(200,520,290,900,True),R(560,560,770,900,True)],
      [R(0,0,960,245),R(0,0,150,700),R(560,0,960,520),R(800,0,960,1280),R(0,0,58,1280)])
    finish('s1',im,fg)
if 's3b' in which:
    im,fg=gc('s3',(185,325,700,1010),[E(420,385,62,85),R(310,460,500,730),R(215,470,680,990,True),R(500,350,630,700,True)],
      [R(0,0,900,328),R(0,0,185,1600),R(705,0,900,1600),R(0,328,335,445)])
    fg[1000:]=0; finish('s3',im,fg)
if 's1c' in which:
    im,fg=gc('s1',(55,240,800,1280),[E(430,420,105,140),R(200,620,700,1270),R(100,540,300,1000,True),R(560,560,770,900,True),R(195,575,300,950)],
      [R(0,0,960,245),R(0,0,90,700),R(560,0,960,520),R(800,0,960,1280),R(0,0,58,1280)])
    finish('s1',im,fg)
if 's3c' in which:
    im,fg=gc('s3',(185,325,700,1010),[E(420,385,62,85),R(310,460,500,730),R(215,470,680,990,True),R(500,350,630,700,True)],
      [R(0,0,900,328),R(0,0,185,1600),R(705,0,900,1600),R(0,328,335,445)])
    fg[1000:]=0
    hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); s=hsv[...,1].astype(int); v=hsv[...,2].astype(int)
    z=np.zeros(fg.shape,bool); z[330:900,530:705]=True; z[700:900,180:330]=True
    bad=z&(((s<60)&(v>110))|((hsv[...,0]>5)&(hsv[...,0]<25)&(s<140)&(v<150)&(v>60)))
    fg[bad]=0
    fg=cv2.morphologyEx(fg,cv2.MORPH_OPEN,np.ones((7,7),np.uint8))
    finish('s3',im,fg)
if 's3d' in which:
    im,fg=gc('s3',(185,160,700,1010),[E(425,300,58,80),R(320,440,500,720),R(215,460,680,990,True),R(480,200,640,700,True)],
      [R(0,0,900,165),R(0,0,185,1600),R(705,0,900,1600),R(0,165,320,420)])
    fg[1000:]=0
    hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); s=hsv[...,1].astype(int); v=hsv[...,2].astype(int)
    z=np.zeros(fg.shape,bool); z[200:900,530:705]=True; z[700:900,180:330]=True; z[160:420,180:360]=True
    bad=z&(((s<60)&(v>110))|((hsv[...,0]>5)&(hsv[...,0]<25)&(s<140)&(v<150)&(v>60)))
    fg[bad]=0
    fg=cv2.morphologyEx(fg,cv2.MORPH_OPEN,np.ones((7,7),np.uint8))
    finish('s3',im,fg)
if 's1d' in which:
    im,fg=gc('s1',(55,205,800,1280),[E(430,420,105,140),E(432,320,150,95,True),R(200,620,700,1270),R(100,540,300,1000,True),R(560,560,770,900,True),R(195,575,300,950)],
      [R(0,0,960,212),R(0,200,295,450),R(0,0,90,700),R(575,0,960,520),R(800,0,960,1280),R(0,0,58,1280)])
    finish('s1',im,fg,1.1)

import json, numpy as np, subprocess, os, shutil
from PIL import Image
J=os.environ.get('JP') or os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(J)
st=json.load(open('stems/starts.json'))
def load(path,ss,d,sr=48000):
    a=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-t',str(d),'-i',path,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(a,np.float32)
# choose singer windows
def pick(cid,w0,w1,L,vo,minstart):
    v=load('stems_dl/vocals.flac',st[cid]+w0,w1-w0,8000)
    e=np.array([np.mean(v[i:i+800]**2) for i in range(0,len(v)-800,800)])  # 0.1s
    best=None
    for s in np.arange(max(minstart,w0),w1-L+1e-6,0.1):
        a=int((s-w0+0.35+vo)*10); b=int((s-w0+L)*10)
        sc=np.mean(e[a:b])
        if best is None or sc>best[0]: best=(sc,round(s,2))
    return best[1]
P={}
P['s1']=dict(src=pick('01',13.8,25.8,7.8,2.28,13.8),w0=13.8,L=7.8)
P['s2']=dict(src=pick('02',35,47,7.3,1.52,35),w0=35,L=7.3)
P['s3']=dict(src=pick('03',3,15,7.3,1.42,7.0),w0=3,L=7.3)
P['p0']=dict(src=14.9,w0=8.3,L=8.4)
P['s4']=dict(src=41.2,w0=36.8,L=9.4)
P['p2']=dict(src=49.9,w0=44.7,L=9.7)
P['p5']=dict(src=5.2,w0=None,L=10.1)
print(P)
json.dump(P,open('build/plan6.json','w'))
# slice zoomed base frames
for k in ['s1','s2','s3','p0','s4','p2']:
    d=f'build/{k}/bz6'; shutil.rmtree(d,ignore_errors=True); os.makedirs(d)
    o=int(round((P[k]['src']-P[k]['w0'])*30)); n=int(round(P[k]['L']*30))
    for i in range(n): os.symlink(os.path.abspath(f'build/{k}/basez/{o+i+1:04d}.jpg'),f'{d}/{i+1:04d}.jpg')

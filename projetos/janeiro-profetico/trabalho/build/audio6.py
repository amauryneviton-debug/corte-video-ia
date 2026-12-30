import json, numpy as np, subprocess, os
os.chdir(os.environ.get('JP') or os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SR=48000
st=json.load(open('stems/starts.json')); P=json.load(open('build/plan6.json'))
def rd(path,ss=0,d=None,af=None):
    c=['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(d)] if d else [])+['-i',path]
    if af: c+=['-af',af]
    c+=['-ac','2','-ar',str(SR),'-f','f32le','-']
    return np.frombuffer(subprocess.run(c,capture_output=True,check=True).stdout,np.float32).reshape(-1,2).copy()
V=("highpass=f=90,afftdn=nf=-28,equalizer=f=250:t=q:w=1.0:g=-3.5,equalizer=f=3200:t=q:w=1.2:g=5,"
   "equalizer=f=6000:t=q:w=1.5:g=2,equalizer=f=11000:t=q:w=1.0:g=2.5,deesser=i=0.45,"
   "acompressor=threshold=-26dB:ratio=4:attack=4:release=100:makeup=5,aecho=0.85:0.4:40:0.07")
def guest(sid,v,i,t0,d,idb):
    out=f'build/{sid}/a6.wav'
    os.makedirs(f'build/{sid}',exist_ok=True)
    if i:
        fc=(f"[0]{V}[v];[1]volume={idb}dB,equalizer=f=2500:t=q:w=1.5:g=-4[i];[v][i]amix=inputs=2:normalize=0,"
            f"loudnorm=I=-14:TP=-1.5:LRA=7[o]")
        cmd=['ffmpeg','-v','error','-y','-ss',str(t0),'-t',str(d),'-i',v,'-ss',str(t0),'-t',str(d),'-i',i,'-filter_complex',fc,'-map','[o]']
    else:
        cmd=['ffmpeg','-v','error','-y','-ss',str(t0),'-t',str(d),'-i',v,'-af',V+",loudnorm=I=-14:TP=-1.5:LRA=7"]
    subprocess.run(cmd+['-ar',str(SR),'-ac','2','-c:a','pcm_s16le',out],check=True)
    return rd(out)
SD,SN='stems_dl/vocals.flac','stems_dl/no_vocals.flac'
LOC='vo/locucao.mp3'
# (id, L, vo(file,ss,ee), guest audio spec)
SEG=[('intro',9.4,(LOC,0.0,8.70),None),
 ('s1',P['s1']['L'],(LOC,8.80,11.02),(SD,SN,st['01']+P['s1']['src'],-16)),
 ('s2',P['s2']['L'],(LOC,11.06,12.54),(SD,SN,st['02']+P['s2']['src'],-16)),
 ('s3',7.3,('vo/mar/t2.mp3',0.0,1.60),('stems13/vocals.flac','stems13/no_vocals.flac',14.5,-16)),  # Mariana Melo (substituiu Nycolle)
 ('p0',8.4,(LOC,14.12,18.00),('stems05/vocals.flac','stems05/no_vocals.flac',14.9,-20)),
 ('s4',9.4,(LOC,18.06,21.15),(SD,SN,st['04']+41.2,-20)),
 ('p2',9.7,(LOC,21.25,22.88),('stems06/vocals.flac','stems06/no_vocals.flac',49.9,-19)),
 ('p3',5.0,('vo/stefani8.mp3',0.0,2.24),None),
 ('p4',5.0,(LOC,24.70,26.50),None),
 ('p5',10.1,('vo/milmer.mp3',0.0,2.48),('dl/09/full.mp4',None,5.2,0)),
 ('p6',5.0,('vo/isaias.mp3',0.0,2.56),None),
 ('p7',10.6,('vo/paulo.mp3',0.0,2.40),('dl/11/full.mp4',None,16.6,0)),
 ('p8',5.0,('vo/rvsilva.mp3',0.0,2.56),None),
 ('outro',14.0,('vo/outro19.mp3',0.0,12.16),None)]
T=sum(s[1] for s in SEG); N=int(T*SR)+SR
vo=np.zeros((N,2),np.float32); gu=np.zeros((N,2),np.float32)
mdb=np.zeros(N); gdb=np.zeros(N)
def ramp(arr,a,b,val):
    arr[int(a*SR):int(b*SR)]=val
t=0; cuts=[]
for sid,L,(vf,ss,ee),g in SEG:
    voa=rd(vf,ss,ee-ss,"loudnorm=I=-15:TP=-1.5:LRA=7,afade=t=in:d=0.015,afade=t=out:st=%f:d=0.06"%(ee-ss-0.06))
    vs=t+(0.25 if sid in('intro','outro') else 0.35); ve=vs+len(voa)/SR
    vo[int(vs*SR):int(vs*SR)+len(voa)]+=voa
    ramp(mdb,t,t+L,-3 if g is None else 0)
    ramp(mdb,vs-0.15,ve+0.1,-8)
    if g:
        ga=guest(sid,g[0],g[1],g[2],L,g[3])[:int(L*SR)]
        n=len(ga); f=np.ones(n); fi=int(0.25*SR); fo=int(0.6*SR); f[:fi]=np.linspace(0,1,fi); f[-fo:]=np.linspace(1,0,fo)
        gu[int(t*SR):int(t*SR)+n]+=ga*f[:,None]
        ramp(gdb,t,ve+0.05,-15)
        ramp(mdb,ve+0.1,t+L-0.6,-27 if sid in ('s1','s2','s3') else -12)
    cuts.append(t); t+=L
cuts=cuts[1:]
# smooth envelopes
def sm(x,s=0.18):
    k=int(s*SR); c=np.cumsum(np.insert(x,0,0)); y=(c[k:]-c[:-k])/k; return np.concatenate([y,np.full(k-1,y[-1])])
mg=10**(sm(mdb)/20); gg=10**(sm(gdb,0.12)/20)
# placeholder music bed: soft pad
tt=np.arange(N)/SR
mus=rd('build/musica_abertura.wav')[:N]
mus=np.pad(mus,((0,N-len(mus)),(0,0)))
fadeo=None
starts={}
t0=0
for sg in SEG: starts[sg[0]]=t0; t0+=sg[1]
tp=starts['p0']
bt=rd('dl/musica/tk.mp4',0,None,'loudnorm=I=-18:TP=-2')
bat=np.zeros((N,2),np.float32); n=min(len(bt),N-int(tp*SR)); bat[int(tp*SR):int(tp*SR)+n]=bt[:n]
xf=np.clip((tt-(tp-0.5))/1.0,0,1)[:,None]
mus=mus*(1-xf)+bat*xf
fadeo=np.clip((T-tt)/2.0,0,1); fadei=np.clip(tt/0.8,0,1)
mix=vo*1.12+gu*gg[:,None]+mus*(mg*fadeo*fadei)[:,None]
wh=rd('build/whoosh.wav')
for c in cuts:
    a=int((c-1.0)*SR); mix[a:a+len(wh)]+=wh[:N-a]*0.9
mix=mix[:int(T*SR)]
mix.astype(np.float32).tofile('build/mix6.raw')
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','build/mix6.raw','-af','loudnorm=I=-13:TP=-1.2:LRA=9,alimiter=limit=0.89','-ar',str(SR),'-c:a','pcm_s16le','build/mix6.wav'],check=True)
json.dump({'T':T,'cuts':cuts,'segs':[(s[0],s[1]) for s in SEG]},open('build/tl6.json','w'))
print(T,cuts)

import json,subprocess
st=json.load(open('build/states.json'))
D=18.6
inputs=['-loop','1','-t',str(D),'-framerate','30','-i','../rosto/s3.png','-i','voz_amostra.wav','-i','boom.mp3','-i','whoosh.mp3','-i','pop.mp3','-i','build/grad.png','-i','build/chip_a.png','-i','build/chip_b.png']
for i in range(len(st)): inputs+=['-i',f'build/cap_{i:03d}.png']
pun=[0.28,1.88,4.05,7.2,10.34,12.43,15.88]
P='+'.join([f"gte(T,{t})*lt(T,{t+0.4})*0.09*(1-(T-{t})/0.4)" for t in pun])
f=[]
f.append(f"[0:v]scale=1620:2880,zoompan=z='1.05+0.03*on/{int(D*30)}+({P.replace('T','(on/30)')})':x='iw/2-(iw/zoom/2)':y='ih*0.40-(ih/zoom/2)':d=1:s=1080x1920:fps=30,eq=contrast=1.06:saturation=1.08[b0]")
f.append("[b0][5:v]overlay=0:0[b1]")
cur='b1'
def ov(n,idx,s,e,y=None):
    global cur
    yexp=y if y else '0'
    f.append(f"[{cur}][{idx}:v]overlay=x=0:y='{yexp}':enable='between(t,{s},{e})'[{n}]"); cur=n
ov('c1',6,7.2,9.9,"-140*max(0,1-(t-7.2)/0.22)")
ov('c2',7,10.34,18.4,"-140*max(0,1-(t-10.34)/0.22)")
for i,s in enumerate(st): ov(f'k{i}',8+i,s['s'],s['e'])
f.append(f"[{cur}]format=yuv420p[v]")
f.append("[1:a]volume=1.0,apad[a0];[2:a]volume=0.45,adelay=200|200[a1];[3:a]volume=0.5,adelay=6950|6950[a2];[3:a]volume=0.5,adelay=10150|10150[a3];[4:a]volume=0.7,adelay=7200|7200[a4];[4:a]volume=0.7,adelay=10340|10340[a5];[a0][a1][a2][a3][a4][a5]amix=inputs=6:normalize=0,alimiter=limit=0.95[a]")
cmd=['ffmpeg','-y','-v','error']+inputs+['-filter_complex',';'.join(f),'-map','[v]','-map','[a]','-t',str(D),'-r','30','-c:v','libx264','-preset','medium','-crf','18','-c:a','aac','-b:a','192k','amostra_dia1_v2.mp4']
r=subprocess.run(cmd,capture_output=True,text=True);print(r.returncode,r.stderr[-1500:])

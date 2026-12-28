const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const [,,html,cfg,basedir,N,outdir]=process.argv;fs.mkdirSync(outdir,{recursive:true});
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+process.cwd()+'/'+html+'#'+encodeURIComponent(cfg));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
for(let i=0;i<+N;i++){const t=i/30;
 await p.evaluate(async([i,t,bd])=>{const im=document.getElementById('bg');if(im){const src=bd+'/'+String(i+1).padStart(4,'0')+'.jpg';
  if(!im.src.endsWith(src)){im.src=src;await im.decode();}}
  document.getAnimations().forEach(a=>{a.pause();a.currentTime=t*1000});
  const g=document.getElementById('gr');if(g)g.style.backgroundPosition=((i*137)%540)+'px '+((i*251)%960)+'px';},[i,t,basedir]);
 await p.screenshot({path:`${outdir}/${String(i+1).padStart(4,'0')}.jpg`,type:'jpeg',quality:93});}
await b.close()})()

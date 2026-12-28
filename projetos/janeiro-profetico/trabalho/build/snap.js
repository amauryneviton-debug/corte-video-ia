const {chromium}=require('playwright');
(async()=>{const [,,html,cfg,bgimg,t,out]=process.argv;
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+process.cwd()+'/'+html+'#'+encodeURIComponent(cfg));await p.evaluate(()=>document.fonts.ready);
await p.evaluate(async(src)=>{const im=document.getElementById('bg');im.src=src;await im.decode();const pc=document.getElementById('pc');if(pc&&pc.src)await pc.decode();},bgimg);
await p.evaluate((t)=>document.getAnimations().forEach(a=>{a.pause();a.currentTime=t*1000}),+t);
await p.screenshot({path:out,type:'jpeg',quality:90});await b.close()})()

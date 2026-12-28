const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:+(process.argv[2]||3)});
await p.goto('file://'+process.cwd()+'/flyer_v3.html');await p.waitForLoadState('networkidle');await p.waitForTimeout(400);
await p.screenshot({path:process.argv[3]||'flyer_v3.png'});await b.close()})()

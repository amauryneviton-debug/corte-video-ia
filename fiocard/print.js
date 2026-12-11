const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1082,height:708},deviceScaleFactor:2});
await p.goto('file://'+process.cwd()+'/print.html');await p.waitForTimeout(500);
const els=await p.$$('.page');
await els[0].screenshot({path:'print_frente_600dpi.png'});await els[1].screenshot({path:'print_verso_600dpi.png'});await b.close()})()

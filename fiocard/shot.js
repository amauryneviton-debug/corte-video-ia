const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1012,height:1276},deviceScaleFactor:1});
await p.goto('file://'+process.cwd()+'/card.html');
await p.locator('#front').screenshot({path:'fiocard_frente_rascunho.png'});
await p.locator('#back').screenshot({path:'fiocard_verso_rascunho.png'});await b.close()})()

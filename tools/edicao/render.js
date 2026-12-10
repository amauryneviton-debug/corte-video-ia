const {chromium}=require('playwright');const fs=require('fs');
(async()=>{
const states=JSON.parse(fs.readFileSync('build/states.json'));
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
const css=`html,body{margin:0;background:transparent}*{font-family:'Inter',sans-serif}
.cap{position:absolute;left:40px;right:40px;top:1180px;text-align:center;font-weight:900;font-size:100px;line-height:1.05;letter-spacing:-2px;color:#fff;text-shadow:0 6px 0 rgba(0,0,0,.55),0 0 28px rgba(0,0,0,.7);-webkit-text-stroke:3px rgba(0,0,0,.65);paint-order:stroke fill}
.cap span{display:inline-block;margin:0 12px}.cap .hi{color:#FFD400;transform:scale(1.1)}`;
for(let i=0;i<states.length;i++){const s=states[i];
const html=`<style>${css}</style><div class=cap>${s.words.map((w,j)=>`<span class="${j==s.hi?'hi':''}">${w}</span>`).join(' ')}</div>`;
await p.setContent(html);await p.screenshot({path:`build/cap_${String(i).padStart(3,'0')}.png`,omitBackground:true});}
const chip=(id,num,txt)=>`<style>*{font-family:'Inter',sans-serif}html,body{margin:0;background:transparent}.c{position:absolute;left:50px;top:150px;display:flex;align-items:center;gap:28px;background:rgba(10,10,10,.82);border:4px solid #FFD400;border-radius:60px;padding:22px 46px 22px 26px;color:#fff;font-weight:900;font-size:62px;letter-spacing:-1px}.n{background:#FFD400;color:#111;border-radius:50%;width:96px;height:96px;display:flex;align-items:center;justify-content:center;font-size:66px}</style><div class=c>${num?`<div class=n>${num}</div>`:''}<div>${txt}</div></div>`;
await p.setContent(chip('a','','3 COISAS QUE TRAVAM'));await p.screenshot({path:'build/chip_a.png',omitBackground:true});
await p.setContent(chip('b','1','VOCÊ FALA DE TUDO'));await p.screenshot({path:'build/chip_b.png',omitBackground:true});
await p.setContent(`<style>html,body{margin:0;background:transparent}.g{position:absolute;left:0;right:0;bottom:0;height:900px;background:linear-gradient(to top,rgba(0,0,0,.65),rgba(0,0,0,0))}</style><div class=g></div>`);await p.screenshot({path:'build/grad.png',omitBackground:true});
await b.close();})();

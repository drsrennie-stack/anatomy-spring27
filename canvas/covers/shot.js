const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:668},deviceScaleFactor:2});
for(const [m,s] of [['osteon','10378'],['neuron','10379']]){await p.goto(`file:///home/user/covers/cover.html?m=${m}&sec=${s}`,{waitUntil:'networkidle'}).catch(()=>{});await p.waitForTimeout(800);
const f=await p.evaluate(()=>document.fonts.check('300 40px "Plus Jakarta Sans"'));console.log(s,'font',f);await p.locator('.c').screenshot({path:`/home/user/covers/BIO004-Sp27-${s}-cover.png`});}
await b.close()})();

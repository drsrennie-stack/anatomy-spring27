const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:668},deviceScaleFactor:2});
const jobs=[['scalpel','','BIOL 099 · Solano','Honors<br>Dissection','Honors-Dissection-Sp27-cover.png']];
for(const [m,s,eb,t,f] of jobs){const q=new URLSearchParams({m,sec:s,eb,t});if(!s)q.set('secLabel','Honors');await p.goto('file:///home/user/covers/cover.html?'+q,{waitUntil:'networkidle'}).catch(()=>{});await p.waitForTimeout(800);await p.locator('.c').screenshot({path:'/home/user/covers/'+f});}
await b.close()})();

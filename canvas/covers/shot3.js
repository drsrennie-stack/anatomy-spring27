const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:668},deviceScaleFactor:2});
const jobs=[{m:'scalpel',sec:'',eb:'BIOL 099 · Solano',t:'Honors<br>Dissection',secLabel:'Honors',f:'Honors-Dissection-Sp27-cover.png'},
{m:'cards',sec:'11049',eb:'BIOL 101 · Solano',t:'Biology<br>Study Skills',f:'BIOL101-Sp27-11049-cover.png'},
{m:'cards',v:'b',sec:'11050',eb:'BIOL 101 · Solano',t:'Biology<br>Study Skills',f:'BIOL101-Sp27-11050-cover.png'}];
for(const j of jobs){const q=new URLSearchParams(j);await p.goto('file:///home/user/covers/cover.html?'+q,{waitUntil:'networkidle'}).catch(()=>{});await p.waitForTimeout(800);await p.locator('.c').screenshot({path:'/home/user/covers/'+j.f});}
await b.close()})();

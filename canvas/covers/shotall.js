const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:668},deviceScaleFactor:2});
const jobs=[{m:'osteon',sec:'10378',f:'BIO004-Sp27-10378-cover.png'},{m:'neuron',sec:'10379',f:'BIO004-Sp27-10379-cover.png'},
{m:'ecg',sec:'10398',eb:'BIO 005 · Solano',t:'Human<br>Physiology',f:'BIO005-Sp27-10398-cover.png'},
{m:'scalpel',sec:'',eb:'BIOL 099 · Solano',t:'Honors<br>Dissection',secLabel:'Honors',f:'Honors-Dissection-Sp27-cover.png'},
{m:'cards',sec:'11049',eb:'BIOL 101 · Solano',t:'Science<br>Study Skills',f:'BIOL101-Sp27-11049-cover.png'},
{m:'cards',v:'b',sec:'11050',eb:'BIOL 101 · Solano',t:'Science<br>Study Skills',f:'BIOL101-Sp27-11050-cover.png'}];
for(const j of jobs){const q=new URLSearchParams(j);await p.goto('file:///home/user/covers/cover.html?'+q,{waitUntil:'networkidle'}).catch(()=>{});await p.waitForTimeout(800);await p.locator('.c').screenshot({path:'/home/user/covers/'+j.f});}
await b.close()})();

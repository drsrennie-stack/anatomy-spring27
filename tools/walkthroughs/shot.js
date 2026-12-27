// Renders each *.svg.html in a figure folder to img/walk/<lesson>/<name>.jpg. Run: node ../shot.js from l01-figures, l02-figures...
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');(async()=>{const dir=process.cwd(),les=path.basename(dir).slice(0,3);const b=await chromium.launch(),p=await b.newPage();
for(const f of fs.readdirSync(dir).filter(f=>f.endsWith('.svg.html'))){await p.goto('file://'+path.join(dir,f));await p.waitForTimeout(150);const s=await p.$('svg'),bx=await s.boundingBox();await p.setViewportSize({width:bx.width,height:bx.height});await p.screenshot({path:path.join(dir,'../../../img/walk',les,f.replace('.svg.html','.jpg')),type:'jpeg',quality:86});}
await b.close()})()

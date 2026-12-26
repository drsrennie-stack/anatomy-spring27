// Renders each *.svg.html to img/walk/l01/<name>.jpg
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');(async()=>{const b=await chromium.launch(),p=await b.newPage();
for(const f of fs.readdirSync(__dirname).filter(f=>f.endsWith('.svg.html'))){await p.goto('file://'+path.join(__dirname,f));await p.waitForTimeout(150);const s=await p.$('svg'),bx=await s.boundingBox();await p.setViewportSize({width:bx.width,height:bx.height});await p.screenshot({path:path.join(__dirname,'../../../img/walk/l01',f.replace('.svg.html','.jpg')),type:'jpeg',quality:86});}
await b.close()})()

// Prints study-guide-unit-1.html to /tmp/sg1.pdf (tagged). Then run tools/print_pdf.finish and packets/pdf_footer_artifacts.mark_footers on it. Run from the repo root.
const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+process.cwd()+'/study-guide-unit-1.html',{waitUntil:'networkidle'});
await p.evaluate(()=>document.querySelectorAll('details').forEach(d=>d.open=true));
await p.evaluate(()=>document.querySelectorAll("td input[type=checkbox]").forEach(i=>{const s=document.createElement("span");s.textContent="\u2610";s.style.fontSize="13px";i.replaceWith(s);}));await p.evaluate(()=>document.querySelectorAll("th .sr, td .sr").forEach(e=>{e.className="";e.style.fontSize="9px";}));await p.evaluate(()=>document.querySelectorAll("th,td").forEach(c=>{if(!c.textContent.trim()&&!c.querySelector("img,svg,input"))c.textContent="Feature";}));await p.emulateMedia({media:"print"});
await p.evaluate(eval(fs.readFileSync(__dirname+'/study_guide_keep.js','utf8')));
await p.pdf({path:'/tmp/sg1.pdf',format:'Letter',printBackground:true,preferCSSPageSize:true,tagged:true,outline:true});await b.close();})();

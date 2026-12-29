// Prints study-guide-unit-1.html to /tmp/sg1.pdf (tagged). Then run tools/print_pdf.finish and packets/pdf_footer_artifacts.mark_footers on it. Run from the repo root.
const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+process.cwd()+'/study-guide-unit-1.html',{waitUntil:'networkidle'});
await p.evaluate(()=>document.querySelectorAll('details').forEach(d=>d.open=true));
await p.evaluate(()=>document.querySelectorAll("td input[type=checkbox]").forEach(i=>{const s=document.createElement("span");s.textContent="\u2610";s.style.fontSize="13px";i.replaceWith(s);}));await p.evaluate(()=>document.querySelectorAll("th .sr, td .sr").forEach(e=>{e.className="";e.style.fontSize="9px";}));await p.evaluate(()=>document.querySelectorAll("th,td").forEach(c=>{if(!c.textContent.trim()&&!c.querySelector("img,svg,input"))c.textContent="Feature";}));await p.emulateMedia({media:"print"});
// Paper copy: real margins (the 3-hole punch needs the inside edge), one checkbox per row, no "tap to open" wording, and the long checklist may run across pages.
await p.addStyleTag({content:"@page{size:letter;margin:.5in .4in .55in .6in}@page:left{margin:.5in .6in .55in .4in}.clist .pbox{display:none!important}.clist td:first-child{width:1.3in}.clist tr>*{vertical-align:top}.part .comp,.part .worked,.part .chunks,.chartwrap,.how{margin-right:1.5pt}.drawstart{break-before:page}.drawstart+* .box,.comps.first2>.comp:nth-child(-n+2) .box{height:2.8in}"});
await p.evaluate(()=>{const d=document.querySelector("#listH + .do");if(d)d.textContent="The exams are written from this list. Check one off only when you can do it from memory.";
  document.querySelectorAll(".clist").forEach(t=>t.classList.add("runs"));
  // the "Draw each competency" heading starts the page its first two drawing boxes are on
  document.querySelectorAll(".comps").forEach(c=>{if(c.children.length<4)return;c.classList.add("first2");let h=c.previousElementSibling;while(h&&h.tagName!=="H3")h=h.previousElementSibling;if(h)h.classList.add("drawstart");});});
// ORDER=1: copy for the print center. The full course list is printed as its own handout, so only Module 1 stays here.
if(process.env.ORDER)await p.evaluate(()=>{document.querySelectorAll("details.ugrp").forEach((d,i)=>{if(i)d.remove();});document.querySelector("#listH").textContent="Module 1 competencies";document.querySelector("#listH + .do").textContent="The exams are written from this list. Check one off only when you can do it from memory. The list for the whole course is a separate handout.";});
await p.evaluate(eval(fs.readFileSync(__dirname+'/study_guide_keep.js','utf8')));
await p.addStyleTag({content:'table.runs,.keep:has(.clist){break-inside:auto!important}'});await p.pdf({path:'/tmp/sg1.pdf',format:'Letter',printBackground:true,preferCSSPageSize:true,tagged:true,outline:true});await b.close();})();

"""Build an image walkthrough page and its note packet from a spec file.

Usage (from the repo root):  python3 tools/walkthroughs/build_walk.py spec_l05
Writes walkthroughs/<file>.html (the walkthrough) and walkthroughs/<file>-packet.html
(the printable note packet). Images are read from the spec's img_dir.
"""
import html
import importlib
import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)

FONTS = ("<link rel=\"preconnect\" href=\"https://fonts.googleapis.com\">\n"
         "<link rel=\"stylesheet\" href=\"https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&family=Outfit:wght@200&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap\">")

# the body font has a slashed zero; these digit faces put a plain round one in front of it
ZERO = ("<style>@font-face{font-family:'Plain Digits';src:url(../fonts/plain-digits-400.ttf) format('truetype');font-weight:100 599;unicode-range:U+30-39;size-adjust:94%;font-display:block}"
        "@font-face{font-family:'Plain Digits';src:url(../fonts/plain-digits-700.ttf) format('truetype');font-weight:600 900;unicode-range:U+30-39;size-adjust:94%;font-display:block}</style>")

HEIGHT_SENDER = """<script>
(function(){var ID='%s';function s(){try{parent.postMessage({type:'resize',id:ID,height:document.documentElement.scrollHeight},'*');}catch(e){}}
window.addEventListener('load',s);window.addEventListener('resize',s);if(window.ResizeObserver)new ResizeObserver(s).observe(document.body);})();
</script>"""


def md(s):
    """Escape, then turn **bold** into <strong>."""
    s = html.escape(s, quote=False)
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)


def ink(folder, fn):
    """The packet uses the true black and white version of a drawing (name-bw.jpg) when there is one."""
    bw = fn.rsplit(".", 1)[0] + "-bw.jpg"
    return bw if os.path.exists(os.path.join(ROOT, folder, bw)) else fn


def notes_line(L):
    return L.get("notes_line", "Know this for lecture. You do not need to identify it in lab.")


def course(L):
    """Short name and footer line. LESSON["course"] = (short, footer) and LESSON["root"] build a lesson for another course."""
    return L.get("course") or ("BIO 004", f'BIO 004 Human Anatomy · Spring 2027 · Competencies {L.get("competencies")} · {L.get("exam")}')


def load(name):
    return importlib.import_module(name)


# --------------------------------------------------------------------------- walkthrough
WALK_CSS = """
:root{color-scheme:light;--ink:#1B1B1D;--ox:#8B3A2E;--oxd:#6F2D23;--gold:#C9A14A;--gray:#4A4A4F;--line:#E5E5E7;--tint:#F4F4F5}
*{box-sizing:border-box;min-width:0}
[hidden]{display:none!important}
html{background:#fff}
body{margin:0;background:#fff;color:var(--ink);font:16px/1.55 'Plain Digits','Atkinson Hyperlegible',system-ui,sans-serif;font-style:normal}
em,i{font-style:normal;font-weight:600}
h1,h2,h3,.eyebrow,.stopname,.num,.mark,.btn,.count,summary,.wk,.tag,.rhythm b,.bn,.m{font-family:'Plus Jakarta Sans',system-ui,sans-serif}
a{color:var(--ox)}
.skip{position:absolute;left:-999px;top:8px}.skip:focus{left:12px;background:var(--ink);color:#fff;padding:10px 14px;z-index:60}
.wrap{max-width:1240px;margin:0 auto;padding:18px max(16px,3vw) 40px}
header{display:flex;flex-wrap:wrap;align-items:flex-end;justify-content:space-between;gap:10px 24px;padding-bottom:14px;border-bottom:1px solid var(--gold)}
.eyebrow{font-size:12px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--ox);margin:0 0 4px}
h1{font-size:clamp(26px,3.4vw,38px);line-height:1.05;font-weight:800;letter-spacing:-.02em;margin:0}
h1 .acc{font-family:'Outfit',system-ui,sans-serif;font-weight:200;color:var(--ox);font-style:normal;letter-spacing:0}
.toggles{display:flex;flex-wrap:wrap;gap:6px 18px;font-size:14px;color:var(--gray)}
.toggles label{display:inline-flex;align-items:center;gap:8px;min-height:44px;cursor:pointer}
.toggles input{width:20px;height:20px;accent-color:var(--ox)}
nav.route{margin:12px 0 14px}
nav.route ol{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:4px 2px}
nav.route button{font:inherit;font-size:14px;font-weight:600;color:var(--gray);background:none;border:0;border-bottom:2px solid transparent;padding:8px 10px;min-height:44px;cursor:pointer}
nav.route button:hover{color:var(--ink)}
nav.route button[aria-current="step"]{color:var(--ox);border-bottom-color:var(--ox)}
nav.route button.done{color:var(--ink)}
nav.route .k{font-weight:800;margin-right:6px}
main{display:grid;grid-template-columns:minmax(0,1.55fr) minmax(300px,1fr);gap:22px;align-items:start}
.imgcol{position:sticky;top:10px}
.side{position:sticky;top:10px;display:flex;flex-direction:column}
.side .card{flex:1 1 auto;overflow-y:auto;padding-right:6px}
@media(max-width:700px){main{grid-template-columns:minmax(0,1fr);gap:12px}.imgcol{top:0;z-index:5;background:#fff;padding-top:4px}.zoombar .tip{display:none}.side{position:static;max-height:none;min-height:0}.side .card{overflow:visible}.controls{position:sticky;bottom:0;background:#fff;padding:8px 0;border-top:1px solid var(--line)}}
.stage{position:relative;aspect-ratio:16/10;background:#fff;border:1px solid var(--line);overflow:hidden}
.view{position:absolute;overflow:hidden}
.stage.zoomed .view{cursor:grab}.stage.dragging .view{cursor:grabbing}
.stage{touch-action:pan-y}.stage.zoomed{touch-action:none}
.over{position:absolute;inset:0;pointer-events:none;transition:opacity .2s ease}
.over svg{position:absolute;inset:0;width:100%;height:100%}
.zoombar{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin-top:8px}
.zoombar button{font:inherit;font-weight:700;font-size:15px;min-width:44px;min-height:44px;padding:6px 14px;background:#fff;color:var(--ox);border:1px solid var(--ox);cursor:pointer}
.zoombar button:hover{background:var(--tint)}.zoombar button:disabled{opacity:.4;cursor:default}
.zoombar .lvl{font-size:14px;color:var(--gray);min-width:3.4em;text-align:center}
.zoombar .tip{font-size:13px;color:var(--gray)}
.frame{position:absolute;transform-origin:0 0;transition:transform .7s ease,opacity .35s ease}
.frame.still{transition:opacity .35s ease}
.frame img{-webkit-user-drag:none;user-select:none}
.frame img{display:block;width:100%;height:100%}
.ring{position:absolute;border-radius:50%;border:3px solid var(--gold);box-shadow:0 0 0 2px #fff,0 0 0 9999px rgba(27,27,29,.38);transform:translate(-50%,-50%);transition:all .45s ease;pointer-events:none}
.band{position:absolute;border:3px solid var(--gold);box-shadow:0 0 0 2px #fff,0 0 0 9999px rgba(27,27,29,.38);transition:all .45s ease;pointer-events:none}
.mark{position:absolute;transform:translate(-50%,-50%);background:var(--ox);color:#fff;font-weight:800;font-size:14px;letter-spacing:-.02em;border-radius:50%;width:32px;height:32px;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 2px #fff}
.stage.small .mark{width:24px;height:24px;font-size:12px}
.card{border-top:1px solid var(--gold);padding-top:12px}
.card .stopname{font-size:12px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--ox);margin:0 0 8px}
.card .head{display:flex;align-items:center;gap:12px;margin:0 0 10px}
.card .num{flex:none;background:var(--ox);color:#fff;font-weight:800;font-size:17px;letter-spacing:-.02em;border-radius:50%;width:42px;height:42px;display:flex;align-items:center;justify-content:center}
.card h2{font-size:clamp(22px,2.4vw,28px);line-height:1.15;font-weight:800;margin:0;letter-spacing:-.01em}
.card .lead{margin:0 0 12px}
.card dl{margin:0;display:grid;grid-template-columns:minmax(0,max-content) minmax(0,1fr);gap:0 14px}
.card dt{font-weight:700;color:var(--ox);padding:9px 0;border-bottom:1px solid var(--line);font-size:15px}
.card dd{margin:0;padding:9px 0;border-bottom:1px solid var(--line);font-size:15.5px}
@media(max-width:700px){nav.route ol{flex-wrap:nowrap;overflow-x:auto}nav.route li{flex:none}}
.card dl.stack{grid-template-columns:minmax(0,1fr)}.card dl.stack dt{border-bottom:0;padding-bottom:0}.card dl.stack dd{padding-top:2px}
@media(max-width:480px){.card dl{grid-template-columns:minmax(0,1fr)}.card dt{border-bottom:0;padding-bottom:0}}
.card ul{margin:0 0 12px;padding-left:20px}.card li{margin:4px 0}
.write{margin:14px 0 0;padding:10px 0 0;border-top:1px solid var(--line);font-weight:600}
.reveal{font:inherit;font-weight:700;font-size:15px;background:#fff;color:var(--ox);border:1px solid var(--ox);padding:10px 14px;min-height:44px;cursor:pointer}
.chk{border:0;margin:0 0 14px;padding:0}
.chk legend{font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;color:var(--ox);padding:0;margin-bottom:4px}
.chk label{display:flex;gap:10px;align-items:flex-start;padding:8px 0;border-bottom:1px solid var(--line);cursor:pointer;font-size:15px;min-height:44px}
.chk input{flex:none;width:20px;height:20px;margin-top:2px;accent-color:var(--ox)}
.fromlec{margin:0 0 12px;padding:0 0 10px;border-bottom:1px solid var(--line);font-size:14.5px;color:var(--gray)}
.ask label{display:block;font-weight:700;color:var(--ox);margin:10px 0 4px;font-size:15px}
.ask textarea{display:block;width:100%;font:inherit;font-size:15.5px;padding:8px 10px;border:1px solid #77777c;background:#fff;color:var(--ink);min-height:44px;resize:vertical}
.ask .reveal{margin-top:12px}
.askmsg{color:var(--ox);font-weight:600;min-height:1.4em;margin:8px 0 0}
.mine{display:block;font-size:14px;color:var(--gray);margin-top:3px}
.mine b{font-weight:600}
.tnote{display:none;margin:14px 0 0;padding:10px 12px;background:var(--tint);font-size:14.5px}
.tnote b{color:var(--ox)}
body.teach .tnote{display:block}
.controls{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-top:12px;flex:none}
.controls .btn{padding:10px 18px}
.btn{font:inherit;font-weight:700;font-size:16px;min-height:48px;padding:10px 22px;border:1px solid var(--ox);cursor:pointer}
.btn.primary{background:var(--ox);color:#fff}.btn.primary:hover{background:var(--oxd)}
.btn.ghost{background:#fff;color:var(--ox)}.btn.ghost:hover{background:var(--tint)}
.btn:disabled{opacity:.4;cursor:default}
.count{font-size:14px;color:var(--gray);text-align:center}
.bar{height:3px;background:var(--line);margin-top:6px}.bar i{display:block;height:100%;background:var(--ox);transition:width .3s ease}
:focus-visible{outline:3px solid var(--gold);outline-offset:2px}
.links{margin-top:28px;padding-top:12px;border-top:1px solid var(--line);display:flex;flex-wrap:wrap;gap:8px 22px;font-size:15px}
.links a{font-weight:700;text-decoration:none;min-height:44px;display:inline-flex;align-items:center}
.links a:hover{text-decoration:underline}
.keys{font-size:13px;color:var(--gray);margin-top:8px}
@media(prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}}
@media print{body>*{display:none!important}body::before{content:"This page does not print. Use your printed note packet.";display:block;font:16px sans-serif;padding:20mm}}
body.calm{line-height:1.85;letter-spacing:.01em;word-spacing:.04em}
body.calm *{transition:none!important;animation:none!important}
body.calm .optional{display:none!important}
.calmsw{display:inline-flex;align-items:center;gap:8px;min-height:44px;cursor:pointer;font-size:14px;color:#4A4A4F}
.calmsw input{width:20px;height:20px;accent-color:#8B3A2E}
"""

WALK_JS = r"""
{
const D=JSON.parse(document.getElementById('walk-data').textContent);
const $=id=>document.getElementById(id);
const stage=$('stage'),frame=$('frame'),img=$('img'),ring=$('ring'),band=$('band'),view=$('view'),over=$('over');
let i=0,revealed=false,curImg=null;
// Students type their own answers before a numbered or lecture-notes box shows its answers. ?instructor shows everything.
const INSTR=new URLSearchParams(location.search).has('instructor'),KEY='bio004-walk:'+D.file+':',MEM={};
const asks=s=>s.kind!=='overview'&&(!!s.n||(s.kind==='notes'&&!!(s.rows||[]).length));
const keyOf=s=>KEY+(s.n||s.name);
const saved=s=>{let v=MEM[keyOf(s)];if(v)return v;try{v=JSON.parse(localStorage.getItem(keyOf(s)));}catch(e){v=null;}return v;};
const save=(s,v)=>{MEM[keyOf(s)]=v;try{localStorage.setItem(keyOf(s),JSON.stringify(v));}catch(e){}};
const firstOpen=()=>INSTR?-1:D.steps.findIndex(s=>asks(s)&&!saved(s));
if(!INSTR){const t=document.getElementById('teach');if(t)t.closest('label').hidden=true;}
const reduce=()=>matchMedia('(prefers-reduced-motion: reduce)').matches||document.body.classList.contains('calm');
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const md=s=>esc(s).replace(/\*\*(.+?)\*\*/g,'<strong>$1</strong>');
const stopIdx=id=>D.stops.findIndex(s=>s.id===id);

// route
$('route').innerHTML=D.stops.map((s,k)=>`<li><button type="button" data-stop="${esc(s.id)}"><span class="k">${k}</span>${esc(s.name)}</button></li>`).join('');
$('route').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const k=D.steps.findIndex(s=>s.stop===b.dataset.stop);if(k>-1)go(k,true);});

function sideFit(){const sd=document.querySelector('.side');if(innerWidth<=700){sd.style.height='';return;}
  const top=sd.getBoundingClientRect().top+scrollY;sd.style.height=Math.max(380,innerHeight-Math.max(10,top-scrollY)-14)+'px';}
addEventListener('scroll',sideFit,{passive:true});addEventListener('resize',sideFit);
// Zoom the student controls: z = times the step's own view, cx/cy = image point (0 to 1) at the center.
let Z={z:1,cx:null,cy:null},V=null;
const clamp=(v,lo,hi)=>Math.min(hi,Math.max(lo,v)),MAXZ=6;
function fit(){ sideFit(); // size the frame to the image, then place the numbers in stage pixels so they never grow
  const s=D.steps[i],im=D.images[s.img],SW=stage.clientWidth,SH=stage.clientHeight,pins=s.pins||[];
  // numbers with a "side" sit in a white strip beside the picture
  const MR=SW<480?12:16,GAP=2*MR+6;stage.classList.toggle('small',SW<480); // smaller numbers on a phone
  const has=d=>pins.some(p=>p.side===d),gx=SW<480?42:62,gy=SW<480?42:54;
  const L=has('left')?gx:0,R=has('right')?gx:0,T=has('top')?gy:0,B=has('bottom')?gy:0,W=SW-L-R,H=SH-T-B;
  Object.assign(view.style,{left:L+'px',top:T+'px',width:W+'px',height:H+'px'});
  const ar=im[1]/im[2];let w=W,h=W/ar;if(h>H){h=H;w=H*ar;}
  frame.style.width=w+'px';frame.style.height=h+'px';
  const base=s.zoom?s.zoom.s:1,sc=base*Z.z;
  const cx=Z.cx??(s.zoom?s.zoom.x/100:.5),cy=Z.cy??(s.zoom?s.zoom.y/100:.5);
  const place=(c,size,box)=>size*sc<=box?(box-size*sc)/2:clamp(box/2-c*size*sc,box-size*sc,0);
  const tx=place(cx,w,W),ty=place(cy,h,H);
  frame.style.transform=`translate(${tx}px,${ty}px) scale(${sc})`;
  V={w,h,W,H,L,T,sc,tx,ty};
  if(s.ring){ring.hidden=false;const r=s.ring.r/100*w*2;Object.assign(ring.style,{left:s.ring.x+'%',top:s.ring.y+'%',width:r+'px',height:r+'px'});}else ring.hidden=true;
  if(s.band){band.hidden=false;Object.assign(band.style,{left:s.band.x+'%',top:s.band.y+'%',width:s.band.w+'%',height:s.band.h+'%'});}else band.hidden=true;
  const px=x=>L+tx+x/100*w*sc,py=y=>T+ty+y/100*h*sc,shown=(x,y)=>x>=L-1&&x<=L+W+1&&y>=T-1&&y<=T+H+1;
  const P=pins.map(p=>({...p,t:(p.tips||[]).map(q=>[px(q.x),py(q.y)])}));
  const x0=L+Math.max(0,tx),x1=L+Math.min(W,tx+w*sc),y0=T+Math.max(0,ty),y1=T+Math.min(H,ty+h*sc);
  for(const d of ['left','right','top','bottom']){ // line up beside the tips, never touching
    const g=P.filter(p=>p.side===d),v=d==='left'||d==='right',max=v?SH:SW,k=v?1:0;if(!g.length)continue;
    g.forEach(p=>p.c=clamp(p.t.reduce((a,q)=>a+q[k],0)/p.t.length,18,max-18));g.sort((a,b)=>a.c-b.c);
    for(let j=1;j<g.length;j++)g[j].c=Math.max(g[j].c,g[j-1].c+GAP);
    let lim=max-18;for(let j=g.length-1;j>=0;j--){g[j].c=Math.min(g[j].c,lim);lim=g[j].c-GAP;}
    g.forEach(p=>{if(v){p.y=p.c;p.x=d==='left'?Math.max(18,x0-gx/2):Math.min(SW-18,x1+gx/2);}else{p.x=p.c;p.y=d==='top'?Math.max(18,y0-gy/2):Math.min(SH-18,y1+gy/2);}});
  }
  P.filter(p=>!p.side).forEach(p=>{let x=px(p.x),y=py(p.y);
    x=clamp(x,L+tx+15,L+tx+w*sc-15);y=clamp(y,T+ty+15,T+ty+h*sc-15);
    if(Z.z===1){const e=MR+4;x=clamp(x,L+e,L+W-e);y=clamp(y,T+e,T+H-e);} // keep the whole circle inside the frame
    p.x=x;p.y=y;p.off=!shown(x,y);});
  // numbers never cover each other: slide a touching pair apart, straight up and down
  const Q=P.filter(p=>!p.off),ND=2*MR+4;
  for(let r=0;r<40;r++){let moved=false;for(let a=0;a<Q.length;a++)for(let b=a+1;b<Q.length;b++){const p=Q[a],q=Q[b],dx=q.x-p.x,dy=q.y-p.y;
    if(Math.hypot(dx,dy)>=ND-.5)continue;const add=(Math.sqrt(Math.max(0,ND*ND-dx*dx))-Math.abs(dy))/2+.2,s=dy<0?-1:1;
    p.y=clamp(p.y-s*add,MR+2,SH-MR-2);q.y=clamp(q.y+s*add,MR+2,SH-MR-2);moved=true;}if(!moved)break;}
  let lines='';
  P.forEach(p=>{if(!p.off)p.t.forEach(q=>{if(!shown(q[0],q[1]))return;const a=Math.atan2(q[1]-p.y,q[0]-p.x),c=Math.cos(a),n=Math.sin(a),e=[q[0]-9*c,q[1]-9*n];
    const dd=`M${p.x+(MR+1)*c} ${p.y+(MR+1)*n}L${e[0]} ${e[1]}`,hd=`M${q[0]} ${q[1]}L${q[0]-13*c+5.5*n} ${q[1]-13*n-5.5*c}L${q[0]-13*c-5.5*n} ${q[1]-13*n+5.5*c}Z`;
    lines+=`<path d="${dd}" stroke="#fff" stroke-width="5.5"/><path d="${hd}" fill="#1B1B1D" stroke="#fff" stroke-width="3.5" paint-order="stroke"/><path d="${dd}" stroke="#1B1B1D" stroke-width="2.4"/>`;});});
  over.innerHTML=`<svg aria-hidden="true">${lines}</svg>`+P.filter(p=>!p.off).map(p=>`<span class="mark" style="left:${p.x}px;top:${p.y}px">${p.n}</span>`).join('');
  stage.classList.toggle('zoomed',Z.z>1);
  $('zin').disabled=Z.z>=MAXZ;$('zout').disabled=$('zfit').disabled=Z.z<=1;$('zlvl').textContent=Math.round(Z.z*100)+'%';
}
function center(){return {x:(V.W/2-V.tx)/(V.w*V.sc),y:(V.H/2-V.ty)/(V.h*V.sc)};}
function zoomTo(z,p,keep){ // p = image point; keep = stage spot that should stay under the pointer
  z=clamp(z,1,MAXZ);frame.classList.toggle('still',!!keep);
  if(z===1){Z={z:1,cx:null,cy:null};fit();return;}
  if(!p){const s=D.steps[i],q=(s.pins||[]).flatMap(m=>m.tips||[]);
    p=Z.z>1?center():s.kind!=='overview'&&q.length?{x:q[0].x/100,y:q[0].y/100}:s.ring?{x:s.ring.x/100,y:s.ring.y/100}:center();}
  const base=V.sc/Z.z;Z.z=z;
  if(keep){Z.cx=p.x+(V.W/2-keep.x)/(V.w*base*z);Z.cy=p.y+(V.H/2-keep.y)/(V.h*base*z);}else{Z.cx=p.x;Z.cy=p.y;}
  fit();const c=center();Z.cx=c.x;Z.cy=c.y;
}
function pan(dx,dy,still){if(Z.z<=1)return;frame.classList.toggle('still',!!still);const c=center();Z.cx=c.x+dx/(V.w*V.sc);Z.cy=c.y+dy/(V.h*V.sc);fit();const d=center();Z.cx=d.x;Z.cy=d.y;}
const spot=e=>{const r=stage.getBoundingClientRect(),x=e.clientX-r.left-stage.clientLeft-V.L,y=e.clientY-r.top-stage.clientTop-V.T;return {x,y,p:{x:(x-V.tx)/(V.w*V.sc),y:(y-V.ty)/(V.h*V.sc)}};};
$('zin').addEventListener('click',()=>zoomTo(Z.z*1.5));
$('zout').addEventListener('click',()=>zoomTo(Z.z/1.5<1.05?1:Z.z/1.5));
$('zfit').addEventListener('click',()=>{zoomTo(1);$('zin').focus();});
stage.addEventListener('wheel',e=>{if(!e.ctrlKey&&!e.metaKey)return;e.preventDefault();const q=spot(e);zoomTo(Z.z*Math.exp(-e.deltaY/200),q.p,q);},{passive:false});
{const pt=new Map();let moved=0,pinch=null;
stage.addEventListener('pointerdown',e=>{if(e.button)return;pt.set(e.pointerId,e);if(pt.size===1){moved=0;pinch=null;}stage.setPointerCapture(e.pointerId);});
stage.addEventListener('pointermove',e=>{const o=pt.get(e.pointerId);if(!o)return;const dx=e.clientX-o.clientX,dy=e.clientY-o.clientY;pt.set(e.pointerId,e);
  if(pt.size===2){const [a,b]=[...pt.values()],d=Math.hypot(a.clientX-b.clientX,a.clientY-b.clientY);moved=99;const q=spot({clientX:(a.clientX+b.clientX)/2,clientY:(a.clientY+b.clientY)/2});if(pinch)zoomTo(Z.z*d/pinch,q.p,q);pinch=d;return;}
  moved+=Math.abs(dx)+Math.abs(dy);if(moved>5&&Z.z>1){stage.classList.add('dragging');pan(-dx,-dy,true);}});
const up=e=>{if(!pt.delete(e.pointerId))return;stage.classList.remove('dragging');pinch=null;
  if(e.type==='pointerup'&&moved<=5&&!pt.size){const q=spot(e);if(q.p.x>=0&&q.p.x<=1&&q.p.y>=0&&q.p.y<=1)zoomTo(Z.z>1?Z.z:2,q.p);}};
stage.addEventListener('pointerup',up);stage.addEventListener('pointercancel',up);}

function card(){
  const s=D.steps[i],st=D.stops[stopIdx(s.stop)],mine=saved(s),ask=!INSTR&&asks(s)&&(!mine||($('practice').checked&&!revealed));
  const nameOf=n=>{const g=D.steps.find(x=>x.n===n&&x.kind!=='overview');return INSTR||(g&&saved(g))?esc(g?g.name:''):'Name it';};
  let h=`<p class="stopname">Stop ${stopIdx(s.stop)} &middot; ${esc(st.name)}</p><div class="head">`;
  if(s.n)h+=`<span class="num" aria-label="Packet box ${s.n}">${s.n}</span>`;
  h+= ask&&s.n?`<h2 id="cardtitle">Box ${s.n}: what is it?</h2>`:`<h2 id="cardtitle">${esc(s.name)}</h2>`;
  h+='</div>';
  if(ask){
    h+=`<form class="ask" id="ask" novalidate><p class="lead">${s.n?`Fill in box ${s.n} in your packet, then type the same answers here.`:'Fill in this box under Lecture notes in your packet, then type the same answers here.'} The answers show after you check.</p>`;
    if(s.n)h+=`<label for="a-name">Name</label><textarea id="a-name" rows="1" autocomplete="off"></textarea>`;
    (s.rows||[]).forEach((r,k)=>{h+=`<label for="a-r${k}">${md(r[0])}</label><textarea id="a-r${k}" rows="1" autocomplete="off"></textarea>`;});
    h+=`<button type="submit" class="reveal">Check my answers</button><p class="askmsg" id="askmsg" role="status"></p></form>`;
  }
  else{
    if(s.n&&mine&&mine.name)h+=`<span class="mine"><b>You wrote:</b> ${esc(mine.name)}</span>`;
    if(s.kind==='notes')h+=`<p class="fromlec">${esc(D.notesLine)}</p>`;
    if(s.lead)h+=`<p class="lead">${md(s.lead)}</p>`;
    if(s.list)h+='<ul>'+s.list.map(x=>`<li>${md(x)}</li>`).join('')+'</ul>';
    if(s.checks)h+=s.checks.map((g,gi)=>`<fieldset class="chk"><legend>${esc(g[0])}</legend>`+g[1].map((c,ci)=>`<label for="c${gi}-${ci}"><input type="checkbox" id="c${gi}-${ci}"><span>${md(c)}</span></label>`).join('')+'</fieldset>').join('')+'<p class="write" id="chkcount" aria-live="polite"></p>';
    if(s.marks)h+='<dl>'+s.marks.filter((m,k,a)=>a.findIndex(x=>x.n===m.n)===k).map(m=>`<dt>${m.n}</dt><dd>${nameOf(m.n)}</dd>`).join('')+'</dl>';
    if(s.rows)h+=(s.rows.some(r=>r[0].length>19)?'<dl class="stack">':'<dl>')+s.rows.map((r,k)=>`<dt>${md(r[0])}</dt><dd>${md(r[1])}${mine&&mine.rows&&mine.rows[k]?`<span class="mine"><b>You wrote:</b> ${esc(mine.rows[k])}</span>`:''}</dd>`).join('')+'</dl>';
    if(s.n)h+=`<p class="write">Compare with what you wrote, and fix packet box ${s.n} if you need to.</p>`;
    if(s.kind==='notes')h+='<p class="write">Compare with what you wrote, and fix your Lecture notes if you need to.</p>';
    if(s.write)h+=`<p class="write">${md(s.write)}</p>`;
  }
  if(s.note)h+=`<p class="tnote"><b>Teaching note.</b> ${md(s.note)}</p>`;
  $('card').innerHTML=h;
  if(s.checks){const all=[...document.querySelectorAll('.chk input')],upd=()=>{const n=all.filter(x=>x.checked).length;$('chkcount').textContent=`${n} of ${all.length} checked.`+(n===all.length?' Nice work.':' Add anything missing in a second color.');};all.forEach(x=>x.addEventListener('change',upd));upd();}
  const f=$('ask');
  if(f){
    f.querySelectorAll('textarea').forEach(t=>t.addEventListener('keydown',e=>{if(e.key==='Enter'&&!e.shiftKey){e.preventDefault();f.requestSubmit();}}));
    f.addEventListener('submit',e=>{e.preventDefault();
      const boxes=[...f.querySelectorAll('textarea')],empty=boxes.find(t=>t.value.replace(/\s/g,'').length<2);
      if(empty){$('askmsg').textContent='Fill in every line first. Your packet box has the same lines.';empty.focus();return;}
      save(s,{name:s.n?$('a-name').value.trim():'',rows:(s.rows||[]).map((r,k)=>$('a-r'+k).value.trim())});
      revealed=true;card();$('cardtitle').focus();});
  }
}

function go(k,focusCard){
  if(k<0||k>=D.steps.length)return;
  const open=firstOpen();
  if(open>-1&&k>open){if(i===open){history.replaceState(null,'','#'+(i+1));$('askmsg')&&($('askmsg').textContent='Type your answers and press Check my answers before you move on.');const t=document.querySelector('#ask textarea');if(t)t.focus();return;}k=open;focusCard=true;}
  const prev=D.steps[i];i=k;revealed=false;Z={z:1,cx:null,cy:null};frame.classList.remove('still');const s=D.steps[i],im=D.images[s.img];
  if(curImg!==s.img){
    const swap=()=>{img.src=D.dir+'/'+im[0];img.alt=im[3];curImg=s.img;frame.classList.add('still');fit();frame.style.opacity=1;over.style.opacity=1;};
    if(curImg&&!reduce()){frame.style.opacity=0;over.style.opacity=0;setTimeout(swap,300);}else swap();
  } else {const was=V&&V.sc;fit();if(!reduce()&&was!==V.sc){over.style.opacity=0;setTimeout(()=>{over.style.opacity=1;},650);}}
  card();
  $('back').disabled=i===0;$('next').textContent=i===D.steps.length-1?'Back to start':'Next';
  $('count').textContent=`Step ${i+1} of ${D.steps.length}`;
  $('barfill').style.width=((i+1)/D.steps.length*100)+'%';
  const cur=stopIdx(s.stop);
  document.querySelectorAll('#route button').forEach((b,k2)=>{if(k2===cur)b.setAttribute('aria-current','step');else b.removeAttribute('aria-current');b.classList.toggle('done',k2<cur);});
  const on=document.querySelector('#route [aria-current]'),ol=$('route');if(on)ol.scrollLeft=on.offsetLeft-ol.offsetLeft-12;
  if(location.hash!=='#'+(i+1))history.replaceState(null,'','#'+(i+1));
  if(focusCard)$('cardtitle').focus();
}

$('next').addEventListener('click',()=>go(i===D.steps.length-1?0:i+1));
$('back').addEventListener('click',()=>go(i-1));
$('practice').addEventListener('change',()=>{revealed=false;card();});
$('teach').addEventListener('change',e=>document.body.classList.toggle('teach',e.target.checked));
document.addEventListener('keydown',e=>{
  if(e.target.matches('input,textarea,select'))return;
  if(e.ctrlKey||e.metaKey||e.altKey)return;
  if(e.key==='+'||e.key==='='){e.preventDefault();zoomTo(Z.z*1.5);return;}
  if(e.key==='-'){e.preventDefault();zoomTo(Z.z/1.5<1.05?1:Z.z/1.5);return;}
  if(e.key==='0'){e.preventDefault();zoomTo(1);return;}
  if(document.activeElement===stage&&Z.z>1&&e.key.startsWith('Arrow')){e.preventDefault();pan({ArrowLeft:-80,ArrowRight:80}[e.key]||0,{ArrowUp:-80,ArrowDown:80}[e.key]||0);return;}
  if(e.key==='ArrowRight'||e.key==='PageDown'){e.preventDefault();go(i+1);}
  else if(e.key==='ArrowLeft'||e.key==='PageUp'){e.preventDefault();go(i-1);}
});
new ResizeObserver(()=>fit()).observe(stage);
addEventListener('hashchange',()=>{const n=parseInt(location.hash.slice(1),10);if(n>0&&n<=D.steps.length&&n-1!==i)go(n-1);});
const h=parseInt(location.hash.slice(1),10);
go(h>0&&h<=D.steps.length?h-1:0);
}
"""


def pins(s):
    """Where a step's number goes. Each of the step's "mark" and "more" entries is one number.

    mark/more: {"x", "y"}            the number sits here (percent of the picture; use white space)
    arrow: {"x", "y"} or a list      draw an arrow from the number to this point (the arrow tip)
    side: "left|right|top|bottom"    put the number in a white strip beside the picture, level with
                                     the arrow tip; no x and y needed. Use this for photos with no margin.
    The step itself can carry arrow and side for its main number; entries in "more" carry their own.
    """
    if not s.get("n"):
        return []
    main = {**s.get("mark", {}), **{k: s[k] for k in ("arrow", "side") if k in s}}
    out = []
    for m in [main] + s.get("more", []):
        a = m.get("arrow", [])
        p = {"n": s["n"], "tips": a if isinstance(a, list) else [a]}
        if m.get("side"):
            assert p["tips"], f'box {s["n"]}: side needs an arrow'
            p["side"] = m["side"]
        else:
            p["x"], p["y"] = m["x"], m["y"]
        out.append(p)
    return out


def with_overviews(steps):
    """Before each run of 2+ numbered steps on the same image, add one step that shows them all."""
    out, k = [], 0
    while k < len(steps):
        s = steps[k]
        if s.get("n"):
            j = k
            while j < len(steps) and steps[j].get("n") and steps[j]["img"] == s["img"] and steps[j]["stop"] == s["stop"]:
                j += 1
            group = steps[k:j]
            if len(group) >= 2:
                out.append({"stop": s["stop"], "kind": "overview", "img": s["img"],
                            "name": "On this image", "marks": [{"n": g["n"], "name": g["name"]} for g in group], "pins": [p for g in group for p in pins(g)],
                            "lead": "Here is everything we will name on this image. Find each number in your packet, then we take them one at a time."})
            out.extend({**g, "pins": pins(g)} for g in group)
            k = j
        else:
            out.append(s)
            k += 1
    return out


def on_screen(sp):
    """The screen can use close-ups with fewer numbers than the packet picture (WALK_IMAGES, WALK_MARKS)."""
    marks = getattr(sp, "WALK_MARKS", {})
    steps = []
    for s in sp.STEPS:
        m = marks.get(s.get("n"))
        if m:
            own = "x" in m or "arrow" in m
            drop = ("zoom", "ring", "band", "more", "mark", "arrow", "side") if own else ()
            s = {**{k: v for k, v in s.items() if k not in drop}, "img": m["img"]}
            if "x" in m:
                s["mark"] = {"x": m["x"], "y": m["y"]}
            if own:
                s.update({k: m[k] for k in ("arrow", "side", "more", "zoom") if k in m})
        steps.append(s)
    return {**sp.IMAGES, **getattr(sp, "WALK_IMAGES", {})}, steps


def build_walk(sp):
    L = sp.LESSON
    images, steps = on_screen(sp)
    data = {"file": L["file"], "dir": "../" + L["img_dir"], "images": images, "notesLine": notes_line(L), "stops": sp.STOPS, "steps": with_overviews(steps)}
    title = f'{L["title"]} {L["accent"]}'
    packet = L["file"] + "-packet.html"
    links = [
        (packet, "Note packet (print this)"),
        *([(os.path.basename(L["day_page"]), "This class day")] if L.get("day_page") else []),
        *([] if L.get("course") else [("../learning-guide.html", "Learning Guide"), ("../course-map.html", "Course map")]),
    ]
    out = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} · Image walkthrough · {course(L)[0]}</title>
<meta name="claude:search" content="An image walkthrough for a college class. Students step through model and microscope images one structure at a time, with a spotlight on each structure, short facts, and a numbered box to fill in a printed note packet. White page with dark red accents and thin gold lines.">
{FONTS}
{ZERO}
<style>{WALK_CSS}</style>
</head>
<body>
<a class="skip" href="#card">Skip to the current step</a>
<div class="wrap">
<header>
  <div>
    <p class="eyebrow">{html.escape(L["eyebrow"])}</p>
    <h1>{html.escape(L["title"])} <span class="acc">{html.escape(L["accent"])}</span></h1>
  </div>
  <div class="toggles">
    <label class="calmsw" for="calm"><input type="checkbox" id="calm"> Calm mode</label>
    <label for="practice"><input type="checkbox" id="practice"> Practice: ask me again</label>
    <label for="teach"><input type="checkbox" id="teach"> Teaching notes</label>
  </div>
</header>
<nav class="route" aria-label="Walkthrough route"><ol id="route"></ol></nav>
<main>
  <div class="imgcol">
    <div class="stage" id="stage" tabindex="0" role="group" aria-label="Picture. Press plus or minus to zoom. When zoomed in, use the arrow keys to move around.">
      <div class="view" id="view"><div class="frame" id="frame"><img id="img" alt="" draggable="false">
        <div class="band" id="band" hidden></div><div class="ring" id="ring" hidden></div>
      </div></div>
      <div class="over" id="over" aria-hidden="true"></div>
    </div>
    <div class="zoombar" role="group" aria-label="Zoom the picture">
      <button type="button" id="zout" aria-label="Zoom out">&minus;</button><span class="lvl" id="zlvl" role="status">100%</span><button type="button" id="zin" aria-label="Zoom in">+</button><button type="button" id="zfit">Whole picture</button>
      <span class="tip optional">Click the picture to zoom in there. Drag to move it.</span>
    </div>
  </div>
  <div class="side">
  <section class="card" id="card" aria-live="polite" tabindex="-1"></section>
  <div class="controls">
    <button type="button" class="btn ghost" id="back">Back</button>
    <div style="flex:1;max-width:320px"><div class="count" id="count"></div><div class="bar" aria-hidden="true"><i id="barfill"></i></div></div>
    <button type="button" class="btn primary" id="next">Next</button>
  </div>
  </div>
</main>
<footer class="keys optional"><p style="margin:0">Keyboard: right and left arrow keys move through the steps. Plus and minus zoom the picture, and 0 shows all of it.</p></footer>
<nav class="links optional" aria-label="Related pages">{''.join(f'<a href="{h}" target="_top">{html.escape(t)}</a>' for h, t in links)}</nav>
</div>
<script type="application/json" id="walk-data">{json.dumps(data, ensure_ascii=False)}</script>
<script>{WALK_JS}</script>
<script>
{{const k='bio004-calm',c=document.getElementById('calm');let on=false;try{{on=localStorage.getItem(k)==='1';}}catch(e){{}}
const set=v=>{{document.body.classList.toggle('calm',v);c.checked=v;try{{localStorage.setItem(k,v?'1':'0');}}catch(e){{}}}};set(on);c.addEventListener('change',()=>set(c.checked));}}
</script>
{HEIGHT_SENDER % L["file"]}
</body>
</html>
"""
    path = os.path.join(L.get("root", ROOT), "walkthroughs", L["file"] + ".html")
    open(path, "w").write(out)
    return path


# --------------------------------------------------------------------------- packet
PACKET_CSS = """
:root{color-scheme:light}
*{box-sizing:border-box}
body{margin:0;background:#fff;color:#111;font:14px/1.45 'Plain Digits','Atkinson Hyperlegible',system-ui,sans-serif}
em,i{font-style:normal;font-weight:600}
.page{max-width:820px;margin:0 auto;padding:28px 24px}
.top{display:flex;justify-content:space-between;align-items:flex-end;gap:16px;border-bottom:1px solid #111;padding-bottom:8px;margin-bottom:14px}
.eyebrow{font-size:11px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;margin:0 0 2px;color:#333}
h1{font-size:26px;line-height:1.1;margin:0;font-weight:800}
.name{font-size:13px;white-space:nowrap}
.how{margin:0 0 16px;font-size:13.5px}
.how ol{margin:6px 0 0;padding-left:20px}
section{break-inside:auto;margin:0 0 22px}
h2{font-size:17px;margin:0 0 8px;font-weight:800;border-bottom:1px solid #999;padding-bottom:4px}
figure{margin:0 0 10px;position:relative}
figure{text-align:center}
figure .fr{position:relative;display:inline-block;max-width:100%}
figure.big img{max-height:560px}
.shots{display:flex;flex-wrap:wrap;justify-content:center;gap:10px 14px}.shots figure{margin:0}.shots figure img{max-height:235px;max-width:340px}
figure img{display:block;max-width:100%;max-height:290px;width:auto;filter:grayscale(1) contrast(.95) brightness(1.08)}
figure svg.arr{display:block;max-width:100%;height:auto}figure svg.arr image{filter:grayscale(1) contrast(.95) brightness(1.08)}figure svg.arr text{font-weight:800;font-size:11.5px;letter-spacing:-.03em}
figure .m{position:absolute;transform:translate(-50%,-50%);background:#fff;border:1.5px solid #111;font-weight:800;font-size:11.5px;letter-spacing:-.03em;border-radius:50%;width:25px;height:25px;display:flex;align-items:center;justify-content:center}
figure.big .m{width:21px;height:21px;font-size:10px;border-width:1.2px}
.boxes{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.box{border:1px solid #777;padding:6px 8px 4px;break-inside:avoid}
.box .bh{display:flex;gap:8px;align-items:center;font-weight:800}
.box .bn{flex:none;border:1.5px solid #111;border-radius:50%;width:26px;height:26px;display:inline-flex;align-items:center;justify-content:center;font-size:11.5px;letter-spacing:-.03em}
.line{display:flex;gap:6px;align-items:flex-end;font-size:12.5px;margin-top:7px}
.line b{white-space:nowrap;font-weight:400}
.line span{flex:1;border-bottom:1px solid #999;height:15px}
.line.tall span{height:30px}
.notes{border:1px solid #777;padding:6px 8px;min-height:58px;margin-top:8px;break-inside:avoid}
.notes b{font-size:12.5px}
.boxes.c3{grid-template-columns:1fr 1fr 1fr}.boxes+.keep,.boxes+figure{margin-top:14px}.box.wide{grid-column:1/-1}.box.wide .ls{display:grid;grid-template-columns:1fr 1fr;column-gap:22px}
.keep{break-inside:avoid}h2+.how{break-after:avoid}.unit{break-inside:avoid}.unit.long{break-inside:auto}.unit>.boxes+.boxes,.keep>.boxes+.boxes{margin-top:8px}.unit+.unit{margin-top:14px}
h2{break-after:avoid}
h2.part{font-size:21px;border-bottom:1.5px solid #111;margin:26px 0 6px;break-before:page}h2.part.first{break-before:auto;margin-top:0}
.next{border-left:0;font-size:13px;margin:10px 0 0;break-inside:avoid;break-before:avoid}
.qs{margin:0;padding-left:22px;font-size:13px}.qs li{break-inside:avoid;margin:0 0 9px}.qs .wl{border-bottom:1px solid #999;height:21px}
h3.lec{font-size:15px;margin-top:18px}.keep.lec{margin:0 0 10px}.box.wide .line.full{grid-column:1/-1}.lec .line{margin-top:10px}
h3{font-size:14px;margin:14px 0 6px;break-after:avoid}
.draw{border:1px solid #777;padding:6px 8px;min-height:265px;margin-top:8px;break-inside:avoid}
.toolbar{max-width:820px;margin:16px auto 0;padding:0 24px;display:flex;gap:10px;flex-wrap:wrap}
.toolbar button,.toolbar a{font:inherit;font-weight:700;font-size:15px;min-height:44px;padding:10px 16px;border:1px solid #8B3A2E;background:#8B3A2E;color:#fff;cursor:pointer;text-decoration:none;display:inline-flex;align-items:center}
.toolbar a{background:#fff;color:#8B3A2E}
:focus-visible{outline:3px solid #C9A14A;outline-offset:2px}
@media screen and (max-width:600px){.line b{white-space:normal}.boxes,.boxes.c3,.box.wide .ls{grid-template-columns:1fr}}
@media print{.toolbar{display:none}.page{padding:0 1px;max-width:none}section{break-before:auto}@page{margin:12mm}}
"""


SVG_R = 12.5


def arrow_figure(src, w, h, alt, ps, big, fig_h=290):
    """A packet picture whose numbers sit off the tissue, with arrows. Sizes are printed pixels."""
    side = {d: 34 if any(p.get("side") == d for p in ps) else 0 for d in ("left", "right", "top", "bottom")}
    k = min((560 if big else fig_h) / h, (760 - side["left"] - side["right"]) / w)
    W, H = w * k, h * k
    TW, TH = W + side["left"] + side["right"], H + side["top"] + side["bottom"]
    X, Y = (lambda x: side["left"] + x / 100 * W), (lambda y: side["top"] + y / 100 * H)
    ps = [{**p, "t": [(X(q["x"]), Y(q["y"])) for q in p["tips"]]} for p in ps]
    for d in side:
        g, v = [p for p in ps if p.get("side") == d], d in ("left", "right")
        top = (TH if v else TW) - SVG_R - 1
        for p in g:
            p["c"] = min(top, max(SVG_R + 1, sum(q[v] for q in p["t"]) / len(p["t"])))
        g.sort(key=lambda p: p["c"])
        for a, b in zip(g, g[1:]):
            b["c"] = max(b["c"], a["c"] + 28)
        for p in reversed(g):
            p["c"] = min(p["c"], top)
            top = p["c"] - 28
            p["at"] = {"left": (14, p["c"]), "right": (TW - 14, p["c"]), "top": (p["c"], 14), "bottom": (p["c"], TH - 14)}[d]
    out = f'<image href="{src}" x="{side["left"]}" y="{side["top"]}" width="{W:.1f}" height="{H:.1f}"/>'
    for p in ps:
        x, y = p.get("at") or (min(TW - SVG_R - 1, max(SVG_R + 1, X(p["x"]))), min(TH - SVG_R - 1, max(SVG_R + 1, Y(p["y"]))))
        for tx, ty in p["t"]:
            a = math.atan2(ty - y, tx - x)
            c, n = math.cos(a), math.sin(a)
            line = f'M{x:.1f} {y:.1f}L{tx - 7 * c:.1f} {ty - 7 * n:.1f}'
            head = f'M{tx:.1f} {ty:.1f}L{tx - 10 * c + 4.5 * n:.1f} {ty - 10 * n - 4.5 * c:.1f}L{tx - 10 * c - 4.5 * n:.1f} {ty - 10 * n + 4.5 * c:.1f}Z'
            out += (f'<path d="{line}" stroke="#fff" stroke-width="4.5"/><path d="{head}" stroke="#fff" stroke-width="3" fill="#111"/>'
                    f'<path d="{line}" stroke="#111" stroke-width="1.7"/><path d="{head}" fill="#111"/>')
        out += (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{SVG_R}" fill="#fff" stroke="#111" stroke-width="1.5"/>'
                f'<text x="{x:.1f}" y="{y + 4:.1f}" text-anchor="middle">{p["n"]}</text>')
    return (f'<svg class="arr" role="img" aria-label="{html.escape(alt)}" viewBox="0 0 {TW:.1f} {TH:.1f}" '
            f'width="{TW:.0f}" height="{TH:.0f}">{out}</svg>')


def lecture_notes(sp, stop, used):
    """Lecture-only material for a stop (steps with kind "notes"): not identified in lab, still written down."""
    notes = [s for s in sp.STEPS if s["stop"] == stop["id"] and s.get("kind") == "notes"]
    if not notes:
        return ""
    # a stop with no numbered boxes still needs its own heading
    numbered = any(s.get("n") for s in sp.STEPS if s["stop"] == stop["id"])
    head = ('<h3 class="lec">Lecture notes</h3>' if numbered else f'<h2>Stop {sp.STOPS.index(stop)} · {html.escape(stop["name"])}</h2>')
    head += '<p class="how">' + html.escape(notes_line(sp.LESSON)) + "</p>"
    out = ""
    for s in notes:
        fig = ""
        if s["img"] not in used:
            used.add(s["img"])
            fn, w, h, alt = sp.IMAGES[s["img"]]
            size = f' style="max-height:{s["fig_h"]}px"' if s.get("fig_h") else ""  # a map to write on prints bigger
            fig = f'<figure><div class="fr"><img src="../{sp.LESSON["img_dir"]}/{ink(sp.LESSON["img_dir"], fn)}" alt="{html.escape(alt)}"{size}></div></figure>'
        # long answers get the full width of the box
        lines = "".join(f'<div class="line{" full" if len(r[0] + r[1]) > 62 else ""}"><b>{html.escape(r[0])}</b><span></span></div>' for r in s.get("rows", []))
        out += f'<div class="keep lec">{head if not out else ""}{fig}<div class="box wide"><div class="bh"><span>{html.escape(s["name"])}</span></div><div class="ls">{lines}</div></div></div>'
    return out


def pdf_link(L):
    """Link to the tagged PDF (made by tools/print_pdf.py) once it exists."""
    name = L["file"] + "-packet.pdf"
    there = os.path.exists(os.path.join(L.get("root", ROOT), "walkthroughs", name))
    return f'<a href="{name}" target="_blank" rel="noopener">Packet as a PDF</a>' if there else ""


def build_packet(sp):
    L = sp.LESSON
    fig_h = L.get("fig_h", 290)  # printed height of a picture; smaller pictures save paper in a long packet
    fig_css = f"figure img{{max-height:{fig_h}px}}" if fig_h != 290 else ""
    # which lines a box gets: the row labels of the step (answers are never printed)
    secs = []
    for stop in sp.STOPS:
        steps = [s for s in sp.STEPS if s["stop"] == stop["id"] and s.get("n")]
        if not steps and not any(s.get("kind") == "notes" for s in sp.STEPS if s["stop"] == stop["id"]):
            continue
        if stop.get("part"):
            secs.append(f'<h2 class="part{" first" if not secs else ""}">{html.escape(stop["part"])}</h2><p class="how">{md(stop.get("part_note", ""))}</p>')
        figs = []
        images = sp.IMAGES
        if stop.get("closeups"):  # print the on-screen close-ups: several pictures with a few numbers each
            images, screen = on_screen(sp)
            nums = {s["n"] for s in steps}
            steps = [s for s in screen if s.get("n") in nums]
        fh = stop.get("fig_h", fig_h)  # a stop can print its pictures at its own height
        fst = f' style="max-height:{fh}px"' if fh != fig_h else ""
        for img_key in dict.fromkeys(s["img"] for s in steps):
            fn, w, h, alt = images[img_key]
            ps = [p for s in steps if s["img"] == img_key for p in pins(s)]
            big = sum(s["img"] == img_key for s in steps) > 10
            ph = next((s["fig_h"] for s in steps if s["img"] == img_key and s.get("fig_h")), fh)  # or one picture at its own height
            if any(p["tips"] for p in ps):
                pic = arrow_figure(f'../{L["img_dir"]}/{ink(L["img_dir"], fn)}', w, h, alt, ps, big, ph)
            else:
                marks = "".join(f'<span class="m" style="left:{min(97, max(3, p["x"]))}%;top:{min(96, max(4, p["y"]))}%">{p["n"]}</span>' for p in ps)
                pic = f'<img src="../{L["img_dir"]}/{ink(L["img_dir"], fn)}" alt="{html.escape(alt)}"{fst}>{marks}'
            figs.append(f'<figure{" class=\"big\"" if big else ""}><div class="fr">{pic}</div></figure>')
        boxes = {}
        for s in steps:
            lines = "".join(
                f'<div class="line{" tall" if len(r[1]) > 70 else ""}"><b>{html.escape(r[0])}</b><span></span></div>'
                for r in s.get("rows", []))
            # "given" boxes print their title (a set of facts, not a structure to name)
            head = (f'<span>{html.escape(s["name"])}</span></div>' if s.get("given")
                    else '<span>Name:</span></div><div class="line"><b>&nbsp;</b><span></span></div>')
            boxes.setdefault(s["img"], []).append(f'<div class="box{" wide" if s.get("wide") else ""}"><div class="bh"><span class="bn">{s["n"]}</span>{head}<div class="ls">{lines}</div></div>')
        if stop.get("closeups"):
            figs = [f'<div class="shots">{"".join(figs)}</div>']
            boxes = {"all": [b for _, b in sorted((s["n"], b) for img in boxes for s, b in zip([s for s in steps if s["img"] == img], boxes[img]))]}
        # each picture stays on the same page as its own boxes (her rule: no title or picture left behind)
        cls = "boxes c3" if stop.get("cols") == 3 else "boxes"
        h2 = f'<h2>Stop {sp.STOPS.index(stop)} · {html.escape(stop["name"])}</h2>'
        body, col = "", 3 if stop.get("cols") == 3 else 2
        for k, b in enumerate(boxes.values()):
            # a group taller than a page may break, but the picture always keeps its first row of boxes
            tall = 330 + sum(58 + max(22 * x.count('class="line') + 15 * x.count('class="line tall') for x in b[i:i + col]) for i in range(0, len(b), col)) > 960
            first = 1 if 'class="box wide' in b[0] else col
            grid = lambda x: f'<div class="{cls}">{"".join(x)}</div>' if x else ""
            pic = f'{h2 if k == 0 else ""}{figs[k]}'
            body += (f'<div class="unit long"><div class="keep">{pic}{grid(b[:first])}</div>{grid(b[first:])}</div>' if tall
                     else f'<div class="unit"><div class="keep">{pic}</div>{grid(b)}</div>')
        body += lecture_notes(sp, stop, set(boxes) | {s["img"] for s in steps})
        nxt = f'<p class="next"><b>Draw it next:</b> {md(stop["dump"])}</p>' if stop.get("dump") else ""
        secs.append(f'<section>{body}'
                    f'<div class="notes"><b>My notes</b></div>{nxt}</section>')
    end = next(s for s in sp.STEPS if s.get("kind") == "outro")
    draws = "".join(f'<div class="draw"><b>{html.escape(x.split(":")[0])}</b><div style="font-size:12.5px">{md(x.split(":",1)[1].strip()[:1].upper() + x.split(":",1)[1].strip()[1:])}</div></div>' for x in end["list"]) if not end.get("dumps") else ""
    for title, qs in getattr(sp, "QUESTIONS", []):
        if title == getattr(sp, "QUESTIONS")[0][0]:
            secs.append('<h2>Use it</h2><p class="how">Answer these with your packet closed. Then open it and correct yourself in a second color.</p>')
        secs.append(f'<h3>{html.escape(title)}</h3><ol class="qs">' + "".join(f'<li>{md(q)}' + '<div class="wl"></div>' * k + '</li>' for q, k in qs) + '</ol>')
    chk = next((s for s in sp.STEPS if s.get("kind") == "check"), None)
    chk_html = ""
    if chk:
        chk_html = "".join(f'<div class="box"><b>{html.escape(g[0])}</b>' + "".join(f'<div class="line" style="align-items:flex-start"><b style="font-size:15px">&#9744;</b><div style="font-size:12.5px">{md(c)}</div></div>' for c in g[1]) + '</div>' for g in chk["checks"])
        chk_html = f'<div class="keep"><h2 style="margin-top:14px">{html.escape(chk["name"])}</h2><p class="how">{md(chk["lead"])}</p><div class="boxes">{chk_html}</div></div>'
    secs.append(f'<section><h2>{html.escape(end["name"])}</h2><p class="how">{md(end["lead"])}</p>{draws}{chk_html}</section>')
    title = f'{L["title"]} {L["accent"]}'
    out = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} · Walkthrough note packet · {course(L)[0]}</title>
<meta name="claude:search" content="A printable note packet for an image walkthrough. Grayscale model and slide images with numbered markers, and a box for each numbered structure with leading words to fill in while watching the lecture video. Ends with two draw-from-memory boxes.">
{FONTS}
{ZERO}
<style>{PACKET_CSS}{fig_css}</style>
</head>
<body>
<nav class="toolbar" aria-label="Packet tools"><button type="button" id="print">Print this packet</button>{pdf_link(L)}<a href="{L["file"]}.html" target="_top">Open the walkthrough</a></nav>
<main class="page">
<div class="top"><div><p class="eyebrow">{html.escape(L["eyebrow"].replace("Walkthrough", "Walkthrough note packet"))}</p><h1>{html.escape(title)}</h1></div><div class="name">Name ____________________</div></div>
<div class="how"><b>How to use this packet.</b><ol><li>{f"This packet is due {L['due']}. Do it while you watch the lecture video." if L.get("due") else "Do this before class, while you watch the lecture video."}</li><li>When a number comes up on the screen, find the same number here.</li><li>Write the name, then fill each line in your own words.</li></ol></div>
{''.join(secs)}
<p style="font-size:12px;margin-top:20px">Dr. Sharilyn Rennie · {course(L)[1]}</p>
</main>
<script>{{const b=document.getElementById('print');b.addEventListener('click',()=>{{try{{window.print();}}catch(e){{}}}});}}</script>
{HEIGHT_SENDER % (L["file"] + "-packet")}
</body>
</html>
"""
    path = os.path.join(L.get("root", ROOT), "walkthroughs", L["file"] + "-packet.html")
    open(path, "w").write(out)
    return path


if __name__ == "__main__":
    sp = load(sys.argv[1] if len(sys.argv) > 1 else "spec_l05")
    print(build_walk(sp))
    print(build_packet(sp))

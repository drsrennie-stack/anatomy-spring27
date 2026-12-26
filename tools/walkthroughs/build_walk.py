"""Build an image walkthrough page and its note packet from a spec file.

Usage (from the repo root):  python3 tools/walkthroughs/build_walk.py spec_l05
Writes walkthroughs/<file>.html (the walkthrough) and walkthroughs/<file>-packet.html
(the printable note packet). Images are read from the spec's img_dir.
"""
import html
import importlib
import json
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
@media(max-width:700px){main{grid-template-columns:minmax(0,1fr);gap:12px}.imgcol{top:0;z-index:5;background:#fff;padding-top:4px}.side{position:static;max-height:none;min-height:0}.side .card{overflow:visible}.controls{position:sticky;bottom:0;background:#fff;padding:8px 0;border-top:1px solid var(--line)}}
.stage{position:relative;aspect-ratio:16/10;background:#fff;border:1px solid var(--line);overflow:hidden}
.frame{position:absolute;transform-origin:0 0;transition:transform .7s ease,opacity .35s ease}
.frame img{display:block;width:100%;height:100%}
.ring{position:absolute;border-radius:50%;border:3px solid var(--gold);box-shadow:0 0 0 2px #fff,0 0 0 9999px rgba(27,27,29,.38);transform:translate(-50%,-50%);transition:all .45s ease;pointer-events:none}
.band{position:absolute;border:3px solid var(--gold);box-shadow:0 0 0 2px #fff,0 0 0 9999px rgba(27,27,29,.38);transition:all .45s ease;pointer-events:none}
.mark{position:absolute;transform:translate(-50%,-50%);background:var(--ox);color:#fff;font-weight:800;font-size:14px;letter-spacing:-.02em;border-radius:50%;width:32px;height:32px;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 2px #fff}
.card{border-top:1px solid var(--gold);padding-top:12px}
.card .stopname{font-size:12px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--ox);margin:0 0 8px}
.card .head{display:flex;align-items:center;gap:12px;margin:0 0 10px}
.card .num{flex:none;background:var(--ox);color:#fff;font-weight:800;font-size:17px;letter-spacing:-.02em;border-radius:50%;width:42px;height:42px;display:flex;align-items:center;justify-content:center}
.card h2{font-size:clamp(22px,2.4vw,28px);line-height:1.15;font-weight:800;margin:0;letter-spacing:-.01em}
.card .lead{margin:0 0 12px}
.card dl{margin:0;display:grid;grid-template-columns:minmax(0,max-content) minmax(0,1fr);gap:0 14px}
.card dt{font-weight:700;color:var(--ox);padding:9px 0;border-bottom:1px solid var(--line);font-size:15px}
.card dd{margin:0;padding:9px 0;border-bottom:1px solid var(--line);font-size:15.5px}
@media(max-width:480px){.card dl{grid-template-columns:minmax(0,1fr)}.card dt{border-bottom:0;padding-bottom:0}}
.card ul{margin:0 0 12px;padding-left:20px}.card li{margin:4px 0}
.write{margin:14px 0 0;padding:10px 0 0;border-top:1px solid var(--line);font-weight:600}
.reveal{font:inherit;font-weight:700;font-size:15px;background:#fff;color:var(--ox);border:1px solid var(--ox);padding:10px 14px;min-height:44px;cursor:pointer}
.chk{border:0;margin:0 0 14px;padding:0}
.chk legend{font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-weight:800;color:var(--ox);padding:0;margin-bottom:4px}
.chk label{display:flex;gap:10px;align-items:flex-start;padding:8px 0;border-bottom:1px solid var(--line);cursor:pointer;font-size:15px;min-height:44px}
.chk input{flex:none;width:20px;height:20px;margin-top:2px;accent-color:var(--ox)}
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
const stage=$('stage'),frame=$('frame'),img=$('img'),ring=$('ring'),band=$('band'),mark=$('mark');
let i=0,revealed=false,curImg=null,zoomed=null;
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
function fit(){ sideFit(); // size the frame to the image inside the fixed stage
  const s=D.steps[i],im=D.images[s.img],W=stage.clientWidth,H=stage.clientHeight;
  const ar=im[1]/im[2];let w=W,h=W/ar;if(h>H){h=H;w=H*ar;}
  frame.style.width=w+'px';frame.style.height=h+'px';
  const ox=(W-w)/2,oy=(H-h)/2,z=s.zoom;
  if(z){const sc=z.s;let tx=W/2-sc*(z.x/100)*w,ty=H/2-sc*(z.y/100)*h;
    tx=Math.min(0,Math.max(W-sc*w,tx));ty=Math.min(0,Math.max(H-sc*h,ty));
    frame.style.transform=`translate(${tx}px,${ty}px) scale(${sc})`;}
  else frame.style.transform=`translate(${ox}px,${oy}px)`;
  // overlays in frame space
  if(s.ring){ring.hidden=false;const r=s.ring.r/100*w*2;Object.assign(ring.style,{left:s.ring.x+'%',top:s.ring.y+'%',width:r+'px',height:r+'px'});}else ring.hidden=true;
  if(s.band){band.hidden=false;Object.assign(band.style,{left:s.band.x+'%',top:s.band.y+'%',width:s.band.w+'%',height:s.band.h+'%'});}else band.hidden=true;
  const ms=$('marks');ms.innerHTML=(s.marks||[]).concat(s.n?(s.more||[]).map(m=>({n:s.n,x:m.x,y:m.y})):[]).map(m=>{const mx=Math.min(100-1500/w,Math.max(1500/w,m.x)),my=Math.min(100-1500/h,Math.max(1500/h,m.y));return `<span class="mark" style="left:${mx}%;top:${my}%">${m.n}</span>`;}).join('');
  if(s.mark&&s.n){mark.hidden=false;mark.textContent=s.n;
    const mx=Math.min(100-1500/w,Math.max(1500/w,s.mark.x)),my=Math.min(100-1500/h,Math.max(1500/h,s.mark.y));
    mark.style.left=mx+'%';mark.style.top=my+'%';}else mark.hidden=true;
}

function card(){
  const s=D.steps[i],st=D.stops[stopIdx(s.stop)],hide=$('practice').checked&&s.n&&!revealed;
  let h=`<p class="stopname">Stop ${stopIdx(s.stop)} &middot; ${esc(st.name)}</p><div class="head">`;
  if(s.n)h+=`<span class="num" aria-label="Packet box ${s.n}">${s.n}</span>`;
  h+= hide?`<h2 id="cardtitle">Name number ${s.n}</h2>`:`<h2 id="cardtitle">${esc(s.name)}</h2>`;
  h+='</div>';
  if(hide){h+=`<p class="lead">Say it or write it first, then check.</p><button type="button" class="reveal" id="reveal">Show the name and facts</button>`;}
  else{
    if(s.lead)h+=`<p class="lead">${md(s.lead)}</p>`;
    if(s.list)h+='<ul>'+s.list.map(x=>`<li>${md(x)}</li>`).join('')+'</ul>';
    if(s.checks)h+=s.checks.map((g,gi)=>`<fieldset class="chk"><legend>${esc(g[0])}</legend>`+g[1].map((c,ci)=>`<label for="c${gi}-${ci}"><input type="checkbox" id="c${gi}-${ci}"><span>${md(c)}</span></label>`).join('')+'</fieldset>').join('')+'<p class="write" id="chkcount" aria-live="polite"></p>';
    if(s.marks)h+='<dl>'+s.marks.filter((m,k,a)=>a.findIndex(x=>x.n===m.n)===k).map(m=>`<dt>${m.n}</dt><dd>${$('practice').checked?'Name it':esc(m.name)}</dd>`).join('')+'</dl>';
    if(s.rows)h+='<dl>'+s.rows.map(r=>`<dt>${md(r[0])}</dt><dd>${md(r[1])}</dd>`).join('')+'</dl>';
    if(s.n)h+=`<p class="write">Write it in packet box ${s.n}.</p>`;
    if(s.write)h+=`<p class="write">${md(s.write)}</p>`;
  }
  if(s.note)h+=`<p class="tnote"><b>Teaching note.</b> ${md(s.note)}</p>`;
  $('card').innerHTML=h;
  if(s.checks){const all=[...document.querySelectorAll('.chk input')],upd=()=>{const n=all.filter(x=>x.checked).length;$('chkcount').textContent=`${n} of ${all.length} checked.`+(n===all.length?' Nice work.':' Add anything missing in a second color.');};all.forEach(x=>x.addEventListener('change',upd));upd();}
  const rv=$('reveal');if(rv)rv.addEventListener('click',()=>{revealed=true;card();$('cardtitle').focus();});
}

function go(k,focusCard){
  if(k<0||k>=D.steps.length)return;
  const prev=D.steps[i];i=k;revealed=false;const s=D.steps[i],im=D.images[s.img];
  if(curImg!==s.img){
    const swap=()=>{img.src=D.dir+'/'+im[0];img.alt=im[3];curImg=s.img;fit();frame.style.opacity=1;};
    if(curImg&&!reduce()){frame.style.opacity=0;setTimeout(swap,300);}else swap();
  } else fit();
  card();
  $('back').disabled=i===0;$('next').textContent=i===D.steps.length-1?'Back to start':'Next';
  $('count').textContent=`Step ${i+1} of ${D.steps.length}`;
  $('barfill').style.width=((i+1)/D.steps.length*100)+'%';
  const cur=stopIdx(s.stop);
  document.querySelectorAll('#route button').forEach((b,k2)=>{if(k2===cur)b.setAttribute('aria-current','step');else b.removeAttribute('aria-current');b.classList.toggle('done',k2<cur);});
  if(location.hash!=='#'+(i+1))history.replaceState(null,'','#'+(i+1));
  if(focusCard)$('cardtitle').focus();
}

$('next').addEventListener('click',()=>go(i===D.steps.length-1?0:i+1));
$('back').addEventListener('click',()=>go(i-1));
$('practice').addEventListener('change',()=>{revealed=false;card();});
$('teach').addEventListener('change',e=>document.body.classList.toggle('teach',e.target.checked));
document.addEventListener('keydown',e=>{
  if(e.target.matches('input,textarea,select'))return;
  if(e.key==='ArrowRight'||e.key==='PageDown'){e.preventDefault();go(i+1);}
  else if(e.key==='ArrowLeft'||e.key==='PageUp'){e.preventDefault();go(i-1);}
});
new ResizeObserver(()=>fit()).observe(stage);
addEventListener('hashchange',()=>{const n=parseInt(location.hash.slice(1),10);if(n>0&&n<=D.steps.length&&n-1!==i)go(n-1);});
const h=parseInt(location.hash.slice(1),10);
go(h>0&&h<=D.steps.length?h-1:0);
}
"""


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
                            "name": "On this image", "marks": [{"n": g["n"], "x": m["x"], "y": m["y"], "name": g["name"]} for g in group for m in [g["mark"]] + g.get("more", [])],
                            "lead": "Here is everything we will name on this image. Find each number in your packet, then we take them one at a time."})
            out.extend(group)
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
            drop = ("zoom", "ring", "band", "more") if "x" in m else ()
            s = {**{k: v for k, v in s.items() if k not in drop}, "img": m["img"]}
            if "x" in m:
                s["mark"] = {"x": m["x"], "y": m["y"]}
        steps.append(s)
    return {**sp.IMAGES, **getattr(sp, "WALK_IMAGES", {})}, steps


def build_walk(sp):
    L = sp.LESSON
    images, steps = on_screen(sp)
    data = {"dir": "../" + L["img_dir"], "images": images, "stops": sp.STOPS, "steps": with_overviews(steps)}
    title = f'{L["title"]} {L["accent"]}'
    packet = L["file"] + "-packet.html"
    links = [
        (packet, "Note packet (print this)"),
        *([(os.path.basename(L["day_page"]), "This class day")] if L.get("day_page") else []),
        ("../learning-guide.html", "Learning Guide"),
        ("../course-map.html", "Course map"),
    ]
    out = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} · Image walkthrough · BIO 004</title>
<meta name="claude:search" content="An image walkthrough for a human anatomy class. Students step through model and microscope images one structure at a time, with a spotlight on each structure, short facts, and a numbered box to fill in a printed note packet. White page with dark red accents and thin gold lines.">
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
    <label for="practice"><input type="checkbox" id="practice"> Practice: hide the names</label>
    <label for="teach"><input type="checkbox" id="teach"> Teaching notes</label>
  </div>
</header>
<nav class="route" aria-label="Walkthrough route"><ol id="route"></ol></nav>
<main>
  <div class="imgcol">
    <div class="stage" id="stage">
      <div class="frame" id="frame"><img id="img" alt="">
        <div class="band" id="band" hidden></div><div class="ring" id="ring" hidden></div><span class="mark" id="mark" aria-hidden="true" hidden></span><div id="marks" aria-hidden="true"></div>
      </div>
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
<p class="keys optional">Keyboard: right and left arrow keys move through the steps.</p>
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
    path = os.path.join(ROOT, "walkthroughs", L["file"] + ".html")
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
figure img{display:block;max-width:100%;max-height:290px;width:auto;filter:grayscale(1) contrast(.95) brightness(1.08)}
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
.keep{break-inside:avoid}
h2{break-after:avoid}
h2.part{font-size:21px;border-bottom:1.5px solid #111;margin:26px 0 6px;break-before:page}h2.part.first{break-before:auto;margin-top:0}
.next{border-left:0;font-size:13px;margin:10px 0 0;break-inside:avoid;break-before:avoid}
.qs{margin:0;padding-left:22px;font-size:13px}.qs li{break-inside:avoid;margin:0 0 9px}.qs .wl{border-bottom:1px solid #999;height:21px}
h3{font-size:14px;margin:14px 0 6px;break-after:avoid}
.draw{border:1px solid #777;padding:6px 8px;min-height:265px;margin-top:8px;break-inside:avoid}
.toolbar{max-width:820px;margin:16px auto 0;padding:0 24px;display:flex;gap:10px;flex-wrap:wrap}
.toolbar button,.toolbar a{font:inherit;font-weight:700;font-size:15px;min-height:44px;padding:10px 16px;border:1px solid #8B3A2E;background:#8B3A2E;color:#fff;cursor:pointer;text-decoration:none;display:inline-flex;align-items:center}
.toolbar a{background:#fff;color:#8B3A2E}
:focus-visible{outline:3px solid #C9A14A;outline-offset:2px}
@media screen and (max-width:600px){.line b{white-space:normal}.boxes,.boxes.c3,.box.wide .ls{grid-template-columns:1fr}}
@media print{.toolbar{display:none}.page{padding:0 1px;max-width:none}section{break-before:auto}@page{margin:12mm}}
"""


def build_packet(sp):
    L = sp.LESSON
    # which lines a box gets: the row labels of the step (answers are never printed)
    secs = []
    for stop in sp.STOPS:
        steps = [s for s in sp.STEPS if s["stop"] == stop["id"] and s.get("n")]
        if not steps:
            continue
        if stop.get("part"):
            secs.append(f'<h2 class="part{" first" if not secs else ""}">{html.escape(stop["part"])}</h2><p class="how">{md(stop.get("part_note", ""))}</p>')
        figs = []
        for img_key in dict.fromkeys(s["img"] for s in steps):
            fn, w, h, alt = sp.IMAGES[img_key]
            marks = "".join(
                f'<span class="m" style="left:{min(97,max(3,m["x"]))}%;top:{min(96,max(4,m["y"]))}%">{s["n"]}</span>'
                for s in steps if s["img"] == img_key for m in [s["mark"]] + s.get("more", []))
            nm = sum(1 + len(s.get("more", [])) for s in steps if s["img"] == img_key)
            figs.append(f'<figure{" class=\"big\"" if nm > 10 else ""}><div class="fr"><img src="../{L["img_dir"]}/{fn}" alt="{html.escape(alt)}">{marks}</div></figure>')
        boxes = {}
        for s in steps:
            lines = "".join(
                f'<div class="line{" tall" if len(r[1]) > 70 else ""}"><b>{html.escape(r[0])}</b><span></span></div>'
                for r in s.get("rows", []))
            # "given" boxes print their title (a set of facts, not a structure to name)
            head = (f'<span>{html.escape(s["name"])}</span></div>' if s.get("given")
                    else '<span>Name:</span></div><div class="line"><b>&nbsp;</b><span></span></div>')
            boxes.setdefault(s["img"], []).append(f'<div class="box{" wide" if s.get("wide") else ""}"><div class="bh"><span class="bn">{s["n"]}</span>{head}<div class="ls">{lines}</div></div>')
        # each picture is followed by its own boxes
        cls = "boxes c3" if stop.get("cols") == 3 else "boxes"
        h2 = f'<h2>Stop {sp.STOPS.index(stop)} · {html.escape(stop["name"])}</h2>'
        body = "".join(f'<div class="keep">{h2 if k == 0 else ""}{figs[k]}</div><div class="{cls}">{"".join(b)}</div>'
                       for k, b in enumerate(boxes.values()))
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
        chk_html = f'<h2 style="margin-top:14px">{html.escape(chk["name"])}</h2><p class="how">{md(chk["lead"])}</p><div class="boxes">{chk_html}</div>'
    secs.append(f'<section><h2>{html.escape(end["name"])}</h2><p class="how">{md(end["lead"])}</p>{draws}{chk_html}</section>')
    title = f'{L["title"]} {L["accent"]}'
    out = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} · Walkthrough note packet · BIO 004</title>
<meta name="claude:search" content="A printable note packet for a human anatomy image walkthrough. Grayscale model and slide images with numbered markers, and a box for each numbered structure with leading words to fill in while watching the lecture video. Ends with two draw-from-memory boxes.">
{FONTS}
{ZERO}
<style>{PACKET_CSS}</style>
</head>
<body>
<div class="toolbar"><button type="button" id="print">Print this packet</button><a href="{L["file"]}.html" target="_top">Open the walkthrough</a></div>
<main class="page">
<div class="top"><div><p class="eyebrow">{html.escape(L["eyebrow"].replace("Walkthrough", "Walkthrough note packet"))}</p><h1>{html.escape(title)}</h1></div><div class="name">Name ____________________</div></div>
<div class="how"><b>How to use this packet.</b><ol><li>{f"This packet is due {L['due']}. Do it while you watch the lecture video." if L.get("due") else "Do this before class, while you watch the lecture video."}</li><li>When a number comes up on the screen, find the same number here.</li><li>Write the name, then fill each line in your own words.</li></ol></div>
{''.join(secs)}
<p style="font-size:12px;margin-top:20px">Dr. Sharilyn Rennie · BIO 004 Human Anatomy · Spring 2027 · Competencies {L["competencies"]} · {L["exam"]}</p>
</main>
<script>{{const b=document.getElementById('print');b.addEventListener('click',()=>{{try{{window.print();}}catch(e){{}}}});}}</script>
{HEIGHT_SENDER % (L["file"] + "-packet")}
</body>
</html>
"""
    path = os.path.join(ROOT, "walkthroughs", L["file"] + "-packet.html")
    open(path, "w").write(out)
    return path


if __name__ == "__main__":
    sp = load(sys.argv[1] if len(sys.argv) > 1 else "spec_l05")
    print(build_walk(sp))
    print(build_packet(sp))

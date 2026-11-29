#!/usr/bin/env python3
"""Spring 2027 BIO 004 Learning Guide (Mon/Wed), minimal style, same content as the Fall guide."""
import json, re
S = "/tmp/claude-0/-home-user/e746e6e4-480e-5c4a-944a-b48af0449800/scratchpad/"
d = json.load(open(S + "days2.json"))
days = []
for x in d["days"]:
    m = None
    if x.get("ws"):
        mm = re.search(r"/m(\d)-", x["ws"][0]); m = int(mm.group(1)) if mm else None
    days.append({"date": x["date"], "week": x["week"], "kind": x["kind"], "mod": m, "wp": x.get("wp")})
DATA = json.dumps({"days": days, "exams": d["exams"]}).replace("</", "<\\/")

PAGE = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Learning Guide · BIO 004 Human Anatomy · Spring 2027</title>
<meta name="description" content="Every BIO 004 learning resource on one page: prepare for class, practice recall, practice lab ID, prepare for the exam, study on paper and get help.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@300;400;500;700&family=Plus+Jakarta+Sans:wght@300;500;600&display=swap" rel="stylesheet">
<style>
:root{
  --navy:#0B1530; --gold:#B8924A; --maroon:#8B3A2E; --maroon-hover:#6E2D24; --terra-dark:#A0522D;
  --white:#FFFFFF; --offwhite:#FAFAF9; --gray:#4A5A63; --rule:#D5D8DE;
  --jak:'Plus Jakarta Sans',system-ui,-apple-system,'Segoe UI',sans-serif;
  color-scheme:light;
}
*{box-sizing:border-box}
body{margin:0;background:var(--offwhite);color:var(--navy);font-family:'DM Sans',system-ui,-apple-system,'Segoe UI',sans-serif;font-size:17px;line-height:1.6;-webkit-font-smoothing:antialiased}
.skip{position:absolute;left:-9999px;top:8px;background:var(--navy);color:var(--white);padding:10px 16px;border-radius:4px;font-weight:700;z-index:50}
.skip:focus{left:16px}
:focus-visible{outline:3px solid var(--terra-dark);outline-offset:3px;border-radius:2px}
a{color:var(--navy);text-decoration-color:var(--terra-dark);text-underline-offset:3px}
a:hover{color:var(--terra-dark)}
.wrap{max-width:1080px;margin:0 auto;padding:48px 16px 72px}
.sr{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0}
/* hero */
.hero{text-align:center;margin:0 auto 48px;max-width:760px}
.mark{width:84px;height:84px;margin:0 auto 28px;background:var(--navy);border-radius:6px;display:grid;place-items:center}
.hero h1{font-family:var(--jak);font-weight:300;font-size:clamp(44px,8vw,84px);line-height:1;letter-spacing:-.02em;margin:0 0 14px}
.hero .tagline{font-size:clamp(18px,2.4vw,24px);margin:0 0 8px}
.hero .tagline b{color:var(--terra-dark);font-weight:400}
.hero .meta{font-size:15px;color:var(--gray);margin:0}
.cta{display:inline-flex;align-items:center;gap:12px;margin-top:32px;font-family:var(--jak);font-size:19px;font-weight:500;color:var(--white);background:var(--maroon);border-radius:4px;padding:14px 30px;text-decoration:none;box-shadow:0 2px 6px rgba(0,0,0,.12)}
.cta:hover{background:var(--maroon-hover);color:var(--white)}
.hero hr{width:min(400px,60%);border:0;border-top:3px solid var(--navy);margin:36px auto 0}
/* at a glance */
.glance{display:grid;grid-template-columns:repeat(4,1fr);gap:28px;list-style:none;margin:0 0 64px;padding:0}
@media (max-width:780px){.glance{grid-template-columns:1fr 1fr;gap:24px}}
.glance li{border-top:1px solid var(--rule);padding-top:14px}
.glance .k{display:block;font-size:12px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:var(--terra-dark);margin:0 0 4px}
.glance .v{display:block;font-family:var(--jak);font-weight:300;font-size:clamp(24px,3vw,32px);line-height:1.15}
.glance .s{display:block;font-size:15px;color:var(--gray);margin-top:4px}
/* six questions */
.layout{display:grid;grid-template-columns:minmax(0,1fr) 260px;gap:56px;align-items:start;margin:0 0 72px}
@media (max-width:900px){.layout{grid-template-columns:1fr;gap:56px}}
.qs{display:grid;grid-template-columns:1fr;gap:44px;min-width:0}
.q{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.7fr);gap:8px 28px}
.q .qhd{grid-column:1}.q .why{grid-column:1;grid-row:2}.q ul.ls{grid-column:2;grid-row:1 / span 3}
@media (max-width:640px){.q{grid-template-columns:1fr}.q ul.ls{grid-column:1;grid-row:auto}}
.q{border-top:2px solid var(--navy);padding-top:18px}
.q.t{border-top-color:var(--terra-dark)}.q.g{border-top-color:var(--gold)}.q.m{border-top-color:var(--maroon)}
.qhd{display:flex;gap:14px;align-items:flex-start;margin:0 0 8px}
.qn{font-family:var(--jak);font-weight:300;font-size:44px;line-height:.9;color:var(--navy)}
.want{display:block;font-size:12px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:var(--gray);margin:2px 0 2px}
.q h2{font-family:var(--jak);font-weight:500;font-size:22px;line-height:1.2;margin:0}
.why{margin:0 0 14px;font-weight:300;font-size:15.5px}
ul.ls{list-style:none;margin:0;padding:0}
ul.ls .c{display:none}
.key{list-style:none;margin:0 0 28px;padding:0;display:flex;flex-wrap:wrap;gap:8px 20px;font-size:13px;color:var(--gray)}
.key li{display:flex;align-items:center;gap:7px}
.key li::before{content:"";width:14px;height:14px;border-radius:50%;background:var(--k)}
/* round buttons inside the six sections */
.q ul.ls{display:flex;flex-wrap:wrap;gap:16px 6px;align-content:flex-start}
.q ul.ls li{border:0;width:84px}
.q ul.ls a{flex-direction:column;justify-content:flex-start;gap:7px;padding:0;min-height:0;text-align:center}
.k-vid{--k:#0B1530}.k-rd{--k:#8B3A2E}.k-cls{--k:#A0522D}.k-rec{--k:#7A5B22}.k-lab{--k:#2F4A78}.k-exm{--k:#5B3557}.k-hlp{--k:#374151}
.q ul.ls li.k-hlp .c{background:#fff;color:#374151;box-shadow:0 0 0 2px #374151}
.key li.k-hlp::before{background:#fff;box-shadow:inset 0 0 0 2px #374151}
.q ul.ls .c{display:grid;place-items:center;position:relative;width:60px;height:60px;border-radius:50%;background:var(--k);border:0;box-shadow:0 0 0 3px #fff,0 0 0 4px var(--k);font-family:var(--jak);font-weight:600;font-size:16px;letter-spacing:.02em;color:#fff;transition:background 200ms ease,color 200ms ease,transform 200ms ease}
.q ul.ls a:hover .c,.q ul.ls a:focus-visible .c{filter:brightness(.82);transform:translateY(-2px)}
.q ul.ls .tx{font-size:12.5px;line-height:1.3}
.q ul.ls .tx .new{display:block;margin:2px 0 0;font-size:9.5px}
.q ul.ls .ar{display:none}
.q ul.ls .dot{position:absolute;top:1px;right:1px;width:11px;height:11px;border-radius:50%;background:var(--gold);border:2px solid #fff}
.q.t{--qc:var(--terra-dark)}.q.g{--qc:var(--gold)}.q.m{--qc:var(--maroon)}
.q ul.ls li.mods{width:100%;border:0;padding:4px 0 0;gap:6px 8px}
.q ul.ls .mods a{display:inline-grid;place-items:center;justify-content:center;align-items:center;padding:0;line-height:1;width:38px;height:38px;border-radius:50%;border:1.5px solid var(--k);text-decoration:none;font-size:12.5px;color:var(--k);font-weight:600}
.q ul.ls .mods a[aria-current]{background:var(--k);border-color:var(--k);color:#fff}
.q ul.ls .mods a:hover{background:var(--k);color:#fff}
@media (prefers-reduced-motion:reduce){.q ul.ls .c{transition:none}.q ul.ls a:hover .c{transform:none}}
ul.ls li{border-bottom:1px solid var(--rule)}
ul.ls a{display:flex;justify-content:space-between;align-items:center;gap:10px;padding:10px 0;min-height:44px;text-decoration:none;font-weight:400}
ul.ls a:hover .tx{text-decoration:underline;text-decoration-color:var(--terra-dark)}
ul.ls .ar{color:var(--terra-dark)}
.new{font-size:11px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--maroon);margin-left:8px}
.mods{display:flex;flex-wrap:wrap;align-items:center;gap:4px 14px;padding:10px 0;border-bottom:1px solid var(--rule);font-size:14px}
.mods .ml{color:var(--gray);font-size:12px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;width:100%}
.mods a{display:inline-block;min-width:32px;min-height:32px;line-height:32px;text-align:center;text-decoration:none;font-weight:500}
.mods a[aria-current]{border-bottom:2px solid var(--maroon);color:var(--maroon)}
/* footer columns */
.foot{display:grid;grid-template-columns:1fr;gap:32px;margin:0;position:sticky;top:24px}
@media (max-width:900px){.foot{position:static}}
.foot h2{font-size:12px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:var(--terra-dark);margin:0 0 4px;padding-bottom:8px;border-bottom:1px solid var(--navy)}
.foot .now{font-size:11px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--maroon)}
footer{margin-top:56px;border-top:1px solid var(--rule);padding-top:16px;font-size:14px;color:var(--gray);text-align:center}
@media (prefers-reduced-motion:reduce){*{transition:none!important}}
</style>
</head>
<body>
<a class="skip" href="#main">Skip to the learning resources</a>
<div class="wrap">
<header class="hero">
  <div class="mark" aria-hidden="true"><svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4 5a2 2 0 0 1 2-2h12v16H6a2 2 0 0 0-2 2z"/><path d="M4 21V5M8 7h6M8 11h6"/></svg></div>
  <h1>Learning Guide</h1>
  <p class="tagline">Prepare <b>·</b> Recall <b>·</b> Identify <b>·</b> Check <b>·</b> Master</p>
  <p class="meta">BIO 004 Human Anatomy · Spring 2027, Monday and Wednesday · Dr. Sharilyn Rennie</p>
  <a class="cta" href="course-map.html" target="_top">Open this week <span aria-hidden="true">&rsaquo;</span></a>
  <hr>
</header>

<main id="main">
<h2 class="sr">Today at a glance</h2>
<ul class="glance" id="glance" aria-live="polite"></ul>

<ul class="key" aria-label="Circle colors by type of resource"><li class="k-vid">Videos</li><li class="k-rd">Notes and packets</li><li class="k-cls">Class pages</li><li class="k-rec">Recall practice</li><li class="k-lab">Lab ID</li><li class="k-exm">Exam prep</li><li class="k-hlp">Help</li></ul>
<div class="layout">
<div class="qs" id="qs"></div>
<nav class="foot" id="foot" aria-label="Quick links, modules and more help"></nav>
</div>


</main>

<footer>
  <p>Dr. Sharilyn Rennie · BIO 004 Human Anatomy · Solano Community College · Spring 2027</p>
</footer>
</div>

<script id="data" type="application/json">__DATA__</script>
<script>
(function(){
  var D = JSON.parse(document.getElementById('data').textContent), days = D.days, exams = D.exams;
  var B = 'https://drsrennie-stack.github.io/new-build-bio4-solano/';
  var qs = new URLSearchParams(location.search), q0 = qs.get('today') || '';
  var today = /^\d{4}-\d{2}-\d{2}$/.test(q0) ? q0 : (function(t){ return t.getFullYear()+'-'+String(t.getMonth()+1).padStart(2,'0')+'-'+String(t.getDate()).padStart(2,'0'); })(new Date());
  function gap(a,b){ return Math.round((Date.parse(b+'T12:00:00')-Date.parse(a+'T12:00:00'))/86400000); }
  var MON = ['January','February','March','April','May','June','July','August','September','October','November','December'];
  var DAY = ['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'];
  function md(s){ var x=new Date(s+'T12:00:00'); return MON[x.getMonth()].slice(0,3)+' '+x.getDate(); }

  // where we are: the next scheduled day, and the module of the next lesson
  var cur = days.filter(function(d){ return d.date >= today; })[0] || days[days.length-1];
  var nextLesson = days.filter(function(d){ return d.date >= today && d.mod; })[0];
  var MOD = nextLesson ? nextLesson.mod : 5;
  var ne = exams.filter(function(e){ return e.date >= today; })[0];
  var before = today < days[0].date, after = today > days[days.length-1].date;
  // Spring units and practicals: the next lecture exam and the next practical decide which packet is current
  var UNITS = ['Midterm Exam I','Midterm Exam II','Midterm Exam III','Midterm Exam IV','Final Lecture Exam'];
  var ROM = ['I','II','III','IV','V'];
  var nl = exams.filter(function(e){ return e.date >= today && UNITS.indexOf(e.name) >= 0; })[0];
  var UNIT = nl ? UNITS.indexOf(nl.name) + 1 : 5;
  var np = exams.filter(function(e){ return e.date >= today && /^Practical Exam /.test(e.name); })[0];
  var PRAC = np ? ROM.indexOf(np.name.replace('Practical Exam ','')) + 1 : 5;
  var wday = days.filter(function(d){ return d.date >= today && d.wp; })[0];

  function A(href, name, isNew, external){
    var url = /^(https?:|mailto:)/.test(href) ? href : (href.indexOf('SP:')===0 ? href.slice(3) : B + href);
    var tgt = external ? ' target="_blank" rel="noopener"' : (/^mailto:/.test(url) ? '' : ' target="_top"');
    return '<li class="k-'+kind(name)+'"><a href="'+url+'"'+tgt+'><span class="c" aria-hidden="true">'+ab(name)+(isNew?'<i class="dot"></i>':'')+'</span><span class="tx">'+name+(isNew?'<span class="new">New</span>':'')+'</span><span class="ar" aria-hidden="true">'+(external?'&#8599;':'&#8594;')+'</span>'+(external?'<span class="sr"> (opens in a new tab)</span>':'')+'</a></li>';
  }
  // two-letter mark for the round buttons, from the first two words of the name
  var AB = {'Rounds':'Ro','Loops':'Lo','Kahoots':'Ka','Pre-work':'PW','Mastery OS':'OS','Mastery Check':'MC','Muscle charts: I, O, A':'IOA','Email Dr. Rennie':'@','Free tutoring':'FT','Virtual Office':'VO','Study With Me':'SW','How to study':'HS','My weak areas':'WA','Practice exam':'PE','Grade calculator':'GC','Competency list':'CL','Competency packet':'CP','Cadaver videos':'CV','Histology help':'HH','Brain dumps':'BD','Recall cards':'RC'};
  function ab(n){ if (AB[n]) return AB[n]; var w = n.replace(/[,:].*$/,'').split(/\s+/).filter(function(x){ return !/^(the|a|of|and|to|it|from)$/i.test(x); }); return ((w[0]||'')[0]+((w[1]||'')[0]||'')).toUpperCase(); }
  // resource type decides the circle color (key shown above the sections)
  function kind(n){
    if (/videos/i.test(n)) return 'vid';
    if (/^Walkthrough page|^Today/i.test(n)) return 'cls';
    if (/Recall|Brain dumps|Mastery|Kahoots|games|Draw it/i.test(n)) return 'rec';
    if (/Structure list|Lab sprints|Tissue chart|Atlas|Loops|Histology|Muscle charts|Rounds/i.test(n)) return 'lab';
    if (/Competency|Practice exam|Grade|weak areas|How to study/i.test(n)) return 'exm';
    if (/notes|packet|sheets|Pre-work/i.test(n)) return 'rd';
    return 'hlp';
  }
  function M(label, fn, from){
    var h = '<li class="mods k-'+kind(label)+'" role="group" aria-label="'+label+', by module"><span class="ml">'+label+'</span>';
    var cur = arguments[3] || MOD, pre = arguments[4] || 'M', nm = arguments[5] || 'module';
    for (var n=(from||1); n<=5; n++){ var u = fn(n); u = u.indexOf('SP:')===0 ? u.slice(3) : B + u;
      h += '<a href="'+u+'" target="_top"'+(n===cur?' aria-current="true"':'')+'>'+pre+(pre==='P'?['I','II','III','IV','V'][n-1]:n)+'<span class="sr">'+(n===cur?', current '+nm:'')+'</span></a>'; }
    return h + '</li>';
  }
  function Q(n, cls, want, title, why, links){
    return '<section class="q '+cls+'" aria-labelledby="q'+n+'"><div class="qhd"><span class="qn" aria-hidden="true">'+n+'</span><div><span class="want">'+want+'</span><h2 id="q'+n+'">'+title+'</h2></div></div><p class="why">'+why+'</p><ul class="ls">'+links+'</ul></section>';
  }

  // at a glance
  var g = '<li><span class="k">Today</span><span class="v">'+md(today)+'</span><span class="s">'+DAY[new Date(today+'T12:00:00').getDay()]+'</span></li>';
  g += '<li><span class="k">This week</span><span class="v">'+(before?'Starts Jan 18':after?'Term over':(cur.week==null?'Spring break':'Week '+cur.week))+'</span><span class="s"><a href="course-map.html" target="_top">Open the course map</a></span></li>';
  g += '<li><span class="k">We are on</span><span class="v">Module '+MOD+'</span><span class="s">Materials below open to Module '+MOD+'</span></li>';
  if (ne){ var dd = gap(today, ne.date); g += '<li><span class="k">Next exam</span><span class="v">'+(dd===0?'Today':dd+(dd===1?' day':' days'))+'</span><span class="s">'+ne.name+', '+md(ne.date)+'</span></li>'; }
  document.getElementById('glance').innerHTML = g;

  document.getElementById('qs').innerHTML =
    Q(1,'', 'Want to', 'Prepare for class?', 'Learn the material before lecture or lab so you are ready to take part.',
      (wday ? A('SP:'+wday.wp,'Walkthrough page, '+md(wday.date),true) : '') + A('bio004-videos.html','Lecture videos') + A('bio004-walkthrough-videos.html','Walkthrough videos') + A('bio004-notes.html','Course notes')
      + A('SP:packets/BIO004-Unit'+UNIT+'-Lecture-Notes-Packet.pdf','Lecture notes packet, Unit '+UNIT,true)
      + A('bio004-quick-access.html?cat=prework','Pre-work') + A('bio004-bluelink-videos.html','Cadaver videos'))
  + Q(2,'t', 'Want to', 'Practice recall?', 'See what you can remember without looking. Pulling it from memory is what makes it stick.',
      A('mastery-os-fall-2026.html#s-recall','Recall cards') + A('mastery-os-fall-2026.html#s-dumps','Brain dumps')
      + A('bio004-mastery-check.html','Mastery Check') + A('mastery-os-fall-2026.html','Mastery OS')
      + A('kahoots.html','Kahoots') + A('games.html','Anatomy games') + A('mastery-canvas.html','Draw it from memory'))
  + Q(3,'g', 'Want to practice', 'Lab ID?', 'Name the structure before you check the answer.',
      A('SP:lab-packets/practical-'+ROM[PRAC-1].toLowerCase()+'.html','Lab packet, Practical '+ROM[PRAC-1],true)
      + A('SP:lab-packets/BIO004-Lab-Structure-List-All-Practicals.pdf','Structure list, all five practicals',true)
      + A('lab-sprints.html','Lab sprints') + A('bio004-tissue-chart-practice.html','Tissue chart practice')
      + A('https://drsrennie-stack.github.io/new-digital-atlas/','Digital Atlas',false,true)
      + A('mastery-os-fall-2026.html#s-loops','Loops') + A('histology-help.html','Histology help')
      + A('https://www.medmasterscollaborative.com/muscle-charts-i-o-a-inn','Muscle charts: I, O, A',false,true)
      + A('https://drsrennie-stack.github.io/Rounds/index.html','Rounds',true,true)
      + A('bio004-bluelink-videos.html','Cadaver videos')
      + M('Lab packets, every practical', function(n){ return 'SP:lab-packets/practical-'+ROM[n-1].toLowerCase()+'.html'; }, 1, PRAC, 'P', 'practical')
      + M('Fall structure lists, by module', function(n){ return 'module-'+n+'-structure-list.html'; }))
  + Q(4,'m', 'Want to prepare for', 'The exam?', 'Find your gaps and spend your study time where you need it most.',
      A('bio004-competency-packet.html','Competency list') + A('practice-lecture-exam.html','Practice exam') + A('grade-calculator.html','Grade calculator')
      + A('mastery-os-fall-2026.html#s-weak','My weak areas') + A('bio004-study-process.html','How to study'))
  + Q(5,'g', 'Want to study', 'On paper?', 'You get a paper copy of each of these in class. If you need another, print it again here.',
      A('BIO004-Fall2026-Competency-Packet.pdf','Competency packet')
      + A('SP:packets/BIO004-Unit'+UNIT+'-Lecture-Notes-Packet.pdf','Lecture notes, Unit '+UNIT,true)
      + A('SP:packets/BIO004-Unit'+UNIT+'-Note-Sheet-Packet.pdf','Note sheets, Unit '+UNIT,true)
      + A('SP:lab-packets/BIO004-Practical-'+ROM[PRAC-1]+'-Lab-Packet.pdf','Lab packet, Practical '+ROM[PRAC-1],true)
      + A('SP:lab-packets/BIO004-Lab-Structure-List-All-Practicals.pdf','Structure list, all five practicals',true)
      + A('lecture-sheets.html?m='+MOD,'Lecture sheets, Module '+MOD)
      + M('Lecture notes', function(n){ return 'SP:packets/BIO004-Unit'+n+'-Lecture-Notes-Packet.pdf'; }, 1, UNIT, 'U', 'unit')
      + M('Note sheets', function(n){ return 'SP:packets/BIO004-Unit'+n+'-Note-Sheet-Packet.pdf'; }, 1, UNIT, 'U', 'unit')
      + M('Lab packets', function(n){ return 'SP:lab-packets/BIO004-Practical-'+ROM[n-1]+'-Lab-Packet.pdf'; }, 1, PRAC, 'P', 'practical')
      + M('Lecture sheets', function(n){ return 'lecture-sheets.html?m='+n; }))
  + Q(6,'t', 'Need', 'Help with something?', 'Office hours are listed in your syllabus. Open lab and tutoring are below.',
      A('mailto:srennie@solano.edu','Email Dr. Rennie') + A('study-session-signup.html','Study With Me')
      + A('virtual-office.html','Virtual Office') + A('https://solano.edu/centers/astc/index.php','Free tutoring',false,true));

  var mods = ''; for (var n=1;n<=5;n++) mods += '<li><a href="'+B+'course-materials.html#mod-'+n+'" target="_top"><span class="tx">Module '+n+(n===MOD?' <span class="now">Now</span>':'')+'</span><span class="ar" aria-hidden="true">&#8594;</span></a></li>';
  document.getElementById('foot').innerHTML =
    '<section aria-labelledby="f1"><h2 id="f1">Quick links</h2><ul class="ls">'
      + '<li><a href="course-map.html" target="_top"><span class="tx">This week (course map)</span><span class="ar" aria-hidden="true">&#8594;</span></a></li>'
      + A('today.html','Today: the one thing to do now') + A('bio004-day-review.html','What I got done today')
      + A('mailto:srennie@solano.edu','Contact Dr. Rennie') + '</ul></section>'
    + '<section aria-labelledby="f2"><h2 id="f2">Modules</h2><ul class="ls">'+mods+'</ul></section>'
    + '<section aria-labelledby="f3"><h2 id="f3">More help</h2><ul class="ls">'
      + A('bio004-study-process.html','How to study, step by step') + A('course-materials.html','All course materials')
      + A('bio004-blog.html','Short reads from Dr. Rennie') + A('about-this-course.html','About this course')
      + A('https://openstax.org/details/books/anatomy-and-physiology-2e','OpenStax reference',false,true)
      + A('digital-device-policy-agreement.html','Device policy') + '</ul></section>';
})();
</script>
<script>
/* iframe height sender for Canvas and Kajabi embeds */
(function(){
  var FRAME_ID = 'bio004-learning-guide-sp27';
  function send(){
    var h = Math.max(document.body.scrollHeight, document.documentElement.scrollHeight);
    try { window.parent.postMessage({ id: FRAME_ID, type: 'resize', height: h }, '*'); } catch(e) {}
  }
  window.addEventListener('load', send);
  window.addEventListener('resize', send);
  if ('ResizeObserver' in window) { new ResizeObserver(send).observe(document.body); }
  send();
})();
</script>
</body>
</html>
"""
open("/home/user/anatomy-spring27/learning-guide.html", "w").write(PAGE.replace("__DATA__", DATA))
print("ok")

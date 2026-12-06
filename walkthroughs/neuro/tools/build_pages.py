import sys, re, html, os
sys.path.insert(0,'/home/user/lec/neuro'); import script
E=html.escape
SRC='/home/user/drsrennie-stack/new-build-bio4-solano/respiratory-walkthrough-1.html'
OUT='/home/user/anatomy-spring27/walkthroughs/neuro'
os.makedirs(OUT,exist_ok=True)
NB='https://drsrennie-stack.github.io/new-build-bio4-solano/'
SP=NB
# (notes, lab sprints, worksheet, drawing sheet, slides deck, deck label, part blurb)
RES={
1:([('m5-nervous-tissue-notes.html','Notes: Nervous Tissue')],[('tissues-lab-sprint.html','Lab sprint: Tissues')],'m5-tissue','BIO004-M5-Slides-NervousTissue-Student.html','Nervous Tissue','Part 2 picks up at the peripheral nerve, the spinal cord in cross section, and the glia.'),
2:([('m5-nervous-tissue-notes.html','Notes: Nervous Tissue')],[('tissues-lab-sprint.html','Lab sprint: Tissues')],'m5-tissue','BIO004-M5-Slides-NervousTissue-Student.html','Nervous Tissue','Next, the brain walkthroughs.'),
3:([('m5-brain-notes.html','Notes: Brain'),('m5-brainstem-notes.html','Notes: Brainstem')],[('cns-brainstem-lab-sprint.html','Lab sprint: Brain and Brainstem')],'m5-brain','BIO004-M5-Slides-Brain-Student.html','Brain','Part 2 picks up at the meninges, the CSF, and the blood supply.'),
4:([('m5-meninges-notes.html','Notes: Meninges and CSF')],[('cns-meninges-csf-lab-sprint.html','Lab sprint: Meninges and CSF')],'m5-cord','BIO004-M5-Slides-Brain-Student.html','Brain','Next, the cranial nerves.'),
5:([('m5-cranial-notes.html','Notes: Cranial Nerves')],[('cranial-nerves-lab-sprint.html','Lab sprint: Cranial Nerves')],'m5-pns','BIO004-M5-Slides-Nerves-Student.html','Nerves','Part 2 picks up at the spinal cord and spinal nerves.'),
6:([('m5-cord-notes.html','Notes: Spinal Cord'),('m5-plexus-notes.html','Notes: Plexuses')],[('cns-spinal-cord-lab-sprint.html','Lab sprint: Spinal Cord'),('nerve-plexuses-lab-sprint.html','Lab sprint: Nerve Plexuses')],'m5-cord','BIO004-M5-Slides-Nerves-Student.html','Nerves','That completes the Module 5 walkthroughs.'),
}
SHEET={'m5-tissue':'Nervous Tissue','m5-brain':'Brain and Brainstem','m5-cord':'Meninges, CSF and Spinal Cord','m5-pns':'Peripheral Nerves'}
def chapters(v):
    B=script.beats(v); ch=[]; t=0.0; last=None
    for b in B:
        lab=b['slide'].replace(' (answer)','')
        f=b['frame']
        name = 'How this walkthrough works' if f[0]=='title' else (f[2] if f[0]=='photo' else ('Check yourself: '+f[1] if not f[6] else 'Draw it: '+f[1].replace('Draw ','').replace('the ','',1)))
        pass
        if name!=last and not (last and last.startswith(f[2] if f[0]=='photo' else '~') and 'try it first' in last):
            ch.append((int(t),name)); last=name
        t+=len(' '.join(b['say']).split())/140*60+b['pause']
    return ch
tpl=open(SRC).read()
for vi,v in enumerate(script.VIDEOS,1):
    base,title,deck,rng=v
    notes,sprints,ws,slides,decklab,blurb=RES[vi]
    slug=f'neuro-walkthrough-{vi}'
    h=tpl
    h=re.sub(r'<title>.*?</title>',f'<title>{E(title)} &middot; Walkthrough Video &middot; BIO 004</title>',h)
    h=re.sub(r'<h1>.*?</h1>',f'<h1>{E(title)}</h1>',h,1)
    h=re.sub(r'(<div class="walk-note"><span class="walk-pill">Walkthrough</span><p>).*?(</p>)',r'\1'+'This one sits between lab and lecture. Each structure comes up first without labels so you can try to name it, then with labels and the explanation. Have your '+SHEET[ws]+' worksheet and drawing sheet open, and pause when you are asked a question.'+r'\2',h,flags=re.S)
    vid=f'''<video id="player" controls preload="metadata" poster="" aria-describedby="vidnote"><source src="videos/{base}.mp4" type="video/mp4"><track kind="captions" srclang="en" label="English" src="videos/{base}.vtt" default></video>'''
    ph='<div class="vid-ph" id="vidph"><p class="big">Video coming soon</p><p class="sub">Use the worksheet and the slides below until it is posted.</p></div>'
    h=re.sub(r'<iframe id="player".*?</iframe>',ph+vid.replace('<video ','<video hidden '),h,flags=re.S)
    ch=chapters(v)
    li=''.join(f'<li><button class="ch" type="button" data-s="{s}"><span class="t">{s//60}:{s%60:02d}</span><span class="label">{E(n)}</span></button></li>' for s,n in ch)
    h=re.sub(r'<ul class="ch-list" id="ch-list">.*?</ul>',f'<ul class="ch-list" id="ch-list">{li}</ul>',h,flags=re.S)
    btns=''.join(f'\n    <a class="btn terra" href="{NB}{u}" target="_blank" rel="noopener"><span aria-hidden="true">&#128196;</span> {E(l)}</a>' for u,l in notes)
    btns+=f'\n    <a class="btn terra" href="{NB}{ws}-worksheet.html" target="_blank" rel="noopener"><span aria-hidden="true">&#9998;</span> Worksheet</a>'
    btns+=f'\n    <a class="btn terra" href="{NB}{ws}-drawing-sheet.html" target="_blank" rel="noopener"><span aria-hidden="true">&#9998;</span> Drawing sheet</a>'
    btns+=''.join(f'\n    <a class="btn terra" href="{NB}{u}" target="_blank" rel="noopener"><span aria-hidden="true">&#128300;</span> {E(l)}</a>' for u,l in sprints)
    btns+=f'\n    <a class="btn terra" href="{SP}{slides}" target="_blank" rel="noopener"><span aria-hidden="true">&#11015;</span> Open the slides</a>\n  '
    h=re.sub(r'(<div class="dlrow">).*?(</div>)',r'\1'+btns.replace('\\','\\\\')+r'\2',h,count=1,flags=re.S)
    h=re.sub(r'(<p class="tip">).*?(</p>)',r'\1'+'Open the worksheet or notes in a new tab and keep them beside the video. '+blurb+r'\2',h,count=1)
    h=h.replace(NB+'slides-respiratory-anatomy.html',SP+slides).replace('Slides for Respiratory System','Slides for '+decklab).replace('Respiratory Anatomy',decklab)
    h=re.sub(r'var BASE=.*?\}\);\}\);\}\)\(\);',
      'var v=document.getElementById("player"),ph=document.getElementById("vidph");fetch(v.querySelector("source").src,{method:"HEAD"}).then(function(r){if(r.ok){v.hidden=false;ph.hidden=true;}}).catch(function(){});Array.prototype.slice.call(document.querySelectorAll(".ch")).forEach(function(b){b.addEventListener("click",function(){if(v.hidden)return;v.currentTime=+b.getAttribute("data-s");v.play();document.getElementById("video").scrollIntoView({behavior:"smooth",block:"nearest"});});});})();',h,flags=re.S)
    h=h.replace("id:'respiratory-walkthrough-1'",f"id:'{slug}'")
    h=h.replace('#7FA8A0,#2f7d64','#1E2A4F,#0B1530')  # no sage
    h=h.replace('src="bio004-dock.js"',f'src="{NB}bio004-dock.js"').replace('src="dock-coachmark.js"',f'src="{NB}dock-coachmark.js"').replace('href="mastery-os-fall-2026.html',f'href="{NB}mastery-os-fall-2026.html')
    h=h.replace('.vid video','.vid video').replace('.vid iframe{','.vid video{position:absolute;inset:0;width:100%;height:100%;background:#0B1530}.vid iframe{')
    assert 'respiratory' not in h.lower().replace('respiratory-walkthrough','x') or print('WARN resp left',vi)
    open(f'{OUT}/{slug}.html','w').write(h)
    print(slug,len(ch),'chapters')

"""Draws the L01 figures that were not in the slide deck. Run: python3 draw.py, then node shot.js
Photos come from the course Loops sets; the 3D figure is the CC0 figure used in the lecture videos."""
K,O,G,T="#1B1B1D","#8B3A2E","#C9A14A","#F4F4F5"
F='font-family="Plus Jakarta Sans,Arial,sans-serif"'
def svg(n,w,h,b):
    open(n+'.svg.html','w').write(f'<!doctype html><meta charset="utf-8"><body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" {F}><defs><marker id="a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{K}"/></marker></defs><rect width="{w}" height="{h}" fill="#fff"/>{b}</svg></body>')
def P(d,fill="none",st=K,w=3,x=""): return f'<path d="{d}" fill="{fill}" stroke="{st}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {x}/>'
def C(x,y,r,fill="#fff",st=K,w=3): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{st}" stroke-width="{w}"/>'
def E(x,y,a,b,fill="#fff",st=K,w=3,rot=0): return f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{fill}" stroke="{st}" stroke-width="{w}" transform="rotate({rot} {x} {y})"/>'
def L(x1,y1,x2,y2,st=K,w=2.5,x=""): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{st}" stroke-width="{w}" {x}/>'
def TX(x,y,s,z=20,f=K,a="middle",w=700): return f'<text x="{x}" y="{y}" font-size="{z}" text-anchor="{a}" font-weight="{w}" fill="{f}">{s}</text>'
def G_(x,y,s,b): return f'<g transform="translate({x},{y}) scale({s})">{b}</g>'

STOM="M-8 -92 C-4 -60 -10 -48 -2 -40 C2 -70 40 -78 58 -48 C78 -8 62 40 20 58 C-10 70 -44 60 -62 50 L-60 30 C-36 38 -14 32 -4 14 C4 -4 -12 -24 -24 -44 C-28 -60 -24 -80 -24 -92 Z"
def stomach(fill="#E9C9BF"): return P(STOM,fill)
def person(fill="#E9E9EC"):
    return C(0,-96,18,fill)+P("M-28 -70 Q0 -80 28 -70 L36 6 L24 8 L20 -40 L18 14 L16 100 L3 100 L0 24 L-3 100 L-16 100 L-18 14 L-20 -40 L-24 8 L-36 6 Z",fill)
# 1 levels ------------------------------------------------------------
xs=[250,750,1250]; b=""
def cell(x,y,s): return G_(x,y,s,P("M-110 0 Q0 -46 110 0 Q0 46 -110 0Z","#F0D5CD")+E(0,0,22,12,O))
pic=[C(-46,26,24,"#fff")+C(46,26,24,"#fff")+C(0,-14,40,"#E9C9BF",O)+TX(0,-4,"O",30)+TX(-46,34,"H",24)+TX(46,34,"H",24),
 cell(0,0,1),
 "".join(cell(x,y,.5) for x,y in [(-57,-46),(57,-46),(0,-23),(-114,-23),(114,-23),(-57,0),(57,0),(0,23),(-114,23),(114,23),(-57,46),(57,46)]),
 stomach(),
 P("M0 -112 L0 -52",w=9,st=O)+G_(14,-14,.55,stomach())+P("M-22 14 C-52 20 -46 44 -20 42",w=9,st=O)+P("M-52 96 L-52 44 L54 44 L54 88 Q54 104 30 104 Q4 104 4 122",w=13,st="#B98476")+P("M-30 64 q15 -16 30 0 t30 0 M-30 84 q15 -16 30 0 t30 0",w=8,st=O),
 person()]
for i,p in enumerate(pic):
    x=xs[i%3];y=220 if i<3 else 640
    b+=f'<rect x="{x-205}" y="{y-150}" width="410" height="310" fill="#fff" stroke="#9a9aa0" stroke-width="2"/>'+G_(x,y+4,1.12,p)
for x in (460,960): b+=L(x,220,x+78,220,x='marker-end="url(#a)"')+L(x,640,x+78,640,x='marker-end="url(#a)"')
b+=P("M1250 386 V432 H250 V480",x='marker-end="url(#a)"',w=2.5)
svg("levels",1500,830,b)
# 2 position ----------------------------------------------------------
svg("position",1500,900,'<image href="src-stand.jpg" x="60" y="10" width="458" height="880"/><image href="src-supine.jpg" x="600" y="170" width="860" height="206"/><image href="src-prone.jpg" x="600" y="560" width="860" height="206"/>'+L(600,372,1460,372,"#9a9aa0")+L(600,762,1460,762,"#9a9aa0"))
# 3 more directions ---------------------------------------------------
k=.88
def pt(x,y): return (60+(x-700)*k,10+(y-40)*k)
rh=pt(806,560);rf=pt(860,985);lf=pt(1062,985)
b='<image href="src-stand.jpg" x="60" y="10" width="458" height="880"/>'
b+=P(f"M{rh[0]} {rh[1]} L{rf[0]} {rf[1]}",w=7,st=O)+P(f"M{rh[0]} {rh[1]} L{lf[0]} {lf[1]}",w=7,st=K,x='stroke-dasharray="16 12"')+C(*rh,13,O,"#fff")+C(*rf,13,O,"#fff")+C(*lf,13,K,"#fff")
b+=L(60,rh[1]+190,rh[0]+12,rh[1]+190,w=2)+L(rf[0]+118,rh[1]+200,560,rh[1]+200,w=2)
cx,cy=1010,450
b+=C(cx,cy,300,"#E8C7A6")+C(cx,cy,284,"#F6E3A8",w=2)+E(cx,cy,246,240,"#B4584A")+P(f"M{cx-240} {cy+20} Q{cx-80} {cy-20} {cx-52} {cy} M{cx+52} {cy} Q{cx+120} {cy-10} {cx+240} {cy+30} M{cx} {cy-52} L{cx+10} {cy-238} M{cx} {cy+52} L{cx-20} {cy+238}",w=3,st="#F3E0D8")+C(cx,cy,54,"#F7F1E2")+C(cx,cy,26,"#E9C98F",w=2)
b+=P(f"M{cx+84} {cy-84} L{cx+196} {cy-196}",w=8,st=K)+P(f"M{cx+196} {cy-196} l-34 6 l28 28Z",K)+P(f"M{cx+216} {cy+196} L{cx+94} {cy+84}",w=8,st="#fff")+P(f"M{cx+94} {cy+84} l34 6 l-28 28Z","#fff","#fff")
b+=L(cx+196,cy-196,1370,cy-196,w=2)+L(cx+216,cy+196,1370,cy+196,w=2)
b+=TX(cx-150,cy-90,"muscle",24,"#fff")+TX(cx,cy+7,"bone",20)+TX(cx,cy+345,"Section through the thigh",24)+TX(cx-292,cy-262,"skin",24)+L(cx-270,cy-252,cx-214,cy-206,w=2)
svg("directions2",1500,900,b)
# 4 cavities ----------------------------------------------------------
b='<image href="src-cav-side.jpg" x="60" y="0" width="640" height="719"/><rect x="0" y="215" width="294" height="90" fill="#fff"/>'
b+='<image href="src-cav-front.jpg" x="730" y="0" width="760" height="719"/><rect x="770" y="466" width="284" height="68" fill="#fff"/>'+L(1000,484,1056,484,"#231F20",1.6)
svg("cavities",1500,719,b)
# 5 mediastinum photo + borders ---------------------------------------
b='<image href="src-med.jpg" x="134" y="20" width="632" height="606"/>'
svg("mediastinum",900,646,b)
# 6 mediastinum side view --------------------------------------------
b=P("M300 90 L262 250 L250 640 L300 640 L306 262 L340 100Z","#F0E6D2")+TX(150,300,"Sternum",28)+TX(150,334,"(front)",22,w=400)
ys=[(1180+int(26*((i-4)/4)**2),86+i*66) for i in range(9)]
for i,(x,y) in enumerate(ys): b+=f'<rect x="{x}" y="{y}" width="112" height="54" rx="8" fill="#F0E6D2" stroke="{K}" stroke-width="3"/>'+(TX(x+56,y+36,f"T{i+1}",22))
b+=TX(1400,340,"Vertebral",28)+TX(1400,374,"column",28)+TX(1400,408,"(back)",22,w=400)
b+=P("M340 96 Q760 40 1190 92",w=3,x='stroke-dasharray="4 8"')+TX(760,44,"Thoracic inlet (1st rib)",24)
b+=P("M282 640 Q420 560 700 570 Q1000 580 1230 700",w=16,st="#B4584A")+TX(760,650,"Diaphragm",28)
b+=P("M306 256 L1186 344",w=4,st=O,x='stroke-dasharray="14 10"')
b+=TX(420,238,"Sternal angle",22,O)+TX(1080,306,"T4/T5 disc",22,O)
b+=P("M640 300 C520 300 400 420 440 500 C480 572 640 566 740 556 C850 540 880 440 820 360 C790 320 720 300 640 300Z","#E9C9BF")+TX(640,440,"Heart in its",24)+TX(640,470,"pericardium",24)
svg("mediastinum-side",1500,740,b)
# 7 SAD PUCKER --------------------------------------------------------
def kid(x,y,m): return G_(x,y,1,f'<g transform="scale({m},1)">'+P("M10 -88 C-48 -92 -64 -40 -60 6 C-58 60 -30 92 10 86 C40 80 40 40 22 22 C10 10 10 -12 22 -26 C44 -50 40 -84 10 -88Z","#B4584A")+'</g>')
b=P("M250 60 Q210 300 260 520 Q280 700 420 840 L1080 840 Q1220 700 1240 520 Q1290 300 1250 60","#FAF7F2")
b+=P("M700 70 L700 640 Q690 690 610 790",w=44,st=K)+P("M700 70 L700 640 Q690 690 610 790",w=38,st="#8FA3C4")+P("M700 640 Q715 690 800 790",w=40,st=K)+P("M700 640 Q715 690 800 790",w=34,st="#8FA3C4")
b+=P("M772 70 L772 620 Q765 680 660 800",w=40,st=K)+P("M772 620 Q790 680 880 790",w=36,st=K)+P("M772 70 L772 620 Q765 680 660 800",w=34,st="#C4564A")+P("M772 620 Q790 680 880 790",w=30,st="#C4564A")
b+=kid(520,300,1)+kid(960,276,-1)
b+=P("M470 212 L520 160 L568 214 Q520 196 470 212Z","#E3B95A")+P("M912 190 Q930 138 990 150 Q1016 160 1012 188 Q960 172 912 190Z","#E3B95A")
b+=P("M556 306 Q600 420 606 560 Q600 700 700 790",w=11,st=K)+P("M556 306 Q600 420 606 560 Q600 700 700 790",w=6,st="#F2D98A")+P("M924 282 Q884 420 880 560 Q880 700 790 790",w=11,st=K)+P("M924 282 Q884 420 880 560 Q880 700 790 790",w=6,st="#F2D98A")
b+=P("M360 640 L360 300",w=66,st=K)+P("M360 640 L360 300",w=60,st="#D9A79A")+P("M1130 660 L1130 250",w=56,st=K)+P("M1130 660 L1130 250",w=50,st="#D9A79A")
b+=P("M640 380 Q700 330 800 346 Q960 350 1064 262 Q1086 280 1066 306 Q980 410 800 408 Q720 412 690 452 Q640 460 640 380Z","#F0D28C")
b+=P("M622 300 Q580 320 588 400 Q592 500 660 508 L880 480",w=48,st=K)+P("M622 300 Q580 320 588 400 Q592 500 660 508 L880 480",w=42,st="#DDB3A0")
b+=P("M800 60 Q806 110 850 130",w=36,st=K)+P("M800 60 Q806 110 850 130",w=30,st="#D9A79A")
b+=P("M745 700 Q760 760 745 840",w=66,st=K)+P("M745 700 Q760 760 745 842",w=60,st="#D9A79A")
lab=[("S",240,150,500,190),("A",620,30,694,90),("A",930,30,776,90),("D",240,470,584,440),("P",1330,330,1000,330),("U",1330,560,884,560),("C",240,380,340,380),("C",1330,440,1140,440),("K",1330,230,1000,270),("E",1090,60,846,118),("R",1000,860,770,800)]
for t,x,y,px,py in lab:
    b+=L(x,y,px,py,w=2.2)+C(px,py,5,K)+f'<rect x="{x-26}" y="{y-26}" width="52" height="52" fill="#fff" stroke="{O}" stroke-width="3"/>'+TX(x,y+11,t,32,O,w=800)
b+=TX(90,460,"Patient's",22,w=400)+TX(90,488,"right",22,w=400)+TX(1430,660,"Patient's",22,w=400)+TX(1430,688,"left",22,w=400)
svg("sadpucker",1500,900,b)
# 8 peritoneal folds, side view + photos -------------------------------
b=P("M130 70 Q60 300 90 560 Q110 740 200 830",w=12)
for i in range(8): b+=f'<rect x="{560+int(14*((i-3)/3)**2)}" y="{70+i*92}" width="90" height="74" rx="8" fill="#F0E6D2" stroke="{K}" stroke-width="3"/>'
FO=O
b+=P("M170 70 Q110 210 170 270 Q260 300 380 250 Q470 200 480 80 Q320 30 170 70Z","#C98E7C")+TX(300,160,"Liver",28)
b+=E(280,392,86,52,"#E9C9BF")+TX(280,401,"Stomach",24)
b+=E(300,520,46,34,"#D9A79A")+TX(300,514,"Transv.",17)+TX(300,534,"colon",17)
b+=E(486,410,48,28,"#F0D28C")+TX(486,417,"Pancreas",18)
b+=E(500,508,36,28,"#DDB3A0")+TX(500,514,"Duod.",17)
b+=P("M262 282 L252 342 M292 280 L284 340",w=5,st=FO)
b+=P("M204 420 Q130 520 140 700 Q150 770 180 740 Q180 560 256 530 M222 430 Q156 530 162 690",w=5,st=FO)
b+=P("M344 508 Q400 470 442 428 M340 540 Q410 510 456 438",w=5,st=FO)
for x,y in [(300,640),(330,740),(410,790)]: b+=E(x,y,38,30,"#E9C9BF")
b+=TX(300,646,"Small",17)+TX(330,746,"bowel",17)
b+=P("M336 632 L540 590 M330 666 L540 604 M366 734 L540 606 M358 762 L540 612 M432 766 L544 614 M446 790 L548 618",w=4,st=FO)
b+=TX(605,860,"Spine",24)+TX(66,60,"Front",24)+TX(700,60,"Back",24)
b+='<image href="src-greater.jpg" x="800" y="60" width="330" height="359"/><image href="src-lesser.jpg" x="800" y="470" width="400" height="382"/>'
svg("folds",1300,900,b)
# 9 nine regions -------------------------------------------------------
b='<image href="src-torso.jpg" x="100" y="0" width="900" height="900"/>'
X=lambda x:x-510+100
b+=L(X(862),290,X(862),790,O,5)+L(X(1058),290,X(1058),790,O,5)+L(X(745),424,X(1175),424,O,5)+L(X(720),602,X(1200),602,O,5)
svg("regions9",1100,860,b)

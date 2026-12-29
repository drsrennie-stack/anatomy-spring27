"""Draws the L01 figures that were not in the slide deck. Run: python3 draw.py, then node ../shot.js
Photos come from the course Loops sets. Bodies are line sketches from sketch.py (no 3D models)."""
from sketch import front, side
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))
from figkit import *
from figkit import G_
from tones import bw
import cavities
STOM="M-8 -92 C-4 -60 -10 -48 -2 -40 C2 -70 40 -78 58 -48 C78 -8 62 40 20 58 C-10 70 -44 60 -62 50 L-60 30 C-36 38 -14 32 -4 14 C4 -4 -12 -24 -24 -44 C-28 -60 -24 -80 -24 -92 Z"
def stomach(fill="#E9C9BF"): return P(STOM,fill)
def text(x,y,s,z=24,w=600): return TX(x,y,s,z,w=w)
# 1 levels: each picture holds the one before it, marked in dark red ----
def cell(x,y,s,hot=False): return G_(x,y,s,P("M-110 0 Q0 -46 110 0 Q0 46 -110 0Z","#D98F7F" if hot else "#F3DDD6",w=3/s if s<1 else 3)+E(0,0,20,11,O,w=2))
def water(x,y,s): return G_(x,y,s,C(-46,30,26)+C(46,30,26)+C(0,-14,44,"#D98F7F")+TX(0,-2,"O",34)+TX(-46,39,"H",26)+TX(46,39,"H",26))
def chest():
    lung="M10 206 Q12 176 34 172 Q62 180 70 246 Q42 262 14 250Z"
    o=P(lung,"#CDD6DF")+f'<g transform="scale(-1,1)">{P(lung,"#CDD6DF")}</g>'
    return o+P("M-10 206 Q8 194 28 208 Q36 232 18 252 Q-10 240 -10 206Z","#B4584A")
def gut(hot="#D98F7F",w=3):
    """Digestive tract in the coordinates of the standing figure."""
    o=P("M0 104 L2 268",w=13)+P("M0 104 L2 268",w=8,st="#F3DDD6")
    o+=P("M-70 268 Q-66 250 -30 250 Q12 252 30 262 Q8 292 -30 300 Q-66 306 -70 268Z","#CFC3BD",w=w)
    big="M-46 408 L-48 344 Q-46 332 -30 334 Q0 344 34 332 Q50 328 50 346 L50 400 Q48 420 26 422 Q6 424 4 444"
    o+=P(big,w=21)+P(big,w=16,st="#F3DDD6")
    small="M-26 352 Q0 364 28 352 Q34 368 4 370 Q-32 368 -28 382 Q0 392 30 380 Q32 396 4 398 Q-26 396 -24 408 Q-10 416 6 410"
    o+=P(small,w=12)+P(small,w=8,st="#E9C9BF")
    return o+G_(20,292,.36,P(STOM,hot,w=w/.36))
W,H=470,400; b=""
cols=[15,515,1015]; rows=[20,480]
pics=[water(235,170,1.9),
 cell(235,170,1.85)+C(392,92,44,"#fff",O,3)+water(392,90,.42)+L(300,158,352,112,O,3),
 "".join(cell(x,y,.95,(x,y)==(235,129)) for x,y in [(128,86),(342,86),(21,129),(235,129),(449,129),(128,172),(342,172),(21,215),(235,215),(449,215),(128,258),(342,258)]),
 G_(250,185,1.62,P(STOM,"#F3DDD6")+P("M-14 -40 C6 -52 34 -50 44 -30 C58 -2 44 28 14 40",w=13)+P("M-14 -40 C6 -52 34 -50 44 -30 C58 -2 44 28 14 40",w=9,st="#D98F7F")),
 G_(235,-178,1.02,front(shorts=False,face=True,detail=False)+gut()),
 G_(235,14,.345,front()+chest()+gut())]
clue=["atoms joined together","one muscle cell","many of the same cell","stomach (muscle layer in red)","stomach and the organs it works with","all the systems together"]
for i in range(6):
    x,y=cols[i%3],rows[i//3]
    b+=f'<clipPath id="k{i}"><rect x="1" y="1" width="{W-2}" height="{H-62}"/></clipPath>'
    b+=f'<g transform="translate({x},{y})"><g clip-path="url(#k{i})">{pics[i]}</g><rect width="{W}" height="{H}" fill="none" stroke="{K}" stroke-width="2"/><line x1="0" y1="{H-60}" x2="{W}" y2="{H-60}" stroke="{K}" stroke-width="1.5"/>{text(W/2,H-21,clue[i],24)}</g>'
for x in (485,985):
    for y in (220,680): b+=P(f"M{x+2} {y-16} L{x+28} {y} L{x+2} {y+16}Z",O,O,2)
b+=P("M1250 420 V450 H250 V462",w=4,st=O)+P("M236 460 L264 460 L250 479Z",O,O,2)
svg("levels",1500,900,b)
# 2 position ----------------------------------------------------------
b=G_(290,4,.99,front())+L(120,891,460,891)+G_(610,330,1,side("supine"))+L(590,330,1470,330)+G_(610,740,1,side("prone"))+L(590,740,1470,740)
svg("position",1500,900,b)
# 3 more directions ---------------------------------------------------
rh,rf,lf=(-157,452),(-50,850),(50,850)
f=lambda p:(290+p[0]*.99,4+p[1]*.99)
rh,rf,lf=f(rh),f(rf),f(lf)
b=G_(290,4,.99,front())
b+=P(f"M{rh[0]} {rh[1]} L{rf[0]} {rf[1]}",w=7,st=O)+P(f"M{rh[0]} {rh[1]} L{lf[0]} {lf[1]}",w=7,st=K,x='stroke-dasharray="16 12"')+C(*rh,13,O,"#fff")+C(*rf,13,O,"#fff")+C(*lf,13,K,"#fff")
b+=L(60,rh[1]+190,rh[0]+50,rh[1]+190,w=2)+L(rh[0]+110,rh[1]+215,560,rh[1]+215,w=2)
cx,cy=1010,450
b+=C(cx,cy,300,"#E8C7A6")+C(cx,cy,284,"#F6E3A8",w=2)+E(cx,cy,246,240,"#B4584A")+P(f"M{cx-240} {cy+20} Q{cx-80} {cy-20} {cx-52} {cy} M{cx+52} {cy} Q{cx+120} {cy-10} {cx+240} {cy+30} M{cx} {cy-52} L{cx+10} {cy-238} M{cx} {cy+52} L{cx-20} {cy+238}",w=3,st="#F3E0D8")+C(cx,cy,54,"#F7F1E2")+C(cx,cy,26,"#E9C98F",w=2)
b+=P(f"M{cx+84} {cy-84} L{cx+196} {cy-196}",w=8,st=K)+P(f"M{cx+196} {cy-196} l-34 6 l28 28Z",K)+P(f"M{cx+216} {cy+196} L{cx+94} {cy+84}",w=8,st="#fff")+P(f"M{cx+94} {cy+84} l34 6 l-28 28Z","#fff","#fff")
b+=L(cx+196,cy-196,1370,cy-196,w=2)+L(cx+216,cy+196,1370,cy+196,w=2)
b+=TX(cx-150,cy-90,"muscle",24,"#fff")+TX(cx,cy+7,"bone",20)+TX(cx,cy+345,"Section through the thigh",24)+TX(cx-292,cy-262,"skin",24)+L(cx-270,cy-252,cx-214,cy-206,w=2)
svg("directions2",1500,900,b)
# 4 cavities and serous membranes: line drawings in cavities.py ------
cavities.draw_all()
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
lab=[("S",240,150,500,190),("A",620,40,694,90),("A",930,40,776,90),("D",240,470,584,440),("P",1330,330,1000,330),("U",1330,560,884,560),("C",240,380,340,380),("C",1330,440,1140,440),("K",1330,230,1000,270),("E",1090,60,846,118),("R",1000,860,770,800)]
for t,x,y,px,py in lab:
    b+=L(x,y,px,py,w=2.2)+C(px,py,5,K)+C(x,y,30,"#fff",O)+TX(x,y+11,t,32,O,w=800)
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
z=2.5; X=lambda x:550+x*z; Y=lambda y:y*z-540
b=G_(550,-540,z,front(shorts=False))
b+=L(X(-42),Y(268),X(-42),Y(536),O,5)+L(X(42),Y(268),X(42),Y(536),O,5)+L(X(-108),Y(340),X(108),Y(340),O,5)+L(X(-114),Y(420),X(114),Y(420),O,5)
svg("regions9",1100,860,b)
# directions: "dirs-all" for the packet, a/b/c with fewer arrows for the screen -------
FX,SX,TX_=330,850,1290
def two(x1,y1,x2,y2,c): return P(f"M{x1} {y1} L{x2} {y2}",w=11,st=c,x=f'marker-start="url(#{MK[c]})" marker-end="url(#{MK[c]})"')
MK={O:"mo",K:"a",G:"mg"}
b0='<defs>'+"".join(f'<marker id="{i}" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="3.6" markerHeight="3.6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{c}"/></marker>' for i,c in (("mo",O),("mg","#8A6A1F"),("mk",K)))+'</defs>'
MK={O:"mo",K:"mk","#8A6A1F":"mg"}; GD="#8A6A1F"
F1=G_(FX,30,.95,front()); F2=f'<g transform="translate({SX},880) rotate(-90)">{side("supine")}</g>'; F3=G_(TX_,30,.95,front())
AR={"sup":two(FX-270,75,FX-270,840,K),"mid":L(FX,4,FX,890,K,5,'stroke-dasharray="20 12"'),"med":two(FX-16,315,FX-178,315,O),"ceph":two(SX+150,75,SX+150,415,K),"ant":two(SX-180,330,SX+48,330,O),
    "prox":two(TX_+160,205,TX_+205,425,GD)+two(TX_+120,540,TX_+108,810,GD)}
SH={"dirs-a":220,"dirs-b":0,"dirs-d":450,"dirs-c":-520}
for name,fig_,ar in (("dirs-all",F1+F2+F3,AR),("dirs-a",F1+F2,("sup","ceph")),("dirs-b",F2,("ant",)),("dirs-d",F1,("mid","med")),("dirs-c",F3,("prox",))):
    svg(name,1560,940,b0+f'<g transform="translate({SH.get(name,0)},0)">'+fig_+"".join(AR[k] for k in ar)+"</g>")
# 10 planes ------------------------------------------------------------
# Each figure stands in a glass sheet. dep = one step toward the back, drawn up and to the right.
def sheet(pts,fill=O): return f'<polygon points="{" ".join(f"{x},{y}" for x,y in pts)}" fill="{fill}" fill-opacity=".20" stroke="{fill}" stroke-width="5" stroke-linejoin="round"/>'
fig=front(); b=""
def level(y,t):
    back=[(-165,y+t),(165,y-t),(225,y-t-58),(-105,y+t-58)]; near=[(-165,y+t),(165,y-t),(105,y-t+58),(-225,y+t+58)]
    return sheet(back)+fig+sheet(near)
def sag(x): return sheet([(x,-14),(x+95,-84),(x+95,850),(x,920)])+fig+sheet([(x,-14),(x-95,56),(x-95,990),(x,920)])
P5=[sheet([(-225,-30),(225,-30),(225,915),(-225,915)])+fig, level(330,0), level(330,-105), sag(0), sag(62)]
for i,p in enumerate(P5): b+=G_(154+i*298,66,.58,p)
svg("planes",1500,740,b)

# black and white copies for the packet: each part gets its own tone or pattern ----
WH="#ffffff"; MID="#8E8E90"; DK="#4A4A4C"; LT="#D2D2D4"
bw("levels",{"#D98F7F":"#9A9A9C","#F3DDD6":WH,"#E9C9BF":"#C4C4C6","#CFC3BD":"hatch","#CDD6DF":"fine","#B4584A":K},[("muscle layer in red","muscle layer in gray")])
bw("planes",{})
bw("directions2",{"#E8C7A6":"hatch","#F6E3A8":WH,"#B4584A":"#6E6E70","#F3E0D8":WH,"#F7F1E2":WH,"#E9C98F":LT})
bw("mediastinum-side",{"#F0E6D2":WH,"#B4584A":K,"#E9C9BF":LT})
CAV={cavities.DORSAL:DK,cavities.LUNG:"dots",cavities.VENTRAL:"cross",cavities.HEART:MID,cavities.ABD:"hatch",cavities.PELV:"#B4B4B6","#F5EFE2":WH}
bw("cavities",CAV)
def two_line(name):
    """The visceral layer prints as a double line, the parietal layer as one solid line."""
    import re
    s=open(name+".svg.html").read()
    return [(m,m.replace('stroke-width="8"','stroke-width="13"').replace(cavities.GOLD_,K)+m.replace('stroke-width="8"','stroke-width="6"').replace(cavities.GOLD_,WH)) for m in set(re.findall(r'<path [^>]*stroke="'+cavities.GOLD_+r'"[^>]*/>',s))]
SER={cavities.WALL:"hatch",cavities.FLUID:"dots",cavities.ORG:LT,"#C98A78":DK,"#F5EFE2":WH}
bw("serous",SER,two_line("serous"),halo=True); bw("peritoneum",SER,two_line("peritoneum"),halo=True)

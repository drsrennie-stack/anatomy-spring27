from PIL import Image, ImageDraw, ImageFont
import glob,os
R=[p for p in glob.glob('/usr/share/fonts/**/LiberationSans-Regular.ttf',recursive=True)][0]
B=R.replace('Regular','Bold')
A='/home/user/lec/neuro/atlas/atlas-%03d.jpg'; O='/home/user/lec/neuro/fixed/atlas-%03d.jpg'
# (img, box x0,y0,x1,y1, text, size, bold)
P={
 9:[((1370,176,1780,214),"Function:  Primary Somatosensory Cortex",24,0)],
 22:[((1328,678,1600,720),"Cerebral Aqueduct",31,1),((1342,608,1600,650),"(Crus Cerebri)",31,1)],
 17:[((40,755,530,800),"6. Median aperture; lateral",38,0),((1253,650,1660,698),"4. Cerebral Aqueduct",38,0),((1360,423,1900,472),"2. Interventricular Foramen",38,0)],
 18:[((1492,303,1720,352),"Foramen",38,0),((1453,583,1870,632),"4. Cerebral Aqueduct",38,0),((303,790,800,840),"6. Median aperture; lateral",38,0)],
 3:[((770,208,1045,240),"Falx cerebri sits in here",22,0)],
 23:[((1487,324,1685,362),"Falx Cerebri",28,1)],
 24:[((64,896,335,936),"Falx Cerebri (Cut)",28,1)],
}
for n,edits in P.items():
    im=Image.open(A%n).convert('RGB'); d=ImageDraw.Draw(im)
    for (x0,y0,x1,y1),t,s,b in edits:
        d.rectangle((x0,y0,x1,y1),fill='white')
        f=ImageFont.truetype(B if b else R,s)
        bb=d.textbbox((0,0),t,font=f); h=bb[3]-bb[1]
        d.text((x0+5,(y0+y1)/2-h/2-bb[1]),t,font=f,fill='black')
    im.save(O%n,quality=93)
for p in glob.glob('/home/user/lec/neuro/atlas/*.jpg'):
    q=p.replace('/atlas/','/fixed/')
    if not os.path.exists(q): Image.open(p).save(q,quality=93)
print('ok')

"""Small SVG helpers shared by the lesson figure scripts (l01-figures/draw.py, l02-figures/draw.py)."""
import math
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


def hand(name, w, h, body, text=""):
    """A drawing with a slight hand wobble."""
    f = ('<filter id="hand" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.014" numOctaves="2" seed="4"/>'
         '<feDisplacementMap in="SourceGraphic" scale="7" xChannelSelector="R" yChannelSelector="G"/></filter>')
    svg(name, w, h, f'<defs>{f}</defs><g filter="url(#hand)">{body}</g>{text}')


def AR(x1, y1, x2, y2, w=4, st=K, h=15):
    a = math.atan2(y2 - y1, x2 - x1)
    return (P(f"M{x1} {y1}L{x2} {y2}", w=w, st=st)
            + P(f"M{x2 - h * math.cos(a - .5):.1f} {y2 - h * math.sin(a - .5):.1f}L{x2} {y2}L{x2 - h * math.cos(a + .5):.1f} {y2 - h * math.sin(a + .5):.1f}", w=w, st=st))


def node(x, y, w, h, fill="#fff"):
    """An empty mind map box to write in."""
    return P(f"M{x+22} {y} H{x+w-22} C{x+w} {y} {x+w} {y+h} {x+w-22} {y+h} H{x+22} C{x} {y+h} {x} {y} {x+22} {y} Z", fill, w=4)

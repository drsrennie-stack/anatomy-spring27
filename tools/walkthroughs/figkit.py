"""Small SVG helpers shared by the lesson figure scripts (l01-figures/draw.py, l02-figures/draw.py)."""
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

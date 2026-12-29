"""True black and white copies of finished figures for the printed packets.
bw(name, {color: tone or pattern}) reads name.svg.html and writes name-bw.svg.html, so parts that differ only by color on screen differ by pattern on paper.
Patterns: dots, fine, hatch, cross. Call it after svg(name, ...); node ../shot.js renders both."""
import re

INK = "#1B1B1D"
_dot = lambda i, w, r, a, b: f'<pattern id="{i}" width="{w}" height="{w}" patternUnits="userSpaceOnUse"><rect width="{w}" height="{w}" fill="#fff"/><circle cx="{a}" cy="{a}" r="{r}" fill="{INK}"/><circle cx="{b}" cy="{b}" r="{r}" fill="{INK}"/></pattern>'
_line = lambda i, w, s, more="": f'<pattern id="{i}" width="{w}" height="{w}" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="{w}" height="{w}" fill="#fff"/><path d="M0 0V{w}{more}" stroke="{INK}" stroke-width="{s}"/></pattern>'
PATS = {"dots": _dot("dots", 24, 2.2, 6, 18), "fine": _dot("fine", 11, 1.5, 3, 8.5), "hatch": _line("hatch", 13, 3.4), "cross": _line("cross", 13, 3.4, "M0 0H13")}
HALO = "<style>text{paint-order:stroke;stroke:#fff;stroke-width:9px;stroke-linejoin:round}</style>"


def bw(name, tones, subs=(), halo=False):
    s = open(name + ".svg.html").read()
    for a, b in subs:
        assert a in s, (name, a)
        s = s.replace(a, b)
    t = {"#8B3A2E": INK, **{k.upper(): (f"url(#{v})" if v in PATS else v) for k, v in tones.items()}}
    s = re.sub(r"#[0-9A-Fa-f]{6}", lambda m: t.get(m.group(0).upper(), m.group(0)), s)
    left = sorted({c for c in re.findall(r"#[0-9A-Fa-f]{6}", s) if max(int(c[i:i + 2], 16) for i in (1, 3, 5)) - min(int(c[i:i + 2], 16) for i in (1, 3, 5)) > 12})
    assert not left, (name, "still in color", left)
    s = s.replace("<defs>", "<defs>" + "".join(PATS.values()) + (HALO if halo else ""), 1)
    open(name + "-bw.svg.html", "w").write(s)

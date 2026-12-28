"""Colored circle icons for the Canvas week pages, matching the Learning Guide (PR 10).
Canvas strips inline <svg>, so each circle is its own .svg file, uploaded to Canvas Files.
Run: python3 canvas/build_circle_icons.py -> canvas/circle-icons/<type>-<icon>.svg"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "circle-icons")
# circle colors by type of resource (same as learning-guide.html): (fill, icon stroke)
TYPES = {"vid": ("#1B1B1D", "#FFFFFF"), "rd": ("#8B3A2E", "#FFFFFF"), "cls": ("#C9A14A", "#1B1B1D"),
         "rec": ("#7A5B22", "#FFFFFF"), "lab": ("#3A5F8F", "#FFFFFF"), "exm": ("#5B3557", "#FFFFFF"),
         "hlp": ("#FFFFFF", "#3A3A3E")}
IC = {
    "cam": '<rect x="3" y="7" width="13" height="11" rx="2"/><path d="M16 11l5-3v9l-5-3z"/>',
    "clip": '<rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4V3h6v1M9 11h6M9 15h4"/>',
    "pen": '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13 7l4 4"/>',
    "list": '<path d="M9 6h11M9 12h11M9 18h11M4.5 6h.01M4.5 12h.01M4.5 18h.01"/>',
    "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
    "cal": '<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M9 3v4M15 3v4M8 14h3"/>',
    "book": '<path d="M4 5a2 2 0 0 1 2-2h13v15H6a2 2 0 0 0-2 2z"/><path d="M4 20a2 2 0 0 0 2 1h13v-3"/>',
    "people": '<circle cx="9" cy="8" r="3"/><path d="M3 20a6 6 0 0 1 12 0M16 4a3 3 0 0 1 0 6M21 20a6 6 0 0 0-3.5-5.4"/>',
    "screen": '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>',
    "lens": '<circle cx="11" cy="11" r="6"/><path d="M20 20l-4.5-4.5"/>',
    "task": '<path d="M9 11l2 2 4-4"/><rect x="4" y="4" width="16" height="16" rx="2"/>',
    "check": '<circle cx="12" cy="12" r="9"/><path d="M8 12.5l3 3 5-6"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
    "help": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="4"/><path d="M5.6 5.6l3.6 3.6M14.8 14.8l3.6 3.6M18.4 5.6l-3.6 3.6M9.2 14.8l-3.6 3.6"/>',
    "cards": '<rect x="3" y="7" width="13" height="13" rx="2"/><path d="M8 4h11a2 2 0 0 1 2 2v11"/>',
    "game": '<rect x="3" y="8" width="18" height="10" rx="4"/><path d="M8 11v4M6 13h4M15.5 12h.01M18 14h.01"/>',
    "map": '<path d="M9 4L3 6v14l6-2 6 2 6-2V4l-6 2z"/><path d="M9 4v14M15 6v14"/>',
    "loop": '<path d="M4 12a8 8 0 0 1 14-5.3L20 9M20 4v5h-5M20 12a8 8 0 0 1-14 5.3L4 15M4 20v-5h5"/>',
    "table": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 10h18M9 10v10"/>',
    "steps": '<path d="M4 20h5v-5h5v-5h6"/>',
    "print": '<path d="M7 9V3h10v6M7 17H5a2 2 0 0 1-2-2v-4a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v4a2 2 0 0 1-2 2h-2"/><rect x="7" y="14" width="10" height="7"/>',
}
# every (type, icon) pair the week pages use
USED = [("vid", "cam"), ("cls", "clip"), ("rec", "pen"), ("exm", "list"), ("exm", "target"), ("rd", "cal"),
        ("rd", "book"), ("rd", "people"), ("rd", "screen"), ("lab", "clip"), ("lab", "lens"), ("lab", "task"),
        ("lab", "check"), ("lab", "list"), ("hlp", "mail"), ("hlp", "people"), ("hlp", "help"), ("rec", "cards"),
        ("rec", "game"), ("lab", "map"), ("lab", "loop"), ("lab", "table"), ("exm", "clip"), ("exm", "steps"),
        ("exm", "bars"), ("cls", "print")]
IC["bars"] = '<path d="M5 20V10M12 20V4M19 20v-7"/>'


def svg(t, i):
    fill, ink = TYPES[t]
    ring = "#3A3A3E" if t == "hlp" else fill
    rw = 2 if t == "hlp" else 1
    inner = (f'<circle cx="22" cy="22" r="{20 if t == "hlp" else 17}" fill="{fill}"/>' if t != "hlp" else '<circle cx="22" cy="22" r="20" fill="#FFFFFF"/>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="44" height="44" viewBox="0 0 44 44">'
            f'<circle cx="22" cy="22" r="{21 - rw / 2}" fill="none" stroke="{ring}" stroke-width="{rw}"/>{inner}'
            f'<g transform="translate(11 11) scale(0.917)" fill="none" stroke="{ink}" stroke-width="1.9" '
            f'stroke-linecap="round" stroke-linejoin="round">{IC[i]}</g></svg>')


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for t, i in USED:
        open(os.path.join(OUT, f"{t}-{i}.svg"), "w").write(svg(t, i))
    print("ok", len(USED))

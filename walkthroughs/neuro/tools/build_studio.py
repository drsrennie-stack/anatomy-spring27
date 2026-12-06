"""Build a recording studio page per video: slide image + teleprompter, one take per slide, Space marks the next line.
usage: python3 build_studio.py N [N ...]  -> studio/Neuro-Studio-Video-N.html"""
import os, sys, io, json, base64, html
from PIL import Image
from playwright.sync_api import sync_playwright
import script, nframes
OUT = "/home/user/lec/neuro/studio"; os.makedirs(OUT, exist_ok=True)

def frames(n, page):
    v = script.VIDEOS[n - 1]; base, vtitle, deck, _ = v
    groups, last = [], None
    for b in script.beats(v):
        sl = b["slide"].replace(" (answer)", "")
        if b["frame"][0] == "board":
            img = None  # whiteboard: show the finished drawing note instead
        else:
            page.set_content(nframes.render_frame(deck, b["frame"], vtitle, ""), wait_until="networkidle"); page.wait_for_timeout(80)
            im = Image.open(io.BytesIO(page.screenshot())).convert("RGB").resize((960, 540), Image.LANCZOS)
            buf = io.BytesIO(); im.save(buf, "JPEG", quality=72); img = "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()
        fr = b["frame"]; nice = fr[2] if fr[0] == "photo" else fr[1] if fr[0] == "cards" else "Whiteboard" if fr[0] == "board" else "Title card"
        if sl != last: groups.append({"id": f"v{n}-g{len(groups)+1:02d}", "slide": nice, "beats": []}); last = sl
        groups[-1]["beats"].append({"id": b["id"], "text": " ".join(b["say"]), "img": img})
    return vtitle, groups

PAGE = open(os.path.join(os.path.dirname(__file__), "studio_template.html")).read()

if __name__ == "__main__":
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path="/opt/pw-browsers/chromium")
        pg = br.new_page(viewport={"width": 1920, "height": 1080})
        for n in map(int, sys.argv[1:]):
            vtitle, groups = frames(n, pg)
            data = json.dumps({"video": n, "title": vtitle, "groups": groups})
            out = f"{OUT}/Neuro-Studio-Video-{n}.html"
            open(out, "w").write(PAGE.replace("__TITLE__", html.escape(vtitle)).replace("__N__", str(n)).replace("/*__DATA__*/null", data))
            print(out, round(os.path.getsize(out) / 1e6, 1), "MB", len(groups), "slides")
        br.close()

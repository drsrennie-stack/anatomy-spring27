import sys, json, os
from playwright.sync_api import sync_playwright
W = "/home/user/lec/neuro/motion/work"; FPS = 24
tl = json.load(open(f"{W}/tl.json"))["TL"]
html = open("/home/user/lec/neuro/motion/sample.html").read().replace("/*__TL__*/null", json.dumps(tl))
open(f"{W}/page.html", "w").write(html)
mode = sys.argv[1]
with sync_playwright() as p:
    br = p.chromium.launch(executable_path="/opt/pw-browsers/chromium")
    pg = br.new_page(viewport={"width": 1920, "height": 1080})
    pg.on("pageerror", lambda e: print("ERR", e))
    pg.goto(f"file://{W}/page.html"); pg.wait_for_timeout(1500)
    if mode == "test":
        for t in map(float, sys.argv[2:]):
            pg.evaluate(f"render({t})"); pg.screenshot(path=f"/tmp/m{t}.png")
    else:
        a, b = int(sys.argv[2]), int(sys.argv[3]); os.makedirs(f"{W}/f", exist_ok=True)
        for i in range(a, b):
            pg.evaluate(f"render({i / FPS})"); pg.screenshot(path=f"{W}/f/{i:06d}.jpg", type="jpeg", quality=88)
    br.close()

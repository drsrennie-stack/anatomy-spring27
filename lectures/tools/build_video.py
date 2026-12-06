"""Build one narrated video per L01 competency.
usage: python3 build_video.py [n ...]   (default: all)
Output: out/BIO004-L01-C{n:02d}-<slug>.mp4 (soft captions) + .vtt + transcript."""
import os, re, sys, json, shutil, subprocess, asyncio
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
from playwright.sync_api import sync_playwright
import content_l01 as content, frames

VOICE, SPEED, SR = "af_heart", 0.95, 24000
STATES = "/home/user/lec/states"
OUT = "/home/user/lec/out"
os.makedirs(OUT, exist_ok=True)
K = Kokoro("/tmp/kokoro/kokoro-v1.0.onnx", "/tmp/kokoro/voices-v1.0.bin")

IPA = {
 "calcaneal": "kælkˈeɪniəl", "otic": "ˈoʊɾɪk", "crural": "kɹˈʊɹəl", "olecranal": "oʊlˈɛkɹənəl",
 "mesocolon": "mˌɛzoʊkˈoʊlən", "popliteal": "pɑːplˈɪɾiəl", "duodenum": "dˌuːədˈiːnəm",
 "midsagittal": "mɪdsˈædʒɪɾəl", "mediastinum": "mˌiːdiəstˈaɪnəm", "pleura": "plˈʊɹə",
 "pleural": "plˈʊɹəl", "pleurisy": "plˈʊɹəsi", "peroneal": "pˌɛɹənˈiːəl", "ileum": "ˈɪliəm",
 "jejunum": "dʒədʒˈuːnəm", "azygos": "ˈæzɪɡəs", "parietal": "pəɹˈaɪəɾəl", "acromial": "əkɹˈoʊmiəl",
 "sural": "sˈʊɹəl", "inguinal": "ˈɪŋɡwɪnəl", "coxal": "kˈɑːksəl", "antecubital": "ˌæntɪkjˈuːbɪɾəl",
 "intraperitoneal": "ˌɪntɹəpˌɛɹɪtənˈiːəl", "retroperitoneal": "ɹˌɛtɹoʊpˌɛɹɪtənˈiːəl",
 "peritoneum": "pˌɛɹɪtənˈiːəm", "peritoneal": "pˌɛɹɪtənˈiːəl", "suprarenal": "sˌuːpɹəɹˈiːnəl",
 "phalangeal": "fəlˈændʒiəl", "occipital": "ɑːksˈɪpɪɾəl", "organismal": "ˌɔːɹɡənˈɪzməl",
 "coronal": "kəɹˈoʊnəl", "meninges": "mənˈɪndʒiːz", "epithelial": "ˌɛpɪθˈiːliəl", "serous": "sˈɪɹəs",
 "mediastinal": "mˌiːdiəstˈaɪnəl", "hypogastric": "hˌaɪpəɡˈæstɹɪk", "phlebotomist": "flɪbˈɑːɾəmɪst", "biopsy": "bˈaɪɑːpsi",
}
WORD = re.compile(r"[A-Za-z]+")

def phonemes(text):
    out, last = [], 0
    for m in WORD.finditer(text):
        w = m.group(0).lower()
        if w in IPA:
            chunk = text[last:m.start()]
            if chunk.strip(): out.append(K.tokenizer.phonemize(chunk, "en-us"))
            out.append(IPA[w]); last = m.end()
    tail = text[last:]
    if tail.strip(): out.append(K.tokenizer.phonemize(tail, "en-us"))
    return " ".join(p.strip() for p in out if p.strip())

def say(text):
    s, sr = K.create(phonemes(text), voice=VOICE, speed=SPEED, lang="en-us", is_phonemes=True)
    return s.astype(np.float32)

def split_sentences(t):
    return [s.strip() for s in re.split(r"(?<=[.?!])\s+", t) if s.strip()]

def beats_for(c):
    """Return list of (frame_id, html_or_state, [sentences], pause_after_seconds)."""
    n, B = c["n"], []
    B.append(("cover", frames.cover(c), [f"Competency {n}. {c['name']}.", "Here is what you should be able to do.", c["statement"]], 0.8))
    for i, (vis, sents) in enumerate(c["teach"]):
        k = vis[0]
        if k == "state": src = ("STATE", vis[1])
        elif k == "points": src = frames.points(c, vis[1], vis[2])
        elif k == "table": src = frames.table(c, vis[1], vis[2], vis[3])
        elif k == "nest": src = frames.nest(c, vis[1], vis[2])
        elif k == "quad": src = frames.quad(c)
        elif k == "grid9": src = frames.grid9(c)
        B.append((f"t{i}", src, sents, 0.7))
    L = "ABCD"
    for qi, q in enumerate(c["questions"]):
        intro = "Now let's practice." if qi == 0 else "Here is the second practice question."
        opts = [f"Choice {L[i]}. {o}" for i, o in enumerate(q["opts"])]
        B.append((f"q{qi}a", frames.question(c, qi, q, "ask"), [intro] + split_sentences(q["stem"]) + opts + ["Pause the video now, and choose your answer."], 3.0))
        B.append((f"q{qi}t", frames.question(c, qi, q, "tip"), ["Here is how to work it."] + split_sentences(q["tip"]), 0.7))
        a = q["ans"]
        B.append((f"q{qi}r{a}", frames.question(c, qi, q, "reveal", a), [f"The correct answer is choice {L[a]}."] + split_sentences(q["why"][a]), 0.7))
        for i in range(4):
            if i == a: continue
            B.append((f"q{qi}r{i}", frames.question(c, qi, q, "reveal", i), [f"Why not choice {L[i]}?"] + split_sentences(q["why"][i]), 0.6))
    nxt = f"Next up is competency {n+1}." if n < 10 else "That completes lecture one. Go back to your note sheet and fill in anything you missed."
    B[-1] = (B[-1][0], B[-1][1], B[-1][2] + [f"That's competency {n}.", nxt], 1.2)
    return B

def vtt_time(t):
    h, r = divmod(t, 3600); m, s = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{s:06.3f}"

def build(c, page):
    n = c["n"]; slug = re.sub(r"[^a-z0-9]+", "-", c["name"].lower()).strip("-")
    base = f"BIO004-L01-C{n:02d}-{slug}"
    work = f"/home/user/lec/work/c{n:02d}"; shutil.rmtree(work, ignore_errors=True); os.makedirs(work)
    B = beats_for(c)
    audio, cues, concat, t = [], [], [], 0.0
    gap = np.zeros(int(0.32 * SR), np.float32)
    transcript = []
    for fid, src, sents, pause in B:
        png = f"{work}/{fid}.png"
        if isinstance(src, tuple):
            shutil.copy(f"{STATES}/{src[1]}.png", png)
        else:
            page.set_content(src, wait_until="networkidle"); page.wait_for_timeout(150)
            page.screenshot(path=png)
        start = t
        for s in sents:
            a = say(s); d = len(a) / SR
            cues.append((t, t + d, s)); audio += [a, gap]; t += d + len(gap) / SR
            transcript.append(s)
        tail = np.zeros(int(pause * SR), np.float32); audio.append(tail); t += pause
        concat.append((png, t - start))
        transcript.append("")
    wav = f"{work}/audio.wav"; sf.write(wav, np.concatenate(audio), SR)
    with open(f"{work}/list.txt", "w") as f:
        for p, d in concat: f.write(f"file '{p}'\nduration {d:.3f}\n")
        f.write(f"file '{concat[-1][0]}'\n")
    vtt = f"{OUT}/{base}.vtt"
    with open(vtt, "w") as f:
        f.write("WEBVTT\n\n")
        for i, (a, b, s) in enumerate(cues, 1): f.write(f"{i}\n{vtt_time(a)} --> {vtt_time(b)}\n{s}\n\n")
    mp4 = f"{OUT}/{base}.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{work}/list.txt", "-i", wav, "-i", vtt,
                    "-map", "0:v", "-map", "1:a", "-map", "2:s", "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-tune", "stillimage",
                    "-crf", "20", "-c:a", "aac", "-b:a", "160k", "-c:s", "mov_text", "-metadata:s:s:0", "language=eng",
                    "-shortest", "-movflags", "+faststart", mp4], check=True)
    open(f"{work}/transcript.txt", "w").write("\n".join(transcript))
    shutil.copy(f"{work}/{B[0][0]}.png", f"{OUT}/{base}-poster.png")
    print(base, f"{t/60:.1f} min", flush=True)
    return dict(n=n, base=base, minutes=round(t / 60, 1), transcript="\n".join(transcript))

if __name__ == "__main__":
    want = [int(x) for x in sys.argv[1:]] or list(range(1, 11))
    meta = {}
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path="/opt/pw-browsers/chromium", args=["--no-sandbox"]); pg = br.new_page(viewport={"width": 1920, "height": 1080})
        for c in content.C:
            if c["n"] in want: meta[c["n"]] = build(c, pg)
        br.close()
    old = json.load(open(f"{OUT}/meta.json")) if os.path.exists(f"{OUT}/meta.json") else {}
    old.update({str(k): v for k, v in meta.items()})
    json.dump(old, open(f"{OUT}/meta.json", "w"), indent=1)

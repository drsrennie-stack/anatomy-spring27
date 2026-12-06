"""Assemble a neuro walkthrough video from her ElevenLabs per-line MP3s.
usage: python3 build_neuro.py AUDIO_DIR N [N ...]   (AUDIO_DIR holds videoN/ID.mp3)
Output: out/<base>.mp4 (soft captions) + .vtt + poster."""
import os, sys, re, shutil, subprocess, json
import numpy as np, soundfile as sf
from playwright.sync_api import sync_playwright
import script, nframes
SR = 44100; OUT = "/home/user/lec/neuro/out"; os.makedirs(OUT, exist_ok=True)

def load(mp3):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", mp3, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32)

def vt(t):
    h, r = divmod(t, 3600); m, s = divmod(r, 60); return f"{int(h):02d}:{int(m):02d}:{s:06.3f}"

def build(n, adir, page):
    v = script.VIDEOS[n - 1]; base, vtitle, deck, _ = v
    B = script.beats(v); work = f"/home/user/lec/neuro/work/v{n}"; shutil.rmtree(work, ignore_errors=True); os.makedirs(work)
    audio, cues, concat, chap, t = [], [], [], [], 0.0
    lead = np.zeros(int(0.25 * SR), np.float32)
    last_slide = None
    for b in B:
        mp3 = f"{adir}/video{n}/{b['id']}.mp3"
        if not os.path.exists(mp3): sys.exit(f"missing {mp3}")
        png = f"{work}/{b['id']}.png"
        if b["frame"][0] == "board": sys.exit("board frames not wired yet")
        page.set_content(nframes.render_frame(deck, b["frame"], vtitle, ""), wait_until="networkidle"); page.wait_for_timeout(120)
        page.screenshot(path=png)
        sl = b["slide"].replace(" (answer)", "")
        if sl != last_slide: chap.append((t, sl)); last_slide = sl
        start = t; a = load(mp3); audio += [lead, a]; t += len(lead) / SR
        d = len(a) / SR; sents = b["say"]; tot = sum(len(s) for s in sents) or 1; c = t
        for s in sents:
            ds = d * len(s) / tot; cues.append((c, c + ds, s)); c += ds
        t += d; p = np.zeros(int(b["pause"] * SR), np.float32); audio.append(p); t += b["pause"]
        concat.append((png, t - start))
    wav = f"{work}/audio.wav"; sf.write(wav, np.concatenate(audio), SR)
    with open(f"{work}/list.txt", "w") as f:
        for p, d in concat: f.write(f"file '{p}'\nduration {d:.3f}\n")
        f.write(f"file '{concat[-1][0]}'\n")
    vtt = f"{OUT}/{base}.vtt"
    with open(vtt, "w") as f:
        f.write("WEBVTT\n\n")
        for i, (a, b2, s) in enumerate(cues, 1): f.write(f"{i}\n{vt(a)} --> {vt(b2)}\n{s}\n\n")
    mp4 = f"{OUT}/{base}.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{work}/list.txt", "-i", wav, "-i", vtt,
                    "-map", "0:v", "-map", "1:a", "-map", "2:s", "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-tune", "stillimage",
                    "-crf", "20", "-c:a", "aac", "-b:a", "160k", "-c:s", "mov_text", "-metadata:s:s:0", "language=eng",
                    "-shortest", "-movflags", "+faststart", mp4], check=True)
    shutil.copy(concat[0][0], f"{OUT}/{base}-poster.png")
    json.dump([(round(a, 1), s) for a, s in chap], open(f"{OUT}/{base}-chapters.json", "w"), indent=0)
    print(base, f"{t/60:.1f} min", flush=True)

if __name__ == "__main__":
    adir = sys.argv[1]
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path="/opt/pw-browsers/chromium")
        pg = br.new_page(viewport={"width": 1920, "height": 1080})
        for n in map(int, sys.argv[2:]): build(n, adir, pg)
        br.close()

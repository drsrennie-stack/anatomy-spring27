"""Assemble a neuro walkthrough video from her ElevenLabs per-line MP3s.
usage: python3 build_neuro.py AUDIO_DIR N [N ...]   (AUDIO_DIR holds videoN/ID.mp3)
Output: out/<base>.mp4 (soft captions) + .vtt + poster."""
import os, sys, re, shutil, subprocess, json
import numpy as np, soundfile as sf
from playwright.sync_api import sync_playwright
import script, nframes
SR = 44100; TEMPO = 1.05; PAUSE = 0.85; OUT = "/home/user/lec/neuro/out"; os.makedirs(OUT, exist_ok=True)

def _dec(mp3, af=None):
    cmd = ["ffmpeg", "-loglevel", "error", "-i", mp3] + (["-af", af] if af else []) + ["-f", "f32le", "-ac", "1", "-ar", str(SR), "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32)

def split_group(mp3, beats):
    """One continuous take per slide -> one clip per beat, cut at the character timestamps.
    Returns [(clip, natural_gap_after)]."""
    meta = json.load(open(mp3[:-4] + ".json")); text = meta["text"]; al = meta.get("alignment") or {}
    a = _dec(mp3, f"atempo={TEMPO}") if TEMPO != 1 else _dec(mp3); dur = len(a) / SR
    st, en = al.get("character_start_times_seconds"), al.get("character_end_times_seconds")
    ok = st and len(al.get("characters", [])) == len(text)
    spans, o = [], 0
    for b in beats:
        n = len(b); s0, s1 = o, o + n - 1
        if ok: t0, t1 = st[s0] / TEMPO, en[s1] / TEMPO
        else: t0, t1 = dur * s0 / len(text), dur * (s1 + 1) / len(text)
        spans.append((t0, t1)); o += n + 2
    out = []
    for k, (t0, t1) in enumerate(spans):
        nxt = spans[k + 1][0] if k + 1 < len(spans) else dur
        c0 = max(0, t0 - 0.05); c1 = min(dur, t1 + 0.12)
        out.append((a[int(c0 * SR): int(c1 * SR)], max(0.0, nxt - t1 - 0.17)))
    return out

def split_studio(webm, marks):
    """Her own take for one slide: cut at the Space-bar marks, trim dead air at each edge."""
    a = _dec(webm); out = []
    for k in range(len(marks) - 1):
        seg = a[int(marks[k] * SR): int(marks[k + 1] * SR)]
        fr = seg[: len(seg) // 441 * 441].reshape(-1, 441) if len(seg) >= 441 else np.zeros((1, 441), np.float32)
        e = np.sqrt((fr ** 2).mean(1)); thr = max(0.008, np.percentile(e, 95) * 0.06)
        v = np.where(e > thr)[0]
        if len(v): seg = seg[max(0, v[0] * 441 - int(.08 * SR)): min(len(seg), (v[-1] + 1) * 441 + int(.18 * SR))]
        out.append((seg, 0.0))
    return out

def vt(t):
    h, r = divmod(t, 3600); m, s = divmod(r, 60); return f"{int(h):02d}:{int(m):02d}:{s:06.3f}"

def build(n, adir, page):
    v = script.VIDEOS[n - 1]; base, vtitle, deck, _ = v
    B = script.beats(v); work = f"/home/user/lec/neuro/work/v{n}"; shutil.rmtree(work, ignore_errors=True); os.makedirs(work)
    audio, cues, concat, chap, t = [], [], [], [], 0.0
    lead = np.zeros(int(0.25 * SR), np.float32)
    last_slide = None
    clips = {}
    tj = f"{adir}/video{n}/takes.json"
    if os.path.exists(tj):
        for gid, tk in json.load(open(tj))["takes"].items():
            for bid, c in zip(tk["beats"], split_studio(f"{adir}/video{n}/{gid}.webm", tk["marks"])): clips[bid] = c
    groups = [] if clips else json.load(open(f"{adir}/../groups.json"))[f"video{n}"]["groups"]
    for g in groups:
        mp3 = f"{adir}/video{n}/{g['id']}.mp3"
        if not os.path.exists(mp3): sys.exit(f"missing {mp3}")
        for bt, c in zip(g["beats"], split_group(mp3, [x["tts"] for x in g["beats"]])): clips[bt["id"]] = c
    for b in B:
        png = f"{work}/{b['id']}.png"
        if b["frame"][0] == "board": sys.exit("board frames not wired yet")
        page.set_content(nframes.render_frame(deck, b["frame"], vtitle, ""), wait_until="networkidle"); page.wait_for_timeout(120)
        page.screenshot(path=png)
        sl = b["slide"].replace(" (answer)", "")
        if sl != last_slide: chap.append((t, sl)); last_slide = sl
        if b["id"] not in clips: sys.exit(f"no recording for {b['id']} ({b['slide']})")
        start = t; a, gap = clips[b["id"]]
        if not chap or chap[-1][0] == start: audio.append(lead); t += len(lead) / SR
        audio.append(a)
        d = len(a) / SR; sents = b["say"]; tot = sum(len(s) for s in sents) or 1; c = t
        for s in sents:
            ds = d * len(s) / tot; cues.append((c, c + ds, s)); c += ds
        t += d; p = np.zeros(int(max(b["pause"] * PAUSE, gap) * SR), np.float32); audio.append(p); t += len(p) / SR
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

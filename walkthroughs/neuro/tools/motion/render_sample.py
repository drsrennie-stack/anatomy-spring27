import sys, os, json, subprocess, numpy as np, soundfile as sf
sys.path.insert(0, "/home/user/lec/neuro")
import script
SR = 44100; FPS = 24; W = "/home/user/lec/neuro/motion/work"; os.makedirs(W, exist_ok=True)
def dec(p):
    r = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", p, "-af", "atempo=1.05", "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
    a = np.frombuffer(r, np.float32); i = np.where(np.abs(a) > 0.012)[0]
    return a[max(0, i[0] - 1300): i[-1] + 3500] if len(i) else a
B = [b for b in script.beats(script.VIDEOS[0]) if b["id"].startswith(("NT00", "NT01", "NT02"))]
audio, TL, cues, t = [], [], [], 0.0
for b in B:
    a = dec(f"/tmp/voice/audio/video1/{b['id']}.mp3"); st = t
    lead = np.zeros(int(0.3 * SR), np.float32); audio += [lead, a]; t += len(lead) / SR
    d = len(a) / SR; tot = sum(len(s) for s in b["say"]); c = t
    for s in b["say"]: ds = d * len(s) / tot; cues.append((c, c + ds, s)); c += ds
    t += d; pz = b["pause"] * 0.85 + (1.2 if b["id"].endswith("title") else 0); p = np.zeros(int(pz * SR), np.float32); audio.append(p); t += pz
    TL.append({"id": b["id"], "start": st, "end": t})
sf.write(f"{W}/audio.wav", np.concatenate(audio), SR)
json.dump({"TL": TL, "cues": cues}, open(f"{W}/tl.json", "w"))
print(round(t, 1), "s", len(TL), "beats")

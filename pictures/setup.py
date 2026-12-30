"""Draws pictures/setup.png: how the test script and the local Qwen worker talk, with a real request. Needs rsvg-convert."""
import base64, json, pathlib, subprocess
R = pathlib.Path(__file__).resolve().parents[1]; W = json.load(open(R / "data/walk46/walk.json")); x = W["visits"][4]
ks = [0, W["visits"][3]["frames"][-1], x["frames"][-1]]; ts = lambda s: "%d:%02d" % (int(s) // 60, int(s) % 60)
o, ink, sec = [], "#ffffff", "#d6d6d6"
def box(x, y, w, h, fill="#242424"): o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}" stroke="#474747" stroke-width="1.5"/>')
def text(x, y, s, size=19, color=ink, bold=0, mid=0): o.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{700 if bold else 400}"' + (' text-anchor="middle"' if mid else "") + f'>{s}</text>')
def arrow(d): o.append(f'<path d="{d}" stroke="{sec}" stroke-width="2.5" fill="none" marker-end="url(#a)"/>')
box(40, 40, 320, 420); text(64, 84, "Orchestrator", 25, bold=1); text(64, 112, "remember.py, plain Python", 18, sec)
for i, s in enumerate(["1. Lists pictures and times", "2. Adds one question", "3. Sends the request", "4. Checks the answer", "5. Asks the next question"]): text(64, 166 + 38 * i, s)
box(1080, 40, 340, 420); text(1104, 84, "Local Qwen worker", 25, bold=1); text(1104, 112, "llama-server, one RTX 5090", 18, sec)
for i, s in enumerate(["Reads each picture from disk", "Picture reader: 108 tokens each", "Qwen4 35B, 4-bit:", "normal or LastKV"]): text(1104, 166 + [0, 38, 90, 116][i], s)
for i, s in enumerate(["Keeps the walk in GPU", "memory, so each later", "question reads only itself"]): text(1104, 336 + 27 * i, s, 18, sec)
box(440, 40, 560, 300, "#1f2a36"); text(464, 76, "Request", 21, bold=1); text(562, 76, "JSON over HTTP, localhost:8099", 17, sec)
for i, k in enumerate(ks):
    X = 464 + 174 * i + 4; b = base64.b64encode((R / f"data/walk46/f/{k:05d}.jpg").read_bytes()).decode()
    o.append(f'<image x="{X}" y="120" width="160" height="120" href="data:image/jpeg;base64,{b}"/>'); text(X, 110, ts(W["frames"][k]), 17)
    if i < 2: text(X + 167, 185, "…", 18, sec, mid=1)
text(464, 270, "… 240 pictures, one every 2 seconds (0.5 Hz)", 17, sec)
text(464, 300, "“Which three things were on table 5", 18); text(464, 324, "the first time you stopped there?”", 18)
box(440, 380, 560, 80, "#1f2a36"); text(464, 414, "Reply", 21, bold=1); text(464, 442, "“broccoli, apple, tomato”", 18)
arrow("M362 190H436"); arrow("M1002 190H1076"); arrow("M1078 420H1004"); arrow("M438 420H364")
svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1460 500" font-family="Inter, Helvetica, Arial, sans-serif"><defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 10 5 0 10z" fill="{sec}"/></marker></defs><rect width="1460" height="500" fill="#191919"/>' + "".join(o) + "</svg>"
subprocess.run(["rsvg-convert", "-w", "1825", "-o", str(R / "pictures/setup.png")], input=svg.encode(), check=True); print([ts(W["frames"][k]) for k in ks], x["table"], x["objects"])

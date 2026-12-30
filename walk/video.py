"""Video of X2 walking past a few tables of the recorded walk, head-camera pictures in the corner (one every 2 s, as the model gets them).
  video.py WALK.npz WALKDIR FIRST_VISIT LAST_VISIT OUT.mp4       (WALKDIR: where film.py wrote walk.json)
CARPET=carpet_plain.png gives the calmer floor of the video in the README; the test pictures have the patterned one."""
import json, os, subprocess, sys, numpy as np, film, render as R, mujoco
from PIL import Image, ImageDraw, ImageFont
a, b, out = int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]; FPS = 25
w = np.load(sys.argv[1]); W = json.load(open(sys.argv[2] + "/walk.json")); V = W["visits"]; n = int(w["tables"]); q, t = w["qpos"], w["t"]
F = R.Film(n, list(film.ONCE) + list(film.OFTEN), size=(1280, 720)); eye = mujoco.Renderer(F.m, 288, 384)
def layout(cur):                                       # what stands where once table `cur` is next: same rule as film.py
    lay = {i: [] for i in range(n)}
    for y in V[max(0, cur + 3 - n):cur + 4]:
        for tb in lay: lay[tb] = [o for o in lay[tb] if o not in y["objects"]]
        lay[y["table"] - 1] = y["objects"]
    return lay
leave = np.array([x["leave"] for x in V]); T = np.arange(V[a]["facing"] - 1.5, V[b]["leave"], 1 / FPS)
root = np.array([q[min(np.searchsorted(t, x), len(q) - 1), :2] for x in T]); k = np.hanning(51); k /= k.sum()     # steady camera
root = np.stack([np.convolve(np.pad(root[:, i], 25, mode="edge"), k, "valid") for i in (0, 1)], 1)
h = F.tables[V[a]["table"] - 1][2]; f = np.array([np.cos(h), np.sin(h)]); font = lambda s, z: ImageFont.load_default(z)
c = mujoco.MjvCamera(); c.type = mujoco.mjtCamera.mjCAMERA_FREE; c.azimuth = np.degrees(h) + 58; c.distance = 3.0; c.elevation = -20
p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1280x720", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "19", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
cur, shown, ins = -1, -1, None
for j, tt in enumerate(T):
    x = int(np.searchsorted(leave, tt))
    if x != cur: F.lay(layout(x)); cur = x
    ft = W["frames"]; s = max(0, int(np.searchsorted(ft, tt, side="right")) - 1)
    if s != shown:                                     # the newest picture the model would have
        F.d.qpos[:q.shape[1]] = q[min(np.searchsorted(t, ft[s]), len(q) - 1)]; mujoco.mj_forward(F.m, F.d); eye.update_scene(F.d, "eye", F.opt); ins = Image.fromarray(eye.render()); shown = s
    c.lookat[:] = [*(root[j] + f * .35), .8]; im = F.shot(q[min(np.searchsorted(t, tt), len(q) - 1)], c)
    d = ImageDraw.Draw(im); d.rounded_rectangle([868, 16, 1264, 352], 10, fill="#191919"); im.paste(ins, (874, 22))
    d.text((880, 318), "Head camera", font=font("SemiBold", 20), fill="#efefef"); m = int(ft[s]); d.text((1254, 318), f"{m//60}:{m%60:02d}", font=font("SemiBold", 20), fill="#efefef", anchor="ra")
    p.stdin.write(im.tobytes())
p.stdin.close(); print("frames", len(T), "seconds", len(T) / FPS, "rc", p.wait(), [(y["table"], y["objects"]) for y in V[a:b + 1]])

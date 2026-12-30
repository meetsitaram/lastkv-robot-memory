"""Outside view of X2 at every stop of the recorded walk that TABLES.md shows, from the same scene, robot poses and objects.
  stops.py WALK.npz WALKDIR OUTDIR [VISIT ...]       (WALKDIR: where film.py wrote walk.json; without visits: the ones in results/)
Also films each stop through the head camera again and compares it with the saved picture, to be sure the scene is the same one.
CARPET=carpet_plain.png gives the calmer floor of the pictures in TABLES.md. The test pictures have the patterned one, so compare without it."""
import json, pathlib, sys, numpy as np, film, render as R, mujoco
from PIL import Image
AZ, DIST, ELEV = 40, 2.2, -35                        # degrees from the table's direction, metres, degrees
w = np.load(sys.argv[1]); D = pathlib.Path(sys.argv[2]); out = pathlib.Path(sys.argv[3]); out.mkdir(parents=True, exist_ok=True)
W = json.load(open(D / "walk.json")); V = W["visits"]; n = int(w["tables"]); q, t = w["qpos"], w["t"]; ft = np.array(W["frames"])
res = pathlib.Path(__file__).resolve().parents[1] / "results/sweep-lastkv-47.5.jsonl"
want = [int(a) for a in sys.argv[4:]] or sorted({json.loads(l)["visit"] for l in open(res)})
F = R.Film(n, list(film.ONCE) + list(film.OFTEN), size=(640, 480)); eye = mujoco.Renderer(F.m, 288, 384); diff = {}
pose = lambda s: q[min(np.searchsorted(t, s), len(q) - 1)]
for v in want:
    x = V[v]; lay = {i: [] for i in range(n)}          # what stood where at that moment: same rule as film.py
    for y in V[max(0, v + 3 - n):v + 4]:
        for tb in lay: lay[tb] = [o for o in lay[tb] if o not in y["objects"]]
        lay[y["table"] - 1] = y["objects"]
    assert lay[x["table"] - 1] == x["objects"]; F.lay(lay)
    k = int(np.argmin(abs(ft - (x["facing"] + x["leave"]) / 2)))                # the picture TABLES.md shows
    F.d.qpos[:q.shape[1]] = pose(ft[k]); mujoco.mj_forward(F.m, F.d); eye.update_scene(F.d, "eye", F.opt)
    diff[v] = float(np.abs(eye.render().astype(float) - np.asarray(Image.open(D / f"f/{k:05d}.jpg"), float)).mean())
    pos, _, h = F.tables[x["table"] - 1]; c = mujoco.MjvCamera(); c.type = mujoco.mjtCamera.mjCAMERA_FREE
    c.lookat[:] = [*(.6 * np.array(pos) + .4 * pose(ft[k])[:2]), .82]; c.azimuth = np.degrees(h) + AZ; c.distance = DIST; c.elevation = ELEV
    F.shot(pose(ft[k]), c).save(out / f"{k:05d}.jpg", quality=86)
print(len(want), "stops; head camera against the saved picture, mean difference per pixel (of 255): worst", round(max(diff.values()), 2), "at visit", max(diff, key=diff.get))

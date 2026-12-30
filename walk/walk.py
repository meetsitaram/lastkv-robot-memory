"""X2 walks a square ring of tables in MuJoCo with x2-perception's ACP policy, full physics, CPU.
Stops at every table and turns to face it. Saves joint positions at 25 Hz; pictures are rendered afterwards (render.py).
  walk.py OUT.npz [--tables 40] [--stops 320] [--first 0] [--look 3]
Needs x2-perception (X2_PERCEPTION, default: next to this repo) and its published policy (ACP_HANDOVER_DIR), see walk/README.md."""
import argparse, math, os, sys, time, pathlib
HERE = pathlib.Path(__file__).resolve().parent
X2P = pathlib.Path(os.environ.get("X2_PERCEPTION", HERE.parents[1] / "x2-perception")).resolve()
os.environ.setdefault("ACP_HANDOVER_DIR", str(HERE / "out/policy"))
os.environ.setdefault("X2_EXCLUDE_PAIRS", "hip"); os.environ.setdefault("ACP_GOAL_R", "0.2"); os.environ.setdefault("ACP_LOOKAHEAD", "0.3")
sys.dont_write_bytecode = True                       # x2-perception is only read
sys.path.insert(0, str(X2P / "eval"))
import mujoco, numpy as np
import x2 as X
from adapters.acp import ACPHandover
from adapters.base import Command, View

SPACING, STAND, TABLE_H = 2.0, 0.85, 0.72            # m: between tables; robot to table centre; table top height
TOP = (0.60, 0.35)                                   # m: half length, half depth of a table top

def ring(n):
    """n tables on the outside of a square loop, walked counter-clockwise. -> [(table xy, stand xy, heading facing the table)]"""
    k = n // 4; half = (k - 1) * SPACING / 2; r = half + 1.5; out = []
    for side in range(4):
        a = side * math.pi / 2; c, s = math.cos(a), math.sin(a)
        rot = lambda x, y: (c * x - s * y, s * x + c * y)
        for i in range(k):
            x = -half + i * SPACING
            out.append((rot(x, -(r + STAND)), rot(x, -r), a - math.pi / 2))
    return out

def add_tables(spec, tables):
    spec.geom("terrain").size = [60, 60, 0.1]
    for i, (t, _, h) in enumerate(tables):
        q = [math.cos((h + math.pi / 2) / 2), 0, 0, math.sin((h + math.pi / 2) / 2)]
        g = spec.worldbody.add_geom(name="top_%d" % i, type=mujoco.mjtGeom.mjGEOM_BOX, size=[TOP[0], TOP[1], 0.02],
                                    pos=[t[0], t[1], TABLE_H - 0.02], quat=q, rgba=[.42, .33, .26, 1])
        g.group, g.contype, g.conaffinity = 5, 1, 1

class Env:
    def __init__(self, n):
        self.tables = ring(n); self.ad = ACPHandover()
        import json
        names = X.joint_names_of(X.robot_dir() / "mjcf/x2_ultra.xml") if hasattr(X, "joint_names_of") else None
        self.x = X.build(None, self.ad.plant(self.ad.joints), dress=lambda s: add_tables(s, self.tables))
        self.m = self.x.model; self.d = mujoco.MjData(self.m); self.view = View(self.x, self.d, None)
    def start(self, xy, yaw):
        d, x = self.d, self.x; mujoco.mj_resetData(self.m, d)
        d.qpos[:3] = [*xy, 1.0]; d.qpos[3:7] = [math.cos(yaw / 2), 0, 0, math.sin(yaw / 2)]
        d.qpos[x.qadr] = x.plant["default_q"]; mujoco.mj_forward(self.m, d)
        d.qpos[2] -= min(d.xpos[b][2] for b in x.foot_ids) - X.SOLE_Z - 0.002; mujoco.mj_forward(self.m, d)
        self.ad.reset(self.view, np.random.default_rng(0))
    def step(self, tgt, heading, hold):
        d = self.d; v = np.asarray(tgt, float) - d.qpos[:2]; dist = float(np.linalg.norm(v)); yaw = X.yaw_of(d.qpos[3:7])
        want = heading if hold else math.atan2(v[1], v[0])
        c = Command(np.asarray(tgt, float), 0.0, heading, hold, np.zeros(3), dist, float(X.wrap(want - yaw)), 0, 1, np.zeros((0, 2)), heading is not None)
        d.ctrl[:] = self.ad.act(self.view, c); self.ad.plan_log.clear()
        for _ in range(8): mujoco.mj_step(self.m, d)
        return dist, abs(X.wrap((heading if heading is not None else yaw) - X.yaw_of(d.qpos[3:7])))

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("out"); ap.add_argument("--tables", type=int, default=40)
    ap.add_argument("--stops", type=int, default=4); ap.add_argument("--first", type=int, default=0); ap.add_argument("--look", type=float, default=3.0)
    a = ap.parse_args(); e = Env(a.tables); T = e.tables; t0 = time.time()
    p, h = T[a.first % len(T)][1:]; e.start(p, h)
    qs, ts, stops, fell, n = [], [], [], False, 0
    def tick(tgt, head, hold):
        global n, fell
        r = e.step(tgt, head, hold); n += 1
        if n % 2 == 0: qs.append(e.d.qpos.astype(np.float32).copy()); ts.append(e.d.time)
        fell = e.d.qpos[2] < 0.45; return r
    for s in range(a.stops):
        i = (a.first + s) % len(T); xy, hd = T[i][1:]
        if s:
            prev = T[(i - 1) % len(T)][1]
            pts = [xy]
            if i % (len(T) // 4) == 0:                     # corner: go round inside it, not through the tables
                pp, q = np.array(prev), np.array(xy); u = np.array([math.cos(T[i-1][2] + math.pi/2), math.sin(T[i-1][2] + math.pi/2)])
                pts = [tuple(pp + u * float((q - pp) @ u)), xy]
            for w in pts:
                k = 0
                while not fell and k < 1500:
                    k += 1
                    if tick(w, None, False)[0] < 0.2: break
        ok = 0; k = 0; arrive = e.d.time; t_face = None
        while not fell and k < 1000:
            k += 1; dist, err = tick(xy, hd, True)
            if err < 0.25 and t_face is None: t_face = e.d.time
            if t_face is not None and e.d.time - t_face >= a.look: break
        stops.append((i, arrive, t_face or -1, e.d.time, float(dist), float(err)))
        print("table %2d  arrive %.1f  facing %.1f  leave %.1f  off by %.2f m, %.0f deg%s" % (i + 1, arrive, t_face or -1, e.d.time, dist, math.degrees(err), "  FELL" if fell else ""), flush=True)
        if fell: break
    np.savez_compressed(a.out, qpos=np.array(qs), t=np.array(ts), stops=np.array(stops), fell=fell, tables=len(T))
    print("walked %.0f s in %.0f s of computing; fell: %s" % (e.d.time, time.time() - t0, fell)); sys.exit(4 if fell else 0)

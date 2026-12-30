"""Puts objects on the tables and films a recorded walk through the X2's head camera. Objects are for looking at only (no contact)."""
import math, os, pathlib, sys
os.environ.setdefault("MUJOCO_GL", "egl")
import walk as W
import mujoco, numpy as np
from PIL import Image, ImageDraw, ImageFont
OUT = pathlib.Path(__file__).resolve().parent / "out"
OBJ = pathlib.Path(os.environ.get("OBJECTS", OUT / "objects")); TEX = OUT / "signs"
CAM_TILT, FOVY = 32, 60                                        # degrees; camera sits in front of the face
def sign(n):
    TEX.mkdir(parents=True, exist_ok=True); p = TEX / f"{n}.png"
    if not p.exists():
        im = Image.new("RGB", (512, 256), "white"); d = ImageDraw.Draw(im); d.rectangle([6, 6, 505, 249], outline="black", width=8)
        d.text((256, 128), str(n), font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 190), fill="black", anchor="mm"); im.save(p)
    return str(p)
class Film:
    def __init__(self, n_tables, names, size=(384, 288)):
        tables = self.tables = W.ring(n_tables); self.names = list(names); ad = W.ACPHandover(); mj = mujoco
        def dress(s):
            W.add_tables(s, tables); s.visual.global_.offwidth, s.visual.global_.offheight = 1280, 960
            s.add_texture(name="fl", type=mj.mjtTexture.mjTEXTURE_2D, file=str(TEX / os.environ.get("CARPET", "carpet.png"))); s.add_material(name="fl", textures=["", "fl"], texrepeat=[.6, .6], texuniform=True, specular=0, shininess=0); s.geom("terrain").material = "fl"
            s.add_texture(name="wood", type=mj.mjtTexture.mjTEXTURE_2D, file=str(TEX / "wood.png")); s.add_material(name="wood", textures=["", "wood"], specular=.15, shininess=.2)
            for i in range(len(tables)):                       # a thin wooden sheet on each table top, grain along its length
                g0 = s.geom(f"top_{i}"); g0.rgba = [.4, .26, .16, 1]
            R = max(abs(v) for t, _, _ in tables for v in t) + 1.0
            for k, col in enumerate([[.75,.83,.9,1],[.9,.84,.7,1],[.78,.88,.76,1],[.9,.78,.78,1]]):
                a = k * math.pi / 2 - math.pi / 2
                g = s.worldbody.add_geom(name=f"room{k}", type=mj.mjtGeom.mjGEOM_BOX, size=[.05, R, 1.4], pos=[R*math.cos(a), R*math.sin(a), 1.4], quat=[math.cos(a/2),0,0,math.sin(a/2)], rgba=col)
                g.contype = g.conaffinity = 0
            for i, (t, _, h) in enumerate(tables):
                f, l = np.array([math.cos(h), math.sin(h)]), np.array([-math.sin(h), math.cos(h)])
                s.add_texture(name=f"s{i}", type=mj.mjtTexture.mjTEXTURE_2D, file=sign(i + 1)); s.add_material(name=f"s{i}", textures=["", f"s{i}"])
                c = np.array(t); v = []
                for sf, sl in ((-1, 1), (-1, -1), (1, -1), (1, 1)): v += [*(c + f * sf * W.TOP[1] + l * sl * W.TOP[0]), W.TABLE_H + .001]
                s.add_mesh(name=f"w{i}", uservert=v, userface=[0,1,2, 0,2,3], usertexcoord=[0,1, 1,1, 1,0, 0,0], inertia=mj.mjtMeshInertia.mjMESH_INERTIA_SHELL)
                g = s.worldbody.add_geom(type=mj.mjtGeom.mjGEOM_MESH, meshname=f"w{i}", material="wood"); g.contype = g.conaffinity = 0
                c = np.array(t) + f * .28; v = []                                       # number plate at the back of the table
                for sy, z in ((1, 0), (-1, 0), (-1, 1), (1, 1)): v += [*(c + l * sy * .13), W.TABLE_H + z * .13]
                m = s.add_mesh(name=f"s{i}", uservert=v, userface=[0,1,2, 0,2,3], usertexcoord=[0,1, 1,1, 1,0, 0,0], inertia=mj.mjtMeshInertia.mjMESH_INERTIA_SHELL)
                g = s.worldbody.add_geom(type=mj.mjtGeom.mjGEOM_MESH, meshname=f"s{i}", material=f"s{i}"); g.contype = g.conaffinity = 0
                for sx in (-1, 1):
                    for sy in (-1, 1):
                        p = np.array(t) + f * sx * .3 + l * sy * .55
                        g = s.worldbody.add_geom(type=mj.mjtGeom.mjGEOM_BOX, size=[.025,.025,W.TABLE_H/2-.02], pos=[*p, W.TABLE_H/2-.02], rgba=[.4,.3,.22,1]); g.contype = g.conaffinity = 0
            for n in self.names:
                o = mj.MjSpec.from_file(str(OBJ / f"{n}.xml"))
                for g in list(o.geoms):
                    if g.group != 2: o.delete(g)
                used = {g.meshname for g in o.geoms}
                for me in list(o.meshes):
                    if me.name not in used: o.delete(me)
                for b in list(o.bodies)[1:]:
                    for j in list(b.joints): o.delete(j)
                b = s.worldbody.add_body(name="obj_" + n, mocap=True, pos=[0, 0, -5]); b.add_frame().attach_body(o.bodies[1], "o_" + n + "_", "")
        eye = math.radians(CAM_TILT)
        cam = dict(name="eye", body="head_pitch_link", pos=[.12, 0, .06], xyaxes=[0, -1, 0, math.sin(eye), 0, math.cos(eye)], fovy=FOVY)
        self.x = W.X.build(None, ad.plant(ad.joints), dress=dress, cameras=[cam]); self.m = self.x.model; self.d = mj.MjData(self.m)
        self.r = mj.Renderer(self.m, size[1], size[0]); self.opt = mj.MjvOption(); self.opt.geomgroup[:] = [1, 1, 1, 0, 1, 1]
        mj.mj_forward(self.m, self.d); self.low = {}
        for n in self.names:                                    # lowest point and footprint, from the drawn mesh
            root = self.m.body("obj_" + n).id; P = []
            for g in range(self.m.ngeom):
                b = self.m.geom_bodyid[g]
                while b and b != root: b = self.m.body_parentid[b]
                if b == root:
                    me = self.m.geom_dataid[g]; a, k = self.m.mesh_vertadr[me], self.m.mesh_vertnum[me]
                    P.append(self.m.mesh_vert[a:a+k] @ self.d.geom_xmat[g].reshape(3,3).T + self.d.geom_xpos[g] - self.d.xpos[root])
            P = np.concatenate(P); self.low[n] = (P.min(0), P.max(0))
    def lay(self, layout):
        """layout: {table index: [object, ...]} left to right as the robot sees them; everything else goes under the floor."""
        self.d.mocap_pos[:] = [0, 0, -5]
        for i, objs in layout.items():
            t, _, h = self.tables[i]; f, l = np.array([math.cos(h), math.sin(h)]), np.array([-math.sin(h), math.cos(h)])
            for n, off in zip(objs, np.linspace(.32, -.32, len(objs))):
                lo, hi = self.low[n]; b = self.m.body_mocapid[self.m.body("obj_" + n).id]; a = h + math.pi + math.pi / 2; c, s = math.cos(a), math.sin(a)
                mid = (lo + hi) / 2; ctr = np.array([c*mid[0]-s*mid[1], s*mid[0]+c*mid[1]])
                self.d.mocap_pos[b] = [*(np.array(t) + l * off - f * .06 - ctr), W.TABLE_H + .002 - lo[2]]; self.d.mocap_quat[b] = [math.cos(a/2),0,0,math.sin(a/2)]
    def shot(self, qpos, cam="eye"):
        self.d.qpos[:len(qpos)] = qpos; mujoco.mj_forward(self.m, self.d); self.r.update_scene(self.d, cam, self.opt); return Image.fromarray(self.r.render())
    def seen(self, n):
        """share of the object's box corners inside the last picture"""
        c = self.d.cam("eye"); R = c.xmat.reshape(3, 3); b = self.d.body("obj_" + n); lo, hi = self.low[n]
        P = np.array([[x, y, z] for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])]) @ b.xmat.reshape(3, 3).T + b.xpos - c.xpos
        P = P @ R; k = math.tan(math.radians(FOVY) / 2); u = P[:, 0] / -P[:, 2] / k / (4 / 3); v = P[:, 1] / -P[:, 2] / k
        return float(np.mean((P[:, 2] < 0) & (abs(u) < 1) & (abs(v) < 1)))

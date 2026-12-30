"""Makes the catalogue of tabletop things from the downloaded packs: right size and weight, resting on z = 0, one file each.

    python objects.py            # OBJECTS_SRC/{robocasa,scanned} -> OBJECTS, only the 53 things the walk uses

Fruit, vegetables and kitchen things: RoboCasa's asset pack (CC BY 4.0). Office and school things: mujoco_scanned_objects (MIT) made from
Google's Scanned Objects (CC BY 4.0). Lengths and weights are typical values set by hand, the packs do not give them.
"""
import collections, concurrent.futures as cf, json, os, shutil, sys, xml.etree.ElementTree as ET
import mujoco, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); SRC, OUT = os.environ.get("OBJECTS_SRC", HERE + "/out/objects_src"), os.environ.get("OBJECTS", HERE + "/out/objects")
# kind: (longest side in m, kg, group)
ROBO = {k: (float(l), float(w), g) for g, t in dict(
    fruit="apple .08 .18, banana .19 .12, kiwi .07 .08, lemon .08 .1, lime .06 .07, mango .11 .3, orange .08 .2, peach .075 .15, pear .10 .18, tangerine .065 .09",
    vegetable="avocado .10 .2, bell_pepper .10 .16, broccoli .14 .3, carrot .18 .08, corn .19 .25, cucumber .20 .3, eggplant .20 .35, garlic .06 .05, mushroom .05 .02, onion .08 .17, potato .10 .2, squash .20 .4, sweet_potato .16 .25, tomato .07 .12",
    dish="bowl .15 .35, plate .24 .45, mug .12 .33, cup .10 .2, fork .19 .04, knife .22 .06, spoon .18 .04, spatula .30 .1, ladle .29 .12, pan .40 .9, kettle .24 .9, teapot .22 .6, tray .40 .6, cutting_board .36 .8, sponge .11 .02, scissors .18 .06",
    food="can .122 .35, bottled_water .21 .52, water_bottle .24 .4, milk .24 1.05, cereal .28 .4, bread .20 .4, egg .058 .06, cheese .11 .2, donut .09 .06").items() for k, l, w in (x.split() for x in t.split(","))}
UP = {"bowl", "plate", "mug", "cup", "pan", "kettle", "teapot", "tray", "can", "bottled_water", "water_bottle", "milk", "cereal", "cutting_board"}   # must stay as they stand
ONE = {"apple", "kiwi", "lemon", "lime", "mango", "orange", "peach", "pear", "tangerine", "avocado", "garlic", "onion", "potato", "squash", "sweet_potato", "tomato", "egg", "can", "bottled_water", "milk", "cereal", "carrot", "corn", "cucumber", "eggplant", "cutting_board", "sponge"}   # one convex shape is enough
SCAN = dict(l.split() for l in """desk_lamp 3D_Dollhouse_Lamp
tape_green 3M_Vinyl_Tape_Green_1_x_36_yd
coffee_mug_1 ACE_Coffee_Mug_Kristen_16_oz_cup
pencil_case_aqua Big_Dot_Aqua_Pencil_Case
pencil_case_pink Big_Dot_Pink_Pencil_Case
coffee_mug_blue Cole_Hardware_Mug_Classic_Blue
school_bell Cole_Hardware_School_Bell_Solid_Brass_38
crayons_64 Crayola_Bonus_64_Crayons
crayons_120 Crayola_Crayons_120_crayons
crayons_24 Crayola_Crayons_24_count
finger_paint Crayola_Washable_Fingerpaint_Red_Blue_Yellow_3_count_8_fl_oz_bottes_each
chalk_16 Crayola_Washable_Sidewalk_Chalk_16_pack
drawer_organizer Design_Ideas_Drawer_Store_Organizer
hard_drive_box Deskstar_Desk_Top_Hard_Drive_1_TB
scissors_red Diamond_Visions_Scissors_Red
book Eat_to_Live_The_Amazing_NutrientRich_Program_for_Fast_and_Sustained_Weight_Loss_Revised_Edition_Book
label_tape Epson_LabelWorks_LC4WBN9_Tape_reel_labels_047_x_295_Roll_Black_on_White
pencil_case_horse Horse_Dreams_Pencil_Case
headset_box HyperX_Cloud_II_Headset_Red
backpack_blue Jansport_School_Backpack_Blue_Streak
keyboard_1 Kanex_MultiSync_Wireless_Keyboard
usb_stick Kingston_DT4000MR_G2_Management_Ready_USB_64GB
paint_dabbers Leap_Frog_Paint_Dabber_Dot_Art_5_paint_bottles
desk_caddy Markings_Desk_Caddy
ink_cartridge_1 Office_Depot_HP_61Tricolor_Ink_Cartridge
ink_cartridge_2 Office_Depot_HP_950XL_Ink_Cartridge_Black_CN045AN
lunch_box_birds Olive_Kids_Birdie_Lunch_Box
lunch_box_dinosaurs Olive_Kids_Dinosaur_Land_Lunch_Box
backpack_dinosaurs Olive_Kids_Dinosaur_Land_Sidekick_Backpack
lunch_box_sports Olive_Kids_Game_On_Lunch_Box
pencil_case_robots Olive_Kids_Robots_Pencil_Case
lunch_box_dots Paul_Frank_Dot_Lunch_Box
mouse_black Razer_Abyssus_Ambidextrous_Gaming_Mouse
keyboard_2 Razer_BlackWidow_Stealth_2014_Keyboard_07VFzIVabgh
mouse_mat Razer_Goliathus_Control_Edition_Small_Soft_Gaming_Mouse_Mat
headset_black Razer_Kraken_Pro_headset_Full_size_Black
mouse_white Razer_Taipan_White_Ambidextrous_Gaming_Mouse
coffee_mug_yellow Room_Essentials_Mug_White_Yellow
toy_school_bus SCHOOL_BUS
measuring_tape SNAIL_MEASURING_TAPE
tape_silver Shurtape_Gaffers_Tape_Silver_2_x_60_yd
tape_purple Shurtape_Tape_Purple_CP28
coffee_mug_white Threshold_Porcelain_Coffee_Mug_All_Over_Bead_White
laptop Travel_Mate_P_series_Notebook
bookend Victor_Reversible_Bookend""".split("\n"))
SCHOOL = ("pencil_case", "crayons", "finger", "chalk", "backpack", "paint", "lunch", "toy", "school", "scissors")
KG = dict(desk_lamp=.3, tape=.15, coffee_mug=.35, pencil_case=.15, school_bell=.4, crayons_64=.35, crayons_120=.65, crayons_24=.13, finger_paint=.75, chalk=.4, drawer_organizer=.2, hard_drive=.6, scissors=.06, book=.5, label=.05, headset=.32, backpack=.6, keyboard_1=.45, keyboard_2=1.3, usb=.03, paint_dabbers=.4, desk_caddy=.4, ink=.05, lunch=.35, mouse_black=.1, mouse_white=.1, mouse_mat=.08, toy=.3, measuring=.15, laptop=2.2, bookend=.5)


def convert(x):
    """One thing: size, settle on a floor, put the middle of its underside at 0, 0, 0, write its file."""
    name, src, long, kg, group, up, one = x; R = ET.parse(os.path.join(src, "model.xml")).getroot(); mesh = {e.get("name"): e for e in R.iter("mesh")}; tex = {e.get("name"): e.get("file") for e in R.iter("texture")}; mats = {e.get("name"): e for e in R.iter("material")}
    vis = [g for g in R.iter("geom") if g.get("mesh") and g.get("contype") == "0"]; col = [g for g in R.iter("geom") if g.get("mesh") and g.get("contype") != "0" and g not in vis]
    if one: col = vis
    assert vis and col, name + ": parts missing"
    d = f"{OUT}/{name}"; os.makedirs(d, exist_ok=True); used = {}
    for g in vis + col:
        f = mesh[g.get("mesh")].get("file"); used[g.get("mesh")] = os.path.basename(f); shutil.copyfile(os.path.join(src, f), os.path.join(d, os.path.basename(f)))
    M = {}
    for g in vis:
        k = g.get("material"); t = mats[k].get("texture") if k else None
        if t: shutil.copyfile(os.path.join(src, tex[t]), os.path.join(d, os.path.basename(tex[t])))
        if k: M[k] = (os.path.basename(tex[t]) if t else None, mats[k].get("rgba", "1 1 1 1"))
    mi = {k: f"{name}_{i}" for i, k in enumerate(M)}; gi = {k: f"{name}_{'v' if any(g.get('mesh') == k for g in vis) else 'c'}{i}" for i, k in enumerate(used)}

    def text(scale, pos=(0, 0, 0), quat=(1, 0, 0, 0), test=False):
        f = lambda v: " ".join(f"{a:.6g}" for a in v); o = [f'<mujoco model="{name}">', f'  <compiler meshdir="{name}" texturedir="{name}"/>' if not test else f'  <compiler meshdir="{d}" texturedir="{d}"/>', "  <asset>"]
        for k, (t, c) in M.items():
            if t: o.append(f'    <texture name="{mi[k]}" type="2d" file="{t}"/>')
            o.append(f'    <material name="{mi[k]}" ' + (f'texture="{mi[k]}"' if t else f'rgba="{c}"') + ' specular=".3" shininess=".3"/>')
        for k, n in used.items():
            e = mesh[k]; s = np.array([float(v) for v in e.get("scale", "1 1 1").split()]) * scale; q = e.get("refquat"); hull = ' maxhullvert="64"' if one or gi[k][len(name) + 1] == "c" else ""
            o.append(f'    <mesh name="{gi[k]}" file="{n}" scale="{f(s)}"' + (f' refquat="{q}"' if q else "") + hull + ' inertia="shell"' * (gi[k][len(name) + 1] == "c") + "/>")
        o += ["  </asset>", "  <worldbody>"] + (['    <geom type="plane" size="3 3 .1"/>'] if test else []) + [f'    <body name="{name}"' + (' pos="0 0 .3"' if test else "") + ">"] + (["      <freejoint/>"] if test else []) + [f'      <frame pos="{f(pos)}" quat="{f(quat)}">']
        for g in vis: o.append(f'        <geom type="mesh" mesh="{gi[g.get("mesh")]}"' + (f' material="{mi[g.get("material")]}"' if g.get("material") else "") + ' contype="0" conaffinity="0" group="2" mass="0"/>')
        for g in col: o.append(f'        <geom type="mesh" mesh="{gi[g.get("mesh")]}" group="3" mass="{kg / len(col):.6g}" condim="4" friction="0.8 0.005 0.0005" rgba=".5 .5 .5 .3"/>')
        return "\n".join(o + ["      </frame>", "    </body>", "  </worldbody>", "</mujoco>", ""])

    def corners(m, dd, group):                                      # exact bounds from the points of the meshes, in the body
        b = m.body(name).id; P = []
        for g in range(m.ngeom):
            if m.geom_bodyid[g] == b and m.geom_group[g] == group:
                k = m.geom_dataid[g]; V = m.mesh_vert[m.mesh_vertadr[k]:m.mesh_vertadr[k] + m.mesh_vertnum[k]]; P.append(dd.geom_xpos[g] + V @ dd.geom_xmat[g].reshape(3, 3).T)
        P = np.concatenate(P); return P.min(0), P.max(0)
    m = mujoco.MjModel.from_xml_string(text(1, test=True)); D = mujoco.MjData(m); mujoco.mj_forward(m, D); lo, hi = corners(m, D, 2); s = long / (hi - lo).max() if long else 1.
    m = mujoco.MjModel.from_xml_string(text(s, test=True)); D = mujoco.MjData(m); mujoco.mj_forward(m, D); lo, hi = corners(m, D, 3); D.qpos[2] += .003 - lo[2]; q0 = D.qpos[3:7].copy()
    m.opt.timestep = .001; m.geom_friction[:, 2] = .01
    for i in range(6000):
        mujoco.mj_step(m, D)
        if i > 1000: D.qvel[:] *= .998                              # help round things to come to rest
    mujoco.mj_forward(m, D); q = D.qpos[3:7].copy(); tilt = np.degrees(2 * np.arccos(min(1, abs(q @ q0)))); speed = np.abs(D.qvel).max()
    if up: q = q0.copy(); D.qpos[3:7] = q0; mujoco.mj_forward(m, D)
    lo, hi = corners(m, D, 3); vl, vh = corners(m, D, 2); pos = D.xpos[m.body(name).id] - np.array([(vl[0] + vh[0]) / 2, (vl[1] + vh[1]) / 2, lo[2]])
    open(f"{OUT}/{name}.xml", "w").write(text(s, pos, q))
    # try the finished file: loose, on a table top, does it stay as it was put?
    S = mujoco.MjSpec(); S.worldbody.add_geom(type=mujoco.mjtGeom.mjGEOM_BOX, size=[.5, .5, .1], pos=[0, 0, .4]); fr = S.worldbody.add_frame(pos=[0, 0, .501]); S.attach(mujoco.MjSpec.from_file(f"{OUT}/{name}.xml"), prefix="t/", frame=fr); S.body("t/" + name).add_freejoint(); m = S.compile(); D = mujoco.MjData(m)
    for _ in range(round(4 / m.opt.timestep)): mujoco.mj_step(m, D)
    turn = np.degrees(2 * np.arccos(min(1, abs(D.qpos[3])))); slide = float(np.hypot(*D.qpos[:2])); down = float(D.qpos[2] - .5)
    return dict(name=name, group=group, file=f"{OUT}/{name}.xml", size=[round(float(v), 3) for v in vh - vl], kg=kg, tipped=round(float(tilt)), rest=dict(turn=round(float(turn), 1), slide=round(slide, 3), z=round(down, 4), steady=bool(turn < 8 and slide < .02 and abs(down) < .006)), parts=len(col), source="RoboCasa assets, CC BY 4.0" if "robocasa" in src else "mujoco_scanned_objects, MIT / Google Scanned Objects, CC BY 4.0")


def safe(x):
    try: return convert(x)
    except Exception as e: return dict(name=x[0], error=f"{type(e).__name__}: {str(e)[:200]}")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True); W = []
    for k, (l, w, g) in ROBO.items():
        for i, n in enumerate(sorted(os.listdir(f"{SRC}/robocasa/{k}")), 1): W.append((f"{k}_{i}", f"{SRC}/robocasa/{k}/{n}", l, w, g, k in UP, k in ONE))
    for n, s in SCAN.items(): W.append((n, f"{SRC}/scanned/models/{s}", .32 if n == "desk_lamp" else None, next(v for k, v in KG.items() if n.startswith(k)), "school" if n.startswith(SCHOOL) else "office", n not in ("scissors_red", "usb_stick", "backpack_dinosaurs", "headset_black"), False))
    import film; W = [w for w in W if w[0] in film.ONCE or w[0] in film.OFTEN]
    if sys.argv[1:]: W = [w for w in W if w[0] in sys.argv[1:]]
    with cf.ProcessPoolExecutor(10) as p: R = list(p.map(safe, W))
    for r in R:
        if "error" in r: print("ERROR", r["name"], r["error"])
        elif not r["rest"]["steady"]: print("NOT STEADY", r["name"], r["size"], r["tipped"], r["rest"])
    good = {r["name"]: r for r in R if "error" not in r and r["rest"]["steady"]}
    print(len(good), "of", len(W), "good", dict(collections.Counter(r["group"] for r in good.values())))
    if "-v" in sys.argv or not sys.argv[1:]: print("; ".join(f"{n} {'x'.join(f'{100 * v:.0f}' for v in r['size'])}cm" + (f" tipped{r['tipped']}" if r["tipped"] > 20 else "") for n, r in good.items()))

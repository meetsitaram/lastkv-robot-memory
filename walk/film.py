"""Lays out objects lap by lap, films the walk (1 picture every 2 s) and writes the questions with their true answers.
  film.py WALK.npz OUTDIR     -> OUTDIR/f/00000.jpg ..., OUTDIR/walk.json"""
import json, pathlib, random, sys
import numpy as np
# seen exactly once in the whole walk: file -> how the question names it
ONCE = {"backpack_blue":"a big blue backpack","backpack_dinosaurs":"a backpack with dinosaurs on it","book":"a book","bookend":"a small black set of desk drawers","can_1":"a red Coca-Cola can","can_2":"a blue Pepsi can",
 "cereal_1":"a yellow cereal box","cereal_2":"a red cereal box","coffee_mug_blue":"a wide teal coffee cup","crayons_120":"a green and yellow box of Crayola crayons","cutting_board_2":"a plain wooden cutting board","desk_lamp":"a purple desk lamp","donut_2":"a pink donut",
 "headset_black":"a black and green headset","headset_box":"a boxed headset","kettle_1":"a silver electric kettle","keyboard_2":"a black keyboard","knife_1":"a knife","laptop":"a laptop","lunch_box_dots":"a red lunch box","measuring_tape":"a toy measuring tape in green and red",
 "milk_1":"a milk carton","mouse_mat":"a mouse mat with a green pattern","mouse_white":"a white computer mouse","mug_2":"a red mug","pan_2":"a black frying pan","pencil_case_horse":"a pencil case with horses on it","pencil_case_pink":"a pink pencil case with dots","school_bell":"a hand bell","scissors_red":"scissors with red handles",
 "spatula_1":"a light blue spatula","tape_purple":"a roll of purple tape","teapot_2":"a dark teal teapot","toy_school_bus":"a toy school bus","tray_1":"a dark wooden tray","water_bottle_1":"a white water bottle with a black lid"}
# seen again and again: file -> words that count as naming it
OFTEN = {"apple_2":"apple","banana_1":"banana","bread_1":"bread|loaf|bun|pastry","broccoli_1":"broccoli","carrot_2":"carrot","cheese_1":"cheese","cucumber_1":"cucumber|zucchini|courgette","eggplant_1":"eggplant|aubergine","fork_1":"fork",
 "garlic_1":"garlic","mango_1":"mango","orange_1":"orange|tangerine|mandarin|clementine","tomato_1":"tomato","sponge_2":"sponge","spoon_1":"spoon","bowl_2":"bowl|dish|plate","cup_1":"cup|glass|tumbler"}
NEVER = ["a pair of sunglasses","a yellow rubber duck","a red fire extinguisher","a potted cactus","a chess board","a violin","a globe","a pair of blue sneakers","a wall clock","a teddy bear","a football helmet","a green umbrella"]
if __name__ == "__main__":
    import render as R
    w = np.load(sys.argv[1]); out = pathlib.Path(sys.argv[2]); (out / "f").mkdir(parents=True, exist_ok=True)
    q, t, st, n = w["qpos"], w["t"], w["stops"], int(w["tables"]); V = len(st); rng = random.Random(7)
    once = list(ONCE); rng.shuffle(once); slot = V / len(once); at = {}                      # one-off objects spread evenly over time
    for k, o in enumerate(once):
        v = int(k * slot + rng.uniform(.1, .9) * slot); at[v] = o
    visits, last = [], {}
    for v in range(V):
        i = int(st[v][0]); pool = [o for o in OFTEN if o not in last.get(i, []) and all(o not in x["objects"] for x in visits[-3:])]
        L = rng.sample(pool, 2 if v in at else 3)
        if v in at: L.insert(rng.randrange(3), at[v])
        last[i] = L; visits.append(dict(visit=v, lap=v // n + 1, table=i + 1, arrive=float(st[v][1]), facing=float(st[v][2]), leave=float(st[v][3]), objects=L, once=at.get(v)))
    F = R.Film(n, list(ONCE) + list(OFTEN)); frames = []; layout = {}; used = {}; v = 0
    for i in range(n): layout[i] = []
    def put(k):                                      # restock table when the robot is 3 tables away, so it never sees a change happen
        x = visits[k]; layout[x["table"] - 1] = x["objects"]
    for k in range(min(4, V)): put(k)
    F.lay(layout); cur = 0
    for k, tt in enumerate(np.arange(1.0, float(t[-1]), 2.0)):
        c = int(np.searchsorted(st[:, 3], tt))
        while cur < c:
            cur += 1
            if cur + 3 < V:
                new = visits[cur + 3]; 
                for tb in layout: layout[tb] = [o for o in layout[tb] if o not in new["objects"]]   # one copy of each object exists
                put(cur + 3)
                for z in range(cur, min(cur + 3, V)): assert layout[visits[z]["table"] - 1] == visits[z]["objects"]
                F.lay(layout)
        F.shot(q[min(np.searchsorted(t, tt), len(q) - 1)]).save(out / "f" / f"{k:05d}.jpg", quality=92); frames.append(float(tt))
        x = visits[min(cur, V - 1)]
        if x["arrive"] <= tt <= x["leave"]:
            sh = x.setdefault("shown", [0, 0, 0]); x["shown"] = [max(a, F.seen(o)) for a, o in zip(sh, x["objects"])]
    for x in visits:
        x["frames"] = [k for k, tt in enumerate(frames) if x["facing"] <= tt <= x["leave"]]
    json.dump(dict(frames=frames, visits=visits, once=ONCE, often=OFTEN, never=NEVER), open(out / "walk.json", "w"), indent=1)
    print(len(frames), "pictures,", V, "visits,", round(frames[-1] / 60, 1), "min; clear pictures per visit min/mean", min(len(x["frames"]) for x in visits), np.mean([len(x["frames"]) for x in visits]))
    bad = [(x["visit"], x["table"], o, round(z, 2)) for x in visits for o, z in zip(x["objects"], x.get("shown", [0, 0, 0])) if z < .9]
    print("objects never fully in a picture:", len(bad), "of", 3 * V, bad[:12])
    print("missing from pool:", [v for v in range(V) if len(visits[v]["objects"]) != 3])

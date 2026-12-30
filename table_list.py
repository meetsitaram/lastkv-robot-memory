"""Makes TABLES.md: every table stop asked about in the 47.5-minute walk, with its picture, the questions and what each setup answered."""
import json, re
import ask
W = json.load(open(ask.ROOT / "data/walk46/walk.json")); V = {x["visit"]: x for x in W["visits"]}; end = W["frames"][-1]
SETUPS = {"Normal Qwen4": "sweep-base", "LastKV": "sweep-lastkv", "LastKV, sharing off": "nosharing"}
D = {m: {(d["kind"], d["visit"]): d for d in map(json.loads, open(ask.ROOT / f"results/{f}-47.5.jsonl"))} for m, f in SETUPS.items()}
KEYS = D["LastKV"].keys(); assert all(d.keys() == KEYS for d in D.values())
middle = lambda x: (x["facing"] + x["leave"]) / 2
name = lambda o: W["once"].get(o) or re.sub(r"_.*", "", o)
scored = lambda x: [o for o, z in zip(x["objects"], x["shown"]) if o in W["often"] and z >= .9]
cell = lambda t: re.sub(r"\s+", " ", t).replace("|", "\\|")

def what(d, x):
    ok = {o: ask.named(W, o, d["a"]) for o in scored(x)}; assert abs(sum(ok.values()) / len(ok) - d["score"]) < 1e-9
    t = f"{cell(d['a'])}<br>" + "<br>".join(f"{'✅' if k else '❌'} {name(o)}" for o, k in ok.items())
    if not all(ok.values()):
        for y in W["visits"]:                                  # the same table on another visit, all three things named?
            if y["table"] == x["table"] and y is not x and y["leave"] <= end and all(o in W["often"] and ask.named(W, o, d["a"]) for o in y["objects"]):
                return t + f"<br><sub>↪ on this table at {ask.ts(middle(y))}</sub>"
    return t

def where(d, x): return f"{cell(d['a'])}<br>{'✅' if d['score'] else '❌'} table {x['table']}"

out = ["# The memory test, table by table", "",
       "The robot walked for 47.5 minutes past 40 tables, round after round, and then answered from memory. Every table stop we asked about is below, with the question, the correct answer and what each setup said. "
       "The upper picture shows X2 at the table in our MuJoCo scene ([`walk/stops.py`](walk/stops.py)). The lower one is what its head camera saw at that moment (the carpet was patterned in the test, the upper pictures have a calmer one). The models only got head-camera pictures, one every 2 seconds. Back to the [README](README.md).", "",
       "| Setup | What was on the table | Which table had the object |", "|---|---|---|"]
for m, d in D.items():
    s = {k: [x["score"] for x in d.values() if x["kind"] == k] for k in ("what", "where")}
    out.append(f"| {m} | {sum(s['what']):.1f} / {len(s['what'])} | {sum(s['where']):.0f} / {len(s['where'])} |")
stops = sorted({v for _, v in KEYS}, key=lambda v: (V[v]["table"], v)); tables = sorted({V[v]["table"] for v in stops})
out += ["", "- ✅ named, ❌ not named. The order is not checked, and near names count (\"plate\" for the bowl, \"glass\" for the cup).",
        "- *Not scored*: one-off objects, and objects partly cut off in the picture. For \"which table\", only the table number is scored, not the time.",
        "- At a few stops a big object hides the number on the sign, fully at [table 12](#table-12) (31:17) and [table 26](#table-26) (33:25).",
        "- ↪ all three things in the wrong answer were on this same table, but on another visit.", "",
        "Made by [`table_list.py`](table_list.py) from [`results/`](results).", "", "**Go to table** " + " · ".join(f"[{t}](#table-{t})" for t in tables)]
for t in tables:
    out += ["", f"## Table {t}", "", f"| X2 at the table, and what it saw | Question | {' | '.join(D)} |", "|---|---|" + "---|" * len(D)]
    for v in [v for v in stops if V[v]["table"] == t]:
        x = V[v]; k = min(range(len(W["frames"])), key=lambda k: abs(W["frames"][k] - middle(x)))
        view = "<br>".join(f'<img src="{d}/{k:05d}.jpg" width="300" alt="{a} at table {t}, {ask.ts(middle(x))}">' for d, a in (("pictures/stops", "X2"), ("data/walk46/f", "Head camera"))) + f"<br>{ask.ts(middle(x))}"
        for kind, f in (("what", what), ("where", where)):
            if (kind, v) not in KEYS: continue
            q = re.sub(r" Answer (with|as).*", "", D["LastKV"][kind, v]["q"])
            right = ", ".join(name(o) + ("" if o in scored(x) else " *(not scored)*") for o in x["objects"]) if kind == "what" else f"table {t}, {ask.ts(middle(x))}"
            out.append(f"| {view} | {q}<br>**Correct:** {right} | {' | '.join(f(D[m][kind, v], x) for m in D)} |"); view = ""
(ask.ROOT / "TABLES.md").write_text("\n".join(out) + "\n")
print(len(stops), "stops,", len(tables), "tables,", sum("↪ on" in l for l in out), "rows with a mix-up of visits")

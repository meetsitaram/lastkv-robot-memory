"""pictures/plot.png and pictures/plot-objects.png from results/*.jsonl. All three lines answer the same questions."""
import json, glob, os, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
for f in glob.glob(os.path.expanduser("~/.local/share/fonts/inter/Inter-*.otf")): fm.fontManager.addfont(f)
plt.rcParams["font.family"] = ["Inter", "DejaVu Sans"]
os.chdir(os.path.dirname(os.path.abspath(__file__)))
SAME = [4, 8, 12, 16, 20, 24, 28, 32, 40, 47.5]; LONG = [60, 130]
LINES = (("sweep-base", "Normal Qwen4", "#338ced"), ("nosharing", "LastKV, KV sharing off", "#00a888"), ("sweep-lastkv", "LastKV", "#e76624"))
bg, ink, sec = "#191919", "#ffffff", "#d6d6d6"

def load(name, m):
    f = f"results/{name}-{m:g}.jsonl"
    return [json.loads(l) for l in open(f)] if os.path.exists(f) else []

def draw(kind, out, title, sub, guess):
    D = {}; N = []; Q = {}
    for name, _, _ in LINES:
        D[name] = {}
        for m in SAME + LONG:
            q = {d["q"]: d["score"] for d in load(name, m) if d["kind"] == kind}
            if not q or not load("sweep-lastkv", m): continue
            assert Q.setdefault(m, set(q)) == set(q), (name, m)                    # same questions on every line
            D[name][m] = 100 * sum(q.values()) / len(q); N.append(len(q))
    end = max(m for d in D.values() for m in d); far = end > 60
    fig, ax = plt.subplots(figsize=(8, 5), dpi=200, facecolor=bg); fig.subplots_adjust(left=.085, right=.93, top=.74, bottom=.2)
    if guess: ax.axhline(guess, color="#a8a8a8", lw=1.2, ls=(0, (4, 3)), zorder=1); ax.text(1, guess - 4.5, f"guessing, about {guess}%", color=sec, fontsize=10.5, va="center")
    for name, label, c in LINES:
        d = D[name]; ax.plot(list(d), list(d.values()), color=c, lw=2.4, marker="o", ms=8, mec=bg, mew=1.6, zorder=3, label=label)
    d = D["sweep-lastkv"]
    for m in {47.5, max(d)}: ax.annotate(f"{d[m]:.0f}%", (m, d[m]), (0, 10), textcoords="offset points", ha="center", color=ink, fontsize=11.5)
    ax.annotate(f"{D['sweep-base'][47.5]:.0f}%", (47.5, D["sweep-base"][47.5]), (0, -18), textcoords="offset points", ha="center", color=ink, fontsize=11.5)
    if kind == "what": ax.annotate("99%+", (47.5, D["nosharing"][47.5]), (0, 8), textcoords="offset points", ha="center", color=ink, fontsize=11.5)
    t = [10, 30, 60, 90, 130] if far else [0, 10, 20, 30, 40, 50]
    ax.set(ylim=(0, 108), xlim=(0, 134 if far else 51), xticks=t, yticks=[0, 25, 50, 75, 100]); ax.set_xticklabels([f"{x} min" if x == t[-1] else str(x) for x in t]); ax.set_yticklabels(["0", "25", "50", "75", "100%"])
    ax.tick_params(length=0, colors=sec, labelsize=11); ax.grid(axis="y", color="#3a3a3a", lw=.8); ax.set_axisbelow(True); ax.set_facecolor(bg)
    for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#474747"); ax.set_xlabel("Length of the walk the model has to remember", color=sec, fontsize=11, labelpad=7)
    fig.legend(*ax.get_legend_handles_labels(), loc="upper left", bbox_to_anchor=(.02, .842), ncol=3, frameon=False, labelcolor=ink, fontsize=11.5, handlelength=1.4, columnspacing=1.8)
    fig.text(.03, .925, title, color=ink, fontsize=17, weight="bold"); fig.text(.03, .862, sub, color=sec, fontsize=11.5)
    fig.text(.03, .025, f"Humanoid walking past 40 tables in MuJoCo, one picture every 2 s, objects change between visits.\n{min(N)} to {max(N)} questions per point, the same for every line. All 4-bit on one RTX 5090, LastKV in my own llama.cpp port.", color=sec, fontsize=9)
    fig.savefig(out, facecolor=bg); print(out, {k: {m: round(v, 1) for m, v in d.items()} for k, d in D.items()})

draw("what", "pictures/plot.png", "What was on the table?", "“At 12:33 you stood at table 5. Which three things were on it?”  Share of objects right.", 18)
draw("where", "pictures/plot-objects.png", "Which table had the object?", "“At one point you saw a hand bell. What number was on that table's sign?”  Share right.", 0)

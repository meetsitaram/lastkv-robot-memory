"""pictures/plot.png from results/*.jsonl"""
import json, glob, os, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
for f in glob.glob(os.path.expanduser("~/.local/share/fonts/inter/Inter-*.otf")): fm.fontManager.addfont(f)
plt.rcParams["font.family"] = ["Inter", "DejaVu Sans"]
def pct(f):
    s = [d["score"] for d in map(json.loads, open(f"results/{f}.jsonl")) if d["kind"] == "what"]; return 100 * sum(s) / len(s)
A = {8: pct("base-8"), 12: pct("base-12"), 16: pct("base-16"), 24: pct("base-24"), 47.5: pct("base-47.5")}
B = {8: pct("lastkv-8"), 12: pct("lastkv-disk-12"), 16: pct("lastkv-disk-16"), 24: pct("lastkv-24"), 47.5: pct("lastkv-47.5"), 130: pct("lastkv-long-130-what-where-never")}
print(A, B)
ink, sec = "#ffffff", "#d6d6d6"
fig, ax = plt.subplots(figsize=(8, 5), dpi=200, facecolor="#191919"); fig.subplots_adjust(left=.085, right=.95, top=.77, bottom=.2)
ax.axhline(18, color="#a8a8a8", lw=1.2, ls=(0, (4, 3)), zorder=1); ax.text(8, 13.5, "guessing, about 18%", color=sec, fontsize=11.5, va="center")
for D, c in ((A, "#338ced"), (B, "#e76624")):
    ax.plot(list(D), list(D.values()), color=c, lw=2.4, marker="o", ms=9, mec="#191919", mew=1.8, zorder=3)
ax.text(53, 94, "Normal Qwen4", color=ink, fontsize=12.5, weight="bold", va="center")
ax.text(53, 87.5, "130 min does not fit on the GPU", color=sec, fontsize=11.5, va="center")
ax.text(53, 47.5, "LastKV-Qwen4-Preview", color=ink, fontsize=12.5, weight="bold", va="center")
ax.text(53, 41, "my own llama.cpp port", color=sec, fontsize=11.5, va="center")
ax.annotate(f"{B[47.5]:.0f}%", (47.5, B[47.5]), (0, -17), textcoords="offset points", ha="center", color=ink, fontsize=11.5)
ax.annotate(f"{B[130]:.0f}%", (130, B[130]), (0, 11), textcoords="offset points", ha="center", color=ink, fontsize=11.5)
ax.annotate(f"{A[47.5]:.0f}%", (47.5, A[47.5]), (0, -17), textcoords="offset points", ha="center", color=ink, fontsize=11.5)
ax.set(ylim=(0, 105), xlim=(4, 134), xticks=[8, 24, 47.5, 90, 130], yticks=[0, 25, 50, 75, 100])
ax.set_xticklabels(["8", "24", "47.5", "90", "130 min"]); ax.set_yticklabels(["0", "25", "50", "75", "100%"])
ax.tick_params(length=0, colors=sec, labelsize=11); ax.grid(axis="y", color="#3a3a3a", lw=.8); ax.set_axisbelow(True)
ax.set_facecolor("#191919")
for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color("#474747"); ax.set_xlabel("Length of the walk the model has to remember", color=sec, fontsize=11, labelpad=7)
fig.text(.03, .925, "Can a robot remember what it saw on each table?", color=ink, fontsize=17, weight="bold")
fig.text(.03, .86, "“At 16:20 you stood at table 5. Which three things were on it?”  Share of objects right.", color=sec, fontsize=11.5)
fig.text(.03, .025, "Humanoid walking past 40 tables in MuJoCo, one picture every 2 s, objects change between visits.\n30–54 questions per point. Both models 4-bit on one RTX 5090.", color=sec, fontsize=9.6)
fig.savefig("pictures/plot.png", facecolor="#191919")

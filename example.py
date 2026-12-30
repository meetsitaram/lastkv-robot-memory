"""One small request with pictures, and what comes back. Shows exactly what the test sends.   python example.py [MINUTES]

Without MINUTES: the pictures of one table. With MINUTES: that much of the walk, then two questions, to show that the
second one does not read the pictures again."""
import json, sys
import ask
walk = ask.ROOT / "data/walk46"; W = json.load(open(walk / "walk.json"))
def show(r):
    t = r["timings"]; print(json.dumps(dict(reply=r["choices"][0]["message"]["content"], finish_reason=r["choices"][0]["finish_reason"], prompt_tokens=r["usage"]["prompt_tokens"],
        read_now=t["prompt_n"], from_memory=t.get("cache_n"), seconds_reading=round(t["prompt_ms"] / 1000, 2), seconds_writing=round(t["predicted_ms"] / 1000, 2)), indent=2))
if len(sys.argv) < 2:
    x = next(v for v in W["visits"] if v["once"] == "school_bell"); content = ask.pictures(walk, W, x["frames"])
    q = "Which number is on the table's sign, and which three things are on the table, left to right?"
    print("REQUEST", json.dumps([{"role": "system", "content": ask.SYS}, {"role": "user", "content": content + [{"type": "text", "text": q}]}], indent=2, ensure_ascii=False))
    print("REPLY"); show(ask.chat(content + [{"type": "text", "text": q}], 60)[1]); print("TRUE ANSWER", x["table"], x["objects"])
else:
    M = float(sys.argv[1]); content = ask.pictures(walk, W, [k for k, t in enumerate(W["frames"]) if t <= M * 60]); print(len(content) // 2, "pictures")
    for q in ("Which three things were on table 5 the first time you stopped there? Answer with the three things only.", "Did you see a globe on any table? Answer yes or no."):
        print("QUESTION", q); show(ask.chat(content, 60, "The walk is over. " + q)[1])

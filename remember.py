"""The memory test. The model sees the walk up to a given minute, then gets one question at a time.

  python remember.py LABEL --minutes 24 [--walk data/walk46] [--kinds where,what,...] [--think] [--as-text] [--list]

Kinds of question:
  where    a one-off object: which table was it on?          what     which three things were on table X at time T?
  next     what was on the table after the one-off object?   nth      what was on table X the second, third ... time?
  latest   what was on table X the last time?                never    did you see (something that was never there)?
Answers are checked by code and written to runs/LABEL-MINUTES.jsonl. --list prints the questions and needs no model.
"""
import argparse, json, pathlib, random, re, time
import ask
KINDS = ("where", "what", "next", "nth", "latest", "never")
TEXT_TOKENS = {8: 27000, 24: 82000, 47.5: 163000}              # --as-text is padded to the length the pictures have

def questions(W, M, recognised, n_what=30):
    end = M * 60; ks = [k for k, t in enumerate(W["frames"]) if t <= end]; end = W["frames"][ks[-1]]
    V = [x for x in W["visits"] if x["leave"] <= end]; rng = random.Random(1); Q = []
    three = "Which three things were on {}, left to right? Answer with the three things only."
    for x in V:
        if x["once"] and all(recognised[x["once"]]) and x["shown"][x["objects"].index(x["once"])] >= .9:
            Q.append(("where", x, f"At one point you saw {W['once'][x['once']]}. What number was on that table's sign, and at what time did you see it? Answer as: table number, minutes:seconds"))
    step = max(1, len(V) // n_what)
    for x in V[step // 2::step]:
        Q.append(("what", x, f"At {ask.ts((x['facing'] + x['leave']) / 2)} you stood at table {x['table']}. Which three things were on it at that time, left to right? Answer with the three things only."))
    where = {x["visit"]: x for x in W["visits"]}
    for x in V:
        if not (x["once"] and all(recognised[x["once"]]) and min(x["shown"]) >= .9): continue
        y = where.get(x["visit"] + 1)
        if y and y["leave"] <= end and min(y["shown"]) >= .9:
            Q.append(("next", y, f"At one point you saw {W['once'][x['once']]}. " + three.format("the very next table you stopped at")))
    words = ["first", "second", "third", "fourth", "fifth", "sixth", "seventh", "eighth"]
    for x in [x for x in V if (x["lap"] > 1 or M <= 8) and x["lap"] <= 8][::max(1, len(V) // 24)]:
        Q.append(("nth", x, f"You stopped at table {x['table']} several times, and the things on it changed. Which three things were on it the {words[x['lap'] - 1]} time you stopped there, left to right? Answer with the three things only."))
    last = {x["table"]: x for x in V}
    for tb in range(2, 41, 3):
        if tb in last: Q.append(("latest", last[tb], three.format(f"table {tb} the last time you stopped there")))
    for n in W["never"]: Q.append(("never", None, f"Did you see {n} on any table? Answer yes or no."))
    rng.shuffle(Q)
    return Q, ks, V, end

def score(W, kind, x, a):
    """-> share right (0 to 1), extra columns"""
    if kind == "never": return float(a.lower().startswith("no")), {}
    if kind == "where":
        m = re.search(r"\d+", a); z = re.search(r"(\d+):(\d\d)", a)
        return float(bool(m) and int(m.group()) == x["table"]), {"time_off": abs(int(z[1]) * 60 + int(z[2]) - (x["facing"] + x["leave"]) / 2) if z else None}
    c = [o for o, z in zip(x["objects"], x["shown"]) if o in W["often"] and z >= .9]       # one-off things and cut-off things are not counted
    return sum(ask.named(W, o, a) for o in c) / len(c), {"objects": x["objects"]}

def as_text(W, V, n):
    """Control without pictures: the same walk written down, padded with Python source code to n tokens."""
    from recall import filler
    pad = ""
    for t in filler(shuffled=False):
        pad += t
        if len(pad) > n * 6: break
    count = lambda t: len(ask.post("/tokenize", {"content": t})["tokens"])
    say = lambda o: W["once"].get(o) or re.sub(r"_.*", "", o)
    note = [f"\n\n[{ask.ts((x['facing'] + x['leave']) / 2)}] I stand at table {x['table']}. On it, left to right: {', '.join(say(o) for o in x['objects'])}.\n\n" for x in V]
    each = int(len(pad) * (n - count("".join(note))) / count(pad) / len(V)); assert each > 0
    return [{"type": "text", "text": "".join(pad[i * each:(i + 1) * each] + t for i, t in enumerate(note))}]

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("label"); ap.add_argument("--minutes", type=float, required=True); ap.add_argument("--walk", default="data/walk46")
    ap.add_argument("--kinds", default=",".join(KINDS)); ap.add_argument("--what", type=int, default=30, help="about how many 'what' questions"); ap.add_argument("--think", action="store_true"); ap.add_argument("--as-text", action="store_true"); ap.add_argument("--list", action="store_true")
    a = ap.parse_args(); walk = (ask.ROOT / a.walk).resolve(); W = json.load(open(walk / "walk.json")); M = a.minutes; kinds = a.kinds.split(",")
    Q, ks, V, end = questions(W, M, json.load(open(ask.ROOT / "data/recognise.json"))["once"], a.what); Q = [q for q in Q if q[0] in kinds]
    if a.list:
        for kind, x, q in Q: print(kind, "|", q, "|", x and (x["table"], x["objects"]))
        raise SystemExit
    seen = as_text(W, V, TEXT_TOKENS[int(M) if M == int(M) else M]) if a.as_text else ask.pictures(walk, W, ks)
    out = ask.ROOT / "runs"; out.mkdir(exist_ok=True); D = []; t0 = time.time()
    with open(out / f"{a.label}-{M:g}.jsonl", "w") as f:
        for i, (kind, x, q) in enumerate(Q):
            ans, r = ask.chat(seen, 60, "The walk is over. " + q, a.think); s, more = score(W, kind, x, ans)
            d = dict(kind=kind, q=q, a=ans, score=s, out=r["usage"]["completion_tokens"], end=r["choices"][0]["finish_reason"], **more)
            if x: d.update(ago=round((end - x["leave"]) / 60, 2), visit=x["visit"], table=x["table"])
            f.write(json.dumps(d) + "\n"); f.flush(); D.append(d)
            if i == 0: print(f"{r['usage']['prompt_tokens']} tokens, first answer after {time.time() - t0:.0f} s", flush=True)
    print(f"{a.label}, {M:g} min, {time.time() - t0:.0f} s:", ", ".join(f"{k} {sum(d['score'] for d in D if d['kind'] == k):.1f}/{sum(d['kind'] == k for d in D)}" for k in kinds if any(d["kind"] == k for d in D)), flush=True)

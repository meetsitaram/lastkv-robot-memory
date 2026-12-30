"""Do the questions come out the same as in the published results? Needs no model."""
import json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1])); import ask, remember as R
rec = json.load(open(ask.ROOT / "data/recognise.json"))["once"]; bad = n = 0
for f in sorted((ask.ROOT / "results").glob("*.jsonl")):
    if f.name == "recall.jsonl": continue
    D = [json.loads(l) for l in open(f)]; M = float(re.search(r"-(\d+(?:\.\d+)?)(?=-|$)", f.stem)[1]); more = f.stem.startswith(("sweep-", "nosharing-"))
    W = json.load(open(ask.ROOT / ("data/walk130" if M >= 60 else "data/walk46") / "walk.json")); kinds = {d["kind"] for d in D}
    Q = [q for q in R.questions(W, M, rec, 90 if more else 30)[0] if q[0] in kinds]
    by = {(q[0], q[2]): q for q in Q}; same = sorted(by) == sorted((d["kind"], d["q"]) for d in D)      # the first three runs asked them in another order
    again = same and all(abs(R.score(W, d["kind"], by[d["kind"], d["q"]][1], d["a"])[0] - d["score"]) < 1e-9 for d in D)
    n += 1; bad += not again
    if not again: print("DIFFERENT", f.name, "minutes", M, "same questions:", same, len(Q), len(D))
print(n - bad, "of", n, "result files: same questions, same scores"); sys.exit(bool(bad))

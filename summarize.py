"""summarize.py [results|runs]   one line per file: points / questions of each kind"""
import json, pathlib, sys
KINDS = ("where", "what", "next", "nth", "latest", "never"); D = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "results")
print(f"{'':38}" + "".join(f"{k:>12}" for k in KINDS) + "   cut off")
for f in sorted(D.glob("*.jsonl")):
    R = [json.loads(l) for l in open(f)]
    if f.name == "recall.jsonl": continue
    print(f"{f.stem:38}" + "".join(f"{sum(d['score'] for d in R if d['kind'] == k):8.1f}/{sum(d['kind'] == k for d in R):<3}" if any(d["kind"] == k for d in R) else f"{'-':>12}" for k in KINDS), f"{sum(d.get('end', 'stop') != 'stop' for d in R):>7}")
if (D / "recall.jsonl").exists():
    print("\nhidden codes in long text")
    for d in map(json.loads, open(D / "recall.jsonl")): print(f"  {d['label']:26}{d['prompt_tokens']:>8} tokens  {d['correct']}/{d['of']}")

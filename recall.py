"""Long-text recall: hide 10 numbered facts at even depths in real source text, ask for all of them in one question.

  python recall.py LABEL TOKENS [TOKENS...]        results are appended to runs/recall.jsonl
"""
import json, os, random, re, sys, time
from pathlib import Path
from ask import ROOT, post
NAMES = "otter falcon badger heron lynx walrus gecko bison raven tapir".split()
FILL = Path(os.environ.get("FILLER_DIR") or ("/usr/lib/python3.12" if Path("/usr/lib/python3.12").is_dir() else Path(os.__file__).parent))   # we used Ubuntu's Python 3.12

def filler(shuffled=True):
    files = sorted(FILL.rglob("*.py"))
    if shuffled: files = sorted(map(str, files)); random.Random(7).shuffle(files)
    for f in files:
        try: yield (f"\n# file: {f}\n" if shuffled else "") + Path(f).read_text()
        except (UnicodeDecodeError, OSError): pass

def main(LABEL, SIZES):
    (ROOT / "runs").mkdir(exist_ok=True)
    for n in SIZES:
        rng = random.Random(n)
        toks = []
        for t in filler():
            toks += post("/tokenize", {"content": t})["tokens"]
            if len(toks) >= n: break
        assert len(toks) >= n, "not enough filler text"
        toks = toks[:n - 700]
        codes = {a: str(rng.randrange(10000, 99999)) for a in NAMES}
        order = NAMES[:]; rng.shuffle(order)
        text, prev = "", 0
        for i, a in enumerate(order):
            cut = int(len(toks) * (0.02 + 0.96 * i / (len(order) - 1)))
            text += post("/detokenize", {"tokens": toks[prev:cut]})["content"] + f"\n\nNote: the locker code for the {a} is {codes[a]}.\n\n"
            prev = cut
        text += post("/detokenize", {"tokens": toks[prev:]})["content"]
        q = ("The files above contain notes of the form 'the locker code for the ANIMAL is NUMBER'. Give the code for each of: "
             + ", ".join(NAMES) + ". Reply with one line per animal as 'animal: number' and nothing else.")
        t0 = time.time()
        r = post("/v1/chat/completions", {"messages": [{"role": "user", "content": text + "\n\n" + q}], "temperature": 0, "max_tokens": 400,
                                          "chat_template_kwargs": {"effort": "off", "enable_thinking": False}})
        out = r["choices"][0]["message"]["content"]
        got = {m[0].lower(): m[1] for m in re.findall(r"(\w+)\W+(\d{5})", out)}
        ok = [a for a in NAMES if got.get(a) == codes[a]]
        row = dict(label=LABEL, target=n, prompt_tokens=r["usage"]["prompt_tokens"], correct=len(ok), of=len(NAMES), seconds=round(time.time() - t0),
                   depth_missed=[order.index(a) for a in NAMES if a not in ok], gen_tps=r.get("timings", {}).get("predicted_per_second"),
                   prompt_tps=r.get("timings", {}).get("prompt_per_second"), answer=out)
        with open(ROOT / "runs/recall.jsonl", "a") as f: f.write(json.dumps(row) + "\n")
        print({k: v for k, v in row.items() if k != "answer"}, flush=True)
        if len(ok) < 10: print(out[:500])

if __name__ == "__main__": main(sys.argv[1], [int(x) for x in sys.argv[2:]])

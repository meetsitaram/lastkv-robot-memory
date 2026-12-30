"""Talks to the model server: the walk as time-stamped pictures, then a question."""
import json, os, pathlib, re, urllib.request
ROOT = pathlib.Path(__file__).resolve().parent
URL = f"http://127.0.0.1:{os.environ.get('PORT', 8099)}"
SYS = "You are the eyes and memory of a humanoid robot that walks past numbered tables. You get what your head camera saw, one picture every 2 seconds, each with its time since the start (minutes:seconds). Answer questions about it briefly."
THINK_MAX = 12000                                              # tokens it may think for

def ts(s): return "%d:%02d" % (int(s) // 60, int(s) % 60)

def pictures(walk, W, ks):
    """The server reads the pictures from data/ itself: a request may be 100 MB at most, and two hours of pictures are more."""
    out = []
    for k in ks:
        out += [{"type": "text", "text": ts(W["frames"][k])}, {"type": "image_url", "image_url": {"url": f"file://{walk.name}/f/{k:05d}.jpg"}}]
    return out

def post(path, body):
    r = urllib.request.Request(URL + path, json.dumps(body).encode(), {"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(r, timeout=7200))

def chat(content, n=120, question=None, think=False):
    """question: asked in a message of its own, so the server keeps the walk and reads only the question again."""
    messages = [{"role": "system", "content": SYS}, {"role": "user", "content": content}]
    if question: messages += [{"role": "assistant", "content": "I have seen it."}, {"role": "user", "content": question}]
    r = post("/v1/chat/completions", dict(messages=messages, max_tokens=n + THINK_MAX * think, temperature=0, cache_prompt=True,
                                          chat_template_kwargs={} if think else {"effort": "off", "enable_thinking": False}))
    return r["choices"][0]["message"]["content"].strip(), r

def named(W, o, text): return re.search(W["often"][o], text.lower()) is not None

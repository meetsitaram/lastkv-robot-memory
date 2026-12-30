# Can a robot remember what it saw? Normal Qwen4 against LastKV on one GPU

![X2 walks from one table to the next, its head camera in the corner](pictures/walk.gif)

The walk is real physics in MuJoCo, using the ACP walking policy from [x2-perception](https://github.com/meetsitaram/x2-perception) ([weights](https://huggingface.co/tinkerbuggy/x2-acp-contact-planner-tracker)).

A simulated AgiBot X2 walks past 40 numbered tables, round after round, while the things on them change. A vision model gets
the head-camera pictures, one every 2 seconds, and then has to answer questions from memory: *"At 12:33 you stood at table 5.
Which three things were on it?"*

We compare two models on the same pictures and the same questions, both in 4-bit on one RTX 5090 (32 GB):

- **Normal Qwen4** (35B-A3B)
- **[LastKV-Qwen4-Preview](https://huggingface.co/ZefanCai/LastKV-Qwen4-Preview)**, the same size of model, but its notes about the past take roughly a third of the GPU memory, so a much longer walk fits on the same card ([their code](https://github.com/Zefan-Cai/LastKV))

![What was on the table: share of objects right against the length of the walk](pictures/plot.png)

![Which table had the object: share right against the length of the walk](pictures/plot-objects.png)

| Walk | Normal Qwen4 | LastKV, KV sharing off | LastKV | Normal Qwen4 | LastKV, KV sharing off | LastKV |
|---|---|---|---|---|---|---|
| | **what was on table X** | | | **which table had the object** | | |
| 4 min | 26.7 / 27 | 27.0 / 27 | 26.3 / 27 | 3 / 3 | 3 / 3 | 3 / 3 |
| 8 min | 52.7 / 54 | 53.7 / 54 | 52.0 / 54 | 6 / 6 | 6 / 6 | 6 / 6 |
| 12 min | 78.2 / 80 | 80.0 / 80 | 62.3 / 80 | 8 / 8 | 8 / 8 | 7 / 8 |
| 16 min | 104.8 / 108 | 108.0 / 108 | 81.7 / 108 | 11 / 11 | 11 / 11 | 9 / 11 |
| 20 min | 129.7 / 135 | 135.0 / 135 | 88.8 / 135 | 13 / 13 | 13 / 13 | 10 / 13 |
| 24 min | 158.7 / 161 | 161.0 / 161 | 91.5 / 161 | 14 / 16 | 15 / 16 | 8 / 16 |
| 28 min | 93.2 / 94 | 94.0 / 94 | 42.2 / 94 | 17 / 19 | 18 / 19 | 11 / 19 |
| 32 min | 106.7 / 108 | 108.0 / 108 | 55.2 / 108 | 18 / 20 | 18 / 20 | 9 / 20 |
| 40 min | 131.3 / 134 | 134.0 / 134 | 59.0 / 134 | 23 / 26 | 23 / 26 | 13 / 26 |
| 47.5 min | 104.3 / 106 | 105.7 / 106 | 43.2 / 106 | 27 / 31 | 27 / 31 | 10 / 31 |

"What was on table X" gives a time and a table and asks for the three things on it. The other question names a one-off object and asks for its table.
On the 130-minute walk, which normal Qwen4 cannot hold, LastKV got 6.3 / 30 and 11 / 30 (guessing the things gives about 18%).

**What we saw**

- **The memory sharing causes the mix-ups.** LastKV lets 9 of its 10 long-memory layers read the notes (K/V) of layer 27. The same LastKV weights with
  sharing switched off, so that every layer keeps its own notes, do as well as normal Qwen4. That also gives up the memory saving. Set `LASTKV_SHARING=off` to try it.
- **It mostly finds the right table and the wrong visit.** At 47.5 minutes, in 53 of LastKV's 80 answers that were not fully right, the scored things match the *same table on another visit* (about 4 would by chance).
- LastKV holds the whole 130 minutes (3,900 pictures, about 450,000 tokens) in 31.3 GB. Normal Qwen4 fits 60 minutes (206,839 tokens, 98% right) and stopped fitting between 229,376 and 262,144 tokens.
- It is not only the pictures: with the same walk written down as text, LastKV gets 14 / 32 at 47.5 minutes and normal Qwen4 31 / 32.
- LastKV is good at unique facts in long text: 10 of 10 hidden codes at 399,486 tokens (8 of 10 at 199,542).

**[See it table by table](TABLES.md)**: X2 at the table, what its camera saw, the question, the correct answer and what each setup said, for all 40 tables.

[![X2 at table 11: a red mug, a cup and cheese](pictures/stops/00044.jpg)](TABLES.md)

Every answer is in [`results/`](results); `python summarize.py` prints all scores.

**Before you quote these numbers**

- LastKV runs here on **our own llama.cpp port**, not on the authors' code. Its attention matches their reference (relative error about 2e-4)
  up to 82,379 picture tokens. The list of far cells to read is taken from the port itself, and longer inputs were not compared.
- We shrank LastKV to 4-bit ourselves, without an importance matrix. The normal file (Unsloth's) had one. Full-precision LastKV was not tested. 4-bit alone is not the cause: with sharing off the same 4-bit file does fine.
- At a few stops a big object hides the table's number (fully at table 12 with the yellow cereal box and table 26 with the dinosaur backpack). All three setups missed "which table" there. It is the same for all of them.
- Longer walks also have more repeat visits, so length and repetition are mixed.
- One recorded walk for up to 47.5 minutes and another for 130, with 3 to 161 questions per score. Trust big gaps, not one or two answers.

## How the local Qwen worker is set up

![The test script sends pictures and a question, the worker answers](pictures/setup.png)

- **The worker** is `llama-server` from llama.cpp, running on the same PC. [`serve.sh`](serve.sh) starts it with one conversation at a time and all layers on the GPU.
  Qwen's 11 GB lookup table stays in normal RAM.
- **The orchestrator** is [`remember.py`](remember.py), a plain Python script. It lists the pictures with their times, adds one question,
  sends the request, checks the answer by code and saves it. No other AI model is involved in asking or grading.
- **The camera feed is 0.5 Hz**: one 384×288 picture every 2 seconds, about 108 tokens each. It is not a live feed. The walk is recorded first, then sent as one long message.
- **The walk is read once.** The server keeps it in GPU memory, so every later question reads only itself.

### A request

`python example.py` prints one. This is the real request for one table (two pictures, 2 seconds apart), sent to `http://127.0.0.1:8099/v1/chat/completions`:

```json
{
  "messages": [
    {"role": "system", "content": "You are the eyes and memory of a humanoid robot that walks past numbered tables. You get what your head camera saw, one picture every 2 seconds, each with its time since the start (minutes:seconds). Answer questions about it briefly."},
    {"role": "user", "content": [
      {"type": "text", "text": "13:25"},
      {"type": "image_url", "image_url": {"url": "file://walk46/f/00402.jpg"}},
      {"type": "text", "text": "13:27"},
      {"type": "image_url", "image_url": {"url": "file://walk46/f/00403.jpg"}},
      {"type": "text", "text": "Which number is on the table's sign, and which three things are on the table, left to right?"}
    ]}
  ],
  "max_tokens": 60, "temperature": 0, "cache_prompt": true,
  "chat_template_kwargs": {"effort": "off", "enable_thinking": false}
}
```

| 13:25 | 13:27 |
|---|---|
| ![](data/walk46/f/00402.jpg) | ![](data/walk46/f/00403.jpg) |

The `file://` links are read by the server from `data/` (`--media-path`). Pictures can also go inside the request as base64, but the server
takes at most 100 MB per request, and two hours of pictures are more than that.

### The reply

The useful part of what normal Qwen4 sent back:

```json
{
  "reply": "The number on the sign is 11. From left to right, the objects are a mango, a spoon, and a garlic press.",
  "prompt_tokens": 329,
  "seconds_reading": 0.31,
  "seconds_writing": 0.14
}
```

The last object is really a hand bell, so this is also an example of a naming mistake. Objects that the model did not recognise when shown
only their own table are left out of the memory questions ([`recognise.json`](data/recognise.json)).

### Asking about a long walk

The test sends the whole walk as the first message, a fixed "I have seen it." as the model's turn, and the question as the next message:

```
system     You are the eyes and memory of a humanoid robot ...
user       0:01 [picture] 0:03 [picture] 0:05 [picture] ...
assistant  I have seen it.
user       The walk is over. Which three things were on table 5 the first time you stopped there? ...
```

`python example.py 8` does this with 8 minutes (240 pictures) and two questions. Normal Qwen4:

| Question | Reply | Tokens in total | Read now | From memory | Reading time |
|---|---|---|---|---|---|
| Which three things were on table 5 the first time you stopped there? | broccoli, apple, tomato (right) | 27,481 | 27,412 | 69 | 10.8 s |
| Did you see a globe on any table? | No (right) | 27,473 | 29 | 27,444 | 0.06 s |

### Does it understand time?

It has no clock. Each picture has its time written in front of it, so "at 12:33" is something the model can look up in what it read.
Normal Qwen4, on the 47.5-minute walk:

- **Given a time, say what was on the table:** 104.3 of 106. About half of those times are not exactly on a picture, and it did as well on them.
- **Given an object, tell the time:** when it named the right table, its time was within 5 seconds in 25 of 27 cases.
- **History without a time** ("the last time you stopped there", "the very next table"): about 9 of 38 when it answers at once, 34 of 38 when it may think first.

## Run it yourself

You need Linux, an NVIDIA card with 32 GB (we used an RTX 5090), CUDA with cuBLAS and about 48 GB of RAM or more.
Free disk: about 37 GB for normal Qwen4 only. For LastKV too, about 170 GB while converting and 73 GB afterwards.
The camera pictures are in this repo, so **the memory test needs no robot model and no simulator**.

```bash
bash setup/1_build.sh        # llama.cpp at a pinned commit + patches/lastkv-llama.cpp.patch
bash setup/2_models.sh       # normal Qwen4 (36 GB), its picture reader, the LastKV adapters
bash setup/3_convert.sh      # reads LastKV from Hugging Face and makes the 4-bit file (skip it if you only want normal Qwen4)

bash with_server.sh base 32768 256 python3 example.py            # one request, to see that it works
bash with_server.sh base 32768 256 python3 remember.py base --minutes 8

bash sweep.sh base "8 47.5"       # the two main questions at a short and a long walk: normal Qwen4,
bash sweep.sh lastkv "8 47.5"     # LastKV,
bash sweep.sh nosharing "8 47.5"  # and LastKV with KV sharing off. Without the lengths: every point in the plots
                                  # (these three take about 20 minutes together)

bash run_all.sh base         # the other tests too; roughly 1 hour
bash run_all.sh lastkv       # roughly 2 hours
```

If the build does not find cuBLAS (some CUDA installs leave it out), pass its place with `CMAKE_ARGS="-DCUDA_cublas_LIBRARY=... -DCUDA_cublasLt_LIBRARY=..." bash setup/1_build.sh`.

Paths can be changed in [`config.sh`](config.sh). Your answers go to `runs/`. Expect small differences: run again from a fresh copy at 8 and 47.5 minutes, normal Qwen4 and sharing off gave the same answers word for word, and LastKV got 44.0 instead of 43.2 of 106 and 11 instead of 10 of 31.

**Watch your RAM.** Without the two `MALLOC_` settings in `serve.sh` the server grew to over 80 GB and took other programs down.
On a desktop, put a hard limit on it: `systemd-run --user --scope -p MemoryMax=36G -p MemorySwapMax=0 bash run_all.sh lastkv`.

Without a GPU you can still check our numbers: `python check/questions.py` makes all questions again and scores our saved answers again.

## What is here

| | |
|---|---|
| `remember.py`, `ask.py` | the memory test, and the requests it sends |
| `recall.py` | hidden codes in long text |
| `example.py` | one request and its reply |
| `run_all.sh`, `with_server.sh`, `serve.sh` | run everything, start and stop the model |
| `sweep.sh` | the runs behind the two plots: `base`, `lastkv` or `nosharing` |
| `results/`, `summarize.py`, `plot.py` | our answers, the scores, the plot |
| [`TABLES.md`](TABLES.md), `table_list.py` | every table stop at 47.5 minutes with its picture, questions and answers |
| `data/` | the camera pictures (5,328 of them) and what was really on the tables |
| `setup/`, `patches/` | the build, the downloads, the LastKV port and the conversion |
| `check/` | compare the port with the authors' code (`check/run.sh`), check our scores (`check/questions.py`) |
| `walk/` | make a new walk: [walk/README.md](walk/README.md) |

## Related repos

- [x2-perception](https://github.com/meetsitaram/x2-perception): the walking code used here
- [x2-acp-contact-planner-tracker](https://huggingface.co/tinkerbuggy/x2-acp-contact-planner-tracker): the walking policy
- [sonic-x2](https://github.com/meetsitaram/sonic-x2): another X2 walking policy, ready to play in MuJoCo (not used here)
- [terrain-park](https://github.com/meetsitaram/terrain-park): terrains and captures the walking policy was trained with

## Licences and credits

The code here is MIT, the patch follows llama.cpp (MIT). The pictures are CC BY 4.0, because they show objects under that licence. See [CREDITS.md](CREDITS.md).

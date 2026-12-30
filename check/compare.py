"""Compare the llama.cpp LastKV attention with the authors' FP32 reference on dumped activations of the real model."""
import os, sys, json, types
from pathlib import Path
import numpy as np, torch
sys.path.insert(0, os.environ.get("LASTKV_REPO", str(Path(__file__).resolve().parents[1] / "LastKV")))
from lastkv.models.qwen4.qwen4_lastkv_modes import qwen4_multizone_fp32_reference as ref
from safetensors.torch import load_file
d, N, UB = Path(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
C, SINK, DON = 2048, 1024, 27
CONS = [3, 7, 11, 15, 19, 23, 31, 35, 39]
ad = {k.split(".", 1)[1]: v for k, v in load_file(os.environ["MODELS"] + "/lastkv_alphas.safetensors").items()}
bp = types.SimpleNamespace(**ad, layer_to_idx={l: i for i, l in enumerate(CONS)}, num_kv_heads=2, num_q_heads=16, rope_dim=64,
                           use_cross_head_dual_donor=True, use_dyn_adapter=True, use_kv_adapter=True, k_norm_gain=None)
T = {"f32": np.float32, "i32": np.int32, "f16": np.float16}
def load(u, name):
    ty, *sh = (d / f"{u}_{name}.txt").read_text().split()
    return torch.from_numpy(np.fromfile(d / f"{u}_{name}.bin", T[ty]).reshape([int(x) for x in sh]))
if N:
    last = N // UB - 1
else:                                   # pictures: ubatches of different sizes, compare the last one (UB is ignored)
    last = max(int(f.name.split("_")[0]) for f in d.glob("*_lastkv_out-39.txt"))
    size = [int((d / f"{u}_Kcur-3.txt").read_text().split()[2]) for u in range(last + 1)]
    N, UB = sum(size), size[-1]
    print("tokens", N, "last ubatch", UB)
start = N - UB
def cat(name): return torch.cat([load(u, name)[0] for u in range(last + 1)]).transpose(0, 1)[None]  # [1, H, KV, D]
kd, vd = cat(f"Kcur-{DON}"), cat(f"Vcur-{DON}")
half = lambda x: x.half().float()   # the caches hold F16
for il in [int(x) for x in sys.argv[4].split(",")]:
    q = load(last, f"Qcur-{il}")                       # [1, T, 16, 256]
    ko, vo = half(cat(f"Kcur-{il}")), half(cat(f"Vcur-{il}"))
    sel, live = load(last, f"lastkv_sel-{il}")[0, 0].long(), load(last, f"lastkv_live-{il}")[0, 0]
    m = torch.zeros(1, 1, UB, N, dtype=torch.bool)
    for t in range(UB):
        m[0, 0, t, sel[t][live[t] > 0]] = True
    prev = max(SINK, start - C)
    out = ref(q, ko[:, :, start:], vo[:, :, start:], half(kd)[:, :, :start], half(vd)[:, :, :start],
              ko[:, :, prev:start], vo[:, :, prev:start], ko[:, :, :SINK], vo[:, :, :SINK], il, bp, 1 / 16.0, start, start,
              chunk_size=C, sink_tokens=SINK, prev_chunk_mode="sliding_1c", sel_mask=m)
    mine = load(last, f"lastkv_out-{il}")
    far = (m[0, 0] & (torch.arange(N)[None] >= SINK) & (torch.arange(N)[None] <= (start + torch.arange(UB))[:, None] - C)).sum(1).float().mean()
    e = (mine - out).norm() / out.norm()
    cos = torch.nn.functional.cosine_similarity(mine.reshape(UB, -1), out.reshape(UB, -1)).min()
    print(f"layer {il:2d}: relative error {e:.2e}, worst-token cosine {cos:.6f}, far cells read per token {far:.0f}")

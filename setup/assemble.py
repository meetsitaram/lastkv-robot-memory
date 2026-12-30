"""Shrink the LastKV weights to the per-tensor types of the 4-bit normal Qwen4 and add the base's n-gram table.

The table is the same in both models (128 of 128 shards matched in a sampled check), so it is copied, not converted.
"""
import os, re, glob, subprocess, sys
from pathlib import Path
import numpy as np
LLAMA, D = Path(os.environ["LLAMA"]), Path(os.environ["MODELS"])          # set by config.sh
sys.path.insert(0, str(LLAMA / "gguf-py"))
import gguf

SRC, MID, OUT = D / "lastkv-bf16.gguf", D / "lastkv-q4-notable.gguf", Path(os.environ["LASTKV"])
BASE = sorted(glob.glob(re.sub(r"-00001-of-", "-*-of-", os.environ["BASE"])))
assert BASE, "normal Qwen4 not found, see config.sh"
PLE = "per_layer_token_embd.weight"

base = {t.name: t for f in BASE for t in gguf.GGUFReader(f).tensors}
src = {t.name: t for t in gguf.GGUFReader(SRC).tensors}
missing = [n for n in src if n not in base and ".lastkv." not in n]
assert not missing, missing[:10]
rules = []
for n, t in src.items():
    ty = "F32" if ".lastkv." in n else base[n].tensor_type.name
    if len(t.shape) > 1:                                    # a rule for every matrix: without one, quantize picks its own type
        rules += ["--tensor-type", f"^{n.replace('.', chr(92) + '.')}$={ty.lower()}"]
if not MID.exists():
    subprocess.run(["nice", "-n", "10", str(LLAMA / "build/bin/llama-quantize"), *rules, str(SRC), str(MID), "Q4_K_M", "16"], check=True)

r = gguf.GGUFReader(MID)
bad = [(t.name, t.tensor_type.name, base[t.name].tensor_type.name) for t in r.tensors if t.name in base and t.tensor_type != base[t.name].tensor_type]
print("tensors whose type differs from the base file:", len(bad), bad[:8])
w = gguf.GGUFWriter(OUT, "qwen4exp")
for k, f in r.fields.items():
    if k.startswith("GGUF.") or k == "general.architecture":
        continue
    vt = f.types[0]
    w.add_key_value(k, f.contents(), vt, f.types[-1] if vt == gguf.GGUFValueType.ARRAY else None)
if "qwen4exp.embedding_length_per_layer_input" not in r.fields:
    w.add_embedding_length_per_layer_input(int(base[PLE].shape[0]))
tensors = [*r.tensors, base[PLE]]
for t in tensors:
    w.add_tensor_info(t.name, t.data.shape, t.data.dtype, t.data.nbytes, t.tensor_type)
w.write_header_to_file(); w.write_kv_data_to_file(); w.write_ti_data_to_file()
for t in tensors:
    w.write_tensor_data(np.asarray(t.data))
w.close()
print("wrote", OUT, OUT.stat().st_size / 1e9, "GB")

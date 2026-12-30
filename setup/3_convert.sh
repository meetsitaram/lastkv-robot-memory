#!/bin/bash
# LastKV checkpoint (read straight from Hugging Face) -> 16-bit GGUF (70 GB) -> the 4-bit file used here (36 GB).
# The converter always reads the newest version of the checkpoint; ours was the one in config.sh (LASTKV_REV).
set -e; cd "$(dirname "$0")/.."; . ./config.sh
[ -f "$MODELS/lastkv-bf16.gguf" ] || {
  (cd "$LLAMA" && LASTKV_ALPHAS="$MODELS/lastkv_alphas.safetensors" QWEN4_SKIP_PLE_TABLE=1 "$PY" convert_hf_to_gguf.py --remote ZefanCai/LastKV-Qwen4-Preview --outtype bf16 --no-mtp --outfile "$MODELS/lastkv-bf16.part.gguf")
  mv "$MODELS/lastkv-bf16.part.gguf" "$MODELS/lastkv-bf16.gguf"; }
"$PY" setup/assemble.py
echo "Done. lastkv-bf16.gguf and lastkv-q4-notable.gguf in $MODELS are no longer needed."

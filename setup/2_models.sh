#!/bin/bash
# Downloads normal Qwen4 (4-bit, 36 GB), its picture reader and the LastKV adapters, all at the versions we used.
set -e; cd "$(dirname "$0")/.."; . ./config.sh; mkdir -p "$MODELS"
[ -d .venv ] || python3 -m venv .venv; .venv/bin/pip install -q -r requirements.txt
get() { .venv/bin/python -c "import sys; from huggingface_hub import snapshot_download as s; s(sys.argv[1], revision=sys.argv[2], local_dir=sys.argv[3], allow_patterns=sys.argv[4:])" "$@"; }
get unsloth/Qwen4-35B-A3B-GGUF $BASE_REV "$MODELS" 'UD-Q4_K_XL/*' mmproj-BF16.gguf
get ZefanCai/LastKV-Qwen4-Preview $LASTKV_REV "$MODELS" lastkv_alphas.safetensors

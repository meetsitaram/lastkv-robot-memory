# Where things live. Override any of these from the environment.
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
export MODELS="${MODELS:-$ROOT/models}"                       # needs about 170 GB while converting, 73 GB afterwards
export LLAMA="${LLAMA:-$ROOT/llama.cpp}"
export BASE="${BASE:-$MODELS/UD-Q4_K_XL/Qwen4-35B-A3B-UD-Q4_K_XL-00001-of-00002.gguf}"
export MMPROJ="${MMPROJ:-$MODELS/mmproj-BF16.gguf}"
export LASTKV="${LASTKV:-$MODELS/lastkv-qwen4-q4.gguf}"
export PORT="${PORT:-8099}"
if [ -z "$PY" ]; then if [ -x "$ROOT/.venv/bin/python" ]; then PY="$ROOT/.venv/bin/python"; else PY=python3; fi; fi; export PY
# the exact versions this was run with
LLAMA_COMMIT=3b1e598c6fceb1e7919c8e949b15fba9e2299ddd         # ggml-org/llama.cpp
BASE_REV=3260a77d6f04ad2a5b227b1915b6a1d148140fad             # unsloth/Qwen4-35B-A3B-GGUF (the file has been updated since)
LASTKV_REV=d48c500c8eb7e7bc4a8b2279c2d87c054223d569           # ZefanCai/LastKV-Qwen4-Preview
LASTKV_CODE=dd67890eaf3875bac361d2b0a53b2f0030a97cb2          # Zefan-Cai/LastKV, only for check/

#!/bin/bash
# Gets llama.cpp at the pinned commit, adds the LastKV patch and builds the server with CUDA.   Extra flags: CMAKE_ARGS="..."
set -e; cd "$(dirname "$0")/.."; . ./config.sh
if [ ! -d "$LLAMA" ]; then
  git init -q "$LLAMA"; git -C "$LLAMA" fetch -q --depth 1 "${LLAMA_URL:-https://github.com/ggml-org/llama.cpp}" $LLAMA_COMMIT; git -C "$LLAMA" checkout -q FETCH_HEAD
  git -C "$LLAMA" apply "$ROOT/patches/lastkv-llama.cpp.patch"
fi
cmake -S "$LLAMA" -B "$LLAMA/build" -DCMAKE_BUILD_TYPE=Release -DGGML_CUDA=ON $CMAKE_ARGS
cmake --build "$LLAMA/build" -j "${JOBS:-8}" --target llama-server llama-quantize

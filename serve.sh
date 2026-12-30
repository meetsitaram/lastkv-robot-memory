#!/bin/bash
# serve.sh base|lastkv CONTEXT UBATCH   one conversation at a time, all layers on the GPU, Qwen's lookup table in RAM
cd "$(dirname "$0")"; . ./config.sh
case $1 in base) M=$BASE;; lastkv) M=$LASTKV;; *) echo "base or lastkv?"; exit 2;; esac
export MALLOC_ARENA_MAX=2 MALLOC_MMAP_THRESHOLD_=131072      # without these two the server grew to over 80 GB of RAM
exec "$LLAMA/build/bin/llama-server" -m "$M" --mmproj "$MMPROJ" --media-path "$ROOT/data" -c "$2" -ub "$3" -b 2048 -np 1 -ngl 99 -fit off -fa on --no-warmup --cache-ram 0 --host 127.0.0.1 --port "$PORT" --jinja

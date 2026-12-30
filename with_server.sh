#!/bin/bash
# with_server.sh base|lastkv CONTEXT UBATCH COMMAND...   starts the model, runs the command, stops the model
K=$1 C=$2 U=$3; shift 3; cd "$(dirname "$0")"; . ./config.sh; mkdir -p logs; L=logs/serve-$K.log
curl -sf "http://127.0.0.1:$PORT/health" >/dev/null && { echo "something already answers on port $PORT"; exit 3; }
bash serve.sh "$K" "$C" "$U" > $L 2>&1 & S=$!; trap 'kill $S 2>/dev/null; wait $S 2>/dev/null' EXIT
for i in $(seq 300); do curl -sf "http://127.0.0.1:$PORT/health" >/dev/null && break; kill -0 $S 2>/dev/null || { echo "the model did not start"; grep -iE 'error|fail|memory' $L | head -5; exit 3; }; sleep 1; done
"$@"; r=$?; echo "GPU memory in use: $(nvidia-smi --query-gpu=memory.used --format=csv,noheader)"; exit $r

#!/bin/bash
# check/run.sh [PICTURES]   runs LastKV on the first PICTURES (default 80) of the walk and compares its attention, layer by layer,
# with the authors' own reference code. 80 pictures: about 9,000 tokens. 720: about 82,000 tokens and 4 GB of files in check/out.
set -e; cd "$(dirname "$0")/.."; . ./config.sh; D=check/out; rm -rf $D; mkdir -p $D
[ -d "${LASTKV_REPO:-LastKV}" ] || { git clone -q https://github.com/Zefan-Cai/LastKV LastKV; git -C LastKV checkout -q $LASTKV_CODE; }
cmake --build "$LLAMA/build" -j "${JOBS:-8}" --target mtmd > /dev/null
g++ -w -O2 -std=c++17 -I"$LLAMA/include" -I"$LLAMA/ggml/include" -I"$LLAMA/tools/mtmd" check/dumpimg.cpp -o check/dumpimg -L"$LLAMA/build/bin" -lmtmd -lllama -lggml -lggml-base -Wl,-rpath,"$LLAMA/build/bin" $CHECK_LDFLAGS
N="Qcur-3"; for l in 3 7 11 15 19 23 31 35 39; do N="$N,Qcur-$l,Kcur-$l,Vcur-$l,lastkv_sel-$l,lastkv_live-$l,lastkv_out-$l"; done; N="$N,Kcur-27,Vcur-27"
mkdir -p logs; check/dumpimg "$LASTKV" "$MMPROJ" data/walk46/f 0 "${1:-80}" $D "$N" > logs/check.log 2>&1 || { tail -5 logs/check.log; exit 1; }
"$PY" check/compare.py $D 0 0 3,7,11,15,19,23,31,35,39

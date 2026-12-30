#!/bin/bash
# run_all.sh base|lastkv   every memory test for one model. Answers go to runs/.   base: about 1 hour, lastkv: about 2 hours (RTX 5090)
K=$1; cd "$(dirname "$0")"; . ./config.sh
case $K in
  base)   C=172032 U=256; LEN="8 12 16 24 47.5"; TXT="16000 120000"; TC=131072;;
  lastkv) C=172032 U=128; LEN="8 12 16 24 47.5"; TXT="16000 32000 64000 120000 200000 400000"; TC=425984;;
  *) echo "base or lastkv?"; exit 2;; esac
bash with_server.sh $K $C $U bash -c "
  for m in $LEN; do \$PY remember.py $K --minutes \$m; done
  for m in 8 24 47.5; do \$PY remember.py $K-text --minutes \$m --as-text --kinds what,where,never; done
  for m in 24 47.5; do \$PY remember.py $K-think --minutes \$m --think --kinds next,latest; done"
bash with_server.sh $K $TC $U $PY recall.py $K $TXT
if [ $K = lastkv ]; then bash with_server.sh lastkv 475136 128 $PY remember.py lastkv --walk data/walk130 --minutes 130 --kinds what,where,never
else bash with_server.sh base 229376 512 $PY recall.py base 219000; fi          # the longest text normal Qwen4 could hold here
$PY summarize.py runs

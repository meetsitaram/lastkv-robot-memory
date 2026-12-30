#!/bin/bash
# sweep.sh base|lastkv   the two main questions at many walk lengths, about 90 table questions each. Answers: runs/sweep-MODEL-MINUTES.jsonl
K=$1; cd "$(dirname "$0")"; . ./config.sh; Q="--kinds where,what --what 90"
case $K in base) U=256;; lastkv) U=128;; *) echo "base or lastkv?"; exit 2;; esac
bash with_server.sh $K 172032 $U bash -c "for m in 4 6 8 10 12 14 16 20 24 28 32 36 40 44 47.5; do \$PY remember.py sweep-$K --minutes \$m $Q; done"
if [ $K = base ]; then bash with_server.sh base 212992 128 $PY remember.py sweep-base --walk data/walk130 --minutes 60 $Q
else bash with_server.sh lastkv 475136 128 bash -c "for m in 60 75 90 110 130; do \$PY remember.py sweep-lastkv --walk data/walk130 --minutes \$m $Q; done"; fi

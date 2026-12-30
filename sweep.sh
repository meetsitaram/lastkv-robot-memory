#!/bin/bash
# sweep.sh base|lastkv|nosharing ["8 47.5"]   the two main questions at many walk lengths, or only at the ones you give (4 to 47.5 minutes)
# Answers: runs/sweep-base-*, sweep-lastkv-*, nosharing-*.jsonl
# nosharing: the LastKV weights, but every layer keeps and reads its own notes
cd "$(dirname "$0")"; . ./config.sh; Q="--kinds where,what --what 90"; K=$1 N=sweep-$1 U=256 LONG=60 C=212992 LEN=${2:-4 8 12 16 20 24 28 32 40 47.5}
case $1 in base) ;; lastkv) U=128 LONG="60 130" C=475136;; nosharing) K=lastkv N=nosharing LONG=; export LASTKV_SHARING=off;; *) echo "base, lastkv or nosharing?"; exit 2;; esac
[ -z "$2" ] || LONG=
bash with_server.sh $K 172032 $U bash -c "for m in $LEN; do \$PY remember.py $N --minutes \$m $Q; done"
[ -z "$LONG" ] || bash with_server.sh $K $C 128 bash -c "for m in $LONG; do \$PY remember.py $N --walk data/walk130 --minutes \$m $Q; done"

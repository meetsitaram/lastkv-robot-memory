#!/bin/bash
# Gets the walking code and the walking policy from our other places. The robot's own meshes: see walk/README.md.
set -e; cd "$(dirname "$0")"; X="${X2_PERCEPTION:-../../x2-perception}"
[ -d "$X" ] || { git clone -q https://github.com/meetsitaram/x2-perception "$X"; git -C "$X" checkout -q d5dffd43596f43ad50bf7595bd09666d9bbe3720; }
mkdir -p out/policy; U=https://huggingface.co/tinkerbuggy/x2-acp-contact-planner-tracker/resolve/3a14aecf8b5b137eaa5797c4911f4b693f868de1
for f in actor.npz adapter_card.json meta.json obs_check.npz planner_attn.onnx tracker.onnx; do [ -f out/policy/$f ] || curl -sfL -o out/policy/$f $U/$f; done; ls out/policy

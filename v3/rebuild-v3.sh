#!/bin/bash
set -e
cd /workspace/slides/gene-film-deck-blOzYw
export PATH=/opt/sand/sand-host/officekit-ts/bin:$PATH
node build-src/deck-v3.js && NOAGE=1 node build-src/deck-v3.js
for f in v3/v3-gen.pptx v3/v3-web-gen.pptx; do office validate $f --repair | tail -1; done
rm -rf v3/unpacked && office unpack v3/v3-gen.pptx v3/unpacked >/dev/null && office pptx clean v3/unpacked >/dev/null
office pack v3/unpacked Film-Pitch-Deck-DRAFT-v3.pptx --original v3/v3-gen.pptx >/dev/null
office validate Film-Pitch-Deck-DRAFT-v3.pptx --original v3/v3-gen.pptx | tail -1
office pptx check-overlap Film-Pitch-Deck-DRAFT-v3.pptx | tail -6 || true
N=$(ls -d renders/v3-* 2>/dev/null | wc -l); R=renders/v3-$((N+1)); RW=renders/v3web-$((N+1))
office render Film-Pitch-Deck-DRAFT-v3.pptx $R/ >/dev/null
office pptx thumbnail-grid Film-Pitch-Deck-DRAFT-v3.pptx $R/grid.jpg --cols 3 --per-grid 12 >/dev/null
office render v3/v3-web-gen.pptx $RW/ >/dev/null
python3 v3/build_web_v3.py $RW
for spec in "desktop 1440,810 1" "desktop 1440,810 15" "desktop 1440,810 12" "desktop 1440,810 30" "phone 390,844 1" "phone 390,844 12" "phone 390,844 28" "phone-land 844,390 15" "phone-land 844,390 30"; do set -- $spec
  google-chrome --headless=new --no-sandbox --hide-scrollbars --autoplay-policy=no-user-gesture-required --window-size=$2 --virtual-time-budget=6000 --screenshot=$PWD/$R/web-$1-s$3.png "file://$PWD/web-v3/index.html#$3" 2>/dev/null; done
echo "RENDER $R"

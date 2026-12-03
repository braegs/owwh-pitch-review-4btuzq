#!/bin/bash
# Usage: bash v2/rebuild.sh [COVER.jpg]   (re-samples palette + crop when a cover path is given)
set -e
cd /workspace/slides/gene-film-deck-blOzYw
export PATH=/opt/sand/sand-host/officekit-ts/bin:$PATH
[ -n "$1" ] && python3 v2/sample.py "$1"
python3 v2/make_brush.py
node build-src/deck-v2.js
office validate v2/v2-gen.pptx --repair | tail -1
cp v2/v2-gen.pptx v2/start-v2.pptx
rm -rf v2/unpacked && office unpack v2/start-v2.pptx v2/unpacked >/dev/null
office pptx clean v2/unpacked >/dev/null
office pack v2/unpacked Film-Pitch-Deck-DRAFT-v2.pptx --original v2/start-v2.pptx >/dev/null
office validate Film-Pitch-Deck-DRAFT-v2.pptx --original v2/start-v2.pptx | tail -1
office pptx check-overlap Film-Pitch-Deck-DRAFT-v2.pptx | tail -6 || true
N=$(ls -d renders/v2-* 2>/dev/null | wc -l); R=renders/v2-$((N+1))
office render Film-Pitch-Deck-DRAFT-v2.pptx $R/ >/dev/null
office pptx thumbnail-grid Film-Pitch-Deck-DRAFT-v2.pptx $R/grid.jpg --cols 3 --per-grid 12 >/dev/null
python3 v2/build_web.py $R
for spec in "desktop 1440,810 1" "desktop 1440,810 28" "phone 390,844 1" "phone 390,844 28" "phone-landscape 844,390 13"; do set -- $spec
  google-chrome --headless=new --no-sandbox --hide-scrollbars --window-size=$2 --virtual-time-budget=3000 --screenshot=$PWD/$R/web-$1-s$3.png "file://$PWD/web/index.html#$3" 2>/dev/null; done
echo "RENDER $R"

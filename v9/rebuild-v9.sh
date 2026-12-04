#!/bin/bash
set -e
cd /workspace/slides/gene-film-deck-blOzYw
export PATH=/opt/sand/sand-host/officekit-ts/bin:$PATH
node build-src/deck-v9.js && NOAGE=1 node build-src/deck-v9.js
for f in v9/v9-gen.pptx v9/v9-web-gen.pptx; do office validate $f --repair | tail -1; done
rm -rf v9/unpacked && office unpack v9/v9-gen.pptx v9/unpacked >/dev/null && office pptx clean v9/unpacked >/dev/null
office pack v9/unpacked Film-Pitch-Deck-DRAFT-v9.pptx --original v9/v9-gen.pptx >/dev/null
office validate Film-Pitch-Deck-DRAFT-v9.pptx --original v9/v9-gen.pptx | tail -1
office pptx check-overlap Film-Pitch-Deck-DRAFT-v9.pptx | tail -6 || true
R=renders/v9; RW=renders/v9web; rm -rf $R $RW
office render Film-Pitch-Deck-DRAFT-v9.pptx $R/ >/dev/null
office pptx thumbnail-grid Film-Pitch-Deck-DRAFT-v9.pptx $R/grid.jpg --cols 3 --per-grid 12 >/dev/null
office render v9/v9-web-gen.pptx $RW/ >/dev/null
python3 v9/build_web_v9.py $RW
for spec in "desktop 1440,810 1" "desktop 1440,810 2" "desktop 1440,810 27" "desktop 1440,810 26" "phone 390,844 2" "desktop 1440,810 15" "desktop 1440,810 12" "desktop 1440,810 30" "phone 390,844 1" "phone 390,844 12" "phone 390,844 28" "phone-land 844,390 15" "phone-land 844,390 30"; do set -- $spec
  google-chrome --headless=new --no-sandbox --hide-scrollbars --autoplay-policy=no-user-gesture-required --window-size=$2 --virtual-time-budget=6000 --screenshot=$PWD/$R/web-$1-s$3.png "file://$PWD/web-v9/index.html#$3" 2>/dev/null; done
echo "RENDER $R"

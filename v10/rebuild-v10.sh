#!/bin/bash
set -e
cd /workspace/slides/gene-film-deck-blOzYw
export PATH=/opt/sand/sand-host/officekit-ts/bin:$PATH
node build-src/deck-v10.js && NOAGE=1 node build-src/deck-v10.js
for f in v10/v10-gen.pptx v10/v10-web-gen.pptx; do office validate $f --repair | tail -1; done
rm -rf v10/unpacked && office unpack v10/v10-gen.pptx v10/unpacked >/dev/null && office pptx clean v10/unpacked >/dev/null
office pack v10/unpacked Film-Pitch-Deck-DRAFT-v10.pptx --original v10/v10-gen.pptx >/dev/null
office validate Film-Pitch-Deck-DRAFT-v10.pptx --original v10/v10-gen.pptx | tail -1
office pptx check-overlap Film-Pitch-Deck-DRAFT-v10.pptx | tail -6 || true
R=renders/v10; RW=renders/v10web; rm -rf $R $RW
office render Film-Pitch-Deck-DRAFT-v10.pptx $R/ >/dev/null
office pptx thumbnail-grid Film-Pitch-Deck-DRAFT-v10.pptx $R/grid.jpg --cols 3 --per-grid 12 >/dev/null
office render v10/v10-web-gen.pptx $RW/ >/dev/null
python3 v10/build_web_v10.py $RW
for spec in "desktop 1440,810 1" "desktop 1440,810 2" "desktop 1440,810 27" "desktop 1440,810 26" "phone 390,844 2" "desktop 1440,810 15" "desktop 1440,810 12" "desktop 1440,810 30" "phone 390,844 1" "phone 390,844 12" "phone 390,844 28" "phone-land 844,390 15" "phone-land 844,390 30"; do set -- $spec
  google-chrome --headless=new --no-sandbox --hide-scrollbars --autoplay-policy=no-user-gesture-required --window-size=$2 --virtual-time-budget=6000 --screenshot=$PWD/$R/web-$1-s$3.png "file://$PWD/web-v10/index.html#$3" 2>/dev/null; done
echo "RENDER $R"

# Our World Without Hitler - pitch deck backup (Dec 3, 2026)

Full source backup of the pitch deck for Joshua Smith and Gene P. Abel. **This repository is public.**

Private source materials (Gene's returned copy, the Word copy guides, the raw book cover, and Gene's layout photo) are kept offline on Joshua's computer, not in this public repository.

## Deliverables
- `Film-Pitch-Deck-DRAFT.pptx` (v1), `-v2`, `-v3`, `-v4.pptx` - v4 is current (Gene's copy on slides 1-3; plain, no effects; static paper-aging edges).
- Live web version: https://braegs.github.io/owwh-pitch-review-4btuzq/ (branch `site`, deployed from `main/_payload` by `.github/workflows/pages.yml`).

## Source
- `build-src/deck.js`, `deck-v2.js`, `deck-v3.js`, `deck-v4.js` - PptxGenJS deck sources.
- `v2/` palette sampling, brush lettering, and the cover portrait crop used in the deck (`v2/assets/cover-portrait.jpg`); `v3/` aging overlays (`make_aging.py`), web builder, rebuild script; `v4/` web builder + `rebuild-v4.sh`.
- `v4/assets/` - all AI-generated images, raw AI videos and aging overlays used by v4 (v3 files that are identical live only in v4/assets); `v4/web-media/` compressed clips + posters; `v4/frames/` video verification strips.
- `guide-src/` - python-docx builders for the Word guides. `research/`, `ref/`, `notes/`, `NOTES.md` - research and notes.
- `renders/` - contact sheets, grids and web screenshots for the final render of each version (finish-2 = v1, v2-6, v3-2, v4-2).

## Rebuild v4
`bash v4/rebuild-v4.sh` (needs node + pptxgenjs, the officekit `office` CLI, ffmpeg, google-chrome). Not included: node_modules, caches, unpacked decks, intermediate *-gen.pptx.

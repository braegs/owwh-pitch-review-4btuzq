# Film Pitch Deck DRAFT - notes
Workflow: new-plain, one shot. Last phase run: finish (family -> storyboard -> build -> finish done in sequence).
Final: Film-Pitch-Deck-DRAFT.pptx (30 slides). Source program: build-src/deck.js (PptxGenJS); start.pptx = its output.

## Family / design
Base family: officekit `movie_production_pitch_deck` (copied to family/), re-tuned to match the "Dead Air" reference PDF:
bg 0B1219, panel 121C26, rules 3A4A59, tan kicker C8976A, cream headline F1ECE4, body C9D0D7, muted 8693A0.
Headline Georgia bold 34pt (serif per brief; reference uses Helvetica), body Arial 15-18pt, kicker 11pt caps, footer 9pt
"[TITLE] / FEATURE FILM CONCEPT" + tan page number. Image areas = "CONCEPT ART PLACEHOLDER" boxes with corner marks (no AI images).

## Layout catalog
cover (1,26); image-right text (2,4,7,8,12); three-column (3,5,6,9,10,11,14); big numbers 3-4 col + band (13,17,18,21,23);
table (15,16,22,25); bar chart + side notes (19,20); numbered steps (24); divider (27); sources list (28,29); 2x4 notes grid (30).

## Storyboard
1 Cover | 2 Premise | 3 At a glance | 4 Appeal | 5 World | 6 Two sides | 7 Lead | 8 Antagonist | 9 Ensemble | 10 Three acts |
11 Tone | 12 Business divider | 13 Opportunity/Ask | 14 Budget | 15 Genre comps | 16 Recent comps | 17 What comps say |
18 11.22.63 | 19 Intl share chart | 20 Netflix long tail | 21 Tennessee | 22 Alternatives | 23 ILLUSTRATIVE match stack |
24 Casting path | 25 Wish list | 26 Closing | 27 Appendix divider | 28 Sources comps | 29 Sources finance/casting | 30 Notes/assumptions

## Facts and sources (all URLs also in slide notes + slides 28-29)
The Numbers: Valkyrie $90M / $203.9M; Final Countdown WW $56.6M (budget $12.5M per Variety 1980 via Wikipedia);
Inglourious Basterds $70M / $316.8M; Oppenheimer $100M / $986.2M; Devotion $90M / $21.5M; Ministry $60M / $27.0M; Tomorrow War $200M budget.
Box Office Mojo: The Covenant $55M / $21.9M. Masters of the Air $250M (THR via Wikipedia). Six Triple Eight 41.1M views H2 2024 (FlixPatrol from Netflix report).
Netflix What We Watched Jan-Jun 2026 xlsx (checked): 11.22.63 S1 71.7M hrs / 9.9M views; Inglourious 7.5M; Six Triple Eight 3.8M; Oppenheimer 3.3M; Covenant 2023 2.3M.
11.22.63 5.31M adult viewers (Symphony via Variety, Decider Jun 22 2016). TN grant page checked Dec 3 2026. FFA 2027 overview PDF checked (up to 30%, max EUR 10M).
Birth dates: Wikipedia raw infoboxes. Agencies: from Page "Film Funding & Lead Actor Plan" trade sources (not re-verified individually).

## Defects left
- Fonts Georgia/Arial render on box as Gelasio/Arimo (metric-compatible); fine in PowerPoint.
- Story slides are bracketed placeholders by design.

## v2 (edit, Dec 3 10:00) - status: BLOCKED on cover images
- Source: build-src/deck-v2.js (theme engine: fade slides 1-5 dark0 -> brown -> mid-tan -> tan; dividers 12/27 and closing 26 dark; text colour auto-picked by WCAG contrast).
- Palette in v2/palette.json is PROVISIONAL (from the written description; not sampled). The cover JPEG and Gene's layout photo were not readable by the subagent (private files).
- One-command finish once the cover is in the folder: `bash v2/rebuild.sh v2/ref/cover.jpg` (samples palette with PIL, crops portrait+circle to v2/assets/cover-portrait.jpg, rebuilds pptx, renders, rebuilds web/, takes screenshots). Optional v2/regions.json overrides crop/jacket/dark boxes (fractions).
- Title lockup fonts: Impact (renders as Anton on box) + Knewave (not on Office machines; falls back in PowerPoint).

## v2 fix (Dec 3 ~10:20) - deck done
- Cover + layout read from v2/ref/. Palette SAMPLED (v2/palette.json via v2/sample.py + v2/regions.json). Crop checked by eye: regions.json crop [0.215,0.288,0.98,0.735], aspect 1.17, framed.
- Slide 1 relaid per Gene's sheet: kicker, centred lockup (Impact white + brush 'hitler' PNG), brush tagline PNG, MOVIE CONCEPT, framed portrait right. Slide 26 mirrors it.
- Fade: 3D3933 -> 513B2A -> 7B5940 -> C49C7B -> E3C9B2 (slides 1-5); dark slides 12, 26, 27.
- Rebuild: bash v2/rebuild.sh v2/ref/cover.jpg

## v3 (Dec 3, 2026)
- Film-Pitch-Deck-DRAFT-v3.pptx (static base template, no transitions/animations) + web-v3/ (zip: Film-Pitch-Deck-Web-v3.zip, 8.5MB).
- Source: build-src/deck-v3.js, v3/build_web_v3.py, v3/make_aging.py, v3/rebuild-v3.sh (takes ~35s; run in background).
- Slides 12 + 27 now tan; 26 kept dark as an intentional bookend to slide 1.
- AI art: slides 2,4,7,8,12,27 (v3/assets/img-*.jpg), caption "AI-GENERATED CONCEPT ART". Same files in pptx and web.
- Videos (web only): premise-city slide 2, projector slide 12, smoke overlay slides 1+26.
- Aging overlay level = round(9*(i/29)^1.15), aging-0..9.png; kicker/muted contrast min raised to 5.6 so aged edges stay >=4.5 (worst measured 5.34 on slide 30).

## v4 (edit, Dec 3, 2026 ~1:00 PM CT) - deck done
- Input: gene-copy/Gene-Copy-Returned.docx (no comments; answers in slides 1, 2, 3 only). Extract: gene-copy/gene-answers.txt.
- Film-Pitch-Deck-DRAFT-v4.pptx (plain, static aging edges) + web-v4/ (zip Film-Pitch-Deck-Web-v4.zip) + Gene-Copy-Guide-v2.docx (open items only: 4-11, 26 + business Qs).
- Source: build-src/deck-v4.js, v4/build_web_v4.py, v4/rebuild-v4.sh, guide-src/build_guide_v2.py.
- Gene's copy used: slide 1 hook; slide 2 headline + premise + "How do you live without a past?"; slide 3 genre/format/setting. Title typo "WIHOUT" not carried over.
- Derived from his copy: slide 5 labels (Germany 1919 / New York and San Jose / The Vortex), slide 7 name Sam Weiss (lead inferred - confirm), slide 9 Ben Stein + girlfriends, act-one prompt, tone prompt, slide 30 story-pages note.
- New AI media: img-premise-vortex (slide 2), img-lead-sam-cave (7), img-closing-battle-circle (26, Gene's cover-art idea); vid-premise-vortex (web slide 2), vid-smoke-battlefield (web 1+26, replaces antenna smoke clip). Projector clip and other images kept.
- Web: noindex meta in builder, hashchange deep links, relative video paths (no jsDelivr).
- GitHub braegs/owwh-pitch-review-4btuzq: main = deploy payload + pages.yml (environment removed; Pages is branch mode on `site`); site = published; backup = full source backup (unpacked by .github/workflows/unpack-backup.yml). Repo is PUBLIC.

## v5 (Dec 3, 2026) - Gene's second copy round (gene-copy/v5/Gene-Copy-v5.docx). NOT deployed.
- Sources: build-src/deck-v5.js, v5/build_web_v5.py, v5/rebuild-v5.sh (rebuilds pptx + web + renders), guide-src/build_guide_v3.py. Extracted answers: gene-copy/v5/answers.txt.
- Gene's copy (typo fixes and fit trims only) now on slides 4-11 and 26; slides 1-3 unchanged from v4.
- Slide 8 kicker is "The best friend": Gene put Sam in the Antagonist box, but his copy is sympathetic. Needs his confirmation.
- Typos fixed: Sata Clare->Santa Clara, def->deaf, how town->hometown, Sholder->shoulder, Inglorious->Inglourious, "with Becky describes"->"when Becky describes", and others (see report).
- No battle scenes: replaced img-closing-battle-circle with img-closing-1919-vortex (slide 26) and vid-smoke-battlefield with vid-mist-1919 (web 1+26 overlay; checked from frames in v5/frames/mist-1919-strip.jpg).
- New images: img-lead-ben-scrubs (7) and img-sam-hardhat-cave (8). Slide 4 keeps appeal-desk because Gene left its picture idea blank.
- Flags for Gene: mid-30s characters vs. "Baby Boomers"; slide 3 says "San Jose in 1960" but the new 2018 only looks like 1960; hospital name; Flight World War II comp is not sourced in the deck. $30M matches the existing estimate.
- QA: check-overlap clean after slide 9 bh=3.35. Renders are in renders/v5-2. Zip made with Python zipfile (the box has no zip binary).

## v6 (Dec 3, 2026), hand-drawn look, full-bleed cover, credits and contact. NOT deployed.
- Sources: build-src/deck-v6.js, v6/build_web_v6.py, v6/rebuild-v6.sh. Copy is unchanged from v5 except the credit and contact items below.
- All 7 generated images were regenerated as ink-and-pencil drawings with a watercolor/gouache wash in the cover palette, with the same subjects (v6/assets/img-*.jpg). The archive image was desaturated 30% to tone down a green lamp.
- Videos were regenerated from the new stills: vortex and projector are image-to-video. The mist overlay is new: an ink-wash fog still, animated (vid-mist.mp4). Frame strips are in v6/frames/. The vortex clip drifts slightly smoother and more painterly by its end, but it still reads as illustration.
- Slide 1: the book cover art is extended full-bleed (v6/assets/cover-fullbleed.jpg). The original painting is placed pixel-for-pixel at the right edge. The left edge is feathered into a matched painted-canvas ground, and a left scrim keeps the title legible. This was done in code, with no AI outpainting, so the portrait was not re-rendered. The frame is removed and the slide no longer has a Ken Burns layer on the web.
- The "AI-generated concept art" captions and alt text are removed from the slides, web and notes.
- Credits: Joshua M. Smith appears only as "Pitch deck creative director" (slide 26 and notes). "JOSHUA SMITH / GENE ABEL" was removed. Slide 13 "Joshua and Gene raise..." now reads "The project team raises a matching $10M." The slide 13 citation no longer names him. The pptx author is now Gene P. Abel and the company is GPA Enterprises.
- Contact, from genepabelbooks.com (homepage, /contact-appearances/, /about-gene-p-abel/), fetched Dec 3, 2026: the site publishes NO email, phone or address. It offers only a Contact & Appearances web form. "GPA Enterprises" does not appear on the site (the name came from Joshua). Used: the site URL plus the contact-form URL, as hyperlinks in the pptx and live links on web slides 1 and 26.
- QA: check-overlap is clean and the media grid shows only hand-drawn images plus Gene's painted book cover. Renders are in renders/v6-2. Gene-Copy-Guide-v3 is unchanged because the deck credit and contact don't appear in it.

## v7 (Dec 3, 2026), text only, from v6. NOT deployed.
- Sources: build-src/deck-v7.js, v7/build_web_v7.py, v7/rebuild-v7.sh, guide-src/build_guide_v4.py. Art and layout are unchanged (v7/assets and v7/web-media are copies of v6).
- ART_CREDIT is "Creative Director: Joshua M. Smith". Slide 26 shows it as "Creative Director, GPA Enterprises: Joshua M. Smith".
- Slide 13 Trigger A now reads "GPA Enterprises raises a matching $10M." The slide 13 notes and the guide's slide 13 line were updated too.
- Gene's full name is "Colonel Gene P. Abel, U.S. Army (Ret.)" on slides 1 and 26, the contact block, the pptx author, the slide 14 notes and the web link tooltip. The tight citation lines on slides 13 and 14 use "Col. Gene P. Abel, USA (Ret.)".
- Slide 1 footer line: font 11 -> 10.5pt and box widened to 8.4in. On slide 26, the based-on line and the contact name are 12.5pt.
- Gene-Copy-Guide-v4.docx: byline, deal line and author updated. The informal "Gene" in copy notes is unchanged.
- QA: check-overlap is clean. Renders are in renders/v7-1 and guide-renders/v4.

## v8 (Dec 3, 2026), from v7. NOT deployed.
- Sources: build-src/deck-v8.js, v8/build_web_v8.py, v8/rebuild-v8.sh, guide-src/build_guide_v5.py. The assets are copies of v7 plus the replacements below.
- Credit is exactly "Creative Director: Joshua M. Smith" on slide 26 (ART_CREDIT_SHOWN = ART_CREDIT) and in the notes. The guide v5 byline reads "from Joshua M. Smith, Creative Director".
- Slide 26 picture: new v8/assets/img-closing-1919-glow.jpg shows the same 1919 street with soft radiant light and mist in the archway, with no spiral; the old vortex file was dropped. Slide 2's picture was also replaced because its spiral plus the winding stream below could read as a "?". The new img-premise-vortex.jpg is a symmetrical radiant blue portal with straight rays, with no stream and no rope coil. A new vid-premise-vortex.mp4 was made from it; frames in v8/frames/premise-portal-strip.jpg show no spiral. The mist overlay (web slides 1 and 26) was checked: shapeless wisps (v8/frames/mist-check.jpg).
- Gene's name is "Colonel Gene P. Abel, U.S. Army (Ret.)" everywhere it is formal. The short form is removed from the slide 13 and 14 source lines. Slide 14 body text, slide 30 story pages and the slide 13 notes now use the full form. The slide 15 headline is "The author's comps..." at 30pt so it fits on one line. A grep of the pptx XML, web index.html and guide finds no "Col." or "USA (Ret" left.
- QA: check-overlap is clean. Renders are in renders/v8-3 (final) and guide-renders/v5.

## v9 (Dec 4, 2026), Gene's budget and 2026-dollar comps, Tennessee incentive. NOT deployed.
- Input: gene-copy/v6/Gene-2026-Dollars.docx (text in gene-copy/v6/extracted.txt). Sources: build-src/deck-v9.js, v9/build_web_v9.py, v9/rebuild-v9.sh (renders to renders/v9 and renders/v9web), guide-src/build_guide_v6.py.
- Slide 14: replaced with Gene's draft budget, numbers exactly as written: BTL $13M, ATL $9M, post $6M, contingency $4M, total production $32M, marketing and distribution $5M. His cost-control notes are lightly copyedited (oy->of, Senes->scenes, sound sage->sound stage). The rest of the deck still says ~$30M (slides 13 and 23); $32M is consistent with "$30M or more".
- Slide 15: added his "2026 budget" and "2026 gross" columns as written: FC $36M/$171M, Valkyrie $140M/$312M, IB $110M/$504M. Note: "Adjusted to 2026 dollars: author's estimates; method not stated." The nominal columns keep the sourced figures.
- CPI-U spot check (BLS CUUR0000SA0, Oct 2026 = 337.511; annual averages 1980 = 82.4, 2008 = 215.303, 2009 = 214.537):
  - Valkyrie: $90M -> ~$141M (Gene $140M); $203M -> ~$318M (Gene $312M, -2%). OK.
  - Inglourious Basterds: $70M -> ~$110M (Gene $110M); $321M -> ~$505M (Gene $504M). OK.
  - The Final Countdown: $12M -> ~$49M (Gene $36M); $57M -> ~$233M (Gene $171M). About 27% BELOW CPI. Big discrepancy; not changed. Flagged in the guide.
  - Gene's when-made figures differ slightly from the deck's sources: FC $12M vs $12.5M; IB $321M vs $316.8M (The Numbers). The table keeps the sourced figures.
- Slide 21 (Tennessee), re-verified Dec 4, 2026 on tnentertainment.com:
  - Grant: 25%, $500K minimum, no cap (discretionary, subject to available funds), paid after spend with a CPA audit; first $500K of wages per resident. Phone (615) 741.3456 confirmed.
  - Added: F&E payroll tax credit of 40-50% of qualified payroll (fe-incentive page) and the point-of-purchase sales tax exemption (9.25-9.75%).
  - Illustration band: 25% of the deck's existing $18M TN-spend assumption = $4.5M (matches slide 23).
  - Headquarters tax credit: sourced but not applicable ($10M HQ facility + 100 new HQ jobs). Notes and appendix only.
- Appendix: slide 29 adds the F&E and HQ-credit URLs (10pt when over 21 items); slide 28 adds BLS CPI-U. Slide 30 comps, incentives and budget items were updated.
- Not placed yet: Gene's "Current Market Demand / Why This Story Works Now / Differentiation" copy from the same file. There is no free slot without renumbering (slides 12 and 27 stay tan), so it is a candidate for v10.
- QA: check-overlap is clean and every slide in the contact sheet was reviewed. Slide 14's bullets are typed characters, not PowerPoint bullets, which avoids a schema warning.

## v10 (Dec 4, 2026, CT)
- Slide 7: Ben Stein redrawn with an Austin Butler likeness (reference: Wikimedia Commons, Cannes 2025); caption "Ben Stein, casting concept: Austin Butler".
- Slide 8: person restored; Sam Weiss drawn with a Lewis Pullman likeness (reference: Wikimedia Commons, SDCC 2026), caving helmet, rope, cave mouth; caption "Sam Weiss, casting concept: Lewis Pullman".
- Slide 9: three face-cropped portraits added (Becky Harris, Rebecca Beck, Jane Harris). Slide 25 lists no actresses, so these are original, non-celebrity character concepts, captioned as such.
- Slide 25: Lewis Pullman added (born 1993, Top Gun: Maverick, idea for Sam Weiss; representation not yet checked); Butler marked as the Ben Stein idea. Slide 29 sources add Pullman's Wikipedia page.
- Likenesses are casting concepts only; no contact made with either actor or their representatives. Rights/clearance for using real likenesses in a distributed pitch should be considered before external circulation.
- Web: same captions as HTML overlays on slides 7-8. Renders: renders/v10/, web screenshots renders/v10/web-*.png.

## v11.3 (Dec 10, 2026, CT), narration control moved next to the page number and auto-hides
- Joshua: "move the audio bar to the left of the page numbers and have it auto hide. it reappears when the cursor is close to it."
- "Audio bar" = the "Hear from Colonel Gene P. Abel, U.S. Army (Ret.)" pill with its progress line. It moved from the top right to the footer row, just left of each slide's printed page number (right 7.6%, centered at 94.7% height). Slides 1 and 26 have no page number; it sits in the same spot there. The deck's own control bar (prev / "N / 30" / next / Sound / fullscreen) is unchanged and already auto-hides.
- Web auto-hide (v11/add_narration_web_v113.py): shown on slide entry for 3.5 s, then fades out (opacity 0 + pointer-events none). It fades back when the cursor comes within 120 px, stays while hovered or keyboard-focused, and hides 2.5 s after the cursor leaves. Touch: any tap shows it for 3 s; a tap within 120 px of the hidden pill only reveals it (no slide change). If it would touch the deck's bottom control bar (windows narrower than about 1100 px, phones) it collapses to the round play icon; the full label stays as its accessible name. Hiding never touches playback. All narration behavior is unchanged.
- PPTX (v11/add_narration_pptx_v113.py): each audio icon (0.4 in) sits just left of the slide-number text; the visible text label is removed (the label is the icon's alt text). The icon is set to "Hide during show" (cMediaNode showWhenStopped="0"), so it is invisible when presenting and visible only in the editor. Still "Start: Automatically, Delay 3.00 s", no effects, no play across slides. Validated with office validate --repair (inherited v10 issues), then clean.
- Tested headless: v11/test_hide_v113.py (hide/reveal and positions at 1440, 1280, 1024 and phone 844x390), test_multi_v113.py, test_web_v113.py, test_web_blocked_v113.py, all passing. Renders: renders/v11.3/.
- Files: Film-Pitch-Deck-DRAFT-v11.3.pptx, Film-Pitch-Deck-Web-v11.3.zip, web-v11.3/. Title "DRAFT v11.3". Same 18 clips as v11.2.

## v11.2 (Dec 10, 2026, CT), Gene's new recordings for slides 19 and 25
- Source: Gene's recording attached in chat by Joshua on Dec 10 (91.8 s mp4; audio track only). Box copy: /workspace/gene-abel/audio-slides/chat_dec10_plates_10_25.mp4.
- Gene says "This will be the recording for plate number 19" and "the next one is for plate number 25". Joshua's "plate 10" was a slip: the content is the slide 19 script (overseas earnings, Ministry and Devotion, casting). Slide 10's 139.7 s clip is unchanged.
- Cuts (source seconds): slide 19 = 8.20-45.85, slide 25 = 56.50-87.55. Both labels and Gene's "Okay, then..." between plates are removed. Re-transcribed after the cut: 19 starts "Not every World War II movie succeeds" and ends "...shown the most success."; 25 starts "As we said earlier, a cast with a following overseas..." and ends "...No one on it has been contacted yet."
- Same processing as the other clips (cut3.py = cut2.py with the new source): pauses over 1.6 s shortened to 1.1 s, 0.12 s fade in, 0.35 s fade out, loudnorm I=-18 LUFS / TP -1.5 dB, mono AAC 128 kbps. Slide 19 = 37.7 s (replaces the 15.0 s first-attempt clip, which is kept unpublished on the box at /workspace/gene-abel/audio-slides/unpublished/slide-19-gene_v11.1_old-15.0s.m4a). Slide 25 = 31.1 s (new).
- Narrated slides now: 1-15, 19, 25, 26 (18). Slides 21 and 23 stay silent. The other 16 clips are byte-identical to v11.1.
- Files: Film-Pitch-Deck-DRAFT-v11.2.pptx, Film-Pitch-Deck-Web-v11.2.zip, web-v11.2/. Title "DRAFT v11.2". Same web behavior and PPTX timing as v11. The PPTX went through `office validate --repair` (image/jpg content types and the shared notes theme, both inherited from v10); it then passes clean.
- Tested headless (v11/test_multi_v112.py etc. on web-v11.2): all 18 narrated slides silent at +2.7 s and playing at +3.4 s; 21 and 23 silent; at most 1 audio at once; rapid nav, stop/rewind on leave, mute, phone tap and blocked-autoplay first gesture all pass.
- Renders: renders/v11.2/.

## v11 (Dec 7, 2026, CT), Gene's narration on 17 slides (v11.1 update, 1:48 PM CT)
- v11.1 (Joshua, Dec 7, 1:48 PM CT): Gene's audio REMOVED from slides 21 and 23, in both web and PPTX (no button, no audio element or timer, no embedded media, no timing, no label). Slides 21 and 23 are canonically identical to v10 in the PPTX. The clips stay on the box only and are not published (/workspace/gene-abel/audio-slides/clips/ and unpublished/). Slide 19 keeps its audio for now. The other 17 narrated slides are unchanged.
- Audio is ONLY Gene's own recordings, audio track only (no AI or other voice, no video).
  - Slide 3: his re-recorded plate 3, email "Re: Audio Pitch Deck" (Dec 5, 1:48 PM CST), video1770273961.mp4. Kept 5.55-70.75 s (drops "Plate number three"). 65.2 s. Unchanged by the all-plates pass.
  - All other narrated slides: his first-attempt all-plates file video1071690419.mp4 (912.7 s). Split at each spoken "Plate N"/"Number N" label (faster-whisper small.en word timestamps plus 20 ms energy onsets). Each label and any label tail is cut; first and last words were re-transcribed after the cut to confirm. The first-attempt plate 3 ("San Juan" slip) is not used.
- Processing per clip: cut, pauses longer than 1.6 s shortened to 1.1 s (silenceremove at -45 dB, for pacing), 0.12 s fade in, 0.35 s fade out, loudnorm I=-18 LUFS / TP -1.5 dB, mono AAC 128 kbps 44.1 kHz, faststart. Cut points: /workspace/gene-abel/audio-slides/adjust.json; script /workspace/gene-abel/cut2.py.
- Plate to slide (N to N). FLAGS:
  - Slides 12, 26: Gene did not say a plate number; placed by content (12 box office; 26 closing remarks). Unlabeled 21 (tax credits) and 23 (agreement, Zeus, GPA $10M) were removed in v11.1.
  - Slide 19: Gene said "number 19 and number 20" and recorded one passage. It plays on slide 19 only; slide 20 is silent.
  - No narration: slides 16, 17, 18, 20, 21, 22, 23, 24, 25, 27-30.
- Web (v11/add_narration_web.py + v11/narration.json): a pill "Hear from Colonel Gene P. Abel, U.S. Army (Ret.)" at the top right of each narrated slide (play/pause and a progress bar). Auto-starts 3 s after a narrated slide is entered (setTimeout 3000). Any slide change pauses it, rewinds it to 0 and cancels a pending timer, so only one clip plays. Unlock: the deck's existing first-gesture handler ("Click, tap or press a key to begin", which also starts room tone) is wrapped. If the browser blocked the clip, the first click or key starts it without changing slide. Mute (M) suppresses auto-start; the button still plays. Title "DRAFT v11".
- Tested headless (v11/test_multi.py, test_web.py, test_web_blocked.py): every narrated slide silent at +2.7 s and playing at +3.4 s; un-narrated slides silent; at most 1 audio playing at once; rapid navigation never plays until 3 s after the last entry; blocked-autoplay first key or click starts the clip and stays on the slide.
- PPTX (v11/add_narration_pptx.py): the same 17 clips embedded (a:audioFile + p14:media) behind a tan play icon at the top right, with the label and the line "Starts after 3 seconds. Click the icon to pause or play." Timing = "Start: Automatically, Delay 3.00 s" (mainSeq mediacall playFrom(0.0), afterEffect, delay 3000). No animation effects. "Play across slides" off (onStopAudio). Passes office validate. PowerPoint playback not tested on the box (LibreOffice renders do not run timing).
- Renders: renders/v11/pptx/ (contact + crops), renders/v11/web-desktop-s3.png, web-phone-land-s3.png, web-narrated-grid.jpg.
- Deploy: main carries _delta_v11 (index.html + narration/), overlaid on _payload_v10 by pages.yml.

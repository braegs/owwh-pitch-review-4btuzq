// Film pitch deck DRAFT. Base family: movie_production_pitch_deck (officekit library),
// re-tuned to the "Dead Air" reference grid: dark navy, tan kicker, serif headline, footer + page no.
const pptxgen = require("pptxgenjs");
const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE"; // 13.333 x 7.5
pres.author = "Colonel Gene P. Abel, U.S. Army (Ret.)";
pres.company = "GPA Enterprises";
const SITE = "https://www.genepabelbooks.com", SITE_TXT = "www.genepabelbooks.com";
const CONTACT = "https://www.genepabelbooks.com/contact-appearances/", CONTACT_TXT = "genepabelbooks.com/contact-appearances";
const ART_CREDIT = "Creative Director: Joshua M. Smith";
const ART_CREDIT_SHOWN = ART_CREDIT;
pres.title = "Our World Without Hitler - Feature Film Concept - Pitch Deck DRAFT v10";

const fs = require("fs");
const P = JSON.parse(fs.readFileSync(__dirname + "/../v2/palette.json", "utf8"));
let BG, PANEL, RULE, TAN, CREAM, BODYC, MUTED, BAND, BANDTXT, RED, BAR, BAR2, ISLIGHT;
const hx = h => [0, 2, 4].map(i => parseInt(h.substr(i, 2), 16));
const toHex = a => a.map(v => Math.max(0, Math.min(255, Math.round(v))).toString(16).padStart(2, "0")).join("").toUpperCase();
const mix = (a, b, t) => { const A = hx(a), B = hx(b); return toHex(A.map((v, i) => v + (B[i] - v) * t)); };
const lum = h => { const c = hx(h).map(v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }); return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]; };
const cr = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };
// push color c toward target until contrast with bg >= min
const ensure = (c, bg, min, target) => { let t = 0, out = c; while (cr(out, bg) < min && t < 1) { t += 0.05; out = mix(c, target, t); } return out; };
const CREAM0 = "F4EEE4";
const FADE = [P.dark0, P.brown, mix(P.brown, P.jacket, 0.42), mix(P.jacket, P.tan, 0.35), P.tan];
const THEME_LOG = [];
function setTheme(n, kind) {
  BG = kind === "dark" ? P.dark0 : (n <= FADE.length ? FADE[n - 1] : P.tan);
  ISLIGHT = cr(P.ink, BG) > cr(CREAM0, BG);
  CREAM = ISLIGHT ? P.ink : CREAM0;
  const away = ISLIGHT ? "000000" : "FFFFFF";
  BODYC = ensure(mix(CREAM, BG, 0.12), BG, 7, CREAM);
  MUTED = ensure(mix(CREAM, BG, 0.35), BG, 5.6, CREAM);
  TAN = ensure(ISLIGHT ? mix(P.gold, "000000", 0.45) : P.gold, BG, 5.6, away);
  RED = ensure(P.red, BG, 3, away);
  RULE = ISLIGHT ? mix(BG, P.ink, 0.35) : mix(BG, "FFFFFF", 0.22);
  PANEL = ISLIGHT ? mix(BG, P.ink, 0.07) : mix(BG, "FFFFFF", 0.05);
  BAND = ISLIGHT ? P.maroon : mix(BG, "FFFFFF", 0.08);
  BANDTXT = ISLIGHT ? CREAM0 : CREAM0;
  BAR = ISLIGHT ? P.maroon : P.gold;
  BAR2 = ISLIGHT ? mix(P.jacket, "000000", 0.35) : P.jacket;
  THEME_LOG.push({ n, bg: BG, text: CREAM, kicker: TAN, cText: cr(CREAM, BG).toFixed(1), cBody: cr(BODYC, BG).toFixed(1), cKick: cr(TAN, BG).toFixed(1), cMuted: cr(MUTED, BG).toFixed(1) });
}
const TITLE = "Our World Without Hitler", TITLEUC = "OUR WORLD WITHOUT HITLER";
const HEAD = "Georgia", BODY = "Arial";
const L = 0.68, R = 12.65, W = R - L;
let page = 0;

function base(opts = {}) {
  page += 1;
  setTheme(page, opts.theme);
  const s = pres.addSlide();
  s.background = { color: BG };
  SLIDES.push(s);
  s._n = page;
  if (!opts.noFooter) {
    s.addText(opts.footer || TITLEUC + " / FEATURE FILM CONCEPT", { x: L, y: 7.0, w: 6, h: 0.25, fontFace: BODY, fontSize: 9, color: MUTED, margin: 0, charSpacing: 1 });
    if (!opts.noNum) s.addText(String(page).padStart(2, "0"), { x: 11.9, y: 6.96, w: 0.75, h: 0.3, fontFace: BODY, fontSize: 11, color: TAN, align: "right", margin: 0 });
  }
  if (opts.notes) s.addNotes(opts.notes);
  return s;
}
function kicker(s, t, x = L, y = 0.5) {
  s.addText(t.toUpperCase(), { x, y, w: 7, h: 0.3, fontFace: BODY, fontSize: 11, bold: true, color: TAN, charSpacing: 1.5, margin: 0 });
}
function headline(s, t, o = {}) {
  s.addText(t, Object.assign({ x: L, y: 1.0, w: W, h: 0.8, fontFace: HEAD, fontSize: 34, bold: true, color: CREAM, margin: 0, valign: "top" }, o));
}
function body(s, t, o = {}) {
  s.addText(t, Object.assign({ x: L, y: 2.3, w: 6.6, h: 2.6, fontFace: BODY, fontSize: 18, color: BODYC, margin: 0, valign: "top", paraSpaceAfter: 6 }, o));
}
function sub(s, t, o = {}) {
  s.addText(t, Object.assign({ x: L, y: 1.85, w: W, h: 0.45, fontFace: BODY, fontSize: 16, color: MUTED, margin: 0 }, o));
}
function cite(s, t, y = 6.55) {
  s.addText(t, { x: L, y, w: W, h: 0.35, fontFace: BODY, fontSize: 9, color: MUTED, margin: 0, valign: "bottom", italic: true });
}
function rule(s, x, y, w, c = RULE) {
  s.addShape(pres.shapes.LINE, { x, y, w, h: 0, line: { color: c, width: 1 } });
}
const V3 = __dirname + "/../v10/assets/";
const ART_BY_PAGE = { 2: "premise-vortex", 4: "appeal-desk", 7: "lead-ben-scrubs", 8: "sam-hardhat-cave", 12: "business-projector", 27: "appendix-archive" };
const MEDIA = [], SLIDES = [];
const CAST_CAP = { "lead-ben-scrubs": "Ben Stein, casting concept: Austin Butler", "sam-hardhat-cave": "Sam Weiss, casting concept: Lewis Pullman" };
function art(s, x, y, w, h, label = "CONCEPT ART PLACEHOLDER", brief) {
  const key = ART_BY_PAGE[page];
  if (key && fs.existsSync(V3 + "img-" + key + ".jpg")) {
    const img = V3 + "img-" + key + ".jpg";
    s.addImage({ path: img, x, y, w, h, sizing: { type: "cover", w, h }, altText: CAST_CAP[key] || "Concept illustration" });
    if (CAST_CAP[key]) {
      s.addShape(pres.shapes.RECTANGLE, { x, y: y + h - 0.42, w, h: 0.42, fill: { color: "000000", transparency: 45 }, line: { type: "none" } });
      s.addText(CAST_CAP[key], { x: x + 0.18, y: y + h - 0.42, w: w - 0.36, h: 0.42, fontFace: BODY, fontSize: 11, color: "F4EEE4", margin: 0, valign: "middle" });
    }
    MEDIA.push({ n: page, kind: "art", key, x, y, w, h });
    return;
  }
  s.addShape(pres.shapes.RECTANGLE, { x, y, w, h, fill: { color: PANEL }, line: { color: RULE, width: 0.75 } });
  // corner frame marks
  const m = 0.25, k = 0.35, c = { color: TAN, width: 1 };
  [[x + m, y + m, 1, 1], [x + w - m, y + m, -1, 1], [x + m, y + h - m, 1, -1], [x + w - m, y + h - m, -1, -1]].forEach(([cx, cy, dx, dy]) => {
    s.addShape(pres.shapes.LINE, { x: dx > 0 ? cx : cx - k, y: cy, w: k, h: 0, line: Object.assign({}, c) });
    s.addShape(pres.shapes.LINE, { x: cx, y: dy > 0 ? cy : cy - k, w: 0, h: k, line: Object.assign({}, c) });
  });
  s.addText(label, { x, y: y + h / 2 - 0.3, w, h: 0.35, fontFace: BODY, fontSize: 12, bold: true, color: TAN, align: "center", charSpacing: 2, margin: 0 });
  s.addText(brief || "[GENE: image brief]", { x: x + 0.4, y: y + h / 2 + 0.1, w: w - 0.8, h: 0.5, fontFace: BODY, fontSize: 11, color: MUTED, align: "center", margin: 0 });
}
function threeCol(s, cols, y = 2.6, bodySize = 17, gap = 0.45, bh = 3.0) {
  const n = cols.length, cw = (W - gap * (n - 1)) / n;
  cols.forEach((c, i) => {
    const x = L + i * (cw + gap);
    rule(s, x, y, cw);
    s.addText(c[0].toUpperCase(), { x, y: y + 0.22, w: cw, h: 0.3, fontFace: BODY, fontSize: 12, bold: true, color: TAN, margin: 0, charSpacing: 1 });
    s.addText(c[1], { x, y: y + 0.85, w: cw, h: bh, fontFace: BODY, fontSize: bodySize, color: BODYC, margin: 0, valign: "top", paraSpaceAfter: 6 });
  });
}
function bigNums(s, items, y = 2.55, numSize = 40, colors) {
  const n = items.length, gap = 0.35, cw = (W - gap * (n - 1)) / n;
  items.forEach((it, i) => {
    const x = L + i * (cw + gap);
    rule(s, x, y, cw, colors ? colors[i] : TAN);
    s.addText(it[0].toUpperCase(), { x, y: y + 0.22, w: cw, h: 0.3, fontFace: BODY, fontSize: 12, bold: true, color: TAN, margin: 0, charSpacing: 1 });
    s.addText(it[1], { x, y: y + 0.65, w: cw, h: 0.85, fontFace: HEAD, fontSize: numSize, bold: true, color: CREAM, margin: 0, valign: "middle", fit: "shrink" });
    s.addText(it[2], { x, y: y + 1.6, w: cw, h: 1.3, fontFace: BODY, fontSize: 15, color: BODYC, margin: 0, valign: "top" });
  });
}
function band(s, t, y = 5.55) {
  s.addShape(pres.shapes.RECTANGLE, { x: L, y, w: W, h: 0.62, fill: { color: BAND }, line: { type: "none" } });
  s.addText(t, { x: L + 0.25, y, w: W - 0.5, h: 0.62, fontFace: HEAD, fontSize: 20, bold: true, color: BANDTXT, margin: 0, valign: "middle" });
}
function table(s, rows, o) {
  const hdr = rows[0].map(t => ({ text: t.toUpperCase(), options: { bold: true, color: TAN, fontSize: 11, fontFace: BODY, fill: { color: BG }, border: [{ type: "none" }, { type: "none" }, { pt: 1, color: TAN }, { type: "none" }] } }));
  const bodyRows = rows.slice(1).map((r, ri) => r.map((t, ci) => ({ text: t, options: { color: ci === 0 ? CREAM : BODYC, bold: ci === 0, fontSize: o.fontSize || 13, fontFace: BODY, fill: { color: ri % 2 ? BG : PANEL }, border: [{ type: "none" }, { type: "none" }, { pt: 0.5, color: RULE }, { type: "none" }], valign: "middle" } })));
  s.addTable([hdr, ...bodyRows], Object.assign({ x: L, y: 2.35, w: W, margin: [4, 8, 4, 8], rowH: 0.42 }, o));
}
function imgSlide(k, h, tag, para, pressure, notes, artBrief, bodyOpts = {}) {
  const s = base({ notes });
  kicker(s, k);
  headline(s, h, { w: 7.2, y: 1.0, h: 0.8 });
  if (tag) s.addText(tag, { x: L, y: 1.95, w: 7.0, h: 0.95, fontFace: BODY, fontSize: 22, color: CREAM, margin: 0, valign: "top" });
  body(s, para, Object.assign({ y: tag ? 3.05 : 2.2, w: 7.0, h: 2.4 }, bodyOpts));
  if (pressure) s.addText([{ text: "Dramatic pressure: ", options: { bold: true, color: TAN } }, { text: pressure, options: { color: BODYC } }], { x: L, y: 5.75, w: 7.0, h: 0.6, fontFace: BODY, fontSize: 15, margin: 0, valign: "top" });
  art(s, 8.55, 0, 4.783, 6.85, "CONCEPT ART PLACEHOLDER", artBrief);
  return s;
}

/* 1 COVER (Gene's layout) */
const COVER_IMG = __dirname + "/../v2/assets/cover-portrait.jpg";
const CLOSE_IMG = __dirname + "/../v10/assets/img-closing-1919-glow.jpg";
const BRUSH = JSON.parse(fs.readFileSync(__dirname + "/../v2/assets/brush.json", "utf8"));
const BR_H = __dirname + "/../v2/assets/brush-hitler.png", BR_T = __dirname + "/../v2/assets/brush-tagline.png";
// Title lockup as on the book cover: centred white heavy sans + red brush 'hitler' (PNG so it survives in PowerPoint)
function lockup(s, x, y0, w, k) {
  s.addText("OUR WORLD", { x, y: y0, w, h: 1.0 * k, fontFace: "Impact", fontSize: 68 * k, color: "FFFFFF", margin: 0, valign: "top", align: "center", charSpacing: 1 });
  s.addText("WITHOUT", { x, y: y0 + 0.98 * k, w, h: 1.0 * k, fontFace: "Impact", fontSize: 68 * k, color: "FFFFFF", margin: 0, valign: "top", align: "center", charSpacing: 1 });
  const hh = 1.32 * k, hw = hh * BRUSH["brush-hitler"];
  s.addImage({ path: BR_H, x: x + (w - hw) / 2, y: y0 + 1.98 * k, w: hw, h: hh, altText: "hitler" });
  return y0 + 1.98 * k + hh;
}
function tagline(s, x, y, w, h) {
  const tw = h * BRUSH["brush-tagline"];
  s.addImage({ path: BR_T, x: x + (w - tw) / 2, y, w: tw, h, altText: "it will astound you!" });
}
function framedArt(s, img, x, y, w, h, key = "cover-portrait", alt = "Book cover art: portrait with prohibition circle") {
  MEDIA.push({ n: page, kind: "cover", key, x, y, w, h });
  s.addShape(pres.shapes.RECTANGLE, { x: x - 0.06, y: y - 0.06, w: w + 0.12, h: h + 0.12, fill: { color: mix(BG, "000000", 0.35) }, line: { color: TAN, width: 0.75 } });
  s.addImage({ path: img, x, y, w, h, sizing: { type: "cover", w, h }, altText: alt });
}
{
  const s = base({ noFooter: true, theme: "dark", notes: "Hook from Gene's returned copy (Dec 3, 2026): THE COST OF CHANGING HISTORY - WAS IT WORTH IT? Gene's cover-art idea: a WWII battle image with the book's prohibition circle, or the Hitler portrait as on the book cover; slide 1 keeps the portrait, slide 26 uses the battle image. Cover, following Gene's layout sheet: kicker, title lockup, tagline, MOVIE CONCEPT on the left; portrait with prohibition circle (cropped from Gene's own book cover, no author band) on the right. 'hitler' and the tagline are transparent PNGs of brush lettering (Knewave) so they render identically in PowerPoint." });
  s.addImage({ path: __dirname + "/../v10/assets/cover-fullbleed.jpg", x: 0, y: 0, w: 13.333, h: 7.5, altText: "Book cover art extended full-bleed: portrait with prohibition circle" });
  kicker(s, "A world changing movie", 0.5, 0.75);
  const LX = 0.5, LW = 5.3;
  const yEnd = lockup(s, LX, 1.25, LW, 1);
  tagline(s, LX, yEnd + 0.28, LW, 0.62);
  s.addText("MOVIE CONCEPT", { x: LX, y: yEnd + 1.12, w: LW, h: 0.42, fontFace: BODY, fontSize: 18, bold: true, color: TAN, margin: 0, charSpacing: 5, align: "center" });
  // Gene's hook (Gene-Copy-Returned.docx, Dec 3 2026)
  s.addText("The cost of changing history \u2013 was it worth it?", { x: LX - 0.2, y: yEnd + 1.68, w: LW + 0.4, h: 0.45, fontFace: HEAD, fontSize: 17, italic: true, color: CREAM, margin: 0, align: "center", valign: "top" });
  s.addText([{ text: "Based on the book by Colonel Gene P. Abel, U.S. Army (Ret.)  \u00b7  GPA Enterprises  \u00b7  " }, { text: SITE_TXT, options: { hyperlink: { url: SITE, tooltip: "www.genepabelbooks.com" } } }], { x: 0.5, y: 6.72, w: 8.4, h: 0.3, fontFace: BODY, fontSize: 10.5, color: "E3C9B2", margin: 0, valign: "middle" });
}
/* 2 PREMISE (Gene's copy) */
imgSlide("The premise", "\u201CMy God, we no longer exist.\u201D", null,
  "While exploring a cave, Sam Weiss discovers a Vortex that takes him back to May 1919. Sam, his friend Ben Stein and their girlfriends decide to return to 1919 and stop Hitler from coming to power. When they return to 2018, they find a world unlike the one they know, and three of them were never born and have no past. They exist only because they went through the Vortex.",
  null, "Gene's premise copy (Gene-Copy-Returned.docx, Dec 3, 2026), light copyedit only. Image: Hand-drawn-style concept illustration from Gene's picture idea 'Blue Vortex' (v10/assets/img-premise-vortex.jpg).", null, { fontSize: 17, h: 2.9 });
{ const s2 = SLIDES[SLIDES.length - 1];
  rule(s2, L, 5.05, 3.2, TAN);
  s2.addText("THE PROBLEM", { x: L, y: 5.25, w: 7.0, h: 0.3, fontFace: BODY, fontSize: 12, bold: true, color: TAN, charSpacing: 1.5, margin: 0 });
  s2.addText("How do you live without a past?", { x: L, y: 5.6, w: 7.4, h: 0.7, fontFace: HEAD, fontSize: 30, bold: true, color: CREAM, margin: 0, valign: "top" }); }
/* 3 AT A GLANCE */
{
  const s = base({ notes: "Gene's copy (Gene-Copy-Returned.docx, Dec 3, 2026), light copyedit only." });
  kicker(s, TITLE);
  headline(s, "The film at a glance");
  threeCol(s, [
    ["Genre", "Alternate-historical speculative fiction with political drama and heart-wrenching personal drama."],
    ["Format", "Feature film with a running time of 90 to 120 minutes, rated R."],
    ["Setting", "Germany, 1919 (Bremerhaven and Lechfeld, near Augsburg); New York City, 1919; and San Jose in 1919, 1960 and 2018."],
  ]);
}
/* 4 APPEAL */
imgSlide("The appeal", "Can they live in their 2018?", null,
  "This story does not try and deal with the war as it takes place, like Valkyrie, The Final Countdown or Inglourious Basterds, but goes back to before Hitler was known. Then it reveals the consequences of altering the past on the four main characters as well as the rest of the world.",
  null, "Gene's appeal copy (Gene-Copy-v5.docx, Dec 3, 2026; light copyedit only). Image: Hand-drawn-style concept illustration (v10/assets/img-appeal-desk.jpg), unchanged from v3.", null, { fontSize: 21, h: 3.8 });
/* 5 WORLD (Gene's copy) */
{
  const s = base({ notes: "World-building columns: Gene's copy (Gene-Copy-v5.docx, Dec 3, 2026; light copyedit only)." });
  kicker(s, TITLE);
  headline(s, "The world of " + TITLE);
  threeCol(s, [["2018 in San Jose", "Life in San Jose of Sam, an engineer, Ben, an MD, and their girlfriends: Becky, a nurse, and Rebecca, who works in land development."], ["The new 2018", "Life in the very different world they created by preventing WWII. A society that resembles the early 1960s. No cell phones, no nuclear or solar energy, and the reality that three of them were never born."], ["History changed", "The cascading changes in reality by altering something in the past."]], 2.6, 17);
}
/* 6 TWO SIDES */
{
  const s = base({ notes: "Two-sided conflict: Gene's copy (Gene-Copy-v5.docx, Dec 3, 2026; light copyedit only)." });
  kicker(s, TITLE);
  headline(s, "Two sides of the conflict");
  threeCol(s, [["Time", "The 2018 as we know it, with the pain and suffering from WWII, and all of the opportunity from the acceleration in technology caused by the war."], ["Identity and technology", "In the other 2018, the death and suffering of millions is prevented, and the birth of millions never happens. Three people lose their very identity, including their families and their ability to live in this new world. And a loss in technology we all consider so important, like our cell phones."]], 2.6, 17, 0.8);
}
/* 7 LEAD (Gene's copy) */
imgSlide("The lead", "Ben Stein", "Practice medicine and love Becky.",
  "Ben is a neurosurgeon in San Jose. He is 6 feet tall, in his mid-30s and very athletic. He graduated from Stanford, like his lifelong friend Sam Weiss, an electrical engineer. He is very much in love with his girlfriend, Becky Harris, a nurse at the Santa Clara hospital where he works.",
  "When Ben joins his friend Sam in exploring a cave near San Jose, his life is dramatically changed.", "Gene's lead copy (Gene-Copy-v5.docx, Dec 3, 2026; light copyedit only). Image: Hand-drawn-style concept illustration from Gene's idea 'good-looking man in surgical scrubs'; fictional, no actor likeness (v10/assets/img-lead-ben-scrubs.jpg).", null, { fontSize: 16 });
/* 8 SAM WEISS (Gene's antagonist box) */
imgSlide("The best friend", "Sam Weiss", "An electrical engineer in Silicon Valley.",
  "Sam, in addition to being an engineer, loves to explore caves. He is 6\u20192\u201D, in his mid-thirties and very strong. He revels in telling his best friend Ben about his adventures, and at times Ben joins him. Sam\u2019s girlfriend, Rebecca Beck, is employed in land development in San Jose. Sam, Ben, Becky and Rebecca have become very close and do almost everything together.",
  "Sam\u2019s trip to a cave with Ben becomes far more than an afternoon adventure.", "Gene put Sam Weiss in the Antagonist box of the guide (Gene-Copy-v5.docx, Dec 3, 2026; light copyedit only). Kicker reads 'The best friend' (Gene's own words) pending his OK. Image: Hand-drawn-style concept illustration from Gene's idea 'tall athletic man wearing a hard hat' (v10/assets/img-sam-hardhat-cave.jpg).", null, { fontSize: 15.5 });
/* 9 ENSEMBLE */
{
  const s = base({ notes: "Gene's character copy (Gene-Copy-v5.docx, Dec 3, 2026; light copyedit only). Becky's surname Harris is from Gene's slide 7 copy. Portraits: original illustrated character concepts (no actresses on the casting list yet), not real people." });
  kicker(s, TITLE);
  headline(s, "The circle around the lead");
  threeCol(s, [["Becky Harris / ER nurse", "Becky is an ER nurse at Santa Clara Hospital in San Jose. She is a beautiful woman, 5\u201910\u201D, in her mid-thirties, with shoulder-length red hair. She met Ben Stein and has been his girlfriend for eight years. Becky is a fun-loving person and a gourmet cook."], ["Rebecca Beck / land development", "Rebecca Beck is in land development and is the girlfriend of Sam Weiss. She is a graduate of Stanford and was introduced to Sam after his father saw her give a presentation."], ["Jane Harris / Becky's mother", "When Becky returns from her adventure to 1919, she astounds her mother with the revelation that she met her grandparents in 1919. When Becky shows her mother the pictures they took of them with their cell phone, Jane breaks down in tears."]], 3.55, 14, 0.45, 2.45);
  [["becky", "Becky Harris, character concept (original illustration)"], ["rebecca", "Rebecca Beck, character concept (original illustration)"], ["jane", "Jane Harris, character concept (original illustration)"]].forEach(([k, cap], i) => {
    const cw = (W - 0.45 * 2) / 3, x = L + i * (cw + 0.45);
    s.addImage({ path: V3 + "portrait-" + k + ".jpg", x, y: 1.85, w: 1.5, h: 1.5, altText: cap });
    s.addShape(pres.shapes.RECTANGLE, { x, y: 1.85, w: 1.5, h: 1.5, fill: { type: "none" }, line: { color: TAN, width: 0.75 } });
    s.addText(cap, { x: x + 1.65, y: 1.85, w: cw - 1.65, h: 1.5, fontFace: BODY, fontSize: 11, italic: true, color: MUTED, margin: 0, valign: "bottom" });
  });
}
/* 10 STORY ENGINE: three acts */
{
  const s = base({ notes: "Three acts: Gene's copy (Gene-Copy-v5.docx, Dec 3, 2026; light copyedit only). Font reduced to fit; no words cut." });
  kicker(s, "Story");
  headline(s, "The story in three acts");
  threeCol(s, [["Act one", "Sam discovers a Vortex in a cave and convinces his best friend Ben to join him to see what he found. The two later decide to walk through the Vortex and find it is a portal between June 2018 and May 1919. They decide to use this anomaly to go back with their girlfriends to prevent Hitler from coming to power and prevent WWII."], ["Act two", "The two guys travel to where Hitler is stationed, abduct him, and Ben performs an operation that makes him deaf and unable to speak. The girls experience life in their hometown 100 years earlier. Becky meets and becomes friends with her grandparents before her mother was born."], ["Act three", "When the four return to 2018, they find it is not like the one they left. No modern technology, and it appears like the very early 1960s. They discover that Ben, Sam and Rebecca were never born \u2013 they were Baby Boomers. Only because they passed through the Vortex do they exist. Their adventure is to live in the new world they created, trying to exchange their advanced knowledge for an identity. Becky, who was not a Baby Boomer, comes face to face with being a nurse in the 1960s."]], 2.2, 13.5, 0.45, 3.85);
}
/* 11 TONE */
{
  const s = base({ notes: "Tone and visual language: Gene's copy (Gene-Copy-v5.docx, Dec 3, 2026; light copyedit only). Note: Flight World War II is Gene's comp; its budget is not sourced in this deck." });
  kicker(s, TITLE);
  headline(s, "Tone and visual language");
  threeCol(s, [["Images", "San Jose in 1919, 1960 and 2018. Germany in 1919. Vibrant color in 2018, grays and muted colors in Germany, and normal colors in 1960 (the new 2018)."], ["Action", "Big set pieces used selectively (no battle scenes), so the film fits a budget of about $30M. Like The Final Countdown and Flight World War II, which kept costs down."], ["Sound", "Use dramatic music when abducting Hitler. Use soulful music when Becky describes meeting her grandparents to her mother."]], 2.6, 17);
}
/* 12 SECTION DIVIDER: BUSINESS */
{
  const s = base({ notes: "Section divider: the business case. Image: Hand-drawn-style concept illustration (v10/assets/img-business-projector.jpg)." });
  kicker(s, "The business case");
  s.addText("The opportunity,\nthe market and\nthe money", { x: L, y: 1.5, w: 7.4, h: 3.2, fontFace: HEAD, fontSize: 48, bold: true, color: CREAM, margin: 0, valign: "top" });
  s.addText("Comparable titles, audience data, financing paths and casting. Every figure is sourced; illustrative figures are labeled.", { x: L, y: 4.9, w: 7.0, h: 1.0, fontFace: BODY, fontSize: 18, color: BODYC, margin: 0 });
  art(s, 8.55, 0, 4.783, 6.85, "CONCEPT ART PLACEHOLDER", "[GENE: image brief]");
}
/* 13 THE ASK */
{
  const s = base({ notes: "Deal as proposed by Zeus. Trigger A: GPA Enterprises raises the matching $10M. Budget estimate: industry contact of Colonel Gene P. Abel, U.S. Army (Ret.) (Dec 2, 2026), unverified. Not a signed term sheet." });
  kicker(s, "The opportunity / the ask");
  headline(s, "Zeus commits $10M on one of two triggers");
  bigNums(s, [
    ["Zeus commitment", "$10M", "Proposed by Zeus once either trigger is met."],
    ["Trigger A", "$10M match", "GPA Enterprises raises a matching $10M."],
    ["Trigger B", "A-list LOI", "OR an A-list actor commitment or Letter of Intent for a key role."],
    ["Budget estimate", "~$30M+", "Industry contact's estimate; $20-25M may be tight. Unverified."],
  ], 2.45, 36, [TAN, RED, RED, MUTED]);
  band(s, "Either trigger releases Zeus's $10M toward a ~$30M production");
  cite(s, "Deal terms: Zeus proposal (Dec 2026), not yet papered. Budget: industry contact of Colonel Gene P. Abel, U.S. Army (Ret.), Dec 2, 2026 (unverified).", 6.2);
}
/* 14 BUDGET */
{
  const s = base({ notes: "Draft budget by Colonel Gene P. Abel, U.S. Army (Ret.) (Gene-2026-Dollars.docx, received Dec 4, 2026). His numbers exactly as written; cost-control notes lightly copyedited (oy->of, Senes->scenes, sound sage->sound stage). Earlier view from his industry contact (Dec 2, 2026, unverified): $20-25M is tight; plan for $30M+. Deck elsewhere uses ~$30M; his $32M production total is consistent with $30M+." });
  kicker(s, "Budget");
  headline(s, "Draft budget: $32M to produce, $5M to market");
  table(s, [
    ["Line", "What it covers", "Amount"],
    ["Below-the-line", "Crew wages, equipment rentals, locations, wardrobe, set construction and shooting days", "$13M"],
    ["Above-the-line", "Principal cast, director, writer and producer", "$9M"],
    ["Post-production", "Editing, sound design and mixing, score and visual effects", "$6M"],
    ["Contingency", "", "$4M"],
    ["Total production", "", "$32M"],
    ["Marketing and distribution", "", "$5M"],
  ], { x: L, y: 2.05, w: 7.6, colW: [2.2, 4.3, 1.1], rowH: 0.5, fontSize: 13 });
  const cx = L + 8.0, cw2 = W - 8.0;
  rule(s, cx, 2.05, cw2, TAN);
  s.addText("COST CONTROLS", { x: cx, y: 2.15, w: cw2, h: 0.3, fontFace: BODY, fontSize: 12, bold: true, color: TAN, margin: 0, charSpacing: 1 });
  s.addText([
    { text: "\u2022  Minimize the number of vintage vehicles in the 1919 and 1960 (new 2018) scenes.", options: { breakLine: true } },
    { text: "\u2022  Limit extras and wardrobe cost.", options: { breakLine: true } },
    { text: "\u2022  Limit on-site shoots. Use a sound stage and B-roll where possible.", options: { breakLine: true } },
    { text: "\u2022  An A-level cast will increase cast expense. Consider one A-level cast member." },
  ], { x: cx, y: 2.55, w: cw2, h: 3.4, fontFace: BODY, fontSize: 14, color: BODYC, margin: 0, valign: "top", paraSpaceAfter: 8 });
  cite(s, "Source: draft budget by Colonel Gene P. Abel, U.S. Army (Ret.) (Dec 4, 2026). His industry contact (Dec 2, 2026, unverified) advised planning for $30M or more.", 6.45);
}
/* 15 GENRE COMPS */
{
  const s = base({ notes: "2026-dollar columns: Colonel Gene P. Abel, U.S. Army (Ret.), Gene-2026-Dollars.docx (Dec 4, 2026), exactly as written; method not stated. CPI-U spot check (BLS CUUR0000SA0, Oct 2026 = 337.511): Valkyrie and Inglourious Basterds within ~2%; The Final Countdown about 27% below CPI ($12M -> ~$49M; $57M -> ~$233M). Flagged for the author, not changed. He also lists when-made figures of $12M/$57M (FC), $90M/$203M (Valkyrie), $70M/$321M (IB); the table keeps the sourced nominal figures.\nSources:\nValkyrie: https://www.the-numbers.com/movie/Valkyrie\nThe Final Countdown gross: https://www.the-numbers.com/movie/Final-Countdown-The ; budget $12.5M per Variety, Aug 13, 1980, cited at https://en.wikipedia.org/wiki/The_Final_Countdown_(film)\nInglourious Basterds: https://www.the-numbers.com/movie/Inglourious-Basterds-(2009)\nFigures are nominal (not inflation-adjusted)." });
  kicker(s, "Comparable titles / genre reference");
  headline(s, "The author's comps: WWII and time travel have paid", { fontSize: 30 });
  table(s, [
    ["Title", "Year", "Hook", "Budget", "Worldwide gross", "2026 budget", "2026 gross", "Gross / budget"],
    ["The Final Countdown", "1980", "Carrier travels back to Dec 6, 1941", "$12.5M", "$56.6M", "$36M", "$171M", "4.5x"],
    ["Valkyrie", "2008", "Plot to assassinate Hitler", "$90M", "$203.9M", "$140M", "$312M", "2.3x"],
    ["Inglourious Basterds", "2009", "Alternate-history WWII", "$70M", "$316.8M", "$110M", "$504M", "4.5x"],
  ], { colW: [2.35, 0.7, 2.75, 1.0, 1.35, 1.3, 1.27, 1.25], rowH: 0.62, fontSize: 13 });
  s.addText("The closest budget match is The Final Countdown: modest cost, high concept, strong multiple. Budget and gross columns are nominal (as reported). Adjusted to 2026 dollars: author\u2019s estimates; method not stated.", { x: L, y: 5.25, w: W, h: 0.8, fontFace: BODY, fontSize: 16, color: BODYC, margin: 0 });
  cite(s, "Sources: The Numbers (budget, worldwide gross); Final Countdown budget per Variety, Aug 13 1980, via Wikipedia. 2026-dollar columns: estimates by Colonel Gene P. Abel, U.S. Army (Ret.) (Dec 4, 2026), shown as written.");
}
/* 16 RECENT COMPS */
{
  const s = base({ notes: "Sources:\nOppenheimer: https://www.the-numbers.com/movie/Oppenheimer-(2023)\nDevotion: https://www.the-numbers.com/movie/Devotion-(2022)\nThe Ministry of Ungentlemanly Warfare: https://www.the-numbers.com/movie/Ministry-of-Ungentlemanly-Warfare-The-(2024)\nThe Covenant: https://www.boxofficemojo.com/title/tt4873118/\nThe Tomorrow War: https://www.the-numbers.com/movie/Tomorrow-War-The\nMasters of the Air: $250M per The Hollywood Reporter (Oct 11, 2019) as cited at https://en.wikipedia.org/wiki/Masters_of_the_Air ; Variety 'up to $20M an episode' https://variety.com/2019/tv/features/cost-of-tv-scripted-series-rises-1203378894/\nThe Six Triple Eight: 41.1M views Jul-Dec 2024 per Netflix engagement report via https://flixpatrol.com/title/the-six-triple-eight/hours/" });
  kicker(s, "Comparable titles / 2021-2026");
  headline(s, "Recent comps run from flop to phenomenon");
  table(s, [
    ["Title", "Year / outlet", "Fit", "Cost", "Revenue or viewers"],
    ["Oppenheimer", "2023 / theatrical", "WWII historical epic", "$100M", "$986.2M worldwide (9.9x)"],
    ["Devotion", "2022 / theatrical", "Military aviation, true story", "$90M", "$21.5M worldwide (0.24x)"],
    ["The Covenant", "2023 / theatrical", "Modern military action", "$55M", "$21.9M worldwide (0.40x)"],
    ["Ministry of Ungentlemanly Warfare", "2024 / theatrical", "WWII action, true story", "$60M", "$27.0M worldwide (0.45x)"],
    ["The Tomorrow War", "2021 / Prime Video", "Time-travel military action", "$200M", "Streaming viewers not public"],
    ["Masters of the Air", "2024 / Apple TV+", "WWII limited series", "$250M (reported)", "Viewers not public"],
    ["The Six Triple Eight", "2024 / Netflix", "WWII true story", "Not public", "41.1M views, Jul-Dec 2024"],
  ], { colW: [3.25, 2.05, 2.75, 1.65, 2.27], rowH: 0.44, fontSize: 13, y: 2.2 });
  cite(s, "Sources: The Numbers; Box Office Mojo (The Covenant); The Hollywood Reporter via Wikipedia (Masters of the Air); Netflix engagement report via FlixPatrol (The Six Triple Eight). Full URLs in appendix.", 6.45);
}
/* 17 WHAT THE COMPS SAY */
{
  const s = base({ notes: "Derived from slides 15-16 (The Numbers, Box Office Mojo). Multiples = worldwide gross / production budget; excludes marketing and exhibitor share." });
  kicker(s, "What the comps say");
  headline(s, "Budget discipline decides the outcome");
  bigNums(s, [
    ["The Final Countdown", "4.5x", "$12.5M budget, high concept. Closest to our budget level."],
    ["Oppenheimer", "9.9x", "The outlier: an auteur event film at $100M."],
    ["Devotion / Covenant / Ministry", "0.24-0.45x", "$55-90M military titles that struggled theatrically."],
  ], 2.45, 44);
  band(s, "A ~$30M budget keeps the break-even bar far below the $55-90M misses");
  cite(s, "Multiples are worldwide gross / production budget (The Numbers; Box Office Mojo). They exclude marketing and the theaters' share, so they are not profit.", 6.2);
}
/* 18 11/22/63 */
{
  const s = base({ notes: "Sources:\nWIRED, Feb 2016 (Hulu's most expensive project at the time): https://www.wired.com/2016/02/hulu-11-22-63/\nSymphony Advanced Media via Variety, reported by Decider Jun 22, 2016 (5.31M adult viewers, 2.53 demo rating): https://decider.com/2016/06/22/netflix-hulu-amazon-ratings-revealed/\nNetflix What We Watched, Jan-Jun 2026 (11.22.63: Season 1, 71.7M hours, 9.9M views, runtime 7:15): https://about.netflix.com/en/news/what-we-watched-the-first-half-of-2026 (report xlsx checked Dec 3, 2026); also https://flixpatrol.com/title/112263/hours/" });
  kicker(s, "Case study / 11.22.63");
  headline(s, "11.22.63 still draws viewers a decade later");
  sub(s, "Hulu limited series (2016) about a time traveler trying to stop the JFK assassination; now on Netflix");
  bigNums(s, [
    ["Hulu, 2016", "5.31M", "Adult viewers (Symphony Advanced Media, via Variety)."],
    ["Netflix, Jan-Jun 2026", "9.9M views", "71.7M hours viewed in six months."],
    ["Cost and revenue", "Not public", "WIRED called it Hulu's most expensive project at the time."],
  ], 2.6, 40);
  cite(s, "Sources: Decider (Jun 22, 2016) citing Variety / Symphony Advanced Media; Netflix 'What We Watched' Jan-Jun 2026 report; WIRED (Feb 2016). Budget and revenue have not been disclosed.");
}
/* 19 MARKET: international share chart */
{
  const s = base({ notes: "International share = international / worldwide box office, from The Numbers pages for each title (links in appendix)." });
  kicker(s, "Market / audience");
  headline(s, "WWII hits earn most of their money overseas");
  s.addChart(pres.charts.BAR, [{ name: "International share of worldwide gross", labels: ["Oppenheimer (2023)", "Inglourious Basterds (2009)", "Valkyrie (2008)", "Ministry of Ungentlemanly Warfare (2024)", "Devotion (2022)"], values: [66.5, 61.9, 59.2, 23.9, 4.4] }], {
    x: L, y: 2.1, w: 7.6, h: 4.3, barDir: "bar", chartColors: [BAR], showLegend: false, showValue: true, dataLabelFormatCode: '0.0"%"', dataLabelColor: CREAM, dataLabelFontSize: 12,
    catAxisLabelColor: BODYC, catAxisLabelFontSize: 12, catAxisLabelFontFace: BODY, valAxisHidden: true, valAxisMinVal: 0, valAxisMaxVal: 80, valGridLine: { style: "none" }, catGridLine: { style: "none" }, catAxisLineShow: false, catAxisOrientation: "maxMin",
  });
  s.addText([
    { text: "Global titles travel.", options: { bold: true, color: CREAM, breakLine: true } },
    { text: "The three WWII hits took about 60-67% of their gross outside the US and Canada.", options: { breakLine: true } },
    { text: " ", options: { breakLine: true } },
    { text: "The misses stayed home.", options: { bold: true, color: CREAM, breakLine: true } },
    { text: "Ministry and Devotion earned 76-96% domestically. International pre-sales need an internationally known cast." },
  ], { x: 8.75, y: 2.3, w: 3.9, h: 3.9, fontFace: BODY, fontSize: 16, color: BODYC, margin: 0, valign: "top" });
  cite(s, "Source: The Numbers, domestic / international / worldwide box office for each title.");
}
/* 20 MARKET: streaming long tail */
{
  const s = base({ notes: "Source: Netflix 'What We Watched' engagement report, Jan-Jun 2026 (xlsx downloaded from https://about.netflix.com/en/news/what-we-watched-the-first-half-of-2026 on Dec 3, 2026). Views = hours viewed / runtime." });
  kicker(s, "Market / audience");
  headline(s, "War titles keep earning views on Netflix");
  s.addChart(pres.charts.BAR, [{ name: "Views, Jan-Jun 2026 (millions)", labels: ["11.22.63 (2016)", "Inglourious Basterds (2009)", "The Six Triple Eight (2024)", "Oppenheimer (2023)", "The Covenant (2023)"], values: [9.9, 7.5, 3.8, 3.3, 2.3] }], {
    x: L, y: 2.1, w: 7.6, h: 4.3, barDir: "bar", chartColors: [BAR2], showLegend: false, showValue: true, dataLabelFormatCode: '0.0"M"', dataLabelColor: CREAM, dataLabelFontSize: 12,
    catAxisLabelColor: BODYC, catAxisLabelFontSize: 12, catAxisLabelFontFace: BODY, valAxisHidden: true, valAxisMinVal: 0, valAxisMaxVal: 12, valGridLine: { style: "none" }, catGridLine: { style: "none" }, catAxisLineShow: false, catAxisOrientation: "maxMin",
  });
  s.addText([
    { text: "Library value.", options: { bold: true, color: CREAM, breakLine: true } },
    { text: "Films from 2009 and a 2016 series still drew millions of views in one half-year.", options: { breakLine: true } },
    { text: " ", options: { breakLine: true } },
    { text: "Why it matters.", options: { bold: true, color: CREAM, breakLine: true } },
    { text: "Long-tail streaming demand supports licensing value after the theatrical window." },
  ], { x: 8.75, y: 2.3, w: 3.9, h: 3.9, fontFace: BODY, fontSize: 16, color: BODYC, margin: 0, valign: "top" });
  cite(s, "Source: Netflix, 'What We Watched' engagement report, January-June 2026. A view = hours viewed / runtime.");
}
/* 21 TENNESSEE */
{
  const s = base({ notes: "Sources (re-checked Dec 4, 2026): https://www.tnentertainment.com/film/incentives/grant (25% grant, $500K minimum, no cap, ECD discretion and available funds, wage limits, CPA audit; phone (615) 741.3456) ; https://www.tnentertainment.com/film/incentives/fe-incentive (F&E tax credit 40-50% of qualified payroll, first $1M of labor, non-refundable, non-transferable, 15-year carryforward; point-of-purchase sales tax exemption 9.25-9.75%; $500K minimum for scripted film) ; https://www.lbmc.com/blog/tax-benefits-film-tv-production-tennessee/\nNot shown: Tennessee's headquarters tax credit (https://www.tn.gov/revenue/taxes/sales-and-use-tax/exemptions-certificates-credits/headquarters-tax-credit.html) needs a $10M headquarters facility investment and 100 new full-time HQ jobs, so it does not fit a single film.\nIllustration uses the deck's existing $18M Tennessee-spend assumption (slide 23).\nAiden (Zeus) said the film can be made anywhere." });
  kicker(s, "Financing / home base");
  headline(s, "Tennessee: 25% cash back on in-state spend");
  bigNums(s, [
    ["Cash grant", "25%", "Of qualified Tennessee spend, paid after the spend (CPA audit)."],
    ["Minimum spend", "$500K", "Per project. Wages count up to $500K per resident."],
    ["Cap", "None", "Discretionary; subject to available state funds."],
    ["Payroll tax credit", "40-50%", "Of qualified payroll, against TN franchise and excise tax."],
  ], 2.3, 36);
  band(s, "ILLUSTRATION: 25% of an assumed $18M TN spend = $4.5M (slide 23)", 5.2);
  s.addText("Also: a point-of-purchase sales tax exemption (9.25-9.75%) on taxable production goods and services. Call first: Tennessee Entertainment Commission, 615-741-3456.", { x: L, y: 5.95, w: W, h: 0.45, fontFace: BODY, fontSize: 13, color: BODYC, margin: 0, valign: "top" });
  cite(s, "Source: Tennessee Entertainment Commission, Grant Rebate and F&E Incentive pages (tnentertainment.com/film/incentives), checked Dec 4, 2026. Illustration, not an award.", 6.5);
}
/* 22 ALTERNATIVES */
{
  const s = base({ notes: "Sources:\nNJ: https://www.njeda.gov/film/ ; https://www.njeda.gov/wp-content/uploads/2026/03/FAQ_2026-v1.pdf\nKY: https://apps.legislature.ky.gov/law/acts/26RS/documents/0194.pdf\nGA, NM, LA: https://productioninsure.com/film-tax-incentives/ (third-party 2026 summary); LA caps: https://revenue.louisiana.gov/tax-education-and-faqs/faqs/tax-reform-credits/did-the-motion-picture-production-tax-credit-change/\nGermany: https://www.ffa.de/files/ffa/Neue_Anreizfoerderung_2027/Englisch/1_Brief_Overview-Theatrical_Feature_Films-Producers_2026_11_16.pdf ; https://www.ffa.de/dfff-en" });
  kicker(s, "Financing / alternatives");
  headline(s, "Other states pay more, with more strings");
  table(s, [
    ["Location", "Incentive", "Type", "Key condition"],
    ["Tennessee", "25%", "Cash grant", "$500K minimum; discretionary; paid after spend"],
    ["New Jersey", "35% (40% studio partner)", "Transferable credit", "60% of non-post spend through NJ vendors"],
    ["Kentucky", "30%; 35% resident crew / some counties", "Refundable credit", "$75M per year statewide"],
    ["Georgia", "Up to 30% (20% + 10% logo)", "Transferable credit", "$500K minimum"],
    ["New Mexico", "25% base, uplifts to 40%", "Refundable credit", "Program cap applies"],
    ["Louisiana", "25% base, uplifts to 40%", "Transferable credit", "$125M per year; post-2025 uplifts unconfirmed"],
    ["Germany (from Jan 1, 2027)", "Up to 30%, max EUR 10M", "Federal grant", "German co-producer must apply"],
  ], { colW: [2.75, 3.3, 2.15, 3.77], rowH: 0.44, fontSize: 13, y: 2.2 });
  cite(s, "Sources: NJEDA; Kentucky 2026 session law (SB 324); ProductionInsure 2026 summary (GA, NM, LA; third-party); Louisiana Dept. of Revenue; FFA overview (Nov 16, 2026). Confirm each with the program office.", 6.45);
}
/* 23 ILLUSTRATIVE MATCH STACK */
{
  const s = base({ footer: "ILLUSTRATIVE FINANCING PLAN / USD", notes: "ILLUSTRATIVE ONLY. Assumptions, not offers. TN grant: 25% x $18M assumed TN spend = $4.5M (TEC grant terms). Pre-sale / gap: ~15% of a $30M budget, top of the 10-15% range lenders typically allow (DFI Rentals: https://www.dfirentals.com/news/how-do-indie-films-get-financed-equity-gap-loans-tax-credits-completion-bonds). The grant is paid after spend, so a bridge lender is needed; bankable credits borrow ~80-90% of value, uncertain ones 30-50% (https://film.alts.co/resources/producers-guide-tax-credit-borrowing.pdf). Whether a grant counts as 'match' is for Zeus to confirm." });
  kicker(s, "Illustrative / the $10M match");
  headline(s, "ILLUSTRATIVE: a $10M match on $30M");
  sub(s, "Assumes $18M of the $30M is spent in Tennessee. Inputs are assumptions, not offers.");
  bigNums(s, [
    ["Tennessee grant", "$4.5M", "25% of an assumed $18M Tennessee spend. Needs a bridge loan."],
    ["Pre-sales / gap", "$4.5M", "About 15% of budget; requires a named cast and a sales agent."],
    ["Equity / other", "$1.0M", "Investors, deferrals or other sources."],
    ["Match total", "$10.0M", "Plus Zeus's $10M = $20M of $30M."],
  ], 2.45, 38, [TAN, RED, MUTED, CREAM]);
  band(s, "About $10M of the $30M would still need to be financed");
  cite(s, "ILLUSTRATIVE. Grant terms: Tennessee Entertainment Commission. Gap range: DFI Rentals. Bridge advance rates: film.alts.co guide. Zeus to confirm what counts toward the match.", 6.2);
}
/* 24 CASTING PATH */
{
  const s = base({ notes: "Process summary from the research Page 'Film Funding & Lead Actor Plan' (Dec 3, 2026) and DFI Rentals financing overview. Standard industry practice; specific terms are negotiated." });
  kicker(s, "Casting strategy");
  headline(s, "The path to an A-list Letter of Intent");
  const steps = [
    ["01", "Finish the package", "Script or treatment, director, budget and a finance plan that shows the star's fee is funded."],
    ["02", "Hire a casting director", "They take the script to agents and lend credibility a new team lacks."],
    ["03", "Formal offer via agent", "Usually pay-or-play: fee guaranteed if the film does not shoot, conditional on funding and a start window."],
    ["04", "Put the LOI to work", "The attachment triggers Zeus's $10M and lets a sales agent pre-sell territories."],
  ];
  const gap = 0.35, cw = (W - gap * 3) / 4;
  steps.forEach((st, i) => {
    const x = L + i * (cw + gap);
    s.addText(st[0], { x, y: 2.4, w: cw, h: 0.8, fontFace: HEAD, fontSize: 40, bold: true, color: TAN, margin: 0 });
    rule(s, x, 3.3, cw);
    s.addText(st[1], { x, y: 3.45, w: cw, h: 0.75, fontFace: BODY, fontSize: 18, bold: true, color: CREAM, margin: 0, valign: "top" });
    s.addText(st[2], { x, y: 4.25, w: cw, h: 2.0, fontFace: BODY, fontSize: 15, color: BODYC, margin: 0, valign: "top" });
  });
  cite(s, "Sources: research Page 'Film Funding & Lead Actor Plan' (Dec 3, 2026); DFI Rentals, 'How do indie films get financed'.");
}
/* 25 WISH LIST */
{
  const s = base({ notes: "WISH LIST, NO CONTACT MADE. Lewis Pullman added Dec 4, 2026 as the Sam Weiss idea (born Jan 29, 1993; Top Gun: Maverick; Wikipedia); representation not checked. Austin Butler is the Ben Stein idea; slides 7 and 8 use their likenesses as casting concepts only. Birth dates: Wikipedia infoboxes (checked Dec 3, 2026). Representation per trade reports:\nGlen Powell CAA: https://deadline.com/2021/01/top-gun-maverick-star-glen-powell-signs-with-caa-1234666977/\nBarry Keoghan CAA: https://deadline.com/2026/08/barry-keoghan-signs-caa-1237040472/\nPaul Mescal CAA: https://variety.com/2026/film/news/paul-mescal-jessie-buckley-zeitlin-hold-on-to-your-angels-1236741030/\nCallum Turner WME: https://deadline.com/2025/08/monica-barbaro-callum-turner-one-night-only-will-gluck-1236481748/\nAustin Butler WME: https://en.wikipedia.org/wiki/Austin_Butler\nMiles Teller LBI Entertainment: https://usafilmnews.com/film-news/miles-teller-signs-with-lbi-entertainment-exclusive\nNicholas Hoult UTA (low-confidence source): https://bookingagentinfo.com/celebrity/nicholas-hoult/\nJack O'Connell: US agency not confirmed; https://mn2s.com/booking-agency/talent-roster/jack-o-connell/\nFit notes are judgment, not endorsements." });
  kicker(s, "Casting / wish list, no contact made");
  headline(s, "Leads in their 30s with war-film credibility");
  table(s, [
    ["Actor", "Born", "Relevant credit", "Representation (confirm)"],
    ["Austin Butler", "1991", "Masters of the Air (WWII); Elvis. Idea: Ben Stein", "WME"],
    ["Lewis Pullman", "1993", "Top Gun: Maverick. Idea: Sam Weiss", "Not yet checked"],
    ["Glen Powell", "1988", "Top Gun: Maverick", "CAA"],
    ["Paul Mescal", "1996", "Gladiator II; strong awards profile", "CAA"],
    ["Nicholas Hoult", "1989", "Period and studio leads", "UTA (low-confidence source)"],
    ["Barry Keoghan", "1992", "Dunkirk (WWII)", "CAA"],
    ["Callum Turner", "1990", "Masters of the Air (WWII)", "WME"],
    ["Miles Teller", "1987", "Top Gun: Maverick", "LBI Entertainment"],
    ["Jack O'Connell", "1990", "Unbroken (WWII)", "US agency not confirmed"],
  ], { colW: [2.7, 1.1, 4.6, 3.57], rowH: 0.38, fontSize: 13, y: 2.0 });
  cite(s, "WISH LIST, NO CONTACT MADE. Birth years: Wikipedia. Representation: Deadline, Variety and other trade reports; can change. Availability and fees not assessed.", 6.45);
}
/* 26 CLOSING */
{
  const s = base({ noFooter: true, theme: "dark", notes: "Closing slide mirrors the cover. Closing line: Gene's copy (Gene-Copy-v5.docx). Image: hand-drawn-style illustration of a 1919 German street in muted grays with soft radiant light and mist in a stone archway (v8: no spiral, so nothing reads as a question mark); replaces the battle image because Gene asked for no battle scenes. Contact block: only what genepabelbooks.com shows publicly (site + Contact & Appearances form; no email or phone is published there), fetched Dec 3, 2026. Company name GPA Enterprises as supplied for this deck. Credit: Creative Director: Joshua M. Smith (his only credit; he did not write the book) (v10/assets/img-closing-1919-glow.jpg)." });
  kicker(s, "Our World Without Hitler", L, 0.7);
  const yEnd = lockup(s, L, 1.15, 5.6, 0.72);
  s.addText("Learn the cost of preventing a monster from coming to power.", { x: L - 0.1, y: yEnd + 0.15, w: 5.8, h: 0.75, fontFace: HEAD, fontSize: 18, valign: "top", italic: true, color: CREAM, margin: 0, align: "center" });
  s.addText("Based on the book by Colonel Gene P. Abel, U.S. Army (Ret.), best-selling author and host of the UFO podcast Alien Agenda.", { x: L, y: yEnd + 0.9, w: 5.6, h: 0.75, fontFace: BODY, fontSize: 12.5, color: BODYC, margin: 0, valign: "top", align: "center" });
  const cy = 5.3;
  rule(s, L, cy, 5.6, TAN);
  s.addText("CONTACT", { x: L, y: cy + 0.1, w: 5.6, h: 0.26, fontFace: BODY, fontSize: 11, bold: true, color: TAN, margin: 0, charSpacing: 2 });
  s.addText("GPA Enterprises  \u00b7  Colonel Gene P. Abel, U.S. Army (Ret.)", { x: L, y: cy + 0.4, w: 5.8, h: 0.3, fontFace: BODY, fontSize: 12.5, bold: true, color: CREAM, margin: 0 });
  s.addText([{ text: "Web: ", options: { color: MUTED } }, { text: SITE_TXT, options: { hyperlink: { url: SITE, tooltip: "www.genepabelbooks.com" }, color: CREAM } }], { x: L, y: cy + 0.72, w: 5.6, h: 0.28, fontFace: BODY, fontSize: 13, margin: 0 });
  s.addText([{ text: "Contact form: ", options: { color: MUTED } }, { text: CONTACT_TXT, options: { hyperlink: { url: CONTACT, tooltip: "Contact & Appearances" }, color: CREAM } }], { x: L, y: cy + 1.02, w: 5.6, h: 0.28, fontFace: BODY, fontSize: 13, margin: 0 });
  framedArt(s, CLOSE_IMG, 6.95, 0.7, 5.7, 4.87, "closing-1919-glow", "Concept illustration: 1919 German street with soft light glowing in a stone archway");
  s.addText(ART_CREDIT_SHOWN, { x: 6.95, y: 5.75, w: 5.7, h: 0.28, fontFace: BODY, fontSize: 11, color: MUTED, margin: 0, align: "right" });
}
/* 27 APPENDIX DIVIDER */
{
  const s = base({ footer: "APPENDIX", notes: "Appendix. Image: Hand-drawn-style concept illustration (v10/assets/img-appendix-archive.jpg)." });
  kicker(s, "Appendix");
  art(s, 8.55, 0, 4.783, 6.85);
  s.addText("Sources, notes\nand assumptions", { x: L, y: 2.2, w: 7.4, h: 2.2, fontFace: HEAD, fontSize: 54, bold: true, color: CREAM, margin: 0 });
  rule(s, L, 4.7, 4, TAN);
  s.addText("Every figure in this deck, where it came from, and what is still unverified or illustrative.", { x: L, y: 4.95, w: 7.2, h: 0.8, fontFace: BODY, fontSize: 18, color: BODYC, margin: 0 });
}
/* 28-29 SOURCES */
const SOURCES = [];
function srcSlide(title, items) {
  SOURCES.push({ n: page + 1, title, items });
  const s = base({ footer: "APPENDIX / SOURCES", notes: items.map(i => i[0] + ": " + i[1]).join("\n") });
  kicker(s, "Appendix / sources");
  headline(s, title, { fontSize: 30, h: 0.7, y: 0.95 });
  const runs = [];
  items.forEach((it, i) => {
    runs.push({ text: it[0] + "  ", options: { bold: true, color: CREAM } });
    runs.push({ text: it[1], options: { color: BODYC, hyperlink: { url: it[1] }, breakLine: i < items.length - 1 } });
  });
  s.addText(runs, { x: L, y: 1.85, w: W, h: 4.95, fontFace: BODY, fontSize: items.length > 21 ? 10 : (items.length > 16 ? 11 : 12.5), margin: 0, valign: "top", paraSpaceAfter: items.length > 21 ? 2 : 4 });
}
srcSlide("Sources: comparables and audience", [
  ["Valkyrie (budget, gross, intl share)", "https://www.the-numbers.com/movie/Valkyrie"],
  ["The Final Countdown (gross)", "https://www.the-numbers.com/movie/Final-Countdown-The"],
  ["The Final Countdown (budget, Variety 1980)", "https://en.wikipedia.org/wiki/The_Final_Countdown_(film)"],
  ["Inglourious Basterds", "https://www.the-numbers.com/movie/Inglourious-Basterds-(2009)"],
  ["Oppenheimer", "https://www.the-numbers.com/movie/Oppenheimer-(2023)"],
  ["Devotion", "https://www.the-numbers.com/movie/Devotion-(2022)"],
  ["The Ministry of Ungentlemanly Warfare", "https://www.the-numbers.com/movie/Ministry-of-Ungentlemanly-Warfare-The-(2024)"],
  ["The Covenant (Box Office Mojo)", "https://www.boxofficemojo.com/title/tt4873118/"],
  ["The Tomorrow War", "https://www.the-numbers.com/movie/Tomorrow-War-The"],
  ["Masters of the Air ($250M, THR via Wikipedia)", "https://en.wikipedia.org/wiki/Masters_of_the_Air"],
  ["Masters of the Air (Variety, up to $20M/episode)", "https://variety.com/2019/tv/features/cost-of-tv-scripted-series-rises-1203378894/"],
  ["The Six Triple Eight (Netflix views)", "https://flixpatrol.com/title/the-six-triple-eight/hours/"],
  ["11.22.63 (WIRED, Hulu's most expensive)", "https://www.wired.com/2016/02/hulu-11-22-63/"],
  ["11.22.63 (5.31M viewers, Variety/Symphony)", "https://decider.com/2016/06/22/netflix-hulu-amazon-ratings-revealed/"],
  ["11.22.63 (Netflix hours)", "https://flixpatrol.com/title/112263/hours/"],
  ["BLS CPI-U (2026-dollar spot check)", "https://data.bls.gov/timeseries/CUUR0000SA0"],
  ["Netflix What We Watched, Jan-Jun 2026", "https://about.netflix.com/en/news/what-we-watched-the-first-half-of-2026"],
]);
srcSlide("Sources: financing and casting", [
  ["Tennessee grant rebate", "https://www.tnentertainment.com/film/incentives/grant"],
  ["Tennessee incentives overview", "https://www.tnentertainment.com/film/incentives"],
  ["Tennessee F&E tax credit and sales tax exemption", "https://www.tnentertainment.com/film/incentives/fe-incentive"],
  ["Tennessee headquarters tax credit (not applicable)", "https://www.tn.gov/revenue/taxes/sales-and-use-tax/exemptions-certificates-credits/headquarters-tax-credit.html"],
  ["LBMC: Tennessee incentives", "https://www.lbmc.com/blog/tax-benefits-film-tv-production-tennessee/"],
  ["New Jersey (NJEDA)", "https://www.njeda.gov/film/"],
  ["New Jersey FAQ 2026", "https://www.njeda.gov/wp-content/uploads/2026/03/FAQ_2026-v1.pdf"],
  ["Kentucky SB 324 (2026)", "https://apps.legislature.ky.gov/law/acts/26RS/documents/0194.pdf"],
  ["State summary 2026 (GA, NM, LA; third-party)", "https://productioninsure.com/film-tax-incentives/"],
  ["Louisiana credit caps", "https://revenue.louisiana.gov/tax-education-and-faqs/faqs/tax-reform-credits/did-the-motion-picture-production-tax-credit-change/"],
  ["Germany: FFA 2027 scheme overview", "https://www.ffa.de/files/ffa/Neue_Anreizfoerderung_2027/Englisch/1_Brief_Overview-Theatrical_Feature_Films-Producers_2026_11_16.pdf"],
  ["Germany: FFA / DFFF", "https://www.ffa.de/dfff-en"],
  ["Gap financing range", "https://www.dfirentals.com/news/how-do-indie-films-get-financed-equity-gap-loans-tax-credits-completion-bonds"],
  ["Incentive borrowing guide", "https://film.alts.co/resources/producers-guide-tax-credit-borrowing.pdf"],
  ["Glen Powell / CAA", "https://deadline.com/2021/01/top-gun-maverick-star-glen-powell-signs-with-caa-1234666977/"],
  ["Barry Keoghan / CAA", "https://deadline.com/2026/08/barry-keoghan-signs-caa-1237040472/"],
  ["Paul Mescal / CAA", "https://variety.com/2026/film/news/paul-mescal-jessie-buckley-zeitlin-hold-on-to-your-angels-1236741030/"],
  ["Callum Turner / WME", "https://deadline.com/2025/08/monica-barbaro-callum-turner-one-night-only-will-gluck-1236481748/"],
  ["Austin Butler (birth date, WME)", "https://en.wikipedia.org/wiki/Austin_Butler"],
  ["Lewis Pullman (birth date, credits)", "https://en.wikipedia.org/wiki/Lewis_Pullman"],
  ["Miles Teller / LBI", "https://usafilmnews.com/film-news/miles-teller-signs-with-lbi-entertainment-exclusive"],
  ["Nicholas Hoult (low-confidence)", "https://bookingagentinfo.com/celebrity/nicholas-hoult/"],
  ["Jack O'Connell (UK booking)", "https://mn2s.com/booking-agency/talent-roster/jack-o-connell/"],
]);
/* 30 NOTES & ASSUMPTIONS */
{
  const s = base({ footer: "APPENDIX / NOTES", notes: "What is unverified or illustrative." });
  kicker(s, "Appendix / notes and assumptions");
  headline(s, "What is unverified or illustrative", { fontSize: 30, h: 0.7, y: 0.95 });
  const items = [
    ["Story pages", "All story copy (slides 1-11 and 26) is by Colonel Gene P. Abel, U.S. Army (Ret.), lightly copyedited (Dec 3, 2026). Character ages and the Baby Boomer timeline still need his check."],
    ["Deal terms", "Zeus's $10M and its two triggers are a proposal, not a signed agreement."],
    ["Budget", "$32M production + $5M marketing is the author\u2019s draft (Dec 4, 2026). The ~$30M+ figure is an industry contact's verbal estimate (Dec 2, 2026), unverified."],
    ["Match stack", "ILLUSTRATIVE. $18M Tennessee spend, 15% gap and $1M equity are assumptions. ~$10M of a $30M budget is not yet covered."],
    ["Incentives", "Tennessee grant is discretionary and paid after spend; the $4.5M is an illustration. GA, NM, LA from a third-party summary. Germany's 2027 rules await EU state-aid notification."],
    ["Comps", "Budgets are studio-reported estimates; gross is not profit. 2026-dollar figures (slide 15) are the author\u2019s estimates; method not stated. Streaming data mostly not public."],
    ["Casting", "Wish list only; no one has been contacted. Representation can change; availability and fees not assessed."],
    ["Not advice", "Research for discussion, not tax, legal or investment advice."],
  ];
  const gap = 0.45, cw = (W - gap) / 2;
  items.forEach((it, i) => {
    const col = i % 2, row = Math.floor(i / 2), x = L + col * (cw + gap), y = 1.9 + row * 1.2;
    rule(s, x, y, cw);
    s.addText(it[0].toUpperCase(), { x, y: y + 0.1, w: cw, h: 0.28, fontFace: BODY, fontSize: 11, bold: true, color: TAN, margin: 0 });
    s.addText(it[1], { x, y: y + 0.4, w: cw, h: 0.75, fontFace: BODY, fontSize: 13, color: BODYC, margin: 0, valign: "top" });
  });
}
const NOAGE = process.env.NOAGE === "1";
if (!NOAGE) SLIDES.forEach((sl, i) => { const lvl = Math.round(9 * Math.pow(i / (SLIDES.length - 1), 1.15)); sl.addImage({ path: V3 + "aging-" + lvl + ".png", x: 0, y: 0, w: 13.333, h: 7.5, altText: "Paper-aging edge texture" }); });
fs.writeFileSync(__dirname + "/../v10/media.json", JSON.stringify(MEDIA, null, 1));
fs.writeFileSync(__dirname + "/../v10/sources.json", JSON.stringify(SOURCES, null, 1));
fs.writeFileSync(__dirname + "/../v10/theme-log.json", JSON.stringify(THEME_LOG, null, 1));
pres.writeFile({ fileName: __dirname + "/../v10/" + (NOAGE ? "v10-web-gen.pptx" : "v10-gen.pptx") }).then(f => console.log("wrote", f));

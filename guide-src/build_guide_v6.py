from docx import Document
from docx.shared import Pt, RGBColor, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ROW_HEIGHT_RULE
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = "/workspace/slides/gene-film-deck-blOzYw/Gene-Copy-Guide-v6.docx"
YELLOW = "FFF59D"; GREY = "EFEFEF"; BLUE = "E8F0F8"; LABEL = "D9D9D9"

doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Inches(8.5), Inches(11)
for m in ("left_margin", "right_margin"): setattr(sec, m, Inches(1))
sec.top_margin = sec.bottom_margin = Inches(0.9)

st = doc.styles
st["Normal"].font.name = "Calibri"; st["Normal"].font.size = Pt(12)
st["Normal"].element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
st["Normal"].paragraph_format.space_after = Pt(6)
st["Normal"].paragraph_format.line_spacing = 1.1
for name, size, color in (("Title", 24, "1F2A36"), ("Heading 1", 18, "1F3A5F"), ("Heading 2", 13, "1F3A5F")):
    s = st[name]; s.font.name = "Calibri"; s.font.size = Pt(size); s.font.bold = True
    s.font.color.rgb = RGBColor.from_string(color)
    rpr = s.element.get_or_add_rPr(); rf = rpr.find(qn("w:rFonts"))
    if rf is None: rf = OxmlElement("w:rFonts"); rpr.append(rf)
    for a in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"): rf.set(qn(a), "Calibri")
    for a in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
        if rf.get(qn(a)) is not None: del rf.attrib[qn(a)]
st["Heading 1"].paragraph_format.space_before = Pt(0); st["Heading 1"].paragraph_format.space_after = Pt(8)
st["Heading 2"].paragraph_format.space_before = Pt(8); st["Heading 2"].paragraph_format.space_after = Pt(4)
st["Heading 2"].paragraph_format.keep_with_next = True
# Title style: drop the default bottom border colour weirdness is fine

# header / footer
hp = sec.header.paragraphs[0]; hp.text = "Pitch Deck Copy Guide for Gene, v6"
hp.runs[0].font.size = Pt(9); hp.runs[0].font.color.rgb = RGBColor(0x80, 0x80, 0x80)
fp = sec.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = fp.add_run("Page "); r.font.size = Pt(9)
def field(par, instr):
    run = par.add_run(); run.font.size = Pt(9)
    for t, v in (("begin", None), ("instr", instr), ("separate", None), ("text", "1"), ("end", None)):
        if t == "instr":
            el = OxmlElement("w:instrText"); el.set(qn("xml:space"), "preserve"); el.text = v
        elif t == "text":
            el = OxmlElement("w:t"); el.text = v
        else:
            el = OxmlElement("w:fldChar"); el.set(qn("w:fldCharType"), t)
        run._r.append(el)
field(fp, "PAGE")

def shade(cell, color):
    tcPr = cell._tc.get_or_add_tcPr(); sh = OxmlElement("w:shd")
    sh.set(qn("w:val"), "clear"); sh.set(qn("w:color"), "auto"); sh.set(qn("w:fill"), color); tcPr.append(sh)

def borders(table, color="7F7F7F", sz=8):
    tblPr = table._tbl.tblPr; b = OxmlElement("w:tblBorders")
    for e in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement(f"w:{e}"); el.set(qn("w:val"), "single"); el.set(qn("w:sz"), str(sz))
        el.set(qn("w:space"), "0"); el.set(qn("w:color"), color); b.append(el)
    tblPr.append(b)

def set_widths(table, widths):
    tbl = table._tbl; tblPr = tbl.tblPr
    lay = OxmlElement("w:tblLayout"); lay.set(qn("w:type"), "fixed"); tblPr.append(lay)
    tw = tblPr.find(qn("w:tblW"))
    if tw is None: tw = OxmlElement("w:tblW"); tblPr.append(tw)
    tw.set(qn("w:type"), "dxa"); tw.set(qn("w:w"), str(int(sum(w.inches for w in widths) * 1440)))
    grid = tbl.tblGrid
    for gc, w in zip(grid.findall(qn("w:gridCol")), widths): gc.set(qn("w:w"), str(int(w.inches * 1440)))
    for row in table.rows:
        for c, w in zip(row.cells, widths): c.width = w

def no_split(row):
    trPr = row._tr.get_or_add_trPr(); el = OxmlElement("w:cantSplit"); trPr.append(el)

def cell_text(cell, text, bold=False, italic=False, size=None, color=None):
    p = cell.paragraphs[0]; p.paragraph_format.space_after = Pt(2)
    add_rich(p, text, bold=bold, italic=italic, size=size, color=color)
    return p

def add_rich(p, text, bold=False, italic=False, size=None, color=None):
    # **bold** segments
    parts = text.split("**")
    for i, part in enumerate(parts):
        if not part: continue
        r = p.add_run(part); r.bold = bold or (i % 2 == 1); r.italic = italic
        if size: r.font.size = Pt(size)
        if color: r.font.color.rgb = RGBColor.from_string(color)

def para(text, **kw):
    p = doc.add_paragraph(); add_rich(p, text, **kw); return p

def bullet(text, style="List Bullet"):
    p = doc.add_paragraph(style=style); add_rich(p, text); p.paragraph_format.space_after = Pt(2); return p

def boxed(lines, color, label=None, label_color="404040", italic=False):
    t = doc.add_table(rows=1, cols=1); borders(t, "BFBFBF", 4); t.alignment = WD_TABLE_ALIGNMENT.CENTER; set_widths(t, [Inches(6.5)])
    c = t.rows[0].cells[0]; shade(c, color); first = True
    if label:
        cell_text(c, label, bold=True, size=10, color=label_color); first = False
    for ln in lines:
        p = c.paragraphs[0] if first else c.add_paragraph(); first = False
        p.paragraph_format.space_after = Pt(2); add_rich(p, ln, italic=italic, size=10.5)
    sp = doc.add_paragraph(); sp.paragraph_format.space_after = Pt(0); sp.paragraph_format.line_spacing = 0.6

def copy_box(fields):
    """fields: list of (label, target, height_inches)"""
    hdr = doc.add_paragraph(); r = hdr.add_run("GENE'S COPY  (type in the yellow boxes)")
    r.bold = True; r.font.color.rgb = RGBColor.from_string("7A5C00"); hdr.paragraph_format.keep_with_next = True
    hdr.paragraph_format.space_after = Pt(3); hdr.paragraph_format.space_before = Pt(8)
    t = doc.add_table(rows=len(fields), cols=2); borders(t, "595959", 8); t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False; set_widths(t, [Inches(1.85), Inches(4.65)])
    for i, (label, target, h) in enumerate(fields):
        row = t.rows[i]; no_split(row)
        row.height = Inches(h); row.height_rule = WD_ROW_HEIGHT_RULE.AT_LEAST
        a, b = row.cells
        a.width = Inches(1.85); b.width = Inches(4.65)
        shade(a, LABEL); shade(b, YELLOW)
        cell_text(a, label, bold=True, size=11)
        pa = a.add_paragraph(); pa.paragraph_format.space_after = Pt(0)
        rr = pa.add_run(target); rr.italic = True; rr.font.size = Pt(9.5); rr.font.color.rgb = RGBColor(0x40, 0x40, 0x40)
        b.paragraphs[0].text = ""
        if i < len(fields) - 1:
            for c in (a, b):
                for pp in c.paragraphs: pp.paragraph_format.keep_with_next = True
    doc.add_paragraph().paragraph_format.space_after = Pt(0)

_PB = [False]
def page_break():
    _PB[0] = True
_orig_heading = doc.add_heading
def _heading(text, level=1):
    h = _orig_heading(text, level=level)
    if _PB[0]: h.paragraph_format.page_break_before = True; _PB[0] = False
    return h
doc.add_heading = _heading

# ---------------------------------------------------------------- content
ALL_Q = []  # (slide label, [questions])

SLIDES = [
 dict(num="1", name="Cover", job="The cover gives the film its name and one line that makes Zeus want to turn the page.",
  example=["Title: DEAD AIR", "Hook: “The next caller knows what happens tomorrow.” (7 words)",
           "Art: one moody image of the main setting (a radio booth at night)."],
  starter=["**Title:** [the book’s title, or a new film title if you want one]",
           "**Hook:** [Who] must [do what] before [what happens].   (Example shape only, under 10 words.)",
           "**Key art brief:** [Describe the cover idea you texted me on Dec 3: what is in the picture, the setting, the mood.]",
           "Already on the slide: “Adapted from the book by Colonel Gene P. Abel, U.S. Army (Ret.).”"],
  starter_note="Your notes don’t give the title or hook yet, so this is a fill-in-the-blank template.",
  q=["Will the film use the same title as your book, or a different one?",
     "In one sentence, what would make a stranger want to see this movie?",
     "Describe the cover picture you sent me: what is in it and what feeling should it give?"],
  fields=[("Film title", "1–3 words", 0.5), ("One-line hook", "Under 10 words", 0.6), ("Cover art idea", "1–2 sentences, any length", 0.9)]),

 dict(num="2", name="The Premise", job="The premise tells the whole setup of the story in one short paragraph: who, what happens, and what is at risk.",
  example=["Headline: “A warning nobody should believe” (5 words)",
           "Body: “During her final week on air, a disgraced radio host receives a call describing tomorrow’s murder. When the next caller names her estranged daughter, she must discover who controls the calls and why they chose her.” (about 37 words)"],
  starter=["**Headline:** [3–7 words naming the danger or the big question]",
           "**Body:** Adapted from the book by Colonel Gene P. Abel, U.S. Army (Ret.), [TITLE] is a [World War II] story about [main character], who [what they set out to do]. When [the event that changes everything], [he/she/they] must [the hard task], with [what could be lost] hanging in the balance."],
  starter_note="Facts used: the film is adapted from your book, and every comparable film you named is set in or around World War II. The WWII part is in brackets because you said the comps are “not exactly what we’re doing.”",
  q=["What is the story about, in two or three plain sentences?",
     "When and where does it happen?",
     "Who is the main character and what are they trying to do?",
     "What goes wrong, or what event kicks the story off?",
     "What happens if they fail?"],
  fields=[("Headline", "3–7 words", 0.5), ("Premise paragraph", "About 35–50 words (3–4 sentences)", 1.6), ("Picture idea (optional)", "One sentence", 0.6)]),

 dict(num="3", name="The Film at a Glance", job="This slide gives three quick facts side by side: what kind of movie it is, its format, and where and when it takes place.",
  example=["GENRE: “A mystery thriller with an intimate mother–daughter drama at its center.”",
           "FORMAT: “Eight serialized episodes of approximately 50 minutes…”",
           "SETTING: “Present-day Detroit. A struggling independent radio station becomes the center of a citywide investigation.” (15–25 words each)"],
  starter=["**Genre:** A [military-historical action drama] set during [World War II][, with a time-travel element, only if the book has one]. In the spirit of The Final Countdown and Valkyrie.",
           "**Format:** A feature film of about [120] minutes, aimed at a [PG-13 / R] rating, for theatrical and streaming release.",
           "**Setting:** [Years]. [Main places]. The story moves between [place one] and [place two]."],
  starter_note="Facts used: the comps you named (The Final Countdown, Valkyrie, Inglourious Basterds, Flight World War II, and the title I heard as Storm Through Time) are WWII films, several with time travel. Running time and rating are guesses.",
  q=["What kind of movie is it: war, action, drama, thriller, time travel, or a mix?",
     "Does the story include time travel, like The Final Countdown, or is it straight history?",
     "Roughly how long should the film be, and is it for families or adults only?",
     "What years and which places does the story cover?"],
  fields=[("Genre", "15–25 words", 0.9), ("Format (running time, rating)", "15–25 words", 0.8), ("Setting", "15–25 words", 0.9)]),

 dict(num="4", name="The Appeal", job="The appeal explains the hook that keeps an audience on the edge of their seat: the question they keep asking and what is at stake.",
  example=["Headline: “Every rescue changes the target” (5 words)",
           "Body: “Each broadcast offers Mara a chance to save someone. Acting on a warning also exposes her sources, draws suspicion and brings the people behind the calls closer to her daughter.” (about 30 words)"],
  starter=["**Headline:** [3–7 words: the twist that makes every choice dangerous]",
           "**Body:** Every time [main character] [takes the key action], [the good result]. But it also [the cost or danger it creates], and [the threat] moves closer to [who or what they love most]."],
  starter_note="Your notes don’t describe the central hook yet, so this is a template.",
  q=["What question will the audience keep asking while they watch?",
     "What makes this story different from other WWII films you’ve seen?",
     "Each time the hero succeeds, what new problem does it cause?"],
  fields=[("Headline", "3–7 words", 0.5), ("Appeal paragraph", "About 30–45 words", 1.3), ("Picture idea (optional)", "One sentence", 0.6)]),

 dict(num="5", name="The World of the Film", job="This slide describes the three places or forces that shape the story, each in two or three sentences.",
  example=["THE STATION: “WDRN occupies the upper floors of a nearly empty downtown building. Its overnight crew knows the city through the people who still call.”",
           "THE CITY / THE HIDDEN NETWORK: same length, 20–30 words each, with a short 2–3 word label."],
  starter=["**[PLACE / ERA 1]:** [e.g. the main battlefront, ship, base or town]. [What life is like there.]",
           "**[PLACE / ERA 2]:** [a second place or time the story moves to]. [Why it matters.]",
           "**[THE HIDDEN FORCE]:** [the power behind the conflict: an army, a secret plan, history itself]. [How it threatens the characters.]"],
  starter_note="Your notes don’t name the places in the book yet, so this is a template.",
  q=["What are the two or three most important places in the story?",
     "What is life like in each place during the story?",
     "Is there a hidden force or secret working behind the scenes? What is it?"],
  fields=[("World 1: label + text", "Label 2–3 words; text 20–30 words", 1.0), ("World 2: label + text", "Label 2–3 words; text 20–30 words", 1.0), ("Hidden force: label + text", "Label 2–3 words; text 20–30 words", 1.0)]),

 dict(num="6", name="Two Sides of the Conflict", job="This slide shows the two sides that collide: who each is, what they want, and what it costs them.",
  example=["THE OVERNIGHT CREW: “A host, producer and engineer try to verify the warnings while keeping their station alive. Broadcasting the truth could expose the person helping them.”",
           "CIVIC SHIELD: “A powerful contractor uses access to emergency systems to stage incidents…” (about 30 words each)"],
  starter=["**[SIDE A]:** [Who they are] try to [goal] while [pressure]. [What doing the right thing could cost them.]",
           "**[SIDE B]:** [Who they are] want [goal]. [Why Side A threatens them.]"],
  starter_note="Your notes don’t say who the two sides are yet, so this is a template.",
  q=["Who are the two sides in this story (people, groups, armies or countries)?",
     "What does each side want?",
     "What does each side stand to lose?"],
  fields=[("Side A: name + text", "Name 2–3 words; text 25–35 words", 1.2), ("Side B: name + text", "Name 2–3 words; text 25–35 words", 1.2)]),

 dict(num="7", name="The Lead", job="This slide introduces the hero: name, a one-line tagline, a short portrait, and the pressure that squeezes them.",
  example=["Name: Mara Vega.  Tagline: “She needs another chance to get the story right.” (9 words)",
           "Body: “Mara, 43, lost her investigative career after a false accusation destroyed an innocent man. Overnight radio offers a smaller audience and somewhere to hide…” (about 45 words)",
           "Dramatic pressure: “saving June requires her to listen before she acts.”"],
  starter=["**Name:** [Character name]",
           "**Tagline:** [He/She] [needs or wants something, in under 10 words].",
           "**Portrait:** [Name], [age], is a [role, e.g. pilot / officer / civilian] who [backstory in one line]. [What they want.] [What stands in the way.]",
           "**Dramatic pressure:** [the choice that tightens around this character]."],
  starter_note="Your notes don’t describe the lead yet. One thing to check: the casting wish list on slide 25 assumes leads in their 30s with war-film credibility. Tell me if the hero is a different age.",
  q=["Who is the main character and how old are they?",
     "What is their job or role (soldier, pilot, civilian, officer)?",
     "What happened in their past that shapes them?",
     "What does the hero want, and what stands in the way?",
     "What hard choice do they face?"],
  fields=[("Character name", "Name only", 0.45), ("Tagline", "Under 10 words", 0.55), ("Portrait", "40–60 words", 1.5), ("Dramatic pressure", "Under 15 words", 0.55), ("Picture idea (optional)", "One sentence. We won’t use a real actor’s likeness.", 0.55)]),

 dict(num="8", name="The Antagonist", job="This slide introduces the main opponent: who they are, why they oppose the hero, and what they will do to stay in control.",
  example=["Name: Adrian Vale.  Tagline: “He sells the city protection.” (5 words)",
           "Body: “Vale, 51, built Civic Shield after a disaster made him a public hero. His business now depends on proving public services cannot cope…” (about 45 words)",
           "Dramatic pressure: “keeping control requires increasingly public acts of violence.”"],
  starter=["**Name:** [Character name]",
           "**Tagline:** [He/She] [what they want or do, in under 10 words].",
           "**Portrait:** [Name], [age], [who they are and where their power comes from]. [Why the hero is a threat to them.] [What they do about it.]",
           "**Dramatic pressure:** [what they must do to keep control]."],
  starter_note="Your notes don’t describe the antagonist yet. If the opponent is a real historical figure, say so; that changes how we handle the art.",
  q=["Who or what is the main opponent: one person, a group, an army, or something else?",
     "How old are they and where does their power come from?",
     "Why do they oppose the hero?",
     "How far will they go to win?"],
  fields=[("Character name", "Name only", 0.45), ("Tagline", "Under 10 words", 0.55), ("Portrait", "40–60 words", 1.5), ("Dramatic pressure", "Under 15 words", 0.55), ("Picture idea (optional)", "One sentence", 0.55)]),

 dict(num="9", name="The Circle Around the Lead", job="This slide introduces three important supporting characters in two or three sentences each.",
  example=["LENA BROOKS: “The detective investigating the first murder suspects Mara knows more than she admits. Her own department relies on Civic Shield.”",
           "SAMIR DOSS / THE CALLER: same length, about 20–30 words each."],
  starter=["**[NAME / ROLE]:** [Who they are to the hero.] [What they want or hide.]",
           "**[NAME / ROLE]:** [Who they are to the hero.] [What they want or hide.]",
           "**[NAME / ROLE]:** [Who they are to the hero.] [What they want or hide.]"],
  starter_note="Fact used: you said the book has a very large cast and you’re listing which characters get a full description and which just get a mention. Pick your top three for this slide. The rest can stay off the deck for now.",
  q=["From your character list, which three people matter most after the hero and the villain?",
     "What is each one’s relationship to the hero?",
     "What does each one want, or what secret do they keep?"],
  fields=[("Character 1: name/role + text", "20–30 words", 1.0), ("Character 2: name/role + text", "20–30 words", 1.0), ("Character 3: name/role + text", "20–30 words", 1.0)]),

 dict(num="10", name="The Story in Three Acts", job="This slide tells the story start to finish in three short blocks: beginning, middle and end.",
  example=["OPENING: “The crew verifies the warnings and saves the first intended victims. Mara recognizes a link to the story that ended her career.”",
           "MIDDLE / ENDGAME: same length, about 25–35 words each. It gives the ending away; investors want to know it."],
  starter=["**Act One:** [Who we meet and where.] [The event that starts the story.]",
           "**Act Two:** [How things get worse.] [The big turn halfway through.]",
           "**Act Three:** [The final confrontation.] [How it ends, and what it costs.]"],
  starter_note="Fact used: you’re working on the scenes from the script. Pick one key scene for each act and describe it in a sentence or two.",
  q=["How does the story begin, and what event sets it in motion?",
     "What is the biggest surprise or turning point in the middle?",
     "How does it end? (It’s fine to give away the ending here.)",
     "Which scene from your script best shows each act?"],
  fields=[("Act One", "20–35 words", 1.1), ("Act Two", "20–35 words", 1.1), ("Act Three", "20–35 words", 1.1)]),

 dict(num="11", name="Tone and Visual Language", job="This slide tells Zeus how the film will look, move and sound.",
  example=["INSIDE: “Amber console lights, worn acoustic panels and faces reflected in studio glass…”",
           "OUTSIDE: “Winter streets and industrial spaces under emergency lights…”",
           "SOUND: “Close voices, interference and stretches of silence turn listening into suspense.” (about 20–30 words each)"],
  starter=["**Images:** [Colors and light, e.g. faded 1940s tones], [period texture: uniforms, aircraft, ships, newsreels].",
           "**Action:** Big set pieces used selectively, [e.g. one major battle], so the film fits a budget of about $30M. Like The Final Countdown and Flight World War II, which kept costs down by staying in a few key locations.",
           "**Sound:** [Score style, e.g. orchestral / sparse], with [period sounds: engines, radio chatter]."],
  starter_note="Facts used: the ~$30M+ budget estimate from your contact, and your point that Flight World War II stayed cheap because most scenes are in the plane. Everything in brackets is a guess.",
  q=["What should the film look like: colors, light, era details?",
     "How big are the action scenes, and which one is the biggest?",
     "What kind of music and sounds do you imagine?"],
  fields=[("Images", "20–30 words", 0.9), ("Action", "20–30 words", 0.9), ("Sound", "20–30 words", 0.9)]),

 dict(num="26", name="Closing Slide", job="The closing slide repeats the title and leaves Zeus with one last line, often an echo of the opening hook.",
  example=["Title: DEAD AIR", "Closing line: “The next caller is waiting.” (5 words; it echoes the cover’s “The next caller knows what happens tomorrow.”)"],
  starter=["**Title:** [same as the cover]",
           "**Closing line:** [A short echo of your hook, under 10 words.]",
           "Already on the slide: “Colonel Gene P. Abel, U.S. Army (Ret.).”"],
  starter_note="Template: this depends on the hook you write for slide 1.",
  q=["What is the last thing you want Zeus to remember about the story?",
     "Can you turn your cover hook into a short closing echo?"],
  fields=[("Closing line", "Under 10 words", 0.6)]),
]

# ---------------- Title + intro
t = doc.add_paragraph("Pitch Deck Copy Guide for Gene, v6", style="Title")
para("For Colonel Gene P. Abel, U.S. Army (Ret.), from Joshua M. Smith, Creative Director  ·  December 4, 2026", italic=True, color="595959")
CONFIRM = [
 dict(num="15", name="2026 dollars for the older films",
  now=["Slide 15 now shows your 2026-dollar columns exactly as you wrote them: The Final Countdown $36M budget / $171M gross; Valkyrie $140M / $312M; Inglourious Basterds $110M / $504M. The note reads “Adjusted to 2026 dollars: author’s estimates; method not stated.” The nominal columns keep the sourced figures ($12.5M / $56.6M; $90M / $203.9M; $70M / $316.8M).",
       "**A quick check with the government inflation index (BLS CPI-U, October 2026):** Valkyrie and Inglourious Basterds match within about 2%. The Final Countdown comes out higher: $12M in 1980 is about $49M today, and $57M is about $233M (your figures are about 27% lower). I have not changed your numbers."],
  q=["Which method did you use (CPI, a box-office ticket-price index, or another source)? We can name it on the slide.", "Keep $36M / $171M for The Final Countdown, or update them?", "Your sheet lists Inglourious Basterds at $321M when made; the deck’s source (The Numbers) says $316.8M. OK to keep $316.8M?"],
  fields=[("Method", "A few words", 0.5), ("Final Countdown 2026 $", "Keep or new figures", 0.6)]),
 dict(num="21", name="Tennessee incentive (already in the deck)",
  now=["The Tennessee page is slide 21 (and the example on slide 23). I re-checked it on the Tennessee Entertainment Commission site on Dec 4, 2026:",
       "**25% cash grant** on qualified Tennessee spend; **$500,000 minimum** per project; **no cap**, but awards are discretionary and depend on state funds; paid after the money is spent (CPA audit). Wages count up to the first $500,000 per Tennessee resident.",
       "**Also available:** a franchise and excise tax credit of 40–50% of qualified payroll, and a sales tax exemption (9.25–9.75%) on production purchases. The headquarters tax credit needs a $10M headquarters building and 100 new jobs, so it does not apply to one film.",
       "**Illustration:** 25% of an assumed $18M Tennessee spend = $4.5M. Contact: Tennessee Entertainment Commission, 615-741-3456."],
  q=["How much of your $32M budget could realistically be spent in Tennessee?", "Should the deck show Tennessee as the planned home base?"],
  fields=[("Tennessee spend", "Dollar estimate", 0.5), ("Home base?", "Yes / no / other state", 0.5)]),
 dict(num="8", name="Sam Weiss: lead, friend or antagonist?",
  now=["You put Sam Weiss in the **Antagonist** box. Your copy for him is warm (Ben’s best friend, cave explorer, engineer), so the slide is labeled **“The best friend”** for now, with your words unchanged."],
  q=["Is Sam the antagonist, a second lead, or Ben’s best friend?", "Is there a villain or opposing force we should show (for example Hitler in 1919, or history itself)?"],
  fields=[("Label for slide 8", "2–4 words", 0.5), ("Antagonist (if any)", "Name + 1–2 sentences", 0.9)]),
 dict(num="7–10", name="Ages and the Baby Boomer line",
  now=["Slides 7–9 say Ben, Sam, Becky and Rebecca are in their mid-thirties in 2018 (born around 1983). Act three says Ben, Sam and Rebecca “were Baby Boomers” (born 1946–64), and that Becky was not."],
  q=["Should the characters be older, or is the point that their parents or grandparents were Baby Boomers?", "Why is Becky still born in the new 2018?"],
  fields=[("Corrected line", "One sentence", 0.9)]),
 dict(num="3, 11", name="San Jose in 1960",
  now=["Slide 3 lists San Jose “in 1919, 1960 and 2018”. Slide 11 says “normal colors in 1960 (the new 2018)”, and the new 2018 looks like the early 1960s."],
  q=["Does the story actually visit 1960, or is “1960” the look of the new 2018?"],
  fields=[("Setting line for slide 3", "15–25 words", 0.8)]),
 dict(num="7, 9", name="Hospital name",
  now=["Slide 7: “the Santa Clara hospital where he works”. Slide 9 (you wrote “Sata Clare Hospital”) now reads “Santa Clara Hospital in San Jose”."],
  q=["What is the hospital’s exact name? Is it a real hospital or a fictional one?"],
  fields=[("Hospital name", "Exact name", 0.5)]),
 dict(num="1, 26", name="Cover and closing pictures",
  now=["You asked for no battle scenes, so the closing slide (26) now shows a gray 1919 German street with soft light glowing in a stone archway, instead of the battle scene with the circle. The cover keeps the book portrait. Slide 4’s picture idea was left blank, so it keeps the desk with old newspapers and a map."],
  q=["Are these pictures OK, or would you like something else on slides 1, 4 or 26?"],
  fields=[("Picture changes", "Optional, any length", 0.8)]),
]
doc.add_heading("Read this first", level=1)
para("Gene, thank you! You filled in every story box, and all of it is in the deck now (slides 1–11 and the closing slide). I only fixed obvious typos and trimmed for fit. The look-and-feel slide now follows your color plan (vibrant 2018, gray and muted 1919 Germany, normal 1960s look), and the battle pictures are gone.")
para("**New (Dec 4):** your budget is on slide 14 and your 2026-dollar figures are on slide 15. The first two items below are new.\n**What’s left:** seven quick confirmations where your pages disagree with each other or where I had to choose a label, plus the business questions from last time. Type in the yellow boxes, or answer by voice memo or text. Thanks! Josh")
h = doc.add_heading("Checklist", level=2); h.paragraph_format.space_before = Pt(4)
rows = [("Slide", "To confirm", "What’s needed", "Word target")]
targets = {"15": ("Method and Final Countdown figures", "A few words"), "21": ("Tennessee spend; home base", "Numbers"), "8": ("Label, and the antagonist if any", "2–4 words; 1–2 sentences"), "7–10": ("Ages vs. Baby Boomers", "One sentence"),
           "3, 11": ("Does the story visit 1960?", "15–25 words"), "7, 9": ("Exact hospital name", "Name only"), "1, 26": ("OK on the pictures?", "Optional")}
for c in CONFIRM: rows.append((c["num"], c["name"], *targets[c["num"]]))
rows.append(("12–25", "Business questions", "Six questions near the end", "Any length"))
tb = doc.add_table(rows=len(rows), cols=4); borders(tb, "8C8C8C", 4); tb.alignment = WD_TABLE_ALIGNMENT.CENTER
widths = [Inches(0.7), Inches(2.0), Inches(2.25), Inches(1.55)]; set_widths(tb, widths)
for i, rw in enumerate(rows):
    no_split(tb.rows[i])
    for j, v in enumerate(rw):
        c = tb.rows[i].cells[j]; c.width = widths[j]
        cell_text(c, v, bold=(i == 0), size=10)
        if i == 0: shade(c, "1F3A5F"); c.paragraphs[0].runs[0].font.color.rgb = RGBColor(255, 255, 255)
        elif i % 2 == 0: shade(c, "F4F6F9")
h = doc.add_heading("Already in the deck from your copy", level=2); h.paragraph_format.space_before = Pt(8)
for _b in ["**Slides 1–3:** title, hook, premise, genre, format and setting (from your first round).",
           "**Slide 4:** “Can they live in their 2018?” and your appeal paragraph.",
           "**Slides 5–6:** the world (2018 in San Jose, the new 2018, history changed) and the two sides (time; identity and technology).",
           "**Slides 7–9:** Ben Stein (the lead), Sam Weiss, Becky Harris, Rebecca Beck and Jane Harris, with new pictures of Ben in scrubs and Sam in a hard hat.",
           "**Slides 10–11:** your three acts, and your images, action and sound notes.",
           "**Slide 26:** “Learn the cost of preventing a monster from coming to power.”"]: bullet(_b)

# ---------------- Confirmation sections
for s in CONFIRM:
    page_break()
    title = f"Slides {s['num']}: {s['name']}" if not s['num'].isdigit() else f"Slide {s['num']}: {s['name']}"
    doc.add_heading(title, level=1)
    doc.add_heading("What the deck says now", level=2)
    boxed(s["now"], BLUE)
    doc.add_heading("Questions", level=2)
    for q in s["q"]: bullet(q)
    copy_box(s["fields"])
    ALL_Q.append((title, s["q"]))

# ---------------- Business section
page_break()
doc.add_heading("Business slides 12–25: already filled in", level=1)
para("Nothing to write here. This is just so you know what’s covered. Every figure on these slides carries its source, and estimates are labeled.")
biz = [
 "**12, Business divider:** “The opportunity, the market and the money.” (Optional: a picture idea.)",
 "**13, The ask:** Zeus commits $10M once either trigger is met: (A) GPA Enterprises raises a matching $10M, or (B) an A-list actor signs a commitment or Letter of Intent. Labeled as a proposal, not a signed deal.",
 "**14, Budget:** Plan for ~$30M or more, not $20–25M, per your industry contact (Dec 2), higher with A-level cast. Notes that you’re drafting a line budget.",
 "**15, Your comps:** The Final Countdown ($12.5M budget, $56.6M gross, 4.5x), Valkyrie ($90M, $203.9M, 2.3x), Inglourious Basterds ($70M, $316.8M, 4.5x). Figures are in original dollars for now; restating them in 2026 dollars, as your contact advised, is still to do.",
 "**16–17, Recent comps:** Oppenheimer (9.9x) up top; Devotion, The Covenant and Ministry of Ungentlemanly Warfare (0.24–0.45x) as warnings; plus The Tomorrow War, Masters of the Air and The Six Triple Eight on streaming. The point: a ~$30M budget keeps the bar to break even low.",
 "**18, 11.22.63:** You couldn’t find its numbers, so I dug: 5.31M adult viewers on Hulu (2016), and 9.9M views (71.7M hours) on Netflix in Jan–Jun 2026. Budget and revenue were never made public.",
 "**19–20, Audience:** WWII hits earn about 60–67% of their gross overseas, and war titles keep drawing Netflix views years later.",
 "**21–22, Tennessee and alternatives:** Tennessee pays a 25% cash grant on qualified in-state spend ($500K minimum, no cap, discretionary, paid after the spend). It’s compared with NJ, KY, GA, NM, LA and Germany. This is the “make it anywhere” option you asked for.",
 "**23, Example $10M match (illustrative):** Tennessee grant $4.5M + pre-sales $4.5M + equity $1M = $10M. About $10M of a $30M budget would still need funding.",
 "**24–25, Casting:** The steps to an A-list Letter of Intent, plus a wish list of actors in their 30s with war-film credits (Austin Butler, Glen Powell, Paul Mescal, Nicholas Hoult, Barry Keoghan, Callum Turner, Miles Teller, Jack O’Connell). Nobody has been contacted.",
]
for b in biz: bullet(b)
doc.add_heading("Business questions only you can answer", level=2)
para("These come from your voice notes. Answer whichever you can. They tighten slides 13, 14, 15 and 21–23.")
BIZ_Q = [
 "What has Aiden told you about where Zeus’s production facility is, and which tax credits Zeus already uses or can get?",
 "Does Zeus invest its own money, or does it raise money from other investors?",
 "How is your budget draft coming? Can you send the $20–25M budget breakdowns you photographed, so I can type them in properly?",
 "What is your industry contact’s name and spelling (I heard Murray and Morrie), and may we name him or his role as the source of the ~$30M estimate?",
 "Can you send the source for your 2026-dollar figures (e.g. Final Countdown $36M cost / $171M revenue), so the deck can use them?",
 "Should Flight World War II (2015, about $1M) and the films I heard as “Storm Through Time” and “Frontier” go on the comps page? If so, please confirm the exact titles.",
]
for q in BIZ_Q: bullet(q, "List Number")
ALL_Q.append(("Business (slides 12–25)", BIZ_Q))

# ---------------- Quick questions
page_break()
doc.add_heading("Quick questions (answer by voice memo or text)", level=1)
para("If typing in the boxes feels like a chore, just answer these, in any order and in your own words. I’ll turn your answers into slide copy.")
n = 1
for label, qs in ALL_Q:
    h = doc.add_paragraph(); r = h.add_run(label); r.bold = True; r.font.color.rgb = RGBColor.from_string("1F3A5F")
    h.paragraph_format.space_before = Pt(6); h.paragraph_format.space_after = Pt(2); h.paragraph_format.keep_with_next = True
    for q in qs:
        p = doc.add_paragraph(); p.paragraph_format.left_indent = Inches(0.3); p.paragraph_format.first_line_indent = Inches(-0.3)
        p.paragraph_format.space_after = Pt(2); p.add_run(f"{n}.\t{q}"); n += 1
        p.paragraph_format.tab_stops.add_tab_stop(Inches(0.3))

doc.core_properties.title = "Pitch Deck Copy Guide for Gene, v6 (open items only)"
doc.core_properties.author = "Joshua M. Smith"
doc.save(OUT); print("saved", OUT, "questions:", n - 1)

#!/usr/bin/env python3
"""v11: embed Colonel Gene P. Abel narration as click-to-play audio on narrated slides (no effects).
Add a plate later: add an entry to NARR and rerun on the v10 pptx."""
import sys,copy
from pptx import Presentation
from pptx.util import Emu,Pt
from pptx.dml.color import RGBColor
from PIL import Image,ImageDraw
from lxml import etree
SRC,DST=sys.argv[1],sys.argv[2]
import json,os
CFG=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"narration.json")))
WEB=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",os.environ.get("WEBDIR","web-v11"))
NARR={int(k):os.path.join(WEB,v["src"]) for k,v in CFG.items()}
POS={int(k):v["pos"] for k,v in CFG.items()}
LABEL="Hear from Colonel Gene P. Abel, U.S. Army (Ret.)"
ICON="v11/narr-icon.png"
S=512;im=Image.new("RGBA",(S,S),(123,89,62,255));d=ImageDraw.Draw(im)
d.ellipse((8,8,S-8,S-8),fill=(225,180,108,255),outline=(42,29,20,255),width=10)
d.polygon([(S*0.40,S*0.28),(S*0.40,S*0.72),(S*0.74,S*0.50)],fill=(42,29,20,255))
im.save(ICON)
NS={'a':'http://schemas.openxmlformats.org/drawingml/2006/main','p':'http://schemas.openxmlformats.org/presentationml/2006/main',
    'r':'http://schemas.openxmlformats.org/officeDocument/2006/relationships'}
AUDIO_RT='http://schemas.openxmlformats.org/officeDocument/2006/relationships/audio'
prs=Presentation(SRC)
for n,path in NARR.items():
    s=prs.slides[n-1]
    LW=3566160;sz=Emu(457200);xe=int(12192000*(1-POS[n][0]/100));y=Emu(int(2.6/100*6858000));lx=xe-LW;x=Emu(lx-457200-91440)
    pic=s.shapes.add_movie(path,x,y,sz,sz,poster_frame_image=ICON,mime_type="audio/mp4")
    pic.name=f"Narration - Colonel Gene P. Abel (slide {n})"
    el=pic._element
    vf=el.find('.//a:videoFile',NS)
    rid=vf.get('{%s}link'%NS['r'])
    af=etree.SubElement(vf.getparent(),'{%s}audioFile'%NS['a']);af.set('{%s}link'%NS['r'],rid)
    vf.getparent().replace(vf,af); 
    # move audioFile to the position videoFile had (first child of nvPr)
    nvPr=af.getparent();nvPr.remove(af);nvPr.insert(0,af)
    rel=s.part.rels[rid];rel._reltype=AUDIO_RT;rel.__dict__["reltype"]=AUDIO_RT
    # timing: auto-start 3 s after the slide appears (PowerPoint "Start: Automatically", delay 3.00 s);
    # the icon stays a click-to-play/pause toggle; audio stops on slide change (no "play across slides").
    spid=el.find('.//p:cNvPr',NS).get('id')
    import subprocess
    dur=int(float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",path]).decode())*1000)
    old=s.element.find('p:timing',NS)
    if old is not None: s.element.remove(old)
    T=f"""<p:timing xmlns:p="{NS['p']}"><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst>
<p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>
<p:par><p:cTn id="3" fill="hold"><p:stCondLst><p:cond delay="indefinite"/><p:cond evt="onBegin" delay="0"><p:tn val="2"/></p:cond></p:stCondLst><p:childTnLst>
<p:par><p:cTn id="4" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>
<p:par><p:cTn id="5" presetID="1" presetClass="mediacall" presetSubtype="0" fill="hold" nodeType="afterEffect"><p:stCondLst><p:cond delay="3000"/></p:stCondLst><p:childTnLst>
<p:cmd type="call" cmd="playFrom(0.0)"><p:cBhvr><p:cTn id="6" dur="{dur}" fill="hold"/><p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl></p:cBhvr></p:cmd>
</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>
</p:childTnLst></p:cTn><p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst><p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq>
<p:audio><p:cMediaNode vol="80000"><p:cTn id="7" fill="hold" display="0"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst><p:endCondLst><p:cond evt="onStopAudio" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:endCondLst></p:cTn><p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl></p:cMediaNode></p:audio>
</p:childTnLst></p:cTn></p:par></p:tnLst></p:timing>"""
    tm=etree.fromstring(T.replace("\n",""))
    # p:timing goes after p:clrMapOvr / p:transition, before p:extLst
    ext=s.element.find('p:extLst',NS)
    if ext is not None: ext.addprevious(tm)
    else: s.element.append(tm)
    cNvPr=el.find('.//p:cNvPr',NS);cNvPr.set('descr',LABEL)
    tb=s.shapes.add_textbox(Emu(lx),y,Emu(LW),sz)
    tf=tb.text_frame;tf.word_wrap=False;tf.margin_left=tf.margin_right=Emu(91440)
    tb.fill.solid();tb.fill.fore_color.rgb=RGBColor(0x2A,0x1D,0x14)
    sf=tb.fill._xPr.find(".//a:srgbClr",NS);a_=etree.SubElement(sf,"{%s}alpha"%NS["a"]);a_.set("val","82000")
    from pptx.enum.text import MSO_ANCHOR;tf.vertical_anchor=MSO_ANCHOR.MIDDLE
    r=tf.paragraphs[0].add_run();r.text=LABEL;r.font.size=Pt(10.5);r.font.name="Arial";r.font.bold=True;r.font.color.rgb=RGBColor(0xFB,0xF4,0xE9)
    p2=tf.add_paragraph();r2=p2.add_run();r2.text="Starts after 3 seconds. Click the icon to pause or play.";r2.font.size=Pt(9);r2.font.name="Arial";r2.font.color.rgb=RGBColor(0xF4,0xEE,0xE4)
    tb.name=f"Narration label (slide {n})"
prs.save(DST);print("saved",DST)

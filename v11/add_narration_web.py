#!/usr/bin/env python3
"""v11: add Colonel Gene P. Abel narration players to web deck (v10 -> v11).
Add a plate later: drop narration/slide-NN-gene.m4a and add NN to NARR below, rerun."""
import os,re,sys,os
SRC,DST=sys.argv[1],sys.argv[2]
import json
CFG=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"narration.json")))
NARR={int(k):v["src"] for k,v in CFG.items()}
POS={int(k):v["pos"] for k,v in CFG.items()}
LABEL="Hear from Colonel Gene P. Abel, U.S. Army (Ret.)"
h=open(SRC).read()
h=h.replace("(DRAFT v10)","(DRAFT "+os.environ.get("DECKVER","v11")+")")
css=""".narr{position:absolute;z-index:6;display:flex;align-items:center;gap:.6em;cursor:pointer;
background:rgba(20,16,12,.80);color:#F4EEE4;border:1px solid rgba(225,180,108,.7);border-radius:999px;
font:600 clamp(10px,1.15vw,16px) Arial,Helvetica,sans-serif;letter-spacing:.03em;padding:.55em 1.1em .55em .6em;transition:background .3s,border-color .3s}
.narr:hover,.narr:focus-visible{background:rgba(60,40,26,.9);border-color:#E1B46C;outline:none}
.narr .ic{display:inline-flex;align-items:center;justify-content:center;width:1.9em;height:1.9em;border-radius:50%;background:#E1B46C;color:#2A1D14;font-size:.95em;flex:none}
.narr .bar{position:absolute;left:1.2em;right:1.2em;bottom:.22em;height:2px;background:rgba(225,180,108,.25);border-radius:2px;overflow:hidden;opacity:0;transition:opacity .3s}
.narr .bar i{display:block;height:100%;width:0;background:#E1B46C}
.narr.playing .bar{opacity:1}
"""
h=h.replace("</style>",css+"</style>",1)
for n,src in NARR.items():
    m=re.search(r'(<section [^>]*data-n="%d"[^>]*>)(.*?)(</section>)'%n,h,re.S)
    assert m, n
    btn=(f'<button class="narr" type="button" style="right:{POS[n][0]}%;top:{POS[n][1]}%" data-n="{n}" aria-label="{LABEL} (play narration for slide {n})">'
         f'<span class="ic" aria-hidden="true">&#9654;</span><span class="tx">{LABEL}</span><span class="bar"><i></i></span></button>'
         f'<audio class="narr-a" preload="auto" src="{src}"></audio>')
    h=h[:m.start()]+m.group(1)+m.group(2)+btn+m.group(3)+h[m.end():]
js="""
/* ---------- narration (v11): Colonel Gene P. Abel's own recordings ----------
   Auto-starts 3 s after a narrated slide is entered; any slide change stops it at once,
   rewinds it and cancels a pending timer, so clips never overlap. Browsers block sound
   until the first click/tap/key: the deck's existing first-gesture unlock (firstGesture)
   also unlocks narration, and a clip that was blocked starts on that first gesture.
   Muting the deck sound (M / Sound button) suppresses auto-start; the button still plays. */
let narrT=null,narrPending=null;
function narrUI(b,on){b.classList.toggle('playing',on);b.querySelector('.ic').innerHTML=on?'&#10074;&#10074;':'&#9654;';
 if(AC&&soundOn)master.gain.setTargetAtTime(on?0.12:0.55,AC.currentTime,.3)}
function narrStop(){clearTimeout(narrT);narrT=null;narrPending=null;
 document.querySelectorAll('.narr-a').forEach(a=>{if(!a.paused)a.pause();try{a.currentTime=0}catch(e){}});
 document.querySelectorAll('.narr').forEach(b=>{narrUI(b,false);b.querySelector('.bar i').style.width='0'})}
function narrPlay(b){const a=b.nextElementSibling;if(!b.closest('.slide').classList.contains('on'))return;
 const pr=a.play();narrUI(b,true);if(pr)pr.catch(()=>{narrUI(b,false);narrPending=b})}
function narrArm(sl){clearTimeout(narrT);narrT=null;const b=sl&&sl.querySelector('.narr');if(!b)return;
 narrT=setTimeout(()=>{narrT=null;if(userMuted)return;narrPlay(b)},3000)}
const _fgOrig=firstGesture;
firstGesture=function(){_fgOrig();if(narrPending){const b=narrPending;narrPending=null;narrPlay(b)}};
document.querySelectorAll('.narr').forEach(b=>{const a=b.nextElementSibling;
 function toggle(){clearTimeout(narrT);narrT=null;narrPending=null;firstGesture();
  if(a.paused)narrPlay(b);else{a.pause();narrUI(b,false)}}
 b.addEventListener('click',e=>{e.stopPropagation();toggle()});
 b.addEventListener('touchstart',e=>{e.stopPropagation()},{passive:true});
 b.addEventListener('touchend',e=>{e.stopPropagation();e.preventDefault();toggle()},{passive:false});
 b.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' ')e.stopPropagation()});
 a.addEventListener('timeupdate',()=>{if(a.duration)b.querySelector('.bar i').style.width=(100*a.currentTime/a.duration)+'%'});
 a.addEventListener('ended',()=>{narrUI(b,false);b.querySelector('.bar i').style.width='0';try{a.currentTime=0}catch(e){}})});
/* If narration on this slide was blocked by the browser, the viewer's first click or key
   only unlocks sound and starts Gene's clip (it does not also change slide). */
function narrFirst(e){if(narrPending&&!(e.target.closest&&e.target.closest('#ui'))){e.stopImmediatePropagation();if(e.cancelable&&e.type!=='touchend')e.preventDefault();firstGesture()}}
document.getElementById('stage').addEventListener('click',narrFirst,true);
addEventListener('keydown',narrFirst,true);
"""
# arm narration on slide enter
h=h.replace("vids(next,true);","vids(next,true);if(typeof narrArm==='function')narrArm(next);",1)
assert "narrArm(next)" in h
# stop narration whenever the slide changes
h=h.replace("function go(n,quiet){n=Math.max(0,Math.min(S.length-1,n));if(n===i)return;",
            "function go(n,quiet){n=Math.max(0,Math.min(S.length-1,n));if(n===i)return;if(typeof narrStop==='function')narrStop();",1)
assert "narrStop();" in h
h=h.replace("go((parseInt(location.hash.slice(1))||1)-1,true);",js+"go((parseInt(location.hash.slice(1))||1)-1,true);",1)
open(DST,"w").write(h)
print("ok",len(h))

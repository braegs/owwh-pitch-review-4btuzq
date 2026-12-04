"""Build web-v10/ : rendered slide bases (no aging) + live layers (Ken Burns art, video, smoke, aging, grain, dust),
transitions and synthesized sound. Usage: python3 v10/build_web_v10.py RENDER_DIR_OF_v10-web-gen"""
import json, shutil, pathlib, html, sys
w = pathlib.Path(__file__).parent.parent
rd = pathlib.Path(sys.argv[1]); web = w / "web-v10"
if web.exists(): shutil.rmtree(web)
(web / "slides").mkdir(parents=True); (web / "media").mkdir()
theme = json.loads((w / "v10/theme-log.json").read_text())
src = {s["n"]: s for s in json.loads((w / "v10/sources.json").read_text())}
media = json.loads((w / "v10/media.json").read_text())
N = len(theme)
for f in (w / "v10/web-media").iterdir(): shutil.copy(f, web / "media" / f.name)
for k in {m["key"] for m in media}:
    p = w / ("v2/assets/cover-portrait.jpg" if k == "cover-portrait" else f"v10/assets/img-{k}.jpg")
    shutil.copy(p, web / "media" / f"img-{k}.jpg")
lv = lambda n: round(9 * ((n - 1) / (N - 1)) ** 1.15)
for n in range(1, N + 1): shutil.copy(w / f"v10/assets/aging-{lv(n)}.png", web / "media" / f"aging-{lv(n)}.png")
VIDEO = {2: "premise-vortex", 12: "projector"}          # art panels that play a clip
SMOKE = {1, 26}                                       # full-slide smoke overlay (screen blend)
BURN = {1, 12, 26, 27}                                # slides entered with the burn transition
SITE = "https://www.genepabelbooks.com"; CONTACT = "https://www.genepabelbooks.com/contact-appearances/"
LINKS = {1: [(0.5, 6.7, 8.3, 0.34, SITE, "GPA Enterprises / Colonel Gene P. Abel, U.S. Army (Ret.): www.genepabelbooks.com")],
         26: [(0.68, 6.0, 4.2, 0.32, SITE, "www.genepabelbooks.com"), (0.68, 6.3, 4.6, 0.32, CONTACT, "Contact & Appearances form")]}
pct = lambda v, tot: f"{100 * v / tot:.3f}%"
secs = []
for t in theme:
    n = t["n"]; bg = "#" + t["bg"]; layers = []
    if n in src:
        s = src[n]; ink = "#" + t["text"]; kick = "#" + t["kicker"]
        rows = "".join(f'<li><b>{html.escape(a)}</b> <a href="{html.escape(u)}" target="_blank" rel="noopener">{html.escape(u)}</a></li>' for a, u in s["items"])
        base = (f'<div class="html" style="background:{bg};color:{ink}"><div class="k" style="color:{kick}">APPENDIX / SOURCES</div>'
                f'<h2>{html.escape(s["title"])}</h2><ul style="--ink:{ink}">{rows}</ul>'
                f'<div class="ft">APPENDIX / SOURCES</div><div class="pn" style="color:{kick}">{n:02d}</div></div>')
    else:
        shutil.copy(rd / f"slide-{n:02d}.jpg", web / "slides" / f"slide-{n:02d}.jpg")
        base = f'<img class="base" src="slides/slide-{n:02d}.jpg" alt="Slide {n}" draggable="false">'
    for m in [m for m in media if m["n"] == n]:
        box = f'left:{pct(m["x"],13.333)};top:{pct(m["y"],7.5)};width:{pct(m["w"],13.333)};height:{pct(m["h"],7.5)}'
        inner = f'<img class="kbimg" src="media/img-{m["key"]}.jpg" alt="" draggable="false">'
        if n in VIDEO:
            v = VIDEO[n]
            inner += f'<video class="clip" muted loop playsinline preload="metadata" poster="media/img-{m["key"]}.jpg" data-src="media/vid-{v}.mp4"></video>'
        cap = {"lead-ben-scrubs": "Ben Stein, casting concept: Austin Butler", "sam-hardhat-cave": "Sam Weiss, casting concept: Lewis Pullman"}.get(m["key"], ""); cap = f'<span class="cap">{cap}</span>' if cap else ""
        layers.append(f'<div class="kb{" framed" if m["kind"]=="cover" else ""}" style="{box}">{inner}{cap}</div>')
    if n in SMOKE:
        layers.append('<video class="smoke" muted loop playsinline preload="metadata" poster="media/poster-mist.jpg" data-src="media/vid-mist.mp4"></video>')
    for (lx, ly, lw, lh, url, tip) in LINKS.get(n, []):
        layers.append(f'<a class="lnk" href="{url}" target="_blank" rel="noopener" title="{tip}" style="left:{pct(lx,13.333)};top:{pct(ly,7.5)};width:{pct(lw,13.333)};height:{pct(lh,7.5)}"></a>')
    layers.append(f'<img class="age" src="media/aging-{lv(n)}.png" alt="" draggable="false">')
    cls = "slide" + (" src" if n in src else "") + (" burn" if n in BURN else "") + (" dark" if t["text"] == "F4EEE4" else "")
    secs.append(f'<section class="{cls}" data-bg="{bg}" data-n="{n}" aria-label="Slide {n} of {N}">{base}{"".join(layers)}</section>')

CSS = r"""
@property --r{syntax:'<percentage>';inherits:false;initial-value:150%}
html,body{margin:0;height:100%;overflow:hidden;background:#3D3933;transition:background .8s;font-family:Arial,Helvetica,sans-serif;-webkit-text-size-adjust:100%}
#stage{position:fixed;inset:0;display:flex;align-items:center;justify-content:center;touch-action:pan-y}
#deck{position:relative;width:min(100vw,calc(100dvh*16/9));aspect-ratio:16/9;box-shadow:0 14px 50px rgba(0,0,0,.55);overflow:hidden;background:#1A1410}
.slide{position:absolute;inset:0;opacity:0;visibility:hidden}
.slide.on{opacity:1;visibility:visible;z-index:2}
.slide.out{visibility:visible;z-index:1;animation:outflick .55s steps(6) forwards}
.slide.in{animation:inflick .6s linear}
.slide.in.burn{animation:none;-webkit-mask-image:radial-gradient(circle at 50% 55%,#000 var(--r),transparent calc(var(--r) + 6%));mask-image:radial-gradient(circle at 50% 55%,#000 var(--r),transparent calc(var(--r) + 6%));animation:burnin 1.1s ease-in forwards}
@keyframes burnin{from{--r:0%}to{--r:150%}}
@keyframes inflick{0%{opacity:0;filter:brightness(1.8) sepia(.4)}15%{opacity:.7}25%{opacity:.35}40%{opacity:.9;filter:brightness(1.25) sepia(.2)}55%{opacity:.75}100%{opacity:1;filter:none}}
@keyframes outflick{0%{opacity:1}100%{opacity:0;filter:brightness(.6)}}
#burnglow{position:absolute;inset:0;z-index:5;pointer-events:none;opacity:0;background:radial-gradient(circle at 50% 55%,transparent 0 var(--r),rgba(255,170,60,.85) calc(var(--r) + 1%),rgba(120,40,0,.6) calc(var(--r) + 4%),transparent calc(var(--r) + 9%))}
#burnglow.go{animation:burnglow 1.1s ease-in forwards}
@keyframes burnglow{0%{--r:0%;opacity:1}85%{opacity:1}100%{--r:150%;opacity:0}}
.base,.slide img.base{width:100%;height:100%;display:block;user-select:none;-webkit-user-select:none}
.kb{position:absolute;overflow:hidden}
.kb.framed{outline:0}
.lnk{position:absolute;z-index:6;display:block;border-radius:3px;cursor:pointer}.lnk:hover,.lnk:focus-visible{background:rgba(225,180,108,.14);outline:1px solid rgba(225,180,108,.55)}
.kbimg,.clip{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transform-origin:60% 40%}
.slide.on .kbimg{animation:kenburns 22s ease-in-out infinite alternate}
@keyframes kenburns{from{transform:scale(1.02) translate(0,0)}to{transform:scale(1.12) translate(-2%,-1.5%)}}
.clip{opacity:0;transition:opacity 1.2s}
.clip.playing{opacity:1}
.cap{position:absolute;left:0;right:0;bottom:0;background:rgba(0,0,0,.55);color:#F4EEE4;font:400 clamp(6px,1.05cqw,15px) Arial;padding:.7em 1.3em}
#deck{container-type:inline-size}
.smoke{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;mix-blend-mode:screen;opacity:0;pointer-events:none;transition:opacity 2s}
.slide.on .smoke.playing{opacity:.32}
.age{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;z-index:3}
.html{position:absolute;inset:0;container-type:size;padding:6.6cqh 5.1cqw;box-sizing:border-box}
.html .k{font-weight:700;font-size:1.5cqh;letter-spacing:.15em}
.html h2{font-family:Georgia,serif;font-size:4.6cqh;margin:2.4cqh 0 2.6cqh}
.html ul{list-style:none;margin:0;padding:0;font-size:min(1.9cqh,1.6cqw);line-height:1.55}
.html li{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.html a{color:var(--ink);text-decoration:underline;text-underline-offset:.15em;position:relative;z-index:4}
.html .ft{position:absolute;left:5.1cqw;bottom:3.7cqh;font-size:1.2cqh;letter-spacing:.1em;opacity:.8}
.html .pn{position:absolute;right:5.1cqw;bottom:3.4cqh;font-size:1.5cqh}
/* global film overlays */
#grain,#dust{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;z-index:6}
#grain{opacity:.07;mix-blend-mode:overlay}
#dust{opacity:.55}
#vignette{position:absolute;inset:0;pointer-events:none;z-index:6;background:radial-gradient(ellipse at center,transparent 62%,rgba(20,12,6,.28) 100%)}
#flash{position:absolute;inset:0;z-index:7;pointer-events:none;background:#fff6e0;opacity:0}
#flash.go{animation:flash .32s steps(4)}
@keyframes flash{0%{opacity:.18}50%{opacity:.04}75%{opacity:.1}100%{opacity:0}}
#progress{position:absolute;left:0;bottom:0;height:3px;z-index:8;background:linear-gradient(90deg,#E1B46C,#E05253);transition:width .6s}
#hint{display:none}
#begin{white-space:nowrap;max-width:92vw;overflow:hidden;text-overflow:ellipsis;position:fixed;top:max(14px,env(safe-area-inset-top));left:50%;transform:translateX(-50%);z-index:20;background:rgba(20,16,12,.78);color:#F4EEE4;border:1px solid rgba(225,180,108,.6);border-radius:22px;font:600 13px Arial;padding:8px 16px;letter-spacing:.04em;transition:opacity .6s}
#begin .sm{display:none}@media (max-width:700px){#begin .lg{display:none}#begin .sm{display:inline}}
#begin.gone{opacity:0;pointer-events:none}
#ui.idle{opacity:0}
#ui{transition:opacity .4s;position:fixed;left:0;right:0;bottom:max(10px,env(safe-area-inset-bottom));display:flex;justify-content:center;gap:12px;align-items:center;pointer-events:none;z-index:20}
#ui button,#count{pointer-events:auto;background:rgba(20,16,12,.74);color:#F4EEE4;border:1px solid rgba(244,238,228,.25);border-radius:20px;font:600 14px Arial;padding:7px 14px}
#ui button{cursor:pointer;min-width:44px;min-height:36px}
#ui button[aria-pressed="true"]{border-color:#E1B46C;color:#E1B46C}
@media (orientation:portrait) and (max-width:700px){
 #hint{display:block;position:fixed;top:max(60px,calc(env(safe-area-inset-top) + 50px));left:50%;transform:translateX(-50%);white-space:nowrap;background:rgba(20,16,12,.7);color:#F4EEE4;border-radius:14px;padding:5px 12px;font:12px Arial;z-index:20}
 #begin{font-size:12px}
 .slide.src.on{position:fixed;inset:0;z-index:10}
 .src .age{display:none}
 .src .html{position:absolute;inset:0;overflow-y:auto;-webkit-overflow-scrolling:touch;container-type:normal;padding:96px 18px 96px}
 .src .html .k{font-size:11px}.src .html h2{font-size:22px;margin:10px 0 14px}
 .src .html ul{font-size:13px;line-height:1.4}.src .html li{white-space:normal;overflow-wrap:anywhere;margin-bottom:9px}
 .src .html .ft,.src .html .pn{display:none}
 body.srcon #hint{display:none}
}
@media (prefers-reduced-motion:reduce){
 .slide.out,.slide.in,.slide.in.burn{animation:none!important;-webkit-mask-image:none;mask-image:none}
 .slide{transition:opacity .25s}
 .slide.on .kbimg{animation:none}
 #burnglow,#flash{display:none}
 #dust{display:none}
 .smoke,.clip{display:none}
}
"""

JS = r"""
const S=[...document.querySelectorAll('.slide')];let i=-1;
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const deck=document.getElementById('deck'),glow=document.getElementById('burnglow'),flash=document.getElementById('flash');
/* ---------- sound (Web Audio, synthesized; starts only after a user gesture) ---------- */
let AC=null,master=null,amb=null,soundOn=false,userMuted=false;
function noiseBuf(sec,brown){const b=AC.createBuffer(1,AC.sampleRate*sec,AC.sampleRate),d=b.getChannelData(0);let l=0;
 for(let k=0;k<d.length;k++){const w=Math.random()*2-1;if(brown){l=(l+0.02*w)/1.02;d[k]=l*3.5}else d[k]=w}return b}
function initAudio(){if(AC)return;AC=new (window.AudioContext||window.webkitAudioContext)();master=AC.createGain();master.gain.value=0;master.connect(AC.destination);
 // room tone: looping brown noise, low-passed, plus a faint projector whir
 const src=AC.createBufferSource();src.buffer=noiseBuf(4,true);src.loop=true;const lp=AC.createBiquadFilter();lp.type='lowpass';lp.frequency.value=380;
 const g=AC.createGain();g.gain.value=.16;src.connect(lp).connect(g).connect(master);src.start();
 const wh=AC.createBufferSource();wh.buffer=noiseBuf(2,false);wh.loop=true;const bp=AC.createBiquadFilter();bp.type='bandpass';bp.frequency.value=900;bp.Q.value=6;
 const wg=AC.createGain();wg.gain.value=.0;const lfo=AC.createOscillator();lfo.frequency.value=18;const lg=AC.createGain();lg.gain.value=.006;
 lfo.connect(lg).connect(wg.gain);wh.connect(bp).connect(wg).connect(master);wh.start();lfo.start();amb=g}
function setSound(on){soundOn=on;document.getElementById('snd').setAttribute('aria-pressed',on?'true':'false');
 document.getElementById('snd').textContent=on?'\u{1F50A} Sound':'\u{1F507} Sound';
 if(AC){AC.resume();master.gain.setTargetAtTime(on?0.55:0,AC.currentTime,.25)}}
function click(){if(!soundOn||!AC)return;const t=AC.currentTime;
 [0,.045,.09].forEach((o,k)=>{const s=AC.createBufferSource();s.buffer=noiseBuf(.03,false);const f=AC.createBiquadFilter();f.type='highpass';f.frequency.value=1800-k*400;
  const g=AC.createGain();g.gain.setValueAtTime(.5-k*.12,t+o);g.gain.exponentialRampToValueAtTime(.001,t+o+.028);s.connect(f).connect(g).connect(master);s.start(t+o)});
 const th=AC.createOscillator();th.type='sine';th.frequency.setValueAtTime(95,t);th.frequency.exponentialRampToValueAtTime(40,t+.12);
 const tg=AC.createGain();tg.gain.setValueAtTime(.35,t);tg.gain.exponentialRampToValueAtTime(.001,t+.14);th.connect(tg).connect(master);th.start(t);th.stop(t+.16)}
function whoosh(){if(!soundOn||!AC)return;const t=AC.currentTime,s=AC.createBufferSource();s.buffer=noiseBuf(1.3,false);const f=AC.createBiquadFilter();f.type='bandpass';f.Q.value=1.2;
 f.frequency.setValueAtTime(300,t);f.frequency.exponentialRampToValueAtTime(2400,t+1.0);const g=AC.createGain();g.gain.setValueAtTime(.001,t);g.gain.exponentialRampToValueAtTime(.22,t+.35);
 g.gain.exponentialRampToValueAtTime(.001,t+1.2);s.connect(f).connect(g).connect(master);s.start(t)}
function firstGesture(){if(AC)return;initAudio();if(!userMuted)setSound(true);document.getElementById('begin').classList.add('gone')}
/* ---------- video handling ---------- */
function vids(sl,play){sl.querySelectorAll('video').forEach(v=>{if(RM)return;if(play){if(!v.src)v.src=v.dataset.src;v.play().then(()=>v.classList.add('playing')).catch(()=>{})}else{v.pause();v.classList.remove('playing')}})}
/* ---------- navigation ---------- */
function go(n,quiet){n=Math.max(0,Math.min(S.length-1,n));if(n===i)return;const prev=S[i],next=S[n];const fwd=n>i;i=n;
 S.forEach(s=>s.classList.remove('in','out'));
 if(prev){prev.classList.remove('on');if(!RM)prev.classList.add('out');vids(prev,false);setTimeout(()=>prev.classList.remove('out'),600)}
 next.classList.add('on');
 if(prev&&!RM){next.classList.add('in');if(next.classList.contains('burn')&&fwd){glow.classList.remove('go');void glow.offsetWidth;glow.classList.add('go');whoosh()}else{flash.classList.remove('go');void flash.offsetWidth;flash.classList.add('go')}
  setTimeout(()=>next.classList.remove('in'),1150)}
 if(prev&&!quiet)click();
 vids(next,true);document.body.style.background=next.dataset.bg;document.getElementById('count').textContent=(i+1)+' / '+S.length;
 document.getElementById('progress').style.width=(100*(i+1)/S.length)+'%';
 history.replaceState(null,'','#'+(i+1));document.body.classList.toggle('srcon',next.classList.contains('src'));}
document.getElementById('prev').onclick=e=>{e.stopPropagation();firstGesture();go(i-1)};
document.getElementById('next').onclick=e=>{e.stopPropagation();firstGesture();go(i+1)};
document.getElementById('snd').onclick=e=>{e.stopPropagation();const was=!AC;initAudio();document.getElementById('begin').classList.add('gone');if(was){userMuted=false;setSound(true)}else{userMuted=soundOn;setSound(!soundOn)}};
document.getElementById('fs').onclick=e=>{e.stopPropagation();firstGesture();const d=document.documentElement;if(!document.fullscreenElement&&d.requestFullscreen)d.requestFullscreen();else if(document.exitFullscreen)document.exitFullscreen()};
addEventListener('keydown',e=>{if(e.key==='m'||e.key==='M'){initAudio();userMuted=soundOn;setSound(!soundOn);return}firstGesture();
 if(['ArrowRight','PageDown',' ','Enter'].includes(e.key)){e.preventDefault();go(i+1)}
 else if(['ArrowLeft','PageUp','Backspace'].includes(e.key)){e.preventDefault();go(i-1)}
 else if(e.key==='Home')go(0);else if(e.key==='End')go(S.length-1);else if(e.key==='f'||e.key==='F')document.getElementById('fs').click()});
let tx=null,ty=null,moved=false;const st=document.getElementById('stage');
st.addEventListener('touchstart',e=>{tx=e.touches[0].clientX;ty=e.touches[0].clientY;moved=false},{passive:true});
st.addEventListener('touchend',e=>{if(tx===null)return;const dx=e.changedTouches[0].clientX-tx,dy=e.changedTouches[0].clientY-ty;
 if(Math.abs(dx)>40&&Math.abs(dx)>Math.abs(dy)){moved=true;firstGesture();go(dx<0?i+1:i-1)}tx=null},{passive:true});
st.addEventListener('click',e=>{firstGesture();if(moved){moved=false;return}if(e.target.closest('a'))return;
 if(e.target.closest('.src .html')&&matchMedia('(orientation:portrait) and (max-width:700px)').matches)return;go(e.clientX<innerWidth/3?i-1:i+1)});
/* ---------- parallax (mouse only) ---------- */
if(!RM&&matchMedia('(pointer:fine)').matches)deck.addEventListener('mousemove',e=>{const r=deck.getBoundingClientRect(),px=(e.clientX-r.left)/r.width-.5,py=(e.clientY-r.top)/r.height-.5;
 deck.querySelectorAll('.slide.on .kb').forEach(k=>k.style.transform=`translate(${px*-6}px,${py*-5}px)`);document.getElementById('dust').style.transform=`translate(${px*8}px,${py*6}px)`});
/* ---------- film grain + dust/scratches (canvas, ~12 fps) ---------- */
const gc=document.getElementById('grain'),gx=gc.getContext('2d'),dc=document.getElementById('dust'),dx=dc.getContext('2d');
function sizeC(){[gc,dc].forEach(c=>{c.width=Math.max(320,deck.clientWidth/2|0);c.height=Math.max(180,deck.clientHeight/2|0)})}sizeC();addEventListener('resize',sizeC);
function grain(){const w=gc.width,h=gc.height,img=gx.createImageData(w,h),d=img.data;for(let k=0;k<d.length;k+=4){const v=Math.random()*255|0;d[k]=d[k+1]=d[k+2]=v;d[k+3]=255}gx.putImageData(img,0,0)}
function dust(){const w=dc.width,h=dc.height;dx.clearRect(0,0,w,h);const dk=S[i]&&S[i].classList.contains('dark');
 dx.fillStyle=dk?'rgba(240,230,210,.5)':'rgba(40,25,15,.45)';dx.strokeStyle=dx.fillStyle;
 for(let k=0;k<(Math.random()*5|0);k++){dx.beginPath();dx.arc(Math.random()*w,Math.random()*h,Math.random()*1.4+.3,0,7);dx.fill()}
 if(Math.random()<.18){dx.lineWidth=.6;dx.beginPath();const x=Math.random()*w;dx.moveTo(x,0);dx.lineTo(x+(Math.random()*6-3),h);dx.globalAlpha=.35;dx.stroke();dx.globalAlpha=1}
 if(Math.random()<.05){dx.beginPath();const x=Math.random()*w,y=Math.random()*h;dx.moveTo(x,y);dx.quadraticCurveTo(x+12,y+8,x+20,y-4);dx.lineWidth=.7;dx.stroke()}}
grain();if(!RM){setInterval(()=>{grain();dust()},83)}
/* ---------- UI idle ---------- */
let ht;function wake(){const u=document.getElementById('ui');u.classList.remove('idle');clearTimeout(ht);ht=setTimeout(()=>u.classList.add('idle'),2800)}
['mousemove','touchstart','keydown','click'].forEach(ev=>addEventListener(ev,wake,{passive:true}));wake();
go((parseInt(location.hash.slice(1))||1)-1,true);
addEventListener('hashchange',()=>{const n=parseInt(location.hash.slice(1));if(n)go(n-1);});
"""
page = ("""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="robots" content="noindex,nofollow">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Our World Without Hitler - Feature Film Concept (DRAFT v10)</title><style>""" + CSS + """</style></head><body>
<div id="stage"><div id="deck">
""" + "\n".join(secs) + """
<div id="burnglow"></div><div id="flash"></div><canvas id="grain"></canvas><canvas id="dust"></canvas><div id="vignette"></div><div id="progress"></div>
</div></div>
<div id="begin"><span class="lg">Click, tap or press a key to begin &middot; sound on (M to mute)</span><span class="sm">Tap to begin &middot; sound on</span></div>
<div id="hint">Rotate your phone for full-size slides</div>
<div id="ui"><button id="prev" aria-label="Previous slide">&#8592;</button><span id="count">1 / 1</span><button id="next" aria-label="Next slide">&#8594;</button><button id="snd" aria-pressed="false" aria-label="Toggle sound">&#128263; Sound</button><button id="fs" aria-label="Fullscreen">&#x26F6;</button></div>
<script>""" + JS + """</script></body></html>""")
(web / "index.html").write_text(page); print("wrote", web / "index.html", len(secs), "slides")

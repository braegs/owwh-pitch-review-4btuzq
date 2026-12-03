"""Build web/index.html from the rendered v2 slides + sources.json + theme-log.json."""
import json, shutil, pathlib, html
w = pathlib.Path(__file__).parent.parent
rd = pathlib.Path(__import__("sys").argv[1])
web = w / "web"; (web / "slides").mkdir(parents=True, exist_ok=True)
theme = json.loads((w / "v2/theme-log.json").read_text())
src = {s["n"]: s for s in json.loads((w / "v2/sources.json").read_text())}
secs = []
for t in theme:
    n = t["n"]; bg = "#" + t["bg"]
    if n in src:
        s = src[n]; ink = "#" + t["text"]; kick = "#" + t["kicker"]
        rows = "".join(f'<li><b>{html.escape(a)}</b> <a href="{html.escape(u)}" target="_blank" rel="noopener">{html.escape(u)}</a></li>' for a, u in s["items"])
        body = (f'<div class="html" style="background:{bg};color:{ink}"><div class="k" style="color:{kick}">APPENDIX / SOURCES</div>'
                f'<h2>{html.escape(s["title"])}</h2><ul style="--ink:{ink}">{rows}</ul>'
                f'<div class="ft">APPENDIX / SOURCES</div><div class="pn" style="color:{kick}">{n:02d}</div></div>')
    else:
        shutil.copy(rd / f"slide-{n:02d}.jpg", web / "slides" / f"slide-{n:02d}.jpg")
        body = f'<img src="slides/slide-{n:02d}.jpg" alt="Slide {n}" draggable="false">'
    secs.append(f'<section class="slide{" src" if n in src else ""}" data-bg="{bg}" aria-label="Slide {n}">{body}</section>')
page = """<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Our World Without Hitler - Feature Film Concept (DRAFT)</title>
<style>
html,body{margin:0;height:100%;overflow:hidden;background:#141413;transition:background .5s;font-family:Arial,Helvetica,sans-serif;-webkit-text-size-adjust:100%}
#stage{position:fixed;inset:0;display:flex;align-items:center;justify-content:center;touch-action:pan-y}
#deck{position:relative;width:min(100vw,calc(100dvh*16/9));aspect-ratio:16/9;box-shadow:0 10px 40px rgba(0,0,0,.45)}
.slide{position:absolute;inset:0;opacity:0;visibility:hidden;transition:opacity .45s}
.slide.on{opacity:1;visibility:visible}
.slide img{width:100%;height:100%;display:block;user-select:none;-webkit-user-select:none}
.html{position:absolute;inset:0;container-type:size;padding:6.6cqh 5.1cqw;box-sizing:border-box}
.html .k{font-weight:700;font-size:1.5cqh;letter-spacing:.15em}
.html h2{font-family:Georgia,serif;font-size:4.6cqh;margin:2.4cqh 0 2.6cqh}
.html ul{list-style:none;margin:0;padding:0;font-size:min(1.9cqh,1.6cqw);line-height:1.55}
.html li{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.html a{color:var(--ink);text-decoration:underline;text-underline-offset:.15em}
.html .ft{position:absolute;left:5.1cqw;bottom:3.7cqh;font-size:1.2cqh;letter-spacing:.1em;opacity:.8}
.html .pn{position:absolute;right:5.1cqw;bottom:3.4cqh;font-size:1.5cqh}
#hint{display:none}
@media (orientation:portrait) and (max-width:700px){
 #hint{display:block;position:fixed;top:max(14px,env(safe-area-inset-top));left:0;right:0;text-align:center;color:rgba(244,238,228,.75);font:13px Arial;mix-blend-mode:difference}
 .slide.src.on{position:fixed;inset:0;z-index:2}
 .src .html{position:absolute;inset:0;overflow-y:auto;-webkit-overflow-scrolling:touch;container-type:normal;padding:56px 18px 96px}
 .src .html .k{font-size:11px}.src .html h2{font-size:22px;margin:10px 0 14px}
 .src .html ul{font-size:13px;line-height:1.4}.src .html li{white-space:normal;overflow-wrap:anywhere;margin-bottom:9px}
 .src .html .ft,.src .html .pn{display:none}
 body.srcon #hint{display:none}
}
#ui.idle{opacity:0}
#ui{transition:opacity .4s;position:fixed;left:0;right:0;bottom:max(10px,env(safe-area-inset-bottom));display:flex;justify-content:center;gap:14px;align-items:center;pointer-events:none}
#ui button,#count{pointer-events:auto;background:rgba(20,20,19,.72);color:#F4EEE4;border:1px solid rgba(244,238,228,.25);border-radius:20px;font:600 14px Arial;padding:7px 14px}
#ui button{cursor:pointer;min-width:44px;min-height:36px}
</style></head><body>
<div id="stage"><div id="deck">
""" + "\n".join(secs) + """
</div></div>
<div id="hint">Rotate your phone for full-size slides</div>
<div id="ui"><button id="prev" aria-label="Previous slide">&#8592;</button><span id="count">1 / 1</span><button id="next" aria-label="Next slide">&#8594;</button></div>
<script>
const S=[...document.querySelectorAll('.slide')];let i=0;
function go(n){i=Math.max(0,Math.min(S.length-1,n));S.forEach((s,k)=>s.classList.toggle('on',k===i));
 document.body.style.background=S[i].dataset.bg;document.getElementById('count').textContent=(i+1)+' / '+S.length;
 history.replaceState(null,'','#'+(i+1));document.body.classList.toggle('srcon',S[i].classList.contains('src'));}
document.getElementById('prev').onclick=e=>{e.stopPropagation();go(i-1)};
document.getElementById('next').onclick=e=>{e.stopPropagation();go(i+1)};
addEventListener('keydown',e=>{if(['ArrowRight','PageDown',' ','Enter'].includes(e.key)){e.preventDefault();go(i+1)}
 else if(['ArrowLeft','PageUp','Backspace'].includes(e.key)){e.preventDefault();go(i-1)}
 else if(e.key==='Home')go(0);else if(e.key==='End')go(S.length-1)});
let tx=null,ty=null,moved=false;
const st=document.getElementById('stage');
st.addEventListener('touchstart',e=>{tx=e.touches[0].clientX;ty=e.touches[0].clientY;moved=false},{passive:true});
st.addEventListener('touchend',e=>{if(tx===null)return;const dx=e.changedTouches[0].clientX-tx,dy=e.changedTouches[0].clientY-ty;
 if(Math.abs(dx)>40&&Math.abs(dx)>Math.abs(dy)){moved=true;go(dx<0?i+1:i-1)}tx=null},{passive:true});
st.addEventListener('click',e=>{if(moved){moved=false;return}if(e.target.closest('a'))return;if(e.target.closest('.src .html')&&matchMedia('(orientation:portrait) and (max-width:700px)').matches)return;
 go(e.clientX<innerWidth/3?i-1:i+1)});
let ht;function wake(){const u=document.getElementById('ui');u.classList.remove('idle');clearTimeout(ht);ht=setTimeout(()=>u.classList.add('idle'),2500)}
['mousemove','touchstart','keydown','click'].forEach(ev=>addEventListener(ev,wake,{passive:true}));wake();
go((parseInt(location.hash.slice(1))||1)-1);
</script></body></html>"""
(web / "index.html").write_text(page); print("wrote", web / "index.html", len(secs), "slides")

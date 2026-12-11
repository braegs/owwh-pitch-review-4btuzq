import asyncio
from playwright.async_api import async_playwright
LOG="""window.__L=[];window.__t0=performance.now();document.querySelectorAll('.narr-a').forEach(a=>{const n=a.closest('[data-n],section,.slide');['playing','pause'].forEach(ev=>a.addEventListener(ev,()=>__L.push([ev,Math.round(performance.now()-__t0),a.getAttribute('src')||a.currentSrc.split('/').pop()])))});
window.__mx=0;setInterval(()=>{const c=[...document.querySelectorAll('audio')].filter(a=>!a.paused).length;if(c>__mx)__mx=c},50);"""
ST="(()=>{const p=[...document.querySelectorAll('audio')].filter(a=>!a.paused).map(a=>(a.currentSrc||'').split('/').pop()+'@'+a.currentTime.toFixed(1));return {hash:location.hash,playing:p}})()"
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--autoplay-policy=document-user-activation-required"])
    pg=await b.new_page(viewport={"width":1440,"height":810});errs=[];pg.on("pageerror",lambda e:errs.append(str(e)))
    await pg.goto("http://127.0.0.1:8813/index.html#1");await pg.evaluate(LOG);await pg.wait_for_timeout(3500)
    print("land 1 no gesture +3.5s",await pg.evaluate(ST))
    await pg.keyboard.press("Shift");await pg.wait_for_timeout(1000);print("first key",await pg.evaluate(ST))
    for i in range(1,30):
      await pg.keyboard.press("ArrowRight");await pg.wait_for_timeout(2700);a=await pg.evaluate(ST)
      await pg.wait_for_timeout(700);b2=await pg.evaluate(ST);print(f"slide {i+1}: +2.7s {a['playing']} | +3.4s {b2['hash']} {b2['playing']}")
    # rapid back through narrated slides
    for _ in range(12): await pg.keyboard.press("ArrowLeft");await pg.wait_for_timeout(300)
    await pg.wait_for_timeout(500);print("after rapid nav +0.5",await pg.evaluate(ST))
    await pg.wait_for_timeout(3000);print("after rapid nav +3.5",await pg.evaluate(ST))
    print("max simultaneous playing:",await pg.evaluate("__mx"),"errors",errs)
    await b.close()
asyncio.run(main())

import asyncio,time
from playwright.async_api import async_playwright
LOG="""window.__L=[];window.__t0=performance.now();document.querySelectorAll('.narr-a').forEach(a=>{['play','playing','pause'].forEach(ev=>a.addEventListener(ev,()=>__L.push([ev,Math.round(performance.now()-__t0),location.hash,+a.currentTime.toFixed(2)])))});"""
async def state(pg): return await pg.evaluate("(()=>{const a=document.querySelector('audio.narr-a[src*=slide-03]');return {paused:a.paused,t:+a.currentTime.toFixed(2),hash:location.hash}})()")
async def reveal(pg):
  r=await pg.evaluate("(()=>{const r=document.querySelector('.slide.on .narr').getBoundingClientRect();return [r.left,r.top,r.right,r.bottom]})()")
  await pg.mouse.move(r[0]-60,(r[1]+r[3])/2);await pg.wait_for_timeout(600)
async def main():
  async with async_playwright() as p:
    # A: default autoplay policy (sound blocked until a gesture)
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--autoplay-policy=document-user-activation-required"])
    pg=await b.new_page(viewport={"width":1440,"height":810});errs=[];pg.on("pageerror",lambda e:errs.append(str(e)))
    await pg.goto("http://127.0.0.1:8813/index.html#3");await pg.evaluate(LOG)
    await pg.wait_for_timeout(3600);print("A1 landed on 3, no gesture, +3.6s:",await state(pg),"pending:",await pg.evaluate("!!narrPending"))
    await pg.keyboard.press("Shift");await pg.wait_for_timeout(1200);print("A2 after first keypress:",await state(pg))
    await pg.keyboard.press("ArrowRight");await pg.wait_for_timeout(300);print("A3 after ArrowRight:",await state(pg))
    await pg.keyboard.press("ArrowLeft");await pg.wait_for_timeout(1500);print("A4 back on 3 at +1.5s (timer pending):",await state(pg))
    await pg.wait_for_timeout(2000);print("A5 back on 3 at +3.5s:",await state(pg))
    # rapid changes: 3 ->4 ->3 ->2 ->3 within <3s each, then wait
    for k in ["ArrowRight","ArrowLeft","ArrowLeft","ArrowRight","ArrowRight","ArrowLeft"]:
      await pg.keyboard.press(k);await pg.wait_for_timeout(400)
    await pg.wait_for_timeout(1000);print("A6 after rapid nav (on 3, 1.0s after last enter):",await state(pg))
    await pg.wait_for_timeout(2400);print("A7 +3.4s after last enter:",await state(pg))
    await pg.keyboard.press("m");await pg.wait_for_timeout(200)
    await pg.keyboard.press("ArrowRight");await pg.keyboard.press("ArrowLeft");await pg.wait_for_timeout(3500);print("A8 muted, re-entered 3 +3.5s (expect paused):",await state(pg))
    await reveal(pg);await pg.click(".slide.on .narr");await pg.wait_for_timeout(800);print("A9 muted, button click (expect playing):",await state(pg))
    await reveal(pg);await pg.click(".slide.on .narr");await pg.wait_for_timeout(300);print("A10 button click again (expect paused):",await state(pg))
    print("plays/pauses log:",await pg.evaluate("__L"))
    await pg.screenshot(path="../renders/v11.3/web-desktop-s3.png")
    # count simultaneous playing audio elements: only one exists; also confirm no other audio/video plays sound
    print("errors",errs);await b.close()
    # B: phone landscape, land on 2 then tap next to 3
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--autoplay-policy=document-user-activation-required"])
    ph=await b.new_page(viewport={"width":844,"height":390},is_mobile=True,has_touch=True)
    await ph.goto("http://127.0.0.1:8813/index.html#2");await ph.wait_for_timeout(1500)
    await ph.tap("#next");await ph.wait_for_timeout(2500);print("B1 tapped to 3, +2.5s:",await state(ph))
    await ph.wait_for_timeout(1000);print("B2 +3.5s:",await state(ph))
    await ph.screenshot(path="../renders/v11.3/web-phone-land-s3.png")
    await ph.tap("#next");await ph.wait_for_timeout(300);print("B3 tap next:",await state(ph))
    await b.close()
asyncio.run(main())

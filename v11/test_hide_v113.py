import asyncio,sys
from playwright.async_api import async_playwright
U="http://127.0.0.1:8813/index.html"
OUT="/workspace/slides/gene-film-deck-blOzYw/renders/v11.3/"
ST="""(()=>{const b=document.querySelector('.slide.on .narr');if(!b)return null;const r=b.getBoundingClientRect();const c=document.getElementById('count').getBoundingClientRect();
const a=b.nextElementSibling;return {op:getComputedStyle(b).opacity,pe:getComputedStyle(b).pointerEvents,compact:b.classList.contains('compact'),rect:[Math.round(r.left),Math.round(r.top),Math.round(r.right),Math.round(r.bottom)],count:[Math.round(c.left),Math.round(c.top),Math.round(c.right),Math.round(c.bottom)],paused:a.paused,t:+a.currentTime.toFixed(1)}})()"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--autoplay-policy=no-user-gesture-required"])
    pg=await b.new_page(viewport={"width":1440,"height":810});errs=[];pg.on("pageerror",lambda e:errs.append(str(e)))
    await pg.goto(U+"#10");await pg.mouse.move(100,100);await pg.wait_for_timeout(800);print("enter +0.8s",await pg.evaluate(ST))
    await pg.wait_for_timeout(3600);s=await pg.evaluate(ST);print("enter +4.4s (cursor far)",s)
    r=s['rect'];cx,cy=(r[0]+r[2])//2,(r[1]+r[3])//2
    await pg.mouse.move(cx-300,cy-250);await pg.wait_for_timeout(600);print("cursor ~390px away",await pg.evaluate(ST))
    await pg.mouse.move(r[0]-100,cy);await pg.wait_for_timeout(600);print("cursor 100px left of pill",await pg.evaluate(ST))
    await pg.wait_for_timeout(3500);print("still within 100px +3.5s",await pg.evaluate(ST))
    await pg.screenshot(path=OUT+"web-desktop-s10-revealed.png")
    await pg.mouse.move(cx,cy);await pg.wait_for_timeout(3500);print("hovering +3.5s",await pg.evaluate(ST))
    await pg.mouse.move(200,150);await pg.wait_for_timeout(3200);print("moved away +3.2s",await pg.evaluate(ST))
    await pg.screenshot(path=OUT+"web-desktop-s10-hidden.png")
    # keyboard focus
    await pg.evaluate("document.querySelector('.slide.on .narr').focus({focusVisible:true})");await pg.keyboard.press("Shift");await pg.wait_for_timeout(3500)
    print("keyboard-focused +3.5s",await pg.evaluate(ST))
    await pg.evaluate("document.activeElement.blur()");await pg.wait_for_timeout(3000);print("blurred +3s",await pg.evaluate(ST))
    for n in [1,3,19,25,26]:
      await pg.goto(U+f"#{n}");await pg.wait_for_timeout(600);await pg.screenshot(path=OUT+f"web-desktop-s{n:02d}.png")
      print("slide",n,await pg.evaluate(ST))
    for w,h in [(1280,720),(1024,576)]:
      await pg.set_viewport_size({"width":w,"height":h});await pg.goto(U+"#19");await pg.wait_for_timeout(600);print(w,"x",h,await pg.evaluate(ST))
      await pg.screenshot(path=OUT+f"web-{w}-s19.png")
    print("errors",errs);await b.close()
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    ph=await b.new_page(viewport={"width":844,"height":390},is_mobile=True,has_touch=True)
    await ph.goto(U+"#25");await ph.wait_for_timeout(600);print("phone enter",await ph.evaluate(ST))
    await ph.screenshot(path=OUT+"web-phone-s25-shown.png")
    await ph.wait_for_timeout(3600);print("phone +4.2s",await ph.evaluate(ST))
    s=await ph.evaluate(ST);r=s['rect']
    await ph.touchscreen.tap(r[0]-40,(r[1]+r[3])//2);await ph.wait_for_timeout(500);print("phone tap 40px left of hidden pill: slide",await ph.evaluate("location.hash"),await ph.evaluate(ST))
    await ph.wait_for_timeout(4000);print("phone +4.5s after tap",await ph.evaluate(ST))
    await ph.touchscreen.tap(420,150);await ph.wait_for_timeout(500);print("phone tap mid-slide: slide",await ph.evaluate("location.hash"),await ph.evaluate(ST))
    await b.close()
asyncio.run(main())

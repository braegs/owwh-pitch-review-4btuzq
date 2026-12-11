import asyncio
from playwright.async_api import async_playwright
INIT="""(()=>{let u=false;['keydown','mousedown','touchstart','pointerdown'].forEach(ev=>addEventListener(ev,()=>{u=true},true));
const op=HTMLMediaElement.prototype.play;HTMLMediaElement.prototype.play=function(){if(!u&&!this.muted)return Promise.reject(new DOMException('blocked','NotAllowedError'));return op.call(this)}})();"""
async def st(pg): return await pg.evaluate("(()=>{const a=document.querySelector('audio.narr-a[src*=slide-03]');return {paused:a.paused,t:+a.currentTime.toFixed(2),hash:location.hash,pending:!!narrPending}})()")
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    pg=await b.new_page(viewport={"width":1440,"height":810});await pg.add_init_script(INIT)
    await pg.goto("http://127.0.0.1:8813/index.html#3");await pg.wait_for_timeout(3600)
    print("C1 blocked autoplay, +3.6s:",await st(pg))
    await pg.keyboard.press("Shift");await pg.wait_for_timeout(1000);print("C2 first keypress:",await st(pg))
    await pg.goto("about:blank");await pg.goto("http://127.0.0.1:8813/index.html#3");await pg.wait_for_timeout(3500)
    await pg.mouse.click(700,300);await pg.wait_for_timeout(500);print("C3 first click on slide (expect stays on 3, playing):",await st(pg))
    await b.close()
asyncio.run(main())

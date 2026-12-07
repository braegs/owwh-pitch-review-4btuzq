import asyncio,json
from playwright.async_api import async_playwright
cfg=json.load(open('/workspace/slides/gene-film-deck-blOzYw/v11/narration.json'))
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    pg=await b.new_page(viewport={"width":1280,"height":720})
    for n in cfg:
      await pg.goto(f"http://127.0.0.1:8811/index.html#{n}");await pg.wait_for_timeout(900)
      await pg.screenshot(path=f"/tmp/shots/s{int(n):02d}.png")
    await b.close()
asyncio.run(main())

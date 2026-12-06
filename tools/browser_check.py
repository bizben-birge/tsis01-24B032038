import sys, json, asyncio
from playwright.async_api import async_playwright
BASE = sys.argv[1]  # e.g. http://localhost:8765/
OUT = sys.argv[2] if len(sys.argv) > 2 else None
PAGES = ["index.html","education.html","activities.html","contact.html","404.html"]
async def main():
    res=[]
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        for vw in [(375,812),(1280,800)]:
            ctx = await b.new_context(viewport={"width":vw[0],"height":vw[1]})
            pg = await ctx.new_page()
            errs=[]; pg.on("console", lambda m: errs.append(m.text) if m.type=="error" else None)
            bad=[]; pg.on("response", lambda r: bad.append(f"{r.status} {r.url}") if r.status>=400 else None)
            for name in PAGES:
                await pg.goto(BASE+name, wait_until="load")
                sw = await pg.evaluate("document.documentElement.scrollWidth")
                r = {"vw":vw[0],"page":name,"scrollWidth":sw,"hscroll": sw>vw[0]}
                for code in ["kk","ru","en"]:
                    btn = pg.locator(f'[data-testid="lang-{code}"]')
                    if await btn.count()==0: r[code]="no button"; continue
                    await btn.first.click()
                    r[code] = await pg.evaluate("document.documentElement.lang")
                    await pg.wait_for_timeout(700)  # let the fade-in finish before screenshots
                    if OUT and vw[0]==375 and name=="index.html":
                        await pg.screenshot(path=f"{OUT}/m_{code}.png", full_page=True)
                    if OUT and vw[0]==1280:
                        await pg.screenshot(path=f"{OUT}/d_{name[:-5]}_{code}.png", full_page=True)
                    sw = await pg.evaluate("document.documentElement.scrollWidth"); r["hscroll"] = r["hscroll"] or sw>vw[0]
                if vw[0]==375 and name!="404.html":
                    m = pg.locator('[data-testid="menu"]')
                    if await m.count():
                        vis_before = await pg.locator("#site-nav a").first.is_visible()
                        await m.click(); vis_after = await pg.locator("#site-nav a").first.is_visible()
                        r["menu"] = f"{vis_before}->{vis_after} expanded={await m.get_attribute('aria-expanded')}"
                        if OUT and name=="index.html": await pg.screenshot(path=f"{OUT}/m_menu_open.png")
                        await m.click()
                res.append(r)
            # persistence
            await pg.goto(BASE+"index.html"); await pg.locator('[data-testid="lang-ru"]').click()
            await pg.goto(BASE+"contact.html"); res.append({"vw":vw[0],"persist_ru_on_contact": await pg.evaluate("document.documentElement.lang")})
            # form errors
            await pg.locator('[data-testid="lang-kk"]').click()
            await pg.locator('#contact-form [type=submit]').click()
            res.append({"vw":vw[0],"form_errors_kk":[await pg.locator('#error-name').inner_text(), await pg.locator('#error-message').inner_text()]})
            res.append({"vw":vw[0],"console_errors":errs,"bad_responses":bad})
            await ctx.close()
        await b.close()
    for r in res: print(json.dumps(r, ensure_ascii=False))
asyncio.run(main())

# 21 Dec: Jump Right In in app mode (?app=ios) from the dev build: title, sticker tap, setup, Play, the chase card,
# Bat, then one ball with the rig's timed loft. Real clicks on the game's own buttons; only the swing timing is automated.
# Tries fresh pages until the ball goes for a boundary (unseeded: each try is just a new random chase).
import asyncio, sys, json, os
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import record as R
from playwright.async_api import async_playwright
INIT = "try{localStorage.setItem('pcc.jri.name','Sam Kettle');localStorage.setItem('willow.consent','denied');sessionStorage.setItem('pcc.app','ios')}catch(e){}"
async def shot(pg, path): await pg.screenshot(path=path)
async def one(p, k, probe=False):
    b = await p.chromium.launch(); pg = await b.new_page(**R.PHONE); errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)[:200]))
    async def route(r):
        u = r.request.url
        if u.startswith("http://pcc.local/"):
            n = u.split("pcc.local/")[1].split("?")[0] or "index.html"; f = os.path.join(R.PUB, n)
            await (r.fulfill(path=f) if os.path.isfile(f) else r.fulfill(status=404, body=""))
        else: await r.abort()
    await pg.route("**/*", route); await pg.add_init_script("try{localStorage.setItem('pcc.consent','no')}catch(e){}" + INIT)
    import datetime
    await pg.clock.install(time=datetime.datetime(2026, 12, 21, 10, 0)); await pg.goto("http://pcc.local/?app=ios")
    await pg.wait_for_timeout(3000); await pg.clock.pause_at(datetime.datetime(2026, 12, 21, 10, 1)); await R.adv(pg, 1500)
    if probe: await shot(pg, "/tmp/jri_probe.png"); await b.close(); return errs
    name = "jri-app-%d" % k; rec = R.Rec(pg, name)
    await rec.run(1.3, ["title"])
    await pg.evaluate("()=>{const e=[...document.querySelectorAll('[data-act],button')].find(x=>/jump right in/i.test(x.textContent)&&x.offsetParent);e&&e.click()}"); await rec.run(1.5, ["setup"])
    await pg.evaluate("()=>{const e=document.querySelector('[data-act=\"m:jrgo\"]');e&&e.click()}"); await rec.run(2.2, ["card"])
    await pg.evaluate("()=>{const e=document.querySelector('[data-act=\"m:jrbat\"]');e&&e.click()}")
    await pg.evaluate(R.HOOK, 0.14)
    tapped = False; msg = None; post = 0
    for i in range(500):
        s = await pg.evaluate(R.STATE)
        if s[0] == "wait" and not tapped and i > 3: await pg.evaluate(R.TAP); tapped = True
        if s[0] == "guard" and i > 5 and not msg: await pg.evaluate("()=>{recal();startDelivery()}")
        await rec.frame(["bat"] + list(s))
        if s[1] and not msg: msg = s[1]
        if msg: post += 1
        if post > 80: break
    rec.done(); await b.close(); print(k, msg, errs[:2], flush=True); return msg
async def main():
    async with async_playwright() as p:
        if sys.argv[1:2] == ["probe"]: print(await one(p, 0, True)); return
        for k in range(int(sys.argv[1]), int(sys.argv[2])):
            m = await one(p, k)
            if m and any(w in m.upper() for w in ("FOUR", "SIX")): print("GOT", k, m); return
asyncio.run(main())

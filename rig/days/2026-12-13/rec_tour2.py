# 13 Dec v3 (Michael: show Tour mode off, no standings). Title button -> pick NZ -> hub -> store -> a mission ball.
import asyncio, sys, json
sys.path.insert(0, ".")
from playwright.async_api import async_playwright
from pcc_rig.record import boot, adv, Rec, HOOK, TAP, to_guard, record_ball, STATE
INIT = "try{localStorage.setItem('pcc.tours','on');localStorage.setItem('pcc.tourday','1')}catch(e){}"
CLICK = "(v)=>{const b=[...document.querySelectorAll('[data-act=\"m:trjoin\"]')].find(x=>x.dataset.v===v);b&&b.click();return !!b}"
async def main():
    async with async_playwright() as p:
        b, pg, errs = await boot(p, init_js=INIT); await adv(pg, 1500)
        R = Rec(pg, "tour-title"); await R.run(1.3)
        print("btn", await pg.evaluate("()=>{const b=document.getElementById('pccTour');if(b){b.click();return true}return false}"))
        await R.run(1.6); await pg.evaluate(CLICK, "NZ"); await R.run(0.6); await pg.evaluate(CLICK, "NZ"); await R.run(2.2); R.done()
        await pg.evaluate("MACT.trstore()"); await adv(pg, 300)
        R = Rec(pg, "tour-store"); await R.run(2.6); R.done()
        await pg.evaluate("MACT.tour()"); await adv(pg, 300)
        await pg.evaluate("MACT.trplay(1)"); await adv(pg, 1500)
        await pg.evaluate(HOOK, 0.12)
        for i, lead in enumerate([0.12, 0.13, 0.12, 0.14]):
            ok = await to_guard(pg)
            await pg.evaluate("(a)=>{window.__kind='loft';window.__lead=a}", lead)
            r = await record_ball(pg, f"tour-ball{i+1}", after_result=70)
            print(i + 1, r, flush=True)
            if r and (r[4] or 0) > 0: break
        print(errs[:3]); await b.close()
asyncio.run(main())

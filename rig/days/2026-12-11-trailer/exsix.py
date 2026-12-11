from common import *
import time
async def live(pg, kind, lead, rec=None):
    await to_guard(pg)
    await pg.evaluate("(a)=>{window.__kind=a[0];window.__lead=a[1]}", [kind, lead])
    if rec: return await record_ball(pg, rec, after_result=80)
    await adv(pg, 300); await pg.evaluate("()=>{if(game.phase==='guard'){recal();startDelivery()}}")
    for k in range(120):
        await pg.clock.run_for(100); s = await pg.evaluate(STATE)
        if s[0] == "wait": await pg.evaluate("()=>{const c=document.querySelector('canvas');c&&c.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))}")
        if s[1]: return s
async def play(p, base, my, opp, kind, lead, rec=None):
    b, pg, errs = await boot(p, init_js=seeds.init_js({"base": base, "br": {}})); await adv(pg, 800)
    await pg.evaluate(SETUP_EX, {"fmt": "T20", "my": my, "opp": opp, "first": "a"}); await adv(pg, 200)
    await pg.evaluate("MACT.exgo()"); await adv(pg, 1500)
    await pg.evaluate("(f)=>__fast(f)", rec is None)
    m = await live(pg, kind, lead, rec); await b.close(); return m
async def main():
    my, opp, a0, n, lead = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5])
    want = sys.argv[6] if len(sys.argv) > 6 else 'SIX'
    async with async_playwright() as p:
        if len(sys.argv) > 7:
            print(await play(p, a0, my, opp, 'loft', lead, sys.argv[7])); return
        for base in range(a0, a0+n):
            m = await play(p, base, my, opp, 'loft', lead); print(base, m and m[1:3], flush=True)
            if m and m[1] and want in m[1]: print('FOUND', base, flush=True); break
if __name__=="__main__": asyncio.run(main())

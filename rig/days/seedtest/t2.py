# same seed: fast undrawn mode vs drawn mode, 10 sim overs + 4 live balls; compare and time.
import asyncio, sys, time, json
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig.record import async_playwright, boot, adv, to_guard, STATE, SETUP_EX
from pcc_rig import seeds
BATS = "()=>{const g=game;return [g.runs,g.wkts,g.balls,(g.bats||[]).map(b=>b&&[b.name,b.runs,b.balls])]}"
async def run(p, prog, fast):
    t0 = time.time()
    b, pg, errs = await boot(p, init_js=seeds.init_js(prog)); await adv(pg, 800)
    await pg.evaluate(SETUP_EX, {"fmt": "TEST", "my": "AUS", "opp": "NZ"}); await adv(pg, 200)
    await pg.evaluate("MACT.exgo()"); await adv(pg, 1500)
    h = await pg.evaluate("()=>(document.querySelector('#screen.on h1')||{}).textContent||''")
    if "bowl" in h.lower(): await b.close(); return {"toss": h}
    await pg.evaluate("(f)=>{__fast(f);window.__kind='loft';window.__lead=0.12}", fast)
    for ov in range(10):
        await to_guard(pg); await pg.evaluate("()=>MACT.exsim('1')")
        for k in range(100):
            await pg.clock.run_for(300)
            ph = await pg.evaluate("()=>[game.phase,(document.querySelector('#screen.on h1')||{}).textContent||'']")
            if (ph[0] in ("guard", "wait") and not ph[1]) or (ph[1] and k > 1): break
    out = {"after_sim": await pg.evaluate(BATS), "t_sim": round(time.time() - t0, 1)}
    res = []; t1 = time.time()
    for i in range(4):
        await to_guard(pg); await adv(pg, 300)
        await pg.evaluate("()=>{if(game.phase==='guard'){recal();startDelivery()}}")
        for k in range(80):
            await pg.clock.run_for(100 if fast else 250); s = await pg.evaluate(STATE)
            if s[1]: break
        res.append(s[1:] + [await pg.evaluate("()=>window.__swungAt")])
    out["live"] = res; out["t_live"] = round(time.time() - t1, 1)
    await b.close(); return out
async def main():
    async with async_playwright() as p:
        for fast in (True, False):
            print("fast" if fast else "drawn", json.dumps(await run(p, {"base": 7}, fast))[:700], flush=True)
asyncio.run(main())

import asyncio, sys, time, json
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig.record import async_playwright, boot, adv, to_guard, HOOK, STATE, SETUP_EX
from pcc_rig import seeds
BATS = "()=>{const g=game;return [g.runs,g.wkts,g.balls,(g.bats||[]).map(b=>b&&[b.name,b.runs,b.balls])]}"
async def run(p, prog):
    t0 = time.time()
    b, pg, errs = await boot(p, init_js=seeds.init_js(prog)); await adv(pg, 800)
    await pg.evaluate(SETUP_EX, {"fmt": "TEST", "my": "AUS", "opp": "NZ"}); await adv(pg, 200)
    await pg.evaluate("MACT.exgo()"); await adv(pg, 1500)
    h = await pg.evaluate("()=>(document.querySelector('#screen.on h1')||{}).textContent||''")
    out = {"toss": h, "wrapped": await pg.evaluate("()=>[startDelivery.__seeded,rollSim.__seeded,typeof bowlDeliver==='function'&&bowlDeliver.__seeded]")}
    if "bowl" in h.lower(): await b.close(); return out, time.time() - t0
    await pg.evaluate(HOOK, 0.12); await pg.evaluate("()=>{window.__kind='loft'}")
    for ov in range(10):
        await to_guard(pg); await pg.evaluate("()=>MACT.exsim('1')")
        for k in range(100):
            await pg.clock.run_for(500)
            ph = await pg.evaluate("()=>[game.phase,(document.querySelector('#screen.on h1')||{}).textContent||'']")
            if (ph[0] in ("guard", "wait") and not ph[1]) or (ph[1] and k > 1): break
    out["after_sim"] = await pg.evaluate(BATS); out["t_sim"] = round(time.time() - t0, 1)
    res = []
    for i in range(3):
        await to_guard(pg); await adv(pg, 300)
        await pg.evaluate("()=>{if(game.phase==='guard'){recal();startDelivery()}}")
        for k in range(40):
            await pg.clock.run_for(250); s = await pg.evaluate(STATE)
            if s[1]: break
        res.append(s)
    out["live"] = res; out["rng_ball"] = await pg.evaluate("()=>__rng.ball")
    await b.close(); return out, round(time.time() - t0, 1)
async def main():
    async with async_playwright() as p:
        for prog in [{"base": int(sys.argv[1])}, {"base": int(sys.argv[1])}]:
            print(json.dumps(await run(p, prog))[:900], flush=True)
asyncio.run(main())

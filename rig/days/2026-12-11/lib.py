# 11 Dec: generic seeded replay. plan = list of (kind, lead) per live ball; lead None = leave (no swing).
import asyncio, sys, time, json
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig.record import async_playwright, boot, adv, to_guard, record_ball, STATE, SETUP_EX
from pcc_rig import seeds
BATS = "()=>{const g=game;return {si:g.si,runs:g.runs,wkts:g.wkts,balls:g.balls,rb:__rng.ball,bats:(g.bats||[]).map(b=>b&&[b.name,b.runs,b.balls,b.out])}}"
async def sim_over(pg):
    await pg.evaluate("()=>MACT.exsim('1')")
    for k in range(200):
        await pg.clock.run_for(200)
        ph = await pg.evaluate("()=>[game.phase,(document.querySelector('#screen.on h1')||{}).textContent||'']")
        if (ph[0] in ("guard", "wait") and not ph[1]) or (ph[1] and k > 1): break
async def live(pg, kind, lead, rec=None):
    await to_guard(pg)
    await pg.evaluate("(a)=>{window.__kind=a[0];window.__lead=a[1]}", [kind, lead])
    if rec: return await record_ball(pg, rec, after_result=75)
    await adv(pg, 300); await pg.evaluate("()=>{if(game.phase==='guard'){recal();startDelivery()}}")
    for k in range(120):
        await pg.clock.run_for(100); s = await pg.evaluate(STATE)
        if s[0] == "wait": await pg.evaluate("()=>{const c=document.querySelector('canvas');c&&c.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))}")
        if s[1]: return s
async def play(p, prog, plan, fmt="T20", until=None, fast=True, rec=None, maxov=60):
    """until(st) -> True when the sim should stop and live play start (None = start at once)."""
    b, pg, errs = await boot(p, init_js=seeds.init_js(prog)); await adv(pg, 800)
    await pg.evaluate(SETUP_EX, {"fmt": fmt, "my": "AUS", "opp": "NZ", "first": "a"}); await adv(pg, 200)
    await pg.evaluate("MACT.exgo()"); await adv(pg, 1500)
    h = await pg.evaluate("()=>(document.querySelector('#screen.on h1')||{}).textContent||''")
    if "bowl" in h.lower(): await b.close(); return None, []
    await pg.evaluate("(f)=>__fast(f)", True if until else fast)
    st = None
    if until:
        ok = False
        for ov in range(maxov):
            await to_guard(pg); st = await pg.evaluate(BATS)
            if until(st): ok = True; break
            await sim_over(pg)
        if not ok: await b.close(); return None, []
    else:
        await to_guard(pg); st = await pg.evaluate(BATS)
    await pg.evaluate("(f)=>__fast(f)", fast)
    out = []
    for i, (kind, lead) in enumerate(plan):
        s0 = await pg.evaluate(BATS)
        m = await live(pg, kind, lead, rec[i] if rec else None)
        s1 = await pg.evaluate(BATS); out.append((s0, m, s1))
    await b.close(); return st, out

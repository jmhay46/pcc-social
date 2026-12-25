# 11 Dec: "POV: You're Jack Clayton" (Michael's structure: cap, shot montage, nineties blocks, hundred).
# Exhibition Test AUS v NZ, AUS bat; the No.3 is renamed to the spoof "Jack Clayson" in the game's Editor.
# A run is a list of acts, each with a branch (seeds.py), replayed exactly from boot:
#   ["sim", target, br]      the game's "Sim over" until Clayson has >= target (br varies every sim ball)
#   ["jc", kind, lead, br]   partner balls are played live as leaves (branch 0) until Clayson is on strike,
#                            then one live ball to him (lead None = no swing). br is set for his ball only.
import asyncio, sys, json, time
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig.record import async_playwright, boot, adv, to_guard, record_ball, STATE, SETUP_EX, RENAME
from pcc_rig import seeds
NAME = "Jack Clayson"
BATS = "()=>{const g=game;return {si:g.si,runs:g.runs,wkts:g.wkts,balls:g.balls,rb:__rng.ball,ended:!!g.ended,bats:(g.bats||[]).map(b=>b&&[b.name,b.runs,b.balls,b.out])}}"
SETBR = "(a)=>{const P=__rng.prog;for(let k=a[0];k<a[1];k++){if(a[2])P.br[k]=a[2];else delete P.br[k]}}"
TSPEED = 8
DEBUG = False
OUT = ("BOWLED!", "LBW!", "CAUGHT!", "STUMPED!", "RUN OUT!")

def jc(st):
    x = [b for b in st["bats"] if b and b[0] == NAME]
    return x[0] if x else None

def on_strike(st):
    b = st["bats"][st["si"]] if st["si"] is not None and st["si"] < len(st["bats"]) else None
    return b and b[0] == NAME

async def sim_over(pg):
    await pg.evaluate("()=>MACT.exsim('1')")
    for k in range(200):
        await pg.clock.run_for(200)
        ph = await pg.evaluate("()=>[game.phase,(document.querySelector('#screen.on h1')||{}).textContent||'']")
        if (ph[0] in ("guard", "wait") and not ph[1]) or (ph[1] and k > 1): break

async def live(pg, kind, lead, rec=None):
    await to_guard(pg)
    await pg.evaluate("(a)=>{window.__kind=a[0];window.__lead=a[1]}", [kind, lead])
    if rec:
        await pg.evaluate("()=>__fast(false)")
        try: return await record_ball(pg, rec if isinstance(rec, str) else rec[0], max_frames=600, after_result=90 if isinstance(rec, str) else rec[1])
        finally: await pg.evaluate("()=>{__fast(true);window.__tSpeed=%d}" % TSPEED)
    await adv(pg, 300); await pg.evaluate("()=>{if(game.phase==='guard'){recal();startDelivery()}}")
    for k in range(160):
        await pg.clock.run_for(100); s = await pg.evaluate(STATE)
        if s[0] == "wait": await pg.evaluate("()=>{const c=document.querySelector('canvas');c&&c.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))}")
        if s[1]: return s

async def run(p, base, acts, fast=True, rec=None, verbose=False, burn=0):
    """Replay acts from boot. Returns (log, final state) or (None, why). rec: {act index: clip name}."""
    b, pg, errs = await boot(p, init_js=seeds.init_js({"base": base, "br": {}})); await adv(pg, 800)
    try:
        await pg.evaluate(RENAME, {"team": "AUS", "slot": "2", "name": NAME}); await adv(pg, 300)
        await pg.evaluate("()=>{try{hide()}catch(e){}}")
        await pg.evaluate(SETUP_EX, {"fmt": "TEST", "my": "AUS", "opp": "NZ", "first": "a"}); await adv(pg, 200)
        await pg.evaluate("(n)=>{for(let i=0;i<n;i++)Math.random()}", burn)
        await pg.evaluate("MACT.exgo()"); await adv(pg, 1500)
        h = await pg.evaluate("()=>(document.querySelector('#screen.on h1')||{}).textContent||''")
        if "bowl" in h.lower(): return None, "bowl first"
        await pg.evaluate("(f)=>__fast(f)", fast)
        log = []
        if TSPEED and fast: await pg.evaluate("(n)=>{window.__tSpeed=n}", TSPEED)
        for i, a in enumerate(acts):
            rb_pre = await pg.evaluate("()=>__rng.ball")
            await to_guard(pg); st = await pg.evaluate(BATS)
            if a[0] == "sim":
                rb = st["rb"]; await pg.evaluate(SETBR, [rb + 1, rb + 600, a[2]])
                for ov in range(80):
                    j = jc(st)
                    if j and (j[3] or j[1] >= a[1]): break
                    if st["ended"]: break
                    await sim_over(pg); await to_guard(pg); st = await pg.evaluate(BATS)
                await pg.evaluate(SETBR, [st["rb"] + 1, rb + 600, 0])
                log.append(["sim", jc(st), st["runs"], st["wkts"], st["balls"]])
                if verbose: print(" sim ->", jc(st), st["runs"], st["wkts"], flush=True)
                j = jc(st)
                if not j or j[3]: return None, ("jc out in sim", log)
            else:
                await pg.evaluate(SETBR, [rb_pre + 1, rb_pre + 60, a[3]])
                nleave = a[4] if len(a) > 4 else 0
                guard = 0
                while not on_strike(st) or nleave > 0:
                    if on_strike(st):
                        m = await live(pg, "drive", None); st = await pg.evaluate(BATS); nleave -= 1
                        log.append(["jcleave", m and m[1], st["runs"], st["wkts"]])
                        if not jc(st) or jc(st)[3]: return None, ("jc out leaving", log)
                        await to_guard(pg); st = await pg.evaluate(BATS); continue
                    m = await live(pg, "drive", None); st = await pg.evaluate(BATS); guard += 1
                    log.append(["partner", m and m[1], st["runs"], st["wkts"]])
                    if guard > 14 or st["ended"]: return None, ("no strike", log)
                    await to_guard(pg); st = await pg.evaluate(BATS)
                j0 = jc(st)
                await pg.evaluate(SETBR, [st["rb"] + 2, rb_pre + 60, 0])   # branch covers up to his delivery only (as the fast search did)
                m = await live(pg, a[1], a[2], rec.get(i) if rec else None)
                st = await pg.evaluate(BATS); j1 = jc(st) or [NAME, -1, 0, True]
                if DEBUG: print("DBG", st["rb"], await pg.evaluate("()=>JSON.stringify(__rng.log.slice(-4))"), flush=True)
                await pg.evaluate(SETBR, [st["rb"] + 1, rb_pre + 60, 0])
                log.append(["jc", j0[1], m and m[1], m and m[2], j1[1], j1[3], st["runs"], st["wkts"]])
                if verbose: print(" jc", log[-1], flush=True)
        await to_guard(pg)
        if DEBUG: print("END", json.dumps(await pg.evaluate("()=>__rng.log.slice(-8)")), json.dumps(await pg.evaluate("()=>{const g=game;return [g.runs,g.balls,g.si,(g.bats||[]).map(b=>b&&[b.name,b.runs,b.balls]),g.bowler&&g.bowler.name||null,JSON.stringify(g.field||'').length]}")), flush=True)
        st = await pg.evaluate(BATS); br = await pg.evaluate("()=>__rng.prog.br")
        return log, {"st": st, "br": br, "errs": errs[:3]}
    finally:
        await b.close()

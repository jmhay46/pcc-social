# Last-over chase: opp bats first (simmed), we chase, sim 19 overs, play the last over live.
from common import *
import time
ST = "()=>{const g=game||{balls:999,h:'over'};return {runs:g.runs,wkts:g.wkts,balls:g.balls,target:g.target,rb:__rng.ball,phase:g.phase,h:(document.querySelector('#screen.on h1')||{}).textContent||''}}"
async def live(pg, kind, lead, rec=None, after=80):
    await to_guard(pg)
    await pg.evaluate("(a)=>{window.__kind=a[0];window.__lead=a[1]}", [kind, lead])
    if rec: return await record_ball(pg, rec, after_result=after)
    await adv(pg, 300); await pg.evaluate("()=>{if(game.phase==='guard'){recal();startDelivery()}}")
    for k in range(120):
        await pg.clock.run_for(100); s = await pg.evaluate(STATE)
        if s[0] == "wait": await pg.evaluate("()=>{const c=document.querySelector('canvas');c&&c.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))}")
        if s[1]: return s
async def setup(p, prog, my="WI", opp="ENG"):
    b, pg, errs = await boot(p, init_js=seeds.init_js(prog)); await adv(pg, 800)
    await pg.evaluate(SETUP_EX, {"fmt": "T20", "my": my, "opp": opp, "first": "b"}); await adv(pg, 200)
    await pg.evaluate("MACT.exgo()"); await adv(pg, 1500); await pg.evaluate("__fast(true)")
    for i in range(300):   # bowl innings: sim it all
        s = await pg.evaluate("()=>[typeof bowlState!=='undefined'&&bowlState&&bowlState.phase,(document.querySelector('#screen.on h1')||{}).textContent||'',game&&game.phase,game&&game.target]")
        if s[2] in ("guard", "wait") and not s[1] and s[3]: break
        if s[1]: await clickmain(pg)
        elif s[0]: await pg.evaluate("MACT.exsim('inn')")
        await adv(pg, 200)
    await pg.evaluate("MACT.exsim('19')")
    for i in range(400):
        await pg.clock.run_for(200); st = await pg.evaluate(ST)
        if st["balls"] >= 114 or st["h"]: break
    return b, pg, st
def policy(R, left):
    if left == 1: return ("loft", 0.12)
    x = R - 6
    if x <= 0: return ("drive", 0.30) if left == 2 else ("drive", None)
    if x >= 4: return ("loft", 0.12)
    return ("drive", 0.17)
async def run(p, prog, rec=None, verbose=True):
    """rec = {ball_no(1..6): clip}. Returns (need19, [(need_before, action, result)], won)"""
    b, pg, st = await setup(p, prog)
    if st["balls"] != 114 or st["h"]: await b.close(); return st, [], False
    N0 = st["target"] - st["runs"]; out = []
    if not (5 <= N0 <= 20): await b.close(); return N0, [], False
    for k in range(1, 7):
        s = await pg.evaluate(ST)
        if s["h"] or s["balls"] != 113 + k: break     # wide/no-ball or innings over: give up this line
        R = s["target"] - s["runs"]; act = policy(R, 7 - k)
        if k == 6 and R not in (5, 6): break
        r = rec and rec.get(k)
        await pg.evaluate("(f)=>__fast(f)", not r)
        m = await live(pg, act[0], act[1], r, after=150 if k == 6 else 60)
        out.append((R, act, m and m[1:3], (await pg.evaluate(ST))["rb"]))
        if r and k == max(rec): break
    won = len(out) == 6 and out[-1][2] and "SIX" in (out[-1][2][0] or "")
    await b.close(); return N0, out, won
async def main():
    a0, n = int(sys.argv[1]), int(sys.argv[2]); t0 = time.time()
    async with async_playwright() as p:
        for base in range(a0, a0 + n):
            try: N0, out, won = await run(p, {"base": base, "br": {}})
            except Exception as e: print(base, 'err', str(e)[:60], flush=True); continue
            print(base, N0, [(o[0], o[1][0], o[2], o[3]) for o in out], round(time.time() - t0), flush=True)
            if len(out) >= 5 and out[4][0] in (5, 6) and out[4][2] and out[4][2][0] in ("BEATEN", "NO RUN"):
                print("PREFIX", base, flush=True)
                if won: print("WON", base, flush=True)
if __name__ == "__main__": asyncio.run(main())

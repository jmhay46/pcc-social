# Seed search for Script 1 ("fifty, then out next ball"). Fast, undrawn replays; then one drawn recording.
import asyncio, sys, time, json
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig.record import async_playwright, boot, adv, to_guard, record_ball, STATE, SETUP_EX
from pcc_rig import seeds
BATS = "()=>{const g=game;return {log:__rng.log.slice(-3),si:g.si,runs:g.runs,wkts:g.wkts,balls:g.balls,rb:__rng.ball,bats:(g.bats||[]).map(b=>b&&[b.name,b.runs,b.balls,b.out])}}"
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
    for k in range(80):
        await pg.clock.run_for(100); s = await pg.evaluate(STATE)
        if s[1]: return s
async def play(p, prog, upto, fast=True, rec=None):
    """Replay: sim overs until a not-out batter is 44-49 and on strike, then live balls (plan list of (kind, lead)).
    Returns (setup info, list of (before, msg, after))."""
    b, pg, errs = await boot(p, init_js=seeds.init_js(prog)); await adv(pg, 800)
    await pg.evaluate(SETUP_EX, {"fmt": "TEST", "my": "AUS", "opp": "NZ"}); await adv(pg, 200)
    await pg.evaluate("MACT.exgo()"); await adv(pg, 1500)
    h = await pg.evaluate("()=>(document.querySelector('#screen.on h1')||{}).textContent||''")
    if "bowl" in h.lower(): await b.close(); return None, []
    await pg.evaluate("(f)=>__fast(f)", fast)
    tgt = None
    for ov in range(60):
        await to_guard(pg); st = await pg.evaluate(BATS)
        on = st["bats"][st["si"]]
        if on and not on[3] and 44 <= on[1] < 50: tgt = (on[0], st); break
        if st["wkts"] >= 7: break
        await sim_over(pg)
    out = []
    if tgt:
        for i, (kind, lead) in enumerate(upto):
            st = await pg.evaluate(BATS)
            m = await live(pg, kind, lead, rec[i] if rec else None)
            st2 = await pg.evaluate(BATS); out.append((st, m, st2))
    await b.close(); return tgt, out
def runs_of(st, name):
    x = [b for b in st["bats"] if b and b[0] == name]; return x[0] if x else None
async def main():
    t0 = time.time()
    async with async_playwright() as p:
        for base in range(int(sys.argv[1]), int(sys.argv[1]) + 40):
            prog = {"base": base, "br": {}}
            tgt, _ = await play(p, prog, [])
            if not tgt: print("base", base, "no target", round(time.time()-t0), flush=True); continue
            name, st = tgt; k = st["rb"]
            print("base", base, "target", name, runs_of(st, name), "ball#", k, "balls", st["balls"], round(time.time()-t0), flush=True)
            # ball k: lofts until one takes him past 50 with a boundary, mid-over
            found = None
            for br in range(25):
                prog["br"] = {k: br, k + 1: br}
                _, out = await play(p, prog, [("loft", 0.12)])
                if not out: continue
                s0, m, s1 = out[0]; r1 = runs_of(s1, name)
                print("  k br", br, m and m[1:3], r1, s1["balls"], round(time.time()-t0), flush=True)
                if r1 and not r1[3] and r1[1] >= 50 and r1[1] - runs_of(s0, name)[1] >= 4 and s1["balls"] % 6 != 0: found = br; break
            if found is None: continue
            _, out = await play(p, prog, [("loft", 0.12), ("drive", 0.30)])
            k2 = out[1][0]["rb"] + 1; print("  next ball reseeds at", k2, out[1][0]["log"], flush=True)
            for br2 in range(40):
                prog["br"] = {k: found, k + 1: found, k2: br2, k2 + 1: br2}
                _, out = await play(p, prog, [("loft", 0.12), ("drive", 0.30)])
                if len(out) < 2: continue
                s0, m, s1 = out[1]
                print("  k+1 br", br2, m and m[1:3], round(time.time()-t0), flush=True)
                if m and m[1] in ("BOWLED!", "CAUGHT!", "LBW!", "STUMPED!", "RUN OUT!"):
                    print("FOUND", seeds.code(prog), flush=True)
                    json.dump({"prog": prog, "name": name}, open("/home/claude/pcc-social/rig/days/seedtest/found.json", "w")); return
if __name__ == "__main__": asyncio.run(main())

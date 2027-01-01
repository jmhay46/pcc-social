# B fifty: AUS bat (we control), sim overs until Paddy Cummerford (No.8, spoofed) is on strike on 30-49 and not out,
# then live balls in fast mode (loft .12 when 40+, else drive .17) until he passes 50 with a boundary (FOUR/SIX) or falls.
# usage: search_50.py base n [record_k tag]
import asyncio, sys, json, time
from lib import *
base0, nb = int(sys.argv[1]), int(sys.argv[2])
REC = (int(sys.argv[3]), sys.argv[4]) if len(sys.argv) > 4 else None
INFO = "()=>({bw:game.bw&&game.bw.name,si:game.si,bats:(game.bats||[]).map(b=>b&&[b.name,b.runs,b.balls,b.out]),runs:game.runs,wkts:game.wkts,balls:game.balls,ended:!!game.ended})"
CF = "Paddy Cummerford"
import os
LO = int(os.environ.get("LO", "0"))
def me(st):
    x = [b for b in st["bats"] if b and b[0] == CF]; return x[0] if x else None
async def run(p, bb, rec=None):
    prog = {"base": bb, "br": {}}
    b, pg, errs = await boot(p, init_js=seeds.init_js(prog)); await adv(pg, 800)
    await pg.evaluate(SETUP_EX, {"fmt": "TEST", "my": "AUS", "opp": "NZ", "first": "a"}); await adv(pg, 200)
    await pg.evaluate("MACT.exgo()"); await adv(pg, 1500)
    h = await pg.evaluate("()=>(document.querySelector('#screen.on h1')||{}).textContent||''")
    if "bowl" in h.lower(): await b.close(); return None
    await pg.evaluate("()=>__fast(true)")
    seen = False
    for ov in range(200):
        await to_guard(pg); st = await pg.evaluate(INFO); c = me(st)
        if c: seen = True
        if st["ended"] or st["wkts"] >= 10 or (c and c[3]) or (seen and not c): print("  simstop", bb, ov, c, st["runs"], st["wkts"], flush=True); await b.close(); return None
        if c and not c[3] and LO <= c[1] < 50 and (LO == 0 or st["bats"][st["si"]][0] == CF): break
        await sim_over(pg)
    else: await b.close(); return None
    print("base", bb, "start", c, st["runs"], st["wkts"], st["balls"], flush=True)
    for k in range(160):
        await pg.evaluate("(f)=>__fast(f)", not (rec and rec[0] == k))
        await to_guard(pg); st = await pg.evaluate(INFO); c = me(st); on = st["bats"][st["si"]]
        if st["ended"] or not c or c[3]:
            print("  stop", bb, k, st["ended"], c, st["runs"], st["wkts"], st["balls"], await pg.evaluate("()=>[game.phase,game.inn,(document.querySelector(\"#screen.on h1\")||{}).textContent]"), flush=True); break
        if on[0] != CF:   # partner on strike: sim one ball? keep it live with a single-hunting drive
            kind, lead = "drive", None
        else: kind, lead = ("loft", 0.12) if c[1] >= 44 else ("drive", [0.17, 0.16, 0.18][st["balls"] % 3])
        m = await live(pg, kind, lead, rec[1] if (rec and rec[0] == k) else None)
        s1 = await pg.evaluate(INFO); c1 = me(s1)
        if rec and rec[0] == k: print("REC", k, m, c, c1, flush=True); break
        if on[0] == CF and c1 and not c1[3] and c[1] < 50 <= c1[1] and m and m[1] in ("FOUR!", "SIX!"):
            print("FOUND", bb, k, m, c, c1, st["runs"], st["wkts"], st["balls"], flush=True); await b.close(); return k
        if c1 and c1[3]: print("  out", bb, k, m, c1, flush=True); break
        if k % 15 == 0: print("   ", bb, k, c1, s1["runs"], s1["wkts"], flush=True)
    await b.close(); return None
async def main():
    t0 = time.time()
    async with async_playwright() as p:
        if REC: await run(p, base0, REC); return
        for bb in range(base0, base0 + nb):
            k = await run(p, bb); print("base", bb, k, round(time.time() - t0), flush=True)
            if k is not None: json.dump({"base": bb, "k": k}, open(f"f50_{base0}.json", "w")); return
asyncio.run(main())

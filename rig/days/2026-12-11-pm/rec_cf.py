# B search: NZ bat (we control batting), AUS field with Paddy Cummerford (spoofed). Every ball live in fast mode;
# when Cummerford bowls we swing early (drive, lead .30: bowled chances), otherwise a hard loft (lead .12: catches).
# Logs every Cummerford bowled and every catch he takes. Deterministic: replay = same base, same plan, record ball k.
# usage: search_cf.py base n [record_k tag]
import asyncio, sys, json, time
from lib import *
base0, nb = int(sys.argv[1]), int(sys.argv[2])
REC = (int(sys.argv[3]), sys.argv[4]) if len(sys.argv) > 4 else None
INFO = "()=>({bw:game.bw&&game.bw.name,si:game.si,bats:(game.bats||[]).map(b=>b&&[b.name,b.runs,b.balls,b.out]),runs:game.runs,wkts:game.wkts,balls:game.balls,ended:!!game.ended})"
CF = "Paddy Cummerford"
import os
def plan(st):
    if os.environ.get("PLAN") == "old": return ("drive", 0.30) if st["bw"] == CF else ("loft", 0.12)
    if os.environ.get("PLAN") == "mid": return ("loft", [0.12, 0.10, 0.14][st["balls"] % 3])
    return ("loft", [0.08, 0.16, 0.10, 0.18, 0.12, 0.06][st["balls"] % 6])
async def run(p, bb, rec=None):
    prog = {"base": bb, "br": {}}
    b, pg, errs = await boot(p, init_js=seeds.init_js(prog)); await adv(pg, 800)
    await pg.evaluate(SETUP_EX, {"fmt": "TEST", "my": "NZ", "opp": "AUS", "first": "a"}); await adv(pg, 200)
    await pg.evaluate("MACT.exgo()"); await adv(pg, 1500)
    h = await pg.evaluate("()=>(document.querySelector('#screen.on h1')||{}).textContent||''")
    if "bowl" in h.lower(): await b.close(); return []
    hits = []
    for k in range(400):
        await pg.evaluate("(f)=>__fast(f)", not (rec and rec[0] == k))
        if not await to_guard(pg): break
        st = await pg.evaluate(INFO)
        if st["ended"] or st["wkts"] >= 10: break
        kind, lead = plan(st)
        m = await live(pg, kind, lead, rec[1] if (rec and rec[0] == k) else None)
        s1 = await pg.evaluate(INFO)
        sub = (m and m[2]) or ""; head = (m and m[1]) or ""
        on = st["bats"][st["si"]]
        if s1["wkts"] > st["wkts"]: print("  W", bb, k, head, sub, flush=True)
        if "Diving catch" in sub or "Leaping catch" in sub:
            hits.append({"base": bb, "k": k, "bw": st["bw"], "head": head, "sub": sub, "bat": on, "score": [st["runs"], st["wkts"], st["balls"]]})
            print("HIT", hits[-1], flush=True)
        if rec and rec[0] == k: print("REC", k, head, sub, on, st["bw"], flush=True); break
        if s1["wkts"] >= 10 or s1["ended"]: break
    await b.close(); return hits
async def main():
    t0 = time.time(); allh = []
    async with async_playwright() as p:
        if REC: await run(p, base0, REC); return
        for bb in range(base0, base0 + nb):
            h = await run(p, bb); allh += h
            print("base", bb, "hits", len(h), round(time.time() - t0), flush=True)
            json.dump(allh, open(f"cf_{base0}.json", "w"))
asyncio.run(main())

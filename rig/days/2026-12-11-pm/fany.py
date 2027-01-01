# Fifty for the "captain": exhibition Test AUS (spoofed XI) bat; sim overs until ANY not-out AUS batter on strike is 44-49,
# then one live loft. If it's a boundary taking him to 50+, replay the same programme with that player renamed to
# "Paddy Cummerford" in the Editor (and the real No.8 renamed so the XI has one) and record it drawn.
# usage: fany.py base n   |   fany.py rec base slot
import asyncio, sys, json
from lib import *
from pcc_rig.record import RENAME
INFO = "()=>({rb:__rng.ball,si:game.si,bats:(game.bats||[]).map(b=>b&&[b.name,b.runs,b.balls,b.out]),runs:game.runs,wkts:game.wkts,balls:game.balls})"
AUS = ["Trent Heald","Osman Kawara","Magnus Labouchard","Steven Smitherson","Callum Greenway","Mick Marshall","Alec Carrow","Paddy Cummerford","Mason Starkey","Nolan Lyall","Jock Hazelwick"]
async def run(p, bb, rename=None, rec=None):
    prog = {"base": bb, "br": {}}
    b, pg, errs = await boot(p, init_js=seeds.init_js(prog)); await adv(pg, 800)
    if rename is not None:
        await pg.evaluate(RENAME, {"team": "AUS", "slot": 7, "name": "Percy Cumberland"}); await adv(pg, 200)
        await pg.evaluate(RENAME, {"team": "AUS", "slot": rename, "name": "Paddy Cummerford"}); await adv(pg, 200)
        await pg.evaluate("()=>{try{MACT.totitle&&MACT.totitle()}catch(e){}}"); await adv(pg, 300)
    await pg.evaluate(SETUP_EX, {"fmt": "TEST", "my": "AUS", "opp": "NZ", "first": "a"}); await adv(pg, 200)
    await pg.evaluate("MACT.exgo()"); await adv(pg, 1500)
    h = await pg.evaluate("()=>(document.querySelector('#screen.on h1')||{}).textContent||''")
    if "bowl" in h.lower(): await b.close(); return None
    await pg.evaluate("()=>__fast(true)")
    tgt = None
    for ov in range(90):
        await to_guard(pg); st = await pg.evaluate(INFO); on = st["bats"][st["si"]]
        if on and not on[3] and 44 <= on[1] < 50 and (rename is None or on[0] == "Paddy Cummerford"): tgt = (on, st); break
        if st["wkts"] >= 8 or (rename is not None and not any(x and x[0] == "Paddy Cummerford" for x in st["bats"]) and st["wkts"] >= (2 if rename < 2 else rename)): break
        await sim_over(pg)
    if not tgt: await b.close(); return None
    await pg.evaluate("(f)=>__fast(f)", not rec)
    m = await live(pg, "loft", 0.12, rec)
    s1 = await pg.evaluate(INFO); after = [x for x in s1["bats"] if x and x[0] == tgt[0][0]]
    await b.close(); return tgt[0], m, after, tgt[1]
async def main():
    async with async_playwright() as p:
        if sys.argv[1] == "rec":
            r = await run(p, int(sys.argv[2]), rename=int(sys.argv[3]), rec="cb_fifty"); print("REC", r, flush=True); return
        b0, n = int(sys.argv[1]), int(sys.argv[2]); RS = int(sys.argv[3])
        for bb in range(b0, b0 + n):
            r = await run(p, bb, rename=RS)
            if not r: print(bb, "none", flush=True); continue
            on, m, after, st = r
            print(bb, on, m and m[1:3], after, st["runs"], st["wkts"], st["balls"], flush=True)
            if m and m[1] in ("FOUR!", "SIX!") and after and after[0][1] >= 50 and not after[0][3]:
                print("FOUND", bb, AUS.index(on[0]) if on[0] in AUS else on[0], flush=True); return
asyncio.run(main())

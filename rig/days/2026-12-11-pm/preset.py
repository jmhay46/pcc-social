# Jump straight to the moment (Michael, 11 Dec): exhibition Test AUS bat; sim until Paddy Cummerford (No.8) is in and on
# strike, then SET his score to 47 off 78 (team total moved by the same amount so the scoreboard adds up). Then live
# balls: loft when he's on strike, no swing for his partner. Stop at the first boundary taking him to 50+.
# usage: preset.py base n   |   preset.py rec base k
import asyncio, sys, json
from lib import *
INFO = "()=>({si:game.si,bats:(game.bats||[]).map(b=>b&&[b.name,b.runs,b.balls,b.out]),runs:game.runs,wkts:game.wkts,balls:game.balls})"
CF = "Paddy Cummerford"
SET = "()=>{const b=game.bats.find(x=>x&&x.name==='Paddy Cummerford');const d=47-b.runs;b.runs=47;b.balls=78;game.runs+=d;game.si=game.bats.indexOf(b);return [b.runs,b.balls,game.runs]}"
def me(st):
    x = [b for b in st["bats"] if b and b[0] == CF]; return x[0] if x else None
async def run(p, bb, rec=None):
    b, pg, errs = await boot(p, init_js=seeds.init_js({"base": bb, "br": {}})); await adv(pg, 800)
    await pg.evaluate(SETUP_EX, {"fmt": "TEST", "my": "AUS", "opp": "NZ", "first": "a"}); await adv(pg, 200)
    await pg.evaluate("MACT.exgo()"); await adv(pg, 1500)
    h = await pg.evaluate("()=>(document.querySelector('#screen.on h1')||{}).textContent||''")
    if "bowl" in h.lower(): await b.close(); return None
    await pg.evaluate("()=>__fast(true)")
    for ov in range(200):
        await to_guard(pg); st = await pg.evaluate(INFO); c = me(st)
        if c and not c[3]: break
        if st["wkts"] >= 7: await b.close(); return None
        await sim_over(pg)
    print(bb, "set", await pg.evaluate(SET), flush=True)
    for k in range(12):
        await pg.evaluate("(f)=>__fast(f)", not (rec is not None and rec == k))
        await to_guard(pg); st = await pg.evaluate(INFO); c = me(st)
        if not c or c[3]: break
        mine = st["bats"][st["si"]][0] == CF
        m = await live(pg, "loft" if mine else "drive", 0.12 if mine else None, "cb_fifty" if rec == k else None)
        s1 = await pg.evaluate(INFO); c1 = me(s1)
        print("  ", k, mine, m and m[1:3], c1, s1["runs"], s1["wkts"], s1["balls"], flush=True)
        if rec == k: break
        if mine and c1 and not c1[3] and c1[1] >= 50 and m and m[1] in ("FOUR!", "SIX!"): await b.close(); return k
        if not c1: break
    await b.close(); return None
async def main():
    async with async_playwright() as p:
        if sys.argv[1] == "rec": await run(p, int(sys.argv[2]), rec=int(sys.argv[3])); return
        for bb in range(int(sys.argv[1]), int(sys.argv[1]) + int(sys.argv[2])):
            k = await run(p, bb)
            if k is not None: print("FOUND", bb, k, flush=True); return
asyncio.run(main())

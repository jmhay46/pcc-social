# Branch search on base 600 (sim brings Paddy Cummerford to 43* off 83 on strike): two live lofts, find boundary, boundary to 50+.
# usage: b600.py stage parity   (stage 1: first ball four/six; stage 2: second ball takes him past 50 with a boundary)
#        b600.py rec br1 br2
import asyncio, sys, json, time
from lib import *
INFO = "()=>({rb:__rng.ball,si:game.si,bats:(game.bats||[]).map(b=>b&&[b.name,b.runs,b.balls,b.out]),runs:game.runs,wkts:game.wkts,balls:game.balls})"
CF = "Paddy Cummerford"; BASE = 600
def me(st):
    x = [b for b in st["bats"] if b and b[0] == CF]; return x[0] if x else None
async def run(p, br, plan, rec=None):
    prog = {"base": BASE, "br": br}
    b, pg, errs = await boot(p, init_js=seeds.init_js(prog)); await adv(pg, 800)
    await pg.evaluate(SETUP_EX, {"fmt": "TEST", "my": "AUS", "opp": "NZ", "first": "a"}); await adv(pg, 200)
    await pg.evaluate("MACT.exgo()"); await adv(pg, 1500); await pg.evaluate("()=>__fast(true)")
    for ov in range(200):
        await to_guard(pg); st = await pg.evaluate(INFO); c = me(st)
        if c and 40 <= c[1] < 50 and st["bats"][st["si"]][0] == CF: break
        await sim_over(pg)
    out = []
    for i, (kind, lead) in enumerate(plan):
        r = rec[i] if rec else None
        await pg.evaluate("(f)=>__fast(f)", not r)
        await to_guard(pg); s0 = await pg.evaluate(INFO)
        m = await live(pg, kind, lead, r)
        s1 = await pg.evaluate(INFO); out.append((s0, m, s1))
        print("   ", i, s0["rb"], me(s0), m and m[1:3], me(s1), s1["balls"], flush=True)
    await b.close(); return out
async def main():
    async with async_playwright() as p:
        if sys.argv[1] == "rec":
            br = json.loads(sys.argv[2]); br = {int(k): v for k, v in br.items()}
            await run(p, br, [("loft", 0.12), ("loft", 0.12)], rec=["cb_f1", "cb_fifty"]); return
        stage, par = int(sys.argv[1]), int(sys.argv[2])
        base_br = json.loads(sys.argv[3]) if len(sys.argv) > 3 else {}
        base_br = {int(k): v for k, v in base_br.items()}
        out = await run(p, base_br, [("loft", 0.12)] * stage)
        k = out[stage - 1][0]["rb"] - 1
        print("ball seeds at", k, flush=True)
        for br in range(par, 40, 2):
            bb = dict(base_br); bb[k] = br; bb[k + 1] = br
            out = await run(p, bb, [("loft", 0.12)] * stage)
            s0, m, s1 = out[-1]; c0, c1 = me(s0), me(s1)
            ok = c1 and not c1[3] and m and m[1] in ("FOUR!", "SIX!") and (stage == 1 or c1[1] >= 50)
            print("br", br, m and m[1:3], c1, "OK" if ok else "", flush=True)
            if ok: print("FOUND", json.dumps(bb), flush=True); return
if __name__ == "__main__": asyncio.run(main())

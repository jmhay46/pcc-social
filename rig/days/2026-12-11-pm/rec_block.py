# A: "53 overs of this". Exhibition Test, NZ bat (spoofed XI) v AUS. Live balls with NO swing (the game plays its own
# forward defence), with real Sim overs between them so the scoreboard's overs climb. usage: rec_block.py base
import asyncio, sys, json
from lib import *
base = int(sys.argv[1]); TAG = "bk"
OVERS = [0, 0, 6, 13, 20, 27, 34, 41, 47, 52]   # over the live ball is in (two consecutive balls at the start)
async def main():
    async with async_playwright() as p:
        for bb in range(base, base + 12):
            prog = {"base": bb, "br": {}}
            b, pg, errs = await boot(p, init_js=seeds.init_js(prog)); await adv(pg, 800)
            await pg.evaluate(SETUP_EX, {"fmt": "TEST", "my": "NZ", "opp": "AUS", "first": "a"}); await adv(pg, 200)
            await pg.evaluate("MACT.exgo()"); await adv(pg, 1500)
            h = await pg.evaluate("()=>(document.querySelector('#screen.on h1')||{}).textContent||''")
            if "bowl" in h.lower(): await b.close(); print(bb, "bowling first", flush=True); continue
            log = []
            for k, ov in enumerate(OVERS):
                await pg.evaluate("()=>__fast(true)")
                for _ in range(80):
                    await to_guard(pg); st = await pg.evaluate(BATS)
                    if st["balls"] >= ov * 6: break
                    await sim_over(pg)
                await to_guard(pg); await pg.evaluate("()=>__fast(false)")
                s0 = await pg.evaluate(BATS)
                m = await live(pg, "drive", None, f"{TAG}_{k}")
                s1 = await pg.evaluate(BATS)
                log.append({"k": k, "before": s0, "msg": m, "after": s1, "rb": s0["rb"]})
                print(k, s0["bats"][s0["si"]], s0["runs"], s0["wkts"], s0["balls"], "->", m and m[1:3], s1["runs"], s1["wkts"], flush=True)
            json.dump({"prog": prog, "log": log}, open(f"block_{bb}.json", "w"))
            print("errs", errs[:3]); await b.close(); return
asyncio.run(main())

# Clayton-debut idea: a real batter in the nervous nineties. Exhibition Test AUS v NZ (we bat). The game's own
# "Sim over" button (MACT.exsim) is used to reach the point where a batter is in the 80s/90s; from then on every
# ball is played live and recorded, swing timing automated only. usage: nineties.py tag lead kind
import asyncio, sys, json, time
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig.record import async_playwright, boot_batting, to_guard, record_ball, adv, HOOK, STATE
tag, lead, kind = sys.argv[1], float(sys.argv[2]), sys.argv[3]
BATS = "()=>{const g=game;return {si:g.si,phase:g.phase,runs:g.runs,wkts:g.wkts,balls:g.balls,bats:(g.bats||[]).map(b=>b&&[b.name,b.runs,b.balls,b.out])}}"
async def main():
    async with async_playwright() as p:
        b, pg, errs = await boot_batting(p, "TEST", "AUS", "NZ")
        await pg.evaluate(f"()=>{{window.__kind='{kind}'}}"); await pg.evaluate(HOOK, lead)
        t0 = time.time()
        for ov in range(200):
            await to_guard(pg)
            st = await pg.evaluate(BATS)
            top = max([x[1] for x in st["bats"] if x and not x[3]] or [0])
            print("over", ov, st, round(time.time() - t0), flush=True)
            if top >= 86 or st["wkts"] >= 9: break
            await pg.evaluate("()=>MACT.exsim('1')")
            for k in range(600):
                await adv(pg, 200)
                ph = await pg.evaluate("()=>[game.phase,(document.querySelector('#screen.on h1')||{}).textContent||'']")
                if ph[0] in ("guard", "wait") and not ph[1]: break
                if ph[1] and k > 3: break
        n = 0
        while n < 30:
            if not await to_guard(pg): print("no guard"); break
            st = await pg.evaluate(BATS)
            top = max([x for x in st["bats"] if x and not x[3]], key=lambda x: x[1])
            if st["bats"][st["si"]] is None or st["bats"][st["si"]][0] != top[0]:
                await adv(pg, 300); await pg.evaluate("()=>{if(game.phase==='guard'){recal();startDelivery()}}")
                for k in range(300):
                    await adv(pg, 100); s = await pg.evaluate(STATE)
                    if s[1]: break
                print("fast (other batter)", st["si"], st["bats"], s, flush=True); continue
            m = await record_ball(pg, f"{tag}_n{n}", after_result=60)
            st2 = await pg.evaluate(BATS)
            print("live", n, "before", st["bats"], "msg", m, "after", st2["bats"], flush=True)
            n += 1
            tops = [x for x in st2["bats"] if x and x[0] == top[0]]
            if not tops or tops[0][3] or tops[0][1] >= 100: print("DONE", top[0], tops, flush=True); break
        await b.close()
asyncio.run(main())

# Script 1 take search. Exhibition Test AUS v NZ, we bat. Game's Sim over until a batter is 44-49; then live (recorded)
# whenever he's on strike: lofts (lead 0.12) until a boundary takes him past 50 (not on the last ball of the over);
# then his next ball is played live with an early drive (lead 0.30: a real swing, timing chosen; logged as staged timing).
# SUCCESS if that next ball is a dismissal. Partner's balls played live, unrecorded (drives at 0.17).
import asyncio, sys, time
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig.record import async_playwright, boot_batting, adv, to_guard, record_ball, HOOK, STATE
tag = sys.argv[1]
BATS = "()=>{const g=game;return {si:g.si,runs:g.runs,wkts:g.wkts,balls:g.balls,bats:(g.bats||[]).map(b=>b&&[b.name,b.runs,b.balls,b.out])}}"
async def sim_over(pg):
    await pg.evaluate("()=>MACT.exsim('1')")
    for k in range(600):
        await adv(pg, 200)
        ph = await pg.evaluate("()=>[game.phase,(document.querySelector('#screen.on h1')||{}).textContent||'']")
        if (ph[0] in ("guard", "wait") and not ph[1]) or (ph[1] and k > 3): break
async def fast(pg):
    await adv(pg, 300); await pg.evaluate("()=>{if(game.phase==='guard'){recal();startDelivery()}}")
    for k in range(300):
        await adv(pg, 100); s = await pg.evaluate(STATE)
        if s[1]: return s
async def main():
    t0 = time.time()
    async with async_playwright() as p:
        for att in range(40):
            if time.time() - t0 > 1500: print("BUDGET OUT"); break
            b, pg, errs = await boot_batting(p, "TEST", "AUS", "NZ")
            await pg.evaluate(HOOK, 0.12)
            target = None; n = 0; phase = "build"
            for step in range(3000):
                if not await to_guard(pg): break
                st = await pg.evaluate(BATS)
                alive = {x[0]: x for x in st["bats"] if x and not x[3]}
                if target and target not in alive: print(att, "target out", flush=True); break
                if not target:
                    c = [x for x in alive.values() if 44 <= x[1] < 50]
                    if c: target = c[0][0]; print(att, "target", c[0], st["balls"], flush=True)
                    else:
                        if st["wkts"] >= 8: break
                        await sim_over(pg); continue
                on = st["bats"][st["si"]]
                if not on or on[0] != target:
                    await pg.evaluate("()=>{window.__kind='drive';window.__lead=0.17}"); await fast(pg); continue
                r0 = alive[target][1]
                if phase == "build":
                    await pg.evaluate("()=>{window.__kind='loft';window.__lead=0.12}")
                    m = await record_ball(pg, f"{tag}_a{att}_n{n}", after_result=70); n += 1
                    st2 = await pg.evaluate(BATS); r1 = {x[0]: x for x in st2["bats"] if x}.get(target)
                    print(att, "live", n - 1, r0, "->", r1, m, st2["balls"], flush=True)
                    if not r1 or r1[3]: break
                    if r1[1] >= 50:
                        if r1[1] - r0 >= 4 and st2["balls"] % 6 != 0: phase = "next"
                        else: print(att, "passed 50 without a boundary or at over end", flush=True); break
                else:
                    await pg.evaluate("()=>{window.__kind='drive';window.__lead=0.30}")
                    m = await record_ball(pg, f"{tag}_a{att}_n{n}", after_result=70); n += 1
                    st2 = await pg.evaluate(BATS)
                    print(att, "NEXTBALL", m, st2["balls"], flush=True)
                    if m and m[4] > st["wkts"] or (m and "OUT" in str(m).upper()) or (m and m[1] in ("BOWLED!", "CAUGHT!", "LBW!", "STUMPED!", "RUN OUT!")):
                        print("SUCCESS", f"{tag}_a{att}", flush=True); await b.close(); return
                    break
            await b.close()
asyncio.run(main())

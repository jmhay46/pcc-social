# "POV: you're Jack Clayton" montage. Exhibition Test, Australia v New Zealand, Australia batting; the No.3 is renamed
# "Jack Clayton" in the game's own Editor (as Michael asked). The innings is advanced with the game's "Sim over" button;
# around his milestones (46+, 96+, 138+) every ball he faces is played live and recorded (swing timing automated only).
# Partner's balls in those windows are played live, unrecorded. Stops when he is out. usage: clayton.py tag lead kind slot
import asyncio, sys, time
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig.record import async_playwright, boot, adv, to_guard, record_ball, HOOK, STATE, SETUP_EX, RENAME
tag, lead, kind, slot = sys.argv[1], float(sys.argv[2]), sys.argv[3], sys.argv[4]
BATS = "()=>{const g=game;return {si:g.si,runs:g.runs,wkts:g.wkts,balls:g.balls,bats:(g.bats||[]).map(b=>b&&[b.name,b.runs,b.balls,b.out])}}"
WIN = [(94, 100), (140, 999)]
def live_window(r): return any(a <= r < b for a, b in WIN)
async def main():
    async with async_playwright() as p:
        for attempt in range(30):
            b, pg, errs = await boot(p); await adv(pg, 800)
            await pg.evaluate(RENAME, {"team": "AUS", "slot": slot, "name": "Jack Clayton"}); await adv(pg, 300)
            await pg.evaluate("()=>{try{hide()}catch(e){}}")
            await pg.evaluate(SETUP_EX, {"fmt": "TEST", "my": "AUS", "opp": "NZ"}); await adv(pg, 200)
            await pg.evaluate("MACT.exgo()"); await adv(pg, 1500)
            h = await pg.evaluate("()=>(document.querySelector('#screen.on h1')||{}).textContent||''")
            ok = "bowl" not in h.lower()
            print("attempt", attempt, "bat first" if ok else "bowl first", flush=True)
            if not ok: await b.close(); continue
            await pg.evaluate(f"()=>{{window.__kind='{kind}'}}"); await pg.evaluate(HOOK, lead)
            n = 0; seen = False; best = 0; t0 = time.time()
            for step in range(2000):
                if not await to_guard(pg): print("no guard"); break
                st = await pg.evaluate(BATS)
                jc = [x for x in st["bats"] if x and x[0] == "Jack Clayton"]
                if not jc:
                    if seen: print("CLAYTON GONE", st, flush=True); break
                    if st["wkts"] >= 2 and step > 5: print("not in yet?", st, flush=True)
                    await pg.evaluate("()=>MACT.exsim('1')")
                    for k in range(600):
                        await adv(pg, 200)
                        ph = await pg.evaluate("()=>[game.phase,(document.querySelector('#screen.on h1')||{}).textContent||'']")
                        if (ph[0] in ("guard", "wait") and not ph[1]) or (ph[1] and k > 3): break
                    continue
                seen = True; r = jc[0][1]; best = r
                if not live_window(r):
                    print("sim", round(time.time() - t0), st["bats"], flush=True)
                    await pg.evaluate("()=>MACT.exsim('1')")
                    for k in range(600):
                        await adv(pg, 200)
                        ph = await pg.evaluate("()=>[game.phase,(document.querySelector('#screen.on h1')||{}).textContent||'']")
                        if (ph[0] in ("guard", "wait") and not ph[1]) or (ph[1] and k > 3): break
                    continue
                on = st["bats"][st["si"]]
                if on and on[0] == "Jack Clayton":
                    await pg.evaluate(f"()=>{{window.__kind='{kind}';window.__lead={lead}}}")
                    m = await record_ball(pg, f"{tag}_a{attempt}_n{n}", after_result=60)
                    st2 = await pg.evaluate(BATS)
                    print("LIVE", n, "before", jc[0], "msg", m, "after", [x for x in st2["bats"] if x and x[0] == "Jack Clayton"], flush=True); n += 1
                else:
                    await pg.evaluate("()=>{window.__kind='drive';window.__lead=0.17}")   # partner: defensive-ish drives, live
                    await adv(pg, 300); await pg.evaluate("()=>{if(game.phase==='guard'){recal();startDelivery()}}")
                    for k in range(300):
                        await adv(pg, 100); s = await pg.evaluate(STATE)
                        if s[1]: break
                    print("partner", s, flush=True)
            await b.close()
            print("attempt", attempt, "best", best, flush=True)
            if best >= 144: break
asyncio.run(main())

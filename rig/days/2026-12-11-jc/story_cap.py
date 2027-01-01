# Road to Glory level 25 "The Green Cap" (Test debut). Records from the level start: any cutscene, the mission card,
# then the first deliveries (swing timing automated). usage: story.py tag lead
import asyncio, sys
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig.record import async_playwright, boot, adv, Rec, HOOK, STATE, TAP, clickmain
tag, lead = sys.argv[1], float(sys.argv[2])
async def main():
    async with async_playwright() as p:
        b, pg, errs = await boot(p); await adv(pg, 800)
        print(await pg.evaluate("()=>{try{MACT.stgo('1')}catch(e){return 'stgo '+e};try{STU.first='Jack';STU.last='Clayson';STU.name='Jack Clayson'}catch(e){};try{STU.step=3;stSetupView();MACT.stnext()}catch(e){return 'setup '+e};return typeof __stPlayLevel}"))
        await adv(pg, 600)
        print(await pg.evaluate("()=>{try{__stPlayLevel(25);return 'ok'}catch(e){return String(e)}}"))
        await pg.evaluate("()=>{window.__kind='drive'}"); await pg.evaluate(HOOK, lead)
        R = Rec(pg, tag); last = None
        for i in range(1130):
            s = await pg.evaluate("()=>[game&&game.phase,(document.querySelector('#screen.on h1')||{}).textContent||'',(document.querySelector('#screen.on')||{}).innerText?.slice(0,80)||'',game&&game.runs,game&&game.wkts,game&&game.balls,game&&game.msg&&game.msg.text]")
            await R.frame(s)
            if s[:2] != (last or [None, None])[:2]: print(i, s, flush=True); last = s
            if i % 45 == 44:
                if s[1] or s[2]: print('click', await clickmain(pg), flush=True)
                elif s[0] == 'wait': await pg.evaluate(TAP)
                else: await pg.mouse.click(216, 576)
            if s[5] and s[5] >= 3: break
        R.done(); print(errs[:3]); await b.close()
asyncio.run(main())

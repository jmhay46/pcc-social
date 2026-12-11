from chase import *
import chase
SAFE = "()=>{const g=game;if(!g)return ['over',window.__lastMsg||'END',(document.querySelector('#screen.on h1')||{}).textContent||''];if(g.msg&&g.msg.text)window.__lastMsg=g.msg.text;return [g.phase,g.msg&&g.msg.text,g.msg&&g.msg.sub,g.runs,g.wkts,g.balls]}"
async def rb(pg, name, max_frames=520, after_result=170):
    await adv(pg, 300); R = Rec(pg, name)
    await pg.evaluate("()=>{if(game.phase==='guard'){recal();startDelivery()}}")
    tapped, msg, post = False, None, 0
    for i in range(max_frames):
        s = await pg.evaluate(SAFE)
        if s[0] == "wait" and not tapped and i > 3: await pg.evaluate(TAP); tapped = True
        await R.frame(s)
        if s[1] and not msg: msg = s
        if msg: post += 1
        if msg and post > after_result: break
    R.done(); return msg
from pcc_rig.record import TAP
chase.record_ball = lambda pg, name, after_result=80: rb(pg, name)
async def main():
    async with async_playwright() as p:
        b, pg, st = await setup(p, {"base": 8004, "br": {128: 11, 129: 11}})
        for k in range(1, 6):
            s = await pg.evaluate(ST); act = policy(s["target"] - s["runs"], 7 - k)
            print(k, s["target"] - s["runs"], (await live(pg, act[0], act[1]))[1:3], flush=True)
        await pg.evaluate("__fast(false)"); await to_guard(pg)
        await pg.evaluate("()=>{window.__kind='loft';window.__lead=0.12}")
        print(await rb(pg, "ch_b6")); await b.close()
asyncio.run(main())

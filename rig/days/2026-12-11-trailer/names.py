from common import *
async def main():
    async with async_playwright() as p:
        b, pg, errs = await boot(p); await adv(pg, 1200)
        for t in ['IND','ENG','WI','SA','AUS']:
            print(t, await pg.evaluate("(t)=>{try{const T=(window.TEAMS||window.teams||{});const x=T[t]||(typeof getTeam==='function'&&getTeam(t));return x?JSON.stringify((x.players||x.squad||x).slice?((x.players||x.squad||x).slice(0,11).map(p=>p.name||p)):Object.keys(x)).slice(0,400):'?'}catch(e){return String(e)}}", t))
        await b.close()
asyncio.run(main())

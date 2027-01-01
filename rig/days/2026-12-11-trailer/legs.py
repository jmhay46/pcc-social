from common import *
async def main():
    async with async_playwright() as p:
        b, pg, errs = await boot(p); await adv(pg, 1200)
        print(await pg.evaluate("()=>(window.__lkAll||[]).filter(i=>i.rar==='l'||i.rar==='e').map(i=>i.rar+' '+i.cat+' '+i.id+' '+i.name).join('\\n')"))
        await b.close()
asyncio.run(main())

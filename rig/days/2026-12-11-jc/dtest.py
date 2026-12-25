import asyncio, sys, time, jc
from jc import *
acts=[["sim",14,0],["jc","drive",0.17,2,1],["jc","loft",0.12,3,0]]
async def main():
    async with async_playwright() as p:
        for ts in (8, 24):
            jc.TSPEED = ts; t0=time.time()
            for burn in range(8):
                log, fin = await run(p, 100, acts, burn=burn)
                if log is not None or fin != "bowl first": break
            print(ts, burn, round(time.time()-t0), log, fin if log is None else fin["st"]["runs"], flush=True)
asyncio.run(main())

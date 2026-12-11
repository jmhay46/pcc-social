# base 600, Paddy Cummerford 43* (83): try loft timings for the next ball(s). usage: l600.py "[[.12],[.13]]"   (list of lead-plans)
import asyncio, sys, json
from b600 import *
async def main():
    plans = json.loads(sys.argv[1])
    async with async_playwright() as p:
        for pl in plans:
            out = await run(p, {}, [("loft", l) for l in pl])
            print("PLAN", pl, [(o[1] and o[1][1:3], me(o[2])) for o in out], flush=True)
asyncio.run(main())

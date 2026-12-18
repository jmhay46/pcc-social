# Records the found run drawn: the four montage boundaries, the three nineties blocks and the hundred ball.
import asyncio, sys, json
from jc import *
F = json.load(open(sys.argv[1]))
acts = F["acts"]; jcs = [i for i, a in enumerate(acts) if a[0] == "jc"]
rec = {i: f"jc_{k}" for k, i in enumerate(jcs)}; rec[jcs[-1]] = (f"jc_{len(jcs)-1}", 200)
async def main():
    async with async_playwright() as p:
        log, fin = await run(p, F["base"], acts, fast=True, rec=rec, burn=F["burn"])
        print(json.dumps(log)); print(fin if log is None else fin["st"])
asyncio.run(main())

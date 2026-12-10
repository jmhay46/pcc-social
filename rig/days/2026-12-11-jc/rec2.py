# Records one ball per run: replay the found acts fast up to that ball, record it drawn, stop (so recording can't
# change anything after it). usage: rec2.py found.json k [k ...]
import asyncio, sys, json
from jc import *
F = json.load(open(sys.argv[1]))
acts = F["acts"]; jcs = [i for i, a in enumerate(acts) if a[0] == "jc"]
async def one(p, k):
    i = jcs[k]; nm = f"jc_{k}"
    log, fin = await run(p, F["base"], acts[:i + 1], fast=True, rec={i: (nm, 200 if k == len(jcs) - 1 else 90)}, burn=F["burn"])
    print(k, log and log[-1], flush=True)
async def main():
    async with async_playwright() as p:
        for k in map(int, sys.argv[2:]): await one(p, k)
asyncio.run(main())

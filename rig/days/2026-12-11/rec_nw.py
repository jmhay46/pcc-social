import asyncio, json
from lib import *
from nw_search import until
F = json.load(open("found_nw_300.json")); prog = {"base": F["prog"]["base"], "br": {int(k): v for k, v in F["prog"]["br"].items()}}
async def main():
    async with async_playwright() as p:
        st, o = await play(p, prog, [("drive", None), ("drive", None), ("loft", 0.30)], fmt="TEST", until=until, maxov=140, fast=False, rec=["nw_b1", "nw_b2", "nw_b3"])
        for s0, m, s1 in o: print(s0["bats"][s0["si"]], m, s1["wkts"], s1["balls"])
asyncio.run(main())

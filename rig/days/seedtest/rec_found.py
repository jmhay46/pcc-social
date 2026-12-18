# Record the found programme drawn (same programme as the fast search) and check it plays out the same.
import asyncio, sys, json
sys.path.insert(0, "/home/claude/pcc-social/rig/days/seedtest"); sys.path.insert(0, "/home/claude/pcc-social/rig")
from fifty_search import play, runs_of
from pcc_rig.record import async_playwright
from pcc_rig import seeds
F = json.load(open("/home/claude/pcc-social/rig/days/seedtest/found.json"))
async def main():
    async with async_playwright() as p:
        tgt, out = await play(p, F["prog"], [("loft", 0.12), ("drive", 0.30)], fast=False, rec=["sd_fifty_four", "sd_fifty_next"])
        print("code", seeds.code(F["prog"]), "target", tgt and tgt[0])
        for s0, m, s1 in out: print(runs_of(s0, F["name"]), m, runs_of(s1, F["name"]), s1["balls"])
asyncio.run(main())

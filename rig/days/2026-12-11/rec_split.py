import asyncio, json
from lib import *
F = json.load(open("found_split_5000.json")); prog = {"base": F["prog"]["base"], "br": {}}
async def main():
    async with async_playwright() as p:
        st, o = await play(p, prog, [("loft", 0.12)], fast=False, rec=["sp_six"]); print("six", o[0][1], o[0][2]["runs"])
        st, o = await play(p, prog, [("drive", 0.30)], fast=False, rec=["sp_early"]); print("early", o[0][1], o[0][2]["wkts"])
asyncio.run(main())

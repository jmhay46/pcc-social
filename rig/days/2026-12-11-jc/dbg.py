import asyncio, json, importlib; J = importlib.import_module("jc")
from jc import *
F = json.load(open("found_100.json")); J.DEBUG = True
async def main():
    async with async_playwright() as p:
        log, fin = await run(p, F["base"], F["acts"][:2], burn=F["burn"])
        print(log[-1])
asyncio.run(main())

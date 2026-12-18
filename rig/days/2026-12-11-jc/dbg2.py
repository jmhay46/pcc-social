import asyncio, json, sys, importlib
J = importlib.import_module("jc")
F = json.load(open("found_100.json")); J.DEBUG = True
async def main():
    rec = {1: "dbg_x"} if sys.argv[1] == "rec" else None
    async with J.async_playwright() as p:
        b, pg, errs = await J.boot(p, init_js=J.seeds.init_js({"base": F["base"], "br": {}}))
        await b.close()
        orig = J.run
        log, fin = await J.run(p, F["base"], F["acts"][:2], rec=rec, burn=F["burn"])
        print(sys.argv[1], log[-1])
asyncio.run(main())

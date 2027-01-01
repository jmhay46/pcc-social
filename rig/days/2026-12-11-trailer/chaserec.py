from chase import *
async def main():
    k = int(sys.argv[1])
    async with async_playwright() as p:
        print(await run(p, {"base": 8004, "br": {128: 11, 129: 11}}, rec={k: f"ch_b{k}"}))
asyncio.run(main())

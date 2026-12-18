from carbat import *
async def m():
    async with async_playwright() as p:
        print(await one(p, 1001, SPACE, 'loft', 0.12, rec='space4'))
asyncio.run(m())

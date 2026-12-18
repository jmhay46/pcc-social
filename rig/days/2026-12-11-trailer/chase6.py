from chase import *
import chase
async def main():
    base = int(sys.argv[1]); trials = eval(sys.argv[2])
    async with async_playwright() as p:
        for t, lead in trials:
            chase.policy = (lambda L: (lambda R, left: ("loft", L) if left == 1 else POL(R, left)))(lead)
            N0, out, won = await run(p, {"base": base, "br": ({128: t, 129: t} if t else {})})
            print(t, lead, [o[2] and o[2][0] for o in out], out[-1][2] if out else None, flush=True)
            if won: print("WON", t, lead, flush=True); break
POL = chase.policy
if __name__ == "__main__": asyncio.run(main())

# Split screen: the same first ball, early swing vs on-time loft. Want early = out, on time = SIX.
import asyncio, sys, time, json
from lib import *
async def main():
    t0 = time.time(); a0 = int(sys.argv[1])
    async with async_playwright() as p:
        for base in range(a0, a0 + 300):
            prog = {"base": base, "br": {}}
            st, o = await play(p, prog, [("loft", 0.12)])
            if not o: continue
            m1 = o[0][1]
            print(base, "ontime", m1 and m1[1:3], round(time.time()-t0), flush=True)
            if not m1 or "SIX" not in (m1[1] or ""): continue
            st, o2 = await play(p, prog, [("drive", 0.30)])
            m2 = o2[0][1] if o2 else None
            print("   early", m2 and m2[1:3], flush=True)
            if m2 and m2[1] in ("BOWLED!", "LBW!", "CAUGHT!"):
                print("FOUND", seeds.code(prog), m1[1:3], m2[1:3], flush=True)
                json.dump({"prog": prog, "ontime": m1, "early": m2}, open(f"found_split_{a0}.json", "w"))
                if m2[1] == "BOWLED!": return
asyncio.run(main())

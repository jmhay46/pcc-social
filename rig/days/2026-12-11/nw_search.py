# Nightwatchman: Test, sim until 7+ down and a fresh batter (0 off 0) on strike; leave, leave, then an early loft -> out.
import asyncio, sys, time, json
from lib import *
OUT = ("BOWLED!", "LBW!", "CAUGHT!", "STUMPED!")
def until(st):
    on = st["bats"][st["si"]]
    return st["wkts"] >= 7 and on and not on[3] and on[2] == 0
def same_bat(o):
    return all(s0["bats"][s0["si"]][0] == o[0][0]["bats"][o[0][0]["si"]][0] for s0, m, s1 in o)
async def main():
    t0 = time.time(); a0 = int(sys.argv[1])
    async with async_playwright() as p:
        for base in range(a0, a0 + 200):
            prog = {"base": base, "br": {}}
            st, o = await play(p, prog, [("drive", None), ("drive", None)], fmt="TEST", until=until, maxov=140)
            if not o: print(base, "no target", round(time.time()-t0), flush=True); continue
            ms = [x[1] and x[1][1] for x in o]; print(base, "leaves", ms, st["wkts"], st["balls"], round(time.time()-t0), flush=True)
            if any(m in OUT for m in ms) or not same_bat(o) or any(x[2]["runs"] != x[0]["runs"] for x in o): continue
            k3 = o[1][2]["rb"] + 1
            for br in range(30):
                prog["br"] = {k3: br, k3 + 1: br}
                st, o = await play(p, prog, [("drive", None), ("drive", None), ("loft", 0.30)], fmt="TEST", until=until, maxov=140)
                if len(o) < 3: continue
                m = o[2][1]; print("  b3 br", br, m and m[1:3], round(time.time()-t0), flush=True)
                if m and m[1] in OUT and same_bat(o):
                    print("FOUND", seeds.code(prog), flush=True)
                    json.dump({"prog": prog, "msgs": [x[1] for x in o], "st": st}, open(f"found_nw_{a0}.json", "w")); return
if __name__ == "__main__": asyncio.run(main())

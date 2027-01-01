# Builds the run step by step: four montage boundaries (about 15, 40, 62, 80), sim into 96-99, three blocks
# (no swing, no run), then a boundary that takes him to 100+. usage: search.py base0 nbases
import asyncio, sys, json, time
from jc import *
SHOTS = [("drive", 0.17), ("loft", 0.12), ("drive", 0.15), ("loft", 0.14), ("drive", 0.19), ("loft", 0.10)]
T0 = time.time(); BURN = 0
def t(): return round(time.time() - T0)

async def extend(p, base, acts, make, ok, tries):
    for br in range(tries):
        a = make(br); log, fin = await run(p, base, acts + [a], burn=BURN)
        if log is None:
            print(f"   br{br} fail {fin if isinstance(fin, str) else fin[0]} {t()}s", flush=True); continue
        print(f"   br{br} {log[-1]} {t()}s", flush=True)
        if ok(log[-1]): return acts + [a], log
    return None, None

async def one_base(p, base):
    acts = []
    for k, tgt in enumerate([14, 38, 60, 78]):
        acts2, log = await extend(p, base, acts, lambda br: ["sim", tgt, br], lambda l: l[1] and l[1][1] < tgt + 12, 4)
        if not acts2: return None
        acts = acts2
        def make(br, k=k): kd, ld = SHOTS[(br + k) % len(SHOTS)]; return ["jc", kd, ld, br, 0 if br < 2 else 1 + br % 2]
        acts2, log = await extend(p, base, acts, make, lambda l: l[4] - l[1] in (4, 6) and not l[5], 10)
        if not acts2: return None
        acts = acts2
        json.dump({"base": base, "burn": BURN, "acts": acts}, open(f"part_{base}.json", "w"))
    acts2, log = await extend(p, base, acts, lambda br: ["sim", 96, br], lambda l: l[1] and 96 <= l[1][1] <= 99, 14)
    if not acts2: return None
    acts = acts2
    for n in range(3):
        acts2, log = await extend(p, base, acts, lambda br: ["jc", "drive", None, br], lambda l: l[4] == l[1] and not l[5], 8)
        if not acts2: return None
        acts = acts2
        json.dump({"base": base, "burn": BURN, "acts": acts}, open(f"part_{base}.json", "w"))
    def make(br): kd, ld = SHOTS[br % len(SHOTS)]; return ["jc", kd, ld, br, 0 if br < 2 else 1 + br % 3]
    acts2, log = await extend(p, base, acts, make, lambda l: l[4] >= 100 and l[4] - l[1] in (4, 6) and not l[5], 30)
    if not acts2: return None
    return acts2, log

async def main():
    b0, nb = int(sys.argv[1]), int(sys.argv[2])
    async with async_playwright() as p:
        for base in range(b0, b0 + nb):
            global BURN
            for BURN in range(8):
                log, fin = await run(p, base, [], burn=BURN)
                if log is not None: break
            if log is None: print(base, "bowl first", t(), flush=True); continue
            print("BASE", base, t(), flush=True)
            r = await one_base(p, base)
            if r:
                acts, log = r
                lg, fin = await run(p, base, acts, burn=BURN)
                json.dump({"base": base, "burn": BURN, "acts": acts, "log": lg, "br": fin["br"], "code": seeds.code({"base": base, "br": {int(k): v for k, v in fin["br"].items()}})}, open(f"found_{base}.json", "w"), indent=1)
                print("FOUND", base, lg, flush=True); return
asyncio.run(main())

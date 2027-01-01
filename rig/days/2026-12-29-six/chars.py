# 29 Dec 2026: characters for the maths and lunch shorts, drawn by the game's own drawChar; f = extra draw options (what they hold)
import sys, os, asyncio, base64; sys.path.insert(0, "/home/claude/pcc-social/rig")
OUT = "/tmp/rig/crowd/"
W = {"shirt": "#f4f4f0", "stripe": "#20202a", "pants": "#f4f4f0", "long": 1}
A = {"shirt": "#f4f4f0", "stripe": "#1e6b3a", "pants": "#f4f4f0", "long": 1}
G = "#1e5a34"
W = {"shirt": "#f4f4f0", "stripe": "#20202a", "pants": "#f4f4f0", "long": 1}
E_ = {"shirt": "#f4f4f0", "stripe": "#22306a", "pants": "#f4f4f0", "long": 1}
U = {"shirt": "#e9e4d4", "stripe": "#6a6a74", "pants": "#26262e", "long": 1, "hat": "h_floppyhat"}
KID = {"kid": 1, "shirt": "#f4f4f0", "stripe": "#1e6b3a", "pants": "#f4f4f0", "long": 1}
CAST = {
 "smith": ({**A, "helmet": G, "hair": "#c9a35a", "skin": "#eec0a0"},
           [("neutral", "down", {"hold": [["bat"]]}), ("neutral", "wave", {"hold": [["batup"]]}), ("smug", "down", {"hold": [["bat"]]}), ("neutral", "hips", {}), ("worried", "down", {"hold": [["bat"]]}), ("happy", "cheer", {"hold": [["batup"]]})]),
 "smithb": ({**A, "helmet": G, "hair": "#e4e4e4", "skin": "#eec0a0", "beard": 6}, [("neutral", "down", {"hold": [["bat"]]}), ("neutral", "wave", {"hold": [["batup"]]}), ("smug", "down", {"hold": [["bat"]]})]),
 "ump0": ({**U, "hair": "#5a3a22"}, [("neutral", "down", {}), ("worried", "down", {})]),
 "ump1": ({**U, "hair": "#8a7a6a", "beard": 1}, [("neutral", "down", {}), ("worried", "down", {})]),
 "ump2": ({**U, "hair": "#e8e8e8", "beard": 6}, [("worried", "down", {}), ("worried", "hips", {})]),
 "cover": ({**E_, "hat": "h_floppyhat", "hair": "#a8602c", "skin": "#f0b79c"},
           [("neutral", "down", {}), ("neutral", "run", {}), ("worried", "hips", {}), ("angry", "wave", {}), ("worried", "down", {}), ("worried", "sit", {}), ("worried", "point", {})]),
 "slip1": ({**W, "hat": "h_floppyhat", "hair": "#5a3a22", "skin": "#f0b79c"}, [("neutral", "hips", {}), ("worried", "down", {}), ("worried", "hips", {})]),
 "slip2": ({**W, "hat": "h_floppyhat", "hair": "#c9a35a", "skin": "#f0a48c"}, [("neutral", "hips", {}), ("worried", "down", {}), ("worried", "hips", {})]),
 "slip3": ({**W, "hat": "h_floppyhat", "hair": "#2a1a12", "skin": "#c98f68", "beard": 1}, [("neutral", "hips", {}), ("worried", "down", {}), ("worried", "hips", {})]),
 "skip": ({**W, "hairStyle": "short", "hair": "#3a2a1a", "skin": "#eec0a0"}, [("happy", "point", {}), ("smug", "hips", {}), ("happy", "cheer", {}), ("smug", "cross", {})]),
 "kid1": ({**KID, "hair": "#c9a35a", "hairStyle": "short"}, [("worried", "run", {"hold": [["batup"]]}), ("worried", "down", {"hold": [["bat"]]}), ("happy", "cheer", {}), ("happy", "down", {"hold": [["bat"]]})]),
 "kid2": ({**KID, "hair": "#2a1a12", "hairStyle": "curly", "skin": "#c98f68"}, [("worried", "run", {"hold": [["batup"]]}), ("worried", "down", {"hold": [["bat"]]}), ("happy", "cheer", {}), ("happy", "down", {"hold": [["bat"]]})]),
 "kid3": ({**KID, "hair": "#b5562a", "hat": "h_floppyhat"}, [("worried", "run", {"hold": [["batup"]]}), ("worried", "down", {"hold": [["bat"]]}), ("happy", "cheer", {}), ("happy", "down", {"hold": [["bat"]]})]),
}
JS = """(a)=>{const out=[];for(let f=0;f<a.n;f++){const c=document.createElement('canvas');c.width=420;c.height=520;const e=c.getContext('2d');e.imageSmoothingEnabled=false;
const ch=Object.assign({},CHARS['you'],a.o);const o=ctx;ctx=e;try{drawChar(ch,210,505,6,Object.assign({t:f/30,pose:a.pose,face:a.face},a.f))}finally{ctx=o}
out.push(c.toDataURL('image/png').split(',')[1])}return out}"""
async def main():
    from pcc_rig.record import async_playwright, boot, adv
    async with async_playwright() as p:
        b, pg, errs = await boot(p); await adv(pg, 500)
        for cid, (o, fr) in CAST.items():
            for j, (face, pose, f) in enumerate(fr):
                for k, d in enumerate(await pg.evaluate(JS, {"o": o, "face": face, "pose": pose, "f": f, "n": 30})): open(f"{OUT}{cid}-{j}-{k:02d}.png", "wb").write(base64.b64decode(d))
        await b.close()
    from PIL import Image
    s = Image.new("RGBA", (420 * 7, 520 * len(CAST)), (120, 160, 200, 255))
    for r, c in enumerate(CAST):
        for j in range(len(CAST[c][1])): s.alpha_composite(Image.open(f"{OUT}{c}-{j}-00.png").convert("RGBA"), (420 * j, 520 * r))
    s.resize((980, 173 * len(CAST))).convert("RGB").save("/tmp/rig/chars3.png")
asyncio.run(main())

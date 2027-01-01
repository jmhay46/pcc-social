# 29 Dec 2026: characters for the maths and lunch shorts, drawn by the game's own drawChar; f = extra draw options (what they hold)
import sys, os, asyncio, base64; sys.path.insert(0, "/home/claude/pcc-social/rig")
OUT = "/tmp/rig/crowd/"
W = {"shirt": "#f4f4f0", "stripe": "#20202a", "pants": "#f4f4f0", "long": 1}
A = {"shirt": "#f4f4f0", "stripe": "#1e6b3a", "pants": "#f4f4f0", "long": 1}
G = "#1e5a34"
AU = {"shirt": "#f2c200", "stripe": "#1e6b3a", "pants": "#1e6b3a"}
CAST = {
 "dave": ({**AU, "hairStyle": "short", "hair": "#7a4a24", "skin": "#eec0a0"}, [("worried", "cheer", {}), ("neutral", "down", {}), ("happy", "cheer", {}), ("worried", "wave", {})]),
 "gran": ({"shirt": "#8a5aa8", "pants": "#5a5468", "long": 1, "hairStyle": "curly", "hair": "#e4e4e4", "skin": "#f0c8b0"}, [("neutral", "gloves", {}), ("worried", "gloves", {}), ("angry", "hips", {})]),
 "dad": ({"shirt": "#1e6b3a", "stripe": "#f2c200", "pants": "#3b3748", "beard": 1, "hair": "#5a3a22", "big": 1}, [("worried", "down", {}), ("angry", "point", {}), ("happy", "cheer", {}), ("worried", "onhead", {})]),
 "kidf": ({"kid": 1, **AU, "hair": "#c9a35a", "hairStyle": "short"}, [("worried", "onhead", {}), ("happy", "cheer", {}), ("worried", "down", {})]),
 "pizza": ({"shirt": "#c8323a", "pants": "#26262e", "cap": "#c8323a", "long": 1, "hair": "#2a1a12", "skin": "#c98f68"}, [("happy", "carry", {}), ("worried", "carry", {})]),
 "me": ({"shirt": "#7fa6d8", "stripe": "#ffffff", "pants": "#7fa6d8", "long": 1, "hairStyle": "messy", "hair": "#7a4a24", "skin": "#eec0a0"}, [("worried", "think", {"hold": [["phone"]]}), ("sad", "down", {}), ("smug", "think", {"hold": [["phone"]]})]),
 "mefan": ({**AU, "hairStyle": "messy", "hair": "#7a4a24", "skin": "#eec0a0"}, [("laugh", "cheer", {}), ("worried", "down", {}), ("worried", "onhead", {}), ("happy", "wave", {})]),
 "boss": ({"suit": 1, "shirt": "#34405e", "tie": "#c24a3e", "pants": "#34405e", "hair": "#b8b8b8", "beard": 1, "big": 1, "skin": "#eea58a"}, [("neutral", "think", {"hold": [["phone"]]}), ("laugh", "cheer", {}), ("worried", "down", {}), ("worried", "wave", {})]),
 "pat": ({**A, "hairStyle": "short", "hair": "#4a3018", "skin": "#eec0a0"}, [("neutral", "down", {"hold": [["bat"]]}), ("neutral", "hips", {}), ("worried", "down", {}), ("happy", "down", {"hold": [["bat"]]}), ("neutral", "cheer", {}), ("smug", "cheer", {})]),
 "coach": ({"shirt": "#1e6b3a", "stripe": "#f2c200", "pants": "#26262e", "long": 1, "cap": "#1e5a34", "hair": "#8a8a8a", "skin": "#eea58a"}, [("worried", "point", {}), ("neutral", "hips", {}), ("happy", "clap", {})]),
 "tm1": ({**A, "cap": G, "hair": "#c9a35a", "skin": "#eec0a0"}, [("happy", "cheer", {}), ("happy", "wave", {}), ("worried", "down", {})]),
 "tm2": ({**A, "cap": G, "hair": "#5a3a22", "beard": 1, "skin": "#f0b79c"}, [("happy", "wave", {}), ("happy", "cheer", {}), ("worried", "down", {})]),
 "tm3": ({**A, "cap": G, "hair": "#2a1a12", "skin": "#eec0a0"}, [("laugh", "cheer", {}), ("happy", "wave", {}), ("worried", "down", {})]),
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
    s = Image.new("RGBA", (420 * 6, 520 * len(CAST)), (120, 160, 200, 255))
    for r, c in enumerate(CAST):
        for j in range(len(CAST[c][1])): s.alpha_composite(Image.open(f"{OUT}{c}-{j}-00.png").convert("RGBA"), (420 * j, 520 * r))
    s.resize((1080, 223 * len(CAST) // 1)).convert("RGB").resize((900, 186 * len(CAST))).save("/tmp/rig/chars4.png")
asyncio.run(main())

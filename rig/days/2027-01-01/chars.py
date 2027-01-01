# 29 Dec 2026: characters for the maths and lunch shorts, drawn by the game's own drawChar; f = extra draw options (what they hold)
import sys, os, asyncio, base64; sys.path.insert(0, "/home/claude/pcc-social/rig")
OUT = "/tmp/rig/crowd/"
W = {"shirt": "#f4f4f0", "stripe": "#20202a", "pants": "#f4f4f0", "long": 1}
A = {"shirt": "#f4f4f0", "stripe": "#1e6b3a", "pants": "#f4f4f0", "long": 1}
G = "#1e5a34"
AU = {"shirt": "#f2c200", "stripe": "#1e6b3a", "pants": "#1e6b3a"}
CAST = {
 "infan": ({"shirt": "#2350a8", "stripe": "#f28c28", "pants": "#2350a8", "hairStyle": "short", "hair": "#1a1410", "skin": "#b07a52"}, [("happy", "cheer", {}), ("worried", "think", {}), ("laugh", "cheer", {}), ("smug", "hips", {}), ("neutral", "point", {})]),
 "inmum": ({"shirt": "#c2185b", "stripe": "#f2c200", "pants": "#c2185b", "long": 1, "hairStyle": "long", "hair": "#1a1410", "skin": "#a8744e"}, [("neutral", "hips", {}), ("smug", "point", {}), ("laugh", "clap", {})]),
 "engfan": ({"shirt": "#1c2a5a", "stripe": "#c8323a", "pants": "#3b3748", "hairStyle": "messy", "hair": "#c0662a", "skin": "#f2c8b0", "freckles": 1}, [("happy", "cheer", {}), ("worried", "onhead", {}), ("smug", "point", {}), ("neutral", "think", {}), ("sad", "down", {})]),
 "engmate": ({"shirt": "#f4f4f0", "stripe": "#1c2a5a", "pants": "#3b3748", "beard": 1, "hair": "#5a3a22", "skin": "#eec0a0", "big": 1}, [("laugh", "clap", {}), ("worried", "down", {}), ("smug", "point", {})]),
 "batkid": ({"kid": 1, "shirt": "#c83a32", "pants": "#3a3a44", "hairStyle": "messy", "hair": "#6a3a1a", "skin": "#eec0a0"}, [("smug", "down", {"hold": [["bat"]]}), ("neutral", "hips", {"hold": [["bat"]]}), ("smug", "point", {}), ("happy", "cheer", {})]),
 "lachy": ({"kid": 1, "shirt": "#3a8a4a", "pants": "#e8e8e0", "hairStyle": "short", "hair": "#d8b060", "skin": "#f0c8a8"}, [("happy", "cheer", {}), ("angry", "point", {}), ("angry", "hips", {}), ("neutral", "down", {})]),
 "uncle": ({"shirt": "#4a8a4a", "stripe": "#f4f4f0", "pants": "#34508a", "sunhat": "#e8d8a0", "beard": 1, "big": 1, "hair": "#5a3a22", "skin": "#e8b090"}, [("smug", "down", {"hold": [["bat"]]}), ("neutral", "hips", {"hold": [["bat"]]}), ("happy", "cheer", {}), ("smug", "point", {})]),
 "cousin": ({"kid": 1, "shirt": "#e8507a", "pants": "#3a5a9a", "hairStyle": "long", "hair": "#6a3a1a", "skin": "#eec0a0"}, [("happy", "cheer", {}), ("angry", "point", {}), ("angry", "hips", {}), ("laugh", "clap", {})]),
 "nan": ({"shirt": "#8a5aa8", "pants": "#5a5468", "long": 1, "hairStyle": "curly", "hair": "#e4e4e4", "skin": "#f0c8b0"}, [("neutral", "gloves", {}), ("worried", "gloves", {}), ("angry", "hips", {}), ("laugh", "clap", {})]),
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
    s.resize((1080, 223 * len(CAST) // 1)).convert("RGB").resize((900, 186 * len(CAST))).save("/tmp/rig/chars-ny.png")
asyncio.run(main())

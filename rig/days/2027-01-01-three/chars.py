# 29 Dec 2026: characters for the maths and lunch shorts, drawn by the game's own drawChar; f = extra draw options (what they hold)
import sys, os, asyncio, base64; sys.path.insert(0, "/home/claude/pcc-social/rig")
OUT = "/tmp/rig/crowd/"
W = {"shirt": "#f4f4f0", "stripe": "#20202a", "pants": "#f4f4f0", "long": 1}
A = {"shirt": "#f4f4f0", "stripe": "#1e6b3a", "pants": "#f4f4f0", "long": 1}
G = "#1e5a34"
AU = {"shirt": "#f2c200", "stripe": "#1e6b3a", "pants": "#1e6b3a"}
CLUB = {"shirt": "#f4f4f0", "stripe": "#8a2432", "pants": "#f4f4f0", "long": 1}
CAP = "#8a2432"
CAST = {
 "sums": ({"skin": "#eea58a", "shirt": "#f2c200", "stripe": "#1e6b3a", "pants": "#1e6b3a", "hairStyle": "short", "hair": "#c9a35a", "big": 1},
          [("neutral", "point", {}), ("smug", "cross", {}), ("happy", "cheer", {}), ("worried", "down", {}), ("smug", "point", {}), ("worried", "onhead", {})]),
 # who's umpiring?
 "capbat": ({**CLUB, "helmet": "#8a2432", "hair": "#17110e", "skin": "#7a4c32", "big": 1}, [("angry", "hips", {}), ("angry", "point", {"hold": [["batunder"]]}), ("angry", "down", {"hold": [["bat"]]}), ("worried", "onhead", {})]),
 "walker": ({"kid": 1, "shirt": "#f8f8f4", "stripe": "#d8d8d0", "pants": "#26262e", "long": 1, "hat": "h_floppyhat", "hairStyle": "messy", "hair": "#7a4a24", "skin": "#eec0a0"}, [("worried", "walk", {}), ("neutral", "walk", {}), ("smug", "walk", {}), ("smug", "hips", {})]),
 "capt": ({**CLUB, "hairStyle": "short", "hair": "#17110e", "skin": "#7a4c32", "beard": 1, "big": 1}, [("neutral", "hips", {}), ("angry", "point", {}), ("smug", "hips", {}), ("angry", "hips", {}), ("angry", "down", {"hold": [["bat"]]}), ("worried", "down", {"hold": [["bat"]]})]),
 "cl1": ({**CLUB, "cap": CAP, "hair": "#c9a35a", "skin": "#eec0a0"}, [("neutral", "down", {}), ("worried", "think", {"hold": [["phone"]]}), ("laugh", "point", {}), ("worried", "onhead", {})]),
 "cl2": ({**CLUB, "hairStyle": "curly", "hair": "#2a1a12", "skin": "#c98f68"}, [("neutral", "down", {}), ("neutral", "think", {}), ("laugh", "clap", {}), ("worried", "onhead", {})]),
 "cl3": ({**CLUB, "hat": "h_floppyhat", "hair": "#b5562a", "skin": "#f2c8b0", "freckles": 1}, [("neutral", "down", {}), ("worried", "gloves", {}), ("laugh", "cheer", {}), ("worried", "onhead", {})]),
 "umpkid": ({**CLUB, "kid": 1, "hairStyle": "messy", "hair": "#7a4a24", "skin": "#eec0a0"}, [("neutral", "down", {}), ("worried", "down", {}), ("happy", "wave", {})]),
 "ump": ({"kid": 1, "shirt": "#f8f8f4", "stripe": "#d8d8d0", "pants": "#26262e", "long": 1, "hat": "h_floppyhat", "hairStyle": "messy", "hair": "#7a4a24", "skin": "#eec0a0"}, [("neutral", "down", {}), ("worried", "down", {}), ("worried", "onhead", {}), ("worried", "umpout", {}), ("worried", "cheer", {}), ("worried", "wave", {}), ("worried", "point", {})]),
 "keep": ({"shirt": "#22408a", "stripe": "#f4f4f0", "pants": "#f4f4f0", "long": 1, "cap": "#22408a", "hair": "#5a3a22", "skin": "#eec0a0"}, [("happy", "cheer", {}), ("angry", "cheer", {}), ("laugh", "clap", {})]),
 "slp": ({"shirt": "#f4f4f0", "stripe": "#22408a", "pants": "#f4f4f0", "long": 1, "cap": "#22408a", "hair": "#2a1a12", "skin": "#c98f68"}, [("happy", "cheer", {}), ("angry", "cheer", {}), ("laugh", "clap", {})]),
 # choose your batting partner
 "slog": ({"shirt": "#8a2432", "stripe": "#e8c060", "pants": "#8a2432", "long": 1, "helmet": "#8a2432", "hair": "#b5562a", "skin": "#f0a48c", "beard": 1, "big": 1}, [("happy", "down", {"hold": [["bat"]]}), ("smug", "wave", {"hold": [["batup"]]}), ("laugh", "cheer", {"hold": [["batup"]]}), ("worried", "down", {"hold": [["bat"]]})]),
 "blok": ({"shirt": "#8a2432", "stripe": "#e8c060", "pants": "#8a2432", "long": 1, "helmet": "#8a2432", "hair": "#e4e4e4", "skin": "#eec0a0", "beard": 6}, [("neutral", "down", {"hold": [["bat"]]}), ("neutral", "hips", {}), ("smug", "down", {"hold": [["bat"]]}), ("neutral", "cross", {})]),
 "yesno": ({"shirt": "#8a2432", "stripe": "#e8c060", "pants": "#8a2432", "long": 1, "helmet": "#8a2432", "hair": "#2a1a12", "skin": "#c98f68"}, [("worried", "run", {"hold": [["batup"]]}), ("happy", "wave", {"hold": [["bat"]]}), ("worried", "cheer", {"hold": [["batup"]]}), ("worried", "onhead", {})]),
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
    s.resize((1080, 223 * len(CAST) // 1)).convert("RGB").resize((900, 186 * len(CAST))).save("/tmp/rig/chars-three.png")
asyncio.run(main())

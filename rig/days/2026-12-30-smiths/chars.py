# 30 Dec 2026: the two Smiths, drawn by the game's own drawChar; f = extra draw options (what they hold)
import sys, os, asyncio, base64; sys.path.insert(0, "/home/claude/pcc-social/rig")
OUT = "/tmp/rig/crowd/"
W = {"shirt": "#f4f4f0", "stripe": "#20202a", "pants": "#f4f4f0", "long": 1}
A = {"shirt": "#f4f4f0", "stripe": "#1e6b3a", "pants": "#f4f4f0", "long": 1}
G = "#1e5a34"
AU = {"shirt": "#f2c200", "stripe": "#1e6b3a", "pants": "#1e6b3a"}
CAST = {
 "steve": ({**A, "cap": G, "hairStyle": "short", "hair": "#b98a4e", "skin": "#eec0a0"}, [("neutral", "down", {"hold": [["bat"]]}), ("happy", "wave", {"hold": [["bat"]]}), ("smug", "cross", {}), ("worried", "down", {"hold": [["bat"]]}), ("happy", "cheer", {})]),
 "nathan": ({**W, "cap": "#20202a", "hairStyle": "short", "hair": "#6a4426", "skin": "#eec0a0"}, [("neutral", "down", {"hold": [["ball"]]}), ("happy", "wave", {"hold": [["ball"]]}), ("smug", "cross", {}), ("worried", "down", {}), ("happy", "cheer", {})]),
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
    s.resize((1080, 223 * len(CAST) // 1)).convert("RGB").resize((900, 186 * len(CAST))).save("/tmp/rig/chars-smiths.png")
asyncio.run(main())

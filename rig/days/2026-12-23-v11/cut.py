# 18 Dec 2026: copy of 17 Dec cut.py; the box opens full size and only its second line types on.
# 16 Dec 2026: copy of 15 Dec wide cut.py.
# 14 Dec 2026: shared edit driver built on template_v9's look.
# Sixes go to the game's field view, which has no empty space (template rule: no panel there), so the dialog
# box and tag show only in the batting view and fade (4 frames) out and back in around the field view;
# 'res' = the field view's result call (SIX!), held at real speed before the end card; hidden too (the only
# space under the ground there is below the safe area). When they come back the dialog steps from the previous message to the new one, it never re-opens.
import sys, os
sys.path.insert(0, "/home/claude/pcc-social/rig")
from pcc_rig import edit as E, music as M, style as S
OUT = "/home/claude/pcc-social/videos/"; CX = E.W / 2; INK = E.INK; GOLD = (232, 182, 40)
CARD_CY = 860; INTRO = []; INTRO_CY = 900; NOTAG_TOP = 1340; CARD_N = 92; TAG_CY = 1308; RES_DY = 130; KW = dict(pad=16); TR = 8; FADE = 4


def build(segs, TL, tag_text, card, seed, name, sfx=(), sheet_at=None):
    """segs: list of (frames, view) with view 'bat' or 'field'; TL: [(frame, lines)] in whole-video frames.
    card: (head, sub, head_col). Returns nothing; renders or writes a contact sheet."""
    flat = []; starts = []
    for fr_, view in segs:
        starts.append(len(flat)); flat += [(f, view) for f in fr_]
    END = len(flat); N = END + CARD_N
    TAG = E.panel([(tag_text, 42, GOLD)], bg=INK, pad=18) if tag_text else None
    TOP = (TAG_CY + (TAG.height - 12) / 2 + 2) if TAG else NOTAG_TOP
    OUTRO = isinstance(card, list)   # 18 Dec pivot: a plain closing line over the dimmed last frame, no call to action
    CARD = None if OUTRO else [E.cta_card(card[0], card[1], "PIXELCRICKETCLUB.COM", "FREE. NO DOWNLOAD. PHONE OR LAPTOP.", head_col=card[2], reveal=r) for r in range(5)]
    views = [v for _, v in flat]
    def alpha(i):          # 1 in batting view, fading 4 frames either side of field view
        if i >= END: return 0
        d = min((abs(i - j) for j in range(max(0, i - FADE), min(END, i + FADE + 1)) if views[j] in ('field', 'res', 'intro')), default=99)
        if views[i] in ('field', 'res', 'intro'): return 0
        return 1.0 if d > FADE else d / (FADE + 1)
    _wc = {}
    def widen(spec):
        key = tuple(spec)
        if key in _wc or not TAG: return _wc.get(key, spec)
        sp = list(spec); n = 0
        while E.panel(sp, **KW).width < TAG.width and n < 40:
            n += 1; sp = [(' ' * n + t + ' ' * n, z, c) for t, z, c in spec]
        if E.panel(sp, **KW).width > TAG.width + 8 and n: n -= 1; sp = [(' ' * n + t + ' ' * n, z, c) for t, z, c in spec]
        _wc[key] = sp; return sp
    def seg_of(i): return max(k for k, s in enumerate(starts) if s <= i)
    def draw(i):
        if i >= END:
            g = E.fr(*flat[-1][0]).convert("RGB"); k = i - END
            dim = E.Image.new("RGB", g.size, (12, 10, 18)); g = E.Image.blend(g, dim, [0.2, 0.38, 0.52, 0.6][min(k, 3)])
            if OUTRO:
                o = E.panel(card, chars=len(card[0][0]) + max(0, k - 2) * 2, **KW); E.paste(g, o, CX, CARD_CY); return g
            if k < 4:
                t = [0.3, 0.62, 0.86, 1.0][k]; c = CARD[1]
                o = c.resize((max(1, int(c.width * t)), max(1, int(c.height * (0.5 + 0.5 * t)))), E.Image.NEAREST)
            else:
                o = CARD[min(4, 2 + (k - 4) // 4)]
            E.paste(g, o, CX, CARD_CY); return g
        g = E.fr(*flat[i][0]).convert("RGB")
        si = seg_of(i); k = i - starts[si]
        if flat[i][1] == 'intro':   # 23 Dec (v1.1 announcement): an opening card over the dimmed game, grows in over 4 frames
            dim = E.Image.new("RGB", g.size, (12, 10, 18)); g = E.Image.blend(g, dim, [0.2, 0.38, 0.52, 0.6][min(k, 3)])
            o = E.panel(INTRO, **KW); t = [0.3, 0.62, 0.86, 1.0][min(k, 3)]
            if t < 1: o = o.resize((max(1, int(o.width * t)), max(1, int(o.height * (0.5 + 0.5 * t)))), E.Image.NEAREST)
            E.paste(g, o, CX, INTRO_CY); return g
        # soft 8-frame blend across a cut between two different clips
        if si > 0 and k < TR // 2 and flat[starts[si] - 1][0][0] != flat[i][0][0]:
            g = E.Image.blend(E.fr(*flat[starts[si] - 1][0]).convert("RGB"), g, 0.5 + (k + 1) / TR)
        nxt = starts[si + 1] if si + 1 < len(starts) else None
        if nxt and nxt - i <= TR // 2 and flat[nxt][0][0] != flat[i][0][0]:
            j = TR // 2 - (nxt - i) + 1; g = E.Image.blend(g, E.fr(*flat[nxt][0]).convert("RGB"), j / TR)
        a = alpha(i)
        if a > 0:
            n = max(j for j, (s, _) in enumerate(TL) if s <= i); s, spec = TL[n]
            o = E.panel(spec, chars=len(spec[0][0]) + 2 * max(0, i - s - 2), minw=(TAG.width - 24) if TAG else 0, **KW)   # 23 Dec QA: as wide as the tag   # 18 Dec: box and first line are there at once, the second line types on at 1 character a frame
            layer = E.Image.new("RGBA", g.size, (0, 0, 0, 0))
            dy = RES_DY if flat[i][1] == 'res' else 0       # result screen of the field view: empty space lower down
            E.paste(layer, o, CX, TOP + dy + o.height / 2); TAG and E.paste(layer, TAG, CX, TAG_CY + dy)
            if a < 1: layer.putalpha(layer.getchannel("A").point(lambda v: int(v * a)))
            g = g.convert("RGBA"); g.alpha_composite(layer); g = g.convert("RGB")
        return g
    if sheet_at is not None:
        E.sheet(N, draw, sheet_at(N), f"/tmp/{name}_sheet.png"); print(N, N / 30); return
    path, info = M.chiptune(seed); print("music", info)
    mix = E.Mix(N); E.music_bed(mix, path, N, vol=0.7)
    for f, nm, gain in sfx:
        p = M.sfx(nm)
        if os.path.exists(p): mix.put(E.load_wav(p), f, gain)
    E.render(OUT + name + ".mp4", N, draw, mix)

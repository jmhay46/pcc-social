import subprocess, glob, os, sys, json, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
ENC = ['-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', '30', '-an']
U = '/mnt/user-data/uploads/'
INK = (22, 20, 28); CREAM = (247, 242, 224)
FONT = '/home/claude/ep6/jersey15.ttf'
VER = sys.argv[1]            # 'text' or 'voice'
OUT = f'/home/claude/ep6/{VER}'; os.makedirs(OUT, exist_ok=True)

def src(i): return U + 'ScreenRecording_12-27-2026_1-37-13_am_1_1.mp4'
def run(cmd):
    r = subprocess.run(cmd, capture_output=True)
    if r.returncode: print(r.stderr.decode()[-1500:]); raise SystemExit(1)

def caption(text, path, size=81):
    f = ImageFont.truetype(FONT, size)
    lines = []
    for chunk in text.split('|'):
        cur = ''
        for w in chunk.split():
            t = (cur + ' ' + w).strip()
            if f.getlength(t) > 900 and cur: lines.append(cur); cur = w
            else: cur = t
        lines.append(cur)
    tw = int(max(f.getlength(l) for l in lines)); lh = int(size * 0.96)
    bw, bh = tw + 80, lh * len(lines) + 46
    im = Image.new('RGBA', (bw + 12, bh + 12), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([12, 12, bw + 11, bh + 11], fill=INK + (255,))
    d.rectangle([0, 0, bw - 1, bh - 1], fill=INK + (255,))
    d.rectangle([9, 9, bw - 10, bh - 10], fill=CREAM + (255,))
    for k, l in enumerate(lines):
        d.text(((bw - f.getlength(l)) / 2, 17 + k * lh), l, font=f, fill=INK + (255,))
    im.save(path); return im.size

FACE = ["....KKKKK....", "..KKYYYYYKK..", ".KYYYYYYYYBK.", ".KYYYYYYYBBK.", "KYYKYYYKYBBBK", "KYKYKYKYKYBYK", "KYYYYYYYYYYYK",
        "KYKKKKKKKKKYK", "KYKWWWWWWWKYK", ".KYKWWWWWKYK.", ".KYYKKKKKYYK.", "..KKYYYYYKK..", "....KKKKK...."]
def face(px=4):
    col = {'K': INK + (255,), 'Y': (255, 215, 64, 255), 'B': (92, 184, 255, 255), 'W': (255, 253, 242, 255)}
    im = Image.new('RGBA', (13 * px, 13 * px), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for y, row in enumerate(FACE):
        for x, c in enumerate(row):
            if c in col: d.rectangle([x * px, y * px, x * px + px - 1, y * px + px - 1], fill=col[c])
    return im

def note_box(lines, path, size=54):
    f = ImageFont.truetype(FONT, size); fc_ = face(); lh = int(size * 0.96); gap = 14
    ws = [f.getlength(l) for l in lines]; ws[-1] += gap + fc_.width
    tw = int(max(ws)); bw, bh = tw + 80, lh * len(lines) + 46
    im = Image.new('RGBA', (bw + 12, bh + 12), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([12, 12, bw + 11, bh + 11], fill=INK + (255,)); d.rectangle([0, 0, bw - 1, bh - 1], fill=INK + (255,))
    d.rectangle([9, 9, bw - 10, bh - 10], fill=CREAM + (255,))
    for k, l in enumerate(lines):
        x = (bw - ws[k]) / 2; y = 17 + k * lh
        d.text((x, y), l, font=f, fill=INK + (255,))
        if k == len(lines) - 1: im.alpha_composite(fc_, (int(x + f.getlength(l) + gap), y + 6))
    im.save(path); return im.size

# scene: name, parts [(id, ss, to, speed, crop)], caption (text, t0, t1, cy), extra
C = 'crop=1180:2098:0:157,'
V = 'v'
S = [
 dict(n='01_cold', parts=[(V, 45.4, 46.3, 1.0, C), (V, 46.3, 46.9, 0.5, C), (V, 46.9, 49.7, 0.7, C), (V, 49.7, 51.5, 1.0, C)],
      blur=[(128, 96, 170, 188, 6.1), (298, 134, 602, 58, 6.1), (140, 50, 205, 40, 99)],
      note=('GAMEPLAY AND SCRIPT BY THE DEVELOPER|VOICED BY AI FOR PRIVACY AND NERVES', 0.0, 3.2, 1440, 54)),
 dict(n='02_cover', still='cover.png', dur=4.6),
 dict(n='03_toss', parts=[(V, 2.5, 3.6, 1.0, C), (V, 4.8, 7.4, 0.5, C)]),
 dict(n='04_pull', parts=[(V, 18.8, 21.5, 0.6, C)]),
 dict(n='05_six', parts=[(V, 36.5, 42.6, 1.7, C), (V, 45.9, 50.9, 1.7, C)]),
 dict(n='06_cover', parts=[(V, 64.6, 71.2, 1.35, C)]),
 dict(n='07_fours', parts=[(V, 88.2, 94.4, 2.1, C), (V, 97.9, 104.0, 2.1, C), (V, 107.7, 112.9, 2.1, C)]),
 dict(n='08_out', parts=[(V, 115.6, 117.2, 0.6, C), (V, 117.2, 118.3, 0.35, C), (V, 118.3, 121.3, 0.75, C)]),
 dict(n='09_sim', parts=[(V, 122.2, 125.2, 1.4, C), (V, 146.0, 149.2, 1.4, C), (V, 169.5, 172.8, 1.4, C)]),
 dict(n='10_result', parts=[(V, 174.8, 177.0, 0.345, C)], frame=('bg.png', 1082, 960, 330)),
 dict(n='11_table', parts=[(V, 230.4, 234.8, 0.592, C)]),
 dict(n='12_boards', parts=[(V, 205.4, 207.4, 0.44, C), (V, 207.4, 209.0, 1.0, C), (V, 209.0, 211.6, 0.7, C)]),
 dict(n='13_player', parts=[(V, 192.4, 200.6, 0.9, C)]),
 dict(n='14_end', still='end.png', dur=11.4),
]
TR = {'02_cover': 'pop', '03_toss': 'pop', '06_cover': 'ball', '09_sim': 'sky', '11_table': 'dither', '13_player': 'dither', '14_end': 'pop'}

def render_scene(s):
    out = f"{OUT}/{s['n']}.mp4"; tmp = out.replace('.mp4', '.tmp.mp4')
    if 'still' in s:
        run(['ffmpeg', '-v', 'error', '-y', '-framerate', '30', '-i', s['still'], '-vf', f"format=yuv420p,loop=-1:1,trim=duration={s['dur']}"] + ENC + [tmp])
        os.rename(tmp, out); return
    os.chdir('/home/claude/ep6'); cmd = ['ffmpeg', '-v', 'error', '-y']; fc = []; n = len(s['parts'])
    for k, (i, ss, to, sp, crop) in enumerate(s['parts']):
        cmd += ['-ss', str(ss), '-t', str(to - ss), '-i', src(i)]
        fc.append(f"[{k}:v]setpts=(PTS-STARTPTS)/{sp},fps=30,{crop}scale={W}:{H}:flags=lanczos,setsar=1[p{k}]")
    fc.append(''.join(f'[p{k}]' for k in range(n)) + f'concat=n={n}:v=1:a=0' + (f",tpad=stop_mode=clone:stop_duration={s['hold']}" if s.get('hold') else '') + '[v0]')
    cur = 'v0'
    for q, (bx, by, bw, bh, until) in enumerate(s.get('blur') or []):
        fc.append(f"[{cur}]split[a{q}][b{q}];[b{q}]crop={bw}:{bh}:{bx}:{by},scale={max(2, bw // 24)}:{max(2, bh // 24)}:flags=area,scale={bw}:{bh}:flags=neighbor[m{q}];[a{q}][m{q}]overlay={bx}:{by}:enable='lt(t,{until})'[x{q}]"); cur = f'x{q}'
    if s.get('frame'):          # top `keep` px of the page as a bordered panel over a still
        bg, keep, pw, py = s['frame']; cmd += ['-loop', '1', '-framerate', '30', '-i', bg]; n += 1; px = (W - pw) // 2
        fc.append(f"[{cur}]crop={W}:{keep}:0:0,scale={pw}:-2:flags=lanczos,pad=iw+20:ih+20:10:10:0x16141c[pn];[{n - 1}:v]format=yuv420p[bgv];[bgv][pn]overlay={px - 10}:{py}:shortest=1[fr]"); cur = 'fr'
    if s.get('note'):
        text, t0, t1, cy, size = s['note']; p = f"{OUT}/{s['n']}_note.png"; cw, ch = note_box(text.split('|'), p, size)
        cmd += ['-i', p]; n += 1
        fc.append(f"[{cur}][{n - 1}:v]overlay={(W - cw) // 2}:{cy - ch // 2}:enable='between(t,{t0},{t1})'[nt]"); cur = 'nt'
    caps = s.get('caps') or ([s['cap']] if s.get('cap') else [])
    if VER == 'text':
        for j, (text, t0, t1, cy) in enumerate(caps):
            p = f"{OUT}/{s['n']}_cap{j}.png"; cw, ch = caption(text, p)
            cmd += ['-i', p]
            fc.append(f"[{cur}][{n + j}:v]overlay={(W - cw) // 2}:{cy - ch // 2}:enable='between(t,{t0},{t1})'[c{j}]"); cur = f'c{j}'
    cmd += ['-filter_complex', ';'.join(fc), '-map', f'[{cur}]'] + ENC + [tmp]
    run(cmd); os.rename(tmp, out)

def frame(path, last):
    a = ['-sseof', '-0.2'] if last else []
    raw = subprocess.run(['ffmpeg', '-v', 'error'] + a + ['-i', path, '-vf', 'reverse' if last else 'null', '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(H, W, 3)

BAY = np.array([0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5]).reshape(4, 4)
LW, LH = 54, 96                         # logical grid, 20 px blocks
yy, xx = np.mgrid[0:LH, 0:LW]
bay = (BAY[yy % 4, xx % 4] + 0.5) / 16
def up(m): return np.repeat(np.repeat(m, 20, 0), 20, 1)

def trans(kind, A, B, n=10):
    frames = []
    for k in range(1, n + 1):
        t = k / (n + 1); o = A.copy()
        if kind == 'dither':
            m = up(t > bay); o[m] = B[m]
        elif kind == 'pop':
            ss = (xx // 2 * 2) + (LH - yy // 2 * 2) * 0.3; u = (t * (LW + LH * 0.3 + 40) - ss) / 40
            cols = [((u >= 0) & (u < 0.1), (255, 225, 74)), ((u >= 0.1) & (u < 0.42), (255, 120, 178)), ((u >= 0.42) & (u < 0.84), (224, 54, 140)), ((u >= 0.84) & (u < 1), (122, 31, 160))]
            m = up(u >= 1); o[m] = B[m]
            for mm, c in cols: o[up(mm)] = c
        elif kind == 'sky':
            e = int(t * (LH + 16)) // 4 * 4
            m = up(yy < e - 16); o[m] = B[m]
            sky = [(255, 192, 220), (255, 95, 168), (224, 54, 140), (140, 26, 128)]
            for b_ in range(4): o[up((yy >= e - 4 * (b_ + 1)) & (yy < e - 4 * b_))] = sky[b_]
            o[up((yy >= e) & (yy < e + 4) & (bay < 0.5))] = sky[0]
        elif kind == 'ball':
            cx = -8 + t * (LW + 16)
            m = up(xx < cx - 3 - bay * 7); o[m] = B[m]
            bx, by = cx * 20, (48 - np.sin(t * np.pi) * 14) * 20
            Y, X = np.mgrid[0:H, 0:W]; dx, dy = (X - bx) // 20, (Y - by) // 20; d2 = dx * dx + dy * dy
            o[d2 < 30] = (223, 59, 51); o[(d2 < 30) & (dx + dy > 2)] = (158, 21, 28); o[(d2 < 30) & (np.abs(dx + dy) < 1)] = (242, 184, 168)
            o[(d2 >= 22) & (d2 < 30)] = (112, 10, 22)
        elif kind == 'black':
            m = up(t * 1.05 > bay); o[m] = (14, 12, 18)
        frames.append(o)
    return frames

def write_frames(frames, out):
    tmp = out.replace('.mp4', '.tmp.mp4')
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-framerate', '30', '-i', '-'] + ENC + [tmp], stdin=subprocess.PIPE)
    for f in frames: p.stdin.write(np.ascontiguousarray(f).tobytes())
    p.stdin.close(); p.wait(); os.rename(tmp, out)

def dur(path): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path], capture_output=True).stdout)

if __name__ == '__main__':
    only = sys.argv[2:]
    for s in S:
        if only and s['n'] not in only and os.path.exists(f"{OUT}/{s['n']}.mp4"): continue
        render_scene(s); print('scene', s['n'], round(dur(f"{OUT}/{s['n']}.mp4"), 2), flush=True)
    files, starts, t = [], {}, 0.0
    for k, s in enumerate(S):
        p = f"{OUT}/{s['n']}.mp4"
        if s['n'] in TR:
            tp = f"{OUT}/tr_{s['n']}.mp4"
            write_frames(trans(TR[s['n']], frame(f"{OUT}/{S[k-1]['n']}.mp4", True), frame(p, False)), tp)
            files.append(tp); t += dur(tp)
        starts[s['n']] = round(t, 3); files.append(p); t += dur(p)
    endf = frame(files[-1], True)
    tp = f'{OUT}/tr_black.mp4'; write_frames(trans('black', endf, endf, 14) + [np.full((H, W, 3), (14, 12, 18), np.uint8)] * 15, tp)
    files.append(tp); t += dur(tp)
    open(f'{OUT}/list.txt', 'w').write(''.join(f"file '{f}'\n" for f in files))
    run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{OUT}/list.txt', '-c', 'copy', f'{OUT}/video.mp4'])
    json.dump(dict(starts=starts, total=round(t, 3)), open(f'{OUT}/timeline.json', 'w'), indent=1)
    print(json.dumps(starts), 'total', round(t, 2))

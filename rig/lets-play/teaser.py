"""Cut a short teaser from a finished Let's Play episode (23 Dec 2026).

Why: on TikTok our viewers watch about 4 to 5 seconds of a post and a full episode is 90 seconds. A 20 to 25
second teaser made of whole scenes (so every voice line stays intact and in score order) gives the series a
way into the feed; the caption sends people to the full episode on the page.

  python3 teaser.py ../../videos/2026-12-23-lets-play-ep1.mp4 ep1/timeline.json out.mp4 01_cold 07_six 09_six2 13_defeat

Scenes are named as in build.py's scene list and are kept in the order given (keep them in episode order: scores
must run in order). Joins are plain cuts. It ends on the series' dithered fade to black. A scene's length is the
gap to the next scene's start in timeline.json, less the 10-frame transition if the next scene has one.
"""
import json, os, subprocess, sys

W, H, FPS = 1080, 1920, 30
TRANS = 10 / FPS      # build.py's transitions are 10 frames and sit before the scene they lead into


def main(video, timeline, out, names, trans_before=("02_cover", "03_setup", "04_walk", "08_noball", "14_goal", "15_end")):
    tl = json.load(open(timeline)); st = tl["starts"]; order = sorted(st, key=st.get)
    parts = []
    for n in names:
        k = order.index(n); a = st[n]
        b = st[order[k + 1]] if k + 1 < len(order) else tl["total"] - (29 / FPS)
        if k + 1 < len(order) and order[k + 1] in trans_before: b -= TRANS
        parts.append((a, b - 0.04))
    total = sum(b - a for a, b in parts); files = []
    for i, (a, b) in enumerate(parts):          # one part at a time (light on memory), then joined without re-encoding
        d = b - a; last = i == len(parts) - 1; p = f"{out}.part{i}.mp4"; files.append(p)
        vf = "fps=30,setsar=1" + (f",tpad=stop_mode=clone:stop_duration=0.5,fade=t=out:st={d - 0.45:.3f}:d=0.45" if last else "")
        af = f"afade=t=in:d=0.03,afade=t=out:st={d - 0.05:.3f}:d=0.05" if not last else f"afade=t=in:d=0.03,apad=pad_dur=0.5,afade=t=out:st={d - 0.6:.3f}:d=1.0"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.3f}", "-t", f"{d:.3f}", "-i", video, "-vf", vf, "-af", af,
                        "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", "30", "-threads", "2",
                        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", p], check=True)
    lst = out + ".txt"; open(lst, "w").write("".join(f"file '{os.path.abspath(f)}'\n" for f in files))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", "-movflags", "+faststart", out], check=True)
    for f in files + [lst]: os.remove(f)
    print(out, round(total + 0.5, 1), "s", [(round(a, 2), round(b, 2)) for a, b in parts])


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:])

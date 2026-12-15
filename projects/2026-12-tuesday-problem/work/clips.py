#!/usr/bin/env python3
"""Cut-downs of the 41 s short for TikTok and Snapchat ads. Run after short.py.

Each clip = ranges of the short's timeline (picture without captions + final mix), then the short's last
2.3 s (end card, "Let's build yours.", horn) unless the clip already ends there. Captions are re-laid for the
platform's safe zone (TikTok: buttons down the right side), and clips that start mid-story get a hook line.
Plan, scripts and post captions: ../CLIPS-TIKTOK-SNAP.md."""
import os, re, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
SEG, G, AUD = f"{HERE}/seg", f"{HERE}/gfx", f"{HERE}/audio"
OUT = f"{HERE}/../export/clips"; T = f"{SEG}/ctmp"; os.makedirs(OUT, exist_ok=True); os.makedirs(T, exist_ok=True)
PIC, MIX, ASS = f"{SEG}/short_picture.mp4", f"{AUD}/short_mix.wav", f"{HERE}/captions_short.ass"
END = (39.067, 41.4)          # end card from "Let's build yours." to the end of the short (horn, fade)
LT = (20.71, 23.56)           # name tag "Austin / Data analyst" in the short's timeline

def fr(t):  # snap to a frame
    return round(t * 30) / 30

CLIPS = {
 "snap-ad_10s": dict(segs=[(0.0, 1.467), (7.49, 13.95), END], hook=None, drop_txt=[], margins=(90, 90)),
 "tiktok-1_the-monday-guess": dict(segs=[(0.0, 13.95), END], hook=None, drop_txt=[], margins=(100, 170)),
 "tiktok-2_until-it-doesnt": dict(segs=[(13.95, 27.71), END], hook=("How most fuel quotes get made:", 0.0, 2.4),
                                  drop_txt=[], margins=(100, 170)),
 "tiktok-3_see-whats-coming": dict(segs=[(27.71, 41.4)], hook=("A fuel forecast that tells you how sure it is", 0.0, 3.3),
                                   drop_txt=["See what's coming."], margins=(100, 170)),
}

def ff(*a):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)

def ts(t):
    h, r = divmod(t, 3600); m, s = divmod(r, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"

def pt(s):
    h, m, sec = s.split(":"); return int(h) * 3600 + int(m) * 60 + float(sec)

src = open(ASS).read()
head, events = src.split("[Events]")
ev = [l for l in events.splitlines() if l.startswith("Dialogue:")]

for name, c in CLIPS.items():
    segs = [(fr(a), fr(b)) for a, b in c["segs"]]
    # picture + audio per range (hard cuts; 60 ms audio fades so joins do not click)
    vparts, aparts, off, mapping = [], [], 0.0, []
    for k, (a, b) in enumerate(segs):
        d = round(b - a, 3)
        v, au = f"{T}/{name}_{k}.mp4", f"{T}/{name}_{k}.wav"
        ff("-ss", str(a), "-t", str(d), "-i", PIC, "-r", "30", "-pix_fmt", "yuv420p", "-c:v", "libx264", "-crf", "17", "-an", v)
        ff("-ss", str(a), "-t", str(d), "-i", MIX, "-af", f"afade=t=in:d=0.06,afade=t=out:st={max(0, d - 0.06)}:d=0.06", au)
        vparts.append(v); aparts.append(au); mapping.append((a, b, off)); off += d
    total = round(off, 3)
    open(f"{T}/{name}_v.txt", "w").writelines(f"file '{p}'\n" for p in vparts)
    open(f"{T}/{name}_a.txt", "w").writelines(f"file '{p}'\n" for p in aparts)

    # captions: keep each event's visible part inside the kept ranges, shifted to clip time
    L, R = c["margins"]
    hd = re.sub(r"(Style: Cap,[^\n]*?,3,14,0,2,)\d+,\d+,(\d+),1", rf"\g<1>{L},{R},\2,1", head)
    hd = re.sub(r"(Style: Txt,[^\n]*?,3,18,0,7,)\d+,\d+,(\d+),1", rf"\g<1>70,{R},\2,1", hd)
    hd = hd.replace("[V4+ Styles]\n", "[V4+ Styles]\n").rstrip("\n") + \
        "\nStyle: Hook,Inter Display,64,&H00E1ECF4,&H00E1ECF4,&H00263A5A,&H00263A5A,-1,0,0,0,100,100,0,0,3,20,0,8,%d,%d,300,1\n\n" % (L, R)
    out_ev = []
    for l in ev:
        f = l.split(",", 9); s, e, style, text = pt(f[1]), pt(f[2]), f[3], f[9]
        if style == "Txt" and any(x in text for x in c["drop_txt"]): continue
        for a, b, o in mapping:
            s2, e2 = max(s, a), min(e, b)
            if e2 - s2 >= 0.15:
                f2 = f[:]; f2[1], f2[2] = ts(s2 - a + o), ts(e2 - a + o); out_ev.append(",".join(f2))
    if c["hook"]:
        text, s, e = c["hook"]
        out_ev.append(f"Dialogue: 3,{ts(s)},{ts(e)},Hook,,0,0,0,,{{\\fad(0,200)}}{text}")
    ass_path = f"{T}/{name}.ass"
    open(ass_path, "w").write(hd + "[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n" + "\n".join(out_ev) + "\n")

    # name tag where the clip includes the narrator's introduction
    lt = [(max(a, LT[0]) - a + o, min(b, LT[1]) - a + o) for a, b, o in mapping if min(b, LT[1]) - max(a, LT[0]) > 0.3]
    fl = "[0]null[base]"
    if lt:
        s, e = lt[0]
        fl = (f"[1]crop=340:240:75:720,format=rgba,fade=in:st={s}:d=0.25:alpha=1,fade=out:st={e - 0.25}:d=0.25:alpha=1[lt];"
              f"[0][lt]overlay=60:200:enable='between(t,{s},{e})':shortest=1[base]")
    out = f"{OUT}/tuesday-problem_{name}_9x16.mp4"
    ff("-f", "concat", "-safe", "0", "-i", f"{T}/{name}_v.txt", "-loop", "1", "-framerate", "30", "-i", f"{G}/lowerthird.png",
       "-f", "concat", "-safe", "0", "-i", f"{T}/{name}_a.txt", "-filter_complex", f"{fl};[base]ass={ass_path}[v]",
       "-map", "[v]", "-map", "2:a", "-t", str(total), "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-pix_fmt", "yuv420p",
       "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out)
    print(f"{name}: {total:.2f} s -> {os.path.basename(out)}")

#!/usr/bin/env python3
"""Captions, on-screen text, lower third, sound design and final mix for Video 1B.
Run after build.py. Style values come from docs/VIDEO-STYLE-GUIDE.md."""
import os, subprocess, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
UP = "/root/.claude/uploads/75be6593-20e3-5be7-aca7-273262afa00f"
B_CLIP = f"{UP}/1d59fa2c-IMG_7965.mp4"
SEG, VO, GFX, AUD = f"{HERE}/seg", f"{HERE}/vo", f"{HERE}/gfx", f"{HERE}/audio"
OUT = f"{HERE}/../export"
os.makedirs(AUD, exist_ok=True); os.makedirs(OUT, exist_ok=True)
SR = 48000
TEMPO = 1.08                                   # v2: VO sped up 8 %, pitch kept (atempo)
BEAT_DUR = [10.5, 8.0, 12.8, 10.4, 10.0, 12.8, 11.3, 12.8]
TOTAL = round(sum(BEAT_DUR), 2)

BEAT_START = [round(sum(BEAT_DUR[:i]), 2) for i in range(8)]
VO_OFFSET = [0.6, 0.4, 0.4, 2.4, 0.5, 0.4, 0.5, 0.4]
def g(beat, t):  # beat-local VO time -> global time
    return BEAT_START[beat - 1] + VO_OFFSET[beat - 1] + t / TEMPO

# ---------- captions: phrase chunks with times from script-aligned word timings ----------
CAPS = {
 1: [("If you run trucks,", .13, 1.3), ("you know the feeling.", 1.9, 2.86), ("Monday morning,", 2.88, 4.75),
     ("you're quoting jobs", 4.77, 6.19), ("for next month…", 6.23, 7.6), ("and you're guessing", 8.06, 8.86), ("what *fuel* will cost.", 8.9, 10.0)],
 2: [("Guess low,", .09, 1.3), ("and the job eats your *margin*.", 1.4, 3.6), ("Guess high,", 4.04, 5.1),
     ("and the customer goes", 5.43, 6.49), ("to someone *cheaper*.", 6.53, 7.62)],
 3: [("So most of us", .25, 2.02), ("fall back on *gut feel*,", 2.06, 4.2), ("an old spreadsheet,", 4.96, 6.7),
     ("and whatever the news", 7.17, 8.49), ("said this week.", 8.51, 9.8), ("It works…", 10.14, 11.6), ("until it *doesn't*.", 11.82, 12.84)],
 4: [("I'm *Austin*.", .09, .9), ("I built tools", .95, 1.9), ("that take that guesswork", 1.9, 3.91), ("off your desk.", 3.91, 5.2),
     ("So I built one", 5.46, 6.0), ("for this exact *problem*.", 6.0, 7.92)],
 5: [("It pulls official", .06, 1.1), ("government data", 1.13, 2.14), ("on its own, *every week*.", 2.18, 4.5),
     ("No copying, no pasting.", 4.83, 7.1), ("While you sleep,", 7.37, 8.3), ("it's *already done*.", 8.58, 9.48)],
 6: [("Instead of looking back,", .11, 1.55), ("you see *what's coming*:", 1.67, 3.1), ("where fuel is heading", 3.3, 4.3),
     ("over the next *six months*,", 4.36, 5.9), ("and how sure", 6.09, 6.95), ("the *forecast* is.", 6.97, 8.4),
     ("It even checks", 8.57, 9.25), ("its own past predictions,", 9.31, 11.1), ("so you know", 11.24, 11.78), ("when to *trust* it.", 11.82, 12.74)],
 7: [("Now Monday looks different.", .17, 2.3), ("You quote with *confidence*,", 2.61, 4.6), ("plan fuel ahead,", 4.81, 6.5),
     ("and walk into", 6.9, 7.82), ("every customer call", 8.12, 9.4), ("knowing *your numbers*.", 9.58, 10.82)],
 8: [("This one's built for *freight*.", .11, 2.3), ("Yours could track", 2.6, 3.16), ("your costs, your routes,", 3.16, 4.69),
     ("your customers.", 4.69, 5.9), ("If your business runs", 6.12, 7.18), ("on numbers you can't see coming,", 7.18, 9.2),
     ("send me a *message*.", 9.44, 10.32), ("Let's *build yours*.", 10.32, 11.44)],
}
B = lambda n, t: BEAT_START[n - 1] + t                # beat-local picture time -> global
TXT = [  # (global start, end, text): the script's TXT track
 (B(1, 0.5), B(1, 4.4), "Every Monday, the same question."),
 (B(2, 3.6), B(2, 7.7), "Guess wrong, and the margin's gone."),
 (B(3, 0.9), B(3, 6.4), "Gut feel. Old spreadsheets. Headlines."),
 (B(5, 0.4), B(5, 4.6), "Updates itself every week."),
 (B(6, 0.3), B(6, 3.8), "See what's coming, not just what happened."),
 (B(6, 4.3), B(6, 8.4), "Honest about how sure it is."),
 (B(7, 2.2), B(7, 6.5), "Quote with confidence."),
]
def ts(t):
    h, r = divmod(t, 3600); m, s = divmod(r, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"
CARAMEL, CREAM = r"{\c&H004E9AD6&}", r"{\c&H00E1ECF4&}"
ass = ["[Script Info]", "ScriptType: v4.00+", "PlayResX: 1920", "PlayResY: 1080", "WrapStyle: 0", "",
       "[V4+ Styles]",
       "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
       "Style: Cap,Inter,56,&H00E1ECF4,&H00E1ECF4,&H00141D2B,&H00141D2B,-1,0,0,0,100,100,0,0,3,14,0,2,120,120,70,1",
       "Style: Txt,Inter Display,58,&H00E1ECF4,&H00E1ECF4,&H00263A5A,&H00263A5A,-1,0,0,0,100,100,0,0,3,18,0,7,110,110,96,1",
       "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
for b, chunks in CAPS.items():
    for i, (text, s, e) in enumerate(chunks):
        end = min(e + 0.25, chunks[i + 1][1]) if i + 1 < len(chunks) else e + 0.35
        parts = text.split("*")
        t = "".join((CARAMEL + p + CREAM) if k % 2 else p for k, p in enumerate(parts))
        ass.append(f"Dialogue: 1,{ts(g(b, s))},{ts(g(b, end))},Cap,,0,0,0,,{{\\fad(60,60)}}{t}")
for s, e, text in TXT:
    ass.append(f"Dialogue: 2,{ts(s)},{ts(e)},Txt,,0,0,0,,{{\\fad(220,220)\\move(70,96,110,96,0,280)}}{text}")
open(f"{HERE}/captions.ass", "w").write("\n".join(ass) + "\n")

# ---------- music bed (placeholder, synthesized: replace with a licensed track) ----------
def write_wav(path, x):
    x = np.clip(x, -1, 1); st = (np.stack([x, x], 1) * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())
t = np.arange(int(TOTAL * SR)) / SR
CH = [[110, 130.81, 164.81, 220], [87.31, 110, 130.81, 174.61], [130.81, 164.81, 196, 261.63], [98, 123.47, 146.83, 196]]
pad = np.zeros_like(t)
for k in range(int(TOTAL // 4) + 2):                      # one chord every 4 s, overlapping fades
    st, en = k * 4 - 0.6, k * 4 + 4.6
    m = (t >= max(st, 0)) & (t < min(en, TOTAL)); tt = t[m] - st
    env = np.minimum(1, tt / 1.2) * np.minimum(1, (en - st - tt) / 1.2)
    for f in CH[k % 4]:
        for det in (-0.6, 0.6):
            pad[m] += env * (np.sin(2 * np.pi * (f + det) * t[m]) + 0.25 * np.sin(2 * np.pi * 2 * (f + det) * t[m]))
pad /= np.abs(pad).max()
arp = np.zeros_like(t); step = 60 / 92 / 2                 # eighth notes at 92 bpm, from beat 4
B4, B7, B8 = BEAT_START[3], BEAT_START[6], BEAT_START[7]
for n in range(int((TOTAL - B4) / step)):
    t0 = B4 + n * step; chord = CH[int(t0 // 4) % 4]; f = chord[n % 4] * 2
    m = (t >= t0) & (t < t0 + 0.6); tt = t[m] - t0
    arp[m] += np.exp(-tt * 7) * np.sin(2 * np.pi * f * tt) * (0.6 + 0.4 * np.exp(-tt * 30))
arp /= np.abs(arp).max()
lvl = np.interp(t, [0, 3, B4 - .5, B4 + 1, B7 - .5, B7 + 1.5, B8, TOTAL - 3, TOTAL], [0, .45, .45, .7, .7, 1, 1, .8, 0])
arp_lvl = np.interp(t, [0, B4 - .1, B4 + 1, B7 - .5, B7 + 1.5, TOTAL - 3, TOTAL], [0, 0, .35, .35, .5, .4, 0])
write_wav(f"{AUD}/music_raw.wav", 0.5 * (pad * lvl + arp * arp_lvl))

# ---------- v4: licensed soundtrack replaces the synth bed ----------
# "Dieu N'est Pas Numérique (Violin Ambient Duet Mix)" by Adele Vivari, CC BY 3.0,
# https://www.jamendo.com/track/2323647 (licence in the file's ID3 tags). Credit required in the post.
TRACK = f"{HERE}/music/j2323647.mp3"
if os.path.exists(TRACK):
    B4 = BEAT_START[3]; XF = 1.5
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", TRACK, "-i", TRACK, "-filter_complex",
        f"[0]atrim=0:{B4 + XF},asetpts=PTS-STARTPTS[a];"                       # quiet opening under beats 1-3
        f"[1]atrim=120:{120 + TOTAL - B4 + XF},asetpts=PTS-STARTPTS[b];"      # fuller section from the guide's entrance
        f"[a][b]acrossfade=d={XF}:c1=tri:c2=tri,afade=t=in:d=1.5,afade=t=out:st={TOTAL - 3}:d=3,"
        "loudnorm=I=-19.5:TP=-3:LRA=8,aresample=48000,aformat=channel_layouts=stereo",
        "-t", str(TOTAL), f"{AUD}/music_raw.wav"], check=True)

# ---------- sound effects ----------
def whoosh(d=0.7):
    n = int(d * SR); x = np.random.default_rng(1).standard_normal(n)
    y = np.zeros(n); a = 0
    cut = np.linspace(0.02, 0.35, n) ** 1.2              # rising brightness
    for i in range(n): a += cut[i] * (x[i] - a); y[i] = a
    env = np.sin(np.linspace(0, np.pi, n)) ** 2
    return y * env / np.abs(y * env).max()
def click():
    n = int(0.06 * SR); tt = np.arange(n) / SR
    return np.exp(-tt * 120) * np.sin(2 * np.pi * 2400 * tt)
sfx = np.zeros_like(t)
for at, x, v in [(B4 + 2.6 - 0.35, whoosh(), .5), (BEAT_START[4] - 0.4, whoosh(), .6), (BEAT_START[5] + 4.0 + 1.0, click(), .5)]:
    i = int(at * SR); sfx[i:i + len(x)] += v * x[:len(sfx) - i]
write_wav(f"{AUD}/sfx.wav", sfx)

# ---------- mix ----------
vo_in = []; flt = []
for b in range(1, 9):
    vo_in += ["-i", f"{VO}/n{b}.wav"]  # sped up in the filter below
    ms = int(g(b, 0) * 1000)
    flt.append(f"[{b - 1}]atempo={TEMPO},aformat=channel_layouts=stereo,adelay={ms}|{ms}[v{b}]")
flt.append("".join(f"[v{b}]" for b in range(1, 9)) + f"amix=inputs=8:normalize=0,apad=whole_dur={TOTAL}[vo]")
flt.append("[vo]asplit[vo1][vokey]")
flt.append(f"[8]atrim=0:{B4},afade=t=out:st={B4 - 2}:d=2,volume=9dB,aformat=channel_layouts=stereo,apad=whole_dur={TOTAL}[amb]")
flt.append("[9]aecho=0.8:0.7:60|120:0.3|0.2,lowpass=f=5000,volume=-17dB[mus0]")
flt.append("[mus0][vokey]sidechaincompress=threshold=0.04:ratio=4:attack=40:release=500[mus]")
flt.append("[10]volume=-6dB[fx]")
flt.append("[vo1][amb][mus][fx]amix=inputs=4:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[mix]")
subprocess.run(["ffmpeg", "-v", "error", "-y", *vo_in, "-i", B_CLIP, "-i", f"{AUD}/music_raw.wav", "-i", f"{AUD}/sfx.wav",
                "-filter_complex", ";".join(flt), "-map", "[mix]", "-t", str(TOTAL), f"{AUD}/mix.wav"], check=True)

# ---------- picture + lower third + captions + mix ----------
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{SEG}/picture.mp4", "-loop", "1", "-framerate", "30", "-i", f"{GFX}/lowerthird.png",
                "-i", f"{AUD}/mix.wav", "-filter_complex",
                f"[1]format=rgba,fade=in:st={B4 + .4}:d=0.3:alpha=1,fade=out:st={B4 + 5.6}:d=0.3:alpha=1[lt];"
                f"[0][lt]overlay=0:0:enable='between(t,{B4 + .4},{B4 + 6})':shortest=1,ass={HERE}/captions.ass[v]",
                "-map", "[v]", "-map", "2:a", "-t", str(TOTAL), "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"{OUT}/tuesday-problem_roughcut_v4_16x9.mp4"], check=True)
# small preview for Drive / phone review (< 7 MB)
MASTER = f"{OUT}/tuesday-problem_roughcut_v4_16x9.mp4"; PREV = f"{OUT}/tuesday-problem_roughcut_v4_preview_720p.mp4"
for ps in (1, 2):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", MASTER, "-vf", "scale=1280:720", "-c:v", "libx264", "-b:v", "430k",
                    "-preset", "slow", "-pass", str(ps), "-passlogfile", f"{AUD}/x264", *(["-an", "-f", "null", "/dev/null"] if ps == 1 else
                    ["-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", PREV])], check=True)
print("done", TOTAL)

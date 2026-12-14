#!/usr/bin/env python3
"""Captions, on-screen text, lower third, sound design and final mix for Video 1B.
Run after build.py. Style values come from docs/VIDEO-STYLE-GUIDE.md."""
import os, subprocess, wave, glob
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
UP = "/root/.claude/uploads/75be6593-20e3-5be7-aca7-273262afa00f"
B_CLIP = f"{UP}/1d59fa2c-IMG_7965.mp4"
SEG, VO, GFX, AUD = f"{HERE}/seg", f"{HERE}/vo", f"{HERE}/gfx", f"{HERE}/audio"
OUT = f"{HERE}/../export"
os.makedirs(AUD, exist_ok=True); os.makedirs(OUT, exist_ok=True)
SR = 48000
BED_DB = float(os.environ.get('BED_DB', -7))   # v5: bed raised about 4 dB vs v4 (owner's request), still ducked under the VO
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
 (B(7, 1.0), B(7, 3.35), "Quote with confidence."),   # v5: ends before the Power BI shot (overlapped its header)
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

# ---------- v5 sound: deep ambient bed + playful layer + cartoon SFX (all synthesised, see sound.py) ----------
import sys; sys.path.insert(0, HERE)
import sound as snd
def write_wav(path, x):
    x = np.clip(x, -1, 1)
    if x.ndim == 1: x = np.stack([x, x], 1)
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())
def read_wav(path):
    with wave.open(path) as w:
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768
        return x.reshape(-1, w.getnchannels()).mean(1)
B4, B7, B8 = BEAT_START[3], BEAT_START[6], BEAT_START[7]
bed = snd.ambient_bed(TOTAL, guide_at=B4 + 2.4, lift_at=B7, out_at=B8 + 5.3)
bed += 0.45 * snd.plucks(TOTAL, start=B4 + 2.6, end=B8 + 5.0)          # playful kalimba from the guide's entrance
write_wav(f"{AUD}/music_raw.wav", snd._norm(bed, 0.9))
# v4's violin track (Adele Vivari, CC BY 3.0) is retired: the owner wanted a deep ambient bed instead.

# SFX cue sheet: (global time, sound, gain). Cues on words use g(beat, VO time); cues on cuts use beat starts.
cues = [
 (g(1, 2.88), snd.clock(8), .22),                          # "Monday morning..." clock ticking
 (g(1, 10.0) + .05, snd.slide_whistle(.4, 700, 1300), .30), # "...what fuel will cost?" a questioning lift
 (BEAT_START[1], snd.pop(650), .35),                       # card pops in
 (g(2, 1.25), snd.slide_whistle(.5, 1400, 420), .34),      # "Guess low" falls
 (g(2, 3.62), snd.chomp(), .42),                           # "...eats your margin" chomp
 (g(2, 5.05), snd.slide_whistle(.45, 450, 1500), .34),     # "Guess high" rises
 (g(2, 7.65), snd.whoosh(.45, 4), .30),                    # customer zips off to someone cheaper
 (g(3, 4.2), snd.boing(), .40),                            # "gut feel" boing
 (g(3, 12.9), snd.sad_trombone(), .40),                    # "until it doesn't" sad trombone
 (B4 + 2.2 - .35, snd.whoosh(.7, 1), .45),                 # head -> refresh card
 (g(4, .05), snd.sparkle(), .22),                          # "I'm Austin" (lower third)
 (BEAT_START[4] - .4, snd.whoosh(.7, 2), .45),             # into beat 5
 (g(5, 5.75), snd.pop(900), .40), (g(5, 7.0), snd.pop(1100), .40),   # "No copying, no pasting"
 (g(5, 9.45), snd.sparkle(seed=5), .25),                   # "already done"
 (BEAT_START[5], snd.pop(650), .30),                       # tiles card pops in
 (g(6, 5.9), snd.bloop(), .30),                            # "six months"
 (BEAT_START[5] + 5.0, snd.tick(2400, .06), .35),          # model-score cut
 (BEAT_START[6], snd.pop(650), .30),                       # freight card pops in
 (g(7, 10.85), snd.ka_ching(), .34),                       # "knowing your numbers"
 (BEAT_START[7], snd.pop(650), .30),                       # dashboard card
 (g(8, 11.5), snd.sparkle(seed=9), .28),                   # "Let's build yours"
]
sfx = np.zeros(int(TOTAL * SR))
for at, x, v in cues:
    i = int(at * SR); m = max(0, min(len(x), len(sfx) - i)); sfx[i:i + m] += v * x[:m]
write_wav(f"{AUD}/sfx.wav", sfx)

# ---------- v5 playful voice moments: the words stay clear and the captions stay on ----------
# (beat, VO start, VO end, ffmpeg filter on that stretch). Times are in the n{b}.wav clock, like CAPS.
VOICE_FX = [
 (2, 0.05, 1.36, "rubberband=pitch=0.84,volume=2dB"),                                  # "Guess low," a little lower
 (2, 4.00, 5.18, "rubberband=pitch=1.2,volume=2dB"),                                   # "Guess high," a little higher
 (3, 7.12, 9.88, "highpass=f=450,lowpass=f=3000,acompressor=threshold=0.1:ratio=6,volume=10dB"),  # the news: radio
 (3, 11.78, 12.98, "rubberband=pitch=0.88,vibrato=f=5:d=0.2,volume=2dB"),              # "until it doesn't." deflates
]
ECHO = [(5, 7.33, 8.36)]                                                    # "While you sleep," dreamy echo
RAMP = int(0.025 * SR)
for b in range(1, 9):
    dry = read_wav(f"{VO}/n{b}.wav"); y = dry.copy()
    for bb, s, e, flt_ in [v for v in VOICE_FX if v[0] == b]:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{VO}/n{b}.wav", "-af", flt_, "-ar", str(SR), "-ac", "1", f"{AUD}/vfx.wav"], check=True)
        wet = read_wav(f"{AUD}/vfx.wav")[:len(dry)]; wet = np.pad(wet, (0, len(dry) - len(wet)))
        m = np.zeros(len(dry)); i0, i1 = int(s * SR), int(e * SR); m[i0:i1] = 1
        m = np.convolve(m, np.ones(RAMP) / RAMP, "same")
        y = y * (1 - m) + wet * m
    for bb, s, e in [v for v in ECHO if v[0] == b]:
        seg = dry[int(s * SR):int(e * SR)]
        for dl, gn in ((0.22, .45), (0.44, .28), (0.66, .16)):
            i = int((s + dl) * SR); n_ = min(len(seg), len(y) - i); y[i:i + n_] += gn * seg[:n_]
    write_wav(f"{AUD}/vo{b}.wav", y)

# ---------- v5: traffic sound under the motorway shots (stock clip, CC BY 3.0) ----------
ROAD = (glob.glob(f"{UP}/*Motorway_A40*.webm") or [f"{HERE}/stockvid/a40.webm"])[0]; ROAD_SS = (10.6, 2.5)     # keep in step with build.py
road = np.zeros((int(TOTAL * SR), 2))
if os.path.exists(ROAD):
    for ss, at, d in ((ROAD_SS[0], 0.0, 2.4), (ROAD_SS[1], BEAT_START[6] + 6.7, 4.6)):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(d + 0.4), "-i", ROAD, "-vn", "-ar", str(SR), "-ac", "2",
                        "-af", f"highpass=f=60,loudnorm=I=-24:TP=-6,afade=t=in:d=0.08,afade=t=out:st={d - 0.25}:d=0.6", f"{AUD}/road_part.wav"], check=True)
        with wave.open(f"{AUD}/road_part.wav") as w:
            x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float).reshape(-1, 2) / 32768
        i = int(at * SR); m = min(len(x), len(road) - i); road[i:i + m] += x[:m]
write_wav(f"{AUD}/road.wav", road)

# ---------- mix ----------
vo_in = []; flt = []
for b in range(1, 9):
    vo_in += ["-i", f"{AUD}/vo{b}.wav"]  # n{b} + v5 voice moments; sped up below
    ms = int(g(b, 0) * 1000)
    flt.append(f"[{b - 1}]atempo={TEMPO},aformat=channel_layouts=stereo,adelay={ms}|{ms}[v{b}]")
flt.append("".join(f"[v{b}]" for b in range(1, 9)) + f"amix=inputs=8:normalize=0,apad=whole_dur={TOTAL}[vo]")
flt.append("[vo]asplit[vo1][vokey]")
flt.append(f"[8]atrim=0:{B4},afade=t=out:st={B4 - 2}:d=2,volume=12dB,aformat=channel_layouts=stereo,apad=whole_dur={TOTAL}[amb]")
flt.append("[9]aecho=0.8:0.7:90|170:0.3|0.2,loudnorm=I=-20:TP=-4:LRA=10,volume=BEDdB[mus0]".replace("BED", str(BED_DB)))
flt.append("[mus0][vokey]sidechaincompress=threshold=0.05:ratio=3:attack=40:release=600[mus]")
flt.append("[10]volume=-3dB[fx]")
flt.append("[11]volume=-4dB[road]")
flt.append("[vo1][amb][mus][fx][road]amix=inputs=5:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[mix]")
subprocess.run(["ffmpeg", "-v", "error", "-y", *vo_in, "-i", B_CLIP, "-i", f"{AUD}/music_raw.wav", "-i", f"{AUD}/sfx.wav", "-i", f"{AUD}/road.wav",
                "-filter_complex", ";".join(flt), "-map", "[mix]", "-t", str(TOTAL), f"{AUD}/mix.wav"], check=True)

# ---------- picture + lower third + captions + mix ----------
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{SEG}/picture.mp4", "-loop", "1", "-framerate", "30", "-i", f"{GFX}/lowerthird.png",
                "-i", f"{AUD}/mix.wav", "-filter_complex",
                f"[1]format=rgba,fade=in:st={B4 + .4}:d=0.3:alpha=1,fade=out:st={B4 + 5.6}:d=0.3:alpha=1[lt];"
                f"[0][lt]overlay=0:0:enable='between(t,{B4 + .4},{B4 + 6})':shortest=1,ass={HERE}/captions.ass[v]",
                "-map", "[v]", "-map", "2:a", "-t", str(TOTAL), "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"{OUT}/tuesday-problem_roughcut_v9_16x9.mp4"], check=True)
# small preview for Drive / phone review (< 7 MB)
MASTER = f"{OUT}/tuesday-problem_roughcut_v9_16x9.mp4"; PREV = f"{OUT}/tuesday-problem_roughcut_v9_preview_720p.mp4"
for ps in (1, 2):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", MASTER, "-vf", "scale=1280:720", "-c:v", "libx264", "-b:v", "430k",
                    "-preset", "slow", "-pass", str(ps), "-passlogfile", f"{AUD}/x264", *(["-an", "-f", "null", "/dev/null"] if ps == 1 else
                    ["-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", PREV])], check=True)
print("done", TOTAL)

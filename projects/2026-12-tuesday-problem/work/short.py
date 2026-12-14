#!/usr/bin/env python3
"""~40 s 9:16 short of Video 1B ("The Tuesday Problem") for Reels / Shorts / TikTok.

Owner's brief (14 Dec 2026): voice at 1.2x (pitch and formants kept), cut to about 40 s by dropping whole
phrases, quicker shots and scrolls, trucking sound effects instead of cartoon pops, keep the motorway shots,
open on the narrator. Run after finish.py (it reuses audio/vo{b}.wav, which carry the voice moments).
"""
import ast, os, re, subprocess, sys, wave, glob
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import sound as snd

UP = "/root/.claude/uploads/75be6593-20e3-5be7-aca7-273262afa00f"
SEG, G, S, AUD = f"{HERE}/seg", f"{HERE}/gfx", f"{HERE}/../stock", f"{HERE}/audio"
OUT = f"{HERE}/../export"; T = f"{SEG}/stmp"; os.makedirs(T, exist_ok=True)
A_CLIP = f"{SEG}/A_stab.mp4"
ROAD = glob.glob(f"{UP}/*Motorway_A40*.webm")[0]          # CC BY 3.0, Sounds of Changes (credit in ../README.md)
S11 = glob.glob(f"{UP}/*obs_s11_no_claude_screen.mp4")[0]
B_CLIP = f"{UP}/1d59fa2c-IMG_7965.mp4"                     # audio only (room tone); its picture is not used
SR = 48000; TEMPO = 1.2
COOL = "eq=saturation=0.72:contrast=1.03,colorbalance=bs=0.06:bm=0.04:rs=-0.04"
WARM = "eq=saturation=1.05,colorbalance=rs=0.03:rm=0.02:bs=-0.03"
CREAM, WAL = "0xF4ECE1", "0x5A3A26"
ENC = ["-r", "30", "-pix_fmt", "yuv420p", "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-an"]

def ff(*a):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)

# ------------------------------------------------------------------ the cut (raw VO times, from finish.py's CAPS)
src = open(f"{HERE}/finish.py").read()
CAPS = ast.literal_eval(re.search(r"CAPS = (\{.*?\n\})", src, re.S).group(1))
KEEP = {   # beat: phrases kept (chunk indices into CAPS[beat]); whole phrases only, cut in the pauses
 1: [[0], [2, 3, 4, 5, 6]],          # "If you run trucks," | "Monday morning, ... what fuel will cost."
 2: [[0, 1, 2, 3, 4]],               # all of beat 2 (guess low / guess high)
 3: [[0, 1], [5, 6]],                # "So most of us fall back on gut feel," | "It works... until it doesn't."
 4: [[0], [4, 5]],                   # "I'm Austin." | "So I built one for this exact problem."
 5: [[0, 1, 2]],                     # "It pulls official government data on its own, every week."
 6: [[1, 2, 3, 4, 5]],               # "you see what's coming: ... and how sure the forecast is."
 7: [[0]],                           # "Now Monday looks different."
 8: [[4, 5, 6, 7]],                  # "If your business runs on numbers ... send me a message. Let's build yours."
}
LEAD = {1: 0.2, 4: 0.45}; TAIL = {3: 0.35, 8: 1.25}       # seconds of picture before / after the VO in a beat
SPLICE = 0.1                                              # silence between kept phrases (raw time)

def read_mono(p):
    with wave.open(p) as w:
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768
        return x.reshape(-1, w.getnchannels()).mean(1)

def write_wav(p, x):
    x = np.clip(x, -1, 1)
    if x.ndim == 1: x = np.stack([x, x], 1)
    with wave.open(p, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())

def quiet_point(x, lo, hi):
    """Time (s) of the quietest 20 ms window between lo and hi."""
    lo, hi = max(0, lo), min(len(x) / SR, hi)
    if hi - lo < 0.03: return (lo + hi) / 2
    w = int(0.02 * SR); a, b = int(lo * SR), int(hi * SR)
    e = np.convolve(x[a:b] ** 2, np.ones(w) / w, "same")
    return (a + int(np.argmin(e))) / SR

beats = []      # per beat: dict(audio=np.array at 1.2x, maps=[(raw_s, raw_e, out_off)], dur)
for b in range(1, 9):
    x = read_mono(f"{AUD}/vo{b}.wav"); ch = CAPS[b]; pieces = []; maps = []; pos = 0.0
    for grp in KEEP[b]:
        s, e = ch[grp[0]][1], ch[grp[-1]][2]
        prev_e = ch[grp[0] - 1][2] if grp[0] > 0 else 0.0
        next_s = ch[grp[-1] + 1][1] if grp[-1] + 1 < len(ch) else len(x) / SR
        s2 = quiet_point(x, max(prev_e, s - 0.14), s + 0.02) if grp[0] > 0 else quiet_point(x, max(0, s - 0.3), s - 0.03)
        e2 = quiet_point(x, e - 0.02, min(next_s - 0.01, e + 0.16)) if grp[-1] + 1 < len(ch) else min(len(x) / SR, e + 0.2)
        seg = x[int(s2 * SR):int(e2 * SR)].copy(); r, r2 = int(0.008 * SR), int(0.03 * SR)
        seg[:r] *= np.linspace(0, 1, r); seg[-r2:] *= np.linspace(1, 0, r2) ** 1.5
        if pieces: pieces.append(np.zeros(int(SPLICE * SR))); pos += SPLICE
        maps.append((s2, e2, pos)); pieces.append(seg); pos += e2 - s2
    write_wav(f"{T}/raw{b}.wav", np.concatenate(pieces))
    ff("-i", f"{T}/raw{b}.wav", "-af", f"rubberband=tempo={TEMPO}:formant=preserved:pitchq=quality:transients=mixed", f"{T}/fast{b}.wav")
    y = read_mono(f"{T}/fast{b}.wav")
    beats.append(dict(audio=y, maps=maps, vo=len(y) / SR))

GAP = 0.08
t = 0.0
for b, bt in enumerate(beats, 1):
    bt["start"] = t; bt["vo_at"] = t + LEAD.get(b, GAP)
    bt["dur"] = round(LEAD.get(b, GAP) + bt["vo"] + TAIL.get(b, 0.0), 3)
    t += bt["dur"]
TOTAL = round(t, 3)
print("beats", [round(b["dur"], 2) for b in beats], "total", TOTAL)

def gt(b, raw):
    """Raw VO time in beat b -> global time in the short."""
    bt = beats[b - 1]
    for s, e, off in bt["maps"]:
        if s - 0.2 <= raw <= e + 0.2:
            return bt["vo_at"] + (off + min(max(raw, s), e) - s) / TEMPO
    raise ValueError((b, raw))

def chunk_t(b, i, which=1):
    return gt(b, CAPS[b][i][which])

# ------------------------------------------------------------------ picture (1080x1920)
def face(ss, d, out, grade=WARM):
    ff("-ss", str(ss), "-t", str(d), "-i", A_CLIP, "-vf", f"fps=30,scale=1080:1920:flags=lanczos,{grade},setsar=1", *ENC, out)

def road(ss, d, out, grade, fx=0.55):
    ff("-ss", str(ss), "-t", str(d), "-i", ROAD, "-vf",
       f"fps=30,crop=406:720:(iw-406)*{fx}:0,scale=1080:1920:flags=lanczos,{grade},setsar=1", *ENC, out)

def scroll(img, d, out, x0, w, px, grade):
    h = round(w * 16 / 9 / 2) * 2
    ff("-loop", "1", "-framerate", "30", "-i", img, "-vf",
       f"crop={w}:{h}:{x0}:'{px}*n',scale=1080:1920:flags=lanczos,{grade},setsar=1", "-t", str(d), *ENC, out)

def card(img, d, out, w, grade=WARM, push=0.04):
    """Card pops in (0.3 s, slight overshoot) on Cream, then pushes in slowly."""
    sc = f"if(lt(t,0.3),0.86+0.14*(1-pow(1-t/0.3,3))+0.03*sin(PI*t/0.3),1+{push}*(t-0.3)/{max(d - 0.3, 0.1)})"
    ff("-f", "lavfi", "-i", f"color=c={CREAM}:s=1080x1920:r=30:d={d}", "-loop", "1", "-framerate", "30", "-i", img,
       "-filter_complex", f"[1]crop={w}:1080:(iw-{w})/2:0,scale=w='trunc(1080*{sc}/2)*2':h=-2:eval=frame[s];"
       f"[0][s]overlay=x=(W-w)/2:y=(H-h)/2:eval=frame:shortest=1,{grade},setsar=1", "-t", str(d), *ENC, out)

def zoom(img, d, out, fx, fy, zmax, grade):
    """16:9 eased zoom toward (fx, fy), then the centre 9:16 (the target stays centred)."""
    z = f"(1+{zmax - 1}*(1-pow(1-min(1,t/{d * 0.7}),3)))"
    ff("-f", "lavfi", "-i", f"color=c={CREAM}:s=1920x1080:r=30:d={d}", "-loop", "1", "-framerate", "30", "-i", img,
       "-filter_complex", f"[1]scale=w='trunc(1920*{z}/2)*2':h=-2:eval=frame[s];[0][s]overlay=x='960-{fx}*w':y='540-{fy}*h':eval=frame:shortest=1,"
       f"crop=608:1080:656:0,scale=1080:1920:flags=lanczos,{grade},setsar=1", "-t", str(d), *ENC, out)

def s11(ss, clip, d, out, sx):
    """Power BI recording: report canvas only, a 620-px-wide window at sx, over a blurred copy.
    Privacy: never 0-4 s, 51-58.2 s or 60.1-60.6 s (see build.py); clip + ss must stay inside a clean range."""
    ff("-ss", str(ss), "-t", str(clip), "-i", S11, "-filter_complex",
       f"[0]fps=30,crop=980:552:120:112,tpad=stop_mode=clone:stop_duration={max(0, d - clip)},split[a][b];"
       f"[a]crop=310:552:335:0,scale=1080:1920,boxblur=40:4,eq=brightness=-0.05[bg];"
       f"[b]crop=620:552:{sx}:0,scale=1080:-2:flags=lanczos,unsharp=5:5:0.5[fg];[bg][fg]overlay=0:(H-h)/2,{WARM},setsar=1",
       "-t", str(d), *ENC, out)

def endcard(d, out, face_from=0.5):
    ff("-loop", "1", "-framerate", "30", "-i", f"{G}/endcard_v.png", "-i", f"{SEG}/face_end.mp4", "-filter_complex",
       "[1]fps=30,scale=480:-2,crop=480:560:0:150,format=rgba,geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':"
       "a='if(gt(hypot(max(0,abs(X-240)-212),max(0,abs(Y-280)-252)),28),0,255)'[f];"
       f"[f]fade=in:st=0:d=0.3:alpha=1,setpts=PTS-STARTPTS+{face_from}/TB[ff];"
       f"[0][ff]overlay=x=300:y=750:enable='gte(t,{face_from})':eof_action=pass,{WARM},setsar=1", "-t", str(d), *ENC, out)

B = lambda n: beats[n - 1]
def cut_at(b, i):               # global time where chunk i of beat b starts, rounded to a frame
    return round(chunk_t(b, i) * 30) / 30
def frame(t):
    return round(t * 30) / 30

# shot list: (global start, global end, builder). Cuts land on phrase starts.
E = [frame(B(n)["start"] + B(n)["dur"]) for n in range(1, 9)]; St = [0.0] + E[:-1]
shots = [
 (St[0], cut_at(1, 2) - 0.05, lambda d, o: face(11.6, d, o)),                                    # "If you run trucks,"
 (cut_at(1, 2) - 0.05, cut_at(1, 4), lambda d, o: road(10.6, d, o, COOL)),                     # "Monday morning, quoting jobs"
 (cut_at(1, 4), E[0], lambda d, o: scroll(f"{S}/dash-fullpage.png", d, o, 120, 1680, 4, COOL)), # "...what fuel will cost"
 (St[1], cut_at(2, 2), lambda d, o: card(f"{G}/f_diesel.png", d, o, 1300, COOL)),               # "Guess low ... margin"
 (cut_at(2, 2), E[1], lambda d, o: zoom(f"{G}/f_diesel.png", d, o, 0.80, 0.50, 2.0, COOL)),    # "Guess high ... cheaper"
 (St[2], E[2], lambda d, o: scroll(f"{G}/sheet.png", d, o, 0, 1500, 7, COOL + ",vignette=PI/4")),  # gut feel / until it doesn't
 (St[3], cut_at(4, 4) - 0.1, lambda d, o: face(0.3, d, o)),                                      # "I'm Austin."
 (cut_at(4, 4) - 0.1, E[3], lambda d, o: card(f"{G}/f_refresh.png", d, o, 1150)),               # "So I built one..."
 (St[4], cut_at(5, 2), lambda d, o: s11(58.25, 1.4, d, o, 200)),                                # Power BI: tables loaded
 (cut_at(5, 2), E[4], lambda d, o: card(f"{G}/f_history.png", d, o, 1340)),                     # "...every week."
 (St[5], cut_at(6, 4), lambda d, o: zoom(f"{G}/f_diesel.png", d, o, 0.86, 0.48, 2.2, WARM)),    # what's coming / six months
 (cut_at(6, 4), E[5], lambda d, o: s11(95.0, 4.0, d, o, 0)),                                    # "how sure the forecast is"
 (St[6], E[6], lambda d, o: road(2.5, d, o, WARM, 0.5)),                                        # "Now Monday looks different."
 (St[7], E[7], lambda d, o: endcard(d, o)),                                                     # CTA
]
parts = []
for k, (a, b, fn) in enumerate(shots):
    o = f"{T}/{k:02d}.mp4"; fn(round(b - a, 3), o); parts.append(o)
open(f"{T}/list.txt", "w").writelines(f"file '{p}'\n" for p in parts)
dip = E[2]
ff("-f", "concat", "-safe", "0", "-i", f"{T}/list.txt", "-vf",
   f"fade=in:st=0:d=0.25:color={WAL},fade=out:st={dip - 0.3}:d=0.3:color={WAL}:enable='lt(t,{dip})',"
   f"fade=in:st={dip}:d=0.3:color={WAL}:enable='gte(t,{dip})'", *ENC, f"{SEG}/short_picture.mp4")

# ------------------------------------------------------------------ captions and statements (vertical styles)
def ts(t):
    h, r = divmod(t, 3600); m, s = divmod(r, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"
CAR, CRM = r"{\c&H004E9AD6&}", r"{\c&H00E1ECF4&}"
ass = ["[Script Info]", "ScriptType: v4.00+", "PlayResX: 1080", "PlayResY: 1920", "WrapStyle: 0", "", "[V4+ Styles]",
       "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
       "Style: Cap,Inter,62,&H00E1ECF4,&H00E1ECF4,&H00141D2B,&H00141D2B,-1,0,0,0,100,100,0,0,3,14,0,2,90,90,520,1",
       "Style: Txt,Inter Display,54,&H00E1ECF4,&H00E1ECF4,&H00263A5A,&H00263A5A,-1,0,0,0,100,100,0,0,3,18,0,7,70,90,330,1",
       "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
caps = []
for b, groups in KEEP.items():
    for g_ in groups:
        for i in g_:
            text, s, e = CAPS[b][i]; caps.append((gt(b, s), gt(b, e), text))
caps.sort()
for k, (s, e, text) in enumerate(caps):
    end = min(e + 0.2, caps[k + 1][0]) if k + 1 < len(caps) else e + 0.4
    parts_ = text.split("*")
    tx = "".join((CAR + p + CRM) if j % 2 else p for j, p in enumerate(parts_))
    ass.append(f"Dialogue: 1,{ts(s)},{ts(end)},Cap,,0,0,0,,{{\\fad(50,50)}}{tx}")
TXT = [(cut_at(1, 2), E[0] - 0.3, "Every Monday, the same question."),
       (cut_at(2, 2), E[1] - 0.2, "Guess wrong, and the margin's gone."),
       (St[4] + 0.2, E[4] - 0.2, "Updates itself every week."),
       (St[5] + 0.2, cut_at(6, 4), "See what's coming.")]
for s, e, text in TXT:
    ass.append(f"Dialogue: 2,{ts(s)},{ts(e)},Txt,,0,0,0,,{{\\fad(180,180)\\move(60,330,80,330,0,250)}}{text}")
open(f"{HERE}/captions_short.ass", "w").write("\n".join(ass) + "\n")

# ------------------------------------------------------------------ sound
N = int(TOTAL * SR)
vo = np.zeros(N)
for bt in beats:
    i = int(bt["vo_at"] * SR); y = bt["audio"]; m = min(len(y), N - i); vo[i:i + m] += y[:m]
write_wav(f"{AUD}/short_vo.wav", vo)

g4, g7, g8 = B(4)["start"], B(7)["start"], B(8)["start"]
bed = snd.ambient_bed(TOTAL, guide_at=g4 + 0.4, lift_at=g7, out_at=g8 + 2)
pulse = snd.low_pulse(TOTAL, g4 + 0.6, g8 + 3.0, bpm=100)
write_wav(f"{AUD}/short_bed.wav", snd._norm(bed + 0.35 * pulse[:, None], 0.9))

def at(b, i, off=0.0, which=1):
    return chunk_t(b, i, which) + off
cues = [   # (time, sound, gain): trucking sounds, each on the words it comments on
 (cut_at(1, 2) - 0.12, snd.truck_passby(1.2), .30),            # cut to the motorway
 (at(1, 2), snd.turn_signal(5, 0.34), .16),                    # "Monday morning..." indicator ticking
 (at(1, 6, 0.02, 2), snd.fuel_nozzle(), .28),                  # "...what fuel will cost."
 (at(2, 0, 0.02, 2), snd.air_brake(0.6), .26),                 # "Guess low," brakes
 (at(2, 1, 0.03, 2), snd.reverse_beeper(3), .17),              # "...eats your margin." backing up
 (at(2, 2, 0.02, 2), snd.truck_horn(((0.18, 0.0),)), .26),     # "Guess high," a horn
 (at(2, 4, -0.15, 2), snd.truck_passby(1.0), .30),             # "...someone cheaper." drives off
 (at(3, 1, 0.02, 2), snd.cb_squelch(), .22),                   # "gut feel," CB static
 (at(3, 6, 0.02, 2), snd.engine_stall(), .34),                 # "until it doesn't." engine dies
 (St[3] + 0.15, snd.air_brake(0.7), .18),                      # out of the dip: brakes release
 (at(4, 0, -0.1), snd.cb_squelch(0.16), .18),                  # "I'm Austin." keys the radio
 (at(4, 4, -0.05), snd.keyboard(6), .20),                      # "So I built one..."
 (at(5, 2, 0.02, 2), snd.ka_ching(), .22),                     # "...every week."
 (St[6] + 0.05, snd.truck_passby(1.3), .30),                   # back on the road
 (at(8, 7, 0.05, 2), snd.truck_horn(), .24),                   # "Let's build yours." toot-toot
]
sfx = np.zeros((N, 2))
for t0, x, v in cues:
    i = int(t0 * SR); x2 = x if x.ndim == 2 else np.stack([x, x], 1); m = max(0, min(len(x2), N - i)); sfx[i:i + m] += v * x2[:m]
write_wav(f"{AUD}/short_sfx.wav", sfx)

road_bus = np.zeros((N, 2))
for ss, a, b in ((10.6, shots[1][0], shots[1][1]), (2.5, shots[12][0], shots[12][1])):
    ff("-ss", str(ss), "-t", str(b - a + 0.4), "-i", ROAD, "-vn", "-ar", str(SR), "-ac", "2",
       "-af", f"highpass=f=60,loudnorm=I=-24:TP=-6,afade=t=in:d=0.06,afade=t=out:st={b - a - 0.15}:d=0.5", f"{T}/road.wav")
    with wave.open(f"{T}/road.wav") as w:
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float).reshape(-1, 2) / 32768
    i = int(a * SR); m = min(len(x), N - i); road_bus[i:i + m] += x[:m]
write_wav(f"{AUD}/short_road.wav", road_bus)

flt = ["[0]asplit[vo][key]",
       f"[1]atrim=0:{E[2]},afade=t=out:st={E[2] - 1}:d=1,volume=12dB,aformat=channel_layouts=stereo,apad=whole_dur={TOTAL}[amb]",
       "[2]aecho=0.8:0.7:90|170:0.3|0.2,loudnorm=I=-20:TP=-4:LRA=10,volume=-7dB[b0]",
       "[b0][key]sidechaincompress=threshold=0.05:ratio=3:attack=30:release=450[bed]",
       "[3]volume=-3dB[fx]", "[4]volume=-4dB[rd]",
       "[vo][amb][bed][fx][rd]amix=inputs=5:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[mix]"]
ff("-i", f"{AUD}/short_vo.wav", "-i", B_CLIP, "-i", f"{AUD}/short_bed.wav", "-i", f"{AUD}/short_sfx.wav", "-i", f"{AUD}/short_road.wav",
   "-filter_complex", ";".join(flt), "-map", "[mix]", "-t", str(TOTAL), f"{AUD}/short_mix.wav")

# ------------------------------------------------------------------ final: picture + name tag + captions + mix
lt0 = St[3] + 0.3
MASTER = f"{OUT}/tuesday-problem_short40_9x16.mp4"
ff("-i", f"{SEG}/short_picture.mp4", "-loop", "1", "-framerate", "30", "-i", f"{G}/lowerthird.png", "-i", f"{AUD}/short_mix.wav",
   "-filter_complex",
   f"[1]crop=340:240:75:720,format=rgba,fade=in:st={lt0}:d=0.25:alpha=1,fade=out:st={lt0 + 2.6}:d=0.25:alpha=1[lt];"
   f"[0][lt]overlay=60:200:enable='between(t,{lt0},{lt0 + 2.85})':shortest=1,ass={HERE}/captions_short.ass[v]",
   "-map", "[v]", "-map", "2:a", "-t", str(TOTAL), "-c:v", "libx264", "-crf", "19", "-preset", "medium", "-pix_fmt", "yuv420p",
   "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", MASTER)
PREV = f"{OUT}/tuesday-problem_short40_preview.mp4"
for ps in (1, 2):
    ff("-i", MASTER, "-vf", "scale=720:1280", "-c:v", "libx264", "-b:v", "900k", "-preset", "slow", "-pass", str(ps),
       "-passlogfile", f"{T}/x264", *(["-an", "-f", "null", "/dev/null"] if ps == 1 else ["-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", PREV]))
print("short done", TOTAL)

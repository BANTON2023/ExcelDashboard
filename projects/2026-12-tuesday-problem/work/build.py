#!/usr/bin/env python3
"""Rough cut builder for Video 1B "The Tuesday Problem" (16:9, 1920x1080, 30 fps).

Follows docs/VIDEO-STYLE-GUIDE.md. Re-run after changing any input; every step is ffmpeg.
Inputs that are personal (VO, phone footage) are read from UPLOADS and are not in git.
"""
import os, subprocess, glob

HERE = os.path.dirname(os.path.abspath(__file__))
UP = "/root/.claude/uploads/75be6593-20e3-5be7-aca7-273262afa00f"
G = f"{HERE}/gfx"; S = f"{HERE}/../stock"; V = f"{HERE}/vo"; O = f"{HERE}/seg"
os.makedirs(O, exist_ok=True)
A_RAW = glob.glob(f"{UP}/b42af768-*.mov")[0]           # talking head, 9:16, handheld
A_CLIP = f"{O}/A_stab.mp4"                               # stabilised + exposure-corrected copy (v2)
B_CLIP = f"{UP}/1d59fa2c-IMG_7965.mp4"                   # desk + laptop, 16:9
S11 = glob.glob(f"{UP}/*obs_s11_no_claude_screen.mp4")[0]   # Power BI screen recording, 1280x720
# S11 privacy: 0-3.93 s OBS + taskbar; 51-58.2 s database host in the Refresh dialog; 60.1-60.6 s an unrelated
# window. Only the clean ranges below are used, cropped to the report canvas (no title bar or taskbar).
CREAM = "0xF4ECE1"; ESP = "0x2B1D14"; WAL = "0x5A3A26"
COOL = "eq=saturation=0.72:contrast=1.03,colorbalance=bs=0.06:bm=0.04:rs=-0.04"   # beats 1-3
WARM = "eq=saturation=1.05,colorbalance=rs=0.03:rm=0.02:bs=-0.03"                 # beats 4-8

def run(args):
    if os.environ.get("REUSE") and "/tmp/" in args[-1] and os.path.exists(args[-1]):
        return
    subprocess.run(["ffmpeg", "-v", "error", "-y", *args], check=True)

ENC = ["-r", "30", "-pix_fmt", "yuv420p", "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-an"]

def pop(img, dur, out, grade=WARM, push=0.035):
    """Card on cream: pops in (0.35 s, slight overshoot) then pushes in slowly."""
    s = f"if(lt(t,0.35),0.88+0.12*(1-pow(1-t/0.35,3))+0.025*sin(PI*t/0.35),1+{push}*(t-0.35)/{dur-0.35})"
    run(["-f", "lavfi", "-i", f"color=c={CREAM}:s=1920x1080:r=30:d={dur}", "-loop", "1", "-framerate", "30", "-i", img,
         "-filter_complex", f"[1]scale=w='trunc(1920*{s}/2)*2':h=-2:eval=frame[s];[0][s]overlay=x=(W-w)/2:y=(H-h)/2:eval=frame:shortest=1,{grade}",
         "-t", str(dur), *ENC, out])

def zoom_to(img, dur, out, fx, fy, zmax, grade=WARM):
    """Card on cream, eased zoom toward point (fx, fy) in 0..1 of the frame."""
    z = f"(1+{zmax-1}*(1-pow(1-min(1,t/{dur*0.8}),3)))"
    run(["-f", "lavfi", "-i", f"color=c={CREAM}:s=1920x1080:r=30:d={dur}", "-loop", "1", "-framerate", "30", "-i", img,
         "-filter_complex", f"[1]scale=w='trunc(1920*{z}/2)*2':h=-2:eval=frame[s];[0][s]overlay=x='960-{fx}*w':y='540-{fy}*h':eval=frame:shortest=1,{grade}",
         "-t", str(dur), *ENC, out])

def scroll(img, dur, out, grade, px):
    """v5: whole pixels per frame (n*px), so the scroll glides; v4's (ih-1080)*frac*t/dur gave uneven 6/7 px
    steps that read as shake."""
    run(["-loop", "1", "-framerate", "30", "-i", img, "-vf",
         f"crop=1920:1080:0:'{px}*n',{grade}", "-t", str(dur), *ENC, out])

def desk(ss, dur, out, grade, keep=0.88, cx=0.55, cy=0.5):
    """v5: the desk shot cropped in (keeps 88 % of the frame), static: calmer than the full-width v4 frame."""
    run(["-ss", str(ss), "-i", B_CLIP, "-t", str(dur), "-vf",
         f"fps=30,crop=trunc(iw*{keep}/2)*2:trunc(ih*{keep}/2)*2:(iw-ow)*{cx}:(ih-oh)*{cy},scale=1920:1080:flags=lanczos,{grade}", *ENC, out])

def stock(path, ss, dur, out, grade, keep=1.0):
    """Openly licensed stock clip (credits in ../README.md): fill 16:9, optional crop-in."""
    run(["-ss", str(ss), "-t", str(dur), "-i", path, "-vf",
         f"fps=30,scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080,"
         f"crop=trunc(iw*{keep}/2)*2:trunc(ih*{keep}/2)*2,scale=1920:1080:flags=lanczos,{grade}", *ENC, out])

def phone16(src, ss, dur, out, grade):
    run(["-ss", str(ss), "-i", src, "-t", str(dur), "-vf", f"scale=1920:1080,fps=30,{grade}", *ENC, out])

def head(ss, dur, out, grade=WARM):
    """9:16 talking head inside 16:9: sharp centre, blurred walnut-tinted fill."""
    run(["-ss", str(ss), "-i", A_CLIP, "-t", str(dur), "-filter_complex",
         "[0]fps=30,split[a][b];[a]scale=1920:-2,crop=1920:1080,boxblur=30:3,colorbalance=rs=0.08:bs=-0.08,eq=brightness=-0.12[bg];"
         f"[b]scale=-2:1080[fg];[bg][fg]overlay=(W-w)/2:0,{grade}", *ENC, out])

def face_cut(ranges, out):
    """Join frontal-only stretches of the talking head (hard cuts). v8: no frame where the face is turned away."""
    parts = []
    for k, (a, b) in enumerate(ranges):
        p = f"{O}/face_{k}.mp4"; parts.append(p)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-t", str(b - a), "-i", A_CLIP, "-vf", "fps=30", *ENC, p], check=True)
    XF = 0.15                                                   # short crossfade: the cut shows, but softly
    off = ranges[0][1] - ranges[0][0] - XF
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", parts[0], "-i", parts[1], "-filter_complex",
                    f"[0][1]xfade=transition=fade:duration={XF}:offset={off}", *ENC, out], check=True)

def endcard(dur, face_from, face_ss, out, face_src=None):
    """End card; the talking head appears in a rounded frame on the right."""
    run(["-loop", "1", "-framerate", "30", "-i", f"{G}/endcard.png", "-ss", str(face_ss), "-i", face_src or A_CLIP, "-filter_complex",
         f"[1]fps=30,scale=520:-2,crop=520:760:0:60,format=rgba,geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':"
         "a='if(gt(hypot(max(0,abs(X-260)-232),max(0,abs(Y-380)-352)),28),0,255)'[f];"
         f"[f]fade=in:st=0:d=0.4:alpha=1,setpts=PTS-STARTPTS+{face_from}/TB[ff];"
         f"[0][ff]overlay=x=1240:y=160:enable='gte(t,{face_from})':eof_action=pass,{WARM}",
         "-t", str(dur), *ENC, out])

def s11(ss, dur, out, fx=0.5, fy=0.5, push=0.06, hold=0.0):
    """Power BI recording: crop to the report canvas, upscale, slow push toward (fx, fy)."""
    clip = dur - hold
    z = f"(1+{push}*t/{dur})"
    run(["-ss", str(ss), "-t", str(clip), "-i", S11, "-vf",   # -t before -i: trims the INPUT
         f"fps=30,crop=980:552:120:112,tpad=stop_mode=clone:stop_duration={hold},"
         f"scale=w='trunc(1920*{z}/2)*2':h=-2:eval=frame:flags=lanczos,crop=1920:1080:x='(iw-ow)*{fx}':y='(ih-oh)*{fy}',"
         f"unsharp=5:5:0.5,{WARM}", "-t", str(dur), *ENC, out])

def cat(parts, out, fade_in=0.0, fade_out=0.0, dur=None):
    lst = f"{O}/list.txt"
    with open(lst, "w") as f:
        f.writelines(f"file '{p}'\n" for p in parts)
    vf = []
    if fade_in: vf.append(f"fade=in:st=0:d={fade_in}:color={WAL}")
    if fade_out: vf.append(f"fade=out:st={dur-fade_out}:d={fade_out}:color={WAL}")
    run(["-f", "concat", "-safe", "0", "-i", lst, *(["-vf", ",".join(vf)] if vf else []), *ENC, out])

# ---------- v2: stabilise and fix exposure of the talking head once ----------
# Handheld drift measured at 47-72 px, wall highlights near clipping (YHIGH 232): see REVIEW.md.
if not os.path.exists(A_CLIP):
    trf = f"{O}/A.trf"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", A_RAW, "-vf", f"vidstabdetect=shakiness=5:accuracy=15:result={trf}", "-f", "null", "-"], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", A_RAW, "-vf",
                    f"vidstabtransform=input={trf}:smoothing=30:zoom=4:optzoom=0,unsharp=5:5:0.6,"
                    "curves=all='0/0 0.25/0.30 0.5/0.53 0.85/0.80 1/0.93',eq=saturation=1.12",
                    "-c:v", "libx264", "-crf", "16", "-an", A_CLIP], check=True)

# ---------- picture, beat by beat (v2 timings: VO at 1.08x, see finish.py BEAT_DUR) ----------
T = f"{O}/tmp"; os.makedirs(T, exist_ok=True)
# Beat 1 (10.5 s): the narrator, the road, then the dashboard scroll.
ROAD = (glob.glob(f"{UP}/*Motorway_A40*.webm") or [f"{HERE}/stockvid/a40.webm"])[0]   # "Motorway A40: on bridge above the traffic", Sounds of Changes, CC BY 3.0 (credit: ../README.md)
ROAD_SS = (10.6, 2.5)   # 10.6-13.0 s and 2.5-7.1 s only: trucks at mid distance. Never 14.5 s on (trucks pass close,
                        # company names on trailers readable). Plates are unreadable at the clip's 720p; do not sharpen.
# v8 (owner): open on the narrator, no desk/laptop shot anywhere. Face 11.6-14.2 s of the talking-head clip: calmest
# mouth stretch (measured), so the VO reads as his thoughts rather than out-of-sync speech.
head(11.6, 2.6, f"{T}/1h.mp4")
stock(ROAD, ROAD_SS[0], 2.4, f"{T}/1s.mp4", COOL, keep=0.92)                    # "...you know the feeling"
scroll(f"{S}/dash-fullpage.png", 5.5, f"{T}/1b.mp4", COOL, px=6)
cat([f"{T}/1h.mp4", f"{T}/1s.mp4", f"{T}/1b.mp4"], f"{O}/b1.mp4", fade_in=0.3, dur=10.5)
# Beat 2 (8.0 s): diesel chart pops, then zooms to where the guess lives.
pop(f"{G}/f_diesel.png", 3.5, f"{T}/2a.mp4", COOL)
zoom_to(f"{G}/f_diesel.png", 4.5, f"{T}/2b.mp4", 0.80, 0.50, 2.0, COOL)
cat([f"{T}/2a.mp4", f"{T}/2b.mp4"], f"{O}/b2.mp4")
# Beat 3 (12.8 s): the messy spreadsheet, scrolling. Dip to walnut at the end.
scroll(f"{G}/sheet.png", 12.8, f"{T}/3a.mp4", COOL + ",vignette=PI/4", px=4)
cat([f"{T}/3a.mp4"], f"{O}/b3.mp4", fade_out=0.35, dur=12.8)
# Beat 4 (10.4 s): talking head hold (2.6 s), then the refresh card. Warm from here on.
head(0.0, 2.2, f"{T}/4a.mp4")                     # v8: 0-2.2 s only; he drifts off-centre from 2.4 s
pop(f"{G}/f_refresh.png", 8.2, f"{T}/4b.mp4")
cat([f"{T}/4a.mp4", f"{T}/4b.mp4"], f"{O}/b4.mp4", fade_in=0.35)
# Beat 5 (10.0 s): how it works, then refresh history.
pop(f"{G}/f_diagram.png", 4.2, f"{T}/5a.mp4")
s11(58.25, 2.6, f"{T}/5b.mp4", fx=0.55, fy=0.6, push=0.05, hold=1.15)      # Power BI refresh: all tables loaded
pop(f"{G}/f_history.png", 3.2, f"{T}/5c.mp4")
cat([f"{T}/5a.mp4", f"{T}/5b.mp4", f"{T}/5c.mp4"], f"{O}/b5.mp4")
# Beat 6 (12.8 s): tiles, forecast range zoom, model scores.
pop(f"{G}/f_tiles.png", 4.0, f"{T}/6a.mp4")
zoom_to(f"{G}/f_diesel.png", 4.6, f"{T}/6b.mp4", 0.86, 0.48, 2.2)
s11(95.0, 4.2, f"{T}/6c.mp4", fx=0.15, fy=0.2, push=0.12)                # Power BI: model accuracy table
cat([f"{T}/6a.mp4", f"{T}/6b.mp4", f"{T}/6c.mp4"], f"{O}/b6.mp4")
# Beat 7 (11.3 s): freight chart, the Power BI view, then tonnage. v5: the laptop-alone end shot is gone.
pop(f"{G}/f_freight.png", 3.4, f"{T}/7a.mp4")
s11(6.0, 3.3, f"{T}/7b.mp4", fx=0.5, fy=0.4, push=0.06)                  # Power BI: the same view (S11)
if os.path.exists(ROAD):
    stock(ROAD, ROAD_SS[1], 4.6, f"{T}/7c.mp4", WARM, keep=0.92)               # back on the road, warm
else:
    pop(f"{G}/f_tonnage.png", 4.6, f"{T}/7c.mp4", push=0.05)
cat([f"{T}/7a.mp4", f"{T}/7b.mp4", f"{T}/7c.mp4"], f"{O}/b7.mp4")
# Beat 8 (12.8 s): dashboard top, then end card with the face.
pop(f"{S}/dash-top.png", 5.3, f"{T}/8a.mp4", push=0.02)
# Face turns away at 17.6-18.4 s of the clip (checked every 0.25 s): cut around it.
face_cut([(14.25, 17.6), (18.4, 21.7)], f"{O}/face_end.mp4")
endcard(7.5, 1.0, 0.0, f"{T}/8b.mp4", face_src=f"{O}/face_end.mp4")
cat([f"{T}/8a.mp4", f"{T}/8b.mp4"], f"{O}/b8.mp4")
cat([f"{O}/b{i}.mp4" for i in range(1, 9)], f"{O}/picture.mp4")
print("picture done")

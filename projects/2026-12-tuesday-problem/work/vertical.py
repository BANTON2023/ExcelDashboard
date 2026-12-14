#!/usr/bin/env python3
"""9:16 (1080x1920) Reels cut of Video 1B, same timeline and mix as the 16:9 master.
Run after build.py and finish.py. Each 16:9 shot gets a vertical layout instead of a letterbox:
  fill   - centre 9:16 crop (talking head, road): the head shots are native 9:16, so nothing is lost
  fit    - centre crop W px wide of the 16:9 frame, scaled to 1080 wide, over a blurred copy (cards, Power BI)
  scroll - rebuilt from the full-page PNG as a vertical scroll (whole pixels per frame)
  end    - vertical end card (gfx/endcard_v.html) with the face-turn-free face clip
Captions move up (MarginV 520) to stay clear of the Reels buttons and caption area."""
import os, subprocess, re

HERE = os.path.dirname(os.path.abspath(__file__))
SEG, G, S, AUD = f"{HERE}/seg", f"{HERE}/gfx", f"{HERE}/../stock", f"{HERE}/audio"
OUT = f"{HERE}/../export"; T = f"{SEG}/vtmp"; os.makedirs(T, exist_ok=True)
PIC = f"{SEG}/picture.mp4"
ENC = ["-r", "30", "-pix_fmt", "yuv420p", "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-an"]
COOL = "eq=saturation=0.72:contrast=1.03,colorbalance=bs=0.06:bm=0.04:rs=-0.04"

def ff(*a):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)

def fill(t0, d, out):
    ff("-ss", str(t0), "-t", str(d), "-i", PIC, "-vf", "crop=608:1080:656:0,scale=1080:1920:flags=lanczos,setsar=1", *ENC, out)

def fit(t0, d, out, w=1500, blur=False, fx=0.5):
    """Cards sit on plain Cream (they are cream-backed already); full-bleed screen recordings get a blurred fill."""
    h = 1080; fh = round(1080 * h / w / 2) * 2
    bg = ("[a]crop=608:1080:656:0,scale=1080:1920,boxblur=40:4,eq=brightness=-0.04[bg];" if blur else
          "[a]crop=8:8:0:0,scale=1080:1920,setsar=1[bg];")      # top-left corner of a card frame = Cream, graded like the shot
    ff("-ss", str(t0), "-t", str(d), "-i", PIC, "-filter_complex",
       f"[0]split[a][b];{bg}"
       f"[b]crop={w}:{h}:(iw-{w})*{fx}:0,scale=1080:{fh}:flags=lanczos[fg];[bg][fg]overlay=0:(H-h)/2,setsar=1", *ENC, out)

def scroll(img, d, out, x0, w, px, grade):
    h = round(w * 16 / 9 / 2) * 2
    ff("-loop", "1", "-framerate", "30", "-i", img, "-vf",
       f"crop={w}:{h}:{x0}:'{px}*n',scale=1080:1920:flags=lanczos,{grade},setsar=1", "-t", str(d), *ENC, out)

def end(d, out):
    """Vertical end card; face (cut around the head turn, see build.py) appears at 1.0 s in a rounded frame."""
    ff("-loop", "1", "-framerate", "30", "-i", f"{G}/endcard_v.png", "-i", f"{SEG}/face_end.mp4", "-filter_complex",
       "[1]fps=30,scale=480:-2,crop=480:560:0:150,format=rgba,geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':"
       "a='if(gt(hypot(max(0,abs(X-240)-212),max(0,abs(Y-280)-252)),28),0,255)'[f];"
       "[f]fade=in:st=0:d=0.4:alpha=1,setpts=PTS-STARTPTS+1.0/TB[ff];"
       "[0][ff]overlay=x=300:y=750:enable='gte(t,1.0)':eof_action=pass,eq=saturation=1.05,colorbalance=rs=0.03:rm=0.02:bs=-0.03,setsar=1",
       "-t", str(d), *ENC, out)

# (16:9 timeline start, duration, layout) - mirrors build.py's shot list
B = [0, 10.5, 18.5, 31.3, 41.7, 51.7, 64.5, 75.8]
shots = [
 (B[0], 2.6, "fill"), (B[0] + 2.6, 2.4, "fill"), (B[0] + 5.0, 5.5, ("scroll", f"{S}/dash-fullpage.png", 120, 1680, 2, COOL)),
 (B[1], 3.5, ("fit", 1300)), (B[1] + 3.5, 4.5, "fill"),
 (B[2], 12.8, ("scroll", f"{G}/sheet.png", 0, 1500, 3, COOL + ",vignette=PI/4")),
 (B[3], 2.2, "fill"), (B[3] + 2.2, 8.2, ("fit", 1150)),
 (B[4], 4.2, ("fit", 1760)), (B[4] + 4.2, 2.6, ("fit", 1400, True, 0.55)), (B[4] + 6.8, 3.2, ("fit", 1340)),
 (B[5], 4.0, ("fit", 1800)), (B[5] + 4.0, 4.6, "fill"), (B[5] + 8.6, 4.2, ("fit", 1400, True, 0.0)),
 (B[6], 3.4, ("fit", 1340)), (B[6] + 3.4, 3.3, ("fit", 1400, True, 0.5)), (B[6] + 6.7, 4.6, "fill"),
 (B[7], 5.3, ("fit", 1700)), (B[7] + 5.3, 7.5, "end"),
]
parts = []
for k, (t0, d, lay) in enumerate(shots):
    out = f"{T}/{k:02d}.mp4"; parts.append(out)
    if lay == "fill": fill(t0, d, out)
    elif lay == "end": end(d, out)
    elif lay[0] == "fit": fit(t0, d, out, lay[1], blur=lay[2] if len(lay) > 2 else False, fx=lay[3] if len(lay) > 3 else 0.5)
    else: scroll(lay[1], d, out, *lay[2:])
lst = f"{T}/list.txt"; open(lst, "w").writelines(f"file '{p}'\n" for p in parts)
WAL = "0x5A3A26"
ff("-f", "concat", "-safe", "0", "-i", lst, "-vf",
   f"fade=in:st=0:d=0.3:color={WAL},fade=out:st={B[3] - 0.35}:d=0.35:color={WAL}:enable='lt(t,{B[3]})'", *ENC, f"{SEG}/picture_v.mp4")

# captions: same events, vertical styles and positions
ass = open(f"{HERE}/captions.ass").read()
ass = ass.replace("PlayResX: 1920", "PlayResX: 1080").replace("PlayResY: 1080", "PlayResY: 1920")
ass = re.sub(r"Style: Cap,Inter,56,(.*?),3,14,0,2,120,120,70,1", r"Style: Cap,Inter,60,\1,3,14,0,2,90,90,520,1", ass)
ass = re.sub(r"Style: Txt,Inter Display,58,(.*?),3,18,0,7,110,110,96,1", r"Style: Txt,Inter Display,54,\1,3,18,0,7,70,90,330,1", ass)
ass = ass.replace(r"\move(70,96,110,96,0,280)", r"\move(60,330,80,330,0,280)")
open(f"{HERE}/captions_v.ass", "w").write(ass)

# lower third: the tag (1920x1080 overlay, box 89-401 x 730-950) at the top: the refresh card fills the middle
B4 = B[3]
ff("-i", f"{SEG}/picture_v.mp4", "-loop", "1", "-framerate", "30", "-i", f"{G}/lowerthird.png", "-i", f"{AUD}/mix.wav",
   "-filter_complex",
   f"[1]crop=340:240:75:720,format=rgba,fade=in:st={B4 + .4}:d=0.3:alpha=1,fade=out:st={B4 + 5.6}:d=0.3:alpha=1[lt];"
   f"[0][lt]overlay=60:200:enable='between(t,{B4 + .4},{B4 + 6})':shortest=1,ass={HERE}/captions_v.ass[v]",
   "-map", "[v]", "-map", "2:a", "-t", "88.6", "-c:v", "libx264", "-crf", "19", "-preset", "medium", "-pix_fmt", "yuv420p",
   "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"{OUT}/tuesday-problem_reels_v9_9x16.mp4")
print("vertical done")

---
title: "Video Style Guide: logistics data videos"
subtitle: "The editing structure every video follows. Version 1.9, 15 Dec 2026"
---

# How to use this guide

- **It is the rulebook.** Every video (single or batch) follows it unless a brief says otherwise.
- **It is a living document.** When an edit makes a better decision, change the rule here, add a line to
  the changelog at the end, and rebuild the PDF (`docs/build-style-guide-pdf.sh`).
- **Values, not adjectives.** Every rule below is a number, hex colour, font or file, so a person, CapCut
  or a script can apply it the same way every time.
- **Reference build:** `projects/2026-12-tuesday-problem/` (Video 1B). Its `work/build.py` and
  `work/finish.py` implement this guide in ffmpeg.

# 1. Brand: the brown palette

Brown fits the niche: freight, wood pallets, cardboard, diesel, earth. It is also the colour of the
narrator's shirt in the talking-head footage, so the on-screen graphics match the person.

| Name | Hex | Use |
| --- | --- | --- |
| Espresso | `#2B1D14` | Caption box, end-card background, text on light backgrounds |
| Walnut | `#5A3A26` | On-screen text box, lower third, card top borders, dip transitions |
| Maroon | `#6E2A2A` | Accent only (matches the shirt); never for text |
| Caramel | `#D69A4E` | Keyword highlight, arrows, accent lines. **The only "loud" colour** |
| Cream | `#F4ECE1` | B-roll background, caption text |
| Sand | `#E6D8C3` | Secondary text on dark backgrounds |

Rules: one caramel element per frame competes for attention at most. Never pure white (`#FFF`) or pure
black backgrounds: use Cream and Espresso.

# 2. Typography

| Element | Font | Weight | Size at 1080p |
| --- | --- | --- | --- |
| Captions | Inter | Bold | 56 px |
| On-screen statement | Inter Display | ExtraBold | 58 px |
| Headings in graphics | Inter Display | ExtraBold | 64–96 px |
| Body in graphics | Inter | Regular | 24–36 px |

Inter is free (SIL Open Font License, from Google Fonts). If CapCut does not list it, install it on the device and pick it as a system font.

# 3. Subtitles (captions)

- **Style:** Cream text (`#F4ECE1`) on a solid Espresso box (`#2B1D14`, 100 % opacity, 14 px padding).
  A solid box reads on both light dashboards and dark footage; outlines alone failed on cream cards.
- **Keywords:** 1 per caption at most, in Caramel (`#D69A4E`). Pick the word that carries the cost or the
  benefit: *fuel, margin, every week, confidence, freight, message*.
- **Chunking:** 2–5 words per caption, broken at natural phrase boundaries, never mid-phrase.
- **Position:** bottom centre, 70 px from the bottom edge (16:9). In 9:16, 22 % from the bottom, so the
  platform's buttons don't cover it.
- **Timing:** from script-aligned word timings; each caption stays until the next one starts
  (max +0.25 s after the last word). 60 ms fade in and out.
- **Source of truth:** captions are typed from the **script**, never from auto-captions. Speech
  recognition misheard "fuel" as "fare" and "fail" in Video 1B.

# 4. On-screen statements (the script's TXT track)

- Walnut box (`#5A3A26`), Cream text, Inter Display ExtraBold 58 px, top-left (110 px from left, 96 px from top).
- Enters with a 40 px slide from the left plus a fade (280 ms); leaves with a 220 ms fade.
- One statement on screen at a time, 4–6 s each, max 7 words.

# 5. Lower third

- Caramel bar (12 px) + Walnut panel, name in Inter Display ExtraBold 56 px Cream, role in Inter 30 px Sand.
- Bottom-left, 110 px from the left, 175 px from the bottom (clears the captions).
- Shown the first time the narrator appears, for about 5.5 s, 300 ms fades.
- File: `projects/2026-12-tuesday-problem/work/gfx/lowerthird.html` (rendered to a transparent PNG).

# 6. Video style

| Part | Rule |
| --- | --- |
| Format | Master in 16:9, 1920×1080, 30 fps. Cut 9:16 (1080×1920) from the same timeline. |
| 9:16 Reels cut | `work/vertical.py`, same timeline and mix. Per shot: face and road = centre 9:16 crop (the face clip is native 9:16); chart zooms = centre crop (the zoom target is centred); cards = fitted on plain Cream; screen recordings = fitted over a blurred copy; page scrolls rebuilt as vertical scrolls; vertical end card (`gfx/endcard_v.html`). Captions MarginV 520, statements at y 330, name tag top-left at y 200, all clear of the Reels buttons. |
| 40 s short | `work/short.py`. VO at **1.2×** with rubberband (pitch and formants kept), cut by dropping whole phrases (the `KEEP` table), every cut snapped to the quietest 20 ms near the phrase boundary, 0.1 s between kept phrases. Shots 1.3–3.5 s, cuts on phrase starts, faster scrolls (4–7 px a frame). Video 1B short: 41.4 s. |
| Cut-downs (TikTok, Snap ad) | `work/clips.py` cuts the 41 s short between phrases and adds its 2.3 s end card. Snap ad ≈ 10 s (pain hook + ask); TikTok clips 13–17 s, one story stage each, with a hook line at the top when a clip starts mid-story. TikTok captions use margins 100 (left) / 170 (right) to clear the buttons. Credit the motorway clip only on clips that show it. Plan and post captions: `projects/<video>/CLIPS-TIKTOK-SNAP.md`. |
| Length | 90–100 s for story ads; 30–45 s for cut-downs. |
| A-roll (narrator) | Phone, eye level, window light on the face. 9:16 footage sits centred in 16:9 on a blurred, walnut-tinted copy of itself. |
| Camera movement | Tripod or a propped phone for every shot. Handheld talking heads get stabilised (two-pass vidstab, smoothing 30, zoom 4 %). Target: jitter under 2 px a frame at 720p. |
| Exposure | Expose for the face, not the wall. If the background is near clipping, pull highlights (curve 1.0 → 0.93) and lift shadows (0.25 → 0.30). |
| Lip sync | Never lay VO over a face that is talking. Use silent "look to camera" holds (2–3 s) before the VO starts, or put the face in a frame on the end card. |
| Personal footage | Max about 10 s per source clip per video (agreed in Video 1B). |
| Face direction | Use only frames where the narrator faces the camera. Check the talking-head clip every 0.25 s; cut out any stretch where the head turns left or right or drifts off-centre. A visible cut is fine; soften it with a 0.15 s crossfade. |
| Opening | Open on the narrator's face (owner's choice), not on an empty desk or laptop. |
| Identity | Name tag reads only "Austin · Data analyst". No GitHub link, repository name, GitHub badge or "Code: GitHub" text anywhere in the video: mask it in dashboard screenshots. |
| Static shots | Crop in to about 88 % of the frame (rescaled to 1080p): it hides edge clutter and reads calmer than the full frame. No shot of an empty desk or laptop on its own as an ending: it reads as dead air. |
| Colour grade | Problem beats (before the guide appears): cooler, saturation 0.72. Solution beats: warm, saturation 1.05. The shift sells the change without words. |

# 7. B-roll style

- **Source:** your own work only: dashboards, charts, pipelines, GitHub Actions, Power BI. Rendered from the
  repositories at 1920×1080 (`stock/`, `clips/`). Openly licensed stock video (CC0, public domain, CC BY) may be added for
  energy, with the credit in the project README; no stock photos. **Use stock carefully:** short shots (2–5 s),
  only stretches where no number plate, face or company name is readable (log the safe in/out points in `build.py`);
  never sharpen or upscale-enhance it; never let it suggest it shows your own business, customers or country;
  credit it in the post with "changes made".
- **Art style:** flat, clean product UI on a **Cream background** with a soft Espresso drop shadow
  (blur 22, offset 16 px down, 20 % opacity). Card top borders in Walnut; the "result" card in Caramel.
- **Pop-in:** every card scales 88 % → 100 % in 0.35 s with a 2.5 % overshoot (ease-out cubic), then pushes in
  slowly by 3.5 % for the rest of the shot. Nothing on screen is ever fully static.
- **Scrolls:** move a whole number of pixels every frame (`crop` y = px × n, e.g. 6 px for a 6 s page scroll).
  A scroll computed from time (`(ih-1080)·t/dur`) lands on uneven 6/7 px steps and reads as camera shake.
- **Emphasis zoom:** to show one number or range, zoom 2–2.2× toward it with ease-out over 80 % of the shot.
- **Shot length:** 4–6 s in problem beats, 3–5 s in solution beats (energy rises).
- **Screen recordings (OBS, Power BI, GitHub):** before cutting, scan the whole recording for anything private:
  database hosts or connection strings, other windows flashing past, notifications, phone numbers and emails,
  the taskbar. Log the unsafe time ranges in `build.py`, use only the clean ranges, and crop to the app's canvas
  (no title bar or taskbar). Trim on the **input** (`-ss` and `-t` before `-i`): a trim on the output let 0.5 s of
  an unrelated window into Video 1B v3 before it was caught.
- **Data honesty:** show numbers, don't read them aloud. Re-render the dashboard if it refreshes before
  publishing, so the video matches the live page.

# 8. Transitions

| Where | Transition |
| --- | --- |
| Inside a beat | Hard cut on the phrase boundary |
| Problem → guide (story turn) | Dip to Walnut: 0.35 s out, 0.35 s in |
| Into the "how it works" beat | Hard cut + whoosh |
| Card to card | The pop-in is the transition; no extra effect |
| Never | Spins, page curls, glitches, star wipes |

# 9. Sound

| Layer | Source | Level |
| --- | --- | --- |
| Voice-over | Phone or USB mic, quiet room. Chain: high-pass 80 Hz → compressor 3:1 at −24 dB → loudness −16 LUFS per take | Reference |
| Ambient | Room tone from your own location (Video 1B: the desk clip) under the problem beats only | About 21 dB under VO (+12 dB on the raw clip) |
| Soundtrack | **Deep ambient bed** (owner's choice, Video 1B v5): saturated sub drone + dark filtered chord + breathing air. Minor colour under the problem beats, major from the guide's entrance, filter opens at the payoff beat; soft kalimba plucks (pentatonic) from the guide's entrance keep it light; fade out on the end card | About 12–14 dB under VO: bed normalised to −20 LUFS, then −7 dB, ducked while you speak (sidechain 3:1) |
| Sound effects | **From the trade, not cartoons** (owner, short cut): truck pass-by on cuts to the road, indicator ticks, fuel-nozzle click, air-brake hiss, reverse beeper, horn, CB-radio squelch, an engine stall for "until it doesn't", keyboard, cash register (`sound.py`, v10 section). The earlier cartoon set (boing, slide whistle, pops) is retired: it read as artificial. Previously: **Playful and cartoon-like**, timed to the words they comment on (cue sheet in `finish.py`): clock ticks under "Monday morning", slide whistle down/up on "guess low/high", a chomp on "eats your margin", a boing on "gut feel", a sad trombone after "until it doesn't", pops on card entrances and on "no copying, no pasting", sparkles on the guide's name and "already done", a ka-ching on "knowing your numbers". Keep whooshes on the face-to-card cut and into the "how it works" beat | Bus −3 dB; loudest hits about 4 dB under the loudest VO; land in the gaps between words, never on top of a keyword |
| Voice moments | Playful treatment of 4–5 short phrases, words always clear and captions unchanged: pitch down on "guess low", up on "guess high" (rubberband), a radio filter on "whatever the news said", a deflating pitch drop with vibrato on "until it doesn't", a dreamy echo on "while you sleep" | 25 ms crossfades in and out of each treated phrase |
| Master | Final loudness | −14 LUFS integrated, true peak −1.5 dBTP |

**Soundtrack source:** default to the synthesised bed and effects in `work/sound.py` (owned, nothing to license or credit).
For a found track, search Freesound (API key saved on the cloud environment) and Openverse with the licence filter
"commercial use + modification" (CC0 or CC BY), and record the track, author, licence and link in the project README; CC BY needs a
credit line in the post. Openverse's anonymous limit is about 2 searches an hour from this environment; Wikimedia Commons
also rate-limits (HTTP 429) after a few searches, so batch searches and send a plain User-Agent with no personal details.
Avoid CC BY-SA (share-alike would apply to the whole video) and anything marked NC for client work. Video 1B v4 used a
CC BY 3.0 violin track from Jamendo; the owner replaced it in v5 with the deep ambient bed.
**Freesound key:** a network secret on host `freesound.org`, header `Authorization`, prefix `Token`, value = the
"Client secret/Api key" (not the Client id). It still failed to authenticate on 14 Dec 2026; recheck before relying on it. Before publishing, swap it for
a track you are licensed to use (for example the YouTube Audio Library, whose licence terms are shown per
track, or a paid library such as Epidemic Sound or Artlist) and record the licence in the project README.

# 10. Voice-over

- Record each beat 2–3 times; leave 2 s of silence before each take; say "take two" between takes (it makes
  cutting fast).
- Target pace: 2.3–2.6 words per second as recorded, then **sped up 1.08× in the edit** (pitch kept, ffmpeg
  `atempo`), which lands at about 2.6–2.8 words a second. Don't go past 1.12×: it starts to sound rushed.
  Captions are timed from the original word timings divided by the same factor. Above 3 words a second, speech recognition and viewers both lose
  words (Video 1B, beat 2, first take).
- Say the money words clearly: *fuel* and *freight* were misheard in Video 1B.
- Record all beats in one session at one mic distance. Video 1B had a 6–8 dB jump between sessions.

# 11. Story structure (hero's journey sell cut)

| Beat | Length | Picture | Grade |
| --- | --- | --- | --- |
| 1 Ordinary world | 12 s | Real desk → product scroll | Cool |
| 2 The call | 9–10 s | Key chart, zoom to the pain | Cool |
| 3 Refusal | 12–14 s | Messy spreadsheet scroll | Cool, vignette |
| 4 Meeting the guide | 11–12 s | Face hold + lower third → proof card | Dip in, warm |
| 5 Threshold | 11 s | How-it-works diagram → automation proof | Warm |
| 6 Trials and reward | 14–15 s | Tiles → zoom to range → model scores | Warm |
| 7 Return with the elixir | 12–13 s | Secondary charts → live product (no empty-desk shot) | Warm |
| 8 Call to action | 13–14 s | Product top → end card with face | Warm |

# 12. Before publishing: checklist

1. Spoken claims are accurate as the owner states them. Note any qualifiers in the post caption, not the VO.
2. Captions typed from the script; spelling checked.
3. Someone has watched the full export with sound, once on a phone, muted.
4. Soundtrack licence recorded.
5. Personal footage and VO stay out of public repositories (see section 13).

# 13. Files and pipeline

| What | Where |
| --- | --- |
| Rules (this guide) | `docs/VIDEO-STYLE-GUIDE.md` → PDF via `docs/build-style-guide-pdf.sh` |
| Brand graphics (HTML → PNG) | `projects/<video>/work/gfx/` |
| Product footage rendered from repos | `projects/<video>/stock/`, `projects/<video>/clips/` |
| Picture build | `projects/<video>/work/build.py` |
| Captions, sound, mix, export | `projects/<video>/work/finish.py` |
| VO, phone footage, exports | **Not in git** (public repo). Private Google Drive folder per video. |
| Review preview | 1280×720, 2-pass H.264 at 430 kb/s + AAC 96 kb/s, under 7 MB (the Drive connector limit) |

**CapCut:** the same rules apply by hand. Make a CapCut text template for the caption style (Inter Bold 56,
Cream on Espresso box) and the statement style, save the Brown palette as custom colours, and import the
rendered clips and the PNG graphics as media.

# Changelog

- **1.9, 15 Dec 2026:** cut-down rules for TikTok and Snapchat ads (`clips.py`).

- **1.8, 14 Dec 2026:** 40 s short at 1.2× VO (`short.py`); trucking sound effects replace the cartoon set; soft sub pulse under the solution half.

- **1.7, 14 Dec 2026:** 9:16 Reels cut layout rules and `vertical.py`.

- **1.6, 14 Dec 2026:** open on the narrator; no desk/laptop shots; face-direction check; name tag "Austin · Data analyst"; no GitHub anywhere on screen.

- **1.5, 14 Dec 2026:** careful-use rules for stock video; Video 1B v7 adds a CC BY motorway clip (beats 1 and 7).

- **1.4, 14 Dec 2026:** deep ambient synthesised bed replaces the violin track; playful cartoon sound effects and
  voice moments added; bed and room tone raised about 4 dB; static shots cropped in; whole-pixel scrolls (fixes the
  "shaking" opening); no empty-desk ending shot.

- **1.3, 14 Dec 2026:** licensed soundtrack (CC BY) replaces the synth placeholder; music-sourcing rules,
  music-edit recipe and Freesound key setup recorded.

- **1.2, 14 Dec 2026:** screen-recording privacy scan and input-trim rule added; Power BI recording (S11)
  used in beats 5–7 of Video 1B v3.

- **1.1, 14 Dec 2026:** VO sped up 1.08× (Video 1B: 99 s → 88.6 s); talking-head stabilisation and
  exposure rules added; claim check reduced to the owner's statement; licensed-music sourcing and the
  review-preview spec added.

- **1.0, 14 Dec 2026:** first version, written during the Video 1B rough cut. Caption style changed from
  outline to a solid box after outline captions were hard to read on cream cards.

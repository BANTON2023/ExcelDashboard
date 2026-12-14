# Professional review: rough cut v2 (14 Dec 2026)

Reviewer: Claude, the same session that made the edit, so this is a self-review. It was done from frames,
measurements and the build files, not from a full watch with sound. Watch the Drive preview once, with sound,
before trusting it.

**Overall: 6.5 / 10 now. About 8.5 / 10 is reachable** with three changes: real music, on-camera lines for
beats 4 and 8, and real screen recordings for S08 and S11.

## What changed from v1 to v2

| Change | Result |
| --- | --- |
| VO sped up 1.08× (pitch kept) | 99.0 s → 88.6 s; pace about 2.6–2.8 words a second |
| Talking head stabilised (two-pass vidstab) | Jitter 7.4 → 3.2 px and 3.5 → 1.8 px per frame (about −55 %) |
| Talking head exposure fixed | Highlights pulled down, shadows lifted, saturation +12 % |
| Small preview export | 5.9 MB, 720p, uploaded to Drive |

## Movement grades (live footage)

| Clip | Measured | Grade |
| --- | --- | --- |
| Desk / laptop (16:9) | 0.0 px jitter, no drift: locked off | **A** |
| Talking head, before | 2.8 px/frame mean motion, jitter 7.4 px, drift up to 72 px: handheld sway | **C+** |
| Talking head, after stabilisation | Jitter 3.2 px (opening) and 1.8 px (end card); what's left is natural head movement | **B** |
| B-roll motion (pop-in + push) | Smooth and consistent, but it is the same move about 12 times | **B** |

"Jitter" here is how far the frame shakes around its own one-second average path, measured with phase
correlation on 320 px-wide frames and scaled back to the source size.

## What to fix, most important first

1. **Music is the biggest quality gap.** The synthesized pad sounds thin and amateur next to the clean
   picture. Replace it with a licensed track (the Freesound key needs fixing first; see the chat).
2. **The guide is barely on screen.** Your face appears for 2.6 s plus a silent frame on the end card.
   People hire people: record beats 4 and 8 to camera, with the audio from that same take, and use them
   instead of the VO for those beats.
3. **The hook is slow.** The first 3 s are a still desk shot. In a feed, open on movement or tension:
   for example 1.5 s of the forecast-range zoom with "Guess wrong, and the margin's gone." then cut to the desk.
4. **On-screen statements collide with the charts.** In beats 2 and 6 the walnut text box covers the chart
   legend ("Forecast · 80% range"). Move the statement top-right for chart shots, or shift the card down by 80 px.
5. **Too many screenshots in a row.** Seven of eight beats are UI stills. Real screen recordings with a cursor
   (S08 GitHub Actions run, S11 Power BI) would add life. **v3:** S11 is now in beats 5, 6 and 7; S08 is still missing.
6. **Talking-head setting.** The bare white wall is flat and was close to clipping. Sit at 45° to a window,
   with something behind you (shelf, plant, the laptop), framed slightly off-centre. Keep the maroon shirt:
   it matches the brand.
7. **The beat 7 ending shows a Windows lock screen**, which reads as "laptop off", not "done for the day".
   Film the planned shot: you closing the laptop and smiling.
8. **Make a 45–60 s 9:16 cut-down** for LinkedIn and Reels. At 88 s the 16:9 is fine for YouTube; feeds
   reward shorter cuts.

## Honest notes

- The beat 3 spreadsheet is a **mock-up**: real diesel prices from the repo, with invented notes ("call
  Mike", "#REF!") added to look messy. That's normal for illustration, but don't present it as a real
  client's file.
- The numbers on screen are frozen at the 7 Dec 2026 data.

## v5 changes (owner's notes on v4)

- **Sound:** the violin track is gone. A deep ambient bed (sub drone, dark chord, breathing air; minor → major at the
  guide's entrance) plus soft kalimba plucks, all synthesised in `work/sound.py`, so there is no licence to clear.
  The bed sits about 4 dB louder than v4 and is still ducked under the voice.
- **Playful layer:** 22 cartoon sound cues timed to the words (cue sheet in `finish.py`), plus five treated voice
  phrases (guess low/high pitch, radio "news", deflating "until it doesn't", echoed "while you sleep"). The treated
  phrases are level-matched to the dry voice within 0.5 dB, and the captions are unchanged.
- **Picture:** the opening desk shot is cropped in to 88 %. Scrolls now move whole pixels per frame: v4's uneven
  6/7 px steps were the "shake", since the camera itself measured 0 px of movement. The empty-laptop end shot in
  beat 7 is replaced by the tonnage card.
- **Not done:** extra stock video. Wikimedia Commons answered HTTP 429 (rate limit) to almost every search from this
  environment, and no clip's licence could be confirmed, so none was used. Open issue: the "Quote with confidence"
  statement overlaps the Power BI header in beat 7.

## v6

- "Quote with confidence" now shows over the freight card only (beat 7, 1.0–3.35 s), clear of the Power BI header.
- Stock clip (used from v7, supplied by the owner): "Motorway A40: on bridge above the traffic" by Sounds of Changes (Kathinka Engels),
  CC BY 3.0, https://commons.wikimedia.org/wiki/File:Motorway_A40_-_on_bridge_above_the_traffic.webm. upload.wikimedia.org
  answered HTTP 429 to every download from the cloud environment. Save it as `work/stockvid/a40.webm` (git-ignored),
  then re-run build.py and finish.py. It opens beat 1 (2.4 s) and replaces the tonnage card in beat 7 (4.6 s), with its
  traffic sound under both. Credit line if used: "Motorway footage: Sounds of Changes / Kathinka Engels, CC BY 3.0, via Wikimedia Commons".

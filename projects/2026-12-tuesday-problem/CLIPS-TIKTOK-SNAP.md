# Video 1B cut-downs: TikTok and Snapchat ad

All four are cut from the 41 s short (voice at 1.2×), so they share its look, sound and captions. They are built by
`work/clips.py` and saved in `export/clips/`, which is not in git.

| File | Length | Where it is cut from (short's timeline) | Motorway credit needed? |
|---|---|---|---|
| `snap-ad_10s` | 10.2 s | 0.0–1.47 + 7.49–13.95 + end card 39.07–41.4 | No |
| `tiktok-1_the-monday-guess` | 16.3 s | 0.0–13.95 + end card | **Yes** |
| `tiktok-2_until-it-doesnt` | 16.1 s | 13.95–27.71 + end card | No |
| `tiktok-3_see-whats-coming` | 13.7 s | 27.71–41.4 (ends on the full call to action) | **Yes** |

Every cut falls between phrases. None splits a word.

Credit line for clips with the motorway:
*Motorway footage: Sounds of Changes / Kathinka Engels, CC BY 3.0, via Wikimedia Commons; trimmed and graded.*

---

## Snapchat ad (10 s)

**Why this cut:** a Snap ad has about two seconds to stop the thumb. The strongest pain line in the film is the
low/high trap. It makes sense on its own, it has the funniest sound cues (brakes, reverse beeper, horn, a truck
driving off), and it lands on a face and a clear ask.

| Clip time | Picture | Voice-over | Sound |
|---|---|---|---|
| 0.0–1.5 | Austin to camera | "If you run trucks," | Low ambient bed |
| 1.5–4.6 | Diesel chart pops in | "Guess low, and the job eats your margin." | Air brakes, reverse beeper |
| 4.6–7.9 | Zoom to the forecast range; "Guess wrong, and the margin's gone." | "Guess high, and the customer goes to someone cheaper." | Horn, truck driving off |
| 7.9–10.2 | End card: "Want one for your business? Message me." + face | "Let's build yours." | Horn toot-toot |

**Ads Manager settings (suggested):**
- **Brand name:** your name.
- **Headline:** "Stop guessing fuel costs" (24 characters).
- **Call-to-action button:** the one that opens a chat or message with you.

Snap puts its own brand line at the top and the button at the bottom. The captions sit in the middle, so they stay
clear of both. Check the placement once in the Ads Manager preview.

**Snapchat caption (Story or Spotlight, organic):**
> Guess low: margin gone. Guess high: customer gone. 🚛 I built a fix, DM me "DIESEL".

---

## TikTok 1: "The Monday guess" (16 s)

**Role:** the hook clip. It plays the full ordinary world and the trap, then the ask. Post it first.

**Script as it plays:**
> If you run trucks, Monday morning, you're quoting jobs for next month… and you're guessing what fuel will cost.
> Guess low, and the job eats your margin. Guess high, and the customer goes to someone cheaper. … Let's build yours.

**On screen:** "Every Monday, the same question." / "Guess wrong, and the margin's gone." / end card.

**TikTok caption:**
> Every Monday: quote the job, guess the fuel. Which way do you usually guess? 👇
> #trucking #truckinglife #owneroperator #freight #logistics #smallbusiness
> Motorway footage: Sounds of Changes / Kathinka Engels, CC BY 3.0, via Wikimedia Commons; trimmed and graded.

The caption ends on a question to pull comments, which help reach on TikTok.

---

## TikTok 2: "Until it doesn't" (16 s)

**Role:** the turn. It covers the old way failing and you stepping in. It starts mid-story, so it opens on the hook
line **"How most fuel quotes get made:"**.

**Script as it plays:**
> So most of us fall back on gut feel… It works… until it doesn't. *(engine dies)*
> I'm Austin. So I built one for this exact problem. It pulls official government data on its own, every week.
> … Let's build yours.

**On screen:** the hook line → spreadsheet → dip to brown → you with "Austin · Data analyst" → refresh card →
Power BI "rows loaded" → "Updates itself every week." → end card.

**TikTok caption:**
> Gut feel works… until it doesn't. 🛻💨 So I built a fuel forecast that updates itself every week.
> #trucking #dispatcher #freightbroker #logistics #dataanalytics #powerbi

---

## TikTok 3: "See what's coming" (14 s)

**Role:** the payoff and the ask. It opens on the hook line **"A fuel forecast that tells you how sure it is"**.

**Script as it plays:**
> You see what's coming: where fuel is heading over the next six months, and how sure the forecast is.
> Now Monday looks different. If your business runs on numbers you can't see coming, send me a message. Let's build yours.

**TikTok caption:**
> A forecast that admits how sure it is > a guess that pretends to know. 📈 Want one for your numbers? DM me.
> #trucking #logistics #forecasting #dataanalyst #smallbusiness #freight
> Motorway footage: Sounds of Changes / Kathinka Engels, CC BY 3.0, via Wikimedia Commons; trimmed and graded.

---

## Posting order and notes

1. **Week 1:** TikTok 1 (Mon), TikTok 2 (Wed), TikTok 3 (Fri). Each works alone, and together they tell the whole
   story. Pin TikTok 1 to your profile.
2. **The full 41 s short** also works on TikTok. Post it after the three, for viewers who want the whole story.
3. **Snap ad:** run the 10 s cut. Swap the headline before you swap the video. It's the cheapest thing to test.
4. **Safe zones:**
   - TikTok's buttons run down the right edge, so these clips use a wider right margin for captions (170 px against 100 px).
   - The top 300 px and the bottom 520 px are kept free of text in every clip.
5. **Sound:** keep the original audio on TikTok. Don't add a trending sound over it: that would bury the voice and the
   sound gags.

---

## New TikTok scripts to record (talking head, 15–25 s each)

These continue the series. You record them to camera; the B-roll comes from the existing `stock/` images and the
Power BI recording, and they're cut with the same pipeline. Claims stay within what the dashboard does.

### Script A: "Why your fuel guess is always wrong" (≈18 s)

| | Line | Picture |
|---|---|---|
| Hook (0–2 s) | "Your fuel guess isn't bad. It's just backwards." | You, close |
| Body | "Most of us price next month off last month. But diesel doesn't care about last month." | Diesel chart, history only |
| Turn | "So I built a forecast that looks forward, six months out, with a range, not just one number." | Zoom to the forecast range |
| CTA | "Want one for your costs? Message me." | End card |

### Script B: "The Tuesday thing" (≈15 s)

| | Line | Picture |
|---|---|---|
| Hook | "Every Tuesday, my dashboard updates itself. I don't touch it." | You, then the refresh card |
| Body | "It pulls the latest diesel prices from the EIA and freight data from FRED, retests four models, and keeps the one with the smallest miss." | Power BI "rows loaded", refresh history |
| CTA | "If you're still copying numbers into a spreadsheet, let's talk." | End card |

### Script C: "How sure is the forecast?" (≈20 s)

| | Line | Picture |
|---|---|---|
| Hook | "Any forecast that sounds 100 % sure is lying to you." | You |
| Body | "Mine shows a range. If the range is wide, I know to quote with a buffer. If it's tight, I can sharpen my price." | Forecast range zoom |
| Proof | "And every week it checks its own past predictions." | Model-scores table |
| CTA | "Want this for your business? Message me." | End card |

Recording tips:
- Face the camera the whole time (the face-direction rule).
- Shoot in the same spot and light as before.
- Leave 1 s of silence before and after each line, so the cuts land in pauses.

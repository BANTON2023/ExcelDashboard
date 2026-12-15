# Tuesday Problem: ad-set review and proposed plan (awaiting approval)

Status: **proposal only. No video has been changed.** Nothing below will be cut until Austin approves.

## 1. Critical review of the four cut-downs, judged as ads

Ads are served one at a time to people who have never seen Austin. I cut the 41 s short into consecutive
parts, as if they were episodes of a series. That was the wrong model.

| Ad | Hook (0–2 s) | Story complete? | Main failure |
|---|---|---|---|
| snap-ad_10s | Quiet face line "If you run trucks…" | No guide, no product | Viewer never learns what Austin builds. "Let's build yours". Build what? |
| tiktok-1 | Same quiet opener | Problem only | Ends on the problem; no solution, no proof |
| tiktok-2 | "So most of us…" (a mid-sentence opener) | Middle only | Starts with a connective; no stakes, weak CTA |
| tiktok-3 | "you see what's coming" | Solution only | No problem, so the solution has nothing to solve |

Root causes:
1. **No standalone arc.** Each piece is a slice of one story, not a story.
2. **Weak first second.** The face line is calm and there is no on-screen hook and no pattern interrupt.
   On TikTok and Snap that is the part that decides whether the ad gets watched at all.
3. **Too much dashboard.** Most of the screen time is dashboard scrolls that cannot be read on a phone.
4. **No destination.** "Let's build yours" does not say where to tap: WhatsApp, a form or a booking link.
5. **No proof.** Nothing shows why to believe Austin, for example "error under X% last quarter",
   "built for N fleets", or a 3-second result.
6. **Audience mismatch risk.** The motorway clip shows European cab-over trucks. A US owner-operator will
   notice, and it costs credibility. The data is US (EIA diesel, FRED), so the market looks like US
   trucking. Please confirm.
7. **Compliance.**
   - The motorway clip is CC BY 3.0, so the credit must go in the ad text.
   - "Official government data" should be worded precisely (EIA is government; FRED republishes others).
   - Platform review is stricter on paid ads than on organic posts.

**Verdict (ads-reviewer lens): kill all four as ads.** They are fine as organic snippets. The VO, the brown
template, the industry SFX and the 1.2× pacing are reusable.

## 2. Script B: voice or video?

As written, Script B was **on camera** (talking head), so it needs filming. It can work **voice-only over
stock**.

Recommendation: per concept, **one 2-second on-camera hook take** (face sells trust on TikTok) plus a VO for
the rest over stock. That is a small shoot: about 10 hook takes in one 20-minute session and all VOs in one
sitting.

## 3. Proposed ad set (needs approval)

**Structure for every ad (TikTok 18–25 s; Snap 6–10 s cut of the same ad):**

| Time | Stage | What's on screen |
|---|---|---|
| 0–2 s | Hook | Face or truck, big brown text hook, one SFX hit (air brake or horn) |
| 2–6 s | Problem | Stock: fuel pump, invoice, phone call. Caption |
| 6–9 s | Stakes | What a bad guess costs, in money words |
| 9–11 s | Guide | Austin, one line: "I'm Austin. I build fuel forecasts for fleets." |
| 11–15 s | Plan / proof | **One** 2–3 s cropped proof shot, plus 3 steps as text |
| 15–19 s | Success | New Monday: quote sent, calm, truck rolling |
| 19–22 s | CTA | "Tap to message me on WhatsApp", with the destination on the end card |

**Four concepts, three hooks each = 12 TikTok ads + 4 Snap cut-downs:**

| Concept | Angle | Hook examples |
|---|---|---|
| A Monday Guess | Pain | "Your fuel quote is a guess." / "Diesel moved again. Your quote didn't." / "Truckers: stop guessing Monday's fuel." |
| B Gut Feel | Contrarian | "Your gut is a bad forecaster." / "I asked 10 owners how they price fuel…" / "Gut feel cost one fleet…" (only if true) |
| C Honest Forecast | Curiosity | "A forecast that admits when it's unsure." / "What if your forecast told you how sure it is?" |
| D Time Back | Outcome | "Get Monday morning back." / "Quote in 5 minutes, not 50." (only if true) |

New shots needed, so nothing already shot is repeated:
- Hook takes: Austin on camera, a new location and new framing.
- US trucks (Peterbilt/Kenworth style).
- Fuel pump close-up; a phone call or WhatsApp; hands on an invoice.

## 4. Credit risk report

- **Where it is:** a separate public repo, `BANTON2023/freddie-mac-credit-risk`: `REPORT.md`, SQL marts,
  charts in `outputs/`, and a Power BI report. It is not in this repo.
- **Strong findings:**
  - Vintage drives default: 9.2% for 2007 loans vs 0.9% for 2012.
  - COVID was a delinquency crisis, not a loss crisis: 97% of 2019 defaults cured.
  - Scorecard AUC 0.853.
  - Recalibration fixed the overestimate: 2.54% predicted → 1.03% vs 1.22% actual.
- **Best uses:**
  1. A LinkedIn carousel or article and a portfolio piece. This is safe under the data terms because only
     aggregates are published.
  2. A separate future ad set aimed at **lenders, equipment-finance and freight-factoring firms**. The
     method transfers, but the data is mortgages, and the ads must say so honestly.
- **Caveat:** the Freddie Mac loan-level data terms are non-commercial. Read the current terms before any
  paid ad uses the findings, or advertise the *skill* without quoting the findings.
- Recommendation: keep it **out of this trucking ad set**. One audience per ad set.

## 5. What I need from Austin (decisions and connections)

1. **Destination:** WhatsApp click-to-chat, a landing page, or a platform lead form?
2. **Market:** US trucking? (This decides the truck stock, the currency and the wording.)
3. **Stock source with a commercial licence. Pick one:**
   - Pexels or Pixabay: a free API key, saved through the secure credential form (I will prompt you),
     plus network hosts allowed.
   - Adobe Stock through the connected Adobe connector. It may cost per licence.
   - You film the B-roll yourself.
4. **Music:** keep the synthesized brown bed (no licence risk), or a licensed track (TikTok Commercial
   Music Library for TikTok only)?
5. **Ad count:** the full 12 + 4, or start with 4 ads (one hook per concept) and add more once you know
   which concept wins?
6. **Ads Manager:** TikTok and Snap ad accounts. Uploading is manual and I cannot connect to them from
   here.
7. **Proof point:** is there a real, checkable number (forecast error, clients, time saved) that we can
   say?

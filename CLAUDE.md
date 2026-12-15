# Project memory

## Video work
- Any video edit, script, caption, B-roll or sound decision follows `docs/VIDEO-STYLE-GUIDE.md`.
- When a decision changes during an edit, update that guide, add a changelog line, and run
  `docs/build-style-guide-pdf.sh` so `docs/VIDEO-STYLE-GUIDE.pdf` stays in step.
- Reference implementation: `projects/2026-12-tuesday-problem/work/build.py` (picture) and `finish.py`
  (captions, sound, export). Copy the folder for a new video and change the beat tables.
- This repository is public: never commit VO audio, phone footage of people, or exports. They live in
  `work/vo`, `work/audio`, `work/seg`, `export` (git-ignored) and in the user's own storage.
- Captions are typed from the script, never from speech recognition.

## Working rule: plan first, edit after approval
- When Austin asks for ideas, a review or a plan, deliver ideas, a review or a plan. Do not cut, render or
  re-edit video until he approves the plan in writing. Ask for the decisions only he can make.
- If the idea or structure needs changing, say so and why before doing anything.

## Ad sets (TikTok, Snapchat, Reels): the default for new videos
- Videos are paid ads in an ad set, not an ordered organic series. Every ad is served alone to a cold
  viewer, so every ad must make sense on its own and carry a complete mini hero's journey:
  hook (0–2 s) → problem → stakes → guide (Austin, one line) → plan/proof → success → one CTA with a
  named destination.
- Catchy first: the first 2 seconds carry a spoken hook, an on-screen text hook and a picture that
  stops the scroll.
- Show little dashboard: at most one proof shot of 2–3 s, cropped so it can be read on a phone. The story
  is told with people, trucks and places.
- Batch production:
  - Write ad-length scripts (Snap 6–10 s, TikTok 15–30 s) with several hook variants per concept, so
    hooks can be swapped without re-editing the body.
  - Shoot all on-camera hooks in one session and record all VOs in one session. Edit with the existing
    brown template and pipeline.
  - Name each file `concept_hook_length_version`.
- Do not reuse shots already used in an earlier ad set unless Austin asks. Keep a shot log per project.
- Every script and every cut goes through the `ads-reviewer` agent (`.claude/agents/ads-reviewer.md`)
  before shooting and before upload.
- Licences must cover paid ads: stock, music and data. CC BY credit goes in the ad text. Freddie Mac
  loan-level data is non-commercial: no paid ads built on the credit-risk findings without checking the
  terms first.

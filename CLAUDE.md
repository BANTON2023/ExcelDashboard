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

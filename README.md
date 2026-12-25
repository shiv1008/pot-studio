# POT Master Studio v4 — CITS / NIMI Principles of Teaching PWA

![Bilingual](https://img.shields.io/badge/Language-English%20%2B%20%E0%A4%B9%E0%A4%BF%E0%A4%82%E0%A4%A6%E0%A5%80-059669?style=for-the-badge)
![Offline PWA](https://img.shields.io/badge/PWA-Offline%20Ready-2563EB?style=for-the-badge)
![MCQs](https://img.shields.io/badge/CBT%20Bank-100%20MCQs-7C3AED?style=for-the-badge)
![SM--2](https://img.shields.io/badge/Flashcards-60%20SM--2%20SRS-D97706?style=for-the-badge)

A **modern, offline-first, dual-language (English + हिंदी)** study app built for **CITS / CTI / ITI Principles of Teaching (Training Methodology)** trainees — with realistic **Neural / Studio MP3 narration**, **SM-2 Spaced Repetition flashcards**, a **100-question DGT 2026 CBT Simulator**, **14 vector diagrams**, and a **printable Lesson & Demo Plan Builder** for teaching practice and future instructor careers.

---

## Highlights (v4 Ultimate)

| Area | What's Inside |
| --- | --- |
| **Dual Language Toggle** | Instant `EN` · `हिं` · `दोनों` switch in the frosted header across all 12 units, MCQs, flashcards, diagrams, glossary, and UI |
| **Realistic Human-Like Voice** | Conversational scripts (233 EN + 233 HI), smart neural voice auto-ranking (`★ Natural` / `● Google`), Pitch/Pause sliders, 4 presets, Sleep Timer, Loop Card, live audio waveform bars, **AND** 1-click **GitHub Actions Studio MP3 generator** (`edge-tts` Indian English & Hindi neural voices!) |
| **SM-2 Spaced Repetition** | 60 bilingual flashcards with `Again / Hard / Good / Easy` intervals (`1d → 6d → 15d → ...`) and **Due Today** smart tracking |
| **DGT 2026 CBT Simulator** | **100 bilingual MCQs** matching the real 2-hour CITS CBT pattern (`40% CBT Pass · 60% Practical`), with **Question Palette**, **Mark for Review**, **Weak-Unit Drill**, and **Mistake Bank** |
| **Active Recall Tools** | **Blur Self-Test** inside every unit's Cheat Sheet, **Notebook Pen-Color Copy Mode**, **Daily Streak & XP**, **Exam Countdown**, **Reading Progress Bar**, and **Global Search (`🔍` / `Ctrl+K`)** |
| **14 Vector Diagrams** | Crisp pinch-zoom SVGs including **Internal vs External Validation (SPT060301)** & **Dale's 3 Learning Modes (Enactive–Iconic–Symbolic)** |
| **Future Career Tool** | **Interactive Lesson Plan & Demo Plan Builder** with Bloom's action verb chips, automatic **>30 min Demo warning**, and printable HTML export |
| **Modern Mobile UI** | Frosted glass header, Aurora dark/OLED mode, adjustable font size (`A- / A / A+`), SVG bottom nav, smooth animations |

---

## Quick Update Guide (Existing `pot-studio` Repo)

1. Extract **`POT_Master_Studio_PWA_v4_Ultimate.zip`**.
2. Open your **`pot-studio`** repo on GitHub → **Add file → Upload files**.
3. Upload **all files from inside `pot-master-studio-pwa/`** (replacing `index.html`, `sw.js`, `manifest.json`, and icons; all user progress stays safe because `localStorage` key `pot_mobile_studio_v1` is unchanged!).
4. Click **Commit changes**, wait 1–2 minutes, then reopen your installed app online (or tap **More → Phone Guide → Check for Updates**), close and reopen once.

---

## 1-Click Human-Like Cloud Voices (Free, No PC Python Needed!)

Because browser drag-and-drop sometimes skips hidden `.github` folders, add the workflow once on GitHub:

1. In your `pot-studio` repo, click **Add file → Create new file**.
2. Name it exactly: **`.github/workflows/generate-audio.yml`**
3. Paste the contents of `.github/workflows/generate-audio.yml` from this ZIP and click **Commit changes**.
4. Open the **Actions** tab → **Generate Realistic Neural MP3 Audio** → **Run workflow**.
   - First try **`unit: 1`** with **`en-IN-NeerjaExpressiveNeural`** + **`hi-IN-SwaraNeural`** to preview (~30 seconds!).
   - Then run **`unit: 0`** to generate all 12 units (`both` / `en` / `hi`) — GitHub automatically creates `audio/` + `audio/index.json` and commits them to your repo!
5. Within 1–2 minutes, your app's Audio Settings badge turns green (**`Studio MP3 (...)`**) and every classmate hears the exact same natural human-like neural voice — cached offline automatically after first play!

*(Prefer generating offline on Windows/Mac? Run `pip install edge-tts && python generate_audio.py --lang both` locally and upload the `audio/` folder in batches of ~100 files.)*

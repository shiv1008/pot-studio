# POT Master Studio v5 — 14-Unit CITS / NIMI Bilingual Learning Studio

Upgraded to the complete **14-Unit NIMI Training Methodology (3 Months, CITS)** syllabus (`Theory 2.1.01` – `2.14.01`), mistake-free in both **English** and **Hindi (हिंदी)**.

## What's New in v5
- **Complete 14 Units:** Adds **Unit 9 (Counseling & Mentoring)**, **Unit 10 (Entrepreneurship Development)**, dedicated **Unit 12 (Interpret NSQF & QP)**, and fixes all Hindi TOC/translation errors from the source manual.
- **4 Seamless Learning Experiences Inside Every Unit:**
  1. **Read & Learn:** Instant `EN / हिं / दोनों`, Blur-to-Recall, Pen-Color Notebook Copy Mode, and **Copy-Ready Exam Summary** (formatted for copying cleanly into a physical notebook).
  2. **Hear, Read & Learn:** Synchronized card-by-card playback with live highlight, auto-scroll, loop, breathing pause, sleep timer & auto-next (`Unit 1 → 14`).
  3. **Watch, Read, Hear & Learn:** Interactive **HTML5 Canvas Animated Visual Syllabus Cinema** (56 animated scenes across all 14 units) with synchronized EN + हिंदी subtitles, chosen-accent narration, speed/scrub controls, fullscreen, and `.webm` video save.
  4. **My Notebook:** Docked slide-up **Quick Notebook** usable *while* reading, listening, or watching + full My Notes tab with one-tap **"+ Note"** capture on cards, Cornell/Exam prompts, JSON backup, and **Printable Lined-Notebook Sheet**.
- **15 Realistic Non-Robotic Voices & Accents:** Indian English (default), Indian Hindi, British, American, Australian, Irish, Scottish, Nigerian, Japanese, Russian, Italian, Korean, French, German, and Spanish.
- **4 Instructor-Grade Upgrades:**
  - **5× Faster Parallel Cloud MP3 Generator** (`generate_audio.py` + `.github/workflows/generate-audio.yml`)
  - **36-Min Micro-Teaching Timer + 5-Point Teach-Back Scorecard**
  - **Interactive 10-Level NSQF Explorer + Personal SWOT Matrix + 2-Page A4 CV Checker + 3/6/12/36-Month CPD Planner**
  - **152 Bilingual MCQs** (tagged L1/L2/L3) & **85 SM-2 Spaced Repetition Flashcards**

## How to Upload to GitHub (`shiv1008/pot-studio`)
1. Extract **`POT_Master_Studio_PWA_v5_14Units.zip`** on your phone or PC.
2. Upload **`index.html`**, **`manifest.json`**, **`sw.js`**, **`generate_audio.py`**, **`narration_scripts_v5.json`**, and **`README.md`** into the **root** of your `shiv1008/pot-studio` repo (replacing the old v4 files).
3. Update **`.github/workflows/generate-audio.yml`** inside `.github/workflows/` (open the existing file on GitHub, tap the pencil Edit icon, and paste the new v5 `.github/workflows/generate-audio.yml` content).
4. Wait ~1 minute for GitHub Pages to deploy, then open your live app and refresh once!

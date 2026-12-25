# POT Master Studio v3 — Realistic Voice Studio (EN + हिंदी)

This update keeps all existing progress (`localStorage` key `pot_mobile_studio_v1` unchanged) and upgrades **Audio Read & Listen** to sound smoother and more natural.

## What's New in v3
- **Smart Neural Voice Auto-Ranking:** Automatically detects and selects the highest-quality installed browser voice (`Natural` / `Neural` / `Online` / `Premium` / `Enhanced` / `Google`), with quality star badges (`★ Natural`, `● Google`, `○ Standard`) inside the dropdowns.
- **Voice Style Presets:** 1-tap buttons for **Calm (0.90x)**, **Natural (0.98x)**, **Warm Deep**, and **Recap (1.28x)**.
- **Pitch & Breathing Pause Sliders:** Fine-tune vocal warmth (`0.75`–`1.25`) and natural gaps between sentences and cards (`0`–`900ms`).
- **One-Tap Test Buttons:** Test **English** and **Hindi** voices instantly, or play a **Local MP3** directly from your phone.
- **Cleaned Narration Scripts (233 EN + 233 HI):** Fixed Hindi `mm` splicing bugs (`Commentator`, `Committee`), double punctuation, choppy connectors, and awkward acronym spacing.
- **Ready for Studio MP3 Clips:** Automatically uses `./audio/index.json` + MP3 files if you later generate them using **`POT_Studio_MP3_Voice_Generator.zip`**, with offline caching via `sw.js` (`pot-studio-audio-v1`).

## Updating Your Existing GitHub Pages Repo (`pot-studio`)
1. Extract **`POT_Master_Studio_PWA_v3_RealisticVoice.zip`**.
2. Open your **`pot-studio`** repo on GitHub → **Add file → Upload files**.
3. Upload **all 10 files from inside `pot-master-studio-pwa/`** directly to the root (replacing `index.html`, `sw.js`, `manifest.json`).
4. Click **Commit changes**, wait 1–2 minutes, then reopen your app online (or tap **More → Phone Guide → Check for Updates**), close and reopen once.

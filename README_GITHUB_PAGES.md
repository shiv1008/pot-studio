# POT Master Studio v2 — Dual Language (English + हिंदी) PWA

This folder is **ready to host or update directly on GitHub Pages**. All existing user progress (checklists, personal notes, flashcards, quiz scores, mistake bank, PDP goals) stays preserved automatically because `localStorage` key `pot_mobile_studio_v1` is unchanged.

## What's New in v2
- **Top-Bar Toggle (`EN` | `हिं` | `दोनों`):** Switch instantly between English, Devanagari Hindi, or Dual Language stacked view across all 12 units, 233 audio cards, 12 diagrams, 48 flashcards, 60 MCQs, 15 mnemonics, 31 glossary items, 14-day plan, timer, PDP, NSQF estimator, and navigation!
- **Smart Bilingual Audio Reader:** Choose Audio Language (`Follow Toggle`, `English Only`, `Hindi Only`, or `EN + हिंदी` sequential) with separate English (`en-IN`) and Hindi (`hi-IN`) voice selectors!
- **Service Worker Bumped to `pot-studio-pwa-v2`:** Automatically replaces older `v1` caches on classmates' phones when reopened online.

## Updating Your Existing GitHub Pages Repo (`pot-studio`)
1. Extract **`POT_Master_Studio_PWA_Bilingual_v2.zip`**.
2. Open your **`pot-studio`** repository on GitHub and click **Add file → Upload files**.
3. Drag **the files inside `pot-master-studio-pwa/`** directly into the repo root (especially **`index.html`**, **`sw.js`**, and **`manifest.json`** — exact same filenames overwrite v1!).
4. Click **Commit changes** and wait 1–2 minutes.
5. Reopen the app on your phone while online (or tap **More → Phone Guide → Check for Updates**), then close and reopen to load v2!

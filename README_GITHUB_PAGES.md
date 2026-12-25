# POT Master Studio — GitHub Pages Offline App (PWA)

This folder is **ready to host as-is** on **GitHub Pages** (or Netlify / Cloudflare Pages). Once hosted over HTTPS, your phone can install it onto your Home Screen like a native app and use all **12 units, 233 Read & Listen audio cards, 12 vector diagrams, 48 flashcards, 60 MCQs, 36-min Micro-Teaching timer, and revision tools offline**.

## Files Included

| File | Purpose |
| --- | --- |
| `index.html` | Main mobile web app (Units 1–12, SVGs, Quiz, Flashcards, Audio Reader, SW registration) |
| `manifest.json` | Web App Manifest (name, standalone display, theme color, icons, shortcuts) |
| `sw.js` | Offline Service Worker (cache-first strategy, background refresh, versioned cache) |
| `icon-192.png` | Android / Chrome launcher icon (192×192 PNG) |
| `icon-512.png` | High-res launcher / splash icon (512×512 PNG) |
| `icon-maskable-512.png` | Android adaptive maskable icon (512×512 opaque PNG, safe-zone padded) |
| `apple-touch-icon.png` | iPhone / iPad Home Screen icon (180×180 opaque PNG) |
| `icon.svg` | Crisp vector icon for modern browsers |
| `.nojekyll` | Tells GitHub Pages to serve files directly without Jekyll processing |

> **Tip:** Make sure you upload the **files inside this folder** directly to the root of your repository (not nested inside an extra subfolder), so `index.html` sits right at the top level next to `manifest.json` and `sw.js`.

---

## Step 1: Host It Free on GitHub Pages (No Terminal Needed)

1. Sign in to **github.com** and click **+** (top right) → **New repository**.
2. Name it e.g. `pot-studio`, choose **Public** (required for free GitHub Pages on standard accounts), and click **Create repository**.
   *(If you prefer a private link, Netlify Drop lets you drag & drop this folder onto app.netlify.com/drop for an instant HTTPS URL without a GitHub repo.)*
3. On your new repo page, click **uploading an existing file** (or **Add file → Upload files**).
4. Drag & drop **all files from inside `pot-master-studio-pwa/`** — including `.nojekyll` (turn on "Show hidden files" in Explorer/Finder if needed, though Pages works for these filenames without it too).
5. Scroll down and click **Commit changes**.
6. Go to **Settings → Pages** (left sidebar).
7. Under **Build and deployment → Source**, pick **Deploy from a branch**.
8. Choose branch **`main`** and folder **`/ (root)`**, then click **Save**.
9. Wait ~1–2 minutes and refresh Settings → Pages. Copy your live HTTPS link:
   `https://<your-username>.github.io/pot-studio/`

---

## Step 2: Install on Your Phone Home Screen

### Android (Chrome or Samsung Internet)
1. Open your GitHub Pages link in **Chrome** (or **Samsung Internet**).
2. Wait 2–3 seconds for the offline cache to finish — you'll see an **Install** button appear in the top bar (or open Chrome's **⋮ menu → Install app / Add to Home screen**).
3. Tap **Install**. The **POT Studio** icon appears on your Home Screen and launches full-screen without browser bars!
4. Note: **Firefox for Android** does not support Web Speech voices; use Chrome or Samsung Internet for Listen / Audio playback.

### iPhone / iPad (Safari)
1. Open your GitHub Pages link in **Safari** (not Chrome on iOS, for Home Screen install).
2. Tap the **Share** button (square with up arrow).
3. Scroll down and tap **Add to Home Screen** → **Add**.
4. Open **POT Studio** from your Home Screen. Turn off your silent switch and keep **Keep Screen Awake** ON inside the bottom Audio sheet while listening.

---

## Step 3: Verify Offline Mode
1. Open the installed app once while online so `sw.js` caches all files.
2. Check **More → Phone Guide** — it should display **"Installed as a standalone Home Screen app! Offline cache is active."**
3. Turn on **Airplane Mode**, close the app, and reopen it from your Home Screen. All notes, diagrams, flashcards, quizzes, and checklists load offline! *(Spoken voices depend on the voices installed locally on your phone.)*

---

## Updating Later
1. Replace `index.html` (or icons) in your GitHub repo.
2. Open `sw.js` and bump line 4 from `"pot-studio-pwa-v1"` to `"pot-studio-pwa-v2"` so phones automatically replace the old cache.
3. Commit changes, wait 1–2 minutes, then tap **More → Phone Guide → Check for Updates** (or reopen the app).

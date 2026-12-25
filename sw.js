/* POT Master Studio — Offline Service Worker (v4 Ultimate)
 * Bump CACHE_VERSION whenever you update index.html or assets so phones pull fresh copies automatically.
 */
const CACHE_VERSION = "pot-studio-pwa-v4";
const AUDIO_CACHE = "pot-studio-audio-v1";
const CORE_ASSETS = [
  "./",
  "./index.html",
  "./manifest.json",
  "./icon-192.png",
  "./icon-512.png",
  "./icon-maskable-512.png",
  "./apple-touch-icon.png",
  "./icon.svg"
];

self.addEventListener("install", (event) => {
  event.waitUntil(
    caches.open(CACHE_VERSION)
      .then((cache) => cache.addAll(CORE_ASSETS))
      .then(() => self.skipWaiting())
  );
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches.keys()
      .then((keys) =>
        Promise.all(
          keys
            .filter((k) => k.startsWith("pot-studio-pwa-") && k !== CACHE_VERSION)
            .map((k) => caches.delete(k))
        )
      )
      .then(() => self.clients.claim())
  );
});

self.addEventListener("fetch", (event) => {
  const req = event.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return;

  // Network-first for ./audio/index.json so newly generated MP3 packs are detected immediately
  if (url.pathname.endsWith("/audio/index.json")) {
    event.respondWith(
      fetch(req).then((res) => {
        if (res && res.ok && res.type === "basic") {
          caches.open(AUDIO_CACHE).then((c) => c.put(req, res.clone()));
        }
        return res;
      }).catch(() => caches.match(req))
    );
    return;
  }

  // Dynamic cache-first storage for Studio MP3 narration clips inside ./audio/
  if (url.pathname.includes("/audio/")) {
    event.respondWith(
      caches.open(AUDIO_CACHE).then((cache) =>
        cache.match(req).then((cached) => {
          if (cached) return cached;
          return fetch(req).then((res) => {
            if (res && res.ok && res.type === "basic") {
              cache.put(req, res.clone());
            }
            return res;
          });
        })
      )
    );
    return;
  }

  // Always network-first check for audio/index.json so newly generated MP3 packs are discovered immediately
  if (req.mode === "navigate") {
    event.respondWith(
      caches.match("./index.html").then((cached) => {
        if (cached) {
          fetch(req).then((res) => {
            if (res && res.ok && res.type === "basic") {
              caches.open(CACHE_VERSION).then((c) => c.put("./index.html", res.clone()));
            }
          }).catch(() => {});
          return cached;
        }
        return fetch(req).then((res) => {
          if (res && res.ok && res.type === "basic") {
            caches.open(CACHE_VERSION).then((c) => c.put("./index.html", res.clone()));
          }
          return res;
        }).catch(() => caches.match("./index.html"));
      })
    );
    return;
  }

  event.respondWith(
    caches.match(req, { ignoreSearch: true }).then((cached) => {
      if (cached) return cached;
      return fetch(req).then((res) => {
        if (res && res.ok && res.type === "basic") {
          caches.open(CACHE_VERSION).then((c) => c.put(req, res.clone()));
        }
        return res;
      }).catch(() => caches.match("./index.html"));
    })
  );
});

self.addEventListener("message", (event) => {
  if (event.data && event.data.type === "SKIP_WAITING") {
    self.skipWaiting();
  }
});

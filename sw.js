const CACHE_NAME = "pot-master-studio-v5-0";
const AUDIO_CACHE = "pot-master-studio-v5-audio";
const CORE_ASSETS = ["./", "./index.html", "./manifest.json", "./icon.svg", "./icon-192.png", "./icon-512.png", "./apple-touch-icon.png"];

self.addEventListener("install", (e) => {
  e.waitUntil(caches.open(CACHE_NAME).then((c) => c.addAll(CORE_ASSETS)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", (e) => {
  e.waitUntil(caches.keys().then((keys) => Promise.all(keys.filter((k) => k !== CACHE_NAME && k !== AUDIO_CACHE).map((k) => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener("fetch", (e) => {
  const url = new URL(e.request.url);
  if (e.request.method !== "GET") return;
  if (url.pathname.endsWith("/audio/v5/index.json")) {
    e.respondWith(fetch(e.request).then((res) => { if (res.ok) { const c = res.clone(); caches.open(AUDIO_CACHE).then((ca) => ca.put(e.request, c)); } return res; }).catch(() => caches.match(e.request)));
    return;
  }
  if (url.pathname.includes("/audio/v5/") && url.pathname.endsWith(".mp3")) {
    e.respondWith(caches.open(AUDIO_CACHE).then((cache) => cache.match(e.request).then((hit) => hit || fetch(e.request).then((res) => { if (res.ok) cache.put(e.request, res.clone()); return res; }))));
    return;
  }
  if (e.request.mode === "navigate" || url.pathname.endsWith("index.html")) {
    e.respondWith(fetch(e.request).then((res) => { if (res.ok) { const c = res.clone(); caches.open(CACHE_NAME).then((ca) => ca.put("./index.html", c)); } return res; }).catch(() => caches.match("./index.html")));
    return;
  }
  e.respondWith(caches.match(e.request).then((hit) => hit || fetch(e.request)));
});

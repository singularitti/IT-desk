// Network first, fall back to the cache, so the book opens offline after one visit.
const scope = new URL(self.registration.scope);
const CACHE_PREFIX = "kaikou:" + encodeURIComponent(scope.pathname) + ":";
const CACHE = CACHE_PREFIX + "v2";
const index = new URL("index.html", scope);
const CORE = ["./", "index.html", "manifest.webmanifest", "icon.svg", "icon-192.png", "icon-512.png"];

async function precache() {
  const cache = await caches.open(CACHE);
  await Promise.all(CORE.map(async path => {
    const url = new URL(path, scope);
    const response = await fetch(url, { cache: "reload" });
    if (response.status !== 200) throw new Error("Could not cache " + path);
    await cache.put(url, response);
  }));
  await self.skipWaiting();
}

self.addEventListener("install", e => {
  e.waitUntil(precache());
});
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys()
    .then(keys => Promise.all(keys.filter(k => k.startsWith(CACHE_PREFIX) && k !== CACHE).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});
self.addEventListener("fetch", e => {
  const req = e.request;
  const url = new URL(req.url);
  if (req.method !== "GET" || url.origin !== scope.origin || !url.pathname.startsWith(scope.pathname)) return;
  if (req.headers.has("range")) return;
  const network = fetch(req);
  e.waitUntil(network.then(response => {
    if (response.status !== 200) return;
    const copy = response.clone();
    return caches.open(CACHE).then(cache => cache.put(req, copy));
  }).catch(() => {}));
  e.respondWith(network.catch(async () => {
    const cache = await caches.open(CACHE);
    const cached = await cache.match(req);
    if (cached) return cached;
    if (req.mode === "navigate" && (url.pathname === scope.pathname || url.pathname === index.pathname)) {
      return (await cache.match(index)) || Response.error();
    }
    return Response.error();
  }));
});

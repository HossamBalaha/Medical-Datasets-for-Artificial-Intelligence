// sw.js — The offline service worker for the Medical AI Datasets catalog.
// Network-first navigations (the fresh catalog when online, the cached shell when not),
// cache-first for the static assets, and successful-responses-only caching so a transient
// deploy error can never pin a stuck error page into the cache. The cache name carries
// the version so every release gets a fresh cache namespace; the Pages deploy workflow
// stamps this name with the release version and the commit sha.

// The cache name: version-prefixed so every release empties the stale shell.
const CACHE_NAME = "medical-datasets-v0.2.0-r2";
// The precache list: the site's real shell paths only, relative so the subpath deploy works.
const PRECACHE_URLS = ["./", "./Assets/Css/App.css", "./Assets/Js/App.js", "./Assets/Js/Shared.js", "./Assets/Js/Page.js", "./Assets/Js/Theme.js", "./Assets/Js/FrameBuster.js", "./Assets/Data/datasets.json", "./Assets/logo.svg", "./Assets/Icons/favicon.ico", "./Assets/Icons/favicon-32x32.png", "./Assets/Icons/favicon-96x96.png", "./Assets/Icons/apple-touch-icon.png", "./site.webmanifest"];

// Install: pre-cache the application shell (a failed add is skipped per asset, never fatal).
self.addEventListener("install", (event) => {
  event.waitUntil(
    caches
      .open(CACHE_NAME)
      .then((cache) =>
        Promise.allSettled(
          PRECACHE_URLS.map((url) =>
            cache.add(new Request(url, { cache: "reload" })).catch(() => {
              // A missing optional asset is skipped — the install proceeds with what exists.
            })
          )
        )
      )
      .then(() => self.skipWaiting())
  );
});

// Activate: drop every cache from an older release.
self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches
      .keys()
      .then((keys) => Promise.all(keys.filter((key) => key !== CACHE_NAME).map((key) => caches.delete(key))))
      .then(() => self.clients.claim())
  );
});

// Fetch: navigations stay network-first; static assets stay cache-first; only successful responses cache.
self.addEventListener("fetch", (event) => {
  // Only the same-origin GET requests participate.
  if (event.request.method !== "GET" || !event.request.url.startsWith(self.location.origin)) {
    return;
  }
  // The navigations take the network-first path with the cached shell as the offline fallback.
  const isNavigation = event.request.mode === "navigate";
  if (isNavigation) {
    event.respondWith(
      fetch(event.request)
        .then((response) => {
          // Only a successful response enters the cache.
          if (response.ok) {
            const copy = response.clone();
            caches.open(CACHE_NAME).then((cache) => cache.put(event.request, copy)).catch(() => {});
          }
          return response;
        })
        .catch(() => caches.match(event.request).then((cached) => cached || caches.match("./")))
    );
    return;
  }
  // The static assets take the cache-first path with a network refresh when uncached.
  event.respondWith(
    caches.match(event.request).then((cached) => {
      if (cached) {
        return cached;
      }
      return fetch(event.request).then((response) => {
        // Only a successful response enters the cache — never a transient error page.
        if (response.ok) {
          const copy = response.clone();
          caches.open(CACHE_NAME).then((cache) => cache.put(event.request, copy)).catch(() => {});
        }
        return response;
      });
    })
  );
});

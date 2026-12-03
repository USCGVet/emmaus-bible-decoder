/* ==========================================================================
   EMMAUS — Offline PWA Service Worker
   - Skips HEAD requests so index.html's ETag auto-update loader stays instant
   - Network-first for shell (HTML, JS, CSS, manifest, notes) with offline fallback
   - Stale-while-revalidate for codex JSON & assets (chapters, greek, mt, search)
   ========================================================================== */
const SHELL_CACHE = 'emmaus-shell-v1';
const DATA_CACHE = 'emmaus-data-v1';
const VALID_CACHES = new Set([SHELL_CACHE, DATA_CACHE]);

const SHELL_URLS = [
  './',
  './index.html',
  './styles.css',
  './versification.js',
  './wording-match.js',
  './references.js',
  './app.js',
  './site.webmanifest',
  './assets/icon-192.png'
];

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches
      .open(SHELL_CACHE)
      .then((cache) =>
        Promise.all(
          SHELL_URLS.map((u) =>
            cache.add(new Request(u, { cache: 'reload' })).catch(() => {})
          )
        )
      )
      .then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches
      .keys()
      .then((keys) =>
        Promise.all(
          keys.filter((k) => !VALID_CACHES.has(k)).map((k) => caches.delete(k))
        )
      )
      .then(() => self.clients.claim())
  );
});

function cleanUrlKey(url) {
  return `${url.origin}${url.pathname}`;
}

self.addEventListener('fetch', (event) => {
  const req = event.request;
  // Never intercept HEAD (used by auto-update ETag fingerprinting) or non-GET requests
  if (req.method !== 'GET') return;

  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return;

  const p = url.pathname;
  const isNav = req.mode === 'navigate' || p.endsWith('/') || p.endsWith('/index.html');
  const isShellAsset =
    isNav ||
    /\.(?:js|css|webmanifest)$/i.test(p) ||
    p.endsWith('/chapters/manifest.json') ||
    p.includes('/notes/');

  if (isShellAsset) {
    // Network-first: fresh deploys load immediately; offline falls back to cached shell
    event.respondWith(
      fetch(req)
        .then((res) => {
          if (res && res.ok) {
            const copy = res.clone();
            caches.open(SHELL_CACHE).then((cache) => cache.put(cleanUrlKey(url), copy));
          }
          return res;
        })
        .catch(() =>
          caches.open(SHELL_CACHE).then((cache) =>
            cache.match(cleanUrlKey(url), { ignoreSearch: true }).then((hit) => {
              if (hit) return hit;
              if (isNav) return cache.match('./index.html') || cache.match('./');
              return Response.error();
            })
          )
        )
    );
    return;
  }

  // Codex data shards (chapters/, greek/, mt/, search/, assets/): stale-while-revalidate
  if (/\/(?:chapters|greek|mt|search|assets)\//.test(p)) {
    event.respondWith(
      caches.open(DATA_CACHE).then((cache) =>
        cache.match(cleanUrlKey(url), { ignoreSearch: true }).then((cached) => {
          const networkFetch = fetch(req)
            .then((res) => {
              if (res && res.ok) {
                cache.put(cleanUrlKey(url), res.clone());
              }
              return res;
            })
            .catch(() => cached || Response.error());
          return cached || networkFetch;
        })
      )
    );
  }
});

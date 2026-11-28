/* Lets the app open offline. Bump VERSION whenever you change any file, so devices pick up the update. */
const VERSION = 'arete-v11';
const FILES = ['./', 'index.html', 'styles.css', 'manifest.webmanifest', 'icon-192.png',
  'util.js', 'data.js', 'elo.js', 'store.js', 'demo.js', 'ui.js', 'views-main.js', 'views-more.js', 'views-session.js', 'questions.js', 'telos.js', 'brain.js', 'appearance.js', 'icon-tank-192.png', 'icon-tank-512.png', 'icon-tank-180.png', 'logo-tank.png', 'icon-blade-192.png', 'icon-blade-512.png', 'icon-blade-180.png', 'logo-blade.png', 'icon-512.png', 'apple-touch-icon.png', 'sync.js', 'app.js'];

self.addEventListener('install', (e) => {
  e.waitUntil(caches.open(VERSION).then((c) => c.addAll(FILES)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', (e) => {
  e.waitUntil(caches.keys().then((keys) => Promise.all(keys.filter((k) => k !== VERSION).map((k) => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', (e) => {
  if (e.request.method !== 'GET') return;
  const url = new URL(e.request.url);
  if (url.origin !== location.origin) return; // fonts etc. go straight to the network
  e.respondWith(
    fetch(e.request).then((res) => {
      const copy = res.clone();
      caches.open(VERSION).then((c) => c.put(e.request, copy));
      return res;
    }).catch(() => caches.match(e.request).then((r) => r || caches.match('index.html')))
  );
});

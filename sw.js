/* Lets the app open offline. Bump VERSION whenever you change any file, so devices pick up the update. */
const VERSION = 'arete-v87';
const FILES = ['./', 'index.html', 'styles.css', 'manifest.webmanifest', 'icon-192-v3.png',
  'util.js', 'data.js', 'elo.js', 'store.js', 'demo.js', 'ui.js', 'views-main.js', 'views-more.js', 'views-session.js', 'questions.js', 'telos.js', 'brain.js', 'hub.js', 'roster.js', 'diagrams.js', 'bank.js', 'quali2.js', 'ranked.js', 'season.js', 'papers.js', 'test.js', 'grades.js', 'contingencies.js', 'countdown.js', 'sprints.js', 'qscheduler.js', 'calendar.js', 'flashcards.js', 'flashcards-ui.js', 'cards-decks.js', 'qtoday.js', 'hero.jpg', 'icon-512-v3.png', 'apple-touch-icon-v3.png', 'sync.js', 'inbox.js', 'seeds.js', 'packs-maths-pure.js', 'packs-maths-stats.js', 'packs-maths-mech.js', 'app.js'];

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
  // no-cache: always ask GitHub Pages for the newest file, so an update shows on the next open instead of up to 10 minutes later
  e.respondWith(
    fetch(e.request, { cache: 'no-cache' }).then((res) => {
      const copy = res.clone();
      caches.open(VERSION).then((c) => c.put(e.request, copy));
      return res;
    }).catch(() => caches.match(e.request).then((r) => r || caches.match('index.html')))
  );
});

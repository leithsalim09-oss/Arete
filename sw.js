/* Lets the app open offline. Bump VERSION whenever you change any file, so devices pick up the update. */
const VERSION = 'arete-v562';
const FILES = ['./', 'index.html', 'calculator.js', 'calculator.css',
  'cg100-new/index.html', 'cg100-new/apps-3d.js', 'cg100-new/apps-graph.js', 'cg100-new/apps-maths.js', 'cg100-new/apps-more.js', 'cg100-new/apps-stats.js', 'cg100-new/body-down.webp', 'cg100-new/body-up.webp', 'cg100-new/engine.js', 'cg100-new/fonts/barlow-semi-condensed-latin-500-normal.woff2', 'cg100-new/fonts/barlow-semi-condensed-latin-600-normal.woff2', 'cg100-new/fonts/barlow-semi-condensed-latin-700-normal.woff2', 'cg100-new/fonts/dots-fine.woff2', 'cg100-new/fonts/dots-large-curly.woff2', 'cg100-new/fonts/dots-large.woff2', 'cg100-new/fonts/dots-medium-curly.woff2', 'cg100-new/fonts/dots-medium.woff2', 'cg100-new/fonts/dots-narrow.woff2', 'cg100-new/fonts/share-tech-latin-400-normal.woff2', 'cg100-new/fonts/share-tech-mono-latin-400-normal.woff2', 'cg100-new/keys.js', 'cg100-new/practice.js', 'cg100-new/remember.js', 'cg100-new/screen.js', 'cg100-new/style.css', 'cg100-new/ui.js',
  'styles.css', 'sheet.css', 'manifest.webmanifest', 'icon-192-v3.png',
  'util.js', 'data.js', 'lessons.js', 'elo.js', 'store.js', 'demo.js', 'ui.js', 'views-main.js', 'views-more.js', 'views-session.js', 'questions.js', 'telos.js', 'finals.js', 'brain.js', 'brain-knowledge.json', 'hub.js', 'roster.js', 'diagrams.js', 'question-math.js', 'exam-math.js', 'vendor/fonts/SourceSans3-400.ttf', 'vendor/fonts/SourceSans3-600.ttf', 'vendor/fonts/SourceSans3-700.ttf', 'vendor/fonts/open-sans-latin-500-normal.woff2', 'vendor/fonts/open-sans-latin-600-normal.woff2', 'vendor/fonts/open-sans-latin-800-normal.woff2', 'vendor/fonts/SourceSans3-italic-400.ttf', 'bank.js', 'mark-schemes.js', 'quali2.js', 'ranked.js', 'season.js', 'papers.js', 'exam-covers.js', 'exam-pages.js', 'aqa-sheet.js', 'eduqas-sheet.js', 'unseen.js', 'past-papers.js', 'test.js', 'grades.js', 'climb.js', 'v4/climb.js', 'v4/climb.css', 'mocks.js', 'countdown.js', 'sprints.js', 'races.js', 'qscheduler.js', 'calendar.js', 'flashcards.js', 'flashcards-ui.js', 'cards-decks.js', 'play-index.js', 'card-order.js', 'play-cards.js', 'parts.js', 'card-ratings.js', 'card-grades.js', 'play/index.html', 'play/card.js', 'play/card.css', 'play/kinds.js', 'play/engines.js', 'play/engines2.js', 'play/tables.js', 'play/cards-cs-architecture.js', 'play/cards-cs-component-1-algorithms.js', 'play/cards-cs-component-1-data-and-logic.js', 'play/cards-cs-component-1-software.js', 'play/cards-cs-data.js', 'play/cards-cs-databases.js', 'play/cards-cs-hashing.js', 'play/cards-cs-networks.js', 'play/cards-cs-operating-systems.js', 'play/cards-cs-security.js', 'play/cards-econ-definitions.js', 'play/cards-econ-definitions-rest.js', 'play/cards-econ-mock-macro.js', 'play/cards-econ-mock-micro.js', 'play/cards-econ-rest.js', 'play/cards-first30.js', 'play/cards-maths-after-the-mock.js', 'play/cards-maths-algebra.js', 'play/cards-maths-calculus.js', 'play/cards-maths-lines.js', 'play/cards-maths-mechanics.js', 'play/cards-maths-questions.js', 'play/cards-maths-questions-2.js', 'play/cards-maths-stats.js', 'play/cards-maths-trig-and-exponentials.js', 'play/cards-maths-vectors-and-the-rest.js', 'qtoday.js', 'hero.jpg', 'icon-512-v3.png', 'apple-touch-icon-v3.png', 'sync.js', 'signed-files.js', 'taught.js', 'inbox.js', 'update.js', 'update.css', 'seeds.js', 'packs-maths-pure.js', 'packs-maths-stats.js', 'packs-maths-mech.js', 'packs-maths-mock.js', 'packs-maths-drills.js', 'packs-cs.js', 'packs-econ.js', 'packs-econ-mock.js', 'app.js',
  'externality.svg', 'card-fixes.js', 'claude-actions.js', 'play/test-card.js', 'play/rough.js', 'play/learn-c-computer-architecture.js', 'play/learn-c-networks.js', 'play/learn-c-data-representation.js', 'play/learn-c-operating-systems.js', 'play/learn-c-cyber-security.js', 'play/learn-c-hash-tables.js', 'cards.css', 'bounty.css', 'bounty.js', 'gallery/bounty.webp',
  'v4/v4.css', 'v4/circuit.js', 'v4/core.js', 'v4/today.js', 'v4/wheel.js', 'stretch-topics.js', 'stretch.html', 'maths-stretch.js', 'revise.js', 'v4/revise.js', 'v4/home.js', 'v4/season.js', 'v4/big.js', 'v4/side.js', 'v4/side.css', 'v4/big.css', 'v4/pen.js', 'v4/over.js', 'v4/cards.js', 'v4/decks.js', 'v4/mocks.js', 'v4/race.js', 'v4/unseen.js', 'v4/past.js', 'v4/past.css', 'v4/red-pen.woff2', 'goodbye/feb-economics.json', 'goodbye/feb-economics-2.json', 'goodbye/feb-maths-pure-1.json', 'goodbye/feb-maths-pure-2.json', 'goodbye/feb-maths-pure-3.json', 'goodbye/feb-cs-component-2.json', 'goodbye/feb-cs-component-2-b.json', 'goodbye/summer-economics-paper-1.json', 'goodbye/summer-economics-paper-1-b.json', 'goodbye/summer-economics-paper-2.json', 'goodbye/summer-economics-paper-2-b.json', 'goodbye/summer-economics-paper-3.json', 'goodbye/summer-economics-paper-3-b.json', 'goodbye/summer-maths-paper-1.json', 'goodbye/summer-maths-paper-1-b.json', 'goodbye/summer-maths-paper-2.json', 'goodbye/summer-maths-paper-2-b.json', 'goodbye/summer-cs-component-1.json', 'goodbye/summer-cs-component-1-b.json', 'goodbye/summer-cs-component-2.json', 'goodbye/summer-cs-component-2-b.json', 'v4/quali.js', 'v4/drivers.js', 'v4/im-fell-double-pica.woff2', 'v4/sim.js', 'sim/app.js', 'sim/booklet.js', 'sim/car.js', 'sim/circuit.js', 'sim/drive.js', 'sim/drivers.js', 'sim/essay.js', 'sim/formulae.js', 'sim/img/cockpit.webp', 'sim/img/crowd.webp', 'sim/img/finish.webp', 'sim/img/garage.webp', 'sim/img/grass.webp', 'sim/img/grass_n.webp', 'sim/img/gravel.webp', 'sim/img/gravel_n.webp', 'sim/img/rig.webp', 'sim/img/room.webp', 'sim/img/tarmac.webp', 'sim/img/tarmac_n.webp', 'sim/img/top.webp', 'sim/img/wheel.webp', 'sim/img/wide.webp', 'sim/index.html', 'sim/race.css', 'sim/race.js', 'sim/results.js', 'sim/track.js', 'sim/vendor/three.core.min.js', 'sim/vendor/three.module.min.js', 'sim/windows.js', 'sim/world.js', 'v4/swipe.js',
  'v4/lessons.js', 'v4/formulas.js', 'v4/board.js', 'v4/lessons.css', 'v4/patrick-hand.woff2', 'v4/img/board.webp', 'v4/img/chalk.webp', 'v4/img/whiteboard.webp', 'v4/img/lessons-tile.webp', 'v4/img/underline.svg', 'v4/img/ring.svg', 'v4/img/pen-black.svg', 'v4/img/pen-blue.svg', 'v4/img/pen-red.svg', 'v4/img/pen-green.svg', 'v4/img/rubber.svg',
  'v4/img/circuit.webp?v=3', 'v4/img/desk.webp?v=4', 'v4/img/flashcards.webp?v=2', 'v4/img/flashcards-tile.webp?v=3', 'v4/img/books-all.webp?v=2', 'v4/img/books-tile.webp?v=2', 'v4/img/circuit-tile.webp?v=3', 'v4/img/brain.webp?v=2', 'v4/img/cover-maths.webp?v=2', 'v4/img/cover-cs.webp?v=2', 'v4/img/cover-econ.webp?v=2', 'v4/img/glow-maths.webp?v=2', 'v4/img/glow-cs.webp?v=2', 'v4/img/glow-econ.webp?v=2', 'v4/img/open-maths.webp?v=2', 'v4/img/open-cs.webp?v=2', 'v4/img/open-econ.webp?v=2', 'v4/img/mark-maths.webp?v=2', 'v4/img/mark-cs.webp?v=2', 'v4/img/mark-econ.webp?v=2',
  'v4/topics.js', 'v4/history.js', 'v4/topics.css', 'v4/space.js', 'v4/space.css', 'v4/keep.js', 'v4/copy.js', 'v4/copy-page.js', 'v4/copy.css', 'v4/img/space.webp',
  'space/app.js', 'space/books.css', 'space/cloud.js', 'space/books.js', 'space/cosmos.js', 'space/cover-cs.webp', 'space/cover-econ.webp', 'space/cover-maths.webp', 'space/copies.js', 'space/extras.css', 'space/formulas.css', 'space/formulas.js', 'space/guess.js', 'space/glow-cs.webp', 'space/glow-econ.webp', 'space/glow-maths.webp', 'space/index.html', 'space/ink.js', 'space/ink-layer.js', 'space/notebook.css', 'space/open-cs.webp', 'space/open-econ.webp', 'space/open-maths.webp', 'space/panorama.js', 'space/question.js', 'space/draw.js', 'space/sky.js', 'space/topics.js', 'space/video.js', 'space/windows.css', 'space/windows.js',
  'vault/load.js',
  'vault/src/memory.js',
  'vault/workspace.js',
  'vault/style.css',
  'vault/neural.css',
  'gallery/brain.webp?v=neural1', 'gallery/datebook.webp', 'gallery/flashcards.webp?v=aces',
  'gallery/bricolage-grotesque.woff2',
  'gallery/dm-sans.woff2',
  'gallery/driver-night.webp?v=2',
  'gallery/home.css?v=115',
  'gallery/home.js?v=120',
  'gallery/ibm-plex-mono.woff2',
  'gallery/instrument-serif.woff2',
  'gallery/instrument.woff2',
  'gallery/literata.woff2',
  'vendor/katex/katex.min.js', 'vendor/katex/katex.min.css',
  'vendor/katex/fonts/KaTeX_AMS-Regular.woff2',
  'vendor/katex/fonts/KaTeX_Caligraphic-Bold.woff2',
  'vendor/katex/fonts/KaTeX_Caligraphic-Regular.woff2',
  'vendor/katex/fonts/KaTeX_Fraktur-Bold.woff2',
  'vendor/katex/fonts/KaTeX_Fraktur-Regular.woff2',
  'vendor/katex/fonts/KaTeX_Main-Bold.woff2',
  'vendor/katex/fonts/KaTeX_Main-BoldItalic.woff2',
  'vendor/katex/fonts/KaTeX_Main-Italic.woff2',
  'vendor/katex/fonts/KaTeX_Main-Regular.woff2',
  'vendor/katex/fonts/KaTeX_Math-BoldItalic.woff2',
  'vendor/katex/fonts/KaTeX_Math-Italic.woff2',
  'vendor/katex/fonts/KaTeX_SansSerif-Bold.woff2',
  'vendor/katex/fonts/KaTeX_SansSerif-Italic.woff2',
  'vendor/katex/fonts/KaTeX_SansSerif-Regular.woff2',
  'vendor/katex/fonts/KaTeX_Script-Regular.woff2',
  'vendor/katex/fonts/KaTeX_Size1-Regular.woff2',
  'vendor/katex/fonts/KaTeX_Size2-Regular.woff2',
  'vendor/katex/fonts/KaTeX_Size3-Regular.woff2',
  'vendor/katex/fonts/KaTeX_Size4-Regular.woff2',
  'vendor/katex/fonts/KaTeX_Typewriter-Regular.woff2'];

self.addEventListener('install', (e) => {
  e.waitUntil(caches.open(VERSION).then((c) => c.addAll(FILES.map(path => new Request(path, { cache: 'reload' })))).then(() => self.skipWaiting()));
});
self.addEventListener('activate', (e) => {
  e.waitUntil(caches.keys().then((keys) => Promise.all(keys.filter((k) => /^arete[-]v\d+$/.test(k) && k !== VERSION).map((k) => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', (e) => {
  if (e.request.method !== 'GET') return;
  const url = new URL(e.request.url);
  if (url.origin !== location.origin) return; // fonts etc. go straight to the network
  // Versioned with the app. Avoid re-downloading the renderer and fonts on each visit.
  if (['vendor/katex/', 'vault/', 'gallery/', 'v4/img/'].some(folder => url.href.startsWith(new URL(folder, self.registration.scope).href))) {
    e.respondWith(caches.match(e.request, { cacheName: VERSION }).then(hit => hit || fetch(e.request)));
    return;
  }
  // no-cache: always ask GitHub Pages for the newest file, so an update shows on the next open instead of up to 10 minutes later
  e.respondWith(
    fetch(e.request, { cache: 'no-cache' }).then((res) => {
      // only a good answer is kept. If the site is down it answers with an error page: the copy on the device is used instead
      if (!res.ok) return caches.match(e.request, { cacheName: VERSION }).then((hit) => hit || res);
      const copy = res.clone();
      caches.open(VERSION).then((c) => c.put(e.request, copy));
      return res;
    }).catch(() => caches.match(e.request).then((r) => r || caches.match('index.html')))
  );
});

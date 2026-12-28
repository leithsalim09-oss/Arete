/* The V4 look: full-screen pages with a bar in the top row that runs today's work. Every page keeps using the app's
   own data and actions (A.*); the files in this folder only draw. How it fits together: docs/v4.md. */
(function () {
  const A = window.A, esc = A.esc;
  const V = (A.v4 = {});
  V.$ = (s, r = document) => r.querySelector(s);
  V.$$ = (s, r = document) => [...r.querySelectorAll(s)];
  V.calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  // how a paper is laid out in Qualifying and Mocks, kept on this device: 'page' (one big page to zoom and move, v4/big.js), 'split' (the question
  // beside the writing) or 'race' (Qualifying only: the drivers and the track either side)
  V.view = () => { try { return localStorage.getItem('arete-view') || 'page'; } catch (_) { return 'page'; } };
  V.setView = (v) => { try { localStorage.setItem('arete-view', v); } catch (_) {} };
  V.views = (l) => { const now = l.some(([v]) => v === V.view()) ? V.view() : 'page'; return `<div class="views" role="group" aria-label="How the page is laid out">${l.map(([v, t]) => `<button data-act="v4view" data-v="${v}" aria-pressed="${now === v}">${t}</button>`).join('')}</div>`; };
  // a paper under its bar: split view scrolls with the window, otherwise it is one big page. V.bigIn, once it is in the document, makes it one
  V.laid = (desk, bar, inner) => (V.view() === 'split' ? `${desk}${bar}${inner}` : `${desk}<div class="sitfull">${bar}<div class="zm-box on"><div class="bigv">${inner}</div></div></div>`);
  V.bigIn = () => { if (V.$('.bigv')) window.BIGPAGE(V.$('.bigv'), { finger: V.fingerOn }); };
  V.img = (name) => `v4/img/${name}.webp?v=${{ desk: 4, 'flashcards-tile': 3, circuit: 3, 'circuit-tile': 3 }[name] || 2}`;
  V.mmss = (t) => { t = Math.max(0, Math.floor(t)); const h = Math.floor(t / 3600); return (h ? h + ':' + String(Math.floor(t % 3600 / 60)).padStart(2, '0') : Math.floor(t / 60)) + ':' + String(t % 60).padStart(2, '0'); };
  V.rk = (g, real) => { if (!real) g = A.shownGrade(g); return `<span class="rk" data-g="${g || ''}">${g || '–'}</span>`; }; // real: a grade from school, shown whatever it is
  V.plural = A.plural;
  V.an = (g) => (/^[AES]/.test(g) ? 'an ' : 'a ') + g; // a B, an A, an S
  V.today = () => A.dayKey();
  V.daysTo = (key) => A.daysBetweenKeys(V.today(), key);
  V.date = (key, opt) => new Date(A.fromKey(key)).toLocaleDateString('en-GB', opt || { weekday: 'long', day: 'numeric', month: 'long' });
  V.bare = (name) => String(name || '').replace(/^[\d.]+ /, '');           // "1.8.4 Integration by substitution" without its code
  V.tname = (id) => { const t = A.topic(id); return t ? V.bare(t.topic.name) : ''; };
  V.subjects = () => ['maths', 'cs', 'econ'].map(A.subject).filter(Boolean).concat(A.state.subjects.filter((s) => !/^(maths|cs|econ)$/.test(s.id)));
  V.listen = (el, map) => { if (el) Object.keys(map).forEach((k) => el.addEventListener(k, map[k])); };

  /* ---------- which pages wear the V4 look ---------- */
  const PAGES = { home: 'home', season: 'season', cards: 'cards', 'cards/all': 'decks', 'cards/topic': 'decks', 'cards/study': 'study', 'cards/review': 'study', test: 'mocks', papers: 'papers', 'papers/list': 'papers', 'papers/results': 'papers', unseen: 'papers', 'papers/sit': 'papers', 'papers/mark': 'papers', 'papers/result': 'papers', climb: 'papers', wheel: 'topics', past: 'past', 'past/mark': 'past', 'past/result': 'past', quali: 'quali', 'quali/ranked': 'quali', drivers: 'drivers', days: 'days' };
  V.key = () => PAGES[A.parseRoute().key] || '';
  V.pages = PAGES;
  // the old look and this one never load together: one set of stylesheets is off while the other is on
  V.sheets = (on) => V.$$('link[data-look]').forEach((l) => { const m = (l.dataset.look === 'v4') === on ? 'all' : 'not all'; if (l.media !== m) l.media = m; });

  const MARK = `<svg viewBox="0 0 40 40" aria-hidden="true">${Array.from({ length: 12 }, (_, i) => `<path d="M18 1h4l-1 14h-2z" fill="currentColor" transform="rotate(${i * 30} 20 20)"/>`).join('')}</svg>`;
  const BACK = { unseen: '#/test', past: '#/test', 'cards/all': '#/cards', 'cards/topic': '#/cards/all', 'cards/study': '#/cards', 'cards/review': '#/cards', 'papers/result': '#/papers', 'papers/list': '#/papers', 'papers/sit': '#/papers/list', 'papers/mark': '#/papers/list', lesson: '#/lessons', 'lesson/done': '#/lessons' }, BACKNAME = { '#/test': 'Mocks', '#/cards': 'Cards', '#/cards/all': 'Every deck', '#/lessons': 'Lessons' };
  const mast = (key) => `<header class="mast"><a class="logo" href="#/" aria-label="Areté, home">${MARK}<span>Areté</span></a>
    <a class="back" href="${BACK[key] || '#/'}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14.5 5.5 8 12l6.5 6.5"/></svg>${BACK[key] ? BACKNAME[BACK[key]] || 'Race sim' : 'Home'}</a>
    <div class="dock">${key === 'lesson' ? V.rail() : busy(key) ? '' : `<div class="line" id="line">${V.bar()}</div>`}</div>
    <div class="util">${key === 'lesson' && V.formulaButton ? V.formulaButton() : ''}${/^lesson/.test(key) ? V.lookButton : ''}${A.sync ? A.sync.dotHtml() : ''}${A.updateButton()}${A.calculatorButton ? A.calculatorButton() : ''}<a class="gear" href="#/settings" aria-label="Settings"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h9M17 7h3M4 17h3M11 17h9"/><circle cx="15" cy="7" r="2.2"/><circle cx="9" cy="17" r="2.2"/></svg></a><button class="find" data-act="findPage" aria-label="Search"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="m15.5 15.5 5 5"/></svg><span>Search</span><kbd>/</kbd></button></div></header>`;
  // pages where you are in the middle of something hide the bar and the way out
  const busy = (key) => /^(cards\/(study|review)|papers(\/(sit|mark|results))?|past\/(mark|result)|climb|quali(\/ranked)?)$/.test(key);
  const FULL = { season: 1, cards: 1, decks: 1, topics: 1, drivers: 1, lessons: 1, lesson: 1, done: 1 };

  // the top bar is clear over a page's own top, and solid once anything has scrolled up behind it
  const under = () => document.documentElement.classList.toggle('scrolled', window.scrollY > 8);
  window.addEventListener('scroll', under, { passive: true });

  const oldShell = A.shell;
  A.shell = (name, inner) => {
    const key = A.parseRoute().key, v = PAGES[key];
    V.sheets(!!v);
    document.documentElement.classList.toggle('v4', !!v);
    if (key === 'workspace') document.body.dataset.page = 'home'; // the old Home keeps its own styles
    if (!v) { delete document.body.dataset.v; document.body.classList.remove('busy', 'inbook', 'haspen'); return oldShell(name, inner); }
    document.body.dataset.v = v;
    document.body.classList.toggle('busy', !!busy(key));
    return `${mast(key)}<main id="v-${v}" class="page${FULL[v] ? ' full' : ''}">${inner}</main>`;
  };

  /* ---------- a tile on Home grows until it is the page, and shrinks back when you leave ---------- */
  V.go = (render) => {
    const was = document.body.dataset.v || '', to = V.key();
    if (V.calm || !document.startViewTransition || was === to || !was || !to || (was !== 'home' && to !== 'home')) return render();
    const tile = (x) => V.$(`#wall [data-to="${x}"]`), room = () => V.$('main.page .bg'), name = (el, n) => { if (el) el.style.viewTransitionName = n; };
    name(was === 'home' ? tile(to) : room(), 'stage');
    const t = document.startViewTransition(() => { render(); name(was === 'home' ? room() : tile(was), 'stage'); });
    t.ready.catch(() => {});
    t.finished.catch(() => {}).then(() => V.$$('main .bg, #wall .tile').forEach((el) => { el.style.viewTransitionName = ''; }));
  };

  /* ---------- search: every page, topic, test, deck and lesson ---------- */
  const places = () => {
    const out = [['Today: Qualifying', 'Page', '#/quali'], ['Every today, graded', 'Page', '#/days'], ['Revise today', 'Page', '#/revise'], ['Season', 'Page', '#/season'], ['Cards', 'Page', '#/cards'], ['Lessons', 'Page', '#/lessons'], ['Race sim', 'Page', '#/papers'], ['Papers and results', 'Race sim', '#/papers/results'], ['Papers without the race', 'Race sim', '#/papers/list'], ['Build a paper', 'Race sim', '#/papers/build'], ['Mocks', 'Page', '#/test'], ['All mock topics and lessons', 'Mocks', '#/test/list'], ['Unseen papers', 'Mocks', '#/unseen'], ['Log a past paper', 'Mocks', '#/past'], ['Topics', 'Page', '#/wheel'], ['Topic list and ratings', 'Page', '#/topics'], ['Space', 'Page', '#/space'], ['Drivers', 'Page', '#/drivers'], ['Teams and driver form', 'Drivers', '#/drivers/all'], ['Brain', 'Notes', '#/brain'],
      ['Every deck by topic', 'Cards', '#/cards/all'], ['Manage cards', 'Cards', '#/cards/manage'], ['Calculator, fx-CG100', 'Tool', 'cg100-new/index.html#free'], ['Calendar', 'Page', '#/calendar'], ['Exam countdown', 'Page', '#/countdown'], ['Focus timer', 'Tool', '#/focus'], ['Bounty', 'Page', '#/bounty'], ['Question bank', 'Page', '#/questions'], ['Lyceum', 'Page', '#/lyceum'], ['Telos', 'Page', '#/telos'], ['Overview', 'Page', '#/overview'], ['Pit wall', 'Page', '#/pitwall'], ['Settings', 'Page', '#/settings']];
    (A.state.exams || []).filter((e) => e.date).forEach((e) => out.push([e.name, V.date(e.date, { day: 'numeric', month: 'long' }), '#/season?on=' + e.date]));
    A.state.subjects.forEach((s) => s.topics.forEach((t) => {
      const g = A.topicGrade(t.id);
      out.push([V.bare(t.name), s.name + ' topic' + (g ? ', grade ' + g.g : ''), '#/wheel?t=' + encodeURIComponent(t.id), t.name]);
      if (A.fc.topicCards(t.id).length) out.push([V.bare(t.name) + ' cards', 'Deck', '#/cards/topic?id=' + encodeURIComponent(t.id), t.name]);
    }));
    A.taught.all().forEach((l) => out.push([l.title, 'Lesson', '#/lesson?id=' + encodeURIComponent(l.id)]));
    (A.lessons || []).forEach((l) => { if (A.topic(l.topic)) out.push([l.title, l.teacher + ' video, ' + V.bare(A.topic(l.topic).topic.name), '#/wheel?t=' + encodeURIComponent(l.topic) + '&videos=1']); });
    return out;
  };
  V.find = () => {
    if (V.$('#finder')) return;
    const d = document.createElement('dialog'); d.id = 'finder'; d.setAttribute('aria-label', 'Search');
    d.innerHTML = '<input id="findbox" type="search" placeholder="Go to a page, topic, test or deck" aria-label="Search" autocomplete="off"><div id="hits"></div>';
    document.body.append(d);
    const all = places(), box = V.$('#findbox', d), list = V.$('#hits', d); let at = 0, now = [];
    const show = () => {
      const q = box.value.trim().toLowerCase(), rank = (x) => { const n = x[0].toLowerCase(); return n === q ? 0 : n.startsWith(q) ? 1 : n.includes(q) ? 2 : 3; };
      now = (q ? all.filter((x) => (x[0] + ' ' + x[1] + ' ' + (x[3] || '')).toLowerCase().includes(q)).sort((a, b) => rank(a) - rank(b)) : all).slice(0, 40); at = 0;
      list.innerHTML = now.map((x, i) => `<a href="${esc(x[2])}" class="${i ? '' : 'on'}">${esc(x[0])}<small>${esc(x[1])}</small></a>`).join('') || '<p class="none">Nothing called that. Try a topic, a test or a page name.</p>';
    };
    V.listen(d, {
      input: show,
      click: (e) => { if (e.target === d || e.target.closest('a')) d.close(); },
      close: () => d.remove(),
      keydown: (e) => {
        if (e.key === 'Enter') { const a = V.$$('a', list)[at]; if (a) { e.preventDefault(); a.click(); } }
        if (/^Arrow(Up|Down)$/.test(e.key) && now.length) { e.preventDefault(); at = (at + (e.key === 'ArrowDown' ? 1 : -1) + now.length) % now.length; V.$$('a', list).forEach((a, i) => { a.classList.toggle('on', i === at); if (i === at) a.scrollIntoView({ block: 'nearest' }); }); }
      }
    });
    show(); d.showModal(); box.focus();
  };
  const oldFind = A.acts.findPage;
  A.acts.findPage = () => (V.key() ? V.find() : oldFind());
  document.addEventListener('keydown', (e) => {
    if (e.key !== 'Escape' || e.defaultPrevented || document.querySelector('dialog[open], .fx') || /^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName)) return;
    const b = V.$('.mast .back');
    if (b && V.key() && V.key() !== 'home' && !document.body.classList.contains('busy')) b.click();
  });
})();

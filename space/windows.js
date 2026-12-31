/* Floating windows around the page (Leith, 26 Dec 2026): videos (video.js), the formula booklet (formulas.js), questions from the bank, your other
   pages and the calculator. Move one by its top, resize it from its corner. Each thing you are writing remembers its own windows; a pinned one
   stays on top and comes with you. The bar on the left opens them, and hides. */
(function () {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)], esc = Q.esc, body = document.body, small = () => innerWidth <= 820;
  let app = null; try { app = window.parent !== window ? window.parent.A : null; } catch (_) { /* opened by itself */ }
  const svg = (d) => `<svg viewBox="0 0 24 24" aria-hidden="true">${d}</svg>`;
  const I = {
    video: '<rect x="3" y="5" width="18" height="14" rx="3"/><path d="m10.500 9.300 4.600 2.700-4.600 2.700z"/>', sigma: '<path d="M17.500 7V4.500H6.500L13 12l-6.500 7.500h11V17"/>', q: '<path d="M6 3h8l4 4v14H6zM14 3v4h4"/><path d="M10 12.200a2 2 0 1 1 2.900 1.800c-.6.300-.9.700-.9 1.300M12 17.800v.1"/>', pages: '<path d="M8 7h11v13H8zM5 17V4h11"/>',
    side: '<rect x="3" y="4.500" width="18" height="15" rx="2.500"/><path d="M13 4.500v15M13 12h8"/>', pin: '<path d="M9 3.500h6l-.8 6 3.300 3.500h-11L9.800 9.500zM12 13v7.500"/>', x: '<path d="M6 6l12 12M18 6 6 18"/>', find: '<circle cx="10.500" cy="10.500" r="6.500"/><path d="m15.500 15.500 5 5"/>', play: '<path d="M8 5v14l11-7z" fill="currentColor"/>', stop: '<path d="M8.500 5.500v13M15.500 5.500v13" stroke-width="3.400"/>',
    moon: '<path d="M19.500 14.500A8 8 0 0 1 9.500 4.500a8 8 0 1 0 10 10z"/>', back: '<path d="M4.500 5v5h5M5 10a7.500 7.500 0 1 1-.8 5"/>', left: '<path d="m14.500 6-6 6 6 6"/>', right: '<path d="m9.500 6 6 6-6 6"/>', out: '<path d="M10 5H5v14h14v-5M14 4h6v6M20 4l-9 9"/>', hand: '<path d="M9 12V5.500a1.500 1.500 0 0 1 3 0V11l5 1.200a2 2 0 0 1 1.600 2.300L18 18a3.500 3.500 0 0 1-3.500 3h-2.300a4 4 0 0 1-3.200-1.600L5.500 15a1.500 1.500 0 0 1 2.300-1.900L9 14.200"/>'
  };

  /* ---------- what is remembered on this device ---------- */
  // where the windows are: small, in localStorage. Writing on videos and questions: IndexedDB 'arete-windows', because the app's own save needs the room in localStorage
  const mem = {}, pref = { get(k, d) { if (k in mem) return JSON.parse(mem[k]); try { return JSON.parse(localStorage.getItem('arete-win-' + k)) ?? d; } catch (_) { return d; } }, set(k, v) { mem[k] = JSON.stringify(v); try { localStorage.setItem('arete-win-' + k, mem[k]); } catch (_) { /* full or off: kept until the page closes */ } } };
  const box = (() => {
    const held = new Map(), run = (mode, f) => new Promise((ok, no) => { // opened each time: iPadOS drops a link that is left open
      const r = indexedDB.open('arete-windows', 1); r.onupgradeneeded = () => r.result.createObjectStore('ink'); r.onerror = () => no(r.error);
      r.onsuccess = () => { const d = r.result, t = d.transaction('ink', mode), q = f(t.objectStore('ink')); t.oncomplete = () => { d.close(); ok(q.result); }; t.onabort = t.onerror = () => { d.close(); no(t.error); }; };
    });
    return {
      get(k) { if (!held.has(k)) held.set(k, run('readonly', (s) => s.get(k)).then((v) => v || [], () => [])); return held.get(k); },
      set(k, v) { held.set(k, Promise.resolve(v)); run('readwrite', (s) => (v.length ? s.put(v, k) : s.delete(k))).catch(() => { if (!box.told) { box.told = true; NB.toast('That writing could not be saved on this device.'); } }); }
    };
  })();

  /* ---------- the bar ---------- */
  const here = () => NB.ink.page || {}, topic = (id) => Q.topic(id), layer = document.createElement('div'), dock = document.createElement('nav'), tab = document.createElement('button');
  layer.id = 'wins'; dock.id = 'dock'; dock.setAttribute('aria-label', 'Windows'); tab.id = 'untuck'; tab.setAttribute('aria-label', 'Show the bar'); tab.innerHTML = svg(I.right);
  dock.innerHTML = [['list', 'Videos', I.video], ['forms', 'Formulas', I.sigma], ['quest', 'Questions', I.q], ['pages', 'My pages', I.pages]].map(([k, n, i]) => `<button data-w="${k}" aria-label="${n}" aria-pressed="false">${svg(i)}<span>${n}</span></button>`).join('')
    + `<a href="https://claude.ai/new" target="_blank" rel="noopener noreferrer" aria-label="Open Claude"><svg aria-hidden="true"><use href="#i-claude"/></svg><span>Claude</span></a><hr><button id="aside" aria-label="Tidy up: the page on the left, windows on the right" aria-pressed="false">${svg(I.side)}<span>Tidy up</span></button><button id="tuck" aria-label="Hide this bar">${svg(I.left)}<span>Hide</span></button>`;
  body.append(layer, dock, tab);
  const tuck = (on, from) => { body.classList.toggle('tucked', on); dock.inert = on; pref.set('tucked', on); if (from) (on ? tab : $('#tuck')).focus({ preventScroll: true }); };
  tab.onclick = () => tuck(false, true); tuck(pref.get('tucked', false));

  // the app if it is on this device. A page can't ask whether it is, so if nothing took over there is a button for the website. Firefox swaps the page for an error if there is no app, so it gets the website
  $('a', dock).onclick = (e) => {
    if (e.metaKey || e.ctrlKey || e.shiftKey || /Firefox\//.test(navigator.userAgent)) return; e.preventDefault(); const top = window.parent, web = e.currentTarget.href; let went = false; const gone = () => { went = true; };
    top.addEventListener('blur', gone); window.addEventListener('blur', gone); document.addEventListener('visibilitychange', gone); top.location.href = 'claude://claude.ai/new';
    setTimeout(() => { top.removeEventListener('blur', gone); window.removeEventListener('blur', gone); document.removeEventListener('visibilitychange', gone); if (!went) NB.toast('Did the Claude app not open?', [['Use the website', () => window.open(web, '_blank', 'noopener')]], 9000); }, 1800);
  };

  /* ---------- the windows ---------- */
  let wins = [], z = 1, n = 0, at = '', filling = false; const SIZE = { list: [360, 470], video: [600, 430], forms: [460, 560], quest: [540, 520], pages: [460, 460], calc: [360, 720] }, GAP = 10, KIND = {};
  const area = () => ({ l: 6, t: Math.round($('#write>.bar').offsetHeight || 58) + 8, r: innerWidth - 6, b: innerHeight - (small() && !body.classList.contains('tucked') ? 84 : 8) });
  const put = (w) => { const a = area(); w.w = Math.max(230, Math.min(w.w, a.r - a.l)); w.h = Math.max(170, Math.min(w.h, a.b - a.t)); w.x = Math.max(a.l, Math.min(w.x, a.r - w.w)); w.y = Math.max(a.t, Math.min(w.y, a.b - w.h)); w.el.style.transform = `translate(${Math.round(w.x)}px,${Math.round(w.y)}px)`; w.el.style.width = w.w + 'px'; w.el.style.height = w.h + 'px'; };
  const front = (w) => { w.z = ++z; [...wins].sort((a, b) => !!a.pin - !!b.pin || a.z - b.z).forEach((v, i) => { v.el.style.zIndex = i + 1; v.el.classList.toggle('top', v === w); }); };
  const mark = () => {
    $$('[data-w]', dock).forEach((b) => b.setAttribute('aria-pressed', wins.some((w) => w.type === b.dataset.w))); $('#calcb').setAttribute('aria-expanded', wins.some((w) => w.type === 'calc')); $('#aside').setAttribute('aria-pressed', body.classList.contains('beside'));
    const sid = here().sid; $('[data-w=forms]', dock).hidden = !!sid && sid !== 'maths'; $('[data-w=list]', dock).hidden = !app || sid === 'cs'; $('[data-w=quest]', dock).hidden = !app; // only Maths has a booklet, and there are no Comp Sci videos
  };
  const lit = () => { const on = wins.filter((w) => w.type === 'video').map((w) => w.d.v); $$('.vid', layer).forEach((b) => b.setAttribute('aria-current', on.includes(b.dataset.v))); };
  const flat = (w) => ({ type: w.type, x: w.x, y: w.y, w: w.w, h: w.h, pin: w.pin, d: w.d }), doc = () => here().doc || here().id || '';
  const layouts = () => { const by = pref.get('by', {}); delete by[at]; const l = wins.filter((w) => !w.pin).sort((a, b) => a.z - b.z).map(flat); if (l.length) by[at] = l; const k = Object.keys(by); k.slice(0, Math.max(0, k.length - 80)).forEach((x) => delete by[x]); pref.set('by', by); }; // the last 80 things written on
  const keep = () => { if (filling || !at || body.dataset.at !== 'write') return; layouts(); pref.set('pinned', wins.filter((w) => w.pin).map(flat)); };
  const empty = (w) => { if (w.end) w.end(); w.end = null; $('.in', w.el).innerHTML = ''; };
  const fill = (w) => KIND[w.type](w, $('.in', w.el));
  const shut = (w, quiet) => { empty(w); w.el.remove(); wins = wins.filter((v) => v !== w); if (quiet) return; keep(); mark(); lit(); if (!wins.length) { if (body.classList.contains('beside')) beside(false); } else if (body.classList.contains('beside')) tidy(); };
  const title = (w, t) => { $('header b', w.el).textContent = t; w.el.setAttribute('aria-label', t); };
  const button = (w, name, label, icon) => { const old = $('header .' + name, w.el); if (old) old.remove(); const b = document.createElement('button'); b.className = name; b.title = label; b.setAttribute('aria-label', label); b.innerHTML = svg(icon); $('header .pin', w.el).before(b); return b; };
  const pull = (w, h, move) => h.addEventListener('pointerdown', (e) => {
    if (e.button || e.target.closest('header button')) return; e.preventDefault(); const s = { x: e.clientX, y: e.clientY, wx: w.x, wy: w.y, ww: w.w, wh: w.h }, el = w.el, id = e.pointerId; let raf = 0, last = e; h.setPointerCapture(id); el.classList.remove('glide', 'new'); el.classList.add('held'); body.classList.add('moving');
    const go = (v) => { if (v.pointerId !== id) return; last = v; if (!raf) raf = requestAnimationFrame(() => { raf = 0; move(s, last.clientX - s.x, last.clientY - s.y); put(w); }); };
    const end = (v) => { if (v.pointerId !== id) return; h.removeEventListener('pointermove', go); h.removeEventListener('lostpointercapture', end); el.classList.remove('held'); body.classList.remove('moving'); keep(); };
    h.addEventListener('pointermove', go); h.addEventListener('lostpointercapture', end); // comes after a lift, a cancel, or anything else that ends it
  });
  const make = (o, fresh) => {
    const w = { id: ++n, x: 0, y: 0, pin: false, d: {}, ...o }, el = (w.el = document.createElement('section')); el.className = 'win' + (fresh ? ' new' : '') + ' w-' + w.type; el.setAttribute('role', 'dialog');
    el.innerHTML = `<header><b></b><button class="pin" aria-label="Pin" title="Pin: stays on top and comes with you" aria-pressed="${!!w.pin}">${svg(I.pin)}</button><button class="x" aria-label="Close" title="Close">${svg(I.x)}</button></header><div class="in"></div><i class="grip"></i>`; layer.append(el); wins.push(w); put(w); fill(w); front(w);
    $('.x', el).onclick = () => shut(w); $('.pin', el).onclick = (e) => { w.pin = !w.pin; e.currentTarget.setAttribute('aria-pressed', w.pin); front(w); keep(); };
    el.addEventListener('pointerdown', () => { if (!el.classList.contains('top')) front(w); }, true);
    pull(w, $('header', el), (s, dx, dy) => { w.x = s.wx + dx; w.y = s.wy + dy; }); pull(w, $('.grip', el), (s, dx, dy) => { w.w = s.ww + dx; w.h = s.wh + dy; }); return w;
  };
  // a new one opens where it covers the other windows and the page least
  const spot = (w, h) => {
    const a = area(), r = $('.sheaf.now, .sheaf'), pr = r && r.getBoundingClientRect(), lap = (x, y, l, t, r2, b) => Math.max(0, Math.min(r2, x + w) - Math.max(l, x)) * Math.max(0, Math.min(b, y + h) - Math.max(t, y)); let best = null;
    for (let x = a.r - w; x >= Math.min(a.l + (small() ? 0 : 98), a.r - w); x -= 40) for (let y = a.t; y <= Math.max(a.t, a.b - h); y += 40) { const c = wins.reduce((s, v) => s + lap(x, y, v.x, v.y, v.x + v.w, v.y + v.h) * 2, 0) + (pr ? lap(x, y, pr.left, a.t, pr.left + pr.width * 0.6, a.b) : 0); if (!best || c < best.c) best = { x, y, c }; }
    return best || { x: a.l, y: a.t };
  };
  const open = (type, d = {}) => {
    const same = wins.find((w) => w.type === type && !w.pin); if (same && type !== 'list') { empty(same); same.d = d; fill(same); front(same); keep(); lit(); return same; } // a pinned one is left alone, and the new one opens beside it
    let [w, h] = SIZE[type]; const a = area(); w = Math.min(w, a.r - a.l); h = Math.min(h, a.b - a.t, small() ? innerHeight * 0.52 : 9999); const o = make({ type, d, w, h, ...spot(w, h) }, true); mark(); lit(); if (body.classList.contains('beside')) tidy(); keep(); return o;
  };
  const press = (type) => { const w = wins.filter((v) => v.type === type).pop(); if (!w) return open(type); if (w.el.classList.contains('top') || wins.length === 1) shut(w); else front(w); return null; };

  /* ---------- tidy up: the page to the left, every window in its own place on the right ---------- */
  const beside = (on) => {
    body.classList.toggle('beside', on); if (on) body.style.setProperty('--room', Math.round(Math.max(400, Math.min(820, innerWidth * (wins.length > 2 ? 0.5 : 0.41)))) + 'px'); mark(); pref.set('beside', on); clearTimeout(beside.t);
    beside.t = setTimeout(() => { if (body.dataset.at !== 'write' || NB.ink.writing) return; const y = NB.ink.y, v = $('#view'); NB.ink.resetZoom(); requestAnimationFrame(() => { v.scrollTop = Math.max(0, NB.ink.leaf.top + (y < 60 ? 0 : y * NB.ink.zoom)); }); }, 60);
  };
  const set = (q, x, y, w, h) => { q.el.classList.remove('new'); q.el.classList.add('glide'); Object.assign(q, { x, y, w, h }); put(q); };
  const tidy = () => {
    if (!wins.length) { beside(false); return; }
    if (wins.length > 3 && wins.some((w) => w.type === 'video')) { const l = wins.find((w) => w.type === 'list' && !w.pin); if (l) { shut(l, true); } } // a video is up, so its list only takes room the others need
    beside(true);
    const a = area(), room = small() ? innerWidth : parseInt(body.style.getPropertyValue('--room'), 10), top = small() ? innerHeight * 0.46 : a.t, L = innerWidth - room + (small() ? 6 : 0), full = a.r - L, order = { video: 0, quest: 1, list: 2, forms: 3, pages: 4 };
    const calc = wins.find((w) => w.type === 'calc'), rest = wins.filter((w) => w !== calc).sort((p, q) => order[p.type] - order[q.type]); let wide = full;
    if (calc) { if (rest.length) wide = full - GAP - Math.min(330, full * 0.45); const x = rest.length ? L + wide + GAP : L; set(calc, x, top, a.r - x, a.b - top); }
    const rows = (list, y, per) => { const m = Math.ceil(list.length / per), h = (a.b - y - GAP * (m - 1)) / m; list.forEach((q, i) => { const alone = per === 1 || (i === list.length - 1 && list.length % per), cw = alone ? wide : (wide - GAP) / 2; set(q, L + (alone ? 0 : (i % 2) * (cw + GAP)), y + Math.floor(i / per) * (h + GAP), cw, h); }); };
    const vs = rest.filter((q) => q.type === 'video'), low = rest.filter((q) => q.type !== 'video'), two = wide > 480; // videos go across the top, and the others sit under them
    if (!vs.length || !low.length) rows(rest, top, two && rest.length > 2 ? 2 : 1);
    else {
      const H = a.b - top, across = two && vs.length > 1, vw = across ? (wide - GAP) / 2 : wide, deep = across ? Math.ceil(vs.length / 2) : vs.length, vh = Math.min(vw * 9 / 16 + 152, (H * 0.56) / deep);
      vs.forEach((q, i) => set(q, L + (across ? (i % 2) * (vw + GAP) : 0), top + (across ? Math.floor(i / 2) : i) * (vh + GAP), vw, vh)); rows(low, top + deep * (vh + GAP), two && low.length > 1 ? 2 : 1);
    }
    keep();
  };

  /* ---------- the videos: this page's topic first, then every topic ---------- */
  const PART = { 1: 'Pure', 2: 'Statistics', 3: 'Mechanics' }, videos = () => (app && app.lessons) || [], extras = () => (app && app.lessonExtras) || [];
  KIND.list = (w, el) => {
    const sid = here().sid === 'econ' ? 'econ' : 'maths', all = videos().filter((v) => v.subject === sid), subj = SUBJECTS.find((s) => s.id === sid), t = topic(here().tid), mine = t && app && app.lessonsFor ? app.lessonsFor(t.id) : [], exam = extras().filter((v) => v.subject === sid); w.tid = here().tid; title(w, all.length ? all[0].teacher : 'Videos');
    const row = (v) => `<button class="vid" data-v="${esc(v.video)}">${svg(I.play)}<span>${esc(v.title)}${v.also ? `<i>${esc(v.topic ? topic(v.topic).name : 'For the whole exam')}</i>` : ''}</span><small>${v.start ? '<em>Watch first</em> ' : ''}${v.mins ? v.mins + ' min' : ''}</small></button>`, rows = (l) => l.map((v, i) => (v.part && v.part !== (l[i - 1] || {}).part ? `<h4>${esc(v.part)}</h4>` : '') + row(v)).join('');
    const tree = (ts) => [...new Set(ts.map((x) => x.group))].map((g) => { const l = ts.filter((x) => x.group === g && all.some((v) => v.topic === x.id)); return !l.length ? '' : `<details><summary>${esc(g)}<small>${l.length}</small></summary>${l.map((x) => { const vs = all.filter((v) => v.topic === x.id); return `<details><summary>${x.code ? x.code + ' ' : ''}${esc(x.name)}<small>${vs.length}</small></summary>${rows(vs)}</details>`; }).join('')}</details>`; }).join('');
    const every = sid === 'maths' ? Object.entries(PART).map(([k, p]) => `<details><summary>${p}</summary>${tree(subj.topics.filter((x) => x.code[0] === k))}</details>`).join('') : tree(subj.topics), home = `${mine.length ? `<h3 class="now">${esc(t.name)}</h3>${rows(mine)}` : ''}<h3>All ${new Set(all.concat(exam).map((v) => v.video)).size} videos</h3>${every}${exam.length ? `<details><summary>For the whole exam<small>${exam.length}</small></summary>${rows(exam)}</details>` : ''}`;
    el.innerHTML = `<label class="vfind">${svg(I.find)}<input type="search" placeholder="Find a video" aria-label="Find a video" autocomplete="off"></label><div class="scr vidlist">${home}</div>`; const list = $('.vidlist', el);
    $('input', el).oninput = (e) => { const s = e.target.value.trim().toLowerCase().split(/\s+/).filter(Boolean), l = all.concat(exam).filter((v) => { const x = topic(v.topic), y = `${v.title} ${v.part} ${x ? x.name + ' ' + x.code : ''}`.toLowerCase(); return s.every((k) => y.includes(k)); }).slice(0, 60); list.innerHTML = !s.length ? home : l.length ? l.map(row).join('') : '<p class="empty">No video matches that.</p>'; lit(); };
    list.onclick = (e) => { const b = e.target.closest('[data-v]'); if (b) open('video', { v: b.dataset.v }); }; lit();
  };
  const playing = (w) => wins.forEach((v) => { if (v !== w && v.pause) v.pause(); }); // one at a time
  KIND.video = (w, el) => { const v = videos().concat(extras()).find((q) => q.video === w.d.v); title(w, v ? v.title : 'Video'); if (v) VideoWindow(w, el, v, { svg, I, esc, box, keep, button, playing }); else el.innerHTML = '<p class="empty">That video isn’t in Areté any more.</p>'; };

  /* ---------- the exam formula booklet, opened at the part this page needs ---------- */
  KIND.forms = (w, el) => { title(w, 'Formula booklet'); w.tid = here().tid; const t = topic(here().tid), book = FormulaBook(el, { codes: here().sid === 'maths' && t && t.code ? [t.code] : [], dark: !!w.d.dark }); button(w, 'moon', 'Dark paper', I.moon).onclick = () => { w.d.dark = book.dark(); keep(); }; };

  /* ---------- questions from the bank, on this page's topic. The pen works on them too ---------- */
  KIND.quest = (w, el) => {
    const V = app && app.v4, sid = here().sid || 'maths', subj = SUBJECTS.find((s) => s.id === sid) || SUBJECTS[0], WIDE = 540; w.tid = here().tid; title(w, 'Questions'); if (!V || !V.bankFor) { el.innerHTML = '<p class="empty">Open Space from Areté to get questions.</p>'; return; }
    const has = (id) => subj.topics.some((t) => t.id === id); let id = has(w.d.t) ? w.d.t : has(here().tid) ? here().tid : subj.topics[0].id, lay = null, turn = 0, all = [], list = [], now = null, back = [];
    el.innerHTML = `<div class="pick"><select class="tp" aria-label="Topic">${subj.topics.map((t) => `<option value="${esc(t.id)}">${t.code ? t.code + ' ' : ''}${esc(t.name)}</option>`).join('')}</select><select class="lv" aria-label="Kind of question"></select></div><div class="scr white"><div class="fitq"><div class="askq"></div><div class="scheme" hidden></div></div></div>
      <div class="foot"><button class="pr" aria-label="Question before">${svg(I.left)}</button><span></span><button class="nx" aria-label="Next question">${svg(I.right)}</button><i></i><button class="undo" hidden>Undo</button><button class="ms">Answer</button><button class="use">To my page</button></div>`;
    const ask = $('.askq', el), scr = $('.scr', el), fitq = $('.fitq', el), scheme = $('.scheme', el), kinds = $('.lv', el), undo = $('.undo', el), order = ['B', 'A', 'A*']; $('.tp', el).value = id;
    const fit = () => { const k = scr.clientWidth / WIDE; fitq.style.transform = `scale(${k})`; fitq.style.marginBottom = fitq.offsetHeight * (k - 1) + 'px'; }, ro = new ResizeObserver(fit); ro.observe(scr); ro.observe(fitq); // set at one width and scaled, so the writing stays on the words
    const answer = (on) => { w.d.ms = on; scheme.hidden = !on; $('.ms', el).textContent = on ? 'Hide answer' : 'Answer'; };
    const load = async () => {
      const q = list[w.d.i], me = ++turn; answer(false); if (lay) { lay.end(); lay = null; } back = []; undo.hidden = true; now = null; $('.foot span', el).textContent = list.length ? `${w.d.i + 1} of ${list.length}` : ''; if (!q) { ask.innerHTML = '<p class="empty" style="color:inherit">There are no questions like that on this topic.</p>'; return; }
      const key = 'q-' + q.id, [b, ink] = await Promise.all([V.bankQuestion(q.id), box.get(key)]); if (me !== turn || !b) return; now = b; let s = ink; title(w, `Question, ${b.marks} mark${b.marks === 1 ? '' : 's'}`); ask.innerHTML = `<div class="qq">${b.v}</div>`; scheme.innerHTML = `<h3>Mark scheme</h3>${b.scheme}`; scr.scrollTop = 0;
      const to = (v) => { s = v; box.set(key, s); undo.hidden = !back.length; }; lay = InkLayer(ask, { get: () => s, set: (v) => { back.push(s); if (back.length > 100) back.shift(); to(v); } }); undo.onclick = () => { if (!back.length) return; to(back.pop()); lay.draw(); }; keep();
    };
    const pick = (fresh) => { all = V.bankFor(id); const l = [...new Set(all.map((q) => q.kind))].sort((a, b) => order.indexOf(a) - order.indexOf(b) || parseInt(a, 10) - parseInt(b, 10) || 0); kinds.innerHTML = `<option value="">All ${all.length}</option>` + l.map((k) => `<option>${esc(k)}</option>`).join(''); if (!l.includes(w.d.k)) w.d.k = ''; kinds.value = w.d.k; sift(fresh); };
    const sift = (fresh) => { list = all.filter((q) => !w.d.k || q.kind === w.d.k); const i = list.findIndex((q) => q.id === w.d.q); w.d.i = !fresh && i >= 0 ? i : 0; w.d.t = id; w.d.q = (list[w.d.i] || {}).id; load(); };
    const step = (d) => { if (!list.length) return; w.d.i = (w.d.i + d + list.length) % list.length; w.d.q = list[w.d.i].id; load(); };
    $('.tp', el).onchange = (e) => { id = e.target.value; pick(true); }; kinds.onchange = () => { w.d.k = kinds.value; sift(true); }; $('.nx', el).onclick = () => step(1); $('.pr', el).onclick = () => step(-1);
    $('.ms', el).onclick = () => { if (!now) return; answer(!w.d.ms); requestAnimationFrame(() => { fit(); if (w.d.ms) scr.scrollTop = scheme.offsetTop * scr.clientWidth / WIDE - 40; }); }; $('.use', el).onclick = () => { if (now) NB.arrive({ k: 'h', v: now.v, t: now.t }); };
    pick(false); w.writing = () => !!lay && lay.writing; w.undo = () => undo.click(); w.end = () => { turn++; ro.disconnect(); if (lay) lay.end(); w.writing = w.undo = null; };
  };

  /* ---------- your other pages, to look back at while you write ---------- */
  KIND.pages = (w, el) => {
    const list = [...NB.pages.values()].filter((p) => p.q || p.s.length).sort((a, b) => b.at - a.at), name = (p) => (topic(p.tid) ? topic(p.tid).name : 'Not filed yet'); let shots = null;
    const draw = (p, host, big) => {
      const m = document.createElement('div'); m.className = 'mini'; m.innerHTML = p.q ? `<div class="qq">${Q.blocks(p.q)}</div>` : ''; host.append(m); const c = document.createElement('canvas'), x = c.getContext('2d'); m.append(c);
      const ink = () => { const deep = p.s.length ? Ink.all(p.s)[3] : 0, H = Math.min(6000, Math.max((p.q ? m.firstChild.offsetHeight : 0) + 60, deep + 40)), d = big ? 2 : 0.5; c.width = 720 * d; c.height = H * d; c.style.height = m.style.height = H + 'px'; x.scale(d, d); p.s.filter((k) => k.k !== 't').forEach((k) => { x.globalAlpha = k.k === 'h' ? Ink.HL : 1; Ink.paint(x, k, false); }); const k = host.clientWidth / 720; m.style.transform = `scale(${k})`; m.style.marginBottom = H * (k - 1) + 'px'; };
      ink(); $$('img', m).forEach((i) => { if (!i.complete) i.onload = ink; }); return ink;
    };
    const grid = () => {
      if (w.end) w.end(); title(w, 'My pages'); w.d.p = null; el.innerHTML = list.length ? '<div class="scr pgrid"></div>' : '<p class="empty">Nothing written yet. Pages you write on show up here.</p>'; if (!list.length) return;
      const by = new Map(); shots = new IntersectionObserver((l) => l.forEach((e) => { if (e.isIntersecting) { shots.unobserve(e.target); draw(by.get(e.target), $('.th', e.target)); } }), { root: $('.pgrid', el), rootMargin: '200px' }); w.end = () => { shots.disconnect(); w.end = null; }; // only the ones in sight are drawn
      list.forEach((p) => { const b = document.createElement('button'), z2 = p.set && NB.sets.get(p.set); b.innerHTML = `<span class="th"></span>${esc(name(p))}<small>${p === here() ? 'You are on this one' : esc(z2 ? z2.name || z2.title || 'From a paper' : '')}</small>`; by.set(b, p); $('.pgrid', el).append(b); b.onclick = () => one(p); shots.observe(b); });
    };
    const one = (p) => { if (w.end) w.end(); title(w, name(p)); w.d.p = p.id; el.innerHTML = '<div class="scr white"></div><div class="foot"><button class="all">All pages</button><i></i><button class="use">Write on it</button></div>'; const ro = new ResizeObserver(draw(p, $('.scr', el), true)); ro.observe($('.scr', el)); w.end = () => { ro.disconnect(); w.end = null; }; $('.all', el).onclick = grid; $('.use', el).onclick = () => NB.open(p); keep(); };
    const p = w.d.p && NB.pages.get(w.d.p); if (p) one(p); else grid();
  };

  /* ---------- the calculator, from the button in the top bar ---------- */
  KIND.calc = (w, el) => { title(w, 'fx-CG100'); el.innerHTML = '<iframe title="fx-CG100" src="../cg100-new/index.html#paper"></iframe>'; };
  $('#calcb').onclick = () => { const w = press('calc'); if (w) $('iframe', w.el).focus({ preventScroll: true }); };

  /* ---------- moving between pages ---------- */
  const sync = () => {
    if (body.dataset.at !== 'write') { if (at) { layouts(); wins.filter((w) => !w.pin).forEach((w) => shut(w, true)); at = ''; mark(); } body.classList.remove('beside'); return; } // a pinned one comes along to the books
    const d = doc(); if (!d) return;
    if (d !== at) {
      if (at) { layouts(); wins.filter((w) => !w.pin).forEach((w) => shut(w, true)); } at = d; filling = true;
      if (!sync.once) { sync.once = true; pref.get('pinned', []).filter((o) => KIND[o.type]).forEach((o) => make(o)); } (pref.get('by', {})[d] || []).filter((o) => KIND[o.type]).forEach((o) => make(o)); filling = false;
      if (pref.get('beside', false) && wins.length) tidy(); else body.classList.remove('beside'); lit();
    }
    mark(); wins.forEach((w) => { if (/^(list|quest|forms)$/.test(w.type) && w.tid !== here().tid) { empty(w); if (w.type === 'quest') w.d = {}; fill(w); } }); // the page moved to another topic, so they follow
  };
  new MutationObserver(sync).observe(body, { attributes: true, attributeFilter: ['data-at'] }); new MutationObserver(sync).observe($('#topic'), { childList: true, subtree: true, characterData: true });
  dock.onclick = (e) => { const b = e.target.closest('button'); if (!b) return; if (b.id === 'tuck') tuck(true, true); else if (b.id !== 'aside') press(b.dataset.w); else if (body.classList.contains('beside')) beside(false); else { if (!wins.length) open(app && here().sid !== 'cs' ? 'list' : 'pages'); tidy(); } };
  addEventListener('message', (e) => {
    if (e.origin !== location.origin) return; if (e.data === 'arete:close-calculator') wins.filter((w) => w.type === 'calc' && $('iframe', w.el).contentWindow === e.source).forEach((w) => shut(w));
    if (e.source === window.parent && e.data && e.data.arete && e.data.is === 'away') { keep(); wins.forEach((w) => w.pause && w.pause()); } // Leith has gone to another part of Areté
  });
  let rz = 0; addEventListener('resize', () => { clearTimeout(rz); rz = setTimeout(() => { if (body.classList.contains('beside')) tidy(); else wins.forEach(put); }, 120); });
  window.addEventListener('keydown', (e) => {
    if (body.dataset.at !== 'write' || body.classList.contains('cleared')) return; const w = wins.find((v) => v.el.classList.contains('top')), inside = layer.contains(document.activeElement);
    if (e.key === 'Escape' && w && (inside || w.type === 'calc')) { e.stopImmediatePropagation(); shut(w); }
    else if ((e.metaKey || e.ctrlKey) && !e.shiftKey && e.key.toLowerCase() === 'z' && w && w.undo && lastIn && !/^INPUT$/.test(document.activeElement.tagName)) { e.preventDefault(); e.stopImmediatePropagation(); w.undo(); } // the last thing touched was that window, not the page
  }, true);
  let lastIn = false; document.addEventListener('pointerdown', (e) => { lastIn = layer.contains(e.target); if (!lastIn && layer.contains(document.activeElement) && document.activeElement.blur) document.activeElement.blur(); }, true); // so the page's own keys work again
  layer.addEventListener('keydown', (e) => { if (e.target.tagName === 'SELECT' || e.target.closest('.vidlist,.fk') && /^Arrow/.test(e.key)) e.stopPropagation(); }); // not a shortcut for the page
  window.WINS = { open, tidy, tuck, pause() { wins.forEach((w) => w.pause && w.pause()); }, get all() { return wins; }, get writing() { return wins.some((w) => w.writing && w.writing()); }, pref, box };
  sync();
})();

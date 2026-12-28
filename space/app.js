/* The notebook itself: pages, saving, tools, paste, copy, replay and finding things. The books: books.js. */
(function () {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)], esc = Q.esc, body = document.body;
  const icon = (n) => `<svg aria-hidden="true"><use href="#${n}"/></svg>`, plural = (n, w) => `${n} ${w}${n === 1 ? '' : 's'}`;
  const pref = { get(k, d) { try { const v = localStorage.getItem('arete-nb-' + k); return v === null ? d : JSON.parse(v); } catch (_) { return d; } }, set(k, v) { try { localStorage.setItem('arete-nb-' + k, JSON.stringify(v)); } catch (_) { /* storage off */ } } };

  /* ---------- pages, kept on this device, and on your others (cloud.js) ---------- */
  const pages = new Map(), sets = new Map(); let db = null, dirty = new Set(), wait = 0, since = 0, saveOk = true, cloud = null;
  // iPadOS can drop the link to the device's storage while Areté is in the background, so a save that fails opens it again and has another go
  const openDb = () => new Promise((ok) => { let late = false; const t = setTimeout(() => { late = true; ok(null); }, 5000); try { const r = indexedDB.open('arete-notebook', 1); r.onupgradeneeded = () => r.result.createObjectStore('pages', { keyPath: 'id' }); r.onsuccess = () => { const d = r.result; if (late) { d.close(); return; } clearTimeout(t); d.onclose = () => { if (db === d) db = null; }; ok(d); }; r.onerror = () => { clearTimeout(t); ok(null); }; } catch (_) { clearTimeout(t); ok(null); } });
  const kept = () => new Promise((ok) => { const t = setTimeout(() => ok(null), 8000), end = (v) => { clearTimeout(t); ok(v); }; try { const r = db.transaction('pages').objectStore('pages').getAll(); r.onsuccess = () => end(r.result); r.onerror = () => end(null); } catch (_) { end(null); } }); // everything on the device; null if it couldn't be read
  let cost = 0; // how long the last save held everything up, in ms: copying a full page of writing takes a while
  const write = (ids) => new Promise((ok) => { const w = setTimeout(() => ok(false), 5000), end = (v) => { clearTimeout(w); ok(v); }; try { const t = db.transaction('pages', 'readwrite'), s = t.objectStore('pages'); const t0 = performance.now(); ids.forEach((id) => { const p = pages.get(id) || sets.get(id); if (p) s.put(p); else s.delete(id); }); cost = performance.now() - t0; if (t.commit) t.commit(); t.oncomplete = () => end(true); t.onabort = t.onerror = () => end(false); } catch (_) { end(false); } });
  let loaded = false, mending = null; // loaded: what was on the device has been read. Nothing is written over it before that
  const adopt = (had) => { had.forEach((p) => { const now = (p.kind ? sets : pages).get(p.id); if (!now) (p.kind ? sets : pages).set(p.id, p); else if (!p.kind && p.s.length) { const mine = new Set(now.s.map((k) => k.t + '|' + k.p.length)), more = p.s.filter((k) => !mine.has(k.t + '|' + k.p.length)); if (more.length) { now.s = [...more, ...now.s]; if (p.own) now.own = true; dirty.add(p.id); } } }); loaded = true; };
  const mend = () => mending || (mending = (async () => { db = await openDb(); if (db && !loaded) { const had = await kept(); if (had) { adopt(had); if (body.dataset.at === 'sky') { side(); books.refresh(); } else if (ink.page) { ink.forget(); dress(); ink.refresh(); } } else db = null; } mending = null; return !!db; })());
  const flush = () => { // true once it is really on the device
    clearTimeout(wait); since = 0; const ids = [...dirty]; if (cloud && ids.length) cloud.changed(ids); if (!ids.length && db) return Promise.resolve(true); dirty.clear();
    return (db && loaded ? write(ids) : Promise.resolve(false)).then(async (ok) => ok || await mend() && write(ids)).then((ok) => {
      if (ok) { if (!saveOk) { saveOk = true; toast('Saving again. Everything here is kept.'); } return true; }
      ids.forEach((id) => dirty.add(id)); unsaved(); clearTimeout(wait); wait = setTimeout(flush, 4000); return false;
    });
  };
  const unsaved = () => { saveOk = false; toast('Not saved yet. Trying again, so keep this open.', [], 6000); };
  // soon after each stroke, but never while the pen is down. A page that is slow to save waits for a longer gap, or the pen stops at every stroke
  const save = (p) => { dirty.add(p.id); clearTimeout(wait); since = since || Date.now(); const gap = Math.max(180, Math.min(1500, cost * 20)), due = () => { if (ink.down && !document.hidden) wait = setTimeout(due, 60); else flush(); }; wait = setTimeout(due, Math.max(0, Math.min(gap, since + (gap > 180 ? 10000 : 1500) - Date.now()))); };
  const settle = () => { flush(); if (cloud) cloud.now(); };
  addEventListener('pagehide', settle); document.addEventListener('visibilitychange', () => { if (document.hidden) settle(); else if (cloud) cloud.now(true); });
  const text = (p) => (p.q || []).map((b) => (b.k === 't' ? b.v : b.k === 'h' ? b.t : '')).join('\n'), subj = (p) => SUBJECTS.find((s) => s.id === p.sid) || SUBJECTS[0], tname = (p) => { const t = Q.topic(p.tid); return t ? t.name : 'Not filed yet'; };
  const real = (p) => (p.q || p.s.length) && !p.quiet; // an untouched blank page isn't worth listing, nor is a page of a lesson you have not got to
  const newest = (list) => list.filter(real).sort((a, b) => b.at - a.at), byTopic = (id) => newest([...pages.values()].filter((p) => p.tid === id));
  const add = (o) => { const p = { id: 'p' + Date.now().toString(36) + Math.random().toString(36).slice(2, 6), sid: 'maths', tid: null, made: Date.now(), at: Date.now(), q: null, qh: 0, s: [], paper: pref.get('paper', 'lined'), night: pref.get('night', false), tint: pref.get('tint', '') || undefined, mark: null, ...o }; p.doc = p.doc || p.id; pages.set(p.id, p); return p; };
  // pages that run on from one another are one thing (doc): one entry in the book, one topic. A page without a doc is a thing of its own
  const docOf = (p) => p.doc || p.id, order = (a, b) => a.made - b.made || (a.id < b.id ? -1 : 1), mates = (p) => (p.set ? [p] : [...pages.values()].filter((x) => !x.set && docOf(x) === docOf(p) && (x === p || real(x))).sort(order));

  // a finished paper or a lesson is a set: { id, kind: quali | race | mock | lesson, sid, tids, name, at, got, of, mins, limit, rank, grade, place }. Its questions are ordinary pages that carry its id and their number
  const KIND = { quali: 'Qualifying', race: 'Race sim', mock: 'Mock', lesson: 'Lesson' }, inSet = (id) => [...pages.values()].filter((p) => p.set === id).sort((a, b) => a.n - b.n), setOf = (p) => (p && p.set ? sets.get(p.set) : null), latest = () => [...sets.values()].sort((a, b) => b.at - a.at), loose = (id) => byTopic(id).filter((p) => !p.set);
  const look = () => (pref.get('look') ? { paper: pref.get('paper', 'lined'), night: pref.get('night', false), tint: pref.get('tint', '') || undefined } : {}); // the paper picked for every page, which new papers and lessons get too
  const addSet = (z, at = z.at || Date.now()) => {
    const { pages: list, ago, ...o } = z; if (sets.has(o.id)) return; sets.set(o.id, { ...o, at, tids: [...new Set(list.map((p) => p.tid))] }); dirty.add(o.id);
    list.forEach((p, i) => { const id = `${o.id}-${i + 1}`; pages.set(id, { made: at, at: at - i, sid: o.sid, qh: 0, night: false, paper: 'exam', ...p, ...look(), id, set: o.id, n: i + 1, sample: !!o.sample, shift: p.s.length > 0, s: p.s.map((k) => Ink.make({ ...k, t: at + k.t })) }); dirty.add(id); });
  };

  // a lesson is sent again whenever it changes in the app. A page you have written on here (own) keeps your writing
  const free = (p) => { pages.delete(p.id); dirty.add(p.id); if (p.own) { const { set, key, n, lab, quiet, ...o } = p; o.id = `p${p.id}-kept`.slice(0, 80); if (pages.has(o.id)) o.id = `p${p.id}-${Date.now().toString(36)}`.slice(0, 80); pages.set(o.id, o); dirty.add(o.id); } };
  // every device sends its own copy of a lesson. So each stroke carries the device it was written on (dv), and a device only replaces its
  // own; and each device remembers for itself which lessons it has sent, and as they were (sent)
  const me = pref.get('dev') || Math.random().toString(36).slice(2, 10), sent = pref.get('sent', {}); pref.set('dev', me);
  const others = (p) => (p ? p.s.filter((k) => k.dv && k.dv !== me).map((k) => (p.shift ? k : Ink.make({ ...k, p: k.p.map((v, i) => (i % 3 === 1 ? v - p.qh : v)) }))) : []);
  const addLesson = (z) => {
    const { pages: list, sig, ...o } = z, had = new Map(inSet(o.id).map((p) => [p.key, p])); sent[o.id] = sig; sets.set(o.id, { ...o, tids: [...new Set(list.map((p) => p.tid).filter(Boolean))] }); dirty.add(o.id);
    list.forEach((p, i) => {
      const id = `${o.id}-${p.key}`, was = had.get(p.key), n = i + 1; had.delete(p.key); dirty.add(id);
      if (was && was.own) { Object.assign(was, { n, lab: p.lab, quiet: false }); if (p.mark && !(was.mark && was.mark.t)) was.mark = p.mark; return; }
      const at = was && was.at || o.at - i, s = [...others(was), ...p.s.map((k) => Ink.make({ ...k, t: o.at + k.t, dv: me }))], page = { made: o.at, sid: o.sid, night: false, paper: 'lined', ...p, ...look(), id, at, set: o.id, n, qh: 0, quiet: !s.length && !p.mark, shift: s.length > 0, s };
      if (was) Object.assign(was, page); else pages.set(id, page); shots.delete(id); ink.stale([id]); if (was === ink.page && body.dataset.at === 'write') open(was, true);
    });
    had.forEach(free);
  };
  const lessons = ({ all, sets: list }) => { list.forEach(addLesson); [...sets.values()].filter((z) => z.kind === 'lesson' && sent[z.id] && !all.includes(z.id)).forEach((z) => { inSet(z.id).forEach(free); sets.delete(z.id); dirty.add(z.id); delete sent[z.id]; }); pref.set('sent', sent); flush(); }; // one that only another device has sent is left: this one hasn't heard of it yet

  /* ---------- the pen ---------- */
  const el = { view: $('#view'), stack: $('#stack'), live: $('#live') };
  const ink = Ink(el, {
    dress: (l) => clothe(l), turn() { closePop(); pref.set('last', ink.page.id); label(); buttons(); }, // scrolled, or wrote, on to another page
    change(p, what, whole) { if (p.key && ('s' in what || 'q' in what || 'mark' in what)) { p.own = true; p.quiet = false; } save(p); restack(); if (whole || 'q' in what && !('s' in what && Object.keys(what).length === 1)) dress(false); buttons(); if (what.s && !pref.get('wrote')) pref.set('wrote', true); },
    select(box, moving) { if (!box) { if (pop.kind === 'sel' || moving) closePop(); return; } selMenu(box); },
    scroll(y) { peek(y); }, zoom(k) { const b = $('#zoom'); b.hidden = ink.opened; b.textContent = Math.round(k * 100) + '%'; },
    finger(pen) { if (!pen && !pref.get('told')) { pref.set('told', true); toast('A finger scrolls, so your palm can rest. Write with your Pencil.', [['Write with my finger', () => setFinger(true)]], 9000); } },
    tap2() { ink.undo(); buttons(); }, tap3() { ink.redo(); buttons(); }
  });
  const tool = ink.tool; Object.assign(tool.pen, pref.get('pen', {})); Object.assign(tool.hl, pref.get('hl', {})); Object.assign(tool.rub, pref.get('rub', {})); Object.assign(tool.tape, pref.get('tape', {})); tool.finger = pref.get('finger', false);
  const setFinger = (v) => { tool.finger = v; pref.set('finger', v); };
  const colour = (c) => Ink.colour(c, ink.page && ink.page.night);
  const buttons = () => {
    $$('[data-tool]').forEach((b) => { b.setAttribute('aria-pressed', b.dataset.tool === tool.name); const i = $('i', b); if (i) i.style.setProperty('--c', colour((tool[b.dataset.tool] || tool.pen).c || tool.pen.c)); });
    const [u, r] = ink.can(); $('#undo').disabled = !u; $('#redo').disabled = !r; body.dataset.pen = tool.name;
  };

  /* ---------- showing a page ---------- */
  // clothe: the question, paper and score on a page's leaf. dress: the same for the page you are on, with its labels
  const laid = new WeakMap(), raw = (p) => { const l = laid.get(p); return l && l.s === p.s ? { ...p, s: l.from, shift: true, qh: 0 } : p; }; // writing that has only been moved below its question to be shown is not a change to send
  const clothe = (l, measure) => {
    const p = l.page; l.q.className = 'q ' + (p.q ? (p.set ? 'qq sat' : 'qq') : 'clean'); l.q.innerHTML = p.q ? Q.blocks(p.q) : ''; l.sheet.dataset.paper = ruled(p); l.sheet.classList.toggle('night', !!p.night); if (p.tint) l.sheet.dataset.tint = p.tint; else delete l.sheet.dataset.tint; l.gpt.hidden = !!p.set;
    if (el.view.clientWidth) { const h = l.q.offsetHeight; if (measure || !p.qh || !p.q) p.qh = h; if (p.shift) { const from = p.s; p.s = Ink.shift(p, -1e9, p.qh); delete p.shift; laid.set(p, { from, s: p.s }); } } l.rule.style.top = p.qh + 'px';
    const s = l.score; s.hidden = !p.mark; if (p.mark) { s.classList.toggle('say', !!p.mark.say); s.textContent = p.mark.say || (p.mark.got === null ? 'Marked' : `${p.mark.got}/${p.mark.of}`); s.setAttribute('aria-label', `Marked ${s.textContent}. Read the marking`); }
  };
  const dress = (measure = true) => { clothe(ink.leaf, measure); label(); buttons(); peek(ink.y); };
  // the pages that share a scroll: a paper's questions, or the pages of one thing you are writing, with a clean page waiting at the end
  const spare = new Set(), blank = (p) => !p.q && !p.s.length && !p.mark; // spare: clean pages you have scrolled to and not written on. They are not kept
  const line = (p) => {
    if (p.set && sets.has(p.set)) return inSet(p.set);
    const l = [...pages.values()].filter((x) => x === p || !x.set && docOf(x) === docOf(p) && (!blank(x) || spare.has(x))).sort(order), end = l[l.length - 1];
    if (end === p || !blank(end)) { const n = add({ doc: docOf(end), sid: end.sid, tid: end.tid, paper: end.paper, night: end.night, tint: end.tint, made: Math.max(Date.now(), end.made + 1) }); spare.add(n); l.push(n); } return l;
  };
  const restack = () => { if (ink.page && pages.has(ink.page.id)) ink.run(line(ink.page)); };
  const BOARD = { maths: 'edexcel', cs: 'eduqas', econ: 'aqa' }, ruled = (p) => (p.paper === 'exam' ? BOARD[p.sid] || 'edexcel' : p.paper);
  const label = () => { const p = ink.page, m = Q.marks(text(p)), t = Q.topic(p.tid); restack(); const l = p.set ? [] : ink.leaves.map((x) => x.page), n = l.filter((x) => !blank(x) || x === p).length; ink.leaf.sheet.dataset.paper = ruled(p); $('#marks').hidden = !!p.set; $('#topic b').textContent = t ? t.name : 'Choose a topic'; $('#topic small').textContent = [subj(p).name, m ? `${plural(m, 'mark')}, about ${Math.round(m * 1.2)} min` : '', n > 1 ? `Page ${l.indexOf(p) + 1} of ${Math.max(n, l.indexOf(p) + 1)}` : '', p.set ? KIND[setOf(p).kind] : ''].filter(Boolean).join(' · ') + (p.sample ? ' · Sample' : ''); steps(); };
  // a paper's questions, one after another
  const steps = () => { const p = ink.page, z = setOf(p), b = $('#steps'); b.hidden = !z; if (!z) return; const l = inSet(z.id), i = l.indexOf(p); b.innerHTML = `<button data-step="-1" aria-label="Question before"${i ? '' : ' disabled'}><svg viewBox="0 0 24 24"><path d="m14.5 6-6 6 6 6"/></svg></button><button data-whole><b>${p.key ? esc(p.lab) : `${p.lab ? esc(p.lab) + ', q' : 'Q'}uestion ${p.n} of ${l.length}`}</b><small>${esc(z.name)}${p.key ? `, ${p.n} of ${l.length}` : ''}</small></button><button data-step="1" aria-label="Next question"${i < l.length - 1 ? '' : ' disabled'}><svg viewBox="0 0 24 24"><path d="m9.5 6 6 6-6 6"/></svg></button>${p.key ? '<button data-lesson aria-label="Open the lesson">Open<span> the lesson</span></button>' : '<button data-again>Try it again</button>'}`; };
  const step = (d) => { const z = setOf(ink.page); if (!z) return; const l = inSet(z.id), n = l[l.indexOf(ink.page) + d]; if (n) open(n, true); };
  $('#steps').onclick = (e) => { const b = e.target.closest('button'); if (!b) return; if (b.dataset.step) step(+b.dataset.step); else if ('whole' in b.dataset) toSet(ink.page.set); else if ('lesson' in b.dataset) toLesson(ink.page); else { const p = ink.page; open(add({ sid: p.sid, tid: p.tid, q: p.q })); toast(`A clean copy, kept with your ${tname(p)} pages.`); } };
  const open = (p, still) => {
    endReplay(); closePop(); $('#lens').hidden = true; if (body.dataset.at !== 'write') { body.dataset.at = 'write'; sky.run(false); books.hide(); } if (!ink.page || !ink.leaves.some((l) => l.page === p)) { spare.forEach((x) => { if (x !== p && blank(x)) pages.delete(x.id); }); spare.clear(); if (blank(p) && docOf(p) === p.id) p.made = Date.now(); }
    ink.run(line(p)); ink.open(p); dress(false); ink.refresh(); buttons(); pref.set('last', p.id); if (!still && !blank(p)) save(p);
  };
  const setQuestion = (q) => { // the writing underneath moves with the question's height
    const p = ink.page, was = p.qh, e = ink.leaf.q; e.className = 'q qq'; e.innerHTML = Q.blocks(q); const h = e.offsetHeight;
    ink.commit({ q, qh: h, s: h === was ? p.s : ink.shift(was, h - was) }); dress(false); ink.refresh();
  };
  const peek = (y) => { const p = ink.page; $('#peek').hidden = !(p && p.q && y > p.qh * 0.8); if ($('#peek').hidden) $('#lens').hidden = true; };
  $('#peek').onclick = () => { const l = $('#lens'); l.hidden = !l.hidden; if (!l.hidden) l.innerHTML = `<div class="qq" style="padding:22px 26px 12px">${Q.blocks(ink.page.q)}</div>`; $('#peek').textContent = l.hidden ? 'Show question' : 'Hide question'; };

  /* ---------- getting a question in ---------- */
  const looksMarked = (t) => Q.score(t) && !/\(\s*\d+\s*marks?\s*\)[\s\S]*\(\s*\d+\s*marks?\s*\)/i.test(t);
  const setMark = (t) => { const s = Q.score(t); ink.commit({ mark: { t, got: s ? s.got : null, of: s ? s.of : null, at: Date.now() } }); dress(false); report(); if (s && s.got === s.of) flash(s); toast(s ? (s.got === s.of ? 'Full marks.' : `Marked ${s.got}/${s.of}. Tap the score to read it.`) : 'Marking added. Tap it on the page to read it.', [['It\u2019s a new question', () => { ink.undo(); fresh([{ k: 't', v: t }]); }]]); };
  const flash = (s) => { const f = $('#flash'); $('b', f).textContent = `${s.got}/${s.of}`; f.hidden = true; void f.offsetWidth; f.hidden = false; setTimeout(() => { f.hidden = true; }, 1750); };
  const refile = (p, id) => [...pages.values()].filter((x) => x === p || !p.set && !x.set && docOf(x) === docOf(p)).forEach((x) => { x.tid = id; x.sid = Q.topic(id).sid; if (!blank(x)) save(x); }); // every page of it goes with it
  const file = (p, src) => { const id = Q.guess(src); if (!id || p.tid) return null; refile(p, id); return id; }; // the topic you picked always wins (Leith, 25 Dec 2026). Only a page with none is filed by its question
  const apart = (p, id) => { delete p.doc; p.tid = id; p.sid = Q.topic(id).sid; save(p); open(p, true); toast(`Moved to ${tname(p)}.`); }; // this page only, to another topic
  const other = (p) => { const id = p.tid && Q.guess(text(p)); return id && id !== p.tid ? [[`Move to ${Q.topic(id).name}`, () => (mates(p).some((x) => x !== p) ? apart(p, id) : (refile(p, id), label(), toast(`Moved to ${tname(p)}.`)))]] : []; }; // it looks like something else, so it offers
  const ask = (p) => { const l = Q.ranked(text(p)).filter((r) => r.s > 0.2).slice(0, 2).map((r) => Q.topic(r.id)); toast('Which topic is this?', [...l.map((t) => [t.name, () => { refile(p, t.id); label(); }]), [l.length ? 'Another' : 'Choose', () => topicPop()]], 12000); }; // too close to call, so you pick
  const said = (p, found, more = []) => { if (!p.tid && !more.length) { ask(p); return; } const n = p.tid ? byTopic(p.tid).filter((x) => x.set || docOf(x) !== docOf(p)).length : 0; toast(p.tid ? `${found ? 'Filed under' : 'Kept with'} ${tname(p)}${n ? `, with ${plural(n, 'other page')}` : ''}.` : 'Which topic is this?', [...more, ...(n ? [['See them', () => hubPop()]] : []), ...(other(p).length ? other(p) : [[p.tid ? 'Change' : 'Choose', () => topicPop()]])]); };
  const fresh = (q) => { // a second question goes on the next page of what you are writing. From the books it goes under the topic that is open, or the one it looks like
    const from = ink.page, sky = body.dataset.at === 'sky', at = sky && books.open && books.at.v === 'topic' ? books.at.id : null, on = q && !sky && from && !from.set ? { doc: docOf(from), made: Math.max(Date.now(), ...ink.leaves.filter((l) => !blank(l.page)).map((l) => l.page.made + 1)) } : {};
    const p = add({ sid: at ? Q.topic(at).sid : from ? from.sid : 'maths', tid: sky ? at : from ? from.tid : null, ...on }); const found = q && file(p, q.map((b) => (b.k === 't' ? b.v : '')).join('\n')); open(p); if (q) { setQuestion(q); p.at = Date.now(); save(p); } return [p, found]; };
  const arrive = async (block) => {
    if (/^(gpt|mark)$/.test(pop.kind)) closePop();
    const sky = body.dataset.at === 'sky', p = ink.page;
    if (!sky && block.k === 't' && p.q && p.s.length && looksMarked(block.v)) { setMark(block.v); return; }
    if (!sky && !p.q) { const found = block.k === 't' && file(p, block.v); setQuestion([block]); label(); save(p); said(p, found); return; }
    const [n, found] = fresh([block]), more = [];
    if (!sky) { const back = (f) => () => { pages.delete(n.id); dirty.add(n.id); open(p); f(); }; if (block.k === 't' && p.s.length) more.push(['It\u2019s marking', back(() => setMark(block.v))]); more.push(['Add to last page', back(() => setQuestion([...p.q, block]))]); }
    said(n, found, more);
  };
  const take = async (d) => {
    const f = [...(d.files || [])].find((x) => /^image\//.test(x.type)) || [...(d.items || [])].filter((i) => i.kind === 'file' && /^image\//.test(i.type)).map((i) => i.getAsFile())[0], t = Q.pick(d.getData('text/plain'), d.getData('text/html'));
    if (f && !(t && t.length > 40)) { await picture(f); return true; } if (t) { await arrive({ k: 't', v: t }); return true; } return false;
  };
  const picture = async (f) => { try { await arrive(await Q.picture(f)); } catch (_) { toast('That picture wouldn\u2019t open. Try a screenshot or a PNG.'); } };
  document.addEventListener('paste', (e) => { if (/^(INPUT|TEXTAREA)$/.test(e.target.tagName)) return; e.preventDefault(); take(e.clipboardData).then((ok) => { if (!ok) toast('Nothing to paste. Copy the question first.'); }); });
  ['dragover', 'dragenter'].forEach((n) => document.addEventListener(n, (e) => { e.preventDefault(); const s = $('.slot'); if (s) s.classList.add('over'); }));
  document.addEventListener('dragleave', () => { const s = $('.slot'); if (s) s.classList.remove('over'); });
  document.addEventListener('drop', (e) => { e.preventDefault(); const s = $('.slot'); if (s) s.classList.remove('over'); if (e.dataTransfer.types.includes('application/x-own')) return; take(e.dataTransfer); });
  const choose = () => { const i = document.createElement('input'); i.type = 'file'; i.accept = 'image/*'; i.onchange = () => i.files[0] && picture(i.files[0]); i.click(); };
  // the ChatGPT logo at the top of a page
  const gptPop = (at) => showPop('<h2>From ChatGPT</h2><div class="slot"><div class="box" id="box" contenteditable="true" inputmode="none" role="textbox" aria-label="Paste here" spellcheck="false"><b>Paste</b>A question, its marking or a screenshot</div><button id="pick">Picture</button><button id="typeit">Type it</button></div>', at, 'gpt');
  el.view.addEventListener('click', (e) => { const g = e.target.closest('.gpt'), k = e.target.closest('.score'); if (!g && !k) return; ink.go(e.target); if (g) { const shut = pop.kind === 'gpt'; closePop(); if (!shut) gptPop(g); } else if (ink.page.set || ink.page.mark.t || ink.page.mark.h) readMark(k); else markPop(k); });
  $('#pop').addEventListener('click', async (e) => {
    if (e.target.closest('#pick')) choose();
    else if (e.target.closest('#typeit')) { const s = $('.slot'); s.innerHTML = '<textarea id="typed" placeholder="Type the question. x^2, sqrt(x) and LaTeX all work." aria-label="Question"></textarea><button id="use">Put it on the page</button>'; $('#typed').focus(); }
    else if (e.target.closest('#use')) { const v = $('#typed').value.trim(); if (v) arrive({ k: 't', v }); }
    else if (e.target.closest('#box') && navigator.clipboard && navigator.clipboard.read) { // one tap where the browser allows it; otherwise its own Paste menu does it
      try { const items = await navigator.clipboard.read(); for (const i of items) { const im = i.types.find((t) => /^image\//.test(t)); if (im) { await picture(await i.getType(im)); return; } const g = async (t) => (i.types.includes(t) ? (await i.getType(t)).text() : ''); const t = Q.pick(await g('text/plain'), await g('text/html')); if (t) { arrive({ k: 't', v: t }); return; } } } catch (_) { /* not allowed here */ }
    }
  });
  $('#pop').addEventListener('beforeinput', (e) => { if (e.target.id === 'box' && !/paste/i.test(e.inputType)) e.preventDefault(); });

  /* ---------- getting the page out ---------- */
  let clipUrl = '', clipWait = 0;
  // every page of it in one long picture
  const copyAll = () => copy(null, stacked());
  const stacked = async () => {
    const shots = []; for (const p of mates(ink.page).filter(real)) shots.push(await whole(p)); const s = Math.min(1, Math.sqrt(15e6 / shots.reduce((n, c) => n + c.width * (c.height + 30), 0)), 14000 / shots.reduce((n, c) => n + c.height + 30, 0));
    const c = document.createElement('canvas'), x = c.getContext('2d'); c.width = Math.round(Math.max(...shots.map((o) => o.width)) * s); c.height = Math.round(shots.reduce((n, o) => n + (o.height + 30) * s, 0)); x.fillStyle = '#fff'; x.fillRect(0, 0, c.width, c.height); x.imageSmoothingQuality = 'high';
    let y = 0; shots.forEach((o, i) => { if (i) { x.fillStyle = '#c9ccd2'; x.fillRect(0, y - 15 * s, c.width, 2); } x.drawImage(o, 0, y, o.width * s, o.height * s); y += (o.height + 30) * s; }); return c;
  };
  const copy = async (area, made) => {
    const p = ink.page; if (!made && !p.q && !p.s.length) { toast('There is nothing on this page yet.'); return; }
    if (document.fonts && document.fonts.status !== 'loaded') document.fonts.ready.catch(() => {});
    const pic = made || Q.snap(p, p.q ? ink.leaf.q : null, ink.zoom, area), blob = Promise.resolve(pic).then((c) => new Promise((ok, no) => c.toBlob((b) => (b ? ok(b) : no(new Error('empty'))), 'image/png'))); blob.catch(() => {}); let ok = true;
    try { await navigator.clipboard.write([new ClipboardItem({ 'image/png': blob })]); } catch (_) { ok = false; }
    let b; try { b = await blob; } catch (_) { toast('That page is too long to copy in one go. Lasso part of it and copy that.'); return; }
    URL.revokeObjectURL(clipUrl); clipUrl = URL.createObjectURL(b); const k = $('#clip'); k.hidden = true; k.className = ok ? '' : 'big'; clearTimeout(clipWait);
    k.innerHTML = `<img alt="Your writing as a picture" draggable="true"><p>${ok ? '<b>Copied</b>Paste it into ChatGPT, or drag this across.' : '<b>One more step</b>This browser blocked the copy. Press and hold the picture, then Copy, or drag it into ChatGPT.'}</p>${ok ? '' : `<div class="acts"><a class="ghost" id="keep" download="arete-page.png">Save picture</a><button class="ghost" id="shut">Close</button></div>`}`;
    const im = $('img', k); im.src = clipUrl; im.ondragstart = (e) => { try { e.dataTransfer.setData('application/x-own', '1'); } catch (_) { /* fine */ } }; void k.offsetWidth; k.hidden = false;
    if (ok) { k.onclick = () => { k.hidden = true; }; clipWait = setTimeout(() => { k.hidden = true; }, 7000); } else { k.onclick = null; $('#shut').onclick = () => { k.hidden = true; }; $('#keep').href = clipUrl; }
  };
  $('#copy').onclick = () => { const s = ink.selection; if (s) copyBit(); else copy(); };
  const copyBit = () => { const b = Ink.all(ink.selection); copy([Math.max(0, b[0] - 20), Math.max(0, b[1] - 20), Math.min(720, b[2] + 20), b[3] + 20]); };

  /* ---------- little menus ---------- */
  const pop = $('#pop');
  const closePop = () => { pop.hidden = true; pop.kind = ''; pop.className = ''; };
  const showPop = (html, at, kind) => {
    if (kind !== 'sel') pop.className = '';
    pop.innerHTML = html; pop.kind = kind; pop.hidden = false; const r = at.getBoundingClientRect ? at.getBoundingClientRect() : at, w = pop.offsetWidth, h = pop.offsetHeight, x = kind === 'left' ? r.left : (r.left + r.right) / 2 - w / 2;
    pop.style.left = Math.max(10, Math.min(innerWidth - w - 10, x)) + 'px'; let y = r.bottom + 10; if (kind === 'sel') y = r.top - h - 12 > 130 ? r.top - h - 12 : Math.min(innerHeight - h - 16, r.bottom + 14); pop.style.top = Math.max(10, Math.min(innerHeight - h - 10, y)) + 'px';
  };
  document.addEventListener('pointerdown', (e) => { if (!pop.hidden && pop.kind !== 'sel' && !pop.contains(e.target) && !e.target.closest('[data-tool],#paper,#topic,#marks,.score,.gpt,#safe')) closePop(); if (!$('#lens').hidden && !e.target.closest('#lens,#peek')) { $('#lens').hidden = true; $('#peek').textContent = 'Show question'; } }, true);
  const PENS = ['ink', 'black', 'grey', 'blue', 'teal', 'green', 'orange', 'red', 'pink', 'purple', 'brown'], HLS = ['sun', 'peach', 'rose', 'lilac', 'sky', 'mint'], mixed = pref.get('mixed', []); // mixed: the last few colours you made yourself
  const dot = (c, on, act = `data-c="${c}"`) => `<button class="dot" ${act} aria-label="${c === 'ink' ? 'navy' : c}" aria-pressed="${c === on}"><i style="--c:${colour(c)}"></i></button>`;
  const dots = (list, on) => `<div class="inks">${[...list, ...mixed].map((c) => dot(c, on)).join('')}<label class="dot mix" title="Mix your own"><i></i><input type="color" id="mix" aria-label="Mix your own colour" value="${/^#/.test(on) ? on : Ink.colour(on)}"></label></div>`;
  const sizes = (list, on, k = 1) => `<div class="row">${list.map(([n, w]) => `<button class="sz" data-w="${w}" aria-label="${n}" aria-pressed="${w === on}"><i style="--h:${Math.max(2, w * k)}px"></i></button>`).join('')}</div>`;
  const toolPop = (name, at) => {
    if (name === 'lasso') return;
    if (name === 'rub') { showPop(`<h2>Eraser</h2><div class="row"><button data-whole="1" aria-pressed="${tool.rub.whole}">Whole strokes</button><button data-whole="" aria-pressed="${!tool.rub.whole}">Only what I rub</button></div>`, at, 'tool'); $$('[data-whole]', pop).forEach((b) => { b.onclick = () => { tool.rub.whole = !!b.dataset.whole; tool.rub.r = b.dataset.whole ? 11 : 9; pref.set('rub', tool.rub); closePop(); }; }); return; }
    if (name === 'tape') { showPop(`<h2>Tape</h2><div class="inks">${HLS.map((c) => dot(c, tool.tape.c)).join('')}</div><p class="none" style="padding:12px 0 0;font-size:14.500px;color:var(--lo)">Drag a strip over your working to hide it. Tap it to look, tap again to cover it. It is left off when you copy the page.</p>`, at, 'tool'); $$('[data-c]', pop).forEach((b) => { b.onclick = () => { tool.tape.c = b.dataset.c; pref.set('tape', tool.tape); buttons(); closePop(); }; }); return; }
    const t = name === 'hl' ? tool.hl : tool.pen;
    showPop(`<h2>${name === 'hl' ? 'Highlighter' : 'Pen'}</h2>${dots(name === 'hl' ? HLS : PENS, t.c)}${name === 'hl' ? sizes([['Thin', 11], ['Medium', 18], ['Thick', 27]], t.w, 0.7) : sizes([['Fine', 1.8], ['Medium', 2.6], ['Bold', 4]], t.w, 1.3)}<p class="none" style="padding:12px 0 0;font-size:14.500px;color:var(--lo)">Hold still at the end of a line, circle, box, triangle or pair of axes and it straightens.</p>`, at, 'tool');
    $$('[data-c]', pop).forEach((b) => { b.onclick = () => { t.c = b.dataset.c; keep(); }; }); $('#mix').oninput = (e) => { t.c = e.target.value; pref.set(name, t); buttons(); }; $('#mix').onchange = (e) => { const c = t.c = e.target.value; if (!mixed.includes(c)) { mixed.push(c); if (mixed.length > 6) mixed.shift(); pref.set('mixed', mixed); } keep(); }; $$('[data-w]', pop).forEach((b) => { b.onclick = () => { t.w = +b.dataset.w; keep(); }; });
    const keep = () => { pref.set(name, t); buttons(); toolPop(name, at); };
  };
  const setTool = (n) => { closePop(); ink.setTool(n); buttons(); };
  $$('[data-tool]').forEach((b) => { b.onclick = () => { const n = b.dataset.tool, was = tool.name === n, shut = !pop.hidden; endReplay(); setTool(n); if (was && !shut) toolPop(n, b); }; });
  $('#undo').onclick = () => { ink.undo(); buttons(); }; $('#redo').onclick = () => { ink.redo(); buttons(); };
  const selMenu = (box) => {
    if (pop.kind !== 'sel') { closePop(); pop.className = 'bubble'; }
    showPop(`<button data-s="copy"><b>Copy this bit</b></button>${['ink', 'blue', 'green', 'orange', 'red', 'purple'].map((c) => dot(c, null, `data-s="${c}"`)).join('')}<button data-s="two">Duplicate</button><button data-s="del">Delete</button>`, box, 'sel');
    $$('[data-s]', pop).forEach((b) => { b.onclick = () => { const s = b.dataset.s; if (s === 'copy') copyBit(); else if (s === 'two') ink.copy(); else if (s === 'del') ink.remove(); else ink.recolor(s); buttons(); }; });
  };
  // exam paper: 'exam' is the page's own subject, so a page that moves to another subject changes with it
  const PAPERS = [['lined', 'Lined', 'repeating-linear-gradient(#0000 0 7px,#9aa4b4 7px 8px)'], ['squared', 'Squared', 'repeating-linear-gradient(#0000 0 6px,#b4bcc9 6px 7px),repeating-linear-gradient(90deg,#0000 0 6px,#b4bcc9 6px 7px)'], ['dots', 'Dotted', 'radial-gradient(circle at 4px 4px,#8b95a5 1px,#0000 1.4px) 0 0/8px 8px'], ['plain', 'Plain', 'none']];
  const lines = (c) => `repeating-linear-gradient(#0000 0 7px,${c} 7px 8px)`, EXAMS = [
    ['maths', 'Maths', 'Edexcel', `linear-gradient(90deg,#c4c4c4 8%,#0000 8%),linear-gradient(-90deg,#c4c4c4 8%,#0000 8%),${lines('#777')}`],
    ['cs', 'Comp Sci', 'Eduqas', `linear-gradient(90deg,#0000 17%,#555 17% calc(17% + 1px),#0000 0),${lines('#9aa')}`],
    ['econ', 'Economics', 'AQA', `linear-gradient(#333,#333) 5px 6px/1px 100% no-repeat,linear-gradient(#333,#333) calc(100% - 13px) 6px/1px 100% no-repeat,linear-gradient(#333,#333) 5px 6px/calc(100% - 18px) 1px no-repeat,${lines('#777')} 10px 16px/calc(100% - 28px) 100% no-repeat`]];
  const sw = (id, name, on, note = '') => `<button class="item" id="${id}" role="switch" aria-checked="${on}"><span>${name}${note ? `<br><small>${note}</small>` : ''}</span><i class="sw"></i></button>`;
  // the colour of the paper: [dark, tint, name, colour]. The same colours are in notebook.css
  const SHADES = [[false, '', 'White', '#ffffff'], [false, 'cream', 'Cream', '#fbf3df'], [false, 'rose', 'Rose', '#fceaea'], [false, 'mint', 'Mint', '#e6f5ea'], [false, 'sky', 'Sky', '#e5f0fc'], [false, 'lilac', 'Lilac', '#efe9fb'], [true, '', 'Black', '#121417'], [true, 'navy', 'Navy', '#101c38'], [true, 'board', 'Chalkboard', '#142c22'], [true, 'plum', 'Plum', '#28182f']];
  // one paper for every page, in every book: the ones already written on and the ones to come
  const restyle = (o) => {
    const of = (p) => ({ paper: p.paper, night: !!p.night, tint: p.tint || undefined }), was = [...pages.values()].map((p) => [p, of(p)]), before = { paper: pref.get('paper', 'lined'), night: pref.get('night', false), tint: pref.get('tint', ''), look: pref.get('look', false) };
    const wear = (list, pr) => { Object.entries(pr).forEach(([k, v]) => pref.set(k, v || (k === 'tint' ? '' : v))); const ids = list.filter(([p, l]) => { const n = of(p); return pages.get(p.id) === p && (n.paper !== l.paper || n.night !== l.night || n.tint !== l.tint); }).map(([p, l]) => { Object.assign(p, l); if (!blank(p) || p.set) dirty.add(p.id); return p.id; }); shots.clear(); flush(); ink.stale(ids); dress(false); ink.refresh(); };
    wear(was.map(([p, l]) => [p, { ...l, ...o }]), { ...of(ink.page), ...o, look: true });
    const many = was.filter(([p]) => real(p)).length; if (many > 1) toast('paper' in o ? (o.paper === 'exam' ? 'Every page now has its own subject\u2019s exam paper.' : 'Changed on every page.') : `Every page is ${SHADES.find((v) => v[0] === o.night && v[1] === (o.tint || ''))[2].toLowerCase()} now.`, [['Undo', () => wear(was, before)]]);
  };
  const paperPop = () => {
    const p = ink.page, many = p.set ? 1 : mates(p).filter(real).length; showPop(`<h2>Paper</h2><div class="papers">${PAPERS.map(([k, n, b]) => `<button data-p="${k}" aria-pressed="${p.paper === k}"><i style="background:${b === 'none' ? '#fff' : b + ',#fff'}"></i>${n}</button>`).join('')}</div><h3>Exam paper</h3><div class="papers three">${EXAMS.map(([k, n, by, b]) => `<button data-p="${k === p.sid ? 'exam' : BOARD[k]}" aria-pressed="${ruled(p) === BOARD[k]}"><i style="background:${b},#fff"></i>${n}<small>${by}</small></button>`).join('')}</div><h3>Colour</h3><div class="inks">${SHADES.map(([n, t, name, c], i) => `<button class="dot" data-shade="${i}" aria-label="${name} paper" title="${name}" aria-pressed="${n === !!p.night && t === (p.tint || '')}"><i style="--c:${c}"></i></button>`).join('')}</div><p class="none tip">Copied pages stay black on white.</p><hr>${sw('fingsw', 'Write with a finger', tool.finger)}${p.s.length > 2 ? '<button class="item" id="rep">Replay my working</button>' : ''}${p.q && !p.set ? '<button class="item" id="noq">Take the question off</button>' : ''}${p.set ? '' : '<button class="item" id="bin">Delete this page</button>'}${many > 1 ? `<button class="item" id="copyall">Copy all ${many} pages</button><button class="item" id="binall">Delete all ${many} pages</button>` : ''}`, $('#paper'), 'paper');
    $$('[data-p]', pop).forEach((b) => { b.onclick = () => { restyle({ paper: b.dataset.p }); paperPop(); }; });
    $$('[data-shade]', pop).forEach((b) => { b.onclick = () => { const [night, tint] = SHADES[b.dataset.shade]; restyle({ night, tint: tint || undefined }); buttons(); paperPop(); }; }); $('#fingsw').onclick = () => { setFinger(!tool.finger); paperPop(); };
    if ($('#rep')) $('#rep').onclick = () => { closePop(); replay(); }; if ($('#noq')) $('#noq').onclick = () => { closePop(); const was = p.qh, e = ink.leaf.q; e.className = 'q clean'; e.innerHTML = ''; const h = e.offsetHeight; ink.commit({ q: null, qh: h, s: ink.shift(was, h - was) }); dress(false); ink.refresh(); };
    if ($('#copyall')) $('#copyall').onclick = () => { closePop(); copyAll(); };
    if ($('#binall')) $('#binall').onclick = () => { closePop(); const l = mates(p); l.forEach((x) => { pages.delete(x.id); dirty.add(x.id); }); flush(); open(add({ sid: p.sid, tid: p.tid })); toast(`${plural(l.length, 'page')} deleted.`, [['Undo', () => { l.forEach((x) => { pages.set(x.id, x); dirty.add(x.id); }); open(p); }]]); };
    if ($('#bin')) $('#bin').onclick = () => { closePop(); const l = ink.leaves.map((x) => x.page), i = l.indexOf(p), next = l[i + 1] && !blank(l[i + 1]) ? l[i + 1] : l[i - 1] || l[i + 1]; pages.delete(p.id); dirty.add(p.id); flush(); if (next) open(next, true); else open(add({ sid: p.sid, tid: p.tid })); toast('Page deleted.', [['Undo', () => { pages.set(p.id, p); open(p); }]]); };
  };
  $('#paper').onclick = () => { const shut = pop.kind === 'paper'; closePop(); if (!shut) paperPop(); };
  $('#new').onclick = () => { fresh(null); toast('Something new, kept on its own. To add a page, just scroll down.'); };
  $('#zoom').onclick = () => ink.resetZoom();
  // clear the HUD: only the paper is left, with one small button to bring the rest back. Nothing is closed or rubbed out
  const clear = (on) => { if (on === body.classList.contains('cleared')) return; if (on) { endReplay(); ink.deselect(); closePop(); $('#lens').hidden = $('#clip').hidden = true; WINS.pause(); } body.classList.toggle('cleared', on); $('#back').hidden = !on; };
  $('#clear').onclick = () => { clear(true); $('#back').focus({ preventScroll: true }); }; $('#back').onclick = () => { clear(false); $('#clear').focus({ preventScroll: true }); };
  const readMark = (at) => { const m = ink.page.mark; showPop(`<h2>${m.say || (m.got === null ? 'Marking' : `${m.got} out of ${m.of}`)}</h2><div class="reply">${m.h || Q.html(m.t)}</div>${ink.page.set ? '' : '<hr><button class="item" id="remark">Change the marks</button><button class="item" id="unmark">Remove the marking</button>'}`, at, 'mark'); if ($('#unmark')) { $('#unmark').onclick = unmark; $('#remark').onclick = () => markPop(at); } };
  const unmark = () => { closePop(); ink.commit({ mark: null }); dress(false); report(); };
  // the marks you got, put in by hand
  const markPop = (at) => {
    const p = ink.page, m = p.mark || {}, of = m.of || Q.marks(text(p)) || '', box = (id, name, v) => `<div class="mk"><small>${name}</small><div><button data-for="${id}" data-d="-1" aria-label="${name}, one less">\u2212</button><input id="${id}" inputmode="numeric" maxlength="3" autocomplete="off" aria-label="${name}" value="${v}"><button data-for="${id}" data-d="1" aria-label="${name}, one more">+</button></div></div>`;
    showPop(`<h2>Your marks for this page</h2><div class="mks">${box('mgot', 'You got', m.got == null ? '' : m.got)}${box('mof', 'Out of', of)}</div><p class="none" id="msay">They show on the page, in the book and in the topic\u2019s History.</p><button class="go" id="msave">Save</button>${p.mark ? '<button class="item" id="unmark">Remove the marks</button>' : ''}`, at, 'mark'); pop.classList.add('marks');
    const val = (id) => { const v = $('#' + id).value.trim(); return /^\d{1,3}$/.test(v) ? +v : null; };
    pop.querySelectorAll('[data-for]').forEach((b) => { b.onclick = () => { const i = $('#' + b.dataset.for), v = val(b.dataset.for); i.value = Math.max(b.dataset.for === 'mof' ? 1 : 0, Math.min(300, v == null ? (b.dataset.for === 'mof' ? 1 : 0) : v + +b.dataset.d)); }; });
    const put = () => {
      const got = val('mgot'), out = val('mof'), say = $('#msay'); if (got == null || !out) { say.textContent = 'Put in both numbers first.'; say.classList.add('bad'); return; } if (got > out) { say.textContent = 'You can\u2019t get more than it\u2019s out of.'; say.classList.add('bad'); return; }
      closePop(); ink.commit({ mark: { ...(p.mark || { t: '' }), got, of: out, at: Date.now() } }); dress(false); report(); if (got === out) flash({ got, of: out });
      if (p.tid) toast(`${got}/${out} saved in ${tname(p)}.`); else ask(p);
    };
    $('#msave').onclick = put; pop.querySelectorAll('input').forEach((i) => { i.onfocus = () => i.select(); i.onkeydown = (e) => { if (e.key === 'Enter') { e.preventDefault(); put(); } }; }); if ($('#unmark')) $('#unmark').onclick = unmark;
  };
  $('#marks').onclick = (e) => { const shut = pop.kind === 'mark' && !pop.hidden; closePop(); if (!shut) markPop(e.currentTarget); };
  const topicPop = () => {
    const p = ink.page, guess = Q.topic((Q.ranked(text(p))[0] || {}).id);
    showPop('<input class="field" id="tfind" type="search" placeholder="Find a topic" autocomplete="off" aria-label="Find a topic"><div id="tlist"></div>', $('#topic'), 'left'); const box = $('#tfind');
    const row = (t) => `<button class="item" data-t="${t.id}"><span>${esc(t.name)}</span>${t.id === p.tid ? '<small>Now</small>' : `<small>${esc(t.sname)}</small>`}</button>`;
    const show = () => { const q = box.value.trim().toLowerCase(), list = Q.topics.filter((t) => (q ? (t.name + ' ' + t.sname + ' ' + t.group + ' ' + t.code).toLowerCase().includes(q) : t.sid === p.sid)); let g = ''; $('#tlist').innerHTML = (!q && guess && guess.id !== p.tid ? '<div class="grp">Looks like</div>' + row(guess) : '') + (list.map((t) => { const h = t.sname + t.group !== g ? `<div class="grp">${esc(t.group)}</div>` : ''; g = t.sname + t.group; return h + row(t); }).join('') || '<p class="none">No topic called that.</p>'); };
    box.oninput = show; show(); if (matchMedia('(hover:hover)').matches) box.focus();
    $('#tlist').onclick = (e) => { const b = e.target.closest('[data-t]'); if (!b) return; refile(p, b.dataset.t); label(); closePop(); said(p, true); };
  };
  $('#topic').onclick = () => { const shut = pop.kind === 'left'; closePop(); if (!shut) hubPop(); };
  let toastWait = 0;
  const toast = (msg, acts = [], ms = 6500) => { const t = $('#toast'); t.innerHTML = '<span></span>'; $('span', t).textContent = msg; acts.forEach(([n, f]) => { const b = document.createElement('button'); b.textContent = n; b.onclick = () => { t.hidden = true; f(); }; t.append(b); }); t.hidden = false; clearTimeout(toastWait); toastWait = setTimeout(() => { t.hidden = true; }, acts.length || ms !== 6500 ? ms : 3200); };

  el.view.addEventListener('pointerdown', (e) => { if (e.pointerType !== 'touch' && !e.target.closest('[data-free]')) $('#toast').hidden = true; }); // writing clears it

  /* ---------- replay: watch the working back, long pauses squeezed and marked ---------- */
  let rp = null;
  const replay = () => {
    const s = ink.page.s; let v = 0, end = null; const plan = [], stops = [];
    s.forEach((k) => { const gap = end === null ? 0 : Math.max(0, k.t - end); if (gap > 45000) stops.push({ v, gap }); v += Math.min(end === null ? 0 : gap > 45000 ? 900 : 260, gap / 2.2); plan.push([v, v += Math.min(1400, Math.max(40, k.d / 2.2))]); end = Math.max(end || 0, k.t + k.d); });
    rp = { plan, stops, len: v, at: 0, on: false, last: 0, raf: 0 }; ink.deselect(); $('#replay').hidden = false; $('#steps').hidden = true; $('#stops').innerHTML = stops.map((g) => `<b style="left:calc(8px + (100% - 16px)*${g.v / v})"></b>`).join('');
    const big = [...stops].sort((a, b) => b.gap - a.gap)[0]; $('#gap').textContent = big ? `Longest pause ${mins(big.gap)}` : 'No long pauses'; el.view.scrollTop = ink.leaf.top; run(true);
  };
  const mins = (ms) => { const m = Math.floor(ms / 60000), s = Math.round(ms % 60000 / 1000); return m ? `${m} min ${s} s` : `${s} s`; };
  const showAt = () => { const i = rp.plan.findIndex((p) => p[1] > rp.at), n = i < 0 ? rp.plan.length : i, p = rp.plan[n], part = p && rp.at > p[0] ? (rp.at - p[0]) / (p[1] - p[0]) : 0; ink.replay(n, part); $('#seek').value = rp.at / rp.len * 1000; const s = ink.page.s[Math.min(n, rp.plan.length - 1)], top = ink.leaf.top, y = top + s.b[3] * ink.zoom, low = el.view.scrollTop + el.view.clientHeight - 130; if (y > low) el.view.scrollTop += y - low; if (top + s.b[1] * ink.zoom < el.view.scrollTop) el.view.scrollTop = top + s.b[1] * ink.zoom - 60; const g = rp.stops.find((q) => rp.at >= q.v - 30 && rp.at <= q.v + 930); if (g) $('#gap').textContent = `Paused ${mins(g.gap)} here`; };
  const run = (on) => { rp.on = on; $('#play').innerHTML = icon(on ? 'i-stop' : 'i-play'); $('#play').setAttribute('aria-label', on ? 'Pause' : 'Play'); cancelAnimationFrame(rp.raf); if (!on) return; if (rp.at >= rp.len) rp.at = 0; rp.last = performance.now(); const step = (t) => { if (!rp || !rp.on) return; rp.at = Math.min(rp.len, rp.at + t - rp.last); rp.last = t; showAt(); if (rp.at >= rp.len) run(false); else rp.raf = requestAnimationFrame(step); }; rp.raf = requestAnimationFrame(step); };
  const endReplay = () => { if (!rp) return; cancelAnimationFrame(rp.raf); rp = null; $('#replay').hidden = true; ink.replay(null); steps(); };
  $('#play').onclick = () => run(!rp.on); $('#endplay').onclick = endReplay; $('#seek').oninput = (e) => { run(false); rp.at = e.target.value / 1000 * rp.len; showAt(); };

  /* ---------- pictures of pages ---------- */
  const bench = $('#bench'), shots = new Map();
  const when = (t) => { const a = new Date(), b = new Date(t), d = Math.round((new Date(a.getFullYear(), a.getMonth(), a.getDate()) - new Date(b.getFullYear(), b.getMonth(), b.getDate())) / 864e5); return d <= 0 ? 'Today, ' + b.toLocaleTimeString('en-GB', { hour: '2-digit', minute: '2-digit' }) : d === 1 ? 'Yesterday' : d < 7 ? b.toLocaleDateString('en-GB', { weekday: 'long' }) : b.toLocaleDateString('en-GB', { day: 'numeric', month: 'short' }); };
  const first = (p) => text(p).replace(/^\s*In this question you must show all stages of your working\.?\s*/i, '').replace(/^\s*Solutions (?:relying|based)[^.]*\.\s*/i, '').replace(/\\displaystyle/g, '').replace(/\\int(?:_(\{[^}]*\}|\w)\^(\{[^}]*\}|\w))?/g, '\u222b').replace(/\s*\**[[(]\s*\d{1,2}\s*(?:marks?)?\s*[\])]\**/gi, ' ').replace(/\\(?:d?frac)\{([^{}]*)\}\{([^{}]*)\}/g, '$1/$2').replace(/\\[()[\]]|\*\*|\$|\\(?:q?quad|,|dfrac|left|right)/g, ' ').replace(/\\([a-z]+)/gi, '$1').replace(/[{}]/g, '').replace(/\^2/g, '\u00b2').replace(/\^3/g, '\u00b3').replace(/\s+/g, ' ').trim() || (p.q ? 'Screenshot' : 'Just working');
  const state = (p) => (p.mark ? (p.mark.of ? '' : p.mark.say || 'Marked') : p.s.length ? 'Not marked yet' : 'Not started');
  const tail = (p) => `${when(p.at)}${state(p) ? ' · ' + state(p) : ''}${p.sample ? ' · Sample' : ''}`;
  // loose pages, newest first, gathered into the things they belong to. last: the page you were on. head: its first page
  const docs = (l) => { const had = new Set(); return l.filter((p) => !p.set && !had.has(docOf(p)) && had.add(docOf(p))).map((last) => {
    const all = mates(last).filter(real), head = all[0] || last, k = all.length, m = all.filter((p) => p.mark && p.mark.of), sum = (f) => m.reduce((n, p) => n + p.mark[f], 0);
    return { last, head, k, at: last.at, name: first(all.find((p) => p.q) || head), mark: m.length ? { got: sum('got'), of: sum('of') } : null, tail: k > 1 ? `${when(last.at)} · ${plural(k, 'page')}${last.sample ? ' · Sample' : ''}` : tail(last), begun: all.some((p) => p.s.length), marked: all.some((p) => p.mark) };
  }); };
  const leaf = (p, own, now) => { const d = p.set ? { mark: p.mark, name: first(p) } : docs([p])[0], m = d.mark; return `<button class="leaf" data-id="${esc(p.id)}"${d.head ? ` data-pic="${esc(d.head.id)}"` : ''}${now ? ' aria-current="true"' : ''}><canvas width="208" height="156"></canvas><span><b>${esc(own ? d.name.slice(0, 60) : tname(p))}</b><small>${now ? 'Open now' : p.key ? 'Lesson, ' + esc(p.lab) : p.set ? `${KIND[setOf(p).kind]}, question ${p.n}` : d.tail}</small>${m && m.of ? `<em>${m.got}/${m.of}</em>` : ''}</span></button>`; };
  const on = (z) => (z.kind === 'lesson' ? when(z.at).replace(/, .*/, '') : when(z.at)); // a lesson has a day, not a time
  const papers = (l) => l.map((z) => `<button class="leaf" data-set="${esc(z.id)}"><span class="stack" data-id="${esc((inSet(z.id)[0] || {}).id || '')}"><canvas width="208" height="156"></canvas></span><span><b>${esc(z.name)}</b><small>${KIND[z.kind]} · ${on(z)}</small>${z.of ? `<em>${z.got}/${z.of}</em>` : ''}</span></button>`).join('');
  // a page as a card. The questions a paper has on one topic share a card, drawn as a stack
  const cards = (l, short) => l.map(({ page: p, set: z, k = 1, go, doc: d }, i) => { const m = d ? d.mark : z && k > 1 ? null : p.mark; return `<button class="card${k > 1 ? ' many' : ''}" data-id="${esc(p.id)}"${d ? ` data-pic="${esc(d.head.id)}"` : ''} style="--i:${Math.min(i, 9)}"><span class="pic"><canvas width="420" height="520"></canvas>${go ? `<i>${go}</i>` : ''}${m && m.of ? `<em>${m.got}/${m.of}</em>` : ''}</span>${short ? `<small>${p.lab ? esc(p.lab) : 'Question ' + p.n}</small>` : z ? `<b>${esc(z.name === tname(p) ? KIND[z.kind] : z.name)}</b><small>${p.key ? (k > 1 ? plural(k, 'page') : esc(p.lab)) : k > 1 ? plural(k, 'question') : 'Question ' + p.n} · ${on(z)}</small>` : `<b>${esc(d.name.slice(0, 74))}</b><small>${d.tail}</small>`}</button>`; }).join('');
  const onTopic = (id) => { const l = docs(loose(id)), next = l.find((d) => !d.marked && d.begun) || l.find((d) => !d.marked); return [...l.map((d) => ({ page: d.last, doc: d, k: d.k, at: d.at, go: d === next ? (d.begun ? 'Carry on' : 'Start this') : '' })), ...latest().filter((z) => z.tids.includes(id)).map((z) => { const q = inSet(z.id).filter((p) => p.tid === id); return { page: q[0], set: z, k: q.length, at: z.at }; }).filter((o) => o.page)].sort((a, b) => b.at - a.at); };
  const onBench = async (p, area, width) => { // one at a time, as they share the bench
    const was = onBench.last; let free; onBench.last = new Promise((ok) => { free = ok; }); await was;
    try {
      const put = () => { bench.className = p.q ? (p.set ? 'qq sat' : 'qq') : ''; bench.innerHTML = p.q ? Q.blocks(p.q) : ''; }; put(); const im = $$('img', bench); if (im.length) { await Promise.all(im.map((i) => i.decode().catch(() => {}))); put(); await Promise.all($$('img', bench).map((i) => i.decode().catch(() => {}))); }
      const qh = p.q ? bench.offsetHeight : 0, s = p.shift ? p.s.map((k) => Ink.make({ ...k, p: k.p.map((v, i) => (i % 3 === 1 ? v + qh : v)) })) : p.s, c = Q.snap({ ...p, s, qh: p.q ? qh : p.qh }, bench, 1, area, width); return { c, qh };
    } finally { free(); }
  };
  const whole = async (p) => (await onBench(p)).c;
  // the page as it looks, ruled lines and all, drawn once for each change
  const shot = async (p) => {
    const hit = shots.get(p.id), key = p.at + ruled(p) + (p.tint || '') + p.s.length + (p.mark ? 1 : 0); if (hit && hit.key === key) return hit.c;
    const { c, qh } = await onBench(p, [0, 0, 720, 960], 480), x = c.getContext('2d'), k = c.width / 720;
    x.setTransform(k, 0, 0, k, 0, 0); x.globalCompositeOperation = 'multiply'; if (p.tint && !p.night) { x.fillStyle = SHADES.find((v) => v[1] === p.tint)[3]; x.fillRect(0, 0, 720, 960); } x.fillStyle = '#ccd3dd';
    const top = p.qh || qh || 130, how = ruled(p), step = how === 'squared' ? 30 : 36, [from, to] = { edexcel: [44, 676], aqa: [66, 658], eduqas: [92, 720] }[how] || [0, 720], bar = (a, b, w, h) => x.fillRect(a, b, w, h);
    if (!/dots|plain/.test(how)) for (let y = top + step; y < 960; y += step) bar(from, y - 1.5, to - from, 1.5); if (how === 'squared') for (let v = step; v < 720; v += step) bar(v - 1.5, top, 1.5, 960 - top);
    if (how === 'edexcel') { x.fillStyle = '#e2e2e2'; bar(0, 0, 30, 960); bar(690, 0, 30, 960); } x.fillStyle = '#777'; if (how === 'aqa') { bar(14, 14, 658, 1.5); bar(14, 14, 1.5, 946); bar(670.5, 14, 1.5, 946); }
    if (how === 'eduqas') { bar(84, top, 1.5, 960 - top); x.strokeStyle = '#777'; x.lineWidth = 1.5; for (let y = top + 7; y < 960; y += 108) { x.strokeRect(14, y, 28, 28); x.strokeRect(46, y, 28, 28); } }
    shots.set(p.id, { key, c }); return c;
  };
  const develop = async (root) => { for (const b of $$('[data-id]', root).filter((x) => $('canvas', x)).slice(0, 30)) { const p = pages.get(b.dataset.pic || b.dataset.id), c = $('canvas', b); if (!p || !c) continue; const im = await shot(p), x = c.getContext('2d'); x.imageSmoothingQuality = 'high'; x.drawImage(im, 0, 0, c.width, im.height * c.width / im.width); } };

  /* ---------- inside Areté: grades come in, page counts go out, and the logo goes Home ---------- */
  const inside = window.parent !== window; let GR = {}, started = null, visit = 0; const ready = new Promise((r) => { started = r; });
  const tell = (m) => { if (inside) parent.postMessage({ space: 1, ...m }, location.origin); };
  const scored = () => ({ marks: [...pages.values()].filter((p) => !p.set && !p.sample && p.tid && p.mark && p.mark.of).map((p) => ({ id: p.id, tid: p.tid, got: p.mark.got, of: p.mark.of, at: p.mark.at || p.at, name: p.q ? first(p).slice(0, 90) : '' })), laps: [...sets.values()].filter((z) => z.kind === 'quali' && !z.sample).map((z) => ({ id: z.id, tids: z.tids, at: z.at, got: z.got, of: z.of })) }); // for a topic's History (v4/history.js)
  const report = () => tell({ is: 'pages', scored: scored(), sets: [...sets.keys()], lessons: Object.fromEntries(Object.entries(sent).filter(([id]) => sets.has(id))), by: Object.fromEntries(Q.topics.map((t) => [t.id, byTopic(t.id).length]).filter((v) => v[1])) });
  addEventListener('message', (e) => { const m = e.data; if (!inside || e.source !== parent || e.origin !== location.origin || !m || !m.arete) return; ready.then(async () => {
    if (m.grades) { GR = m.grades; }
    if (m.is === 'paper' && m.set) { addSet(m.set); flush().then((ok) => { if (ok) tell({ is: 'kept', id: m.set.id }); }); report(); if (body.dataset.at === 'sky') books.refresh(); }
    if (m.is === 'lessons') { lessons(m); report(); if (body.dataset.at === 'sky' && m.sets.length) { side(); books.refresh(); } }
    if (m.is === 'open') { const got = cloud.now(true), v = ++visit; if (m.paper && !sets.has(m.paper)) await Promise.race([got, new Promise((r) => setTimeout(r, 8000))]); if (v !== visit) return; } // it may be on its way from another device
    if (m.is === 'open' && m.paper && !sets.has(m.paper)) { goSky(); toast(`That ${/^l/.test(m.paper) ? 'lesson' : 'paper'} is not in Space. It may have been deleted.`); }
    else if (m.is === 'open') { if (m.paper && sets.has(m.paper)) toSet(m.paper); else if (m.page && pages.has(m.page)) open(pages.get(m.page), true); else if (m.page) { goSky(); toast('That page is not on this device yet.'); } else if (m.fresh && !byTopic(m.fresh).some((p) => !p.set)) open(add({ sid: Q.topic(m.fresh).sid, tid: m.fresh })); else if (m.fresh) goSky(m.fresh); else if (m.topic) goSky(m.topic); else if (body.dataset.at === 'sky') { sky.run(true); books.refresh(); where(); } else goSky(); }
    if (m.is === 'away') { visit++; report(); settle(); sky.run(false); }
  }); });

  /* ---------- the way in: the books on the sky, and the list behind Find ---------- */
  let sid = null; const list = $('#list'), narrow = () => innerWidth <= 820;
  // the list is tucked behind the Find button; the books make room for it as it slides in
  let wide = { open: false, from: 0, t: -1e9 }; const opened = () => { const t = Math.min(1, (performance.now() - wide.t) / 520), e = 1 - (1 - t) ** 3; return wide.from + ((wide.open ? 1 : 0) - wide.from) * e; };
  const seek = (on) => { if (on === wide.open) return; wide = { from: opened(), open: on, t: performance.now() }; body.classList.toggle('finding', on); $('#seek1').setAttribute('aria-expanded', on); if (on) { side(); if (matchMedia('(hover:hover)').matches) $('#find').focus({ preventScroll: true }); } else { $('#find').blur(); if ($('#find').value) { $('#find').value = ''; side(); } } const slide = (t) => { books.place(); if (t - wide.t < 560) requestAnimationFrame(slide); }; slide(performance.now()); };
  const sky = Sky($('#gas'), $('#books'), () => { const W = innerWidth, H = innerHeight, o = opened(); return narrow() ? { l: 8, t: 76, r: W - 8, b: H - 20 - (H * 0.44 - 20) * o } : { l: 24, t: 92, r: W - 24 - 390 * o, b: H - 24 }; }, { move: () => books.follow(), busy: () => !!books.open });
  $('#home4').onclick = () => sky.home();
  const enter = (id) => { const k = Q.topic(id).sid; seek(false); $('#toast').hidden = true; sid = k; books.go(k, { v: 'topic', id }); }; // its book turns to it
  const isPaper = (z) => z.kind !== 'lesson', group = (name, l, gap) => (l.length ? `<div class="grp"${gap ? ' style="padding-top:22px"' : ''}>${name}</div>${papers(l)}` : '');
  const side = () => {
    const q = $('#find').value.trim().toLowerCase(), every = [...pages.values()], some = SUBJECTS.filter((x) => !sid || x.id === sid); let h = '';
    if (q) {
      const ts = Q.topics.filter((t) => (t.name + ' ' + t.group + ' ' + t.code).toLowerCase().includes(q)), ps = newest(every.filter((p) => (text(p) + ' ' + tname(p)).toLowerCase().includes(q))), zs = latest().filter((z) => (z.name + ' ' + KIND[z.kind] + ' ' + z.tids.map((t) => tname({ tid: t })).join(' ')).toLowerCase().includes(q));
      h = (ts.length ? '<div class="grp">Topics</div>' : '') + ts.slice(0, 12).map(row).join('') + (ps.some((p) => !p.set) ? '<div class="grp">Pages</div>' : '') + docs(ps).slice(0, 12).map((d) => leaf(d.last)).join('') + group('Papers', zs.filter(isPaper).slice(0, 8)) + group('Lessons', zs.filter((z) => !isPaper(z)).slice(0, 8)) || '<p class="none">Nothing called that yet.</p>';
    } else {
      const ps = newest(every.filter((p) => !p.set && (!sid || p.sid === sid))), zs = latest().filter((z) => !sid || z.sid === sid); let g = '';
      h = `<div class="top"><div><h2>Latest pages</h2></div></div>${docs(ps).slice(0, 5).map((d) => leaf(d.last)).join('') || '<p class="none">No pages yet. Pick a topic to start one.</p>'}${group('Lessons', zs.filter((z) => !isPaper(z)).slice(0, 5), 1)}${group('Papers', zs.filter(isPaper).slice(0, 5), 1)}`;
      h += '<div class="grp" style="padding-top:22px">Every topic</div>' + some.map((s) => s.topics.map((t) => { const k = t.group !== g ? `<div class="grp">${esc(t.group)}</div>` : ''; g = t.group; return k + row(t); }).join('')).join('');
    }
    list.innerHTML = h; list.scrollTop = 0; develop(list);
  };
  const row = (t) => { const n = byTopic(t.id).length; return `<button class="item" data-t="${t.id}"><span>${esc(t.name)}</span><small>${n ? plural(n, 'page') : ''}</small></button>`; };
  const goSky = (id) => { // out of the page, to the books. With a topic, to its place in its book
    clear(false); endReplay(); $('#clip').hidden = $('#toast').hidden = true; ink.deselect(); closePop(); flush(); $('#lens').hidden = true; body.dataset.at = 'sky'; $('#find').value = '';
    sky.run(true); report(); if (!books.open || id) sid = null; side(); books.show(); if (id) enter(id); else where();
  };
  // back at the books: says the last thing you wrote is saved, and takes you back to it
  const where = async () => { const p = newest([...pages.values()].filter((x) => !blank(x) && x.s.length && !x.sample))[0]; if (!p || Date.now() - p.at > 2 * 36e5 || !await flush() || body.dataset.at !== 'sky' || books.open) return; toast(`Your writing is saved in ${p.set ? setOf(p).name : p.tid ? tname(p) : subj(p).name}.`, [['Carry on', () => open(p)]], 9000); };

  /* ---------- the three books ---------- */
  const books = Books($('#books'), {
    esc, plural, inside, develop, spots: () => sky.spots(), home: (now) => sky.home(now), badge: (z) => (z.kind === 'lesson' ? '<b class="rk pgi"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3.5 5h17v11h-17zM8 20l2-4M16 20l-2-4M7.500 9h6M7.500 12h9"/></svg></b>' : z.place ? `<b class="rk num">P${z.place}</b>` : grade(z.grade)), grade: (g) => grade(g), when: (t) => when(t).replace(/, .*/, '').replace(/^(Today|Yesterday)$/, (d) => d.toLowerCase()),
    subject: (k) => SUBJECTS.find((x) => x.id === k),
    items: (k, kind) => [...(kind && kind !== 'note' ? [] : docs(newest([...pages.values()].filter((p) => p.sid === k && !p.set))).map((d) => ({ id: d.last.id, at: d.at, name: d.name.slice(0, 70), topic: tname(d.last) + (d.k > 1 ? `, ${plural(d.k, 'page')}` : ''), sample: d.last.sample, end: d.mark ? `${d.mark.got}/${d.mark.of}` : '' }))), ...latest().filter((z) => z.sid === k && (!kind || z.kind === kind))].sort((a, b) => b.at - a.at),
    // the ones you have worked on come first, and every topic is also in its own section
    topics: (k) => { const l = SUBJECTS.find((x) => x.id === k).topics.map((t) => ({ ...t, n: byTopic(t.id).length, g: GR[t.id] && GR[t.id].g })), on = l.filter((t) => t.n || t.g).sort((a, b) => b.n - a.n).slice(0, 9), out = on.length ? [{ sec: 'Your topics' }, ...on] : []; let g = ''; l.forEach((t) => { if (t.group !== g) out.push({ sec: g = t.group }); out.push(t); }); return out; },
    topic: (id) => ({ ...Q.topic(id), g: GR[id] && GR[id].g, n: byTopic(id).length, cards: onTopic(id) }),
    set: (id) => (sets.has(id) ? { ...sets.get(id), pages: inSet(id).map((p) => ({ ...p, topic: tname(p), name: first(p).slice(0, 60) })) } : null), cards: (l, short) => cards(l, short),
    changed() { const o = books.open; sid = o || null; body.classList.toggle('inbook', !!o); $('#unbook b').textContent = o ? books.name : ''; if (wide.open) side(); }
  });
  const grade = (g) => `<b class="rk" data-g="${esc(g || '')}">${esc(g || '')}</b>`;
  const toSet = (id) => { const z = sets.get(id); if (!z) return; if (body.dataset.at !== 'sky') goSky(); seek(false); books.go(z.sid, { v: 'set', id }); };
  const toLesson = (p) => { const [part, q] = p.key.split('.'); flush(); tell({ is: 'lesson', id: setOf(p).lesson, part: +part, q: q === undefined ? -1 : +q }); };
  const binSet = (id) => { const z = sets.get(id), l = inSet(id); sets.delete(id); dirty.add(id); l.forEach((p) => { pages.delete(p.id); dirty.add(p.id); }); flush(); report(); books.back(); toast('Paper deleted.', [['Undo', () => { sets.set(id, z); dirty.add(id); l.forEach((p) => { pages.set(p.id, p); dirty.add(p.id); }); flush(); report(); toSet(id); }]]); };
  $('#unbook').onclick = () => books.back();
  $('#toSky').onclick = () => goSky(); $('#toPage').onclick = () => { if (inside) { tell({ is: 'home' }); return; } const p = pages.get(ink.page.id); open(p || newest([...pages.values()])[0] || add({}), true); };
  $('#find').oninput = side; $('#seek1').onclick = () => seek(!wide.open); $('#shut').onclick = (e) => { e.preventDefault(); seek(false); $('#seek1').focus({ preventScroll: true }); };
  $('#find').onkeydown = (e) => { if (e.key === 'Escape') { e.preventDefault(); seek(false); $('#seek1').focus({ preventScroll: true }); } else if (e.key === 'Enter') { const b = list.querySelector('.item,[data-id]'); if (b && $('#find').value.trim()) b.click(); } };
  $('#newSky').onclick = () => { const t = books.open && books.at.v === 'topic' ? books.at.id : null; open(add({ sid: t ? Q.topic(t).sid : sid || 'maths', tid: t })); };
  $('#sky').addEventListener('click', (e) => {
    const a = e.target.closest('[data-id]'), t = e.target.closest('[data-t]'), n = e.target.closest('[data-new]');
    const z = e.target.closest('[data-set]'), bin = e.target.closest('[data-bin]');
    const les = e.target.closest('[data-lesson]'); if (les) { tell({ is: 'lesson', id: les.dataset.lesson, part: -1 }); return; }
    if (z) toSet(z.dataset.set); else if (bin) binSet(bin.dataset.bin); else if (a) open(pages.get(a.dataset.id), true); else if (n) open(add({ sid: Q.topic(n.dataset.new).sid, tid: n.dataset.new })); else if (e.target.closest('[data-topic]')) tell({ is: 'topic', id: e.target.closest('[data-topic]').dataset.topic }); else if (t) enter(t.dataset.t);
  });

  /* ---------- while writing: the other pages on this topic ---------- */
  const hubPop = () => {
    const p = ink.page, t = Q.topic(p.tid); if (!t) { topicPop(); return; } const ps = byTopic(t.id);
    showPop(`<div class="top"><h2>${esc(t.name)}</h2><button class="ghost" id="other">Change topic</button></div><div id="mine">${[...docs(ps).map((d) => (docOf(d.last) === docOf(p) && !p.set ? leaf(p, true, true) : leaf(d.last, true))), ...ps.filter((x) => x.set).map((x) => leaf(x, true, x === p))].join('') || '<p class="none">This is your first page on it.</p>'}</div><div class="acts"><button class="go" id="more">Start something new</button><button class="ghost" id="its">See them in the book</button></div>`, $('#topic'), 'left'); pop.classList.add('hub');
    develop(pop); $('#other').onclick = topicPop; $('#its').onclick = () => goSky(t.id); $('#more').onclick = () => { open(add({ sid: t.sid, tid: t.id })); };
    $('#mine').onclick = (e) => { const b = e.target.closest('[data-id]'); if (b && b.dataset.id !== p.id) open(pages.get(b.dataset.id), true); else if (b) closePop(); };
  };

  /* ---------- a copy of everything, saved as a file (copies.js) ---------- */
  const copies = Copies({ cloud: () => cloud, $, icon, plural, pages, sets, pref, toast, showPop, closePop, pop, real, shut: (z) => z in KIND, text,
    async took(list) { // each thing in the file: put in if it isn't here, or if the one in the file is newer
      let n = 0; list.sets.forEach((z) => { if (!sets.has(z.id)) { sets.set(z.id, z); dirty.add(z.id); } });
      list.pages.forEach((p) => { const was = pages.get(p.id); if (was && was.at >= p.at) return; if (p.set && !sets.has(p.set)) { delete p.set; delete p.key; } pages.set(p.id, p); shots.delete(p.id); dirty.add(p.id); if (real(p)) n++; });
      const ok = await flush(); report(); side(); books.refresh(); return ok ? n : -1;
    } });

  /* ---------- the same on every device (cloud.js) ---------- */
  const writing = () => body.dataset.at === 'write' && ink.page;
  cloud = Cloud({ raw,
    pages, sets, pref, clean: copies, flush, worth: (o) => !!(o.kind || o.q || o.s.length || o.mark || o.set), busy: (id) => writing() && ink.page.id === id && (ink.busy || !!rp), writing: (gap) => writing() && ink.quiet < gap,
    touch: (ids) => ids.forEach((id) => { dirty.add(id); shots.delete(id); }),
    show(ids, gone) { // these pages came in, and those were deleted on another device
      report(); copies.nudge(); const p = ink.page, all = [...pages.values()].filter(real), same = all[0];
      if (all.some((x) => !x.set) && all.some((x) => x.set) && all.every((x) => x.paper === same.paper && !!x.night === !!same.night && (x.tint || '') === (same.tint || ''))) { pref.set('paper', same.paper); pref.set('night', !!same.night); pref.set('tint', same.tint || ''); pref.set('look', true); } // one paper picked for everything on another device
      if (writing()) {
        const lost = gone.find((x) => x.id === p.id); if (ids.includes(p.id)) { ink.forget(); dress(); ink.refresh(); buttons(); } else if (!lost) label(); ink.stale(ids);
        if (lost) { const near = line(p).filter((x) => x !== p && !blank(x)).pop(), next = near || newest([...pages.values()])[0]; if (next) open(next, true); else open(add({}), true); toast('That page was deleted on another device.', [['Keep it', () => { pages.set(p.id, p); open(p); }]], 12000); }
        return;
      }
      books.refresh();
      const y = list.scrollTop; side(); list.scrollTop = y;
    }
  });
  let tried = 0; setInterval(() => { if (document.hidden || writing() && ink.quiet < 8000 || inside && !parent.document.querySelector('#space.on') || /^(setup|other)$/.test(cloud.state) && Date.now() - tried < 300000) return; tried = Date.now(); cloud.now(); }, 30000);
  addEventListener('online', () => cloud.now(true));

  /* ---------- keys ---------- */
  document.addEventListener('keydown', (e) => {
    if (/^(INPUT|TEXTAREA)$/.test(e.target.tagName)) return; const k = e.key.toLowerCase(), cmd = e.metaKey || e.ctrlKey;
    if (body.dataset.at === 'sky') { if (k === '/') { e.preventDefault(); seek(true); } else if (k === 'escape') { if (wide.open) seek(false); else if (books.back()) return; else $('#toPage').click(); } else if (!cmd && !e.altKey && !books.open && sky.key(k)) e.preventDefault(); return; }
    if (cmd && k === 'z') { e.preventDefault(); if (e.shiftKey) ink.redo(); else ink.undo(); buttons(); }
    else if (cmd && k === 'y') { e.preventDefault(); ink.redo(); buttons(); }
    else if (cmd && k === 'c' && !String(getSelection())) { e.preventDefault(); $('#copy').click(); }
    else if (cmd || e.altKey) return;
    else if (k === 'escape') { if (rp) endReplay(); else if (!pop.hidden || ink.selection) { ink.deselect(); closePop(); } else if (body.classList.contains('cleared')) clear(false); else goSky(); }
    else if ((k === 'backspace' || k === 'delete') && ink.selection) { ink.remove(); buttons(); }
    else if ({ p: 1, h: 1, e: 1, l: 1, t: 1 }[k]) setTool({ p: 'pen', h: 'hl', e: 'rub', l: 'lasso', t: 'tape' }[k]);
    else if (k === 'n') $('#new').click(); else if (k === 'arrowleft') step(-1); else if (k === 'arrowright') step(1);
  });

  /* ---------- start ---------- */
  // on the evening of 25 Dec 2026 pages already ran on in one scroll, by topic, but were kept as separate things. Those become one thing. Older pages stay apart
  const gather = () => { const by = new Map(); pages.forEach((p) => { if (p.doc || p.set || !real(p) || p.made < Date.UTC(2026, 11, 25, 18, 49) || !/^p[a-z0-9]{9,}$/.test(p.id)) return; const k = p.sid + '|' + (p.tid || ''); by.set(k, [...(by.get(k) || []), p]); }); by.forEach((l) => { if (l.length > 1) l.sort(order).forEach((p) => { p.doc = l[0].id; dirty.add(p.id); }); }); };
  (async () => {
    for (let i = 0; i < 3 && !loaded; i++) { db = await openDb(); const had = db && await kept(); if (had) adopt(had); }
    if (!pref.get('sorted')) { sets.forEach((z) => { if (z.sig) sent[z.id] = z.sig; }); pages.forEach((p) => { if (p.key && !p.own && p.s.length) { p.s.forEach((k) => { k.dv = k.dv || me; }); dirty.add(p.id); } }); pref.set('sent', sent); pref.set('sorted', true); } // lessons copied here before Space synced: this device's
    gather(); await Promise.race([Promise.all(['20px KaTeX_Main', 'italic 20px KaTeX_Math', '20px KaTeX_Size1', '20px KaTeX_Size2', '20px "DM Sans"', '20px Bricolage', '20px Plex', 'italic 20px Instrument'].map((f) => document.fonts.load(f))), new Promise((r) => setTimeout(r, 2500))]).catch(() => {});
    open(pages.get(pref.get('last')) || newest([...pages.values()])[0] || add({}), true); flush();
    if (inside) { body.classList.add('inside'); goSky(); started(); tell({ is: 'ready' }); } else if (location.hash === '#sky') goSky(); cloud.begin();
  })();
  window.NB = { cloud, ink, flush, pages, sets, open, goSky, arrive, sky, enter, books, toSet, addSet, toast }; // for windows.js, and testing
})();

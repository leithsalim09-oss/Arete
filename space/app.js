/* The notebook itself: pages, saving, tools, paste, copy, replay and the star map. */
(function () {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)], esc = Q.esc, body = document.body;
  const icon = (n) => `<svg aria-hidden="true"><use href="#${n}"/></svg>`, plural = (n, w) => `${n} ${w}${n === 1 ? '' : 's'}`;
  const pref = { get(k, d) { try { const v = localStorage.getItem('arete-nb-' + k); return v === null ? d : JSON.parse(v); } catch (_) { return d; } }, set(k, v) { try { localStorage.setItem('arete-nb-' + k, JSON.stringify(v)); } catch (_) { /* storage off */ } } };

  /* ---------- pages, kept on this device, and on your others (cloud.js) ---------- */
  const pages = new Map(), sets = new Map(); let db = null, dirty = new Set(), wait = 0, since = 0, saveOk = true, cloud = null;
  const openDb = () => new Promise((ok) => { try { const r = indexedDB.open('arete-notebook', 1); r.onupgradeneeded = () => r.result.createObjectStore('pages', { keyPath: 'id' }); r.onsuccess = () => ok(r.result); r.onerror = () => ok(null); setTimeout(() => ok(null), 2500); } catch (_) { ok(null); } });
  const flush = () => new Promise((ok) => { clearTimeout(wait); since = 0; if (cloud && dirty.size) cloud.changed([...dirty]); if (!db) { ok(false); return; } if (!dirty.size) { ok(true); return; } try { const t = db.transaction('pages', 'readwrite'), s = t.objectStore('pages'); dirty.forEach((id) => { const p = pages.get(id) || sets.get(id); if (p) s.put(p); else s.delete(id); }); dirty.clear(); t.oncomplete = () => ok(true); t.onabort = t.onerror = () => { unsaved(); ok(false); }; } catch (_) { unsaved(); ok(false); } }); // true once it is really on the device
  const unsaved = () => { if (saveOk) { saveOk = false; toast('This browser is not saving your pages. Copy anything you want to keep.'); } };
  const save = (p) => { dirty.add(p.id); clearTimeout(wait); since = since || Date.now(); wait = setTimeout(flush, Math.max(0, Math.min(180, since + 1500 - Date.now()))); }; // soon after each stroke, and at least every second and a half of steady writing
  const settle = () => { flush(); if (cloud) cloud.now(); };
  addEventListener('pagehide', settle); document.addEventListener('visibilitychange', () => { if (document.hidden) settle(); else if (cloud) cloud.now(true); });
  const text = (p) => (p.q || []).map((b) => (b.k === 't' ? b.v : b.k === 'h' ? b.t : '')).join('\n'), subj = (p) => SUBJECTS.find((s) => s.id === p.sid) || SUBJECTS[0], tname = (p) => { const t = Q.topic(p.tid); return t ? t.name : 'Not filed yet'; };
  const real = (p) => (p.q || p.s.length) && !p.quiet; // an untouched blank page isn't worth listing, nor is a page of a lesson you have not got to
  const newest = (list) => list.filter(real).sort((a, b) => b.at - a.at), byTopic = (id) => newest([...pages.values()].filter((p) => p.tid === id));
  const add = (o) => { const p = { id: 'p' + Date.now().toString(36) + Math.random().toString(36).slice(2, 6), sid: 'maths', tid: null, made: Date.now(), at: Date.now(), q: null, qh: 0, s: [], paper: pref.get('paper', 'lined'), night: pref.get('night', false), mark: null, ...o }; pages.set(p.id, p); return p; };

  // a finished paper or a lesson is a set: { id, kind: quali | race | mock | lesson, sid, tids, name, at, got, of, mins, limit, rank, grade, place }. Its questions are ordinary pages that carry its id and their number
  const KIND = { quali: 'Qualifying', race: 'Race sim', mock: 'Mock', lesson: 'Lesson' }, inSet = (id) => [...pages.values()].filter((p) => p.set === id).sort((a, b) => a.n - b.n), setOf = (p) => (p && p.set ? sets.get(p.set) : null), latest = () => [...sets.values()].sort((a, b) => b.at - a.at), loose = (id) => byTopic(id).filter((p) => !p.set);
  const addSet = (z, at = z.at || Date.now()) => {
    const { pages: list, ago, ...o } = z; if (sets.has(o.id)) return; sets.set(o.id, { ...o, at, tids: [...new Set(list.map((p) => p.tid))] }); dirty.add(o.id);
    list.forEach((p, i) => { const id = `${o.id}-${i + 1}`; pages.set(id, { made: at, at: at - i, sid: o.sid, qh: 0, night: false, paper: 'exam', ...p, id, set: o.id, n: i + 1, sample: !!o.sample, shift: p.s.length > 0, s: p.s.map((k) => Ink.make({ ...k, t: at + k.t })) }); dirty.add(id); });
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
      const at = was && was.at || o.at - i, s = [...others(was), ...p.s.map((k) => Ink.make({ ...k, t: o.at + k.t, dv: me }))], page = { made: o.at, sid: o.sid, night: false, paper: 'lined', ...p, id, at, set: o.id, n, qh: 0, quiet: !s.length && !p.mark, shift: s.length > 0, s };
      if (was) Object.assign(was, page); else pages.set(id, page); shots.delete(id); if (was === ink.page && body.dataset.at === 'write') open(was, true);
    });
    had.forEach(free);
  };
  const lessons = ({ all, sets: list }) => { list.forEach(addLesson); [...sets.values()].filter((z) => z.kind === 'lesson' && sent[z.id] && !all.includes(z.id)).forEach((z) => { inSet(z.id).forEach(free); sets.delete(z.id); dirty.add(z.id); delete sent[z.id]; }); pref.set('sent', sent); flush(); }; // one that only another device has sent is left: this one hasn't heard of it yet

  /* ---------- the pen ---------- */
  const el = { view: $('#view'), spacer: $('#spacer'), sheet: $('#sheet'), tiles: $('#tiles'), live: $('#live') }, qEl = $('#q'), T = {};
  const ink = Ink(el, {
    change(p, what, whole) { if (p.key && ('s' in what || 'q' in what || 'mark' in what)) { p.own = true; p.quiet = false; } save(p); if (whole || 'q' in what && !('s' in what && Object.keys(what).length === 1)) dress(false); buttons(); if (what.s && !pref.get('wrote')) pref.set('wrote', true); },
    select(box, moving) { if (!box) { if (pop.kind === 'sel' || moving) closePop(); return; } selMenu(box); },
    scroll(y) { peek(y); }, zoom(k) { const b = $('#zoom'); b.hidden = Math.abs(k - 1) < 0.03; b.textContent = Math.round(k * 100) + '%'; },
    finger(pen) { if (!pen && !pref.get('told')) { pref.set('told', true); toast('A finger scrolls, so your palm can rest. Write with your Pencil.', [['Write with my finger', () => setFinger(true)]], 9000); } },
    tap2() { ink.undo(); buttons(); }, tap3() { ink.redo(); buttons(); }
  });
  const tool = ink.tool; Object.assign(tool.pen, pref.get('pen', {})); Object.assign(tool.hl, pref.get('hl', {})); Object.assign(tool.rub, pref.get('rub', {})); tool.finger = pref.get('finger', false);
  const setFinger = (v) => { tool.finger = v; pref.set('finger', v); };
  const colour = (c) => Ink.INKS[c][ink.page && ink.page.night ? 1 : 0];
  const buttons = () => {
    $$('[data-tool]').forEach((b) => { b.setAttribute('aria-pressed', b.dataset.tool === tool.name); const i = $('i', b); if (i) i.style.setProperty('--c', colour(b.dataset.tool === 'hl' ? tool.hl.c : tool.pen.c)); });
    const [u, r] = ink.can(); $('#undo').disabled = !u; $('#redo').disabled = !r; body.dataset.pen = tool.name;
  };

  /* ---------- showing a page ---------- */
  const slotHtml = () => `<div class="slot" data-free><div class="box" id="box" contenteditable="true" inputmode="none" role="textbox" aria-label="Paste a question here" spellcheck="false"></div><button id="pick">Picture</button><button id="typeit">Type it</button></div>`;
  const boxText = '<b>Paste a question</b>ChatGPT\u2019s text or a screenshot';
  const dress = (measure = true) => { // the question, paper and labels of the open page
    const p = ink.page; qEl.className = p.q ? (p.set ? 'qq sat' : 'qq') : ''; qEl.innerHTML = p.q ? Q.blocks(p.q) : slotHtml();
    if (!p.q) { const b = $('#box'); b.innerHTML = boxText; }
    el.sheet.dataset.paper = p.paper; el.sheet.classList.toggle('night', !!p.night);
    const h = qEl.offsetHeight; if (measure || !p.qh) p.qh = h; $('.rule').style.top = p.qh + 'px';
    const s = $('#score'); s.hidden = !p.mark; if (p.mark) { s.classList.toggle('say', !!p.mark.say); s.textContent = p.mark.say || (p.mark.got === null ? 'Marked' : `${p.mark.got}/${p.mark.of}`); s.setAttribute('aria-label', `Marked ${s.textContent}. Read the marking`); }
    label(); buttons(); peek(el.view.scrollTop / ink.zoom);
  };
  const label = () => { const p = ink.page, m = Q.marks(text(p)), t = Q.topic(p.tid), n = byTopic(p.tid).length; $('#topic b').textContent = t ? t.name : 'Choose a topic'; $('#topic small').textContent = [subj(p).name, m ? `${plural(m, 'mark')}, about ${Math.round(m * 1.2)} min` : n > 1 && !p.set ? plural(n, 'page') : '', p.set ? KIND[setOf(p).kind] : ''].filter(Boolean).join(' · ') + (p.sample ? ' · Sample' : ''); steps(); };
  // a paper's questions, one after another
  const steps = () => { const p = ink.page, z = setOf(p), b = $('#steps'); b.hidden = !z; if (!z) return; const l = inSet(z.id), i = l.indexOf(p); b.innerHTML = `<button data-step="-1" aria-label="Question before"${i ? '' : ' disabled'}><svg viewBox="0 0 24 24"><path d="m14.5 6-6 6 6 6"/></svg></button><button data-whole><b>${p.key ? esc(p.lab) : `${p.lab ? esc(p.lab) + ', q' : 'Q'}uestion ${p.n} of ${l.length}`}</b><small>${esc(z.name)}${p.key ? `, ${p.n} of ${l.length}` : ''}</small></button><button data-step="1" aria-label="Next question"${i < l.length - 1 ? '' : ' disabled'}><svg viewBox="0 0 24 24"><path d="m9.5 6 6 6-6 6"/></svg></button>${p.key ? '<button data-lesson aria-label="Open the lesson">Open<span> the lesson</span></button>' : '<button data-again>Try it again</button>'}`; };
  const step = (d) => { const z = setOf(ink.page); if (!z) return; const l = inSet(z.id), n = l[l.indexOf(ink.page) + d]; if (n) open(n, true); };
  $('#steps').onclick = (e) => { const b = e.target.closest('button'); if (!b) return; if (b.dataset.step) step(+b.dataset.step); else if ('whole' in b.dataset) toSet(ink.page.set); else if ('lesson' in b.dataset) toLesson(ink.page); else { const p = ink.page; open(add({ sid: p.sid, tid: p.tid, q: p.q })); toast(`A clean copy, kept with your ${tname(p)} pages.`); } };
  const open = (p, still) => {
    endReplay(); closePop(); $('#lens').hidden = true; if (body.dataset.at !== 'write') { body.dataset.at = 'write'; body.classList.remove('in'); $('#orbit').hidden = true; sky.run(false); } const go = () => { ink.open(p); const first = !p.qh; dress(first); if (p.shift) { p.s = ink.shift(-1e9, p.qh); delete p.shift; } ink.refresh(); buttons(); };
    go(); pref.set('last', p.id); if (!still) save(p);
  };
  const setQuestion = (q) => { // the writing underneath moves with the question's height
    const p = ink.page, was = p.qh; qEl.className = 'qq'; qEl.innerHTML = Q.blocks(q); const h = qEl.offsetHeight;
    ink.commit({ q, qh: h, s: h === was ? p.s : ink.shift(was, h - was) }); dress(false); ink.refresh();
  };
  const peek = (y) => { const p = ink.page; $('#peek').hidden = !(p && p.q && y > p.qh * 0.8); if ($('#peek').hidden) $('#lens').hidden = true; };
  $('#peek').onclick = () => { const l = $('#lens'); l.hidden = !l.hidden; if (!l.hidden) l.innerHTML = `<div class="qq" style="padding:22px 26px 12px">${Q.blocks(ink.page.q)}</div>`; $('#peek').textContent = l.hidden ? 'Show question' : 'Hide question'; };

  /* ---------- getting a question in ---------- */
  const looksMarked = (t) => Q.score(t) && !/\(\s*\d+\s*marks?\s*\)[\s\S]*\(\s*\d+\s*marks?\s*\)/i.test(t);
  const setMark = (t) => { const s = Q.score(t); ink.commit({ mark: { t, got: s ? s.got : null, of: s ? s.of : null } }); dress(false); if (s && s.got === s.of) flash(s); toast(s ? (s.got === s.of ? 'Full marks.' : `Marked ${s.got}/${s.of}. Tap the score to read it.`) : 'Marking added. Tap it on the page to read it.', [['It\u2019s a new question', () => { ink.undo(); fresh([{ k: 't', v: t }]); }]]); };
  const flash = (s) => { const f = $('#flash'); $('b', f).textContent = `${s.got}/${s.of}`; f.hidden = true; void f.offsetWidth; f.hidden = false; setTimeout(() => { f.hidden = true; }, 1750); };
  const file = (p, src) => { const id = Q.guess(src); if (id) { p.tid = id; p.sid = Q.topic(id).sid; } return id; };
  const ask = (p) => { const l = Q.ranked(text(p)).filter((r) => r.s > 0.2).slice(0, 2).map((r) => Q.topic(r.id)); toast('Which topic is this?', [...l.map((t) => [t.name, () => { p.tid = t.id; p.sid = t.sid; save(p); label(); }]), [l.length ? 'Another' : 'Choose', () => topicPop()]], 12000); }; // too close to call, so you pick
  const said = (p, found, more = []) => { if (!p.tid && !more.length) { ask(p); return; } const n = p.tid ? byTopic(p.tid).filter((x) => x.id !== p.id).length : 0; toast(p.tid ? `${found ? 'Filed under' : 'Kept with'} ${tname(p)}${n ? `, with ${plural(n, 'other page')}` : ''}.` : 'Which topic is this?', [...more, ...(n ? [['See them', () => hubPop()]] : []), [p.tid ? 'Change' : 'Choose', () => topicPop()]]); };
  const fresh = (q) => { const from = ink.page, p = add({ sid: from ? from.sid : 'maths', tid: from ? from.tid : null }); const found = q && file(p, q.map((b) => (b.k === 't' ? b.v : '')).join('\n')); open(p); if (q) { setQuestion(q); p.at = Date.now(); save(p); } return [p, found]; };
  const arrive = async (block) => {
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
  qEl.addEventListener('click', async (e) => {
    if (e.target.closest('#pick')) choose();
    else if (e.target.closest('#typeit')) { const s = $('.slot'); s.innerHTML = '<textarea id="typed" placeholder="Type the question. x^2, sqrt(x) and LaTeX all work." aria-label="Question"></textarea><button id="use">Put it on the page</button>'; $('#typed').focus(); }
    else if (e.target.closest('#use')) { const v = $('#typed').value.trim(); if (v) arrive({ k: 't', v }); }
    else if (e.target.closest('#box') && navigator.clipboard && navigator.clipboard.read) { // one tap where the browser allows it; otherwise its own Paste menu does it
      try { const items = await navigator.clipboard.read(); for (const i of items) { const im = i.types.find((t) => /^image\//.test(t)); if (im) { await picture(await i.getType(im)); return; } const g = async (t) => (i.types.includes(t) ? (await i.getType(t)).text() : ''); const t = Q.pick(await g('text/plain'), await g('text/html')); if (t) { arrive({ k: 't', v: t }); return; } } } catch (_) { /* not allowed here */ }
    }
  });
  qEl.addEventListener('beforeinput', (e) => { if (e.target.id === 'box' && !/paste/i.test(e.inputType)) e.preventDefault(); });

  /* ---------- getting the page out ---------- */
  let clipUrl = '', clipWait = 0;
  const copy = async (area) => {
    const p = ink.page; if (!p.q && !p.s.length) { toast('There is nothing on this page yet.'); return; }
    if (document.fonts && document.fonts.status !== 'loaded') document.fonts.ready.catch(() => {});
    const c = Q.snap(p, p.q ? qEl : null, ink.zoom, area), blob = new Promise((ok, no) => c.toBlob((b) => (b ? ok(b) : no(new Error('empty'))), 'image/png')); let ok = true;
    try { await navigator.clipboard.write([new ClipboardItem({ 'image/png': blob })]); } catch (_) { ok = false; }
    let b; try { b = await blob; } catch (_) { toast('That page is too long to copy in one go. Lasso part of it and copy that.'); return; }
    URL.revokeObjectURL(clipUrl); clipUrl = URL.createObjectURL(b); const k = $('#clip'); k.hidden = true; k.className = ok ? '' : 'big'; clearTimeout(clipWait);
    k.innerHTML = `<img alt="The page as a picture" draggable="true"><p>${ok ? '<b>Copied</b>Paste it into ChatGPT, or drag this across.' : '<b>One more step</b>This browser blocked the copy. Press and hold the picture, then Copy, or drag it into ChatGPT.'}</p>${ok ? '' : `<div class="acts"><a class="ghost" id="keep" download="arete-page.png">Save picture</a><button class="ghost" id="shut">Close</button></div>`}`;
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
    pop.style.left = Math.max(10, Math.min(innerWidth - w - 10, x)) + 'px'; let y = r.bottom + 10; if (kind === 'sel') y = r.top - h - 12 > 130 ? r.top - h - 12 : Math.min(innerHeight - h - 16, r.bottom + 14); pop.style.top = y + 'px';
  };
  document.addEventListener('pointerdown', (e) => { if (!pop.hidden && pop.kind !== 'sel' && !pop.contains(e.target) && !e.target.closest('[data-tool],#paper,#topic,#score,#safe')) closePop(); if (!$('#lens').hidden && !e.target.closest('#lens,#peek')) { $('#lens').hidden = true; $('#peek').textContent = 'Show question'; } }, true);
  const dots = (list, on) => `<div class="row">${list.map((c) => `<button class="dot" data-c="${c}" aria-label="${c}" aria-pressed="${c === on}"><i style="--c:${colour(c)}"></i></button>`).join('')}</div>`;
  const sizes = (list, on, k = 1) => `<div class="row">${list.map(([n, w]) => `<button class="sz" data-w="${w}" aria-label="${n}" aria-pressed="${w === on}"><i style="--h:${Math.max(2, w * k)}px"></i></button>`).join('')}</div>`;
  const toolPop = (name, at) => {
    if (name === 'lasso') return;
    if (name === 'rub') { showPop(`<h2>Eraser</h2><div class="row"><button data-whole="1" aria-pressed="${tool.rub.whole}">Whole strokes</button><button data-whole="" aria-pressed="${!tool.rub.whole}">Only what I rub</button></div>`, at, 'tool'); $$('[data-whole]', pop).forEach((b) => { b.onclick = () => { tool.rub.whole = !!b.dataset.whole; tool.rub.r = b.dataset.whole ? 11 : 9; pref.set('rub', tool.rub); closePop(); }; }); return; }
    const t = name === 'hl' ? tool.hl : tool.pen;
    showPop(`<h2>${name === 'hl' ? 'Highlighter' : 'Pen'}</h2>${dots(name === 'hl' ? ['sun', 'rose', 'sky'] : ['ink', 'black', 'red', 'green'], t.c)}${name === 'hl' ? sizes([['Thin', 11], ['Medium', 18], ['Thick', 27]], t.w, 0.7) : sizes([['Fine', 1.8], ['Medium', 2.6], ['Bold', 4]], t.w, 1.3)}<p class="none" style="padding:12px 0 0;font-size:14.500px;color:var(--lo)">Hold still at the end of a line or circle and it straightens.</p>`, at, 'tool');
    $$('[data-c]', pop).forEach((b) => { b.onclick = () => { t.c = b.dataset.c; keep(); }; }); $$('[data-w]', pop).forEach((b) => { b.onclick = () => { t.w = +b.dataset.w; keep(); }; });
    const keep = () => { pref.set(name, t); buttons(); toolPop(name, at); };
  };
  const setTool = (n) => { closePop(); ink.setTool(n); buttons(); };
  $$('[data-tool]').forEach((b) => { b.onclick = () => { const n = b.dataset.tool, was = tool.name === n, shut = !pop.hidden; endReplay(); setTool(n); if (was && !shut) toolPop(n, b); }; });
  $('#undo').onclick = () => { ink.undo(); buttons(); }; $('#redo').onclick = () => { ink.redo(); buttons(); };
  const selMenu = (box) => {
    if (pop.kind !== 'sel') { closePop(); pop.className = 'bubble'; }
    showPop(`<button data-s="copy"><b>Copy this bit</b></button>${['ink', 'red', 'green'].map((c) => `<button class="dot" data-s="${c}" aria-label="Make it ${c}"><i style="--c:${colour(c)}"></i></button>`).join('')}<button data-s="two">Duplicate</button><button data-s="del">Delete</button>`, box, 'sel');
    $$('[data-s]', pop).forEach((b) => { b.onclick = () => { const s = b.dataset.s; if (s === 'copy') copyBit(); else if (s === 'two') ink.copy(); else if (s === 'del') ink.remove(); else ink.recolor(s); buttons(); }; });
  };
  const PAPERS = [['lined', 'Lined', 'repeating-linear-gradient(#0000 0 7px,#9aa4b4 7px 8px)'], ['squared', 'Squared', 'repeating-linear-gradient(#0000 0 6px,#b4bcc9 6px 7px),repeating-linear-gradient(90deg,#0000 0 6px,#b4bcc9 6px 7px)'], ['exam', 'Exam', 'linear-gradient(90deg,#bbb 6px,#0000 6px 100%),linear-gradient(-90deg,#bbb 6px,#0000 6px 100%),repeating-linear-gradient(#0000 0 7px,#777 7px 8px)'], ['dots', 'Dotted', 'radial-gradient(circle at 4px 4px,#8b95a5 1px,#0000 1.4px) 0 0/8px 8px'], ['plain', 'Plain', 'none']];
  const sw = (id, name, on, note = '') => `<button class="item" id="${id}" role="switch" aria-checked="${on}"><span>${name}${note ? `<br><small>${note}</small>` : ''}</span><i class="sw"></i></button>`;
  const paperPop = () => {
    const p = ink.page; showPop(`<h2>Paper</h2><div class="papers">${PAPERS.map(([k, n, b]) => `<button data-p="${k}" aria-pressed="${p.paper === k}"><i style="background:${b === 'none' ? '#fff' : b + ',#fff'}"></i>${n}</button>`).join('')}</div><hr>${sw('nightsw', 'Night paper', p.night, 'It still copies as black on white')}${sw('fingsw', 'Write with a finger', tool.finger)}${p.s.length > 2 ? '<button class="item" id="rep">Replay my working</button>' : ''}${p.q && !p.set ? '<button class="item" id="noq">Take the question off</button>' : ''}${p.set ? '' : '<button class="item" id="bin">Delete this page</button>'}`, $('#paper'), 'paper');
    $$('[data-p]', pop).forEach((b) => { b.onclick = () => { p.paper = b.dataset.p; pref.set('paper', p.paper); save(p); dress(false); paperPop(); }; });
    $('#nightsw').onclick = () => { p.night = !p.night; pref.set('night', p.night); save(p); dress(false); ink.refresh(); paperPop(); }; $('#fingsw').onclick = () => { setFinger(!tool.finger); paperPop(); };
    if ($('#rep')) $('#rep').onclick = () => { closePop(); replay(); }; if ($('#noq')) $('#noq').onclick = () => { closePop(); const was = p.qh; qEl.className = ''; qEl.innerHTML = slotHtml(); const h = qEl.offsetHeight; ink.commit({ q: null, qh: h, s: ink.shift(was, h - was) }); dress(false); ink.refresh(); };
    if ($('#bin')) $('#bin').onclick = () => { closePop(); const next = newest([...pages.values()].filter((x) => x.id !== p.id))[0]; pages.delete(p.id); dirty.add(p.id); flush(); if (next) open(next, true); else open(add({})); toast('Page deleted.', [['Undo', () => { pages.set(p.id, p); open(p); }]]); };
  };
  $('#paper').onclick = () => { const shut = pop.kind === 'paper'; closePop(); if (!shut) paperPop(); };
  $('#new').onclick = () => { fresh(null); toast('New page. Paste a question, or just write.'); };
  $('#zoom').onclick = () => ink.resetZoom();
  $('#score').onclick = () => { const m = ink.page.mark; showPop(`<h2>${m.say || (m.got === null ? 'Marking' : `${m.got} out of ${m.of}`)}</h2><div class="reply">${m.h || Q.html(m.t)}</div>${ink.page.set ? '' : '<hr><button class="item" id="unmark">Remove the marking</button>'}`, $('#score'), 'mark'); if ($('#unmark')) $('#unmark').onclick = () => { closePop(); ink.commit({ mark: null }); dress(false); }; };
  const topicPop = () => {
    const p = ink.page, guess = Q.topic((Q.ranked(text(p))[0] || {}).id);
    showPop('<input class="field" id="tfind" type="search" placeholder="Find a topic" autocomplete="off" aria-label="Find a topic"><div id="tlist"></div>', $('#topic'), 'left'); const box = $('#tfind');
    const row = (t) => `<button class="item" data-t="${t.id}"><span>${esc(t.name)}</span>${t.id === p.tid ? '<small>Now</small>' : `<small>${esc(t.sname)}</small>`}</button>`;
    const show = () => { const q = box.value.trim().toLowerCase(), list = Q.topics.filter((t) => (q ? (t.name + ' ' + t.sname + ' ' + t.group + ' ' + t.code).toLowerCase().includes(q) : t.sid === p.sid)); let g = ''; $('#tlist').innerHTML = (!q && guess && guess.id !== p.tid ? '<div class="grp">Looks like</div>' + row(guess) : '') + (list.map((t) => { const h = t.sname + t.group !== g ? `<div class="grp">${esc(t.group)}</div>` : ''; g = t.sname + t.group; return h + row(t); }).join('') || '<p class="none">No topic called that.</p>'); };
    box.oninput = show; show(); if (matchMedia('(hover:hover)').matches) box.focus();
    $('#tlist').onclick = (e) => { const b = e.target.closest('[data-t]'); if (!b) return; p.tid = b.dataset.t; p.sid = Q.topic(p.tid).sid; save(p); label(); closePop(); said(p, true); };
  };
  $('#topic').onclick = () => { const shut = pop.kind === 'left'; closePop(); if (!shut) hubPop(); };
  let toastWait = 0;
  const toast = (msg, acts = [], ms = 6500) => { const t = $('#toast'); t.innerHTML = '<span></span>'; $('span', t).textContent = msg; acts.forEach(([n, f]) => { const b = document.createElement('button'); b.textContent = n; b.onclick = () => { t.hidden = true; f(); }; t.append(b); }); t.hidden = false; clearTimeout(toastWait); toastWait = setTimeout(() => { t.hidden = true; }, acts.length ? ms : 3200); };

  el.view.addEventListener('pointerdown', (e) => { if (e.pointerType !== 'touch' && !e.target.closest('[data-free]')) $('#toast').hidden = true; }); // writing clears it

  /* ---------- replay: watch the working back, long pauses squeezed and marked ---------- */
  let rp = null;
  const replay = () => {
    const s = ink.page.s; let v = 0, end = null; const plan = [], stops = [];
    s.forEach((k) => { const gap = end === null ? 0 : Math.max(0, k.t - end); if (gap > 45000) stops.push({ v, gap }); v += Math.min(end === null ? 0 : gap > 45000 ? 900 : 260, gap / 2.2); plan.push([v, v += Math.min(1400, Math.max(40, k.d / 2.2))]); end = Math.max(end || 0, k.t + k.d); });
    rp = { plan, stops, len: v, at: 0, on: false, last: 0, raf: 0 }; ink.deselect(); $('#replay').hidden = false; $('#steps').hidden = true; $('#stops').innerHTML = stops.map((g) => `<b style="left:calc(8px + (100% - 16px)*${g.v / v})"></b>`).join('');
    const big = [...stops].sort((a, b) => b.gap - a.gap)[0]; $('#gap').textContent = big ? `Longest pause ${mins(big.gap)}` : 'No long pauses'; el.view.scrollTop = 0; run(true);
  };
  const mins = (ms) => { const m = Math.floor(ms / 60000), s = Math.round(ms % 60000 / 1000); return m ? `${m} min ${s} s` : `${s} s`; };
  const showAt = () => { const i = rp.plan.findIndex((p) => p[1] > rp.at), n = i < 0 ? rp.plan.length : i, p = rp.plan[n], part = p && rp.at > p[0] ? (rp.at - p[0]) / (p[1] - p[0]) : 0; ink.replay(n, part); $('#seek').value = rp.at / rp.len * 1000; const s = ink.page.s[Math.min(n, rp.plan.length - 1)], y = s.b[3] * ink.zoom, low = el.view.scrollTop + el.view.clientHeight - 130; if (y > low) el.view.scrollTop += y - low; if (s.b[1] * ink.zoom < el.view.scrollTop) el.view.scrollTop = s.b[1] * ink.zoom - 60; const g = rp.stops.find((q) => rp.at >= q.v - 30 && rp.at <= q.v + 930); if (g) $('#gap').textContent = `Paused ${mins(g.gap)} here`; };
  const run = (on) => { rp.on = on; $('#play').innerHTML = icon(on ? 'i-stop' : 'i-play'); $('#play').setAttribute('aria-label', on ? 'Pause' : 'Play'); cancelAnimationFrame(rp.raf); if (!on) return; if (rp.at >= rp.len) rp.at = 0; rp.last = performance.now(); const step = (t) => { if (!rp || !rp.on) return; rp.at = Math.min(rp.len, rp.at + t - rp.last); rp.last = t; showAt(); if (rp.at >= rp.len) run(false); else rp.raf = requestAnimationFrame(step); }; rp.raf = requestAnimationFrame(step); };
  const endReplay = () => { if (!rp) return; cancelAnimationFrame(rp.raf); rp = null; $('#replay').hidden = true; ink.replay(null); steps(); };
  $('#play').onclick = () => run(!rp.on); $('#endplay').onclick = endReplay; $('#seek').oninput = (e) => { run(false); rp.at = e.target.value / 1000 * rp.len; showAt(); };

  /* ---------- pictures of pages ---------- */
  const bench = $('#bench'), shots = new Map();
  const when = (t) => { const a = new Date(), b = new Date(t), d = Math.round((new Date(a.getFullYear(), a.getMonth(), a.getDate()) - new Date(b.getFullYear(), b.getMonth(), b.getDate())) / 864e5); return d <= 0 ? 'Today, ' + b.toLocaleTimeString('en-GB', { hour: '2-digit', minute: '2-digit' }) : d === 1 ? 'Yesterday' : d < 7 ? b.toLocaleDateString('en-GB', { weekday: 'long' }) : b.toLocaleDateString('en-GB', { day: 'numeric', month: 'short' }); };
  const first = (p) => text(p).replace(/^\s*In this question you must show all stages of your working\.?\s*/i, '').replace(/^\s*Solutions (?:relying|based)[^.]*\.\s*/i, '').replace(/\\displaystyle/g, '').replace(/\\int(?:_(\{[^}]*\}|\w)\^(\{[^}]*\}|\w))?/g, '\u222b').replace(/\s*\**[[(]\s*\d{1,2}\s*(?:marks?)?\s*[\])]\**/gi, ' ').replace(/\\(?:d?frac)\{([^{}]*)\}\{([^{}]*)\}/g, '$1/$2').replace(/\\[()[\]]|\*\*|\$|\\(?:q?quad|,|dfrac|left|right)/g, ' ').replace(/\\([a-z]+)/gi, '$1').replace(/[{}]/g, '').replace(/\^2/g, '\u00b2').replace(/\^3/g, '\u00b3').replace(/\s+/g, ' ').trim() || (p.q ? 'Screenshot' : 'Just working');
  const state = (p) => (p.mark ? (p.mark.of ? '' : p.mark.say || 'Marked') : p.s.length ? 'Not marked yet' : 'Not started');
  const tail = (p) => `${when(p.at)}${state(p) ? ' · ' + state(p) : ''}${p.sample ? ' · Sample' : ''}`;
  const leaf = (p, own, now) => `<button class="leaf" data-id="${esc(p.id)}"${now ? ' aria-current="true"' : ''}><canvas width="208" height="156"></canvas><span><b>${esc(own ? first(p).slice(0, 60) : tname(p))}</b><small>${now ? 'Open now' : p.key ? 'Lesson, ' + esc(p.lab) : p.set ? `${KIND[setOf(p).kind]}, question ${p.n}` : tail(p)}</small>${p.mark && p.mark.of ? `<em>${p.mark.got}/${p.mark.of}</em>` : ''}</span></button>`;
  const on = (z) => (z.kind === 'lesson' ? when(z.at).replace(/, .*/, '') : when(z.at)); // a lesson has a day, not a time
  const papers = (l) => l.map((z) => `<button class="leaf" data-set="${esc(z.id)}"><span class="stack" data-id="${esc((inSet(z.id)[0] || {}).id || '')}"><canvas width="208" height="156"></canvas></span><span><b>${esc(z.name)}</b><small>${KIND[z.kind]} · ${on(z)}</small>${z.of ? `<em>${z.got}/${z.of}</em>` : ''}</span></button>`).join('');
  // a page as a card. The questions a paper has on one topic share a card, drawn as a stack
  const cards = (l, short) => l.map(({ page: p, set: z, k = 1, go }, i) => { const m = z && k > 1 ? null : p.mark; return `<button class="card${k > 1 ? ' many' : ''}" data-id="${esc(p.id)}" style="--i:${Math.min(i, 9)}"><span class="pic"><canvas width="420" height="520"></canvas>${go ? `<i>${go}</i>` : ''}${m && m.of ? `<em>${m.got}/${m.of}</em>` : ''}</span>${short ? `<small>${p.lab ? esc(p.lab) : 'Question ' + p.n}</small>` : z ? `<b>${esc(z.name === tname(p) ? KIND[z.kind] : z.name)}</b><small>${p.key ? (k > 1 ? plural(k, 'page') : esc(p.lab)) : k > 1 ? plural(k, 'question') : 'Question ' + p.n} · ${on(z)}</small>` : `<b>${esc(first(p).slice(0, 74))}</b><small>${tail(p)}</small>`}</button>`; }).join('');
  const onTopic = (id) => { const l = loose(id), next = l.find((p) => !p.mark && p.s.length) || l.find((p) => !p.mark); return [...l.map((p) => ({ page: p, at: p.at, go: p === next ? (p.s.length ? 'Carry on' : 'Start this') : '' })), ...latest().filter((z) => z.tids.includes(id)).map((z) => { const q = inSet(z.id).filter((p) => p.tid === id); return { page: q[0], set: z, k: q.length, at: z.at }; }).filter((o) => o.page)].sort((a, b) => b.at - a.at); };
  // the page as it looks, ruled lines and all, drawn once for each change
  const shot = async (p) => {
    const hit = shots.get(p.id), key = p.at + p.paper + p.s.length + (p.mark ? 1 : 0); if (hit && hit.key === key) return hit.c;
    const put = () => { bench.className = p.q ? (p.set ? 'qq sat' : 'qq') : ''; bench.innerHTML = p.q ? Q.blocks(p.q) : ''; }; put(); const im = $$('img', bench); if (im.length) { await Promise.all(im.map((i) => i.decode().catch(() => {}))); put(); await Promise.all($$('img', bench).map((i) => i.decode().catch(() => {}))); }
    const qh = p.q ? bench.offsetHeight : 0, s = p.shift ? p.s.map((k) => Ink.make({ ...k, p: k.p.map((v, i) => (i % 3 === 1 ? v + qh : v)) })) : p.s, c = Q.snap({ ...p, s, qh }, bench, 1, [0, 0, 720, 960], 480), x = c.getContext('2d'), k = c.width / 720;
    x.setTransform(k, 0, 0, k, 0, 0); x.globalCompositeOperation = 'multiply'; x.fillStyle = '#ccd3dd'; const top = p.qh || qh || 130, step = p.paper === 'squared' ? 30 : 36; if (/lined|exam|squared/.test(p.paper)) for (let y = top + step; y < 960; y += step) x.fillRect(p.paper === 'exam' ? 44 : 0, y - 1.5, p.paper === 'exam' ? 632 : 720, 1.5); if (p.paper === 'squared') for (let v = step; v < 720; v += step) x.fillRect(v - 1.5, top, 1.5, 960 - top); if (p.paper === 'exam') { x.fillStyle = '#e2e2e2'; x.fillRect(0, 0, 30, 960); x.fillRect(690, 0, 30, 960); }
    shots.set(p.id, { key, c }); return c;
  };
  const develop = async (root) => { for (const b of $$('[data-id]', root).filter((x) => $('canvas', x)).slice(0, 30)) { const p = pages.get(b.dataset.id), c = $('canvas', b); if (!p || !c) continue; const im = await shot(p), x = c.getContext('2d'); x.imageSmoothingQuality = 'high'; x.drawImage(im, 0, 0, c.width, im.height * c.width / im.width); } };

  /* ---------- inside Areté: grades come in, page counts go out, and the logo goes Home ---------- */
  const inside = window.parent !== window; let GR = {}, started = null, visit = 0; const ready = new Promise((r) => { started = r; });
  const tell = (m) => { if (inside) parent.postMessage({ space: 1, ...m }, location.origin); };
  const report = () => tell({ is: 'pages', sets: [...sets.keys()], lessons: Object.fromEntries(Object.entries(sent).filter(([id]) => sets.has(id))), by: Object.fromEntries(Q.topics.map((t) => [t.id, byTopic(t.id).length]).filter((v) => v[1])) });
  addEventListener('message', (e) => { const m = e.data; if (!inside || e.source !== parent || e.origin !== location.origin || !m || !m.arete) return; ready.then(async () => {
    if (m.grades) { GR = m.grades; sky.refresh(); }
    if (m.is === 'paper' && m.set) { addSet(m.set); flush().then((ok) => { if (ok) tell({ is: 'kept', id: m.set.id }); }); report(); if (body.dataset.at === 'sky') { sky.refresh(); books.refresh(); } }
    if (m.is === 'lessons') { lessons(m); report(); if (body.dataset.at === 'sky' && m.sets.length) { sky.refresh(); if (sky.focus) enter(sky.focus); else side(); books.refresh(); } }
    if (m.is === 'open') { const got = cloud.now(true), v = ++visit; if (m.paper && !sets.has(m.paper)) await Promise.race([got, new Promise((r) => setTimeout(r, 8000))]); if (v !== visit) return; } // it may be on its way from another device
    if (m.is === 'open' && m.paper && !sets.has(m.paper)) { goSky(null); toast(`That ${/^l/.test(m.paper) ? 'lesson' : 'paper'} is not in Space. It may have been deleted.`); }
    else if (m.is === 'open') { if (m.paper && sets.has(m.paper)) toSet(m.paper); else if (m.fresh) open(add({ sid: Q.topic(m.fresh).sid, tid: m.fresh })); else if (m.topic) goSky(m.topic); else if (body.dataset.at === 'sky') { sky.run(true); if (sky.focus) leave(); if (mode === 'books') books.refresh(); } else goSky(null); }
    if (m.is === 'away') { visit++; settle(); sky.run(false); }
  }); });

  /* ---------- the star map ---------- */
  let sid = 'maths'; const list = $('#list'), orbit = $('#orbit'), sheets = $('#sheets'), narrow = () => innerWidth <= 820;
  const count = (id) => { const m = byTopic(id), s = m.filter((p) => p.mark && p.mark.of); return { n: m.length, lv: GR[id] ? GR[id].at / 6 : 0, got: s.length ? s.reduce((a, p) => a + p.mark.got, 0) / s.reduce((a, p) => a + p.mark.of, 0) : 0, age: m.length ? (Date.now() - m[0].at) / 864e5 : 0 }; };
  // the list is tucked behind the Find button; the sky makes room for it as it slides in
  let wide = { open: false, from: 0, t: -1e9 }; const opened = () => { const t = Math.min(1, (performance.now() - wide.t) / 520), e = 1 - (1 - t) ** 3; return wide.from + ((wide.open ? 1 : 0) - wide.from) * e; };
  const seek = (on) => { if (on === wide.open) return; wide = { from: opened(), open: on, t: performance.now() }; body.classList.toggle('finding', on); $('#seek1').setAttribute('aria-expanded', on); if (on) { side(); if (matchMedia('(hover:hover)').matches) $('#find').focus({ preventScroll: true }); } else { $('#find').blur(); if ($('#find').value) { $('#find').value = ''; side(); } } sky.poke(); if (mode === 'books') { const slide = (t) => { books.place(); if (t - wide.t < 560) requestAnimationFrame(slide); }; slide(performance.now()); } };
  const sky = Sky($('#stars'), $('#gas'), {
    count, caption: (id) => { const n = [...pages.values()].filter((p) => p.sid === id && real(p)).length; return n ? plural(n, 'page') : ''; }, pick: (id) => enter(id), subject(id, press) { sid = id; if (press) sky.show(id, 1300); side(); },
    room: () => { const W = innerWidth, H = innerHeight, o = opened(); return narrow() ? { l: 8, t: 76, r: W - 8, b: H - 20 - (H * 0.44 - 20) * o } : { l: 24, t: 92, r: W - 24 - 390 * o, b: H - 24 }; },
    anchor: () => (narrow() ? [innerWidth / 2, 72 + innerHeight * 0.12] : [innerWidth * 0.19, innerHeight * 0.38]),
    tethers: () => (narrow() ? [] : $$('.card', sheets).slice(0, 12).map((c) => { const r = c.getBoundingClientRect(); return [r.left + 4, r.top + Math.min(90, r.height / 3)]; }).filter((t) => t[1] > 60 && t[1] < innerHeight))
  });
  const enter = (id, ms) => { // into a star: every page on that topic. With the books out, its book turns to it
    if (mode === 'books') { const k = Q.topic(id).sid; seek(false); $('#toast').hidden = true; sid = k; books.go(k, { v: 'topic', id }); return; }
    const t = Q.topic(id), ps = byTopic(id), c = count(id), A = narrow() ? null : innerHeight * 0.38 + Math.min(innerWidth, innerHeight) * 0.24; sid = t.sid; seek(false); body.classList.add('in'); $('#toast').hidden = true; sky.into(id, ms);
    orbit.style.setProperty('--c', t.color); $('#hero').style.top = A ? A + 'px' : '';
    $('#hero').innerHTML = `<h2>${esc(t.name)}</h2><p>${[esc(t.group), GR[t.id] ? 'Grade ' + GR[t.id].g : '', ps.length ? plural(ps.length, 'page') : 'No pages yet', c.got ? Math.round(c.got * 100) + '% of marks' : ''].filter(Boolean).join(' · ')}</p><div class="acts"><button class="go" data-new="${t.id}">New page</button>${inside ? `<button class="ghost" data-topic="${t.id}">Practise</button>` : ''}<button class="ghost" data-back>All stars</button></div>`;
    sheets.innerHTML = cards(onTopic(id)) || `<div class="empty"><b>Nothing here yet.</b><p>Start a page on ${esc(t.name)}, or finish a paper with it in.</p></div>`;
    sheets.scrollTop = 0; orbit.hidden = true; void orbit.offsetWidth; orbit.hidden = false; subs(); develop(sheets);
  };
  const leave = (ms = 1000) => { body.classList.remove('in'); orbit.hidden = true; sky.show(sid, ms); side(); };
  const subs = () => { if (mode === 'books') return; body.classList.toggle('one', !!sid); $('#subs').innerHTML = [{ id: '', name: 'All' }, ...SUBJECTS].map((x) => `<button data-sub="${x.id}" aria-pressed="${x.id === (sid || '')}">${esc(x.name)}</button>`).join(''); };
  const isPaper = (z) => z.kind !== 'lesson', group = (name, l, gap) => (l.length ? `<div class="grp"${gap ? ' style="padding-top:22px"' : ''}>${name}</div>${papers(l)}` : '');
  const side = () => {
    const q = $('#find').value.trim().toLowerCase(), every = [...pages.values()], some = SUBJECTS.filter((x) => !sid || x.id === sid); let h = '';
    if (q) {
      const ts = Q.topics.filter((t) => (t.name + ' ' + t.group + ' ' + t.code).toLowerCase().includes(q)), ps = newest(every.filter((p) => (text(p) + ' ' + tname(p)).toLowerCase().includes(q))), zs = latest().filter((z) => (z.name + ' ' + KIND[z.kind] + ' ' + z.tids.map((t) => tname({ tid: t })).join(' ')).toLowerCase().includes(q));
      sky.find(new Set([...ts.map((t) => t.id), ...ps.map((p) => p.tid)])); h = (ts.length ? '<div class="grp">Topics</div>' : '') + ts.slice(0, 12).map(row).join('') + (ps.some((p) => !p.set) ? '<div class="grp">Pages</div>' : '') + ps.filter((p) => !p.set).slice(0, 12).map((p) => leaf(p)).join('') + group('Papers', zs.filter(isPaper).slice(0, 8)) + group('Lessons', zs.filter((z) => !isPaper(z)).slice(0, 8)) || '<p class="none">Nothing called that yet.</p>';
    } else {
      sky.find(null); const ps = newest(every.filter((p) => !p.set && (!sid || p.sid === sid))), zs = latest().filter((z) => !sid || z.sid === sid); let g = '';
      h = `<div class="top"><div><h2>Latest pages</h2></div></div>${ps.slice(0, 5).map((p) => leaf(p)).join('') || '<p class="none">No pages yet. Pick a topic to start one.</p>'}${group('Lessons', zs.filter((z) => !isPaper(z)).slice(0, 5), 1)}${group('Papers', zs.filter(isPaper).slice(0, 5), 1)}`;
      h += '<div class="grp" style="padding-top:22px">Every topic</div>' + some.map((s) => s.topics.map((t) => { const k = t.group !== g ? `<div class="grp">${esc(t.group)}</div>` : ''; g = t.group; return k + row(t); }).join('')).join('');
    }
    list.innerHTML = h; list.scrollTop = 0; subs(); develop(list);
  };
  const row = (t) => { const n = byTopic(t.id).length; return `<button class="item" data-t="${t.id}"><span>${esc(t.name)}</span><small>${n ? plural(n, 'page') : ''}</small></button>`; };
  const goSky = (id) => { // out of the page, through its own star, to the whole constellation
    const p = ink.page; endReplay(); $('#clip').hidden = $('#toast').hidden = true; ink.deselect(); closePop(); flush(); $('#lens').hidden = true; body.dataset.at = 'sky'; $('#find').value = ''; sid = p.sid;
    sky.refresh(); sky.run(true); report();
    if (mode === 'books') { if (!books.open || typeof id === 'string') sid = null; sky.show(null, 0); side(); books.show(); if (typeof id === 'string') enter(id); return; }
    if (typeof id === 'string') { enter(id, 0); return; } if (id === null) { sid = null; body.classList.remove('in'); orbit.hidden = true; sky.show(null, 0); side(); return; }
    if (Q.topic(p.tid)) { sky.into(p.tid, 0); leave(1500); } else { sky.show(null, 0); leave(1500); }
  };

  /* ---------- the same things as three books ---------- */
  let mode = pref.get('mode', 'stars') === 'books' ? 'books' : 'stars'; const books = Books($('#books'), {
    esc, plural, inside, develop, spots: () => sky.spots(), badge: (z) => (z.kind === 'lesson' ? '<b class="rk pgi"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3.5 5h17v11h-17zM8 20l2-4M16 20l-2-4M7.500 9h6M7.500 12h9"/></svg></b>' : z.place ? `<b class="rk num">P${z.place}</b>` : grade(z.grade)), grade: (g) => grade(g), when: (t) => when(t).replace(/, .*/, '').replace(/^(Today|Yesterday)$/, (d) => d.toLowerCase()),
    subject: (k) => { const l = [...pages.values()].filter((p) => p.sid === k && real(p)); return { name: SUBJECTS.find((x) => x.id === k).name, pages: l.length, papers: latest().filter((z) => z.sid === k && isPaper(z)).length, lessons: latest().filter((z) => z.sid === k && !isPaper(z)).length }; },
    items: (k, kind) => [...(kind && kind !== 'note' ? [] : newest([...pages.values()].filter((p) => p.sid === k && !p.set)).map((p) => ({ id: p.id, at: p.at, name: first(p).slice(0, 70), topic: tname(p), sample: p.sample, end: p.mark && p.mark.of ? `${p.mark.got}/${p.mark.of}` : '' }))), ...latest().filter((z) => z.sid === k && (!kind || z.kind === kind))].sort((a, b) => b.at - a.at),
    topics: (k) => { const l = SUBJECTS.find((x) => x.id === k).topics.map((t) => ({ ...t, n: byTopic(t.id).length, g: GR[t.id] && GR[t.id].g })), on = l.filter((t) => t.n).sort((a, b) => b.n - a.n), out = on.length ? [{ sec: 'Written on' }, ...on] : []; let g = ''; l.filter((t) => !t.n).forEach((t) => { if (t.group !== g) out.push({ sec: g = t.group }); out.push(t); }); return out; },
    topic: (id) => ({ ...Q.topic(id), g: GR[id] && GR[id].g, n: byTopic(id).length, cards: onTopic(id) }),
    set: (id) => (sets.has(id) ? { ...sets.get(id), pages: inSet(id).map((p) => ({ ...p, topic: tname(p), name: first(p).slice(0, 60) })) } : null), cards: (l, short) => cards(l, short),
    changed() { if (mode !== 'books') return; const o = books.open; sid = o || null; body.classList.toggle('inbook', !!o); $('#unbook b').textContent = o ? books.name : ''; if (wide.open) side(); }
  });
  const grade = (g) => `<b class="rk" data-g="${esc(g || '')}">${esc(g || '')}</b>`;
  const setMode = (m) => {
    mode = m; body.dataset.mode = m; $$('[data-mode]', $('#mode')).forEach((b) => b.setAttribute('aria-pressed', b.dataset.mode === m)); seek(false); $('#toast').hidden = true;
    if (body.dataset.at !== 'sky') return; body.classList.remove('in', 'inbook', 'one'); orbit.hidden = true; const was = sid; sid = null; sky.show(m === 'books' ? null : (sid = was), 900); if (m === 'books') books.show(); else { books.hide(); side(); }
  };
  const toSet = (id) => { const z = sets.get(id); if (!z) return; if (mode !== 'books') setMode('books'); if (body.dataset.at !== 'sky') goSky(null); seek(false); books.go(z.sid, { v: 'set', id }); };
  const toLesson = (p) => { const [part, q] = p.key.split('.'); flush(); tell({ is: 'lesson', id: setOf(p).lesson, part: +part, q: q === undefined ? -1 : +q }); };
  const binSet = (id) => { const z = sets.get(id), l = inSet(id); sets.delete(id); dirty.add(id); l.forEach((p) => { pages.delete(p.id); dirty.add(p.id); }); flush(); report(); sky.refresh(); books.back(); toast('Paper deleted.', [['Undo', () => { sets.set(id, z); dirty.add(id); l.forEach((p) => { pages.set(p.id, p); dirty.add(p.id); }); flush(); report(); sky.refresh(); toSet(id); }]]); };
  $('#mode').onclick = (e) => { const b = e.target.closest('[data-mode]'); if (b && b.dataset.mode !== mode) { pref.set('mode', b.dataset.mode); setMode(b.dataset.mode); } }; $('#unbook').onclick = () => books.back();
  $('#toSky').onclick = () => goSky(); $('#toPage').onclick = () => { if (inside) { tell({ is: 'home' }); return; } const p = pages.get(ink.page.id); open(p || newest([...pages.values()])[0] || add({}), true); };
  $('#subs').onclick = (e) => { const b = e.target.closest('[data-sub]'); if (!b) return; sid = b.dataset.sub || null; $('#find').value = ''; leave(1300); };
  $('#find').oninput = side; $('#seek1').onclick = () => seek(!wide.open); $('#shut').onclick = (e) => { e.preventDefault(); seek(false); $('#seek1').focus({ preventScroll: true }); };
  $('#find').onkeydown = (e) => { if (e.key === 'Escape') { e.preventDefault(); seek(false); $('#stars').focus(); } else if (e.key === 'Enter') { const b = list.querySelector('.item,[data-id]'); if (b && $('#find').value.trim()) b.click(); } };
  $('#newSky').onclick = () => { const f = sky.focus; const t = f || (mode === 'books' && books.open && books.at.v === 'topic' ? books.at.id : null); open(add({ sid: t ? Q.topic(t).sid : sid || 'maths', tid: t })); };
  $('#sky').addEventListener('click', (e) => {
    const a = e.target.closest('[data-id]'), t = e.target.closest('[data-t]'), n = e.target.closest('[data-new]');
    const z = e.target.closest('[data-set]'), bin = e.target.closest('[data-bin]');
    const les = e.target.closest('[data-lesson]'); if (les) { tell({ is: 'lesson', id: les.dataset.lesson, part: -1 }); return; }
    if (z) toSet(z.dataset.set); else if (bin) binSet(bin.dataset.bin); else if (a) open(pages.get(a.dataset.id), true); else if (n) open(add({ sid: Q.topic(n.dataset.new).sid, tid: n.dataset.new })); else if (e.target.closest('[data-topic]')) tell({ is: 'topic', id: e.target.closest('[data-topic]').dataset.topic }); else if (e.target.closest('[data-back]')) leave(); else if (t) enter(t.dataset.t);
  });

  /* ---------- while writing: the other pages on this topic ---------- */
  const hubPop = () => {
    const p = ink.page, t = Q.topic(p.tid); if (!t) { topicPop(); return; } const ps = byTopic(t.id);
    showPop(`<div class="top"><h2>${esc(t.name)}</h2><button class="ghost" id="other">Change topic</button></div><div id="mine">${ps.map((x) => leaf(x, true, x.id === p.id)).join('') || '<p class="none">This is your first page on it.</p>'}</div><div class="acts"><button class="go" id="more">New page</button><button class="ghost" id="its">See its star</button></div>`, $('#topic'), 'left'); pop.classList.add('hub');
    develop(pop); $('#other').onclick = topicPop; $('#its').onclick = () => goSky(t.id); $('#more').onclick = () => { open(add({ sid: t.sid, tid: t.id })); };
    $('#mine').onclick = (e) => { const b = e.target.closest('[data-id]'); if (b && b.dataset.id !== p.id) open(pages.get(b.dataset.id), true); else if (b) closePop(); };
  };

  /* ---------- the calculator, beside the page ---------- */
  const calc = (on) => {
    const c = $('#calc'); if (on && !$('iframe', c)) { const f = document.createElement('iframe'); f.title = 'fx-CG100'; f.src = '../cg100-new/index.html#paper'; c.append(f); } // loaded the first time you want it
    c.hidden = !on; body.classList.toggle('calc', on); $('#calcb').setAttribute('aria-expanded', on); closePop(); if (on) $('iframe', c).focus({ preventScroll: true }); else if (c.contains(document.activeElement)) $('#calcb').focus({ preventScroll: true });
  };
  $('#calcb').onclick = () => calc($('#calc').hidden); $('#calcx').onclick = () => calc(false);
  addEventListener('message', (e) => { const f = $('#calc iframe'); if (f && e.source === f.contentWindow && e.origin === location.origin && e.data === 'arete:close-calculator') calc(false); });

  /* ---------- a copy of everything, saved as a file (copies.js) ---------- */
  const copies = Copies({ cloud: () => cloud, $, icon, plural, pages, sets, pref, toast, showPop, closePop, pop, real, shut: (z) => z in KIND, text,
    async took(list) { // each thing in the file: put in if it isn't here, or if the one in the file is newer
      let n = 0; list.sets.forEach((z) => { if (!sets.has(z.id)) { sets.set(z.id, z); dirty.add(z.id); } });
      list.pages.forEach((p) => { const was = pages.get(p.id); if (was && was.at >= p.at) return; if (p.set && !sets.has(p.set)) { delete p.set; delete p.key; } pages.set(p.id, p); shots.delete(p.id); dirty.add(p.id); if (real(p)) n++; });
      const ok = await flush(); report(); sky.refresh(); side(); if (mode === 'books') books.refresh(); return ok ? n : -1;
    } });

  /* ---------- the same on every device (cloud.js) ---------- */
  const writing = () => body.dataset.at === 'write' && ink.page;
  cloud = Cloud({
    pages, sets, pref, clean: copies, flush, worth: (o) => !!(o.kind || o.q || o.s.length || o.mark || o.set), busy: (id) => writing() && ink.page.id === id && (ink.busy || !!rp),
    touch: (ids) => ids.forEach((id) => { dirty.add(id); shots.delete(id); }),
    show(ids, gone) { // these pages came in, and those were deleted on another device
      report(); copies.nudge(); const p = ink.page;
      if (writing()) {
        const lost = gone.find((x) => x.id === p.id); if (ids.includes(p.id)) { ink.forget(); dress(); if (p.shift) { p.s = ink.shift(-1e9, p.qh); delete p.shift; } ink.refresh(); buttons(); } else if (!lost) label();
        if (lost) { const next = newest([...pages.values()])[0]; if (next) open(next, true); else open(add({}), true); toast('That page was deleted on another device.', [['Keep it', () => { pages.set(p.id, p); open(p); }]], 12000); }
        return;
      }
      sky.refresh(); if (mode === 'books') books.refresh(); else if (sky.focus) { sheets.innerHTML = cards(onTopic(sky.focus)) || sheets.innerHTML; develop(sheets); }
      const y = list.scrollTop; side(); list.scrollTop = y;
    }
  });
  let tried = 0; setInterval(() => { if (document.hidden || inside && !parent.document.querySelector('#space.on') || /^(setup|other)$/.test(cloud.state) && Date.now() - tried < 300000) return; tried = Date.now(); cloud.now(); }, 30000);
  addEventListener('online', () => cloud.now(true));

  /* ---------- keys ---------- */
  document.addEventListener('keydown', (e) => {
    if (/^(INPUT|TEXTAREA)$/.test(e.target.tagName)) return; const k = e.key.toLowerCase(), cmd = e.metaKey || e.ctrlKey;
    if (body.dataset.at === 'sky') { if (k === '/' && !sky.focus) { e.preventDefault(); seek(true); } else if (k === 'escape') { if (wide.open) seek(false); else if (mode === 'books' && books.back()) return; else if (sky.focus) leave(); else $('#toPage').click(); } return; }
    if (cmd && k === 'z') { e.preventDefault(); if (e.shiftKey) ink.redo(); else ink.undo(); buttons(); }
    else if (cmd && k === 'y') { e.preventDefault(); ink.redo(); buttons(); }
    else if (cmd && k === 'c' && !String(getSelection())) { e.preventDefault(); $('#copy').click(); }
    else if (cmd || e.altKey) return;
    else if (k === 'escape') { if (rp) endReplay(); else if (!$('#calc').hidden) calc(false); else if (!pop.hidden || ink.selection) { ink.deselect(); closePop(); } else goSky(); }
    else if ((k === 'backspace' || k === 'delete') && ink.selection) { ink.remove(); buttons(); }
    else if ({ p: 1, h: 1, e: 1, l: 1 }[k]) setTool({ p: 'pen', h: 'hl', e: 'rub', l: 'lasso' }[k]);
    else if (k === 'n') $('#new').click(); else if (k === 'arrowleft') step(-1); else if (k === 'arrowright') step(1);
  });

  /* ---------- start ---------- */
  (async () => {
    db = await openDb(); let had = [];
    if (db) had = await new Promise((ok) => { const r = db.transaction('pages').objectStore('pages').getAll(); r.onsuccess = () => ok(r.result); r.onerror = () => ok([]); });
    had.forEach((p) => (p.kind ? sets : pages).set(p.id, p));
    if (!pref.get('sorted')) { sets.forEach((z) => { if (z.sig) sent[z.id] = z.sig; }); pages.forEach((p) => { if (p.key && !p.own && p.s.length) { p.s.forEach((k) => { k.dv = k.dv || me; }); dirty.add(p.id); } }); pref.set('sent', sent); pref.set('sorted', true); } // lessons copied here before Space synced: this device's
    setMode(mode); await Promise.race([Promise.all(['20px KaTeX_Main', 'italic 20px KaTeX_Math', '20px KaTeX_Size1', '20px KaTeX_Size2', '20px "DM Sans"', '20px Bricolage', '20px Plex', 'italic 20px Instrument'].map((f) => document.fonts.load(f))), new Promise((r) => setTimeout(r, 2500))]).catch(() => {});
    if (!db) unsaved(); open(pages.get(pref.get('last')) || newest([...pages.values()])[0] || add({}), true); flush();
    if (inside) { body.classList.add('inside'); goSky(null); started(); tell({ is: 'ready' }); } else if (location.hash === '#sky') goSky(null); cloud.begin();
  })();
  window.NB = { cloud, ink, flush, pages, sets, open, goSky, arrive, sky, enter, books, toSet, addSet }; // for testing
})();

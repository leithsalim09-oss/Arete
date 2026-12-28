/* What goes to Space. Every paper you finish (Qualifying, Race sim and Mocks) is copied at the moment it is handed in, with the questions,
   your handwriting and the marks, and sent over (v4/space.js, V.toSpace). Lessons go over when Space opens, if anything in them changed
   (V.lessonsForSpace). The papers and lessons themselves are untouched. */
(function () {
  const A = window.A, V = A.v4, esc = A.esc, X = A.rkx, R = () => A.ui.rk, mins = (ms) => Math.max(1, Math.round(ms / 60000));

  /* ---------- a question as a piece of exam paper ---------- */
  let bench = null; const away = () => { if (!bench) { bench = document.createElement('div'); bench.className = 'paper'; bench.inert = true; bench.setAttribute('aria-hidden', 'true'); bench.style.cssText = 'position:fixed;left:-9999px;top:0;width:640px;visibility:hidden;pointer-events:none'; document.body.append(bench); } return bench; };
  const breaks = (el) => { // a new line in the text is a new line on the paper
    const w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT), l = []; while (w.nextNode()) if (w.currentNode.data.includes('\n') && !w.currentNode.parentNode.closest('.katex')) l.push(w.currentNode);
    l.forEach((n) => { const block = (z) => z && z.nodeType === 1 && z.matches('.q-equation,.qtab'); let t = n.data; if (block(n.previousSibling)) t = t.replace(/^\n+/, ''); if (block(n.nextSibling)) t = t.replace(/\n+$/, ''); const f = document.createDocumentFragment(); t.split('\n').forEach((s, i) => { if (i) f.append(document.createElement('br')); f.append(s); }); n.replaceWith(f); });
  };
  const LOOK = ['fill', 'stroke', 'stroke-width', 'stroke-dasharray', 'opacity', 'font-family', 'font-size', 'font-weight', 'font-style', 'text-anchor', 'dominant-baseline'];
  const drawn = async (svg, onDark) => { // a diagram, drawn once as a black on white picture
    const c = svg.cloneNode(true), a = [svg, ...svg.querySelectorAll('*')], b = [c, ...c.querySelectorAll('*')], box = svg.viewBox.baseVal, dark = onDark || getComputedStyle(svg).filter !== 'none', W = box && box.width ? box.width : svg.clientWidth || 360, H = box && box.height ? box.height : svg.clientHeight || 240, k = Math.min(3, 1200 / W);
    a.forEach((n, i) => { const s = getComputedStyle(n); LOOK.forEach((p) => { const v = s.getPropertyValue(p); if (v) b[i].style.setProperty(p, v); }); }); c.removeAttribute('class'); c.style.filter = 'none'; c.style.width = c.style.height = c.style.maxWidth = c.style.maxHeight = ''; c.setAttribute('xmlns', 'http://www.w3.org/2000/svg'); c.setAttribute('width', W * k); c.setAttribute('height', H * k);
    const im = new Image(); im.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(new XMLSerializer().serializeToString(c)); await im.decode(); const v = document.createElement('canvas'); v.width = W * k; v.height = H * k; const x = v.getContext('2d'); x.fillStyle = dark ? '#000' : '#fff'; x.fillRect(0, 0, v.width, v.height); x.drawImage(im, 0, 0, v.width, v.height);
    if (dark) { const d = x.getImageData(0, 0, v.width, v.height), p = d.data; for (let i = 0; i < p.length; i += 4) { const g = 255 - (p[i] * 0.3 + p[i + 1] * 0.59 + p[i + 2] * 0.11); p[i] = p[i + 1] = p[i + 2] = g; } x.putImageData(d, 0, 0); }
    return v;
  };
  const picture = async (svg, onDark) => { const v = await drawn(svg, onDark), box = svg.viewBox.baseVal, w = Math.round(Math.min(600, Math.max(box && box.width ? box.width : svg.clientWidth || 360, 340))); return `<div class="figs"><img src="${v.toDataURL('image/png')}" width="${w}" height="${Math.round(w * v.height / v.width)}" alt="Diagram"></div>`; };
  const block = async (q, picked) => {
    const m = (s) => A.questionMath(q.subjectId === 'maths' ? A.stripMarks(s).replace(/ {3,}/g, ' \u2001 ') : A.stripMarks(s), q.subjectId), mk = (n) => `<b class="mk">(${n})</b>`, parts = q.parts || [], worth = (p) => (p.scheme || []).reduce((a, r) => a + (/^ALT\b/i.test(r[0] || '') ? 0 : A.qx.rowMarks(r)), 0), d = document.createElement('div');
    d.innerHTML = `<p${q.subjectId === 'econ' && /.{76}/.test(q.q) ? ' class="ext"' : ''}>${m(q.q)}${parts.length ? '' : mk(A.qMarks(q))}</p>${q.diagram ? A.diagramHtml(q.diagram) : ''}${A.codeHtml ? A.codeHtml(q.code) : ''}${(q.options || []).map((o, i) => `<div class="part"><b>${'ABCDEFGH'[i]}</b><div>${m(o)}${picked === i ? ' <b>(your answer)</b>' : ''}</div></div>`).join('')}${parts.map((p) => `<div class="part"><b>(${esc(p.label)})</b><div>${m(p.q)}${mk(worth(p))}</div></div>`).join('')}`;
    if (q.diagram && q.diagram.type !== 'svg') d.querySelectorAll('.dia').forEach((f) => f.classList.add('ed-dark'));
    away().append(d);
    try {
      if (A.typesetNow) await A.typesetNow(d); breaks(d);
      for (const f of d.querySelectorAll('.dia')) { const s = f.querySelector('svg'); f.outerHTML = s ? await picture(s).catch(() => '<p>[The diagram could not be copied]</p>') : ''; }
      return { k: 'h', v: d.innerHTML, t: [q.q, ...parts.map((p) => `(${p.label}) ${p.q}`)].join('\n') };
    } finally { d.remove(); }
  };
  // the question set just as it is on the screen, for when you have written on it: the writing is kept beside the words it was put on (over.js)
  const face = async (html) => {
    const d = document.createElement('div'); d.innerHTML = html; away().append(d);
    try {
      if (A.typesetNow) await A.typesetNow(d); d.querySelectorAll('.katex-mathml').forEach((x) => x.remove());
      d.querySelectorAll('button').forEach((b) => { const n = document.createElement('div'); n.className = b.className; n.append(...b.childNodes); const say = b.matches('.aq-opt.on') && n.querySelector('span'); if (say) say.insertAdjacentHTML('beforeend', ' <b>(your answer)</b>'); b.replaceWith(n); }); // a copy leaves buttons out, and the answers to pick from are buttons
      for (const s of [...d.querySelectorAll('svg')]) if (!s.closest('.katex') && s.getBoundingClientRect().width >= 90) { const f = s.closest('.dia') || s; f.outerHTML = await picture(s).catch(() => '<p>[The diagram could not be copied]</p>'); }
      return `<div class="paper face">${d.innerHTML}</div>`;
    } finally { d.remove(); }
  };
  V.face = (q, picked) => (q.type === 'mcq' && A.aqa ? A.aqa.question(q, null, { pick: picked }) : V.question(q, 1));
  // as a picture for a page in Space, which sets its own type and would move the words from under the writing
  const written1 = async (html, over, t) => { const c = await window.COPY.picture([{ html, over }], true), k = c.width / 720, o = document.createElement('canvas'); o.width = Math.round(632 * k); o.height = Math.round(c.height - 14 * k); o.getContext('2d').drawImage(c, -44 * k, -14 * k); return { k: 'i', v: o.toDataURL('image/png'), w: 632, h: Math.round(o.height / k), t }; };
  // its mark scheme, with what you got
  const marking = async (q, ticks) => {
    const d = document.createElement('div'); d.innerHTML = A.qRows(q).map((r, i) => `<p class="${A.qx.rowMarks(r) ? (ticks[i] ? 'yes' : 'no') : ''}">${q.type === 'self' ? '' : `<b>${esc(r[0])}</b> `}${r[2] ? `(${esc(r[2])}) ` : ''}${A.questionMath(r[1], q.subjectId)}</p>`).join('');
    away().append(d); try { if (A.typesetNow) await A.typesetNow(d); breaks(d); return d.innerHTML; } finally { d.remove(); }
  };
  // the question bank for the Questions window in Space (space/windows.js): what a topic has, and one question set as exam paper with its answer.
  // Unseen papers and the stretch set are kept in files of their own, so they are never in here
  V.bankFor = (tid) => A.state.questions.filter((q) => q.topicId === tid && !q.partOf && (q.style === 'exam' || q.type === 'mcq')).sort((a, b) => A.qRating(a) - A.qRating(b)).map((q) => ({ id: q.id, marks: A.qMarks(q), kind: q.subjectId === 'econ' ? (q.type === 'mcq' ? 'Multiple choice' : A.qMarks(q) + ' marks') : A.rankOf(A.qRating(q)) }));
  V.bankQuestion = async (id) => { const q = A.state.questions.find((x) => x.id === id); if (!q) return null; const b = await block(q); return { ...b, scheme: (await marking(q, [])).replace(/<p class="no">/g, '<p>'), marks: A.qMarks(q) }; };
  // the app's ink is on a page 1000 wide; a page in Space is 720, less its margins
  const ink = (S) => { let t = 0; return (S || []).filter((s) => s.length).map((s) => { const d = 60 + s.length * 9, k = { k: 'p', c: 'ink', w: 2.6, t, d, p: s.flatMap(([x, y, p]) => [x * 0.632 + 44, y * 0.632 + 14, p]) }; t += d + 160; return k; }); };
  const page = async (o) => ({ tid: o.q.topicId, q: [o.over && o.over.length ? await written1(await face(V.face(o.q, o.picked)), o.over, [o.q.q, ...(o.q.parts || []).map((p) => `(${p.label}) ${p.q}`)].join('\n')) : await block(o.q, o.picked)], s: ink(o.ink), mark: { t: '', h: await marking(o.q, o.ticks), got: A.earned(o.q, o.ticks), of: A.qMarks(o.q) }, ...(o.lab ? { lab: o.lab } : {}) });
  /* A paper waits in a small store of its own (IndexedDB, 'arete-outbox') from the moment it is marked until Space says it has it. So it still
     gets there if the app is closed, or loads a new version, half way through the copying. */
  const box = (mode, f) => new Promise((ok, no) => {
    const r = indexedDB.open('arete-outbox', 1); r.onupgradeneeded = () => r.result.createObjectStore('papers', { keyPath: 'id' }); r.onerror = () => no(r.error);
    r.onsuccess = () => { const d = r.result, t = d.transaction('papers', mode), q = f(t.objectStore('papers')); t.oncomplete = () => { d.close(); ok(q.result); }; t.onabort = t.onerror = () => { d.close(); no(t.error); }; };
  });
  const holds = new Set(), settled = A.saveSettled; // a reload waits for A.saveSettled, so it waits for a paper to be put in the box too
  A.saveSettled = () => Promise.all([settled(), Promise.race([Promise.allSettled([...holds]), new Promise((ok) => setTimeout(ok, 4000))])]);
  const post = (get) => { // get: the paper, or a promise of it
    const put = Promise.resolve(get).then(async (o) => { const job = JSON.parse(JSON.stringify(o)); await box('readwrite', (s) => s.put(job)).catch((e) => console.warn('This paper could not wait for Space.', e)); return job; });
    holds.add(put); put.catch(() => {}).then(() => holds.delete(put)); return put.then((job) => send(job.z, job.list)).catch(fail);
  };
  V.keepPaper = post; // claim and defend laps (climb.js) go over the same way
  V.arrived = (id) => { box('readwrite', (s) => s.delete(id)).catch(() => {}); };
  let sweep = null; // whatever was left waiting the last time the app was open
  V.unsent = () => sweep || (sweep = box('readonly', (s) => s.getAll()).then(async (l) => { for (const o of l) await send(o.z, o.list).catch(fail); }).catch(() => {}));
  addEventListener('load', () => setTimeout(V.unsent, 3000));

  const send = async (z, list) => {
    const pages = []; for (const o of list) pages.push(await page(o)); if (!pages.length) return;
    V.toSpace({ ...z, got: pages.reduce((a, p) => a + p.mark.got, 0), of: pages.reduce((a, p) => a + p.mark.of, 0), pages });
  };
  const fail = (e) => { console.warn('This paper did not reach Space.', e); A.toast('This paper could not be copied into Space.'); };

  /* ---------- lessons: a page for each part your teacher taught and one for each question, with your writing and how it went ---------- */
  const PENS = { blue: 'ink', black: 'black', red: 'red', green: 'green' };
  const near = (x, y, r, w) => { for (let i = 0; i < r.length; i += 3) { const a = r[i], b = r[i + 1], c = i + 3 < r.length ? r[i + 3] : a, d = i + 3 < r.length ? r[i + 4] : b, L = (c - a) ** 2 + (d - b) ** 2, u = L ? Math.max(0, Math.min(1, ((x - a) * (c - a) + (y - b) * (d - b)) / L)) : 0; if (Math.hypot(x - a - u * (c - a), y - b - u * (d - b)) < w) return true; } return false; };
  // the ink left on a whiteboard, as plain strokes [x, y, ...], once the wiping and rubbing out are done
  const dry = (S) => {
    let out = [];
    S.forEach((s) => {
      if (s.c === 'wipe') { out = []; return; } if (s.c !== 'rub') { out.push({ c: s.c, p: s.p.filter((_, i) => i % 3 < 2) }); return; }
      out = out.flatMap((k) => { const bits = [[]]; for (let i = 0; i < k.p.length; i += 2) { if (near(k.p[i], k.p[i + 1], s.p, 24)) { if (bits[bits.length - 1].length) bits.push([]); } else bits[bits.length - 1].push(k.p[i], k.p[i + 1]); } return bits.filter((b) => b.length).map((p) => ({ c: k.c, p })); });
    }); return out;
  };
  // writing on a whiteboard, moved from the writing space there to a page here. Notes over your teacher's own words stay in the lesson
  const lift = (S, area, lay) => {
    let l = dry(S || []); const mid = (k, o) => { let a = 1e9, b = -1e9; for (let i = o; i < k.p.length; i += 2) { a = Math.min(a, k.p[i]); b = Math.max(b, k.p[i]); } return (a + b) / 2; };
    if (area) l = l.filter((k) => mid(k, 0) > area[0] - 20 && mid(k, 1) > area[1] - 20); else if (lay === 'split') l = l.filter((k) => mid(k, 0) > 500); if (!l.length) return [];
    const least = (o) => l.reduce((m, k) => k.p.reduce((n, v, i) => (i % 2 === o ? Math.min(n, v) : n), m), 1e9), [x, y, w] = area || [Math.min(least(0) - 10, lay === 'split' ? 520 : 40), least(1) - 14, lay === 'split' ? 450 : 920], z = 632 / w; let t = 0;
    return l.map((k) => { const p = [], d = 60 + k.p.length * 5; for (let i = 0; i < k.p.length; i += 2) p.push(Math.max(8, Math.min(712, (k.p[i] - x) * z + 44)), Math.max(2, (k.p[i + 1] - y) * z + 6), 0.5); const o = { k: 'p', c: PENS[k.c] || 'ink', w: 2.8, t, d, p }; t += d + 160; return o; });
  };
  const LAYS = ['split', 'stack', 'page', 'turn'];
  const written = (b, i, j) => { // a question can have been written on in more than one layout: one lot goes under the other
    const lots = [ink(b.pads[i + '.' + j]), ...LAYS.map((y) => { const k = ['wb', i, j, y].join('.'); return lift(b.pads[k], (b.area || {})[k], y); })].filter((l) => l.length); let down = 0, t = 0;
    return lots.flatMap((l) => { const at = down, from = t; l.forEach((k) => { for (let n = 1; n < k.p.length; n += 3) { k.p[n] += at; down = Math.max(down, k.p[n] + 24); } k.t += from; t = Math.max(t, k.t + k.d + 160); }); return l; });
  };
  const flat = async (html) => { // ready for a page: headings a size down, maths without the hidden copy for screen readers, diagrams as black on white pictures
    const d = document.createElement('div'); d.innerHTML = html.replace(/<(\/?)h2>/g, '<$1h4>'); d.querySelectorAll('.katex-mathml').forEach((x) => x.remove()); d.querySelectorAll('ul>li').forEach((x) => x.prepend('\u2022 ')); away().append(d);
    try { for (const f of d.querySelectorAll('.dg8')) { const s = f.querySelector('svg'); f.outerHTML = s ? await picture(s, true).catch(() => '<p>[The diagram could not be copied]</p>') : ''; } return d.innerHTML; } finally { d.remove(); }
  };
  const words = (o) => [o.heading, ...(o.text || []), ...(o.list || []), ...(o.q || []), ...(o.parts || []).map((p) => p.q)].filter(Boolean).join('\n');
  const asPages = async (l, b) => {
    const { block: slide, ask, after, work, MARKS } = V.lessonBits, m = A.taught.me(l), pages = [], tid = (a) => { const t = A.taught.topicOf(l, a) || A.taught.topicOf(l); return t ? t.id : null; };
    for (const [i, p] of l.parts.entries()) {
      if (p.teach.length || !p.ask.length) pages.push({ key: i + '', lab: p.name, tid: tid(p.ask[0]), q: [{ k: 'h', v: await flat(`<h3>${esc(p.title || p.name)}</h3>${p.teach.map(slide).join('')}`), t: [p.title || p.name, ...p.teach.map(words)].join('\n') }], s: written(b, i, 'n'), mark: null });
      for (const [j, a] of p.ask.entries()) {
        const k = i + '.' + j, say = (MARKS.find((x) => x[0] === m.marks[k]) || [])[1];
        pages.push({ key: k, lab: p.name + (p.ask.length > 1 ? ', question ' + (j + 1) : ', question'), tid: tid(a), q: [((b.over || {})[k] || []).length ? await written1(await flat(ask(l, i, j) + after(l, i, j)), b.over[k], words(a) || p.name) : { k: 'h', v: await flat(ask(l, i, j) + after(l, i, j)), t: words(a) || p.name }], s: written(b, i, j), mark: say || m.open[k] ? { t: '', h: await flat(work(l, i, j)), got: null, of: null, say: say || 'Working', how: m.marks[k] || '' } : null });
      }
    } return pages;
  };
  const stamp = (s) => { let h = 5381; for (let i = 0; i < s.length; i++) h = (h * 33 ^ s.charCodeAt(i)) >>> 0; return h.toString(36) + s.length.toString(36); };
  // had: { set id: stamp } as Space holds them. Gives every lesson there is, and the pages of the ones that changed
  V.lessonsForSpace = async (had) => {
    const all = A.taught.all().filter((l) => V.inSpaceKind(l.subject)), sets = [];
    for (const l of all) {
      const b = await V.loadBook('lesson:' + l.id), m = A.taught.me(l), sig = stamp(JSON.stringify([1, l.title, l.subject, l.topics, l.date, l.parts, m.marks, m.open, m.seen, Object.entries(b.pads).map(([k, s]) => [k, s.length, s.reduce((n, x) => n + (x.p || x).length, 0)]), ...Object.entries(b.over || {}).filter(([, s]) => s.length).map(([k, s]) => ['on', k, s.length, s.reduce((n, x) => n + x.p.length, 0)])])); if (had['l' + l.id] === sig) continue;
      if (!window.katex && !(await A.loadKatex())) break; // no maths yet, so not now
      const marks = Object.values(m.marks);
      sets.push({ id: 'l' + l.id, kind: 'lesson', lesson: l.id, sid: l.subject, name: l.title, at: new Date(l.date + 'T12:00').getTime(), got: marks.filter((x) => x === 'got').length, of: marks.length ? A.taught.asks(l) : 0, done: A.taught.doneParts(l), parts: l.parts.length, sig, pages: await asPages(l, b) });
    }
    return { all: all.map((l) => 'l' + l.id), sets };
  };

  V.pieces = { block, flat, drawn, face }; // Copy page is made of the same pieces (copy-page.js)

  /* ---------- Race sim and Mocks: when the marks are submitted ---------- */
  const submit = A.acts.pSubmit;
  A.acts.pSubmit = (el) => {
    const p = A.paperInProgress(), had = (A.state.papers || []).length; if (!p) { submit(el); return; }
    const l = p.ids.map(A.paperQById).filter(Boolean).map((q) => ({ q, ticks: { ...(p.ticks[q.id] || {}) }, picked: (p.picks || {})[q.id] })), id = 'paper:' + p.start; submit(el);
    const z = (A.state.papers || [])[had]; if (!z || !l.length) return;
    post(V.loadBook(id).then((b) => ({ id: 'p' + z.id, z: { id: 'p' + z.id, kind: p.mocks || /^(mock|unseen)/.test(z.shape || '') ? 'mock' : 'race', sid: z.subjectId, name: V.paperName(z), at: z.ts, mins: mins(z.time), limit: mins(z.limit), rank: z.rank || '', grade: z.earned || '' }, list: l.map((o) => ({ ...o, ink: b.pads[o.q.id], over: (b.over || {})[o.q.id] })) })));
  };

  /* ---------- Qualifying: each lap is kept as it goes to the stewards, and the lot goes over when the weekend ends ---------- */
  const over = (r) => {
    if (!r || !r.done || r.sent || !(r.kept || []).length) return; r.sent = true; const last = r.res[r.res.length - 1] || {};
    post({ id: r.tag, z: { id: r.tag, kind: 'quali', sid: r.subjectId, name: V.tname(r.topicId), at: Date.now(), mins: mins(r.kept.reduce((a, k) => a + k.lap, 0) * 1000), limit: 0, rank: '', grade: '', place: last.dnf ? 0 : last.pos, runs: r.res.map((x) => (x.dnf ? 0 : x.pos)) }, list: r.kept.flatMap((k) => k.list) });
  };
  const steward = A.acts.rkSubmit;
  A.acts.rkSubmit = (el) => {
    const r = R(); if (r && r.phase === 'steward' && r.fmt === 'exam') { const g = X.G(r), two = r.attempt ? ' again' : ''; r.tag = r.tag || 'q' + Date.now().toString(36); (r.kept = r.kept || []).push({ lap: r.run.lap, list: g.qs.map((q, i) => ({ q, ticks: { ...(r.run.ticks[i] || {}) }, ink: (V.book('quali').pads[[r.weekend.seed, r.seg, r.attempt, i].join()] || []).slice(), over: (V.book('quali').over[[r.weekend.seed, r.seg, r.attempt, i].join()] || []).slice(), lab: `Q${r.seg + 1}${two}` })) }); }
    steward(el); over(R());
  };
  // a weekend can also end while you wait, or by running out of time
  const ranked = A.routes['quali/ranked'].render; A.routes['quali/ranked'].render = function (q) { over(R()); return ranked.call(this, q).replace(/(<a class="ghost" href="#\/wheel\?t=)/, R() && R().sent ? `<a class="ghost" href="#/space?paper=${R().tag}">Open in Space</a>$1` : '$1'); };
  const result = A.routes['papers/result'].render; A.routes['papers/result'].render = function (q) { return result.call(this, q).replace(/(<a class="(?:ghost|go)" href="#\/(?:papers|test)[^"]*">Back to )/, V.inSpace('p' + q.id) ? `<a class="ghost" href="#/space?paper=p${encodeURIComponent(q.id)}">Open in Space</a>$1` : '$1'); };
})();

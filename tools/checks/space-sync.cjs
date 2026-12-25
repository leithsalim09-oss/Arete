// Run with node tools/checks/space-sync.cjs (needs Playwright). Two devices signed in to one account, against a small stand-in for the
// Supabase table (supabase/space.sql), so no real data is touched. REST=http://localhost:3999 KEY=<jwt> uses a real PostgREST instead.
// Name one or more parts to run only those: pages, docs, papers, lessons, older, others.
const assert = require('node:assert/strict'), http = require('node:http'), fs = require('node:fs'), path = require('node:path');
const { chromium } = require('playwright');
const root = path.join(__dirname, '..', '..'), ME = '11111111-1111-1111-1111-111111111111';
const TYPE = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.woff2': 'font/woff2', '.webp': 'image/webp' };
const server = http.createServer((req, res) => {
  const file = path.join(root, decodeURIComponent(req.url.split(/[?#]/)[0]).replace(/\/$/, '/index.html'));
  fs.readFile(file, (err, data) => { res.writeHead(err ? 404 : 200, { 'content-type': TYPE[path.extname(file)] || 'application/octet-stream' }); res.end(data); });
});

const cloud = (on) => ({ on, rows: new Map(), seq: 0, writes: 0, refuse: '' }); // what PostgREST does with the few requests cloud.js makes
const answer = (table, method, url, body) => {
  if (!table.on) return [404, { code: 'PGRST205', message: 'Could not find the table' }];
  if (method !== 'GET') table.writes++;
  const q = url.searchParams, cut = (r) => Object.fromEntries((q.get('select') || 'id').split(',').map((k) => [k, r[k]]));
  if (method === 'POST') { if (table.rows.has(body.id)) return [409, { code: '23505' }]; const r = { ...body, rev: ++table.seq }; table.rows.set(r.id, r); return [201, [cut(r)]]; }
  let l = [...table.rows.values()]; const id = q.get('id'), rev = q.get('rev');
  if (id && id.startsWith('eq.')) l = l.filter((r) => r.id === id.slice(3)); if (id && id.startsWith('in.')) { const s = new Set(JSON.parse('[' + id.slice(4, -1) + ']')); l = l.filter((r) => s.has(r.id)); }
  if (rev) l = l.filter((r) => (rev.startsWith('eq.') ? r.rev === +rev.slice(3) : r.rev > +rev.slice(3)));
  if (method === 'PATCH') { if (table.refuse && l.some((r) => r.id === table.refuse)) return [413, { message: 'too big' }]; l.forEach((r) => Object.assign(r, body, { rev: ++table.seq })); return [200, l.map(cut)]; }
  return [200, l.sort((a, b) => a.rev - b.rev).slice(0, +(q.get('limit') || 1e9)).map(cut)];
};

(async () => {
  await new Promise((ok) => server.listen(0, ok));
  const url = `http://localhost:${server.address().port}/index.html`, browser = await chromium.launch(), errors = [];
  const device = async (table, uid = ME) => {
    const c = await browser.newContext({ serviceWorkers: 'block', viewport: { width: 1180, height: 820 } }), p = await c.newPage(); p.on('pageerror', (e) => { if (!/reading 'update'/.test(e.message)) errors.push(e.message); }); p.on('dialog', (d) => d.accept()); // there is no service worker in here to update
    await c.addInitScript(([u, key]) => { if (u && !localStorage.getItem('ascent.sync')) localStorage.setItem('ascent.sync', JSON.stringify({ session: { access: key, refresh: 'r', exp: Date.now() + 9e7, uid: u } })); }, [uid, process.env.KEY || 'k']);
    await c.route('https://btuvocnueuewjiejfjvz.supabase.co/**', async (r) => {
      const u = new URL(r.request().url()); const cors = { 'access-control-allow-origin': '*', 'access-control-allow-headers': '*', 'access-control-allow-methods': '*' };
      if (r.request().method() === 'OPTIONS') return r.fulfill({ status: 200, headers: cors }); if (!u.pathname.endsWith('/space_pages')) return r.fulfill({ status: 503, headers: cors, json: {} });
      if (process.env.REST && table.on) { if (r.request().method() !== 'GET') table.writes++; const h = r.request().headers(), x = await fetch(process.env.REST + '/space_pages' + u.search, { method: r.request().method(), headers: { 'content-type': 'application/json', authorization: h.authorization, ...(h.prefer ? { prefer: h.prefer } : {}) }, body: r.request().postData() || undefined }); return r.fulfill({ status: x.status, headers: { ...cors, 'content-type': 'application/json' }, body: await x.text() }); }
      const [status, json] = answer(table, r.request().method(), u, r.request().postData() ? r.request().postDataJSON() : null); return r.fulfill({ status, headers: cors, json });
    });
    const d = { p, c, table, f: null };
    d.frame = async () => { await p.waitForSelector('#space.on'); d.f = await (await p.$('#space')).contentFrame(); await d.f.waitForFunction(() => window.NB && NB.cloud.state, null, { timeout: 90000 }); };
    d.go = async (at = '#/space') => { await p.goto(url + at); await d.frame(); }; d.again = async () => { await p.reload(); await d.frame(); };
    d.sync = () => d.f.evaluate(() => NB.cloud.now(true).then(() => NB.cloud.state));
    // each page as text, with every stroke as when@height below the question
    d.all = () => d.f.evaluate(() => Object.fromEntries([...NB.pages.values()].filter((x) => x.q || x.s.length || x.set).map((x) => [x.id, [(x.q || []).map((b) => b.t || b.v).join('+'), x.set || '', x.s.map((k) => `${k.t}:${k.c}@${Math.round(k.p[1] - (x.shift ? 0 : x.qh))}`).sort().join(' ')].join('|')]).sort()));
    d.write = (id, ...l) => d.f.evaluate(([i, list]) => { NB.open(NB.pages.get(i), true); const g = NB.ink.page; NB.ink.commit({ s: [...g.s, ...list.map(([t, y, c = 'ink']) => Ink.make({ k: 'p', c, w: 2.6, t, d: 50, p: [100, y + g.qh, 0.5, 130, y + g.qh + 4, 0.5, 160, y + g.qh, 0.5] }))] }); return NB.flush(); }, [id, l]);
    d.rub = (id, t) => d.f.evaluate(([i, n]) => { NB.open(NB.pages.get(i), true); NB.ink.commit({ s: NB.ink.page.s.filter((k) => k.t !== n) }); return NB.flush(); }, [id, t]);
    d.fresh = (id, tid) => d.f.evaluate(([i, t]) => { const g = { id: i, sid: 'maths', tid: t || Q.topics[0].id, made: 1, at: Date.now(), q: null, qh: 0, s: [], paper: 'lined', night: false, mark: null }; NB.pages.set(i, g); NB.open(g); return NB.flush(); }, [id, tid]);
    d.bin = async (id) => { await d.f.evaluate((i) => { NB.open(NB.pages.get(i), true); }, id); await d.f.click('#paper'); await d.f.click('#bin'); await d.f.evaluate(() => NB.flush()); };
    return d;
  };
  const both = async (a, b, times = 2) => { for (let i = 0; i < times; i++) { assert.equal(await a.sync(), 'on'); assert.equal(await b.sync(), 'on'); } assert.deepEqual(await a.all(), await b.all()); return a.all(); };
  const quiet = async (...l) => { await new Promise((r) => setTimeout(r, 300)); const table = l[0].table, n = table.writes; for (const d of [...l, ...l]) await d.sync(); assert.equal(table.writes, n, 'nothing changed, so nothing is sent'); };

  const pages = async (a, b, table) => {
    // before the table exists Space works as it always has, and what is written then goes up later
    await a.go(); await b.go(); assert.equal(await a.f.evaluate(() => NB.cloud.state), 'setup');
    await a.fresh('one'); await a.write('one', [10, 20], [11, 60], [12, 100]); await b.fresh('two'); await b.write('two', [20, 30]);
    await a.again(); await b.again(); assert.equal((await a.all()).one, '||10:ink@20 11:ink@60 12:ink@100'); table.on = true;
    let l = await both(a, b); assert.deepEqual(Object.keys(l), ['one', 'two']); await quiet(a, b);
    // the same page on both: one rubs out and adds, the other adds, moves and recolours
    await a.rub('one', 11); await a.write('one', [13, 140]); await b.write('one', [14, 180], [15, 220, 'red']);
    await b.f.evaluate(() => { NB.ink.commit({ s: NB.ink.page.s.map((k) => (k.t === 10 ? Ink.make({ ...k, c: 'green', p: k.p.map((v, i) => (i % 3 === 1 ? v + 5 : v)) }) : k)) }); return NB.flush(); });
    l = await both(a, b); assert.equal(l.one, '||10:green@25 12:ink@100 13:ink@140 14:ink@180 15:red@220'); assert.deepEqual(await a.f.evaluate(() => NB.ink.can()), [false, false], 'undo can not take the other device\'s writing off'); await quiet(a, b);
    // rubbed out on one, changed on the other: it stays
    await a.rub('one', 12); await b.f.evaluate(() => { NB.open(NB.pages.get('one'), true); NB.ink.commit({ s: NB.ink.page.s.map((k) => (k.t === 12 ? Ink.make({ ...k, c: 'red' }) : k)) }); return NB.flush(); }); l = await both(a, b); assert.match(l.one, /12:red@100/);
    // a question pasted on one while the other writes: the writing stays under it
    await a.f.evaluate(() => { NB.open(NB.pages.get('two'), true); return NB.arrive({ k: 't', v: 'Convert 0110 1011 to hexadecimal, and show each step of your working (4 marks)\n\nThen convert it to denary\n\nThen to octal' }); }); await a.f.evaluate(() => NB.flush()); await b.write('two', [21, 90]);
    l = await both(a, b); assert.match(l.two, /^Convert.*\|\|20:ink@30 21:ink@90$/s); await quiet(a, b);
    // a question pasted on each: both stay
    await a.fresh('four'); await a.write('four', [40, 10]); await both(a, b); for (const [d, v, t] of [[a, 'Prove that n^2+n is even', 41], [b, 'Explain TCP and UDP', 42]]) { await d.f.evaluate((x) => { NB.open(NB.pages.get('four'), true); return NB.arrive({ k: 't', v: x }); }, v); await d.write('four', [t, t]); }
    l = await both(a, b); assert.match(l.four, /TCP/); assert.match(l.four, /Prove/); assert.match(l.four, /40:ink@10 41:ink@41 42:ink@42/); await b.f.evaluate(() => { NB.open(NB.pages.get('four'), true); }); assert.match((await b.all()).four, /40:ink@10 41:ink@41 42:ink@42/); await quiet(a, b);
    // deleting, taking it back, and deleting what the other device is writing on
    await a.bin('two'); await both(a, b); assert.ok(!(await b.all()).two); assert.ok(await b.f.evaluate(() => !NB.pages.has('two')));
    await a.f.evaluate(() => [...document.querySelectorAll('#toast button')].find((x) => x.textContent === 'Undo').click()); await a.f.evaluate(() => NB.flush()); l = await both(a, b); assert.match(l.two, /21:ink@90/);
    await a.bin('two'); await b.write('two', [22, 130]); l = await both(a, b); assert.match(l.two, /22:ink@130/); await quiet(a, b);
    await b.f.evaluate(() => NB.open(NB.pages.get('four'), true)); await a.bin('four'); await a.sync(); await b.sync(); assert.match(await b.f.evaluate(() => document.querySelector('#toast span').textContent), /deleted on another device/); assert.ok(await b.f.evaluate(() => NB.ink.page.id !== 'four' && !NB.pages.has('four')));
    // by itself: drawn with the pen on one, on the open page of the other a few seconds later
    await a.f.evaluate(() => NB.open(NB.pages.get('one'), true)); await b.f.evaluate(() => NB.open(NB.pages.get('one'), true)); const n = await b.f.evaluate(() => NB.ink.page.s.length);
    await a.p.mouse.move(500, 600); await a.p.mouse.down(); await a.p.mouse.move(600, 620, { steps: 8 }); await a.p.mouse.up(); const at = Date.now(); await b.f.waitForFunction((x) => NB.ink.page.s.length === x + 1, n, { timeout: 45000 }); console.log(`  a stroke was on the other device after ${Math.round((Date.now() - at) / 1000)} s`);
    // half way through a stroke, nothing changes under the pen
    await a.write('one', [16, 300]); await a.sync(); await b.p.mouse.move(500, 500); await b.p.mouse.down(); await b.p.mouse.move(540, 510, { steps: 4 }); const m = await b.f.evaluate(() => NB.ink.page.s.length), wait = b.sync(); await b.p.waitForTimeout(700); assert.equal(await b.f.evaluate(() => NB.ink.page.s.length), m); await b.p.mouse.move(560, 520, { steps: 4 }); await b.p.mouse.up(); await wait; assert.equal(await b.f.evaluate(() => NB.ink.page.s.length), m + 2); await both(a, b);
    // a paper picked on one is on every page of the other, with the writing as it was
    const ink = () => b.f.evaluate(() => JSON.stringify(['one', 'two'].map((i) => NB.pages.get(i).s.map((k) => k.p)))), drew = await ink(); await a.f.click('#paper'); await a.f.click('[data-p=dots]'); await a.sync(); await b.sync(); assert.deepEqual(await b.f.evaluate(() => ['one', 'two'].map((i) => NB.pages.get(i).paper)), ['dots', 'dots']); assert.equal(await ink(), drew);
    // a device that has lost its pages gets them back, and never empties the others
    await b.f.evaluate(() => { NB.pages.clear(); NB.sets.clear(); return new Promise((ok) => { const r = indexedDB.open('arete-notebook', 1); r.onsuccess = () => { const t = r.result.transaction('pages', 'readwrite'); t.objectStore('pages').clear(); t.oncomplete = ok; }; }); }); await b.again(); l = await both(a, b); assert.ok(l.one && l.two); await quiet(a, b);
    // one page the cloud refuses doesn't stop the rest
    if (!process.env.REST) { table.refuse = 'one'; await a.write('one', [17, 340]); await a.write('two', [23, 170]); assert.equal(await a.sync(), 'error'); await b.sync(); assert.match((await b.all()).two, /23:ink@170/); table.refuse = ''; await both(a, b); }
  };

  // pages that run on from one another are one thing on every device, in order, and pages from before that stay apart
  const docs = async (a, b) => {
    await a.go(); await b.go(); const say = (d) => d.f.evaluate(() => [...NB.pages.values()].filter((x) => x.s.length).sort((x, y) => x.made - y.made).map((x) => [x.id, x.doc || x.id, x.s.length, x.tid && 1].join()));
    const T = Date.UTC(2026, 11, 25, 18, 55), P = (id, made, tid) => ({ id, sid: 'maths', tid, made, at: made, q: null, qh: 56, s: [{ k: 'p', c: 'ink', w: 2.6, t: made, d: 5, p: [50, 120, 0.5, 90, 124, 0.5] }], paper: 'lined', night: false, mark: null });
    await a.f.evaluate((l) => { const t = Q.topics.find((x) => x.sid === 'maths').id; l.forEach((x) => NB.pages.set(x.id, { ...x, tid: x.tid && t, s: x.s.map((k) => Ink.make(k)) })); return new Promise((ok) => { const r = indexedDB.open('arete-notebook', 1); r.onsuccess = () => { const w = r.result.transaction('pages', 'readwrite'); l.forEach((x) => w.objectStore('pages').put(NB.pages.get(x.id))); w.oncomplete = ok; }; }); }, [P('pmy00000old1', 1000, 1), P('pmy00000old2', 2000, 1), P('pmy00000new1', T, 1), P('pmy00000new2', T + 9, 1), P('pmy00000new3', T + 20, 1), P('pmy00000else', T + 30, null)]);
    await a.again(); const want = ['pmy00000old1,pmy00000old1,1,1', 'pmy00000old2,pmy00000old2,1,1', 'pmy00000new1,pmy00000new1,1,1', 'pmy00000new2,pmy00000new1,1,1', 'pmy00000new3,pmy00000new1,1,1', 'pmy00000else,pmy00000else,1,']; assert.deepEqual(await say(a), want, 'only the pages that were in one scroll are joined');
    await a.sync(); await b.sync(); assert.deepEqual(await say(b), want);
    // a page added on the other device joins the end of it, and a new topic goes to all of it, on both
    await b.f.evaluate(() => { NB.open(NB.pages.get('pmy00000new3'), true); const l = NB.ink.leaves; NB.open(l[l.length - 1].page, true); NB.ink.commit({ s: [Ink.make({ k: 'p', c: 'ink', w: 2.6, t: 5, d: 5, p: [50, 120, 0.5, 90, 124, 0.5] })] }); });
    await b.f.click('#topic'); await b.f.click('#other'); await b.f.locator('#tlist [data-t]').nth(6).click(); await b.f.evaluate(() => NB.flush()); await b.sync(); await a.sync(); const l = await a.f.evaluate(() => [...NB.pages.values()].filter((x) => x.doc === 'pmy00000new1' && x.s.length).map((x) => x.tid)); assert.equal(l.length, 4); assert.equal(new Set(l).size, 1); assert.deepEqual(await say(a), await say(b)); await quiet(a, b);
  };

  const papers = async (a, b) => {
    await a.go(); await b.go();
    const set = { id: 'pX1', kind: 'race', sid: 'maths', name: 'A race sim', at: 1000, got: 2, of: 6, mins: 5, limit: 6, rank: 'A', grade: 'A', pages: [1, 2, 3].map((n) => ({ tid: null, q: [{ k: 'h', v: `<p>Question ${n}</p>`, t: 'Question ' + n }], s: [{ k: 'p', c: 'ink', w: 2.6, t: n, d: 5, p: [50, 20, 0.5, 90, 24, 0.5] }], mark: { t: '', h: '<p>ok</p>', got: 1, of: 2 } })) };
    await a.p.evaluate((z) => A.v4.toSpace(z), set); await a.f.waitForFunction(() => NB.sets.has('pX1')); await a.sync();
    await b.go('#/'); await b.go('#/space?paper=pX1'); await b.f.waitForFunction(() => NB.books.at && NB.books.at.id === 'pX1', null, { timeout: 15000 }); assert.equal(await b.f.evaluate(() => NB.sets.get('pX1').name), 'A race sim'); assert.ok(await b.p.evaluate(() => A.v4.inSpace('pX1')));
    await both(a, b); await a.f.evaluate(() => NB.toSet('pX1')); await a.f.click('[data-bin]'); await b.write('pX1-2', [77, 60]); const l = await both(a, b);
    assert.ok(!l['pX1-1'] && !l['pX1-3']); assert.equal(l['pX1-2'], 'Question 2||1002:ink@20 77:ink@60', 'the question written on stays as a page of its own'); assert.equal(await a.f.evaluate(() => NB.sets.size), 0); await a.f.evaluate(() => NB.open(NB.pages.get('pX1-2'), true)); await quiet(a, b);
  };

  // each device has the lesson, and its own writing in it
  const lessons = async (a, b) => {
    await a.go(); await b.go();
    // sent from the page around it, as the app does
    for (const d of [a, b]) await d.p.evaluate(() => { window.lesson = (m) => document.querySelector('#space').contentWindow.postMessage({ arete: 1, is: 'lessons', ...m }, location.origin); });
    const z = (sig, n) => ({ id: 'lL1', kind: 'lesson', lesson: 'L1', sid: 'maths', name: 'Normal', at: 5000, got: 0, of: 1, done: 0, parts: 1, sig, pages: [{ key: '0', lab: 'Part', tid: null, q: [{ k: 'h', v: '<h3>Part</h3>', t: 'Part' }], s: [], mark: null }, { key: '0.0', lab: 'Part, question', tid: null, q: [{ k: 'h', v: '<p>Find P</p>', t: 'Find P' }], s: n.map((y, i) => ({ k: 'p', c: 'ink', w: 2.8, t: i * 300, d: 78, p: [40, y, 0.5, 60, y, 0.5] })), mark: null }] });
    const give = async (d, sig, n, all = ['lL1']) => { await d.p.evaluate((m) => window.lesson(m), { all, sets: sig ? [z(sig, n)] : [] }); await d.p.waitForTimeout(200); };
    await give(a, 'a1', [10]); await a.sync(); await b.sync(); assert.ok(await b.f.evaluate(() => NB.sets.has('lL1'))); await give(b, '', [], []); assert.ok(await b.f.evaluate(() => NB.sets.has('lL1')), 'a lesson this device has not heard of yet is left alone');
    await give(b, 'b1', [70]); let l = await both(a, b); assert.equal(l['lL1-0.0'], 'Find P|lL1|5000:ink@10 5000:ink@70'); await a.f.evaluate(() => NB.open(NB.pages.get('lL1-0.0'), true)); await give(a, 'a2', [10, 30]); l = await both(a, b); assert.equal(l['lL1-0.0'], 'Find P|lL1|5000:ink@10 5000:ink@70 5300:ink@30'); await quiet(a, b);
    // written on in Space, then taken out of the app on both: that page stays, once
    await b.write('lL1-0.0', [88, 120]); await both(a, b); await a.f.evaluate(() => NB.goSky()); await b.f.evaluate(() => NB.goSky()); await give(a, '', [], []); await give(b, '', [], []); l = await both(a, b, 3); assert.deepEqual(Object.keys(l).filter((k) => /L1/.test(k)), ['plL1-0.0-kept']); assert.match(l['plL1-0.0-kept'], /88:ink@120/); assert.equal(await b.f.evaluate(() => NB.sets.has('lL1')), false); await quiet(a, b);
  };

  // lessons copied here before Space synced, and a lot of pages at once
  const older = async (a, b) => {
    for (const d of [a, b]) await d.c.addInitScript(() => addEventListener('load', () => { if (window.A && A.v4) A.v4.lessonsForSpace = async () => ({ all: ['lOld'], sets: [] }); }));
    await a.go(); await a.f.evaluate(() => { const set = { id: 'lOld', kind: 'lesson', lesson: 'Old', sid: 'maths', name: 'Old', at: 1, got: 0, of: 0, tids: [], sig: 'zz', parts: 1 }; NB.sets.set('lOld', set); NB.pages.set('lOld-0', { id: 'lOld-0', set: 'lOld', key: '0', n: 1, lab: 'Part', sid: 'maths', tid: null, made: 1, at: 1, qh: 0, shift: true, paper: 'lined', night: false, mark: null, q: [{ k: 'h', v: '<p>Old</p>', t: 'Old' }], s: [Ink.make({ k: 'p', c: 'ink', w: 2.8, t: 1, d: 9, p: [9, 9, 0.5, 30, 9, 0.5] })] });
      return new Promise((ok) => { const r = indexedDB.open('arete-notebook', 1); r.onsuccess = () => { const t = r.result.transaction('pages', 'readwrite'), s = t.objectStore('pages'); s.put(set); s.put(NB.pages.get('lOld-0')); for (let i = 0; i < 60; i++) s.put({ id: 'many' + i, sid: 'maths', tid: null, made: 1, at: i, q: null, qh: 100, s: Array.from({ length: 150 }, (_, n) => Ink.make({ k: 'p', c: 'ink', w: 2.6, t: n, d: 50, p: Array.from({ length: 90 }, (_, m) => (m % 3 === 2 ? 0.5 : Math.random() * 700)) })), paper: 'lined', night: false, mark: null }); t.oncomplete = () => { localStorage.removeItem('arete-nb-sorted'); localStorage.removeItem('arete-nb-sent'); ok(); }; }; }); });
    let t = Date.now(); await a.again(); assert.equal(await a.sync(), 'on'); console.log(`  60 pages went up in ${((Date.now() - t) / 1000).toFixed(1)} s`); t = Date.now(); await b.go(); assert.equal(await b.sync(), 'on'); console.log(`  and came down in ${((Date.now() - t) / 1000).toFixed(1)} s`);
    assert.equal(await b.f.evaluate(() => NB.pages.size) > 60, true); const dv = await a.f.evaluate(() => [JSON.parse(localStorage.getItem('arete-nb-dev')), JSON.parse(localStorage.getItem('arete-nb-sent')).lOld]); assert.equal(dv[1], 'zz'); assert.equal(await b.f.evaluate(() => NB.pages.get('lOld-0').s[0].dv), dv[0]);
    t = Date.now(); await b.sync(); assert.ok(Date.now() - t < 3000);
  };

  const others = async (a, b, table) => {
    await a.go(); await a.fresh('one'); await a.sync();
    // signed out: nothing is asked for, everything works. What you delete meanwhile is passed on later
    const c = await device(table, ''); await c.go(); assert.equal(await c.f.evaluate(() => NB.cloud.state), 'signin'); await c.fresh('mine'); await c.write('mine', [5, 5]); await c.f.click('#toSky'); await c.f.click('#safe'); assert.match(await c.f.evaluate(() => document.querySelector('#pop').textContent), /Sign in to sync/); await c.c.close();
    await a.f.evaluate(() => { document.querySelector('#toast').hidden = true; NB.goSky(); }); await a.f.click('#safe'); assert.match(await a.f.evaluate(() => document.querySelector('#pop').textContent), /On all your devices.*sync by themselves/); if (process.env.SHOT) await a.p.screenshot({ path: process.env.SHOT }); await a.p.keyboard.press('Escape');
    // a row with something nasty in it
    if (!process.env.REST) { table.rows.set('bad', { id: 'bad', gone: false, rev: ++table.seq, data: JSON.stringify({ id: 'bad', sid: 'maths', at: 5, s: [], q: [{ k: 'h', v: '<img src="x" onerror="top.hit=1"><p onclick="top.hit=1">Hi</p>', t: 'Hi' }] }) }); table.rows.set('odd', { id: 'odd', gone: false, rev: ++table.seq, data: 'gz:rubbish' }); await a.sync(); await a.f.evaluate(() => NB.open(NB.pages.get('bad'), true)); await a.p.waitForTimeout(200); assert.equal(await a.p.evaluate(() => window.hit), undefined); assert.equal(table.rows.get('odd').data, 'gz:rubbish'); }
    // someone else signs in on this device: these pages don't go to them
    const n = table.writes; await a.p.evaluate(() => { A.sync.s.session.uid = '22222222-2222-2222-2222-222222222222'; }); await a.write('one', [99, 400]); assert.equal(await a.sync(), 'other'); assert.equal(table.writes, n);
  };
  try {
    const run = async ([name, f]) => { const t = cloud(f !== pages), a = await device(t), b = await device(t); await f(a, b, t); console.log('ok', name); await a.c.close(); await b.c.close(); }, list = Object.entries({ pages, docs, papers, lessons, older, others }).filter(([n]) => process.argv.length < 3 || process.argv.includes(n));
    if (process.env.REST) for (const x of list) await run(x); else await Promise.all(list.map(run));
    assert.deepEqual(errors, []); console.log('Space sync checks passed');
  } finally { await browser.close(); server.close(); }
})().catch((e) => { console.error(e); process.exit(1); });

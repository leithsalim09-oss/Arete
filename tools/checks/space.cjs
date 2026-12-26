// Run with node tools/checks/space.cjs (needs Playwright). Opens the real app and checks Space (docs/v4.md, Space): a marked paper gets
// there even if the app reloads at that moment, a copy of every page can be saved and loaded, the calculator opens, and topics are guessed.
const assert = require('node:assert/strict'), http = require('node:http'), fs = require('node:fs'), path = require('node:path');
const { chromium } = require('playwright');
const root = path.join(__dirname, '..', '..');
const TYPE = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.woff2': 'font/woff2', '.webp': 'image/webp' };
const server = http.createServer((req, res) => {
  const file = path.join(root, decodeURIComponent(req.url.split(/[?#]/)[0]).replace(/\/$/, '/index.html'));
  fs.readFile(file, (err, data) => { res.writeHead(err ? 404 : 200, { 'content-type': TYPE[path.extname(file)] || 'application/octet-stream' }); res.end(data); });
});

(async () => {
  await new Promise((ok) => server.listen(0, ok));
  const url = `http://localhost:${server.address().port}/index.html`, browser = await chromium.launch(), errors = [];
  const open = async () => { const c = await browser.newContext({ serviceWorkers: 'block', viewport: { width: 1180, height: 820 } }), p = await c.newPage(); p.on('pageerror', (e) => errors.push(e.message)); p.on('dialog', (d) => d.accept()); return p; };
  const space = async (p, at = '#/space') => { await p.goto(url + at); await p.waitForSelector('#space.on'); const f = await (await p.$('#space')).contentFrame(); await f.waitForFunction(() => window.NB && document.body.dataset.at === 'sky'); return f; };

  // a paper, marked, with the app reloading (a new version) or closing the moment the marks go in
  const paper = async (how) => {
    const p = await open(); await p.goto(url); await p.waitForFunction(() => window.A && A.state && A.state.questions.length > 1000);
    await p.evaluate(() => { location.hash = '#/wheel?t=' + A.subject('maths').topics.find((t) => t.name.startsWith('1.8.7 ')).id; });
    await p.waitForSelector('.tdo .go.big'); await p.evaluate(() => A.v4.drill('maths', A.parseRoute().q.t, 10, 'B')); await p.waitForFunction(() => location.hash === '#/papers/sit');
    const pad = await p.waitForSelector('.pad'); await pad.scrollIntoViewIfNeeded(); await p.waitForTimeout(900); const r = await pad.boundingBox(); r.y = Math.max(r.y, 160); /* clear of the top bar */ await p.mouse.move(r.x + 60, r.y + 40); await p.mouse.down(); for (let i = 0; i < 20; i++) await p.mouse.move(r.x + 60 + i * 6, r.y + 40 + i % 5); await p.mouse.up();
    await p.evaluate(() => A.acts.pFinish()); await p.waitForSelector('[data-act=pSubmit]');
    if (how === 'reload') await p.evaluate(() => addEventListener('hashchange', () => A.saveSettled().then(() => location.reload()), { once: true })); // what app.js does
    await p.click('[data-act=pSubmit]'); await p.waitForFunction(() => location.hash.startsWith('#/papers/result')); let q = p;
    if (how === 'close') { await p.waitForTimeout(120); await p.close(); q = null; }
    if (how === 'close') { q = await p.context().newPage(); await q.goto(url); await q.waitForFunction(() => window.A && (A.state.papers || []).length); } else { await p.waitForTimeout(1500); await p.waitForFunction(() => window.A && A.state && (A.state.papers || []).length); }
    const id = await q.evaluate(() => 'p' + A.state.papers[A.state.papers.length - 1].id);
    await q.evaluate((x) => { location.hash = '#/space?paper=' + x; }, id); await q.waitForSelector('#space.on'); const f = await (await q.$('#space')).contentFrame(); await f.waitForFunction((x) => window.NB && NB.sets.has(x), id, { timeout: 15000 });
    const got = await f.evaluate((x) => ({ n: [...NB.pages.values()].filter((v) => v.set === x).length, ink: [...NB.pages.values()].reduce((a, v) => a + v.s.length, 0) }), id); assert.ok(got.n > 0 && got.ink === 1, how + ': the paper and its writing are in Space');
    const waiting = () => q.evaluate(() => new Promise((ok) => { const r = indexedDB.open('arete-outbox', 1); r.onsuccess = () => { const g = r.result.transaction('papers').objectStore('papers').count(); g.onsuccess = () => ok(g.result); }; })); let left = 1; for (let i = 0; i < 20 && left; i++) { await q.waitForTimeout(250); left = await waiting(); } assert.equal(left, 0, how + ': nothing is left waiting');
    await q.context().close();
  };

  const notebook = async () => {
    const p = await open(); let f = await space(p);
    // topics: ChatGPT's way of writing them
    const asked = [['The weights are normally distributed with mean 50 and standard deviation 4. Find the probability that a weight is over 52', 'Normal distribution'], ['A particle $P$ moves in a straight line with acceleration $a = (3t-2)$ m s$^{-2}$. Find its velocity when $t=4$', 'Calculus in kinematics'], ['Use the substitution $u = 1+x^2$ to find $\\int \\frac{x}{1+x^2}\\,dx$', 'Integration by substitution'], ['Prove that $n^2+n$ is even for all integers $n$', 'Methods of proof'], ['Explain the difference between TCP and UDP', 'Networks'], ['Convert 0110 1011 to hexadecimal', 'Data representation'], ['Assess the view that quantitative easing is the best way to raise economic growth', 'Financial markets and monetary policy']];
    for (const [q, name] of asked) assert.equal(await f.evaluate((x) => { const id = Q.guess(x); return id && Q.topic(id).name; }, q), name, q);
    // too short to be sure since the Paper 3 questions came in (PR 470), so it asks. Normal distribution has to be one of the two it offers
    assert.ok((await f.evaluate(() => Q.ranked('The random variable $X \\sim N(50, 4^2)$. Find $P(X > 52)$').slice(0, 2).map((r) => Q.topic(r.id).name))).includes('Normal distribution'));
    assert.equal(await f.evaluate(() => Q.guess('Hello, can you help me with this one please')), null);
    // write, open the calculator, shut it
    await f.click('#newSky'); await f.evaluate(() => NB.arrive({ k: 't', v: 'Convert 0110 1011 to hexadecimal (2 marks)' }));
    await p.mouse.move(400, 500); await p.mouse.down(); await p.mouse.move(460, 520, { steps: 8 }); await p.mouse.up(); assert.equal(await f.evaluate(() => NB.ink.page.s.length), 1);
    await f.click('#calcb'); await f.waitForSelector('.w-calc iframe'); await f.click('.w-calc .x'); assert.equal(await f.$('.w-calc'), null);
    // a copy out and back in, on a device with nothing on it
    await f.click('#toSky'); await f.click('#safe'); await f.waitForSelector('#cpout:not([disabled])'); const [d] = await Promise.all([p.waitForEvent('download'), f.click('#cpout')]); const file = await d.path(); assert.match(d.suggestedFilename(), /^arete-space-\d{4}-\d\d-\d\d\.json\.gz$/);
    const two = await open(), g = await space(two); const load = async (buffer) => { await g.evaluate(() => { document.querySelector('#toast').hidden = true; }); await g.click('#safe'); const [c] = await Promise.all([two.waitForEvent('filechooser'), g.click('#cpin')]); await c.setFiles({ name: 'copy.json.gz', mimeType: 'application/octet-stream', buffer }); await g.waitForFunction(() => !document.querySelector('#toast').hidden); return g.evaluate(() => document.querySelector('#toast span').textContent); };
    assert.equal(await load(fs.readFileSync(file)), '1 page loaded.'); assert.equal(await load(fs.readFileSync(file)), 'You already have everything in that copy.');
    assert.deepEqual(await g.evaluate(() => [...NB.pages.values()].filter((x) => x.q).map((x) => [x.s.length, Q.topic(x.tid).name, x.q[0].v])), [[1, 'Data representation', 'Convert 0110 1011 to hexadecimal (2 marks)']]);
    assert.equal(await load(Buffer.from('{"subjects":[]}')), 'That file isn’t a copy of Space.');
    // a file someone tampered with can't run anything
    const bad = { arete: 'space', v: 1, sets: [], pages: [{ id: 'x1', sid: 'maths', at: 5, s: [{ k: 'p', p: [1, 2, 0.5], c: 'ink' }, { k: 'p', p: ['a'] }], q: [{ k: 'h', v: '<p onclick="top.hit=1">Hi</p><img src="x" onerror="top.hit=1"><script>top.hit=1</script>', t: 'Hi' }], mark: { say: '<img src=x onerror="top.hit=1">', h: '<svg onload="top.hit=1"></svg>' } }] };
    assert.equal(await load(Buffer.from(JSON.stringify(bad))), '1 page loaded.'); await g.evaluate(() => NB.open(NB.pages.get('x1'))); await g.click('.sheaf.now .score'); await two.waitForTimeout(300);
    assert.equal(await two.evaluate(() => window.hit), undefined); assert.equal(await g.evaluate(() => NB.ink.page.s.length), 1);
    await two.reload(); await two.waitForTimeout(1500); f = await (await two.$('#space')).contentFrame(); await f.waitForFunction(() => window.NB && NB.pages.size >= 2); // it was really saved
    await two.context().close(); await p.context().close();
  };

  // pages run on in one scroll, with a clean one always waiting at the end
  const scroll = async () => {
    const p = await open(); let f = await space(p); const at = () => f.evaluate(() => ({ n: NB.ink.leaves.length, i: NB.ink.leaves.indexOf(NB.ink.leaf), s: NB.ink.leaves.map((l) => l.page.s.length), q: NB.ink.leaves.map((l) => !!l.page.q) }));
    const line = async (y = 300) => { await p.mouse.move(400, y); await p.mouse.down(); await p.mouse.move(460, y + 10, { steps: 8 }); await p.mouse.up(); }, down = async (y) => { await p.mouse.wheel(0, y); await p.waitForTimeout(150); };
    await f.click('#newSky'); await line(); assert.deepEqual(await at(), { n: 2, i: 0, s: [1, 0], q: [false, false] });
    assert.ok(await f.evaluate(() => document.querySelector('.sheaf').getBoundingClientRect().width / innerWidth) < 0.75, 'it opens at 75%'); assert.equal(await f.isHidden('#zoom'), true);
    await down(9000); assert.deepEqual(await at(), { n: 3, i: 1, s: [1, 0, 0], q: [false, false, false] }, 'scrolled on to the new page, and there is another after it'); await line(); assert.deepEqual(await at(), { n: 3, i: 1, s: [1, 1, 0], q: [false, false, false] }, 'writing on it');
    await f.evaluate(() => { document.querySelector('#view').scrollTop = NB.ink.leaves[2].top - 500; }); await p.waitForTimeout(150); await line(700); assert.deepEqual((await at()).s, [1, 1, 1, 0], 'the pen writes on the page it touches');
    await f.click('#undo'); assert.deepEqual((await at()).s.slice(0, 3), [1, 1, 0]); await f.click('#redo');
    // it is all one thing: one entry in the book, and a new one is only made when you ask
    const list = () => f.evaluate(() => { NB.goSky(); NB.books.go('maths', { v: 'list' }); const l = [...document.querySelectorAll('.pgl .run .nm')].map((x) => x.innerText.replace(/\s+/g, ' ')); NB.open(NB.pages.get(JSON.parse(localStorage.getItem('arete-nb-last'))), true); return l; });
    await f.evaluate(() => NB.flush()); const l = await list(); assert.equal(l.length, 1); assert.match(l[0], /3 pages/); assert.match(await f.innerText('#topic'), /Page 3 of 3/); await f.click('#paper'); await f.click('#copyall'); await f.waitForSelector('#clip:not([hidden]) img'); await f.evaluate(() => { document.querySelector('#clip').hidden = true; });
    await f.click('#new'); assert.deepEqual((await at()).s, [0, 0]); await line(); assert.equal((await list()).length, 2); await f.click('#paper'); await f.click('#bin'); assert.equal((await list()).length, 1); await f.evaluate(() => { const p = [...NB.pages.values()].filter((x) => x.s.length).pop(); NB.open(p, true); }); await p.waitForTimeout(150);
    // ChatGPT: only its logo, until it is pressed
    assert.equal(await f.locator('#box').count(), 0); await f.locator('.gpt').nth(2).click(); await f.click('#typeit'); await f.fill('#typed', 'Convert 0110 1011 to hexadecimal (2 marks)'); await f.click('#use'); await f.waitForFunction(() => NB.ink.page.q); assert.deepEqual((await at()).q.slice(0, 3), [false, false, true]); assert.equal(await f.locator('#box').count(), 0);
    // still there, in order, after a reload, and the clean page at the end was never saved
    await f.evaluate(() => NB.flush()); await p.reload(); await p.waitForSelector('#space.on'); f = await (await p.$('#space')).contentFrame(); await f.waitForFunction(() => window.NB && NB.pages.size); assert.deepEqual(await f.evaluate(() => new Promise((ok) => { const r = indexedDB.open('arete-notebook'); r.onsuccess = () => { const g = r.result.transaction('pages').objectStore('pages').getAll(); g.onsuccess = () => ok(g.result.map((x) => x.s.length)); }; })), [1, 1, 1]);
    await f.evaluate(() => NB.open([...NB.pages.values()].sort((a, b) => a.made - b.made)[0])); const s = await at(); assert.deepEqual(s, { n: 4, i: 0, s: [1, 1, 1, 0], q: [false, false, true, false] }, 'all three pages, and a clean one'); assert.deepEqual(await f.evaluate(() => { const l = [...NB.pages.values()].filter((x) => x.s.length); return [new Set(l.map((x) => x.doc)).size, new Set(l.map((x) => x.tid)).size, !!l[0].tid]; }), [1, 1, true], 'one thing, all under one topic');
    await p.context().close();
  };

  // one paper for every page, here and on the way in, and Undo puts back what each had
  const style = async () => {
    const p = await open(), f = await space(p), S = (id, i) => ({ id, sid: 'maths', tid: null, made: i, at: i, q: null, qh: 56, s: [{ k: 'p', c: 'ink', w: 2.6, t: i, d: 5, p: [50, 120, 0.5, 90, 124, 0.5] }], paper: i % 2 ? 'dots' : 'lined', night: false, mark: null });
    const say = () => f.evaluate(() => Object.fromEntries([...NB.pages.values()].filter((x) => x.s.length).map((x) => [x.id, x.paper + (x.night ? ' night' : '') + (x.tint ? ' ' + x.tint : '')]))), ink = () => f.evaluate(() => JSON.stringify([...NB.pages.values()].filter((x) => x.s.length).map((x) => [x.id, x.s.map((k) => k.p)])));
    await f.evaluate((l) => { l.forEach((x) => NB.pages.set(x.id, { ...x, s: x.s.map((k) => Ink.make(k)) })); NB.addSet({ id: 'pQ', kind: 'race', sid: 'econ', name: 'A sim', at: 5, got: 1, of: 2, pages: [{ tid: null, q: [{ k: 't', v: 'Q' }], s: l[0].s, mark: { t: '', h: '', got: 1, of: 2 } }] }); NB.open(NB.pages.get('a')); }, [S('a', 1), S('b', 2)]);
    const was = await say(), drawn = await ink(); assert.deepEqual(was, { a: 'dots', b: 'lined', 'pQ-1': 'exam' });
    await f.click('#paper'); await f.click('[data-p=squared]'); assert.deepEqual(await say(), { a: 'squared', b: 'squared', 'pQ-1': 'squared' }); await f.click('[data-shade="7"]'); assert.deepEqual(await say(), { a: 'squared night navy', b: 'squared night navy', 'pQ-1': 'squared night navy' });
    await f.click('#toast button'); assert.deepEqual(await say(), { a: 'squared', b: 'squared', 'pQ-1': 'squared' }); assert.equal(await ink(), drawn, 'the writing has not moved');
    await f.click('#paper'); await f.click('[data-shade="1"]'); assert.equal((await say()).a, 'squared cream', 'coloured paper');
    // a colour you mixed is kept in a copy and on its way to another device; anything else falls back to the ordinary ink
    assert.deepEqual(await f.evaluate(async () => { const st = (c) => ({ k: 'p', c, w: 2.6, t: 1, d: 1, p: [1, 1, 0.5, 9, 9, 0.5] }), k = Copies({ $: (q) => document.querySelector(q), pages: new Map(), sets: new Map(), pref: { get: (a, d) => d, set() {} }, real: () => false, shut: () => false, cloud: () => ({}) }).page({ id: 'x', sid: 'cs', s: ['teal', '#Ff00aa', 'url(x)'].map(st), tint: 'mint' }); return [k.tint, ...k.s.map((s) => s.c)]; }), ['mint', 'teal', '#Ff00aa', 'ink']);
    await f.evaluate(() => NB.addSet({ id: 'pR', kind: 'race', sid: 'econ', name: 'Later', at: 6, got: 1, of: 2, pages: [{ tid: null, q: null, s: [{ k: 'p', c: 'ink', w: 2.6, t: 1, d: 5, p: [50, 20, 0.5, 90, 24, 0.5] }], mark: null }] })); assert.equal((await say())['pR-1'], 'squared cream', 'a paper that comes later has it too');
    await p.context().close();
  };

  // hold at the end of a shape and it straightens; tape hides what is under it, a tap lifts it, and a copied page leaves it off
  const shapes = async () => {
    const p = await open(), f = await space(p); await f.evaluate(() => NB.open(NB.ink.page, true)); await p.waitForTimeout(300);
    const pen = (pts, rest) => f.evaluate(async ([pts, rest]) => { const v = document.querySelector('#view'), ev = (n, [x, y]) => v.dispatchEvent(new PointerEvent(n, { bubbles: true, cancelable: true, pointerId: 77, pointerType: 'pen', pressure: 0.4, clientX: x, clientY: y, buttons: 1 })), l = [pts[0]]; ev('pointerdown', pts[0]); for (let i = 1; i < pts.length; i++) { const a = pts[i - 1], b = pts[i], n = Math.ceil(Math.hypot(b[0] - a[0], b[1] - a[1]) / 6); for (let k = 1; k <= n; k++) l.push([a[0] + (b[0] - a[0]) * k / n + Math.sin(k) * 1.6, a[1] + (b[1] - a[1]) * k / n + Math.cos(k * 1.3) * 1.6]); } l.slice(1).forEach((q) => ev('pointermove', q)); if (rest) await new Promise((r) => setTimeout(r, 620)); ev('pointerup', l[l.length - 1]); }, [pts, rest]);
    const turns = () => f.evaluate(() => { const l = NB.ink.page.s, q = l[l.length - 1].p; let n = 0, was = null; for (let i = 3; i < q.length; i += 3) { const x = q[i] - q[i - 3], y = q[i + 1] - q[i - 2]; if (Math.hypot(x, y) < 0.1) continue; const a = Math.atan2(y, x); if (was !== null && Math.abs(Math.atan2(Math.sin(a - was), Math.cos(a - was))) > 0.2) n++; was = a; } return n; });
    await pen([[280, 190], [420, 194], [424, 280], [278, 276], [281, 193]], true); assert.equal(await turns(), 3, 'a box has square corners'); await pen([[520, 280], [590, 190], [660, 278], [522, 281]], true); assert.equal(await turns(), 2, 'a triangle'); await pen([[280, 330], [282, 480], [470, 476]], true); assert.equal(await turns(), 7, 'axes, with an arrow on each');
    await pen([[300, 560], [340, 600], [380, 560], [420, 600]]); const n = await f.evaluate(() => NB.ink.page.s.length), dark = () => f.evaluate(() => { const c = Q.snap(NB.ink.page, null, 1), d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; let k = 0; for (let i = 0; i < d.length; i += 4) if (d[i + 2] > 90 && d[i] < 60) k++; return k; }), was = await dark();
    await f.click('[data-tool=tape]'); await pen([[270, 545], [450, 615]]); assert.deepEqual(await f.evaluate(() => [NB.ink.page.s.length, NB.ink.page.s.slice(-1)[0].k]), [n + 1, 't']); assert.equal(await dark(), was, 'tape is not on a copied page'); await f.click('[data-tool=pen]');
    const at = () => f.evaluate(([x, y]) => { const c = [...document.querySelectorAll('canvas.ink')].find((k) => { const r = k.getBoundingClientRect(); return y > r.top && y < r.bottom && x > r.left && x < r.right; }), r = c.getBoundingClientRect(), z = c.width / r.width; return c.getContext('2d').getImageData((x - r.left) * z, (y - r.top) * z, 1, 1).data[3]; }, [440, 610]);
    assert.equal(await at(), 255); await pen([[440, 610]]); assert.ok(await at() < 60, 'a tap lifts it'); await pen([[440, 610]]); assert.equal(await at(), 255, 'and another puts it back'); assert.equal(await f.evaluate(() => NB.ink.page.s.length), n + 1, 'without leaving a dot');
    assert.deepEqual(await f.evaluate(async () => { await NB.flush(); return new Promise((ok) => { const r = indexedDB.open('arete-notebook', 1); r.onsuccess = () => { const g = r.result.transaction('pages').objectStore('pages').get(NB.ink.page.id); g.onsuccess = () => { r.result.close(); ok(g.result.s.length); }; }; }); }), n + 1); await p.context().close();
  };

  // no name on the topic wall is cut in the middle of a word
  const wall = async () => {
    const p = await open(), all = []; await p.goto(url + '#/wheel');
    for (const [w, h] of [[1180, 820], [1024, 768], [820, 1180], [1366, 768], [1920, 1080]]) for (const s of ['maths', 'cs', 'econ']) {
      await p.setViewportSize({ width: w, height: h }); await p.click(`[data-act=v4subj][data-s=${s}]`); await p.waitForTimeout(250);
      const cut = await p.evaluate(() => [...document.querySelectorAll('.tq:not(.tall) b')].filter((b) => {
        const t = b.firstChild, r = document.createRange(); let y = null, bad = false; for (let i = 0; i < t.length; i++) { r.setStart(t, i); r.setEnd(t, i + 1); const l = r.getClientRects(), q = l[l.length - 1]; if (!q || !q.width) continue; if (y !== null && q.top > y + 4 && /[a-z]/i.test(t.data[i]) && /[a-z]/i.test(t.data[i - 1])) bad = true; y = q.top; } return bad;
      }).map((b) => b.textContent)); all.push(...cut.map((n) => `${n.replace(/\u00ad/g, '')} at ${w}`));
    } assert.deepEqual(all, []);
    await p.context().close();
  };
  try { await Promise.all([paper('reload'), paper('close'), notebook(), scroll(), style(), shapes(), wall()]); assert.deepEqual(errors, []); console.log('Space checks passed'); }
  finally { await browser.close(); server.close(); }
})().catch((e) => { console.error(e); process.exit(1); });

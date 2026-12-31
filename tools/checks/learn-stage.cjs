// The Learn stage in the real app: a Comp Sci card you have never met is explained first, with one easy question. Nothing on it is kept.
// node tools/checks/learn-stage.cjs   (needs Playwright). SHOTS=<folder> saves pictures
const assert = require('node:assert/strict'), http = require('http'), fs = require('fs'), path = require('path'), SHOTS = process.env.SHOTS;
(async () => {
  const { chromium } = require('playwright'), root = path.join(__dirname, '../..'), TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.woff2': 'font/woff2' };
  let lost = false; // pretends the Learn file cannot be fetched
  const srv = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split('?')[0]).replace(/\/$/, '/index.html')); fs.readFile(f, (e, b) => { const no = e || (lost && /learn-c-/.test(f)); r.writeHead(no ? 404 : 200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' }); r.end(no ? '' : b); }); }).listen(0); await new Promise((d) => srv.once('listening', d));
  const br = await chromium.launch(), at = 'http://localhost:' + srv.address().port;
  const app = async (view) => {
    const p = await (await br.newContext({ viewport: view, deviceScaleFactor: SHOTS ? 2 : 1, hasTouch: true, reducedMotion: 'reduce', serviceWorkers: 'block' })).newPage(); p.errs = [];
    await p.route((u) => u.hostname !== 'localhost', (r) => r.abort()); p.on('pageerror', (e) => (/reading 'update'/.test(e.message) && /app\.js/.test(e.stack) ? 0 : p.errs.push(e.stack)));
    await p.goto(at + '/#/cards'); await p.waitForFunction(() => !!(window.A && A.state && A.playCards && A.state.cards.length > 500));
    p.f = p.frameLocator('#playbox iframe'); p.deal = async (id) => { await p.evaluate((i) => A.acts.fcPlayOne({ dataset: { id: 'play-' + i, name: 'One' } }), id); await p.f.locator('.card').first().waitFor(); await p.waitForTimeout(150); };
    p.kept = () => p.evaluate(() => JSON.stringify([A.state.cards, A.state.revlog, A.state.cardRate, A.state.ratings, A.state.elo, A.ui.review.pend || null, A.ui.review.list]));
    p.learn = p.f.locator('.card.learn'); p.shot = async (n) => { if (SHOTS) { await p.waitForTimeout(700); await p.screenshot({ path: path.join(SHOTS, n + '.png') }); } }; return p;
  };
  try {
    const p = await app({ width: 820, height: 1180 }), f = p.f, L = p.learn;
    /* first time: Learn, then the easy question, then the card. Nothing is kept */
    await p.deal('cs-mar'); assert.equal(await L.count(), 1, 'Learn comes first'); assert.equal(await f.locator('.card').count(), 1, 'and nothing else is on the page'); assert.equal(await L.locator('.idea li').count(), 2); assert.equal(await L.locator('.lbd').count(), 1);
    const was = await p.kept(); await p.shot('1-learn'); await L.locator('[data-on]').tap(); assert.equal(await L.locator('.idea').count(), 0, 'the explanation is hidden while it asks'); assert.equal(await L.locator('[data-on]').isDisabled(), true);
    await L.locator('.opt', { hasText: '99' }).tap(); await p.shot('2-ask'); await L.locator('[data-on]').tap(); assert.match(await L.innerText(), /Not quite/i); await p.shot('3-told');
    await L.locator('[data-again]').tap(); assert.equal(await L.locator('.idea li').count(), 2, 'it can be read again'); await L.locator('[data-on]').tap(); await L.locator('.opt', { hasText: /^\W*\d?\W*12$/ }).tap(); await L.locator('[data-on]').tap(); assert.match(await L.innerText(), /That’s it/i);
    assert.equal(await p.kept(), was, 'the easy question changes nothing'); await L.locator('[data-on]').tap(); await f.locator('.fr textarea').waitFor(); assert.equal(await L.count(), 0); assert.equal(await p.kept(), was, 'nor does finishing Learn');
    /* "I don't know this" opens it again, and the mark already given stays */
    await f.locator('[data-idk]').tap(); await f.locator('.flip.turned').waitFor(); await p.waitForTimeout(700); const pend = await p.kept(); await p.shot('4-dont-know'); await f.locator('[data-learn]').tap(); assert.equal(await L.count(), 1); assert.equal(await f.locator('.verdict').isVisible(), false, 'the answer is out of sight');
    await L.locator('[data-on]').tap(); await L.locator('.opt').first().tap(); await L.locator('[data-on]').tap(); await L.locator('[data-on]').tap(); assert.equal(await f.locator('.verdict').isVisible(), true, 'back to the answer'); assert.equal(await p.kept(), pend, 'learning it again changes nothing');
    await f.locator('#nx').tap(); await p.waitForTimeout(300); assert.equal(await p.evaluate(() => A.state.cards.find((c) => c.pid === 'cs-mar').reps), 1);
    await p.deal('cs-mar'); assert.equal(await L.count(), 0, 'a card already answered goes straight to its question');
    /* skipping, and coming back to the same card before answering it */
    await p.deal('cs-buses'); const b4 = await p.kept(); await L.locator('[data-skip]').tap(); await f.locator('.fr').waitFor(); assert.equal(await p.kept(), b4, 'skipping changes nothing'); assert.match(await f.locator('.fr .dn').innerText(), /J ·/, 'a new card starts at J');
    await p.evaluate(() => { location.hash = '#/cards'; }); await p.waitForTimeout(200); await p.evaluate(() => { location.hash = '#/cards/study'; }); await p.waitForTimeout(500); assert.equal(await L.count(), 0, 'it is not shown twice in a session');
    /* a card answered right never shows it, and one studied before it had a J does not drop to J */
    await p.evaluate(() => { const c = A.state.cards.find((x) => x.pid === 'cs-bottleneck'); Object.assign(c, { reps: 2, queue: 'review' }); }); await p.deal('cs-bottleneck'); assert.equal(await L.count(), 0); assert.match(await f.locator('.fr .dn').innerText(), /Q ·/);
    /* keys: Enter goes on, a number picks */
    await p.deal('cs-cir'); await f.locator('body').press('Enter'); assert.equal(await L.locator('.opt').count(), 4); await f.locator('body').press('2'); assert.equal(await L.locator('[data-on]').isEnabled(), true); await f.locator('body').press('Enter'); assert.equal(await L.locator('.opt').count(), 0); await f.locator('body').press('Enter'); await f.locator('.fr textarea').waitFor(); assert.equal(await f.locator('.flip.turned').count(), 0, 'Enter does not run on into the card');
    /* Maths and Economics never have it */
    for (const s of ['econ', 'maths']) { const id = await p.evaluate((s) => Object.keys(A.playCards.index || window.PLAYIX && PLAYIX.cards || {}).find((k) => k.startsWith(s === 'econ' ? 'ec-' : 'ma-')) || A.state.cards.find((c) => c.pid && c.pid.startsWith(s === 'econ' ? 'ec-' : 'ma-') && !c.reps).pid, s); await p.deal(id); assert.equal(await L.count(), 0, s); }
    /* a sprint's clock stops while you learn */
    await p.evaluate(() => { const c = A.state.cards.find((x) => x.pid === 'cs-alu'); A.fc.start('', true, { ids: [c.id], label: 'x' }); }); await L.waitFor(); assert.equal(await f.locator('.clock').count(), 0); const s0 = await p.evaluate(() => A.ui.review.start); await p.waitForTimeout(1200); await L.locator('[data-skip]').tap(); await f.locator('.fr').waitFor(); assert.ok(await p.evaluate(() => A.ui.review.start) - s0 >= 1000, 'the clock was stopped'); assert.equal(await f.locator('.clock').innerText(), '0:00');
    assert.deepEqual(p.errs, []);
    /* no Learn file, no problem */
    lost = true; const q = await app({ width: 1180, height: 820 }); await q.deal('cs-mar'); await q.f.locator('.fr textarea').waitFor(); assert.equal(await q.learn.count(), 0); lost = false;

    /* every Learn screen fits: iPad both ways, and a phone */
    const c = await br.newPage({ reducedMotion: 'reduce' }); await c.goto(at + '/play/index.html'); const cards = fs.readdirSync(path.join(root, 'play')).filter((x) => /^(cards-(cs|first)|learn)-?.*\.js$/.test(x)); await c.evaluate(async (l) => { for (const x of l) await PLAY.load(x); }, cards); let n = 0;
    for (const [w, h] of [[820, 1180], [1180, 820], [390, 844]]) {
      await c.setViewportSize({ width: w, height: h });
      const bad = await c.evaluate(([tall]) => { const bad = []; for (const id in LEARN) { PLAY.learn(CARDS.find((x) => x.id === id), { left: 3, done: 1 }, () => {}); const wide = () => document.documentElement.scrollWidth > innerWidth || [...document.querySelectorAll('.learn .foot button')].some((x) => x.getBoundingClientRect().right > document.querySelector('.learn').getBoundingClientRect().right); if (wide() || (tall && document.documentElement.scrollHeight > innerHeight + 1)) bad.push(id); document.querySelector('.learn [data-on]').click(); if (wide()) bad.push(id + ' question'); document.querySelector('.learn .opt').click(); document.querySelector('.learn [data-on]').click(); if (wide()) bad.push(id + ' answer'); } return bad; }, [w > 500]);
      assert.deepEqual(bad, [], w + ' wide'); n = await c.evaluate(() => Object.keys(LEARN).length);
    }
    /* a fix Leith made to an earlier wording of a card still counts after the card is changed here (`was`), and one for some other wording does not */
    const kept = await c.evaluate(async () => { const own = CARDS.find((x) => x.was), out = []; for (const base of [own.was[0], 'other']) out.push((await PLAY.current('cards-cs-architecture.js', own.id, { base, card: { ...own, why: 'mine' } })).card.why === 'mine'); return out; });
    assert.deepEqual(kept, [true, false]);
    console.log(`All good: ${n} Learn screens`);
  } finally { await br.close(); srv.close(); }
})().catch((e) => { console.error(e); process.exit(1); });

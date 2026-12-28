// A card you don't know is learnt in the session: it comes back after about 3 cards until it gets full marks, once more after about
// 10, and then waits for tomorrow, with at most 4 goes in a day. "I don't know this" shows the answer on every card.
// node tools/checks/learn-cards.cjs   (needs Playwright). SHOTS=<folder> saves pictures
const assert = require('node:assert/strict'), http = require('http'), fs = require('fs'), path = require('path');
(async () => {
  const { chromium } = require('playwright'), root = path.join(__dirname, '../..'), TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.woff2': 'font/woff2' };
  const srv = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split('?')[0]).replace(/\/$/, '/index.html')); fs.readFile(f, (e, b) => { r.writeHead(e ? 404 : 200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' }); r.end(e ? '' : b); }); }).listen(0); await new Promise((d) => srv.once('listening', d));
  const br = await chromium.launch(), at = 'http://localhost:' + srv.address().port;
  try {
    const page = await (await br.newContext({ serviceWorkers: 'block' })).newPage(), errors = [];
    await page.route((u) => u.hostname !== 'localhost', (r) => r.abort()); page.on('pageerror', (e) => (/reading 'update'/.test(e.message) && /app\.js/.test(e.stack) ? 0 : errors.push(e.stack)));
    await page.goto(at + '/#/cards'); await page.waitForFunction(() => !!(window.A && A.state && A.playCards && A.state.cards.length > 500));
    // plays a session without the card page. ans(id, times asked before) is the grade. Returns the order and what is left
    await page.evaluate(() => {
      A.save = () => {}; A.render = () => {}; const clean = JSON.stringify(A.state.cards), SQL = 'c-databases-and-sql';
      window.run = ({ n, miss, whole, big, jump }) => {
        const F = A.fc; A.state.cards = JSON.parse(clean); A.state.revlog = []; A.state.cardTopics = { [SQL]: { on: 1, t: 1 } }; if (big) A.state.cardTopics = {};
        const all = A.state.cards.filter((c) => (big ? /^ma-big-/.test(c.pid || '') : c.topicId === SQL && c.queue === 'new')).slice(0, n), ids = all.map((c) => c.id), met = [];
        A.state.cards = all; A.ui.review = { deck: '', sprint: false, cram: whole ? 'All' : '', list: whole ? ids.slice() : [], day: F.dayStart(), cur: null, flipped: false, got: [], start: Date.now(), again: 0, hard: 0, good: 0, easy: 0, n: 0, sinceNew: 0, undo: [], done: false };
        const s = A.ui.review, order = [], times = {}; F.newLimit = () => 99; F.advance();
        for (let i = 0; i < 200 && !s.done; i++) {
          if (!met.includes(s.cur)) met.push(s.cur); // cards are numbered in the order they first come up
          const id = s.cur, k = met.indexOf(id), t = times[id] = (times[id] || 0) + 1, g = miss[k] ? miss[k][Math.min(t, miss[k].length) - 1] : 2; order.push(k);
          s.pend = { id, g, lv: 'Q', seen: {}, ms: 5000, got: 1, total: 1 }; A.playCards.settle();
          if (jump === i) { F.undo(); order.push('undo'); s.pend = { id, g, lv: 'Q', seen: {}, ms: 5000, got: 1, total: 1 }; A.playCards.settle(); }
        }
        return { order, done: s.done, left: met.map((id) => A.state.cards.find((c) => c.id === id)).map((c) => [c.queue, c.ivl]) };
      };
    });
    const run = (o) => page.evaluate((x) => window.run(x), o), where = (r, k) => r.order.map((x, i) => (x === k ? i : -1)).filter((i) => i >= 0);
    for (const whole of [false, true]) {
      const name = whole ? 'whole topic' : 'Today';
      let r = await run({ n: 25, whole, miss: { 0: [0, 2, 2] } }); { const w = where(r, 0); assert.deepEqual([w[1] - w[0], w[2] - w[1], w.length], [4, 11, 3], name + ': 3 cards between, then 10'); }
      assert.deepEqual(r.left[0], ['review', 1]); assert.ok(r.done);
      r = await run({ n: 25, whole, miss: { 0: [0, 0, 2, 2] } }); { const w = where(r, 0); assert.deepEqual([w[1] - w[0], w[2] - w[1], w.length], [4, 4, 4], name + ': missed twice, asked again soon'); } // the 4th go is the last
      r = await run({ n: 25, whole, miss: { 0: [0] } }); assert.equal(where(r, 0).length, 4, name + ': never more than 4 goes'); assert.deepEqual(r.left[0], ['review', 1]); assert.ok(r.done);
      r = await run({ n: 25, whole, miss: { 0: [0, 1, 2, 2] } }); assert.equal(where(r, 0).length, 4, name + ': half marks is not learnt yet');
      r = await run({ n: 25, whole, miss: { 0: [1], 1: [2] } }); assert.deepEqual([where(r, 0).length, where(r, 1).length], [1, 1], name + ': a card you half know or know is asked once, as before'); assert.equal(r.left[0][1], 1);
      r = await run({ n: 12, whole, miss: Object.fromEntries(Array.from({ length: 12 }, (_, i) => [i, [0]])) }); assert.ok(r.done, name + ': missing everything still ends'); assert.equal(r.order.length, 48);
      r = await run({ n: 1, whole, miss: { 0: [0, 2, 2] } }); assert.ok(r.done); assert.equal(r.order.length, 3);
      r = await run({ n: 25, whole, miss: { 0: [0, 0, 2, 2] }, jump: 0 }); assert.ok(r.done, name + ': undo'); assert.deepEqual(r.left[0], ['review', 1]); assert.equal(where(r, 0).length, 4);
    }
    const b = await run({ n: 3, big: true, miss: { 0: [0] } }); assert.equal(where(b, 0).length, 2, 'a long Maths question is asked once more at most'); assert.ok(b.done);
    // a new day starts the count again, and what the card says matches what happens
    const o = await page.evaluate(() => { const P = A.playCards, F = A.fc, now = Date.now(), c = { id: 'x', type: 'play', pid: 'zz', queue: 'learn', step: 0, goes: { d: F.dayStart(now) - 86400000, n: 4 }, ease: 2.5 }; return [F.next(c, 0, now).queue, F.next({ ...c, goes: { d: F.dayStart(now), n: 3 } }, 0, now).queue, P.gap({ step: 0 }), P.gap({ step: 1 })]; });
    assert.deepEqual(o, ['learn', 'review', 3, 10]); assert.deepEqual(errors, []);

    // the button, on every level of every card
    const card = await br.newPage({ viewport: { width: 390, height: 800 } }); await card.goto(at + '/play/index.html');
    const files = fs.readdirSync(path.join(root, 'play')).filter((f) => /^cards-.*\.js$/.test(f));
    const seen = await card.evaluate(async (l) => {
      for (const f of l) await PLAY.load(f); const bad = []; let n = 0;
      for (const c of CARDS) for (const lv of ['J', 'Q', 'K']) {
        if (!c[lv]) continue; n++; let r = null;
        try {
          PLAY.draw(c, lv, { left: 9, done: 2, force: 0, backIn: () => 'x', marked: (x) => { r = x; }, next() {}, say() {} }); document.querySelector('[data-idk]').click();
          const b = document.querySelector('.face.bk'); if (!r || r.g !== 0 || r.got !== 0) bad.push(c.id + lv + ' grade');
          if (b.querySelector('[data-ap],[data-off]') || /undefined|NaN|You picked|✗/.test(b.textContent)) bad.push(c.id + lv + ' leftovers');
          if ([...b.querySelectorAll(':scope > .part')].some((e) => !e.textContent.trim())) bad.push(c.id + lv + ' shows nothing');
        } catch (e) { bad.push(c.id + lv + ' ' + e.message); }
      }
      return { n, bad };
    }, files);
    assert.deepEqual(seen.bad.slice(0, 20), []);
    await card.evaluate(() => PLAY.draw(CARDS.find((c) => c.id === 'cs-relational-vs-other'), 'Q', { left: 9, done: 2, force: 0, backIn: () => 'x', marked() {}, next() {}, say() {} })); await card.waitForTimeout(700);
    const room = () => card.evaluate(() => { const f = document.querySelector('.fr .foot'), k = [...f.querySelectorAll('button:not([hidden])')].map((x) => x.getBoundingClientRect()), c = document.querySelector('.card').getBoundingClientRect(); return [...f.querySelectorAll('button:not([hidden])')].every((x) => x.scrollWidth <= x.clientWidth + 1) && k.every((x) => x.left >= c.left && x.right <= c.right - 34) && k[0].right <= k[1].left; });
    if (process.env.SHOTS) await card.screenshot({ path: path.join(process.env.SHOTS, 'phone.png') }); assert.ok(await room(), 'both buttons fit on a phone');
    await card.click('[data-idk]'); await card.waitForTimeout(900); await card.click('[data-turn]'); await card.waitForTimeout(900); if (process.env.SHOTS) await card.screenshot({ path: path.join(process.env.SHOTS, 'phone2.png') }); assert.ok(await room(), 'and after it is turned over');
    // "Claude helped me": the marks stay on show, but it counts as not known yet. Pressing it again takes that back
    const help = await card.evaluate(() => {
      const out = [], c = CARDS.find((x) => x.id === 'cs-relational-vs-other'); let r = null;
      PLAY.draw(c, 'Q', { left: 9, done: 2, force: 0, backIn: (g) => 'grade ' + g, marked: (x) => { r = x; }, next() {}, say() {} });
      document.querySelectorAll('.fr textarea, .fr input').forEach((e, i) => { e.value = ['fixed tables', 'no fixed structure, flexible', 'data is consistent', 'large varied data'][i]; e.dispatchEvent(new Event('input', { bubbles: true })); });
      document.querySelector('#check').click(); const b = document.querySelector('.bk'), look = () => out.push([r.g > 0, r.got, r.lv, b.querySelector('.chip.g').textContent, b.querySelector('h2').textContent]);
      look(); b.querySelector('[data-help]').click(); look(); b.querySelector('[data-help]').click(); look(); return out;
    });
    assert.equal(help[0][1], 4); assert.equal(help[0][0], true); assert.deepEqual(help[1], [false, 4, 'Q', 'With help', 'Full marks']); assert.deepEqual(help[2], help[0]);
    console.log('Learn cards checks passed:', seen.n, 'card levels');
  } finally { await br.close(); srv.close(); }
})().catch((e) => { console.error(e); process.exit(1); });

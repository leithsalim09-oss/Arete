// A marked card turns back to its question and can be sent to Claude. Plays one card of every kind on the card page.
// Run with node tools/checks/teach-card.cjs (needs Playwright). SHOTS=folder saves pictures, WORDS=1 prints what is sent.
const assert = require('node:assert/strict'), path = require('path'), { open } = require('../play/page.js'), SHOTS = process.env.SHOTS;
(async () => {
  const errs = [], { b, p } = await open([], errs, { viewport: { width: 1440, height: 900 }, deviceScaleFactor: 2 });
  await p.evaluate(() => {
    window.sent = []; window.opened = []; window.saved = [];
    window.open = (u) => { opened.push(u); };
    Object.defineProperty(navigator, 'clipboard', { value: { writeText: async (t) => { sent.push(t); } } });
    window.deal = (id, lv) => { const card = CARDS.find((c) => c.id === id); PLAY.draw(card, lv, { left: 5, done: 2, force: 0, backIn: () => 'It is <b>back tomorrow</b>.', marked: (r) => saved.push(r), next: () => { window.nexted = true; }, say() {}, close() {}, undo() {} }); };
  });
  const shot = async (n) => { if (SHOTS) { await p.waitForTimeout(800); await p.screenshot({ path: path.join(SHOTS, n + '.png') }); } };
  const back = () => p.locator('.flip.turned').waitFor(), front = () => p.locator('.flip:not(.turned)').waitFor();

  /* a typed answer: turn it over, read it, turn it back, send it, go on */
  await p.evaluate(() => deal('cs-hash-purpose', 'Q')); assert.equal(await p.locator('.fr [data-send]').isVisible(), false);
  await p.locator('.fr textarea').fill('a mathematical function that calculates fixed values'); await p.locator('#check').click(); await back(); await shot('1-marked');
  await p.locator('[data-turn]').click(); await front(); await p.waitForTimeout(700); await shot('2-turned-over');
  assert.equal(await p.locator('.fr textarea').inputValue(), 'a mathematical function that calculates fixed values'); assert.equal(await p.locator('#check').innerText(), 'See the marks');
  assert.equal(await p.locator('.fr .ans').evaluate((e) => e.inert), true);
  await p.keyboard.press('Enter'); await back(); await p.waitForTimeout(700);
  assert.equal(await p.evaluate(() => saved.length), 1, 'turning it over marks it once'); assert.equal(await p.evaluate(() => !!window.nexted), false);
  await p.locator('[data-turn]').click(); await front(); await p.waitForTimeout(700); await p.locator('.fr [data-send]').click(); await p.waitForFunction(() => sent.length === 1);
  const words = await p.evaluate(() => sent[0]); if (process.env.WORDS) console.log(words);
  for (const w of ['hashing', 'calculates fixed values', 'out of 2', 'Eduqas A level Computer Science']) assert.ok(words.includes(w), w);
  assert.match(await p.evaluate(() => opened[0]), /^https:\/\/claude\.ai\/new\?q=Teach%20me/); await shot('3-sent');
  await p.keyboard.press('Escape'); await p.locator('#check').click(); await back(); await p.waitForTimeout(700); await p.locator('#nx').click(); await p.waitForFunction(() => window.nexted);

  /* every kind: marked wrong, it gives the question, the marking and no leftovers */
  const kinds = await p.evaluate(() => { const by = {}; CARDS.forEach((c) => ['J', 'Q', 'K'].forEach((lv) => { if (!c[lv]) return; PK.level(c, lv, 0).parts.forEach((x) => { by[x.kind] = by[x.kind] || [c.id, lv]; }); })); return by; });
  for (const [k, [id, lv]] of Object.entries(kinds)) {
    const n = await p.evaluate(() => sent.length);
    // the answer goes straight into the part, the way play/test-card.js marks cards, so no kind has to be clicked through
    const got = await p.evaluate(async ([id, lv]) => {
      deal(id, lv); const c = CARDS.find((x) => x.id === id), was = {};
      const L = PK.level(c, lv, 0); L.parts.forEach((x) => { was[x.kind] = PK.KINDS[x.kind]; });
      const fake = {}; Object.keys(was).forEach((k) => { fake[k] = { ...was[k], ready: () => true, mark: (q, st) => { if (['type', 'sql', 'asm', 'algo', 'bool'].includes(k)) st.val = st.val || 'x\n  y'; try { return was[k].mark(q, st); } catch (e) { return { got: 0, total: 1, html: '<p>Not answered</p>' }; } } }; });
      Object.assign(PK.KINDS, fake); let err = ''; try { deal(id, lv); for (let i = 0; i < 12 && !document.querySelector('.flip.turned'); i++) document.querySelector('#check').click(); document.querySelector('.bk [data-send]').click(); } catch (e) { err = e.stack; }
      Object.assign(PK.KINDS, was); await 0; return err;
    }, [id, lv]);
    assert.equal(got, '', k + ' ' + id); await p.waitForFunction((n) => sent.length > n, n);
    const t = await p.evaluate(() => sent[sent.length - 1]); if (process.env.WORDS) console.log(`\n===== ${k} ${id} ${lv} (${t.length})\n${t}`);
    assert.doesNotMatch(t, /undefined|\[object|\[\[\d+\]\]|<\/?(p|div|span|td|b|br)\b|\u0001/, k); assert.match(t, /THE QUESTION\n\S/, k); assert.match(t, /HOW IT WAS MARKED\n\S/, k);
  }

  /* iPad: the share sheet instead */
  await p.setViewportSize({ width: 1180, height: 820 });
  await p.evaluate(() => { Object.defineProperty(navigator, 'maxTouchPoints', { value: 5 }); Object.defineProperty(navigator, 'userAgent', { value: 'Macintosh Safari' }); navigator.share = async (d) => { window.shared = d; }; opened.length = 0; deal('cs-hash-purpose', 'Q'); });
  await p.locator('.fr textarea').fill('a function'); await p.locator('#check').click(); await back(); await p.waitForTimeout(700); await shot('4-ipad');
  await p.locator('.bk [data-send]').click(); assert.match(await p.evaluate(() => shared.text), /^Teach me/); assert.equal(await p.evaluate(() => opened.length), 0);
  await p.setViewportSize({ width: 390, height: 844 }); await p.locator('[data-turn]').click(); await front(); await shot('5-phone');
  assert.equal(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), true);
  assert.deepEqual(errs, []); console.log(`All good: ${Object.keys(kinds).length} kinds of card`); await b.close();
})().catch((e) => { console.error(e); process.exit(1); });

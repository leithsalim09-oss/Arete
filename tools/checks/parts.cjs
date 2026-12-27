// Half a revised topic: only the parts that are done are tested (docs/revise.md, "Half a topic"). node tools/checks/parts.cjs   (needs Playwright)
// SHOTS=<folder> also saves pictures of the pages at iPad size.
const assert = require('node:assert/strict'), http = require('http'), fs = require('fs'), path = require('path');
(async () => {
  const { chromium } = require('playwright'), root = path.join(__dirname, '../..'), TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.woff2': 'font/woff2' };
  const srv = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split('?')[0]).replace(/\/$/, '/index.html')); fs.readFile(f, (e, b) => { r.writeHead(e ? 404 : 200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' }); r.end(e ? '' : b); }); }).listen(0);
  const br = await chromium.launch(), LAB = 'e-the-labour-market', D = 'Demand for labour', S = 'Supply of labour', W = 'Wages in a competitive market', M = 'Monopsony and trade unions';
  try {
    const page = await (await br.newContext({ serviceWorkers: 'block', viewport: { width: 1180, height: 820 }, hasTouch: true })).newPage(), errors = [];
    const shot = async (n) => { if (process.env.SHOTS) await page.screenshot({ path: path.join(process.env.SHOTS, n + '.png') }); };
    await page.route((u) => u.hostname !== 'localhost', (r) => r.abort());
    page.on('pageerror', (e) => (/reading 'update'/.test(e.message) && /app\.js/.test(e.stack) ? 0 : errors.push(e.stack)));
    await page.clock.setFixedTime(new Date('2026-12-25T22:00:00'));
    await page.goto('http://localhost:' + srv.address().port + '/#/revise'); await page.waitForFunction(() => !!(window.A && A.state && A.revise && A.parts && A.state.questions.length > 3000));

    // the map: every Economics card has a part, every part is a real sub-topic of the bank with questions, and nothing is misspelt
    const map = await page.evaluate(() => {
      const P = A.parts, econ = Object.values(A.playCards.IDX).filter((d) => d.subj === 'econ'), ids = new Set(econ.map((d) => d.pid)), bad = [], gone = [];
      econ.forEach((d) => { const l = P.cardParts(d.pid); if (!l.length) bad.push('no part: ' + d.pid + ' (' + d.name + ')'); if (!l.every((n) => P.of(d.topicId).includes(n))) bad.push('wrong topic: ' + d.pid); });
      Object.entries(P.ECON).forEach(([t, o]) => {
        if (!A.topic(t)) bad.push('no topic ' + t); const have = A.subtopicsOf('econ', t).map((x) => x[0]);
        Object.entries(o).forEach(([n, l]) => { if (!have.includes(n)) bad.push('no questions: ' + t + ' / ' + n); l.split(' ').filter(Boolean).forEach((p) => { if (!ids.has(p)) gone.push(p); }); });
        A.state.questions.filter((q) => q.topicId === t && q.pack === 'econ' && !o[q.subtopic] && o[q.subtopic] !== '').forEach((q) => bad.push('question off the map: ' + t + ' / ' + q.subtopic));
      });
      A.subject('econ').topics.forEach((t) => { if (!P.ECON[t.id]) bad.push('no parts for ' + t.id); });
      return { bad: [...new Set(bad)], gone, split: ['maths', 'cs'].map((s) => A.subject(s).topics.filter((t) => P.of(t.id).length).map((t) => t.name)) };
    });
    console.log('Maths and Comp Sci topics with parts:', map.split.map((l) => l.length + ' (' + l.slice(0, 9).join('; ') + ')').join(', ')); assert.deepEqual(map.bad, []);
    if (map.gone.length) console.log('In parts.js with no card (a card still to be merged, or a removed one):', map.gone.length, map.gone.slice(0, 4).join(' '));

    // put the topic on today's list, then tap two parts on the page, as on an iPad
    await page.evaluate((id) => { const R = A.revise; R.list(); for (let i = 0; i < 20 && !R.list().some((p) => p.id === id); i++) R.more('econ'); A.save(); A.render(); }, LAB);
    const tap = (n) => page.locator(`.tparts [data-t="${LAB}"][data-p="${n}"]`).tap();
    const look = () => page.evaluate((id) => {
      const F = A.fc, x = A.qtodayInput(), t = x.topics.find((z) => z.id === id), subs = (l) => [...new Set(l.map((q) => q.subtopic))].sort();
      const plan = A.paperPlan({ subjectId: 'econ', topicIds: [id], marks: 25, grade: 'A', kind: '', done: A.parts.partly(id) });
      return { on: A.playCards.topicOn('econ', id), today: F.all().filter((c) => c.topicId === id && !A.playCards.held(c)).map((c) => c.pid).sort(), quali: subs(A.qualiPool({ subject: 'econ', topic: id, fmt: 'exam' })), mcq: subs(A.qualiPool({ subject: 'econ', topic: id, fmt: 'mcq' })), bank: t.bank, paper: subs(plan.qs), done: A.parts.done(id), left: A.revise.after('econ', 99).some((z) => z.id === id) || A.revise.list().some((p) => p.id === id && !A.revise.done(p)) };
    }, LAB);
    const none = await look(); assert.deepEqual([none.on, none.today, none.done, none.left], [false, [], [], true]);
    await shot('1-before'); assert.equal(await page.locator('.tparts [data-act=rvPart]').count(), 0, 'nothing in the way until it is asked for'); await page.locator(`[data-act=rvParts][data-t="${LAB}"]`).tap(); await tap(D); await tap(S); const two = await look(); await page.locator(`.rvr:has([data-t="${LAB}"])`).scrollIntoViewIfNeeded(); await shot('2-two-parts');
    console.log('With two parts done:', JSON.stringify(two));
    assert.deepEqual([two.on, two.done, two.left], [false, [D, S], true]);
    assert.ok(two.today.includes('ec-def-mrp') && two.today.includes('ec-sort-labour') && !two.today.some((p) => /monopsony|union|nmw|minwage|nlw|disc|ec-labour-demand/.test(p)));
    [two.quali, two.mcq, two.paper].forEach((l) => assert.ok(l.length && l.every((n) => [D, S].includes(n)), l.join()));
    assert.ok(two.bank >= 3, 'enough to qualify on');
    // a card needing two parts comes in with the second, and nothing on monopsony slips in under another name
    await tap(W); const three = await look(); assert.ok(three.today.includes('ec-labour-demand')); assert.ok(!two.today.includes('ec-labour-demand'));
    await page.locator(`.tparts [data-t="${LAB}"][data-p="The national minimum wage"]`).tap();
    assert.ok(await page.evaluate((id) => A.state.questions.filter((q) => q.topicId === id && A.parts.ok(q)).every((q) => !/monopson|only employer|one large employer/i.test(q.q)), LAB));
    // tapping again takes it back
    await tap('The national minimum wage'); await tap(W); assert.deepEqual((await look()).today, two.today);
    // the tick on a half done topic is only today's share, so it is never lost
    const tick = await page.evaluate((id) => { const R = A.revise, r = R.tick(id), on = A.playCards.topicOn('econ', id), back = R.tick(id); R.tick(id); A.save(); return [r, on, back]; }, LAB); assert.deepEqual(tick, ['part', false, 'open']);

    // tomorrow: it is first in Economics, with only what is left, and Today and Qualifying use the two parts
    await page.clock.setFixedTime(new Date('2026-12-26T10:00:00'));
    const next = await page.evaluate((id) => {
      const l = A.revise.list().filter((p) => p.sid === 'econ'), c = A.fc.readyCounts(''), again = JSON.parse(JSON.stringify(A.state)); A.upgradeCards(again);
      return { first: l[0].id, m: l[0].m + l[0].rest, cards: c.new, parts: again.cardTopics[id].parts, picks: A.v4.qualiPicks().map((p) => p.subjectId).sort() };
    }, LAB);
    console.log('Tomorrow:', JSON.stringify(next)); assert.equal(next.first, LAB); assert.ok(next.m > 40 && next.m < 115); assert.ok(next.cards > 0); assert.deepEqual(next.parts, [D, S]); assert.deepEqual(next.picks, ['cs', 'econ', 'maths']);
    // the topic's own page, and a quali on it
    await page.evaluate((id) => { location.hash = '#/wheel?t=' + id; }, LAB); await page.waitForSelector('.tdo .tparts'); await page.waitForTimeout(400); await shot('3-topic-page');
    const q = await page.evaluate((id) => { A.acts.qtStart({ dataset: { t: id } }); const p = A.rankedPlan(A.qualiPool(A.ui.qsel), 0.5); return p.segs ? p.segs.flatMap((g) => g.qs.concat(g.alt || [])).map((z) => z.subtopic) : p.error; }, LAB);
    assert.ok(Array.isArray(q) && q.length >= 3 && q.every((n) => [D, S].includes(n)), String(q));
    // a topic ticked whole by mistake: take a part off and its cards go
    const fix = await page.evaluate(({ id, M }) => { A.playCards.setTopic(id, true); const a = A.parts.done(id).length; A.revise.part(id, M); const pid = (p) => A.fc.all().some((c) => c.pid === p && !A.playCards.held(c)); return [a, A.parts.done(id).length, pid('ec-def-monopsony'), pid('ec-def-mrp')]; }, { id: LAB, M }); assert.deepEqual(fix, [6, 5, false, true]);
    // the last part finishes the topic, and that can be taken back
    const end = await page.evaluate(({ id, M }) => { const R = A.revise, r = R.part(id, M), on = A.playCards.topicOn('econ', id), p = R.list().find((x) => x.id === id), undo = R.tick(id); return [r, on, !!p, undo, A.parts.done(id).length]; }, { id: LAB, M }); assert.deepEqual(end, ['on', true, true, 'open', 5]);
    // started, but no part named: Qualifying and today's paper leave it alone. Naming one lets it back in
    const quiet = await page.evaluate(({ id, D }) => { A.state.cardTopics[id] = { on: 0, t: Date.now(), parts: [] }; A.state.revise.worked[id] = 60; const b = () => A.qtodayInput().topics.find((z) => z.id === id).bank, a = b(); A.revise.part(id, D); return [a, b() > 0]; }, { id: LAB, D }); assert.deepEqual(quiet, [0, true]);
    // two devices: the latest choice wins
    const both = await page.evaluate(({ id, D }) => { const a = JSON.parse(JSON.stringify(A.state)), b = JSON.parse(JSON.stringify(A.state)); b.cardTopics[id] = { on: 0, t: Date.now() + 5, parts: [D, 'Wage discrimination'] }; const out = { cards: [], cardDel: {} }; A.playCards.mergeOld(a, b, out); return out.cardTopics[id].parts.length; }, { id: LAB, D }); assert.equal(both, 2);
    // a Maths card that also uses another topic waits for that one too, new or already studied, and its progress is kept
    const need = await page.evaluate(() => {
      const P = A.parts, PC = A.playCards, F = A.fc, S = A.subject('maths'), at = (n) => S.topics.find((t) => t.name.split(' ')[0] === n), bad = [];
      Object.entries(P.NEEDS).forEach(([p, l]) => { const d = PC.IDX[p]; if (!d) { bad.push('no card ' + p); return; } l.split(' ').forEach((n) => { const t = at(n); if (!t || t.id === d.topicId) bad.push(p + ' / ' + n); }); });
      const card = (p) => F.all().find((c) => c.pid === p), out = (p) => PC.held(card(p)), area = at('1.8.2').id, par = at('1.3.2').id, sub = at('1.8.4').id, twice = at('1.5.5').id, r = { bad, home: card('ma-paramarea').topicId === par };
      S.topics.forEach((t) => PC.setTopic(t.id, false)); PC.setTopic(area, true);
      r.areas = F.all().filter((c) => c.subjectId === 'maths' && c.type === 'play' && !PC.held(c)).map((c) => c.pid).sort();
      PC.setTopic(sub, true); const c = card('ma-big-substitution'); Object.assign(c, { queue: 'review', ivl: 5, reps: 2, due: Date.now() - 1000 }); r.due = A.dueCards().some((x) => x.id === c.id);
      A.acts.fcRedo({ dataset: { topic: sub, mode: 'all' } }); r.whole = A.ui.review.list.map((id) => F.all().find((x) => x.id === id).pid).sort(); r.kept = [c.queue, c.ivl, c.reps];
      PC.setTopic(twice, true); r.back = A.dueCards().some((x) => x.id === c.id);
      PC.setTopic(area, false); PC.setTopic(par, true); r.alone = out('ma-paramarea'); PC.setTopic(area, true); r.both = out('ma-paramarea'); r.big = out('ma-big-parametric');
      const word = (q) => /parametric equations/i.test(q.q), pool = () => A.qualiPool({ subject: 'maths', topic: area, fmt: 'exam' }), many = pool().filter(word).length; PC.setTopic(par, false); r.quali = [many > 0, pool().some(word), pool().length > 20];
      PC.setTopic(twice, false); A.save(); return r;
    });
    console.log('Maths cards that need another topic:', JSON.stringify(need));
    assert.deepEqual(need, { bad: [], home: true, areas: ['ma-below', 'ma-big-area'], due: false, whole: ['ma-fof', 'ma-revchain', 'ma-subback', 'ma-substitution'], kept: ['review', 5, 2], back: true, alone: true, both: false, big: true, quali: [true, false, true] });
    await page.evaluate(() => { location.hash = '#/cards/topic?id=m-1-8-4-substitution-and-parts'; }); await page.waitForSelector('#fc-topic-cards'); assert.match(await page.locator('#fc-topic-cards').innerText(), /WAITS FOR 1\.5\.5 ADDITION/i); await page.waitForTimeout(300); await shot('5-waits-for');
    // a Maths card is a real question: every box has to be filled, and it is marked on all of them
    await page.locator('[data-act=fcPlayOne][data-id=play-ma-substitution]').tap(); const f = page.frameLocator('#playbox iframe'); await f.locator('input.num').first().waitFor(); await page.waitForTimeout(900); await shot('6-question');
    await f.locator('input.num').first().fill('1'); await f.locator('#check').tap(); await f.locator('.verdict').waitFor(); await page.waitForTimeout(900); await shot('7-marked');
    await page.setViewportSize({ width: 820, height: 1180 }); await page.evaluate(() => { location.hash = '#/revise'; }); await page.waitForSelector('.tparts'); await page.waitForTimeout(300); await shot('4-portrait');
    const small = await page.evaluate(() => [...document.querySelectorAll('.tparts button')].filter((b) => b.getBoundingClientRect().height < 44 || b.getBoundingClientRect().right > innerWidth).length); assert.equal(small, 0);
    assert.deepEqual(errors, []); console.log('Parts checks passed');
  } finally { await br.close(); srv.close(); }
})().catch((e) => { console.error(e); process.exit(1); });

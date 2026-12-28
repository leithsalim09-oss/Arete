// Run with node tools/checks/race-sim.cjs [1440x900] [maths|cs|econ] [page|split|race] (needs Playwright). In the real app, for each subject: opens the
// simulator, does today's quali there (rated, and it sets the grid), races, writes, reloads half way, marks and hands in, then checks that the paper, its
// marks, ratings and writing are saved once, that throwing one away leaves nothing, and that nothing is wider than the page.
// The last word is how the page is laid out: Full page unless you say. SHOTS=<folder> also saves pictures. DRIVE=1 leaves the 3D drive on. Subjects can run side by side, one to a process.
const http = require('node:http'), fs = require('node:fs'), path = require('node:path'), { chromium } = require('playwright'), root = path.join(__dirname, '..', '..');
const T = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.woff2': 'font/woff2', '.ttf': 'font/ttf', '.webp': 'image/webp', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg' };
const lost = []; const server = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split(/[?#]/)[0]).replace(/\/$/, '/index.html')); fs.readFile(f, (e, d) => { if (e) lost.push(q.url); r.writeHead(e ? 404 : 200, { 'content-type': T[path.extname(f)] || 'application/octet-stream' }); r.end(d); }); });
const [w, h] = (/^\d+x/.test(process.argv[2] || '') ? process.argv[2] : '1440x900').split('x').map(Number), words = process.argv.slice(2), only = words.find((x) => /^(maths|cs|econ)$/.test(x)), look = words.find((x) => /^(page|split|race)$/.test(x)) || 'page'; let bad = 0; const fail = (...m) => { bad++; console.log('FAIL', ...m); };
(async () => {
  await new Promise((k) => server.listen(0, k)); const url = `http://localhost:${server.address().port}/index.html`;
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader'] }), p = await (await b.newContext({ serviceWorkers: 'block', viewport: { width: w, height: h } })).newPage(); let asked = 0;
  p.setDefaultTimeout(12000); if (!process.env.DRIVE) await p.route('**/sim/drive.js', (r) => r.abort()); // the 3D drive is slow without a graphics card; the still pictures stand in
  p.on('pageerror', (e) => /reading 'update'/.test(e.message) || fail('error', e.message, (e.stack || '').split('\n')[1])); p.on('dialog', (d) => { asked++; d.accept(); });
  const open = async () => { await p.waitForFunction(() => window.A && A.state && A.state.questions.length > 1000); };
  const sim = async () => { const f = await (await p.waitForSelector('#sim')).contentFrame(); await f.waitForFunction(() => window.RACE); return f; };
  const shot = async (n) => { if (process.env.SHOTS) { await p.waitForTimeout(1200); await p.screenshot({ path: path.join(process.env.SHOTS, `${n}-${w}.png`) }); } };
  const door = async () => { await p.evaluate(() => { location.hash = '#/papers'; }); return sim(); };
  const scribble = async (f, i = 0) => { const pad = f.locator('.bk .pad[data-q]').nth(i); await pad.evaluate((z) => z.scrollIntoView({ block: 'start' })); const r = await pad.boundingBox(), y = Math.max(r.y + 30, 130); await p.mouse.move(r.x + 40, y); await p.mouse.down(); await p.mouse.move(r.x + 160, y + 20, { steps: 6 }); await p.mouse.up(); };
  const wide = async (f, at) => { const l = await f.evaluate(() => [...document.querySelectorAll('.scr')].filter((z) => z.scrollWidth > z.clientWidth + 2).length); if (l) fail('wider than the page', at); };
  // the drivers' tower where it shows, the page buttons where it doesn't
  const turn = async (f, i) => { if (look === 'race') await f.locator('.tower button').nth(i).click(); else for (let n = 0, at; n < 40 && (at = await f.evaluate(() => RACE.book().at())) !== i + 1; n++) { await f.click(`.dock [data-do=${at > i + 1 ? 'prev' : 'next'}]`); await f.waitForFunction(() => RACE.book().still()); } };
  await p.addInitScript((v) => localStorage.setItem('racesim-view', v), look); await p.goto(url); await open();
  for (const sid of ['maths', 'cs', 'econ'].filter((x) => !only || x === only)) {
    let f = await door(); await f.waitForSelector('#facts .go'); if (sid === 'maths') await shot('1-room');
    const n0 = await f.locator('#wall button').count(); if (n0 !== 4) fail('papers on the wall', n0);
    await f.locator('#wall button').last().click(); await f.click(`[data-own=sid][data-v=${sid}]`); await f.click('[data-own=marks][data-v="50"]'); await f.click('[data-do=use]');
    await f.waitForFunction((s) => document.querySelector('#facts .go') && document.querySelector('#build').hidden && document.querySelector('#title p').textContent.includes(s), { maths: 'Maths', cs: 'Comp', econ: 'Economics' }[sid]); const q0 = await p.evaluate(() => ({ r: (A.state.ranked || []).length, n: A.qualisToday() })); await f.click('[data-do=quali]');
    for (let i = 0; i < 3; i++) {
      await f.waitForSelector('.dock [data-do=finish]'); await scribble(f); if (!i) await shot('2-quali-' + sid); await wide(f, sid + ' quali'); await f.click('.dock [data-do=finish]'); await f.waitForSelector('.ms3');
      for (const x of await f.$$('.ms3 .pt')) await x.click(); for (const x of await f.$$('.ms3 [data-range]')) await x.evaluate((z) => { z.value = z.max; z.dispatchEvent(new Event('input', { bubbles: true })); }); if (await p.evaluate(() => !!A.paperInProgress())) fail('a paper started before the race', sid); for (const x of await f.$$('.ms3 [data-prange]')) await x.evaluate((z) => { z.value = z.max; z.dispatchEvent(new Event('input', { bubbles: true })); }); for (const x of await f.$$('.ms3 [data-part][data-by="1"]')) await x.click(); await f.click('[data-do=settle]'); if (await f.evaluate(() => document.body.dataset.view) === 'sit') break;
    }
    // it is today's quali: kept and rated once, and the race starts from it with every car already on the move
    const q1 = await p.evaluate(() => { const z = A.state.ranked[A.state.ranked.length - 1]; A.v4.legs(); return { r: A.state.ranked.length, n: A.qualisToday(), sid: z.subjectId, at: z.grid.indexOf('You'), cars: new Set(z.grid).size, day: A.v4.dayOf(A.v4.now()).v[1] != null }; });
    if (q1.r !== q0.r + 1 || q1.n !== q0.n + 1 || q1.sid !== sid || q1.cars !== 22 || !q1.day) fail('quali not kept', sid, JSON.stringify(q0), JSON.stringify(q1));
    if (await f.evaluate(() => RACE.paper().start.indexOf(-1)) !== q1.at) fail('the grid is not the quali', sid);
    await f.waitForSelector('.bk .cov'); const run = await p.evaluate(() => ({ ids: A.paperInProgress().ids.length, sim: !!A.paperInProgress().sim })); if (!run.sim) fail('not a sim paper'); await shot('4-cover-' + sid);
    const N = await f.locator('.tower button').count(); let ink = 0;
    for (let i = 0; i < N; i++) {
      await turn(f, i); await f.waitForFunction((k) => RACE.book().at() === k && RACE.book().still(), i + 1);
      const ids = await f.$$eval('.bk .aq-opt[data-opt]', (x) => [...new Set(x.map((z) => z.dataset.opt))]); if (ids.length) for (const id of ids) await f.locator(`.bk [data-opt="${id}"]`).nth(1).click(); else { await scribble(f); await scribble(f, 1); ink++; } await wide(f, sid + ' question ' + (i + 1)); if (i === 1 || (sid === 'econ' && ids.length === 0 && ink === 1)) await shot('5-paper-' + sid + i);
      if (i === 1) { // closed half way: it carries on at the same page with the writing and answers there
        await p.waitForTimeout(900); const was = await f.evaluate(() => ({ at: RACE.book().at(), ink: Object.values(RACE.paper().ink).filter((z) => z.length).length, picks: Object.keys(RACE.paper().picks).length, place: RACE.paper().start.indexOf(-1) })); await p.reload(); await open(); f = await sim(); await f.waitForSelector('.tower button', { state: 'attached' });
        const is = await f.evaluate(() => ({ at: RACE.book().at(), ink: Object.values(RACE.paper().ink).filter((z) => z.length).length, picks: Object.keys(RACE.paper().picks).length, place: RACE.paper().start.indexOf(-1) })); if (JSON.stringify(was) !== JSON.stringify(is)) fail('after a reload', sid, JSON.stringify(was), JSON.stringify(is));
      }
    }
    for (const x of await f.$$('.sd [data-win]')) await x.click(); if (sid === 'maths') await shot('6-windows'); 
    const before = await p.evaluate(() => ({ papers: (A.state.papers || []).length, matches: A.state.matches.length })); await f.locator('.dock [data-do=finish]').dispatchEvent('click'); await f.waitForSelector('.tally');
    for (let i = 0; i < N; i++) {
      await f.waitForSelector('.marking'); if (await f.locator('.pt').count()) await f.locator('.pt').first().click(); const st = f.locator('[data-step="1"]'); if (await st.count()) await st.first().click(); if (await f.locator('[data-essay]').count()) { if (await f.locator('.ms .lvl, .ms .note, .ms .pt').count()) fail('an essay shows its mark scheme'); if (i === N - 1 && !await f.locator('[data-do=mnext]').isDisabled()) fail('handed in without the essay mark'); for (const x of await f.$$('[data-part][data-by="1"]')) { await x.click(); await x.click(); } } if (i === N - 1) await shot('7-mark-' + sid); await wide(f, sid + ' marking ' + (i + 1)); await f.click('[data-do=mnext]');
    }
    await f.waitForSelector('.big'); await shot('8-result-' + sid); const big = parseInt(await f.locator('.big').innerText(), 10), z = await p.evaluate(async () => { const x = A.state.papers[A.state.papers.length - 1]; return { got: x.got, marks: x.marks, ink: x.qres.length, papers: A.state.papers.length, matches: A.state.matches.length, live: !!A.paperInProgress(), hash: location.hash }; });
    if (z.got !== big || z.papers !== before.papers + 1 || z.matches <= before.matches || z.live) fail('handing in', sid, big, JSON.stringify(z), JSON.stringify(before));
    // looking back at a question can't change it, or hand it in again
    await f.locator('.tower button').last().dispatchEvent('click'); await f.waitForSelector('.marking'); if (await f.locator('.pt').count()) await f.locator('.pt').first().dispatchEvent('click'); await f.click('[data-do=mnext]'); await f.waitForSelector('.big'); if (parseInt(await f.locator('.big').innerText(), 10) !== big || await p.evaluate(() => A.state.papers.length) !== z.papers) fail('changed after handing in', sid);
    const saved = await p.evaluate(() => new Promise((ok) => setTimeout(() => { const r = indexedDB.open('arete-ink', 1); r.onsuccess = () => { const g = r.result.transaction('ink').objectStore('ink').getAll(); g.onsuccess = () => { const l = g.result.filter((x) => x.id.startsWith('paper:')).sort((a, c) => c.id.localeCompare(a.id))[0]; r.result.close(); ok({ n: Object.keys(l.pads).length, two: Object.values(l.pads).every((s) => s.length >= 2), odd: Object.keys(l.pads).some((k) => k.includes('~')) }); }; }; }, 1500)));
    if (saved.n !== ink || saved.odd || !saved.two) fail('writing', sid, ink, JSON.stringify(saved));
    await f.click('[data-do=grades]'); await f.waitForSelector('.r-top'); await shot('9-results-' + sid);
    // Papers and results opens on this race, with the same marks and finishing place, and going back shows the races again
    const r = await f.evaluate(() => ({ big: parseInt(document.querySelector('.r-top .big').innerText, 10), top: document.querySelector('.r-rows button').getAttribute('aria-current'), text: document.querySelector('.r-top dl').innerText, qs: document.querySelectorAll('.r-grid:not(.r-rate) > div').length })), kept = await p.evaluate(() => { const x = A.state.papers[A.state.papers.length - 1]; return { race: x.race, n: x.qres.length }; });
    if (r.big !== big || r.top !== 'true' || r.qs !== kept.n || !kept.race || !r.text.includes('P' + kept.race.pos)) fail('Papers and results', sid, JSON.stringify(r), JSON.stringify(kept));
    await f.click('[data-do=races]'); await f.waitForSelector('#wall button'); console.log(sid, N, 'sectors', big, '/', z.marks);
  }
  // leaving keeps the clock running, the Race sim page carries it on, and DNF takes it all away
  // a quali done on the Qualify page sets the grid here too
  await p.evaluate((sid) => { const t = A.subject(sid).topics[0], q = A.state.questions.find((z) => z.topicId === t.id), cars = A.rollWeekend(sid, 1500, 'check').cars.map((c) => c.name); cars.splice(4, 0, 'You'); A.qualiKeep({ subjectId: sid, topicId: t.id, sub: '', fmt: 'exam', size: 'quick', seg: 2, res: [{ pos: 5, adv: true }], answers: [[{ q, score: 1, got: 1 }]], order: cars }, 0); location.hash = '#/'; }, only || 'econ'); await p.waitForSelector('#sim', { state: 'detached' });
  let f = await door(); await f.click(`#wall button:nth-child(${{ econ: 1, maths: 2, cs: 3 }[only || 'econ']})`); await f.waitForFunction(() => /You start\s*P5/.test(document.querySelector('#facts').innerText)).catch(() => fail('the Qualify page did not set the grid')); await f.click('[data-do=grid]'); await f.waitForSelector('.bk .cov'); await f.click('.qtop [data-do=leave]'); await f.waitForSelector('.live-p'); await shot('10-running');
  await f.click('[data-do=carry]'); await f.waitForSelector('.tower button', { state: 'attached' }); await p.evaluate(() => { location.hash = '#/papers/results'; }); await f.waitForSelector('.live-p'); const n = await p.evaluate(() => A.state.papers.length); asked = 0; await f.click('[data-do=dnf]'); await f.waitForSelector('.live-p', { state: 'detached' }); if (!asked || await p.evaluate(() => !!A.paperInProgress()) || await p.evaluate(() => A.state.papers.length) !== n) fail('DNF');
  if (lost.length) fail('missing files', [...new Set(lost)].join()); await b.close(); server.close(); console.log(bad ? bad + ' problems' : 'no problems'); process.exit(bad ? 1 : 0);
})().catch((e) => { console.log(e); process.exit(1); });

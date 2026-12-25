// The whole loop, in the real app with a pretend cloud: a comment on a card reaches ChatGPT through the connector, the
// fix comes back, is checked, and is played. Run with node tools/checks/card-fixes.cjs (needs Playwright). SHOTS=folder saves pictures.
const assert = require('node:assert/strict'), fs = require('fs'), path = require('path'), { chromium } = require('playwright');
const ROOT = path.join(__dirname, '../..'), APP = 'http://arete.test/', TOKEN = 'test'.repeat(8), UID = 'student', SHOTS = process.env.SHOTS;
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml', '.woff2': 'font/woff2', '.webp': 'image/webp' };
(async () => {
  /* the cloud: one save and one inbox, used by the app and by the connector */
  const db = { row: null, inbox: [], id: 1, tick: 0 };
  const cloud = (method, url, body) => {
    const u = new URL(url), p = u.pathname, q = decodeURIComponent(u.search);
    if (p.startsWith('/auth/')) return [200, { access_token: 'a', refresh_token: 'r', expires_in: 9999, user: { id: UID, email: 'x@y.z' } }];
    if (p.endsWith('/ascent_data')) {
      const save = () => { db.row = { user_id: UID, data: body.data, updated_at: 't' + ++db.tick }; return db.row; };
      if (method === 'GET') return [200, !db.row ? [] : /data->notes/.test(q) ? [{ notes: db.row.data.notes, seen: db.row.data.inboxSeen }] : [db.row]];
      if (method === 'POST') return [201, [save()]];
      return [200, db.row && q.includes('updated_at=eq.' + db.row.updated_at) ? [save()] : []];
    }
    if (method === 'POST') { db.inbox.push({ id: db.id++, ...body }); return [201, null]; }
    if (method === 'DELETE') { const ids = q.match(/in\.\(([^)]*)/)[1].split(',').map(Number); db.inbox = db.inbox.filter((r) => !ids.includes(r.id)); return [200, []]; }
    return [200, db.inbox];
  };
  const { makeHandler } = await import('../../supabase/functions/arete-mcp/index.ts');
  const mcp = makeHandler({ SUPABASE_URL: 'http://cloud.test', SUPABASE_SERVICE_ROLE_KEY: 'k', ARETE_USER_ID: UID, ARETE_TOKEN: TOKEN }, async (url, o = {}) => { const [s, b] = cloud(o.method || 'GET', url, o.body && JSON.parse(o.body)); return new Response(b === null ? null : JSON.stringify(b), { status: s }); });
  const chat = async (name, args = {}) => (await (await mcp(new Request('http://x/' + TOKEN, { method: 'POST', body: JSON.stringify({ jsonrpc: '2.0', id: 1, method: 'tools/call', params: { name, arguments: args } }) }))).json()).result.content[0].text;

  const b = await chromium.launch(), ctx = await b.newContext({ viewport: { width: 1280, height: 860 }, reducedMotion: 'reduce', serviceWorkers: 'block' }), errs = [];
  await ctx.route('**/*', async (r) => {
    const q = r.request(), u = new URL(q.url());
    if (/supabase\.co$/.test(u.host)) { const [s, body] = cloud(q.method(), q.url(), q.postDataJSON()); return r.fulfill({ status: s, contentType: 'application/json', headers: { 'access-control-allow-origin': '*', 'access-control-allow-headers': '*' }, body: JSON.stringify(body) }); }
    if (u.host !== 'arete.test') return r.abort();
    const f = path.join(ROOT, decodeURIComponent(u.pathname === '/' ? '/index.html' : u.pathname)); if (!fs.existsSync(f)) return r.fulfill({ status: 404, body: '' });
    return r.fulfill({ contentType: TYPES[path.extname(f)] || 'application/octet-stream', body: fs.readFileSync(f) });
  });
  const p = await ctx.newPage(); p.setDefaultTimeout(15000); p.on('console', (m) => { if (m.type() === 'error' && !/Failed to load resource/.test(m.text())) errs.push(m.text()); }); p.on('pageerror', (e) => errs.push(e.message)); p.on('dialog', (d) => d.accept());
  await p.goto(APP); await p.waitForFunction(() => window.A && A.state && A.sync);
  await p.evaluate(() => A.sync.signIn('x@y.z', 'p'));
  const shot = async (n) => { if (SHOTS) { await p.waitForTimeout(900); await p.screenshot({ path: path.join(SHOTS, n + '.png') }); } };
  const until = async (f, what, arg) => { try { await p.waitForFunction(f, arg, { timeout: 15000 }); } catch (e) { throw new Error('Waited for: ' + what + '\n' + errs.join('\n')); } };
  const sync = () => p.evaluate(async () => { await A.sync.sync(true); });
  const card = () => p.frameLocator('#playbox iframe');
  const dealt = () => until(() => { const f = document.querySelector('#playbox:not([hidden]) iframe'); return f && f.contentDocument && f.contentDocument.querySelector('.fr textarea') && !f.contentDocument.querySelector('.flip.turned'); }, 'the card to be dealt'); // looking inside the frame while it loads can stall it
  const play = async (id, answer) => {
    await p.evaluate((i) => A.acts.fcPlayOne({ dataset: { id: 'play-' + i, name: 'One' } }), id);
    await dealt();
    try { await card().locator('.fr textarea').first().fill(answer); await card().locator('#check').click(); await card().locator('.flip.turned').waitFor(); } catch (e) { if (SHOTS) await p.screenshot({ path: SHOTS + '/stuck.png' }); throw new Error('Could not play ' + id + ': ' + e.message.split('\n')[0] + ' ' + (await p.evaluate(() => location.hash + ' ' + JSON.stringify(A.ui.review && { q: A.ui.review.queue, p: A.ui.review.pend }))) + errs.join(' | ')); }
    await p.waitForTimeout(600);
  };
  const verdict = () => card().locator('.verdict h2').innerText(), pend = () => p.evaluate(() => ({ got: A.ui.review.pend.got, total: A.ui.review.pend.total, g: A.ui.review.pend.g }));
  const done = async () => { await card().locator('#nx').click(); await p.waitForTimeout(500); };
  const mine = 'mathmatical formula that calculates fixed values', H = 'cs-hash-purpose';

  /* the card itself is right now */
  await play(H, mine); assert.equal(await verdict(), '1 of 2');

  /* I got this wrong: one mark goes at once; Put my marks back undoes it */
  await card().locator('[data-off]').click(); assert.deepEqual(await pend(), { got: 0, total: 2, g: 0 }); assert.equal(await card().locator('[data-off]').count(), 0); await shot('1-mark-off');
  await card().locator('[data-on]').click(); assert.equal((await pend()).got, 1);

  /* a comment carries the answer and the mark to the connector */
  await card().locator('[data-v]').click(); await card().locator('.say input').fill('i was wrong but it said it was right'); await shot('2-comment'); await done();
  await until(() => /said it was right/.test((A.brain.byTitle('Cards to fix') || {}).body), 'the list for ChatGPT'); await sync();
  const list = await chat('cards_to_fix');
  for (const x of [H, 'i was wrong but it said it was right', mine, '1 of 2', 'State what is meant by a hashing algorithm', '"ways"']) assert.ok(list.includes(x), 'the list has no ' + x);
  assert.equal(await chat('read_notes', { title: 'Cards to fix' }), list); // it works without the new tools too
  await p.evaluate(() => { location.hash = '#/cards/manage'; }); await shot('3-manage');

  /* two marks: it asks which one */
  await play(H, 'a mathematical function with an output of fixed length'); assert.equal(await verdict(), 'Full marks'); const before = await pend(); assert.ok(before.g >= 2);
  await card().locator('[data-off]').click(); assert.equal(await card().locator('[data-w]').count(), 3); await shot('4-which');
  await card().locator('[data-w="1"]').click(); assert.deepEqual(await pend(), { got: 1, total: 2, g: 1 }); await done();
  const kept = await p.evaluate((h) => { const c = A.state.cards.find((x) => x.pid === h); return [c.reps, c.due, c.lv]; }, H);

  /* fixes that must not get in */
  const Q = JSON.parse(list.match(/```json\n(.*)\n```/)[1]).Q, good = (f) => { const q = JSON.parse(JSON.stringify(Q)); if (f) f(q); return q; };
  const now = () => p.evaluate((h) => { const f = A.cardFix.of(h); return f && f.card.why; }, H);
  const send = async (args, how) => { if (how) await chat('add_note', { title: 'Card fix for Areté: ' + H, body: typeof args === 'string' ? args : JSON.stringify(args) }); else await chat('fix_card', args); const t = await p.evaluate(() => JSON.stringify(A.state.cardFixBad || {}) + JSON.stringify(A.state.cardFixes || {})); await sync(); await until((z) => JSON.stringify(A.state.cardFixBad || {}) + JSON.stringify(A.state.cardFixes || {}) !== z && !(A.state.cardFixIn || []).length, 'the fix to be read', t); return p.evaluate(() => JSON.stringify(A.state.cardFixBad || {})); };
  const wrong = [
    ['a model answer that loses a mark', { card: { id: H, Q: good((q) => { q[0].model = 'No idea.'; }) }, changed: 'x' }, /right answer got/],
    ['a kind that does not exist', { card: { id: H, Q: [{ kind: 'essay', prompt: 'x' }] }, changed: 'x' }, /unknown kind/],
    ['a level that is not a list', { card: { id: H, Q: 'hello' }, changed: 'x' }, /will not open|breaks/],
    ['a script', { card: { id: H, why: 'x <img src=x onerror=alert(1)>' }, changed: 'x' }, /not allowed/],
    ['its own test failing', { card: { id: H, why: 'new' }, tests: [{ level: 'Q', answer: mine, marks: 2 }], changed: 'x' }, /got 1, not 2/],
    ['broken JSON', '{"card": {"id": "' + H + '", "why": "x"', /cut off|broken/]
  ];
  for (const [what, args, why] of wrong) { const bad = await send(args, typeof args === 'string'); assert.match(bad, why, what); assert.equal(await now(), null, what); }
  assert.match(await send({ card: { id: H, Q: good((q) => { q[0].points[0].ways = [['mathematical', 'function|formula']]; }) }, changed: 'x' }), /ways must be a list/);
  /* the example in the instructions is a fix that works */
  const eg = JSON.parse(fs.readFileSync(path.join(ROOT, 'docs/card-fixes.md'), 'utf8').match(/```json\n([\s\S]*?)\n```/)[1]);
  assert.ok((await p.evaluate(async (f) => (await A.playCards.page()).tryFix(A.playCards.IDX[f.card.id].file, f.card.id, null, f.card, f.tests), eg)).card, 'the example in docs/card-fixes.md');
  await until(() => /did not pass/.test(A.brain.byTitle('Cards to fix').body), 'the reasons in the list');
  await play(H, mine); assert.equal(await verdict(), '1 of 2'); await done();

  /* a good one, sent as a plain note, the way it works before the connector is redeployed */
  await send({ card: { id: H, subj: 'maths', name: 'Nope', why: 'Say fixed length, not fixed values.', Q: good((q) => { q[0].prompt = 'Define a hashing algorithm. [2]'; }) }, changed: 'It now needs fixed length', tests: [{ level: 'Q', answer: mine, marks: 1 }, { level: 'Q', answer: 'a mathematical function that gives a fixed length value', marks: 2 }] }, true);
  assert.equal(await now(), 'Say fixed length, not fixed values.');
  assert.deepEqual(await p.evaluate((h) => { const f = A.cardFix.of(h), c = A.state.cards.find((x) => x.pid === h); return [f.card.subj, f.card.name, !!A.state.cardNotes[h], c.front]; }, H), ['cs', 'What a hashing algorithm does', false, 'What a hashing algorithm does']);
  await until(() => /No cards to fix/.test(A.brain.byTitle('Cards to fix').body), 'the list to empty');
  assert.equal(await p.evaluate(() => A.state.notes.some((n) => /^Card fix/.test(n.title))), false);
  await p.evaluate(() => { location.hash = '#/cards/manage'; A.render(); }); await shot('5-fixed');
  await play(H, mine); assert.match(await card().locator('.fr').textContent(), /Define a hashing algorithm/); await done();
  assert.ok((await p.evaluate((h) => A.state.cards.find((x) => x.pid === h).reps, H)) >= kept[0], 'progress kept');

  /* the old version, and back again */
  const asks = async () => { await p.evaluate((i) => A.acts.fcPlayOne({ dataset: { id: 'play-' + i, name: 'One' } }), H); await dealt(); const t = await card().locator('.fr .q').innerText(); await p.evaluate(() => { A.acts.fcClose(); }); return t; };
  await p.evaluate((id) => A.acts.cfSwap({ dataset: { id } }), H); assert.match(await asks(), /State what is meant/);
  await p.evaluate((id) => A.acts.cfSwap({ dataset: { id } }), H); assert.match(await asks(), /Define a hashing/);
  /* a second fix keeps the first as its old version */
  await send({ card: { id: H, why: 'Second.' }, changed: 'y' }); assert.equal(await now(), 'Second.');
  await p.evaluate((id) => A.acts.cfSwap({ dataset: { id } }), H); assert.equal(await now(), 'Say fixed length, not fixed values.');
  /* the card in the repo changed since: that one is played. A fix that throws when drawn is not */
  await p.evaluate((h) => { A.state.cardFixes[h].base = 'old'; }, H); assert.match(await asks(), /State what is meant/);
  /* the other device's copy: the fix and the newest comment both survive */
  const m = await p.evaluate((h) => { const f = { t: 50, at: 50, card: { id: h } }, x = A.mergeCards({ cards: [], cardNotes: { [h]: { t: 10, v: 'bad' }, 'cs-pc': { t: 9 } } }, { cards: [], cardFixes: { [h]: f } }); return [Object.keys(x.cardFixes), Object.keys(x.cardNotes)]; }, H);
  assert.deepEqual(m, [[H], ['cs-pc']]);
  /* after a reload it is all still there */
  await sync(); await p.reload(); await p.waitForFunction(() => window.A && A.state && A.cardFix && A.state.cards.length); assert.ok(await p.evaluate((h) => !!A.state.cardFixes[h], H));
  assert.deepEqual(errs, []); await b.close(); console.log('Card fixes ok');
})().catch((e) => { console.error(e.message || e, e.stack); process.exit(1); });

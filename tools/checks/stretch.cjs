// Run with node tools/checks/stretch.cjs (needs Playwright). Opens the real app and checks that the Maths stretch set
// (docs/maths-stretch.md) is in no bank, paper, drill or mock pool, and that its page saves nothing.
const assert = require('node:assert/strict'), http = require('node:http'), fs = require('node:fs'), path = require('node:path');
const { chromium } = require('playwright');
const root = path.join(__dirname, '..', '..');
const TYPE = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json' };
const server = http.createServer((req, res) => {
  const file = path.join(root, decodeURIComponent(req.url.split(/[?#]/)[0]).replace(/\/$/, '/index.html'));
  fs.readFile(file, (err, data) => { res.writeHead(err ? 404 : 200, { 'content-type': TYPE[path.extname(file)] || 'application/octet-stream' }); res.end(data); });
});
global.window = {}; require('../../maths-stretch.js');
const all = window.ARETE_STRETCH.topics.flatMap((t) => t.questions);
const texts = all.flatMap((q) => [q.q.replace(/^In this question you must[^]*?not acceptable\.\n*/, ''), ...q.parts.map((p) => p.q)]).filter((s) => s.length > 90);

(async () => {
  assert.equal(new Set(all.map((q) => q.id)).size, all.length, 'ids are unique');
  all.forEach((q) => assert.equal(q.marks, q.parts.reduce((n, p) => n + p.scheme.filter((r) => r[0]).length, 0), q.title + ': marks add up'));
  assert.ok(!fs.readFileSync(path.join(root, 'index.html'), 'utf8').includes('maths-stretch.js'), 'the app does not load the set');
  await new Promise((ok) => server.listen(0, ok));
  const url = `http://localhost:${server.address().port}/`, browser = await chromium.launch();
  try {
    const page = await (await browser.newContext({ serviceWorkers: 'block' })).newPage();
    await page.goto(url + 'index.html');
    await page.waitForFunction(() => window.A && A.state && A.state.questions.length > 1000);
    const app = await page.evaluate(({ ids, texts }) => {
      const has = (list) => { const s = JSON.stringify(list); return ids.filter((i) => s.includes(i)).concat(texts.filter((t) => s.includes(JSON.stringify(t).slice(1, -1)))); };
      const topicIds = A.subject('maths').topics.map((t) => t.id), papers = [];
      for (const grade of ['C', 'B', 'A', 'A*', 'S']) for (const marks of [10, 20, 40, 100]) papers.push(A.paperPlan({ subjectId: 'maths', topicIds, marks, grade }));
      return { loaded: !!window.ARETE_STRETCH, n: A.state.questions.length, bank: has(A.state.questions), seeds: has(A.SEEDS), pool: has(A.paperPool({ subjectId: 'maths', topicIds })), quali: has(A.qPool({ subjectId: 'maths' })), papers: has(papers), set: papers.reduce((s, p) => s + p.qs.length, 0) };
    }, { ids: all.map((q) => q.id), texts });
    assert.equal(app.loaded, false, 'the app never loads the set');
    assert.ok(app.set > 50, 'papers were really made');
    for (const k of ['bank', 'seeds', 'pool', 'quali', 'papers']) assert.deepEqual(app[k], [], k);
    // the way in: the Stretch link on a topic opens that topic's questions, and Back returns to the topic
    const id = await page.evaluate(() => A.subject('maths').topics.find((t) => t.name.startsWith('1.8.4 ')).id);
    await page.goto(url + 'index.html#/wheel?t=' + id); await page.click('#tsel a:has-text("Stretch")'); await page.waitForSelector('article');
    assert.equal(await page.locator('article').count(), all.filter((q) => q.topics.includes('1.8.4')).length);
    await page.click('#back'); await page.waitForSelector('#tsel h2'); assert.ok(page.url().endsWith('#/wheel?t=' + id));
    // the stretch page: every topic opened, every scheme opened, nothing saved
    const saved = () => page.evaluate(async () => JSON.stringify([Object.entries(localStorage).sort(), indexedDB.databases ? (await indexedDB.databases()).map((d) => d.name + d.version).sort() : []]));
    await page.goto(url + 'stretch.html'); const before = await saved(); let shown = 0;
    for (const t of window.ARETE_STRETCH.topics) {
      await page.goto(url + 'stretch.html#' + t.key); await page.waitForFunction((n) => document.querySelector('#topics [aria-current]').textContent === n, t.name);
      await page.click('#all'); shown += await page.locator('article').count();
    }
    assert.equal(shown, all.length); assert.equal(await saved(), before, 'the page saves nothing');
    console.log(`stretch ok: ${all.length} questions, none among ${app.n} in the app or ${app.set} put in papers`);
  } finally { await browser.close(); server.close(); }
})().catch((e) => { console.error(e); process.exit(1); });

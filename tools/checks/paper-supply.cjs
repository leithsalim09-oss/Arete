// Run with: node tools/checks/paper-supply.cjs [marks] [subject]
// Asks the real picker for 8 papers in a row on every topic at every grade, as if they were all sat within the 14 days, and prints
// how many come out clean (full length, or 80% of it at S, where few questions are short, no question seen before, at least 65% of the marks at the grade). Lists every topic
// under 3. Fails if a paper runs long, asks a question above its grade, repeats a question inside itself, or uses one kind of question more than twice.
const { chromium } = require('playwright'); const http = require('http'), fs = require('fs'), path = require('path');
const root = path.join(__dirname, '../..'), size = +process.argv[2] || 40, only = process.argv[3] || '';
const type = { '.js': 'text/javascript', '.html': 'text/html', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml' };
(async () => {
  const server = http.createServer((q, r) => { let p = path.join(root, decodeURIComponent(q.url.split('?')[0])); if (p.endsWith('/')) p += 'index.html';
    fs.readFile(p, (e, d) => { if (e) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': type[path.extname(p)] || 'application/octet-stream' }); r.end(d); }); }).listen(0);
  const browser = await chromium.launch(); const ctx = await browser.newContext({ serviceWorkers: 'block' }); const page = await ctx.newPage();
  await page.route('**/*', (r) => (r.request().url().includes('localhost') ? r.continue() : r.abort()));
  await page.goto('http://localhost:' + server.address().port + '/index.html');
  await page.waitForFunction(() => window.A && A.state && A.state.questions && A.state.questions.length > 5000 && A.climb, null, { timeout: 60000 });
  await page.waitForTimeout(1500);
  const out = await page.evaluate(({ size, only }) => {
    const rows = [], bad = [];
    A.state.subjects.filter((s) => !only || s.id === only).forEach((s) => s.topics.forEach((t) => {
      A.climb.rungs(t.id).map((r) => r.g).filter((g) => ['B', 'A', 'A*', 'S'].includes(g)).forEach((g) => {
        const pool = A.paperPool({ subjectId: s.id, topicId: t.id }); pool.forEach((q) => { delete q.paperAt; delete q.lastSeen; });
        const seen = new Set(), papers = []; let clean = 0, fresh = 0, a = true, b = true;
        for (let i = 0; i < 8; i++) {
          const p = A.paperPlan({ subjectId: s.id, topicIds: [t.id], marks: size, grade: g }), ids = p.qs.map((q) => q.id), fam = {};
          p.qs.forEach((q) => { const f = A.paperFamily(q); fam[f] = (fam[f] || 0) + 1; });
          const rep = ids.filter((id) => seen.has(id)).length, on = p.on, where = `${t.name} ${g} paper ${i + 1}`;
          if (new Set(ids).size < ids.length) bad.push(where + ': the same question twice');
          if (Math.max(0, ...Object.values(fam)) > 2) bad.push(where + ': one kind more than twice');
          if (p.qs.some((q) => A.qRating(q) >= { B: 1700, A: 1900 }[g])) bad.push(where + ': a question above its grade');
          if (p.marks > size + 2) bad.push(`${where}: ${p.marks} marks`);
          papers.push(`${p.marks}/${on}${rep ? 'R' + rep : ''}`);
          if (rep || p.marks < (g === 'S' ? size * 0.8 : size - 3)) b = false; if (b) fresh++;
          if (!b || on < p.marks * 0.65) a = false; if (a) clean++;
          p.qs.forEach((q) => { seen.add(q.id); q.paperAt = Date.now() - (8 - i) * 60000; });
        }
        pool.forEach((q) => { delete q.paperAt; });
        rows.push({ s: s.id, t: t.name, g, clean, fresh, papers: papers.join(' ') });
      });
    }));
    return { rows, bad };
  }, { size, only });
  await browser.close(); server.close();
  console.log('marks / marks at the grade, R = questions seen before'); let low = 0;
  out.rows.filter((r) => r.g !== 'S' && r.clean < 3).forEach((r) => { low++; console.log(`${r.s} ${r.t} ${r.g}: ${r.clean} clean, ${r.fresh} with nothing repeated | ${r.papers}`); });
  out.rows.filter((r) => r.g === 'S' && r.fresh < 3).forEach((r) => { low++; console.log(`${r.s} ${r.t} S: ${r.fresh} with nothing repeated | ${r.papers}`); });
  ['B', 'A', 'A*', 'S'].forEach((g) => { const r = out.rows.filter((x) => x.g === g); if (r.length) console.log(`${g}: ${r.length} topics, ${r.filter((x) => x.clean >= 3).length} give 3 or more clean papers, ${r.filter((x) => x.fresh >= 3).length} give 3 or more with nothing repeated`); });
  out.bad.forEach((x) => console.log('BAD ' + x)); console.log(low + ' under 3'); process.exit(out.bad.length ? 1 : 0);
})();

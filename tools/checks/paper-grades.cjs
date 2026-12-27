// Run with: node tools/checks/paper-grades.cjs
// No paper Areté sets asks a question above the grade its topic is climbing to (docs/topic-papers.md). Opens the app with topics at
// different grades, asks for papers on one topic, on many, for mocks and for each kind of Economics question, and reads every question.
const { chromium } = require('playwright'); const http = require('http'), fs = require('fs'), path = require('path');
const root = path.join(__dirname, '../..');
const type = { '.js': 'text/javascript', '.html': 'text/html', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml' };
(async () => {
  const server = http.createServer((q, r) => { let p = path.join(root, decodeURIComponent(q.url.split('?')[0])); if (p.endsWith('/')) p += 'index.html';
    fs.readFile(p, (e, d) => { if (e) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': type[path.extname(p)] || 'application/octet-stream' }); r.end(d); }); }).listen(0);
  const browser = await chromium.launch(); const ctx = await browser.newContext({ serviceWorkers: 'block' }); const page = await ctx.newPage(); const errors = [];
  page.on('pageerror', (e) => errors.push(e.message));
  await page.route('**/*', (r) => (r.request().url().includes('localhost') ? r.continue() : r.abort()));
  await page.goto('http://localhost:' + server.address().port + '/index.html');
  await page.waitForFunction(() => window.A && A.state && A.state.questions && A.state.questions.length > 5000 && A.climb && A.v4 && A.v4.drill, null, { timeout: 60000 });
  await page.waitForTimeout(1500);
  const out = await page.evaluate(() => {
    const bad = [], L = ['B', 'A', 'A*', 'S'], top = { B: 1700, A: 1900, 'A*': 2250, S: 2250 }, seen = {}; let papers = 0;
    // every topic holds a grade in turn: none, B, A, and so on, as far as it goes
    A.state.subjects.forEach((s) => s.topics.forEach((t, i) => { const g = ['', 'B', 'A'][i % 3]; if (g && L.indexOf(g) <= L.indexOf(A.topicCap(t.id))) { A.state.ratings[t.id] = Object.assign({}, A.tstate(t.id), { g, r: 1600, rd: 80, n: 5, last: Date.now() }); } }));
    const goal = (id) => A.nextPaperGrade([id]), look = (qs, where, g) => { papers++; if (!qs.length) bad.push(where + ': empty'); qs.forEach((q) => { const to = g || goal(q.topicId); seen[to] = (seen[to] || 0) + 1; if (A.qRating(q) >= top[to]) bad.push(`${where}: ${q.id} is rated ${Math.round(A.qRating(q))}, for ${to}`); }); };
    A.state.subjects.forEach((s) => {
      const ids = s.topics.map((t) => t.id).filter((id) => A.paperPool({ subjectId: s.id, topicIds: [id] }).length);
      ids.forEach((id) => {
        [20, 40].forEach((marks) => look(A.paperPlan({ subjectId: s.id, topicIds: [id], marks, grade: 'next' }).qs, 'one topic ' + id));
        ['B', 'A'].forEach((g) => look(A.paperPlan({ subjectId: s.id, topicIds: [id], marks: 40, grade: g }).qs, g + ' on ' + id, g));
        if (s.id === 'econ') ['mcq', 9, 15, 25].forEach((kind) => { if (A.v4.mkHas(s.id, id, kind)) look(A.paperPlan({ subjectId: s.id, topicIds: [id], marks: kind === 'mcq' ? 10 : kind, grade: 'next', kind }).qs, kind + ' on ' + id); else bad.push('no ' + kind + ' in reach on ' + id); });
      });
      for (let i = 0; i < 6; i++) {
        const p = A.paperPlan({ subjectId: s.id, topicIds: ids, marks: 100, grade: 'next' }); look(p.qs, 'every topic of ' + s.id);
        if (p.marks < 97) bad.push('a mixed paper of ' + p.marks); if (!['B', 'A', 'A*'].includes(p.rank)) bad.push('a mixed paper with rank ' + p.rank);
      }
    });
    // the buttons themselves, on a topic with no grade: the paper they start
    const started = (f, where) => { A.ui.paper = null; f(); const p = A.paperInProgress(); if (!p) { bad.push(where + ': nothing started'); return; } look(p.ids.map(A.paperQById), where); A.ui.paper = null; };
    const econ = A.subject('econ').topics[0].id; [9, 15, 25].forEach((m) => started(() => A.acts.v4drill({ dataset: { t: econ, m } }), 'the ' + m + ' button'));
    A.state.exams.filter((e) => e.ctg && !e.pairs).forEach((e) => started(() => A.acts.v4mock({ dataset: { e: e.id } }), e.name));
    return { bad, papers, seen };
  });
  await browser.close(); server.close();
  out.bad.concat(errors).slice(0, 30).forEach((x) => console.log('BAD ' + x)); console.log(`${out.papers} papers, questions by the grade they were for: ${JSON.stringify(out.seen)}`);
  if (out.bad.length || errors.length) process.exit(1); console.log('paper-grades ok');
})();

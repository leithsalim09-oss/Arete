/* Loads the app in headless Chromium and puts every Economics pack question through the app's own code:
   node tools/econbank/check.cjs [topic name to draw] [folder for screenshots]   (from the repo root; needs Playwright)
   - A.buildQuestion takes it, on the right topic, with the right marks
   - A.aqa.question draws it on the AQA sheet with no error, and every table row becomes a real table
   - A.mathHtml leaves the wording alone (no stray fractions, powers or roots) */
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '../..'), [, , TOPIC, OUT] = process.argv;
const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0]).replace(/\/$/, '/index.html')); fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': MIME[path.extname(f)] || 'application/octet-stream' }); r.end(d); }); });
srv.listen(0, async () => {
  const b = await chromium.launch(), pg = await b.newPage({ viewport: { width: 1100, height: 900 }, serviceWorkers: 'block' }), errs = [];
  pg.on('pageerror', (e) => errs.push(String(e)));
  await pg.goto('http://localhost:' + srv.address().port + '/index.html'); await pg.waitForFunction(() => window.A && A.SEEDS && A.SEEDS.packs && A.SEEDS.packs.econ && A.aqa && A.state);
  const res = await pg.evaluate(() => {
    const bad = [], pack = A.SEEDS.packs.econ, text = (h) => { const d = document.createElement('div'); d.innerHTML = h; return d; };
    const norm = (s) => s.replace(/[−–-]/g, '-').replace(/\s+/g, ' ').trim(); let marks = 0; const built = [];
    pack.forEach((it) => {
      const q = A.buildQuestion(it), say = (m) => bad.push(it.topic + ' · ' + it.q.slice(0, 60).replace(/\n/g, ' ') + ' · ' + m);
      if (typeof q === 'string') return say(q);
      const m = it.type === 'mcq' ? 1 : it.parts.reduce((a, p) => a + p.scheme.reduce((x, r) => x + (+r[0] || 0), 0), 0);
      if (A.qMarks(q) !== m) say('marks ' + A.qMarks(q) + ' not ' + m); marks += m;
      const tp = A.findTopicIn(A.findSubject('econ'), it.topic); if (!tp || q.topicId !== tp.id) say('topic');
      [it.q, it.explanation].concat(it.options || [], (it.parts || []).flatMap((p) => [p.q].concat(p.scheme.map((r) => r[1])))).forEach((t) => {
        t.split('\n').forEach((l) => { if (/ \| /.test(l)) return; const d = text(A.mathHtml ? A.mathHtml(l) : l); if (d.querySelector('sup,sub,math,.frac,.sqrt,[class*=frac]') || norm(d.textContent) !== norm(l)) say('maths formatting changes: ' + l.slice(0, 90)); }); });
      const h = text(A.aqa.question(q, A.aqa.solo(q), {})), rows = it.q.split('\n').filter((l) => / \| /.test(l)).length;
      if (h.querySelectorAll('.aq-tab tr').length !== rows) say('table rows ' + h.querySelectorAll('.aq-tab tr').length + ' of ' + rows);
      if (it.diagram && !h.querySelector('svg')) say('figure not drawn'); if (/\|/.test(h.textContent)) say('a raw table row');
      built.push(q);
    });
    A.aqa.plan(built).forEach((info, i) => A.aqa.question(built[i], info, {}));
    return { n: pack.length, marks, bad };
  });
  console.log(res.n + ' questions, ' + res.marks + ' marks, ' + res.bad.length + ' problems, ' + errs.length + ' page errors'); res.bad.concat(errs).forEach((x) => console.log('  ' + x));
  if (OUT) {   // every figure of the topic, and one context drawn on the sheet
    fs.mkdirSync(OUT, { recursive: true });
    await pg.setContent(await pg.evaluate((t) => '<body style="margin:8px;background:#fff;font:12px sans-serif">' + A.SEEDS.packs.econ.filter((it) => it.topic === t && it.diagram && it.type === 'mcq').map((it) => '<div style="display:inline-block;width:350px;vertical-align:top;margin:4px;border:1px solid #ccc">' + it.diagram.svg + '<div>' + it.q.slice(0, 110) + '</div></div>').join('') + '</body>', TOPIC));
    await pg.screenshot({ path: OUT + '/mcq.png', fullPage: true });
    await pg.goto('http://localhost:' + srv.address().port + '/index.html'); await pg.waitForFunction(() => window.A && A.SEEDS && A.SEEDS.packs && A.SEEDS.packs.econ);
    await pg.setContent(await pg.evaluate((t) => '<body style="margin:8px;background:#fff">' + A.SEEDS.packs.econ.filter((it) => it.topic === t && it.diagram && it.type !== 'mcq').map((it) => '<div style="display:inline-block;width:' + (/<svg x=/.test(it.diagram.svg) ? 1060 : 520) + 'px;margin:4px;vertical-align:top;border:1px solid #ccc">' + it.diagram.svg + '</div>').join('') + '</body>', TOPIC));
    await pg.screenshot({ path: OUT + '/data.png', fullPage: true });
  }
  await b.close(); srv.close(); process.exit(res.bad.length + errs.length ? 1 : 0);
});

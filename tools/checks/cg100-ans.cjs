// node tools/checks/cg100-ans.cjs: presses the calculator's keys to check when Ans appears by itself and that it can be deleted.
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const root = path.join(__dirname, '../..'), TYPE = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css' };
const frac = (...r) => [{ k: 'frac', r }];
// each starts with 7 + 1 EXE already worked out: [keys, what the line holds after them, what the last answer is]
const CASES = [
  ['+ 2', ['Ans', '+', '2']],
  ['× 3 EXE', [], 24],
  ['frac', frac([], [])],
  ['frac 3 ↓ 4 EXE', [], 0.75],
  ['5 frac', frac(['5'], [])],
  ['5 frac DEL', ['5']],
  ['5 frac DEL DEL', []],
  ['5 frac 2 DEL DEL DEL', []],
  ['+ DEL DEL', []],
  ['− DEL DEL − 5 EXE', [], -5],
  ['− AC − 5 EXE', [], -5],
  ['x² DEL DEL DEL DEL x²', [{ k: 'pow', r: [['2']] }]],
  ['5 DEL + 2', ['Ans', '+', '2']],
  ['5 AC + 2', ['Ans', '+', '2']],
  ['− DEL DEL 3 EXE + 1 EXE', [], 4],
  ['ALPHA FORMAT frac', frac(['Ans'], [])],
  ['ALPHA FORMAT frac DEL DEL', []],
];
const server = http.createServer((q, r) => {
  const f = path.join(root, decodeURIComponent(q.url.split('?')[0]));
  fs.readFile(f, (e, d) => (e ? ((r.statusCode = 404), r.end()) : (r.setHeader('content-type', TYPE[path.extname(f)] || 'application/octet-stream'), r.end(d))));
});
server.listen(0, async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 500, height: 950 } });
  let bad = 0;
  p.on('pageerror', (e) => (bad++, console.log('ERROR', e.message)));
  for (const [keys, line, answer] of CASES) {
    await p.goto(`http://localhost:${server.address().port}/cg100-new/index.html`);
    const press = (k) => p.locator(`#keys [data-k="${k}"]`).click();
    if (!(await p.evaluate(() => !!window.CGU.app))) await press('OK');
    for (const k of ['7', '+', '1', 'EXE', ...keys.split(' ')]) await press(k);
    const got = await p.evaluate(() => ({ line: window.CGU.app.e.root, answer: window.CGU.app.hist.at(-1).v.f }));
    const ok = JSON.stringify(got.line) === JSON.stringify(line) && (answer === undefined || Math.abs(got.answer - answer) < 1e-9);
    if (!ok) bad++;
    console.log(ok ? 'ok   ' : 'WRONG', keys, ok ? '' : JSON.stringify(got));
  }
  await b.close();
  server.close();
  console.log(bad ? `${bad} wrong` : `All ${CASES.length} right`);
  process.exitCode = bad ? 1 : 0;
});

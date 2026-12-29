// node tools/checks/cg100-graph.cjs: graphs typed into the calculator are still there after it is put away, in a new paper, in another window and after a reload.
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), assert = require('assert');
const root = path.join(__dirname, '../..'), TYPE = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css' };
const server = http.createServer((q, r) => {
  const u = q.url.split('?')[0];
  if (u === '/two') return r.setHeader('content-type', 'text/html'), r.end('<iframe id="a" src="/cg100-new/index.html#paper" width="450" height="900"></iframe><iframe id="b" src="/cg100-new/index.html#free" width="450" height="900"></iframe>');
  fs.readFile(path.join(root, decodeURIComponent(u)), (e, d) => (e ? ((r.statusCode = 404), r.end()) : (r.setHeader('content-type', TYPE[path.extname(u)] || 'application/octet-stream'), r.end(d))));
});
server.listen(0, async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1000, height: 950 } }), url = `http://localhost:${server.address().port}`;
  const errors = [];
  p.on('pageerror', (e) => errors.push(e.message));
  const frame = async (id) => (await p.waitForSelector(id)).contentFrame();
  const ready = (f) => f.waitForFunction(() => window.CGU?.after);
  const press = async (f, keys) => { for (const k of keys.split(' ')) await f.evaluate((q) => window.CGU.press(q), k); };
  const see = (f) => f.evaluate(() => { const g = window.CGA['Graph&Table']; return { open: window.CGU.app === g, tab: g.tab, fns: g.lines.filter((l) => !l.e.empty).map((l) => window.CG.text(l.e.root)), xmin: g.v.gr.w.xmin, drawn: g.cs?.length || 0, note: window.CGU.stack.length }; });
  try {
    await p.goto(url + '/two');
    let a = await frame('#a'), c = await frame('#b');
    await ready(a); await ready(c);
    assert.deepEqual((await see(a)).fns, []);
    await a.evaluate(() => { window.CGU.start('Graph&Table'); window.CGU.render(); });
    await press(a, 'x x² − 3 EXE 2 x EXE Next OK');
    await press(a, '+');
    const want = await see(a);
    assert.equal(want.fns.length, 2); assert.equal(want.tab, 1); assert.equal(want.drawn, 2); assert.notEqual(want.xmin, -6.3);
    // the other calculator on the page has them too, without leaving its HOME screen
    await p.waitForTimeout(200);
    const other = await see(c);
    assert.deepEqual(other.fns, want.fns); assert.equal(other.open, false);
    // put away for good (Space, a new paper) and opened again: same graph on the screen
    await p.evaluate(() => { const f = document.querySelector('#a'), n = f.cloneNode(); f.remove(); document.body.prepend(n); });
    a = await frame('#a'); await ready(a);
    assert.deepEqual(await see(a), want);
    await p.reload(); a = await frame('#a'); c = await frame('#b'); await ready(a); await ready(c);
    assert.deepEqual(await see(a), want);
    // guided practice clears the graphs for its exercise, then gives them back
    await c.click('[data-do=toggle]'); await c.click('.skills button:has-text("Where two graphs meet")');
    assert.deepEqual((await see(c)).fns, []);
    await c.click('[data-do=list]'); await p.waitForTimeout(100);
    assert.deepEqual((await see(c)).fns, want.fns); assert.deepEqual((await see(a)).fns, want.fns);
    // deleting really deletes, and a half-typed function is kept
    await press(a, 'HOME'); await a.evaluate(() => { window.CGU.start('Graph&Table'); window.CGA['Graph&Table'].clear(); window.CGU.render(); });
    await press(a, 'Prev'); await a.evaluate(() => { window.CGU.app.tab = 0; window.CGU.stack = []; });
    await press(a, 'sin x');
    await p.reload(); a = await frame('#a'); await ready(a);
    const left = await see(a);
    assert.equal(left.fns.length, 1); assert.match(left.fns[0], /sin/);
    // Initialize All empties it
    await a.evaluate(() => { window.CGU.start('System'); window.CGU.render(); }); await press(a, 'OK 2 OK');
    await p.waitForTimeout(800); a = await frame('#a'); await ready(a);
    assert.deepEqual((await see(a)).fns, []);
    assert.deepEqual(errors, []);
    console.log('All right');
  } catch (e) { console.log(e); process.exitCode = 1; }
  await b.close(); server.close();
});

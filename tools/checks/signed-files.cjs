// Run with node tools/checks/signed-files.cjs (needs Playwright). Files only the owner may see (signed-files.js) against a stand-in for
// Supabase: null when signed out, there after signing in and offline, gone after signing out. Then the site goes down with an
// error page (sw.js): the app must still open from the device, and work again when the site is back. No real data or covers are used.
const assert = require('node:assert/strict'), http = require('node:http'), fs = require('node:fs'), path = require('node:path'), zlib = require('node:zlib');
const { chromium } = require('playwright');
const root = path.join(__dirname, '..', '..'), ME = '11111111-1111-1111-1111-111111111111', SVG = '<svg xmlns="http://www.w3.org/2000/svg"><text>£ – test</text></svg>';
const TYPE = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.woff2': 'font/woff2', '.webp': 'image/webp', '.svg': 'image/svg+xml' };
let down = false;
const server = http.createServer((req, res) => {
  if (down) { res.writeHead(404, { 'content-type': 'text/html' }); res.end('<h1>There is no site here</h1>'); return; }
  const file = path.join(root, decodeURIComponent(req.url.split(/[?#]/)[0]).replace(/\/$/, '/index.html'));
  fs.readFile(file, (err, data) => { res.writeHead(err ? 404 : 200, { 'content-type': TYPE[path.extname(file)] || 'application/octet-stream' }); res.end(data); });
});
(async () => {
  await new Promise((ok) => server.listen(0, ok));
  const url = `http://localhost:${server.address().port}/`, browser = await chromium.launch(), errors = [];
  let table = { 'covers/a.svg': { at: '1', data: 'gz:' + zlib.gzipSync(SVG).toString('base64') }, 'pages/b.json': { at: '1', data: '{"b":1}' } }, asked = 0;
  const c = await browser.newContext({ viewport: { width: 1180, height: 820 } }), p = await c.newPage();
  p.on('pageerror', (e) => errors.push(e.message)); p.on('dialog', (d) => d.accept());
  await c.route('https://btuvocnueuewjiejfjvz.supabase.co/**', async (r) => {
    const u = new URL(r.request().url()), headers = { 'access-control-allow-origin': '*', 'access-control-allow-headers': '*', 'access-control-allow-methods': '*' };
    if (r.request().method() === 'OPTIONS') return r.fulfill({ status: 200, headers });
    if (u.pathname.endsWith('/token')) return r.fulfill({ status: 200, headers, json: { access_token: 'k', refresh_token: 'r', expires_in: 9e4, user: { id: ME, email: 'me@example.com' } } });
    if (!u.pathname.endsWith('/private_files')) return r.fulfill({ status: 503, headers, json: {} });
    assert.equal(r.request().headers().authorization, 'Bearer k');
    if (!table) return r.fulfill({ status: 404, headers, json: { code: 'PGRST205' } });
    const n = u.searchParams.get('name');
    if (n) { asked++; return r.fulfill({ status: 200, headers, json: [{ data: table[n.slice(3)].data }] }); }
    return r.fulfill({ status: 200, headers, json: Object.entries(table).map(([name, f]) => ({ name, updated_at: f.at })) });
  });
  const get = (n) => p.evaluate((x) => window.A.signedFile(x), n), has = (n, v) => p.waitForFunction(([x, y]) => window.A && A.signedFile && A.signedFile(x) === y, [n, v], { timeout: 60000 });
  const ready = () => p.waitForFunction(() => window.A && A.state && A.signedFile && document.querySelector('#app, main') && document.body.innerText.length > 50, null, { timeout: 60000 });
  await p.goto(url); await ready();
  // the first visit installs the service worker, and the app then loads itself again (app.js): wait until that is over
  await p.waitForFunction(() => navigator.serviceWorker.controller && performance.getEntriesByType('navigation')[0].type === 'reload', null, { timeout: 60000 }); await ready(); await p.evaluate(() => A.getSignedFiles());
  assert.equal(await get('covers/a.svg'), null, 'nothing while signed out'); assert.equal(asked, 0);
  assert.equal(await p.evaluate(() => A.sync.signIn('me@example.com', 'x').then((r) => r.ok)), true);
  await has('covers/a.svg', SVG); await has('pages/b.json', '{"b":1}'); assert.equal(await get('covers/none.svg'), null); assert.equal(asked, 2);
  await p.reload(); await has('covers/a.svg', SVG); await p.evaluate(() => A.getSignedFiles()); assert.equal(asked, 2, 'kept on the device, so not fetched again');
  table['pages/b.json'] = { at: '2', data: '{"b":2}' }; delete table['covers/a.svg'];
  await p.evaluate(() => A.getSignedFiles()); assert.equal(await get('pages/b.json'), '{"b":2}'); assert.equal(await get('covers/a.svg'), null, 'removed in the cloud');
  const was = table; table = null; await p.evaluate(() => A.getSignedFiles()); assert.equal(await get('pages/b.json'), '{"b":2}', 'no answer: keep what is here'); table = was;

  // the site goes down: error pages must not replace the copy on the device
  await p.evaluate(() => navigator.serviceWorker.ready); await p.waitForFunction(() => navigator.serviceWorker.controller, null, { timeout: 60000 });
  down = true;
  for (let i = 0; i < 2; i++) { await p.goto(url); await ready(); assert.ok(!(await p.content()).includes('There is no site here')); assert.equal(await get('pages/b.json'), '{"b":2}'); }
  assert.equal(await p.evaluate(() => fetch('goodbye/not-a-file.json').then((r) => r.status)), 404, 'a file that was never there is still missing');
  await c.setOffline(true); await p.reload(); await ready(); assert.equal(await get('pages/b.json'), '{"b":2}', 'offline'); await c.setOffline(false);
  down = false; await p.goto(url); await ready();

  await p.evaluate(() => A.sync.signOut()); assert.equal(await get('pages/b.json'), null, 'gone after signing out');
  await p.reload(); await ready(); await p.evaluate(() => A.getSignedFiles());
  assert.equal(await p.evaluate(() => new Promise((ok) => { const r = indexedDB.open('arete-private', 1); r.onsuccess = () => { const q = r.result.transaction('files').objectStore('files').count(); q.onsuccess = () => ok(q.result); }; })), 0);
  assert.deepEqual(errors, []);
  await browser.close(); server.close(); console.log('Signed files and the offline copy: all good');
})().catch((e) => { console.error(e); process.exit(1); });

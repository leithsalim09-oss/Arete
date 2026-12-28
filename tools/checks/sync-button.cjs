// The sync button (update.js) against a stand-in cloud: what it says, what one press does, and what it shows when that fails.
// node tools/checks/sync-button.cjs (about 20 seconds; needs Playwright)
const assert = require('node:assert/strict'), http = require('http'), fs = require('fs'), path = require('path');
const root = path.join(__dirname, '../..'), TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.woff2': 'font/woff2' };
(async () => {
  const { chromium } = require('playwright');
  const srv = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split('?')[0]).replace(/\/$/, '/index.html')); fs.readFile(f, (e, b) => { r.writeHead(e ? 404 : 200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' }); r.end(b); }); }).listen(0);
  const br = await chromium.launch(), url = 'http://localhost:' + srv.address().port + '/', errors = [];
  const open = async (signedIn) => {
    const ctx = await br.newContext({ viewport: { width: 1440, height: 900 }, serviceWorkers: 'block' }), cloud = { row: null, n: 0, fail: false, inbox: [] };
    await ctx.route((u) => u.hostname !== 'localhost', async (r) => {
      const q = r.request(), u = q.url(); if (!u.includes('supabase')) return r.abort();
      await new Promise((ok) => setTimeout(ok, 150));
      if (cloud.fail) return r.fulfill({ status: 500, json: { message: 'Server problem' } });
      if (u.includes('/ascent_inbox')) { if (q.method() === 'DELETE') { cloud.inbox = []; return r.fulfill({ json: [] }); } return r.fulfill({ json: u.includes('payload') ? cloud.inbox : [] }); }
      if (!u.includes('/ascent_data')) return r.fulfill({ json: [] });
      if (q.method() !== 'GET') cloud.row = { data: q.postDataJSON().data, updated_at: 't' + (++cloud.n) };
      return r.fulfill({ json: cloud.row ? [cloud.row] : [] });
    });
    if (signedIn) await ctx.addInitScript(() => { if (!localStorage['ascent.sync']) localStorage['ascent.sync'] = JSON.stringify({ session: { access: 'a', refresh: 'b', exp: Date.now() + 9e8, uid: 'u', email: 'me@example.com' } }); });
    const page = await ctx.newPage(); page.on('pageerror', (e) => (/reading 'update'/.test(e.message) ? 0 : errors.push(e.message))); // that one is only the blocked service worker
    await page.goto(url); await page.waitForFunction(() => window.A && A.state && A.v4);
    return { page, cloud, ctx };
  };
  const says = (page, s) => page.waitForFunction((x) => document.querySelector('.upd').dataset.s === x, s, { timeout: 15000 });
  const line = (page, k, how) => page.waitForFunction(([a, b]) => { const e = document.querySelector(`.updp [data-k=${a}]`); return e && e.dataset.how === b && e.querySelector('p').textContent; }, [k, how], { timeout: 15000 }).then((h) => h.jsonValue());
  try {
    const { page, cloud, ctx } = await open(true);
    await says(page, 'synced'); await page.waitForFunction(() => !A.sync.s.dirty && !A.sync.busy && !A.inbox.busy); // the first sync and the Brain's notes
    await page.waitForTimeout(2500); await says(page, 'synced');
    assert.equal(await page.locator('.syncdot, .signin').count(), 0, 'one button, not a light and a button');

    // a sync that runs by itself leaves the button as it is
    await page.evaluate(() => { window.seen = []; new MutationObserver(() => seen.push(document.querySelector('.upd').dataset.s)).observe(document.querySelector('.upd'), { attributes: true }); return A.sync.sync(); });
    assert.deepEqual(await page.evaluate(() => window.seen), []);
    await page.waitForTimeout(300); await page.waitForFunction(() => !A.inbox.busy); // that sync looked in the inbox too

    // one press: this device's change goes up, what Claude sent comes in and goes up too
    cloud.inbox = [{ id: 'n1', kind: 'note', payload: { title: 'Sync check', body: 'Hello' } }];
    await page.evaluate(() => { A.state.name = 'Changed'; A.save(); }); assert.equal(await page.locator('.upd').getAttribute('data-s'), 'pending');
    await page.click('.upd'); assert.equal(await page.locator('.upd span').textContent(), 'Syncing');
    assert.match(await line(page, 'work', 'ok'), /^Saved to the cloud at \d\d:\d\d$/); assert.equal(await line(page, 'claude', 'ok'), '1 note added'); await line(page, 'app', 'ok');
    await says(page, 'synced'); assert.equal(cloud.row.data.name, 'Changed'); assert.ok(cloud.row.data.notes.some((n) => n.title === 'Sync check'));
    await page.waitForFunction(() => !document.querySelector('.updp'), null, { timeout: 9000 }); // a good result goes by itself

    // the server is down: it says so, stays, and Try again works
    cloud.fail = true; await page.evaluate(() => { A.state.name = 'Again'; A.save(); }); await page.click('.upd');
    assert.match(await line(page, 'work', 'bad'), /Safe on this device, but not uploaded\. Server problem/); await says(page, 'error');
    cloud.fail = false; await page.click('.updp button'); await line(page, 'work', 'ok'); await says(page, 'synced'); assert.equal(cloud.row.data.name, 'Again');
    await page.keyboard.press('Escape'); assert.equal(await page.locator('.updp').count(), 0);

    // no internet
    await ctx.setOffline(true); await says(page, 'offline'); await page.click('.upd'); assert.match(await line(page, 'work', 'bad'), /uploads when you are back online/);
    await ctx.setOffline(false); await says(page, 'synced'); await ctx.close();

    // not signed in: the panel has the way to Settings
    const out = await open(false); await says(out.page, 'off'); await out.page.click('.upd'); await line(out.page, 'work', 'bad'); await out.page.click('.updp a');
    await out.page.waitForSelector('[data-form=syncIn]'); assert.equal(await out.page.locator('.updp').count(), 0);
    assert.deepEqual(errors, []); console.log('sync button: ok');
  } finally { await br.close(); srv.close(); }
})().catch((e) => { console.error(e); process.exit(1); });

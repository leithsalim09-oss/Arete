// Run with node tools/checks/pack-counts.cjs (needs Playwright). The connector counts the built-in questions: what the app sends with each
// upload matches its bank, arete_overview and bank_summary add it to the saved questions, and both say so when a save has no counts yet.
const assert = require('node:assert/strict'), http = require('node:http'), fs = require('node:fs'), path = require('node:path'), { chromium } = require('playwright');
const root = path.join(__dirname, '..', '..'), TOKEN = 'test'.repeat(8), TYPE = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json' };
const server = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split('?')[0]).replace(/\/$/, '/index.html')); fs.readFile(f, (e, d) => { r.writeHead(e ? 404 : 200, { 'content-type': TYPE[path.extname(f)] || 'application/octet-stream' }); r.end(d); }); });
(async () => {
  await new Promise((ok) => server.listen(0, ok)); const browser = await chromium.launch(); let row = null;
  try {
    const p = await (await browser.newContext({ serviceWorkers: 'block' })).newPage();
    await p.route((u) => u.hostname !== 'localhost', (r) => { // a pretend cloud that keeps what the app uploads
      const q = r.request(), send = (b) => r.fulfill({ status: 200, contentType: 'application/json', headers: { 'access-control-allow-origin': '*', 'access-control-allow-headers': '*', 'access-control-allow-methods': '*' }, body: JSON.stringify(b) });
      if (q.url().includes('/auth/')) return send({ access_token: 'a', refresh_token: 'r', expires_in: 9999, user: { id: 'student', email: 'x@y.z' } });
      if (!q.url().includes('ascent_data')) return send([]);
      if (/POST|PATCH/.test(q.method())) row = { data: q.postDataJSON().data, updated_at: 't' + Date.now() };
      return send(row ? [row] : []);
    });
    await p.goto(`http://localhost:${server.address().port}/`); await p.waitForFunction(() => window.A && A.state && A.state.questions.length > 1000);
    const [bank, saved] = await p.evaluate(() => {
      const t = A.state.subjects[0].topics[0]; A.state.questions.push({ id: 'mine', subjectId: 'maths', topicId: t.id, type: 'mcq', q: 'x', options: ['a', 'b'], answer: 0, r: 1200, style: 'skill' });
      const n = {}, all = A.state.questions.filter((q) => !q.partOf && q.pack !== 'econ-mock'); all.forEach((q) => { const z = n[q.topicId] = n[q.topicId] || [0, 0]; z[0]++; if (A.styleOf(q) === 'exam') z[1]++; });
      return [n, t.id];
    });
    await p.evaluate(() => A.sync.signIn('x@y.z', 'p')); for (let i = 0; i < 100 && !row; i++) await p.waitForTimeout(100);
    assert.ok(row, 'the app uploaded'); assert.ok(row.data.questions.every((q) => !q.pack), 'packs stay out of the cloud'); assert.ok(JSON.stringify(row.data.packCounts).length < 20000, 'the counts are small');
    const { makeHandler } = await import('../../supabase/functions/arete-mcp/index.ts');
    const ask = async (name, data) => (await (await makeHandler({ SUPABASE_URL: 'http://x', ARETE_USER_ID: 'student', ARETE_TOKEN: TOKEN }, async () => Response.json([{ data }]))(new Request('http://x/' + TOKEN, { method: 'POST', body: JSON.stringify({ jsonrpc: '2.0', id: 1, method: 'tools/call', params: { name, arguments: {} } }) }))).json()).result.content[0].text;
    const over = await ask('arete_overview', row.data), sum = await ask('bank_summary', row.data); let total = 0;
    row.data.subjects.forEach((s) => s.topics.forEach((t) => {
      const [n, ex] = bank[t.id] || [0, 0], line = (x) => x.split('\n').find((l) => l.startsWith('- ' + t.name + (x === over ? ' |' : ':'))); total += n;
      assert.ok(line(over).includes(`| ${n} questions (${n - ex} skill, ${ex} exam style`), line(over) + ' should have ' + n + ', ' + ex);
      assert.ok(line(sum).startsWith(`- ${t.name}: ${n || 'none'}`), line(sum) + ' should have ' + n);
      if (n) assert.equal([...line(sum).matchAll(/\((?:exam style|skill)\) (\d+)/g)].reduce((a, m) => a + +m[1], 0), n, line(sum));
    }));
    assert.ok(row.data.questions.some((q) => q.id === 'mine' && q.topicId === saved)); for (const x of [over, sum]) assert.match(x, /^The counts include/);
    const old = { ...row.data }; delete old.packCounts; for (const n of ['arete_overview', 'bank_summary']) assert.match(await ask(n, old), /^WARNING: these counts leave out/);
    console.log(over.split('\n').slice(0, 5).join('\n') + '\n' + sum.split('\n').slice(0, 5).join('\n')); console.log(`Pack counts ok: ${total} questions, ${JSON.stringify(row.data.packCounts).length} bytes`);
  } finally { await browser.close(); server.close(); }
})().catch((e) => { console.error(e); process.exit(1); });

/* Keeps Space the same on every device. Each page and each finished paper is one row in the Supabase table space_pages (supabase/space.sql),
   which only the signed-in owner can read. Everything is still saved on the device first, so Space works the same with no internet, signed
   out, or before the table exists.

   For each thing it remembers, on this device, the version it last had in common with the cloud (the base). So when a page changed here and
   on another device, it can tell what each side did and keep both: stroke by stroke for writing. A row is only ever changed if it is still
   at the version this device last saw; if not, the newer one is fetched and merged first. Deleting is only passed on when you delete
   something: a page that is merely missing here comes back. If one device deletes a page and another writes on it, the page stays. */
window.Cloud = function (S) { // S: { pages, sets, pref, raw, clean, worth, busy, writing, flush, touch, show, gone }
  const { pages, sets, pref, clean } = S, TABLE = '/rest/v1/space_pages', recs = new Map(), todo = new Set();
  const app = () => { try { return parent !== window && parent.A && parent.A.sync || null; } catch (_) { return null; } };
  const uid = () => { const a = app(); return a && a.signedIn() ? a.s.session.uid : ''; };
  const here = (id) => pages.get(id) || sets.get(id);
  let state = '', at = 0, cursor = 0, db = null, open = null, early = new Set();

  /* ---------- what a page looks like on its way ---------- */
  const PAGE = ['id', 'sid', 'tid', 'made', 'at', 'q', 'qh', 'paper', 'night', 'tint', 'mark', 'shift', 'quiet', 'own', 'sample', 'set', 'n', 'key', 'lab', 'doc'], SET = ['id', 'kind', 'sid', 'name', 'at', 'tids', 'got', 'of', 'mins', 'limit', 'rank', 'grade', 'place', 'runs', 'lesson', 'done', 'parts'];
  const wire = (x) => { const o = x.kind ? x : S.raw(x), w = {}; (o.kind ? SET : PAGE).forEach((k) => { if (o[k] !== undefined && o[k] !== false) w[k] = o[k]; }); if (!o.kind) w.s = o.s.map((k) => ({ k: k.k, c: k.c, w: k.w, t: k.t, d: k.d, ...(k.dv ? { dv: k.dv } : {}), p: k.p })); return w; };
  const hash = (s) => { let a = 0xdeadbeef, b = 0x41c6ce57; for (let i = 0; i < s.length; i++) { const c = s.charCodeAt(i); a = Math.imul(a ^ c, 2654435761); b = Math.imul(b ^ c, 1597334677); } a = Math.imul(a ^ (a >>> 16), 2246822507) ^ Math.imul(b ^ (b >>> 13), 3266489909); b = Math.imul(b ^ (b >>> 16), 2246822507) ^ Math.imul(a ^ (a >>> 13), 3266489909); return (4294967296 * (2097151 & b) + (a >>> 0)).toString(36); };
  const print = (o) => { const { at: t, qh, ...w } = wire(o); return hash(JSON.stringify(o.kind ? { ...w, at: t } : w)); }; // a page only opened, not changed, has the same one
  const through = async (data, C) => new Uint8Array(await new Response(new Blob([data]).stream().pipeThrough(C)).arrayBuffer());
  const pack = async (o) => {
    const j = JSON.stringify(wire(o)); if (!window.CompressionStream) return j;
    const z = await through(j, new CompressionStream('gzip')); let s = ''; for (let i = 0; i < z.length; i += 32768) s += String.fromCharCode.apply(null, z.subarray(i, i + 32768)); return 'gz:' + btoa(s);
  };
  const unpack = async (d, id) => { // null if it can't be read, and then it is left alone
    try { const o = JSON.parse(d.startsWith('gz:') ? new TextDecoder().decode(await through(Uint8Array.from(atob(d.slice(3)), (c) => c.charCodeAt(0)), new DecompressionStream('gzip'))) : d), c = o.kind ? clean.set(o, true) : clean.page(o, true); return c && c.id === id ? c : null; } catch (_) { return null; }
  };

  /* ---------- what this device last had in common with the cloud ---------- */
  const ask = (mode, f) => new Promise((ok, no) => { if (!db) { ok(); return; } const t = db.transaction(['recs', 'base'], mode), r = f(t.objectStore('recs'), t.objectStore('base')); t.oncomplete = () => ok(r && r.result); t.onabort = t.onerror = () => no(t.error); });
  const note = (id, rec, data) => { recs.set(id, { id, ...rec }); return ask('readwrite', (r, b) => { r.put(recs.get(id)); if (data !== undefined) b.put({ id, data }); }).catch(() => {}); };
  const base = async (id) => { const b = await ask('readonly', (_, s) => s.get(id)).catch(() => null); return b && b.data ? unpack(b.data, id) : null; };
  const start = (who) => open || (open = (async () => {
    db = await new Promise((ok) => { try { const r = indexedDB.open('arete-space-' + who, 1); r.onupgradeneeded = () => { r.result.createObjectStore('recs', { keyPath: 'id' }); r.result.createObjectStore('base', { keyPath: 'id' }); }; r.onsuccess = () => ok(r.result); r.onerror = () => ok(null); setTimeout(() => ok(null), 2500); } catch (_) { ok(null); } });
    (await ask('readonly', (r) => r.getAll()).catch(() => []) || []).forEach((r) => { if (r.id === '#') cursor = r.cursor; else recs.set(r.id, r); });
    const l = [...early]; early = null; changed(l);
    [...sets.values(), ...pages.values()].forEach((o) => { const r = recs.get(o.id); if (r ? r.gone || r.h !== print(o) : S.worth(o)) todo.add(o.id); }); recs.forEach((r) => { if (r.del) todo.add(r.id); });
  })());
  // these were just saved on the device, or deleted from it
  const changed = (ids) => {
    if (early) { ids.forEach((id) => early.add(id)); return; }
    ids.forEach((id) => { const r = recs.get(id), o = here(id); if (o) { if (r && r.del) note(id, { ...r, del: false }); todo.add(id); } else if (r && !r.gone && !r.del) { note(id, { ...r, del: true }); todo.add(id); } });
  };

  /* ---------- two versions of the same page ---------- */
  const j = JSON.stringify, same = (a, b) => j(a === undefined ? null : a) === j(b === undefined ? null : b);
  const pick = (b, l, r, mine, has) => (same(l, r) ? l : has && same(l, b) ? r : has && same(r, b) ? l : mine ? l : r); // the side that changed it; if both did, the later one
  const lines = (p) => { const m = new Map(); (p ? p.s : []).forEach((k) => { const n = [k.t, k.d, k.k, k.p.length, k.dv || ''].join(); let i = 0; while (m.has(n + '#' + i)) i++; m.set(n + '#' + i, k); }); return m; };
  const merge = (b, l, r) => {
    const mine = l.at > r.at, out = { id: l.id, at: Math.max(l.at, r.at) }, has = !!b, o = b || {};
    if (l.kind) { SET.forEach((k) => { const v = pick(o[k], l[k], r[k], mine, has); if (v !== undefined) out[k] = v; }); return out; }
    ['sid', 'tid', 'made', 'paper', 'night', 'tint', 'mark', 'set', 'n', 'key', 'lab', 'sample', 'quiet', 'doc'].forEach((k) => { const v = pick(o[k], l[k], r[k], mine, has); if (v !== undefined) out[k] = v; });
    out.q = pick(o.q, l.q, r.q, mine, has);
    if (!same(l.q, r.q) && !(has && (same(l.q, o.q) || same(r.q, o.q)))) { const more = (((out.q === l.q ? r : l).q) || []).filter((x) => x.k !== 'h' && ![...(out.q || []), ...(o.q || [])].some((y) => same(x, y))); if (more.length) out.q = [...(out.q || []), ...more]; } // a question pasted on each: both stay
    // the writing hangs from the bottom of the question, so if that differs it is compared, and put back, from there
    const loose = !same(l.q, r.q) || !!l.shift !== !!r.shift || has && (!same(o.q, l.q) || !!o.shift !== !!l.shift), off = (p) => (loose && !p.shift ? p.qh : 0), B = lines(b), L = lines(l), R = lines(r), ob = has ? off(b) : 0, ol = off(l), or = off(r);
    const look = (k) => j([k.c, k.w, k.p.map((v, i) => (i % 3 === 1 ? Math.round((v - k.p[1]) * 100) : v))]), eq = (x, ox, y, oy) => look(x) === look(y) && Math.abs(x.p[1] - ox - y.p[1] + oy) < 0.06;
    const home = !l.shift && same(out.q, l.q) ? l : !r.shift && same(out.q, r.q) ? r : null, to = loose && home ? home.qh : 0, put = (k, from) => (to === from ? k : Ink.make({ ...k, p: k.p.map((v, i) => (i % 3 === 1 ? v - from + to : v)) }));
    out.s = []; let joined = false;
    new Set([...(mine ? L : R).keys(), ...(mine ? R : L).keys()]).forEach((n) => {
      const x = B.get(n), y = L.get(n), z = R.get(n);
      if (y && z) { const left = eq(y, ol, z, or) || x && eq(z, or, x, ob) || !(x && eq(y, ol, x, ob)) && mine; out.s.push(left ? put(y, ol) : put(z, or)); return; }
      const k = y || z; if (x && look(k) === look(x)) return; joined = true; out.s.push(put(k, y ? ol : or)); // rubbed out on the other device, unless it was changed on this side
    });
    if (joined) out.s.sort((x, y) => x.t - y.t);
    if (loose ? !home : l.shift) { out.shift = true; out.qh = 0; } else out.qh = (home || l).qh;
    if (l.own || r.own) out.own = true; if (out.s.length || out.mark || out.own) delete out.quiet; return out;
  };

  /* ---------- in ---------- */
  const call = async (path, opt) => {
    const r = await app().req(TABLE + path, opt); if (r.ok || r.status === 409) return r;
    const e = new Error((r.body && r.body.message) || 'Error ' + r.status); e.status = r.status; e.kind = r.status === 404 || r.body && /^(PGRST205|42P01)$/.test(r.body.code) ? 'setup' : 'error'; throw e;
  };
  const wait = (ms) => new Promise((ok) => setTimeout(ok, ms));
  const pull = async (full, only) => {
    let last = full || only ? -1 : Math.max(0, cursor - 50), top = cursor; const need = [], there = new Set(); // looks a little further back too, in case two devices saved at the same instant
    const inList = (l) => '&id=in.(' + encodeURIComponent(l.map((x) => `"${x}"`).join()) + ')';
    if (only) need.push(...only);
    else for (;;) {
      const { body } = await call(`?select=id,rev,gone&rev=gt.${last}&order=rev&limit=1000`);
      body.forEach((x) => { there.add(x.id); const r = recs.get(x.id); if (!r || r.rev !== x.rev || !x.gone && !r.del && !here(x.id)) need.push(x.id); last = x.rev; }); top = Math.max(top, last); if (body.length < 1000) break;
    }
    const rows = [];
    for (let i = 0; i < need.length; i += 15) rows.push(...await Promise.all((await call('?select=id,rev,gone,data' + inList(need.slice(i, i + 15)))).body.map(async (x) => ({ ...x, page: x.gone ? null : await unpack(x.data, x.id), base: recs.has(x.id) ? await base(x.id) : null }))));
    rows.forEach((x) => there.add(x.id)); if (full || only) for (const id of only || [...recs.keys()]) if (!there.has(id) && recs.has(id)) { recs.delete(id); await ask('readwrite', (r, b) => { r.delete(id); b.delete(id); }).catch(() => {}); todo.add(id); } // the table was emptied, so it goes up again
    const got = rows.filter((x) => x.gone || x.page); let tries = 0;
    while (got.some((x) => S.busy(x.id))) { if (++tries > 40) throw Object.assign(new Error('busy'), { kind: 'busy' }); await wait(250); } // not in the middle of a stroke
    const put = [], off = [], held = [];
    got.sort((a, b) => !!(b.page && b.page.kind) - !!(a.page && a.page.kind)).forEach((x) => {
      const { id, rev } = x, rec = recs.get(id), mine = here(id), same = mine && rec && !rec.gone && rec.h === print(mine); let o = x.page; if (rec && rec.rev >= rev && (mine || rec.del || rec.gone)) return;
      if (!o) { if (mine && !same) todo.add(id); else if (mine) { pages.delete(id); sets.delete(id); off.push(mine); } held.push([id, { rev, gone: true, h: '' }, '']); return; }
      if (!mine && rec && rec.del && x.base && print(x.base) === print(o)) { todo.add(id); held.push([id, { rev, h: rec.h, del: true }, x.data]); return; }
      const theirs = print(o);
      if (mine && !same) { if (!!mine.kind !== !!o.kind) return; const l = mine.kind ? clean.set(mine, true) : clean.page(mine, true); o = merge(rec && !rec.gone ? x.base : null, l || mine, o); if (print(o) !== theirs) todo.add(id); }
      if (mine) { Object.keys(mine).forEach((k) => delete mine[k]); Object.assign(mine, o); } else (o.kind ? sets : pages).set(id, o);
      put.push(id); held.push([id, { rev, h: theirs }, x.data]);
    });
    // a page whose paper has gone is an ordinary page
    pages.forEach((p) => { if (p.set && !sets.has(p.set)) { ['set', 'key', 'n', 'lab', 'quiet'].forEach((k) => delete p[k]); put.push(p.id); todo.add(p.id); } });
    held.forEach(([id, r]) => recs.set(id, { id, ...r }));
    if (put.length || off.length) { S.touch([...put, ...off.map((o) => o.id)]); await S.flush(); }
    await Promise.all(held.map(([id, r, data]) => { const now = recs.get(id); return note(id, { ...r, del: r.del || !!(now && now.del) }, data); }));
    if (!only && rows.length === got.length && top > cursor) { cursor = top; await ask('readwrite', (r) => { r.put({ id: '#', cursor }); }).catch(() => {}); }
    if (put.length || off.length) S.show(put, off);
  };

  /* ---------- out ---------- */
  const send = async (id) => { // true: the cloud has a version this device hasn't seen
    const o = here(id), r = recs.get(id); let data = '', h = '';
    if (o) { h = print(o); if (r ? !r.gone && r.h === h : !S.worth(o)) { todo.delete(id); return false; } data = await pack(o); } else if (!r || r.gone || !r.del) { todo.delete(id); return false; }
    todo.delete(id);
    try {
      const body = j(r ? { gone: !o, data } : { id, gone: false, data }), opt = { headers: { Prefer: 'return=representation' }, body, ...(document.hidden && body.length < 15000 ? { keepalive: true } : {}) };
      const x = r ? await call(`?id=eq.${encodeURIComponent(id)}&rev=eq.${r.rev}&select=rev`, { method: 'PATCH', ...opt }) : await call('?select=rev', { method: 'POST', ...opt });
      if (x.status === 409 || !x.body || !x.body.length) { todo.add(id); return true; }
      await note(id, { rev: x.body[0].rev, h, gone: !o, del: !!o && !here(id) }, data); if (!!here(id) !== !!o) todo.add(id); return false;
    } catch (e) { todo.add(id); throw e; }
  };
  const push = async () => {
    const all = [...todo], one = (x) => sets.has(x), clash = []; let bad = null;
    const each = async (l, n) => { const q = l.slice(); await Promise.all(Array.from({ length: n }, async () => { while (q.length && !(bad && !bad.status)) { const id = q.shift(); try { if (await send(id)) clash.push(id); } catch (e) { if (e.kind === 'setup') q.length = 0; bad = bad && !bad.status ? bad : e; } } })); }; // one page being refused doesn't hold up the rest
    await each(all.filter(one), 1); if (!bad) await each(all.filter((x) => !one(x)), 4); // papers first, so no page gets there before its paper
    if (bad) throw bad; return clash;
  };

  /* ---------- when ---------- */
  let busy = null, more = null, timer = 0, first = 0, seen = false, ready = false;
  const go = async (full) => {
    if (!ready) return; const who = uid(); if (!who) { state = app() ? 'signin' : 'alone'; return; }
    const owner = pref.get('owner', ''); if (owner && owner !== who) { state = 'other'; return; } if (!owner) pref.set('owner', who); await start(who);
    if (!navigator.onLine) { state = 'offline'; return; }
    try {
      if (!document.hidden) await pull(full || !seen); if (!document.hidden) seen = true;
      for (let i = 0; i < 4 && todo.size; i++) { const clash = await push(); if (clash.length) await pull(false, clash); else break; }
      state = 'on'; at = Date.now(); pref.set('synced', at);
    } catch (e) { if (e.kind === 'busy') { soon(); return; } state = !navigator.onLine || !e.status ? 'offline' : e.kind || 'error'; if (state === 'error') console.warn('Space could not sync.', e); }
  };
  const now = (full) => { // one at a time; asked again meanwhile, it goes round once more
    clearTimeout(timer); timer = first = 0; if (busy) return more || (more = busy.then(() => { more = null; return now(full); }));
    return (busy = go(full).catch((e) => console.warn('Space could not sync.', e)).then(() => { busy = null; }));
  };
  const soon = () => { first = first || Date.now(); clearTimeout(timer); const due = () => { if (S.writing(Date.now() - first < 90000 ? 8000 : 1500)) timer = setTimeout(due, 700); else now(); }; timer = setTimeout(due, Math.max(0, Math.min(4000, first + 20000 - Date.now()))); }; // once you have written nothing for eight seconds, or after a minute and a half in any short gap, as it is too much work to do under a moving pen
  return {
    begin() { const o = pref.get('owner', ''); ready = true; if (o && app()) start(o); return now(true); }, // once the pages are loaded; deletions are noted even while signed out
    now, changed(ids) { if (!app()) return; changed(ids); soon(); },
    get state() { return state; }, get at() { return at || pref.get('synced', 0); }, get waiting() { return todo.size; }, take() { pref.set('owner', uid()); location.reload(); }
  };
};

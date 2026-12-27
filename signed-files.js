/* Files only you may see, such as the real exam covers. The website's own files can be opened by anyone with the link, so these are
   kept in the Supabase table private_files (supabase/private-files.sql), readable only by their owner, and come down after you sign in.
   A.signedFile(name) gives a file's text, or null while signed out or before it has arrived: draw the plain version then.
   Files are kept on the device too (IndexedDB arete-private), so they are there offline, and are removed when you sign out. */
(function () {
  const A = window.A, S = A.sync, mem = new Map();
  let who = '', busy = null;
  const uid = () => (S.signedIn() ? S.s.session.uid : '');
  A.signedFile = (name) => { const f = uid() && uid() === who ? mem.get(name) : null; return f ? f.text : null; };

  /* ---------- on the device ---------- */
  const box = (mode, f) => new Promise((ok) => {
    try {
      const r = indexedDB.open('arete-private', 1);
      r.onupgradeneeded = () => r.result.createObjectStore('files', { keyPath: 'name' });
      r.onerror = () => ok(null);
      r.onsuccess = () => { const d = r.result, t = d.transaction('files', mode), q = f(t.objectStore('files')); t.oncomplete = () => { d.close(); ok(q && q.result); }; t.onabort = t.onerror = () => { d.close(); ok(null); }; };
    } catch (e) { ok(null); }
  });
  const forget = () => { mem.clear(); who = ''; return box('readwrite', (s) => s.clear()); };

  // stored squeezed (gzip, then base64) so that the setup is small enough to paste
  const open = async (data) => {
    if (!data.startsWith('gz:')) return data;
    const bytes = Uint8Array.from(atob(data.slice(3)), (c) => c.charCodeAt(0));
    return new Response(new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip'))).text();
  };
  // never draws over something being answered or typed; the files show the next time the page is drawn
  const redraw = () => {
    const el = document.activeElement, typing = el && /^(INPUT|TEXTAREA|SELECT)$/.test(el.tagName);
    if (typing || (A.penDown && A.penDown()) || (A.ui.ql && A.ui.ql.phase && A.ui.ql.phase !== 'done') || (A.ui.review && !A.ui.review.done) || /^#\/(live|space|papers\/(sit|mark|sim))/.test(location.hash)) return;
    A.render();
  };

  const load = async () => {
    const me = uid();
    if (!me) { await forget(); return; }
    let changed = false;
    if (who !== me) {
      mem.clear();
      const kept = (await box('readonly', (s) => s.getAll())) || [];
      if (uid() !== me) return;
      if (kept.some((f) => f.uid !== me)) await forget(); else kept.forEach((f) => mem.set(f.name, f));
      who = me; changed = mem.size > 0;
    }
    if (changed) redraw();
    if (!navigator.onLine) return;
    const list = await S.req('/rest/v1/private_files?select=name,updated_at');
    if (!list.ok || !Array.isArray(list.body) || uid() !== me) return; // not set up yet, or no answer: keep what is here
    const there = new Set(list.body.map((f) => f.name)); let news = false;
    for (const name of [...mem.keys()]) if (!there.has(name)) { mem.delete(name); await box('readwrite', (s) => s.delete(name)); news = true; }
    for (const f of list.body) {
      if ((mem.get(f.name) || {}).at === f.updated_at) continue;
      const r = await S.req('/rest/v1/private_files?select=data&name=eq.' + encodeURIComponent(f.name));
      if (!r.ok || !r.body || !r.body[0]) continue;
      let text; try { text = await open(r.body[0].data); } catch (e) { console.warn('Could not open ' + f.name, e); continue; }
      if (uid() !== me) return; // signed out meanwhile
      const rec = { name: f.name, uid: me, at: f.updated_at, text };
      mem.set(f.name, rec); await box('readwrite', (s) => s.put(rec)); news = true;
      if (uid() !== me) { await forget(); return; }
    }
    if (news) redraw();
  };
  A.getSignedFiles = () => busy || (busy = load().catch(() => {}).finally(() => { busy = null; }));

  const signIn = S.signIn, signOut = S.signOut;
  S.signIn = async (...a) => { const r = await signIn(...a); if (r.ok) A.getSignedFiles(); return r; };
  S.signOut = () => { signOut(); forget(); };
  window.addEventListener('load', () => A.getSignedFiles());
  window.addEventListener('online', () => A.getSignedFiles());
})();

/* Save a copy, load a copy: every page in one file (JSON, zipped where the browser can), and back again here or on another device. The pages
   also sync by themselves (cloud.js), and what comes from there is checked with the same rules as a file. Loading never removes anything: the newer of two versions of a page stays. */
window.Copies = function (S) {
  const { $, icon, plural, pages, sets, pref, toast, showPop, closePop } = S, WEEK = 7 * 864e5, btn = $('#safe');
  const zip = async (blob, C) => new Response(blob.stream().pipeThrough(C)).blob();

  /* ---------- out ---------- */
  const make = async () => {
    const list = [...pages.values()].filter((p) => p.q || p.s.length || p.key), json = JSON.stringify({ arete: 'space', v: 1, at: Date.now(), sets: [...sets.values()], pages: list.map((p) => ({ ...p, s: p.s.map(({ b, ...k }) => k) })) });
    const blob = new Blob([json], { type: 'application/json' }), d = new Date(), name = `arete-space-${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}.json`;
    if (!window.CompressionStream) return new File([blob], name, { type: 'application/json' });
    return new File([await zip(blob, new CompressionStream('gzip'))], name + '.gz', { type: 'application/gzip' });
  };
  const saved = (msg) => { pref.set('copied', Date.now()); nudge(); closePop(); toast(msg); };
  const out = async (f) => { // an iPad gets its share sheet (Save to Files, AirDrop); a computer gets a download
    if (matchMedia('(pointer:coarse)').matches && navigator.canShare && navigator.canShare({ files: [f] })) {
      try { await navigator.share({ files: [f] }); saved('Copy saved.'); return; } catch (e) { if (e.name === 'AbortError') return; }
    }
    const a = document.createElement('a'); a.href = URL.createObjectURL(f); a.download = f.name; document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 60000);
    saved('Copy saved to your downloads.');
  };

  /* ---------- in: only what a page is made of is taken from the file ---------- */
  const num = (v, d = 0) => (Number.isFinite(+v) ? +v : d), str = (v, n = 200) => String(v == null ? '' : v).slice(0, n), plain = (v) => str(v).replace(/[<>&"]/g, '');
  const html = (h) => {
    const d = new DOMParser().parseFromString(String(h || ''), 'text/html');
    d.querySelectorAll('script,style,link,meta,base,iframe,frame,object,embed,form,input,button,textarea,audio,video,foreignObject,animate,set').forEach((n) => n.remove());
    d.querySelectorAll('*').forEach((n) => [...n.attributes].forEach((a) => { if (/^on/i.test(a.name) || a.name === 'srcset' || (/^(src|href|xlink:href|action|formaction)$/i.test(a.name) && !/^(data:image\/(png|jpeg|webp|gif)|#)/i.test(a.value.trim()))) n.removeAttribute(a.name); }));
    return d.body.innerHTML;
  };
  const picture = (v) => (/^data:image\/(png|jpeg|webp|gif);base64,/.test(v) ? v : '');
  const stroke = (k) => (Array.isArray(k.p) && k.p.length >= 3 && k.p.length % 3 === 0 && k.p.every(Number.isFinite) ? Ink.make({ k: k.k === 'h' || k.k === 't' && k.p.length === 6 ? k.k : 'p', c: Ink.INKS[k.c] || /^#[0-9a-f]{6}$/i.test(k.c) ? k.c : 'ink', w: Math.min(240, Math.max(0.5, num(k.w, 2.6))), t: num(k.t), d: num(k.d), ...(key(k.dv) ? { dv: k.dv } : {}), p: k.p }) : null);
  const block = (b) => (b.k === 'h' ? { k: 'h', v: html(b.v), t: str(b.t, 20000) } : b.k === 'i' ? { k: 'i', v: picture(b.v), w: num(b.w, 300), h: num(b.h, 200) } : { k: 't', v: str(b.v, 50000) });
  const mark = (m) => (m ? { t: str(m.t, 50000), got: m.got == null ? null : num(m.got), of: m.of == null ? null : num(m.of), ...(m.at ? { at: num(m.at) } : {}), ...(m.h ? { h: html(m.h) } : {}), ...(m.say ? { say: plain(m.say) } : {}), ...(m.how ? { how: plain(m.how) } : {}) } : null);
  const SID = /^(maths|cs|econ)$/, key = (v) => /^[\w:.-]{1,80}$/.test(v); // 'far': from another device, which may know a topic this one hasn't got yet
  const page = (p, far) => {
    if (!p || !key(p.id) || !Array.isArray(p.s)) return null; const t = Q.topic(p.tid), o = { id: p.id, sid: t ? t.sid : SID.test(p.sid) ? p.sid : 'maths', tid: t ? t.id : far && key(p.tid) ? p.tid : null, made: num(p.made), at: num(p.at), q: Array.isArray(p.q) && p.q.length ? p.q.map(block) : null, qh: num(p.qh), s: p.s.map(stroke).filter(Boolean), paper: /^(lined|squared|exam|edexcel|aqa|eduqas|dots|plain)$/.test(p.paper) ? p.paper : 'lined', night: !!p.night, mark: mark(p.mark) };
    ['shift', 'quiet', 'own', 'sample'].forEach((k) => { if (p[k]) o[k] = true; }); if (/^(cream|rose|mint|sky|lilac|navy|board|plum)$/.test(p.tint)) o.tint = p.tint; if (key(p.set)) { o.set = p.set; o.n = num(p.n, 1); if (p.key != null && key(p.key)) o.key = p.key; } if (p.lab) o.lab = str(p.lab); if (p.doc && key(p.doc)) o.doc = p.doc; return o;
  };
  const set = (z, far) => (z && key(z.id) && S.shut(z.kind) && SID.test(z.sid) ? { id: z.id, kind: z.kind, sid: z.sid, name: str(z.name), at: num(z.at), tids: (Array.isArray(z.tids) ? z.tids : []).filter((t) => Q.topic(t) || far && key(t)), got: num(z.got), of: num(z.of), mins: num(z.mins), limit: num(z.limit), rank: plain(z.rank), grade: plain(z.grade), place: num(z.place), ...(Array.isArray(z.runs) ? { runs: z.runs.map((r) => num(r)) } : {}), ...(z.lesson ? { lesson: str(z.lesson) } : {}), ...(z.sig ? { sig: plain(z.sig) } : {}), ...(z.done != null ? { done: num(z.done) } : {}), ...(z.parts != null ? { parts: num(z.parts) } : {}) } : null);
  const load = async (f) => {
    let d; try {
      const head = new Uint8Array(await f.slice(0, 2).arrayBuffer()), zipped = head[0] === 31 && head[1] === 139;
      d = JSON.parse(await (zipped ? await zip(f, new DecompressionStream('gzip')) : f).text()); if (d.arete !== 'space' || !Array.isArray(d.pages)) throw new Error('not a copy of Space');
    } catch (_) { toast('That file isn’t a copy of Space.'); return; }
    const n = await S.took({ pages: d.pages.map(page).filter(Boolean), sets: (d.sets || []).map(set).filter(Boolean) }); nudge();
    toast(n < 0 ? 'Loaded, but this browser is not saving your pages.' : n ? `${plural(n, 'page')} loaded.` : 'You already have everything in that copy.');
  };
  const choose = () => { const i = document.createElement('input'); i.type = 'file'; i.onchange = () => { if (i.files[0]) load(i.files[0]); }; i.click(); }; // no file types given: an iPad would grey out a .gz

  /* ---------- the button ---------- */
  const last = () => pref.get('copied', 0), count = () => [...pages.values()].filter(S.real);
  const due = () => { const l = count(); return S.cloud().state !== 'on' && l.length > 0 && Date.now() - last() > WEEK && l.some((p) => p.at > last()); };
  const nudge = () => { const d = due(); btn.classList.toggle('due', d); btn.setAttribute('aria-label', d ? 'Save a copy of your pages. It has been a while' : 'Save or load a copy of your pages'); };
  const where = () => { // where your pages are, and what to do if it is only here
    const c = S.cloud(), t = c.at ? new Date(c.at).toLocaleString('en-GB', { ...(Date.now() - c.at > 6e7 ? { day: 'numeric', month: 'long' } : {}), hour: '2-digit', minute: '2-digit' }) : '';
    if (c.state === 'on') return `Your pages sync by themselves. Last synced at ${t}.${c.waiting ? ` ${plural(c.waiting, 'change')} still to go.` : ''} You can also save them all in one file.`;
    if (c.state === 'offline') return t ? `You are offline. Your pages are safe on this device and will sync when you are back. Last synced at ${t}.` : 'You are offline. Your pages are on this device.';
    if (c.state === 'signin') return 'Your pages are only on this device. Sign in to sync in Settings, or save a copy to be safe.';
    if (c.state === 'other') return 'You are signed in with a different account from the one these pages sync with, so they have stopped syncing.';
    if (c.state === 'error') return 'Your pages are safe on this device, but they could not sync just now. Areté keeps trying. Save a copy to be safe.';
    return 'Your pages are only on this device. Save a copy to be safe, or to open them on another one.';
  };
  btn.onclick = async () => {
    if (S.pop.kind === 'safe') { closePop(); return; } const n = count().length, at = last();
    showPop(`<h2>${S.cloud().state === 'on' ? 'On all your devices' : 'Keep a copy'}</h2><p class="none">${where()}</p>${S.cloud().state === 'other' ? '<div class="acts"><button class="ghost" id="cptake">Sync with this account</button></div>' : ''}<div class="acts"><button class="go" id="cpout" disabled>Save a copy</button><button class="ghost" id="cpin">Load a copy</button></div><p class="none">${at ? `Last saved ${new Date(at).toLocaleDateString('en-GB', { day: 'numeric', month: 'long' })}` : 'Not saved yet'}, ${plural(n, 'page')} now.</p>`, btn, 'safe'); S.pop.classList.add('keepcopy');
    if ($('#cptake')) $('#cptake').onclick = () => S.cloud().take(); $('#cpin').onclick = () => { closePop(); choose(); }; if (!n) return;
    try { const f = await make(), b = $('#cpout'); if (b) { b.disabled = false; b.onclick = () => out(f); } } catch (_) { toast('The copy could not be made.'); } // made before you press, or an iPad won't share it
  };
  document.addEventListener('visibilitychange', nudge); setTimeout(nudge, 1500); return { load, make, nudge, page, set };
};

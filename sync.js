/* Cloud sync with Supabase.
   - You sign in once per device with the email and password you made in Supabase.
   - The whole app state is one JSON row in the table ascent_data, readable only by you.
   - Every change is saved on the device first, then uploaded a couple of seconds later.
   - If two devices changed the same data, you are asked which copy to keep. Flashcards are merged card by card. */
(function () {
  const A = window.A;
  // The URL and publishable key are meant to be public. Row level security is what keeps your data private.
  const C = Object.assign({ url: 'https://btuvocnueuewjiejfjvz.supabase.co', key: 'sb_publishable_98mYZ0xbpv6ltv2wmZygIg_M6dsnSSt' }, window.ASCENT_CONFIG || {});
  const SK = 'ascent.sync';
  const S = (A.sync = { cfg: C, s: {}, busy: false, applying: false, timer: null, status: 'off', msg: '' });
  try { S.s = JSON.parse(localStorage.getItem(SK)) || {}; } catch (e) { S.s = {}; }
  const persist = () => { try { localStorage.setItem(SK, JSON.stringify(S.s)); } catch (e) { /* ignore */ } };
  S.signedIn = () => !!(S.s.session && S.s.session.refresh);

  /* ---------- status light ---------- */
  const COLORS = { off: 'var(--line2)', synced: '#3BE08A', pending: '#FFD60A', syncing: '#FFD60A', error: '#FF9A7A', offline: '#8A93A6' };
  const LABELS = { off: 'Not signed in', synced: 'Synced', pending: 'Changes waiting to upload', syncing: 'Syncing', error: 'Sync problem', offline: 'Offline' };
  S.dotHtml = () => (!S.signedIn() ? '<a class="signin" href="#/settings?sync=1">Sign in to sync</a>' : `<span id="syncdot" class="syncdot" role="img" aria-label="${LABELS[S.status]}" title="${LABELS[S.status]}${S.msg ? ': ' + A.esc(S.msg) : ''}" style="background:${COLORS[S.status]}"></span>`);
  function setStatus(st, msg) {
    S.status = st; S.msg = msg || '';
    const d = document.getElementById('syncdot');
    if (d) { d.style.background = COLORS[st]; d.title = LABELS[st] + (msg ? ': ' + msg : ''); d.setAttribute('aria-label', LABELS[st]); }
    const m = document.getElementById('syncmsg');
    if (m) m.textContent = LABELS[st] + (msg ? '. ' + msg : '') + (S.s.last ? '. Last sync ' + new Date(S.s.last).toLocaleTimeString('en-GB', { hour: '2-digit', minute: '2-digit' }) : '');
  }

  /* ---------- talking to Supabase ---------- */
  function setSession(b, email) {
    S.s.session = { access: b.access_token, refresh: b.refresh_token, exp: Date.now() + (b.expires_in || 3600) * 1000, uid: b.user.id, email: email || (b.user && b.user.email) || '' };
    persist();
  }
  let fresh = null; // one new sign-in token at a time, as Space asks for one too (space/cloud.js)
  const token = () => fresh || (fresh = newToken().finally(() => { fresh = null; }));
  async function newToken() {
    const se = S.s.session;
    if (!se) throw new Error('Not signed in');
    if (Date.now() < se.exp - 60000) return se.access;
    const r = await fetch(C.url + '/auth/v1/token?grant_type=refresh_token', { method: 'POST', headers: { apikey: C.key, 'Content-Type': 'application/json' }, body: JSON.stringify({ refresh_token: se.refresh }) });
    let b = {}; try { b = await r.json(); } catch (e) { /* ignore */ }
    if (r.status >= 500 || r.status === 429) throw new Error('Could not reach Supabase. Trying again soon.'); // its fault, so you stay signed in
    if (!r.ok) { S.s.session = null; persist(); setStatus('off'); throw new Error('Signed out. Please sign in again.'); }
    setSession(b, se.email);
    return S.s.session.access;
  }
  async function req(path, opt) {
    opt = opt || {};
    const headers = Object.assign({ apikey: C.key, 'Content-Type': 'application/json', Authorization: 'Bearer ' + (await token()) }, opt.headers || {});
    const res = await fetch(C.url + path, Object.assign({}, opt, { headers }));
    let body = null; try { body = await res.json(); } catch (e) { /* empty body */ }
    return { ok: res.ok, status: res.status, body };
  }
  S.req = req;
  const errText = (r) => (r.body && (r.body.message || r.body.error_description || r.body.hint)) || 'Error ' + r.status;

  S.signIn = async (email, password) => {
    let r, b = {};
    try {
      r = await fetch(C.url + '/auth/v1/token?grant_type=password', { method: 'POST', headers: { apikey: C.key, 'Content-Type': 'application/json' }, body: JSON.stringify({ email, password }) });
      try { b = await r.json(); } catch (e) { /* ignore */ }
    } catch (e) { return { ok: false, error: 'Could not reach Supabase. Check your internet.' }; }
    if (!r.ok) return { ok: false, error: b.error_description || b.msg || b.message || 'Sign in failed' };
    if (S.s.session && S.s.session.uid !== b.user.id) { S.s.remoteTs = null; S.s.dirty = false; }
    setSession(b, email);
    await S.sync();
    return { ok: true };
  };
  S.signOut = () => { S.s.session = null; S.s.remoteTs = null; S.s.dirty = false; persist(); setStatus('off'); };

  /* ---------- the sync itself ---------- */
  // does this copy of the data hold anything worth keeping? Settings count too.
  const meaningful = (s) => {
    if (!s) return false;
    const def = {}; A.defaultSubjects().forEach((x) => { def[x.id] = x.target; });
    return !!((s.ratings && Object.keys(s.ratings).length) || (s.matches || []).length || (s.cards || []).some((c) => c.type !== 'play' || c.reps) || (s.qualis || []).length || (s.studies || []).length || (s.questions || []).some((q) => !q.pack) || (s.exams || []).length || (s.notes || []).length || (s.taught || []).length || (s.ranked || []).length || (s.papers || []).length || (s.prefs && (s.prefs.extra || s.prefs.pen !== 15 && s.prefs.pen !== 90)) || s.resultsDate || (s.name && s.name !== 'You') || (s.theme && (s.theme.acc || s.theme.surf)) ||
      (s.subjects || []).some((x) => x.examDate || (def[x.id] && x.target !== def[x.id]) || (x.topics || []).some((t) => t.custom)));
  };
  const hasAnything = () => meaningful(A.state);
  const midRun = () => (A.ui.ql && A.ui.ql.phase && A.ui.ql.phase !== 'done') || (A.ui.review && !A.ui.review.done) || /^#\/live/.test(location.hash);

  function applyRemote(row) {
    S.applying = true;
    try {
      if (!row.data.cardsOld && (A.state.cardsOld || []).length) row.data.cardsOld = A.state.cardsOld; // sent by a device whose app is too old to know them
      if (!row.data.cardTopics && A.state.cardTopics) row.data.cardTopics = A.state.cardTopics;
      if (!row.data.cardFixes && A.state.cardFixes) row.data.cardFixes = A.state.cardFixes;
      if (!row.data.climbs && A.state.climbs) { row.data.climbs = A.state.climbs; row.data.grade4 = A.state.grade4; }
      A.state = A.upgrade(Object.assign(A.blank(), row.data));
      A.save();
    } finally { S.applying = false; }
    S.s.remoteTs = row.updated_at; S.s.dirty = false; persist();
    A.applyTheme(); A.render();
  }
  // Build views only for explicitly enabled subjects. The private sync row
  // already contains the source notes. No separate requests to tutor services.
  let localRevision = 0;
  async function cloudData() {
    const enabled = Object.values(A.state.tutorBriefs || {}).some(opt => opt?.enabled);
    const mod = enabled ? await import('./vault/src/memory.js') : null;
    const data = Object.assign({}, A.persistable(A.state), { packCounts: A.packCounts() });
    return mod ? mod.connectorCopy(A, data) : data;
  }
  async function insertRow(uid) {
    const revision = localRevision;
    const r = await req('/rest/v1/ascent_data', { method: 'POST', headers: { Prefer: 'return=representation' }, body: JSON.stringify({ user_id: uid, data: await cloudData() }) });
    if (r.status === 409) { S.s.remoteTs = null; persist(); return 'again'; }
    if (!r.ok) throw new Error(errText(r));
    S.s.remoteTs = r.body[0].updated_at; S.s.dirty = revision !== localRevision; persist();
    if (S.s.dirty) return 'again';
  }
  async function pushRow(uid) {
    if (!S.s.remoteTs) return insertRow(uid);
    const revision = localRevision;
    const r = await req('/rest/v1/ascent_data?user_id=eq.' + uid + '&updated_at=eq.' + encodeURIComponent(S.s.remoteTs), { method: 'PATCH', headers: { Prefer: 'return=representation' }, body: JSON.stringify({ data: await cloudData() }) });
    if (!r.ok) throw new Error(errText(r));
    if (!r.body.length) { S.s.remoteTs = null; persist(); return 'again'; } // the cloud changed under us, so look again
    S.s.remoteTs = r.body[0].updated_at; S.s.dirty = revision !== localRevision; persist();
    if (S.s.dirty) return 'again';
  }

  // reading everything in, or getting it ready to send, holds the page up for a moment. So it waits for a gap in the writing
  const writing = () => !document.hidden && !!(A.penDown && A.penDown());
  const gap = async () => { while (writing()) await new Promise((ok) => setTimeout(ok, 500)); };

  S.sync = async (force) => {
    if (!S.signedIn() || S.busy) return;
    if (!navigator.onLine) { setStatus('offline'); return; }
    S.busy = true; setStatus('syncing');
    let again = false;
    try {
      const uid = S.s.session.uid;
      const g = await req('/rest/v1/ascent_data?select=data,updated_at&user_id=eq.' + uid);
      if (!g.ok) throw new Error(errText(g));
      const row = g.body[0];
      if (row && (S.s.dirty || force || S.s.remoteTs !== row.updated_at)) await gap();
      // Keep generated connector views out of conflict checks and local notes.
      if (Array.isArray(row?.data?.notes)) {
        row.data.notes = row.data.notes.filter(n => !(n.areteBriefView === 1 &&
          String(n.id).startsWith('arete-brief-') && n.updated === n.created));
      }
      if (!row) {
        again = (await insertRow(uid)) === 'again'; // always create the cloud copy, even if it only holds settings
      } else if (S.s.remoteTs === row.updated_at) {
        if (S.s.dirty || force) again = (await pushRow(uid)) === 'again';
      } else {
        const unseen = !S.s.remoteTs; // this device has never synced with this row
        if (document.hidden) { setStatus('pending'); S.busy = false; return; } // leaving: only uploads; the rest waits until the app is open again
        if (!hasAnything() || (!S.s.dirty && !unseen)) {
          if (midRun()) { setStatus('pending', 'Will update when you finish'); S.busy = false; return; }
          applyRemote(row);
        } else if (!meaningful(row.data)) {
          S.s.remoteTs = row.updated_at; persist(); again = (await pushRow(uid)) === 'again'; // the cloud copy is empty, so ours wins
        } else {
          if (midRun()) { setStatus('pending', 'Will merge when you finish'); S.busy = false; return; }
          // cards are merged card by card either way, so no card review is lost; the choice is for everything else
          const merged = A.mergeCards ? A.mergeCards(A.state, row.data) : null;
          const useCloud = confirm('Your cloud copy and this device have both changed.\n\nFlashcards are merged from both, so no card reviews are lost.\n\nFor everything else:\nOK = use the CLOUD copy (other changes on this device that are not uploaded are lost).\nCancel = keep THIS DEVICE (the cloud copy is replaced).');
          if (useCloud) applyRemote(row);
          else { S.s.remoteTs = row.updated_at; persist(); }
          if (merged) { Object.assign(A.state, merged); if (A.upgradeCards) A.upgradeCards(A.state); A.save(); A.render(); }
          again = (await pushRow(uid)) === 'again';
        }
      }
      S.s.last = Date.now(); persist();
      setStatus(S.s.dirty ? 'pending' : 'synced');
      if (A.inbox) {
        const confirmed = new Set(!again && !S.s.dirty ? A.state.inboxSeen : []);
        setTimeout(() => A.inbox.pull(confirmed), 0);
      }
      S.syncedThisRun = true; if (A.brainKnowledge) setTimeout(A.brainKnowledge, 0);
    } catch (e) { setStatus(navigator.onLine ? 'error' : 'offline', e.message); }
    finally { S.busy = false; }
    if (again) S.sync();
  };

  // wrap A.save so every change is queued for upload
  const origSave = A.save;
  A.save = function () {
    const saved = origSave.apply(this, arguments);
    if (S.applying || !S.signedIn()) return saved;
    // A late upload response must never clear a newer edit or opt-out.
    localRevision++;
    S.s.dirty = true; persist();
    clearTimeout(S.timer);
    const due = () => { if (writing()) S.timer = setTimeout(due, 1000); else S.sync(); };
    S.timer = setTimeout(due, 2000);
    setStatus('pending');
    return saved;
  };

  S.start = () => {
    if (!S.signedIn()) return;
    S.sync();
    // leaving the app (switching away, locking the iPad, closing the tab): upload straight away rather than after the
    // usual 2 second wait, because a phone or tablet may stop the app before then
    const leave = () => { if (S.s.dirty) { clearTimeout(S.timer); S.sync(); } };
    document.addEventListener('visibilitychange', () => { if (!document.hidden) S.sync(); else leave(); });
    window.addEventListener('pagehide', leave);
    window.addEventListener('online', () => S.sync());
    window.addEventListener('offline', () => setStatus('offline'));
    setInterval(() => { if (!document.hidden && !writing()) S.sync(); }, 60000);
  };

  /* ---------- the Settings panel ---------- */
  A.syncPanel = () => {
    const help = `<details style="margin-top:6px"><summary style="cursor:pointer;min-height:44px;display:flex;align-items:center;font-weight:600">First time setup</summary><ol class="note" style="margin:6px 0 0;padding-left:20px;line-height:1.7">
      <li>In Supabase open <b>SQL Editor</b>, create a new query, paste the contents of <span class="mono">schema.sql</span> from this app, and run it.</li>
      <li>Open <b>Authentication, Users, Add user</b>. Enter your email and a password and tick <b>Auto confirm user</b>.</li>
      <li>Open <b>Authentication, Sign In / Providers</b> and switch off <b>Allow new users to sign up</b>, so nobody else can make an account.</li>
      <li>Sign in below on each device.</li></ol></details>`;
    if (!S.signedIn()) {
      return `<section class="panel"><h2 class="label">Cloud sync</h2><p class="note">Sign in to keep your laptop, phone and school computer in step.</p>
        <form data-form="syncIn" class="fr" style="align-items:flex-end"><label class="f">Email<input name="email" type="email" required autocomplete="username"></label><label class="f">Password<input name="password" type="password" required autocomplete="current-password"></label><div><button class="btn sm" type="submit">Sign in</button></div></form>${help}</section>`;
    }
    return `<section class="panel"><h2 class="label">Cloud sync</h2><p class="note">Signed in as <b>${A.esc(S.s.session.email || '')}</b>. <span id="syncmsg">${LABELS[S.status]}</span></p>
      <div style="display:flex;flex-wrap:wrap;gap:10px"><button class="btn ghost sm" data-act="syncNow">Sync now</button><button class="btn ghost sm" data-act="syncOut">Sign out</button></div>${help}</section>`;
  };
  A.forms.syncIn = async (f) => {
    const btn = f.querySelector('button'); btn.disabled = true; btn.textContent = 'Signing in';
    const r = await S.signIn(f.email.value.trim(), f.password.value);
    if (!r.ok) { A.toast(r.error); btn.disabled = false; btn.textContent = 'Sign in'; return; }
    A.render(); A.toast('Signed in');
  };
  A.acts.syncNow = () => S.sync(true);
  A.acts.syncOut = () => { if (confirm('Sign out? The data stays on this device but stops syncing.')) { S.signOut(); A.render(); } };
})();

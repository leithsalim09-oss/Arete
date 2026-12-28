/* The sync button in the top bar, on every page. It always says how your work stands (Synced, Saving, Offline, Not synced), and
   one press gets everything new: what another device uploaded, the questions, cards and notes Claude or ChatGPT sent, and a new
   version of Areté. A small panel under it says what happened. All of it also happens by itself; this is for not waiting. */
(function () {
  const A = window.A, SAY = 'arete-update-said', pause = (ms) => new Promise((ok) => setTimeout(ok, ms));
  let on = false;

  /* ---------- the button ---------- */
  const ARROWS = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M19.5 9.5A8 8 0 0 0 5 8M4.5 14.5A8 8 0 0 0 19 16"/><path d="M4.5 3.8V8.4H9.1M19.5 20.2V15.6H14.9"/></svg>';
  const WORD = { off: 'Sync is off', synced: 'Synced', pending: 'Saving', wait: 'Waiting', syncing: 'Syncing', error: 'Not synced', offline: 'Offline' };
  let last = 'syncing'; // how the last sync ended. The ones that run by themselves don't change the button while they work, so it never flickers
  const state = () => {
    const S = A.sync; if (!S || !S.signedIn()) return 'off';
    if (S.status !== 'syncing' && S.status !== 'off') last = S.status === 'pending' && S.msg ? 'wait' : S.status;
    return on ? 'syncing' : last;
  };
  const label = (s) => WORD[s] + '. Press to sync now';
  A.updateButton = () => { const s = state(); return `<button class="upd${on ? ' on' : ''}" data-act="getUpdates" data-s="${s}" aria-label="${label(s)}" title="${label(s)}"><i>${ARROWS}</i><span>${WORD[s]}</span></button>`; };
  A.updateLook = () => { const s = state(); document.querySelectorAll('.upd').forEach((b) => { b.classList.toggle('on', on); if (b.dataset.s === s) return; b.dataset.s = s; b.title = label(s); b.setAttribute('aria-label', label(s)); b.querySelector('span').textContent = WORD[s]; }); };
  const spin = (v) => { on = A.updating = v; A.updateLook(); };

  /* ---------- the panel under it: one line each for your work, what Claude sent and the app ---------- */
  const NAMES = { work: 'Your work', claude: 'From Claude', app: 'Areté app' };
  const MARK = { wait: '', busy: '', ok: '<path d="m5 12.500 4.500 4.500L19 7.500"/>', bad: '<path d="M12 6v7.500M12 17.500v.1"/>' };
  let panel = null, rows = {}, timer = 0;
  const shut = () => { clearTimeout(timer); if (panel) panel.remove(); panel = null; };
  const place = () => {
    const b = [...document.querySelectorAll('.upd')].find((x) => x.offsetParent); if (!panel) return; if (!b) return shut();
    const r = b.getBoundingClientRect(), w = panel.offsetWidth, vw = document.documentElement.clientWidth;
    panel.style.top = Math.max(8, r.bottom + 10) + 'px'; panel.style.left = Math.max(12, Math.min(vw - w - 12, r.left + r.width / 2 - w / 2)) + 'px';
  };
  const row = (k, how, text) => {
    rows[k] = [how, text]; const el = panel && panel.querySelector(`[data-k=${k}]`); if (!el) return;
    el.dataset.how = how; el.querySelector('svg').innerHTML = MARK[how]; el.querySelector('p').textContent = text;
  };
  const open = () => {
    shut(); panel = document.createElement('section'); panel.className = 'updp'; panel.setAttribute('aria-label', 'Sync');
    panel.innerHTML = `<ul role="status">${Object.keys(NAMES).map((k) => `<li data-k="${k}"><svg viewBox="0 0 24 24" aria-hidden="true"></svg><b>${NAMES[k]}</b><p></p></li>`).join('')}</ul>`;
    document.body.append(panel); Object.keys(rows).forEach((k) => row(k, ...rows[k])); place();
  };
  // a good result goes by itself, unless you are pointing at it. A bad one stays, with the way to put it right
  const finish = (bad) => {
    if (!panel) return; place(); const off = !A.sync || !A.sync.signedIn();
    if (off || bad) panel.insertAdjacentHTML('beforeend', off ? '<a href="#/settings?sync=1">Sign in to sync</a>' : '<button data-act="getUpdates">Try again</button>');
    else { const go = () => { timer = setTimeout(() => (panel && panel.matches(':hover') ? go() : shut()), 5000); }; go(); }
  };
  document.addEventListener('pointerdown', (e) => { if (panel && !e.target.closest('.updp, .upd')) shut(); });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape') shut(); });
  window.addEventListener('hashchange', shut); window.addEventListener('resize', place);

  // true when a newer version has been downloaded and is ready to load
  const newVersion = async () => {
    if (A.stale) return true; // it arrived earlier and is waiting for a change of page
    if (!('serviceWorker' in navigator)) return false;
    const reg = await navigator.serviceWorker.getRegistration(); if (!reg) return false;
    await reg.update();
    const w = reg.installing || reg.waiting; if (!w) return !!A.stale;
    for (let i = 0; i < 240 && w.state !== 'activated' && w.state !== 'redundant'; i++) await pause(250);
    return w.state === 'activated' || !!A.stale;
  };
  // sync with the cloud, then empty the inbox. Says what arrived
  const collect = async () => {
    const S = A.sync, t0 = Date.now(), idle = async () => { for (let i = 0; i < 40 && S.busy; i++) await pause(250); };
    const stuck = () => (S.status === 'error' || S.status === 'offline' ? S.msg || 'Could not reach the cloud' : '');
    if (!S || !S.signedIn()) return { off: true };
    await idle(); clearTimeout(S.timer); await S.sync();
    if (stuck()) return { bad: stuck() };
    if (S.status === 'pending' && /finish/.test(S.msg)) return { later: true };
    row('claude', 'busy', 'Checking');
    await pause(50); // the sync starts collecting the inbox itself
    for (let i = 0; i < 80 && A.inbox.busy; i++) await pause(150);
    await A.inbox.pull();
    if (S.s.dirty) { await idle(); clearTimeout(S.timer); await S.sync(); if (stuck()) return { bad: stuck() }; } // what just arrived goes up too
    const got = { lesson: 0, questions: 0, cards: 0, note: 0 };
    (A.state.inboxLog || []).filter((x) => x.ts >= t0).forEach((x) => { got[x.kind] = (got[x.kind] || 0) + (x.added || 0) + (x.updated || 0); });
    const list = [[got.lesson, 'lesson'], [got.questions, 'question'], [got.cards, 'card'], [got.note, 'note'], [got.action, 'change']].filter((x) => x[0]).map((x) => A.plural(x[0], x[1]));
    return { list, saved: !S.s.dirty };
  };
  const inHand = () => (A.ui.ql && A.ui.ql.phase && A.ui.ql.phase !== 'done') || /^#\/(live|papers\/(sit|mark|sim))/.test(location.hash);

  A.acts.getUpdates = async () => {
    if (on) { if (panel) shut(); else open(); return; }
    const S = A.sync, off = !S || !S.signedIn(), at = () => new Date().toLocaleTimeString('en-GB', { hour: '2-digit', minute: '2-digit' });
    if (!navigator.onLine) {
      rows = { work: ['bad', off ? 'Only on this device' : 'Safe on this device. It uploads when you are back online'], claude: ['wait', 'Needs the internet'], app: ['wait', 'Needs the internet'] };
      open(); finish(true); return;
    }
    rows = { work: ['busy', 'Syncing'], claude: ['wait', 'Waiting'], app: ['wait', 'Waiting'] };
    spin(true); open();
    let got = {}, fresh = false, failed = false;
    try { got = await collect(); } catch (e) { got = { bad: 'Could not sync' }; }
    const news = got.list && got.list.length ? got.list.join(', ').replace(/, ([^,]*)$/, ' and $1') : '';
    if (got.off) { row('work', 'bad', 'Only on this device'); row('claude', 'wait', 'Sign in to get what Claude sends'); }
    else if (got.bad) { row('work', 'bad', 'Safe on this device, but not uploaded. ' + got.bad); row('claude', 'wait', 'Not checked'); }
    else if (got.later) { row('work', 'wait', 'Syncs when you finish what you are doing'); row('claude', 'wait', 'Arrives after that'); }
    else { row('work', 'ok', got.saved ? 'Saved to the cloud at ' + at() : 'Saving your latest changes'); row('claude', 'ok', news ? news + ' added' : 'Nothing new'); }
    row('app', 'busy', 'Checking for a new version');
    // kept for after the reload, which can come at any moment once a new version is in
    try { sessionStorage.setItem(SAY, [news && 'Got ' + news, 'Areté is updated', got.bad && 'Sync did not work: ' + got.bad].filter(Boolean).join('. ')); } catch (e) { /* only the message is lost */ }
    try { fresh = await newVersion(); } catch (e) { failed = true; }
    if (fresh && !inHand()) { row('app', 'busy', 'Loading the new version'); if (A.saveSettled) await A.saveSettled(); location.reload(); return; }
    try { sessionStorage.removeItem(SAY); } catch (e) { /* ignore */ }
    row('app', failed ? 'bad' : 'ok', fresh ? 'The new version loads when you leave this page' : failed ? 'Could not check for a new version' : 'Latest version');
    spin(false); finish(!!got.bad || failed);
  };
  // the message from just before the reload
  window.addEventListener('load', () => setTimeout(() => {
    try { const m = sessionStorage.getItem(SAY); if (m) { sessionStorage.removeItem(SAY); A.toast(m); } } catch (e) { /* ignore */ }
  }, 600));
})();

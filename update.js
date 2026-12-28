/* The update button in the top bar. One press gets everything new: a new version of Areté, what another device uploaded,
   and the questions, cards and notes Claude or ChatGPT sent. All of it also happens by itself; this is for not waiting. */
(function () {
  const A = window.A, SAY = 'arete-update-said', pause = (ms) => new Promise((ok) => setTimeout(ok, ms));
  let on = false;
  A.updateButton = () => `<button class="upd${on ? ' on' : ''}" data-act="getUpdates" aria-label="Get updates" title="Get updates"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M19.5 9.5A8 8 0 0 0 5 8M4.5 14.5A8 8 0 0 0 19 16"/><path d="M4.5 3.8V8.4H9.1M19.5 20.2V15.6H14.9"/></svg></button>`;
  const spin = (v) => { on = v; document.querySelectorAll('.upd').forEach((b) => b.classList.toggle('on', v)); };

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
    const S = A.sync, t0 = Date.now(); if (!S || !S.signedIn()) return { off: true };
    for (let i = 0; i < 40 && S.busy; i++) await pause(250);
    clearTimeout(S.timer); await S.sync();
    if (S.status === 'error' || S.status === 'offline') return { bad: S.msg || 'Could not reach the cloud' };
    if (S.status === 'pending' && /finish/.test(S.msg)) return { later: true };
    await pause(50); // the sync starts collecting the inbox itself
    for (let i = 0; i < 80 && A.inbox.busy; i++) await pause(150);
    await A.inbox.pull();
    const got = { lesson: 0, questions: 0, cards: 0, note: 0 };
    (A.state.inboxLog || []).filter((x) => x.ts >= t0).forEach((x) => { got[x.kind] = (got[x.kind] || 0) + (x.added || 0) + (x.updated || 0); });
    const list = [[got.lesson, 'lesson'], [got.questions, 'question'], [got.cards, 'card'], [got.note, 'note'], [got.action, 'change']].filter((x) => x[0]).map((x) => A.plural(x[0], x[1]));
    return { list };
  };
  const inHand = () => (A.ui.ql && A.ui.ql.phase && A.ui.ql.phase !== 'done') || /^#\/(live|papers\/(sit|mark|sim))/.test(location.hash);

  A.acts.getUpdates = async () => {
    if (on) return;
    if (!navigator.onLine) { A.toast('You are offline. Try again when you are back online'); return; }
    spin(true);
    let got = {}, fresh = false, failed = false;
    try { got = await collect(); } catch (e) { got = { bad: 'Could not sync' }; }
    const news = got.list && got.list.length ? 'Got ' + got.list.join(', ').replace(/, ([^,]*)$/, ' and $1') : '';
    const cloud = got.off ? 'Sign in to sync to get what Claude and Chat send' : got.bad ? 'Sync did not work: ' + got.bad : got.later ? 'The rest syncs when you finish what you are doing' : '';
    const say = (v) => [news, v, cloud].filter(Boolean).join('. ');
    // kept for after the reload, which can come at any moment once a new version is in
    try { sessionStorage.setItem(SAY, say('Areté is updated')); } catch (e) { /* only the message is lost */ }
    try { fresh = await newVersion(); } catch (e) { failed = true; }
    if (fresh && !inHand()) { if (A.saveSettled) await A.saveSettled(); location.reload(); return; }
    try { sessionStorage.removeItem(SAY); } catch (e) { /* ignore */ }
    spin(false);
    A.toast(say(fresh ? 'The new version loads when you leave this page' : failed ? 'Could not check for a new version' : news || cloud ? '' : 'Everything is up to date'));
  };
  // the message from just before the reload
  window.addEventListener('load', () => setTimeout(() => {
    try { const m = sessionStorage.getItem(SAY); if (m) { sessionStorage.removeItem(SAY); A.toast(m); } } catch (e) { /* ignore */ }
  }, 600));
})();

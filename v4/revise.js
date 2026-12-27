/* Revise: the topics to revise today, for every subject. The tile on Home and the page. What goes on the list is revise.js. */
(function () {
  const A = window.A, V = A.v4, R = A.revise, esc = A.esc;
  V.pages.revise = 'revise';
  const mins = (m) => (m < 60 ? m + ' min' : Math.floor(m / 60) + ' h' + (m % 60 ? ' ' + String(m % 60).padStart(2, '0') : ''));
  const sum = (l) => l.reduce((a, p) => a + p.m, 0);
  const pad = () => { const d = new Date(A.fromKey(R.today())), say = (o) => d.toLocaleDateString('en-GB', o); return `<svg class="rvpad" viewBox="760 0 1100 793" aria-hidden="true"><image width="1983" height="793" href="gallery/datebook.webp"/><g text-anchor="middle"><text x="1310" y="282" font-size="74" fill="#a22917">${say({ month: 'long' })}</text><text x="1306" y="512" font-size="270" font-weight="500">${d.getDate()}</text><text x="1310" y="590" font-size="56">${say({ weekday: 'long' })}</text></g></svg>`; };
  const tick = (p) => { const on = R.done(p), n = esc(V.tname(p.id)); return `<button class="rvt" data-act="rvTick" data-t="${esc(p.id)}" aria-pressed="${on}" aria-label="${n}: ${on ? 'done' : 'mark as done'}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6 12.5 4 4 8-9"/></svg></button>`; };

  // the parts of a topic: tap the ones that are done. Used here and on the topic's page. Behind one button until they are wanted
  const openParts = new Set();
  V.parts = (id) => {
    const all = A.parts.of(id), d = A.parts.done(id); if (!all.length) return '';
    const n = A.parts.cards(id), some = A.parts.partly(id), rest = all.length - d.length;
    if (!some && !openParts.has(id)) return `<div class="tparts"><button class="ask" data-act="rvParts" data-t="${esc(id)}" aria-expanded="false">${d.length ? 'Not all of it done?' : 'Only done part of it?'}</button></div>`;
    return `<div class="tparts"><p>${some ? `${d.length} of ${all.length} parts done. ${n ? V.plural(n, 'card') + ' in Today. ' : ''}The other ${rest === 1 ? 'one stays' : rest + ' stay'} in your plan.` : d.length ? 'Tap any part you haven’t done.' : 'Tap the parts you’ve done.'}</p>
      <div role="group" aria-label="Parts of ${esc(V.tname(id))} you’ve done">${all.map((x) => `<button data-act="rvPart" data-t="${esc(id)}" data-p="${esc(x)}" aria-pressed="${d.includes(x)}">${esc(x)}</button>`).join('')}</div></div>`;
  };

  /* ---------- Home ---------- */
  V.reviseTile = () => {
    const l = R.list(), left = l.filter((p) => !R.done(p)), show = left.concat(l.filter((p) => R.done(p))).slice(0, 5);
    return `<article class="tile wN" data-to="revise">${pad()}<a href="#/revise" aria-label="Revise today"></a><div class="wrv"><div class="chd"><h2>Revise</h2><span>${left.length ? (R.behind().some((b) => b.missed) ? 'Catching up, ' : '') + mins(sum(left)) : l.length ? 'Done for today' : 'Nothing set'}</span></div>
      <ul>${show.map((p) => `<li class="${p.sid}${R.done(p) ? ' did' : ''}">${V.pip(p.sid)}<b>${esc(V.tname(p.id))}</b>${tick(p)}</li>`).join('')}</ul>${l.length > show.length ? `<span class="rvm">and ${l.length - show.length} more</span>` : ''}</div></article>`;
  };

  /* ---------- the page ---------- */
  const row = (p, main) => {
    const e = p.exam !== main && (A.state.exams || []).find((x) => x.id === p.exam), id = esc(p.id), on = R.done(p), part = R.learntByCards(p.sid) ? R.cards(p).length : 0;
    return `<li class="rvr${on ? ' did' : ''}">${tick(p)}<div><h3><a href="#/wheel?t=${encodeURIComponent(p.id)}">${esc(V.tname(p.id))}</a><span>${mins(p.m)}</span></h3><p>${e ? esc(`For your ${e.name}, ${V.date(e.date, { day: 'numeric', month: 'long' })}. `) : ''}${esc(p.why)}${p.rest && !A.parts.partly(p.id) ? ` About ${mins(p.rest)} more after today.` : ''}</p>${V.parts(p.id)}
      ${on ? '' : `<p class="acts">${part ? `<button class="go" data-act="rvCards" data-t="${id}">Play ${V.plural(part, 'card')}</button>` : ''}<a class="${part ? 'ghost' : 'go'}" href="#/wheel?t=${encodeURIComponent(p.id)}">Practise</a>${p.rest || A.parts.partly(p.id) ? `<button class="ghost" data-act="rvAll" data-t="${id}">All of it is done</button>` : ''}<button class="ghost" data-act="rvSkip" data-t="${id}">Not today</button></p>`}</div></li>`;
  };
  // missed days are being behind. New cards are more to do, in the same bigger days, but nobody is behind because of them
  const more = (b) => {
    const t = (m) => mins(Math.max(5, Math.round(m / 5) * 5)), name = esc(b.e.name), extra = b.added >= 5;
    if (b.missed) return `You’re about ${t(b.missed)} behind for your ${name}${extra ? `, and new cards add about ${t(b.added)} more` : ''}. Your days have extra in them until you’re level.`;
    return extra ? `You’re not behind. New cards add about ${t(b.added)} of work for your ${name}, so your days have extra in them to fit it in.` : `Your days have a bit extra in them to stay on track for your ${name}.`;
  };
  const late = (b) => `<p class="rvl">${more(b)}${R.fits() ? '' : ' Not all of it fits before the exams, so the topics worth most come first.'}</p>`;
  const column = (s, list, behind) => {
    const l = list.filter((p) => p.sid === s.id), then = R.after(s.id, 4), go = R.left(s.id), blank = R.blank(s.id), got = !go && R.covered(s.id);
    const f = R.focus(), wait = f && !l.length && !f.close.includes(s.id) && (A.state.exams || []).find((e) => e.id === f.exam);
    const test = (A.state.exams || []).some((e) => e.subjectId === s.id && e.date === R.today());
    return `<section class="panel rvs ${s.id}" style="--c:${s.color}"><div class="phead"><h2>${V.pip(s.id)}${esc(s.name)}</h2>${l.length > 1 ? `<span class="soft">${mins(sum(l))}</span>` : ''}</div>
      ${go ? `<p class="soft">${esc(go.e.name)} in ${V.plural(R.gap(R.today(), go.e.date), 'day')}, ${V.plural(go.n, 'topic')} still to revise.</p>` : got ? `<p class="soft">Every topic on your ${esc(got.name)} is revised, so this goes back over the ones that need it most.</p>` : ''}${behind ? late(behind) : ''}
      ${l.length ? `<ul>${l.map((p) => row(p, go && go.e.id)).join('')}</ul>` : `<p class="soft">${test ? 'Your test is today, so nothing new.' : wait ? `Nothing today, because your ${esc(wait.name)} comes first. This carries on after it.` : go || got ? 'Nothing left on today’s list.' : 'Every topic is revised. The cards in Today keep them there.'}</p>`}
      ${blank ? `<p class="rvb"><a href="#/countdown?id=${encodeURIComponent(blank.id)}">Pick the topics on your ${esc(blank.name)}</a>${V.date(blank.date, { weekday: 'short', day: 'numeric', month: 'short' })}, so they come first here.</p>` : ''}
      ${then.length ? `<div class="rvn"><h3>Next</h3><p>${then.map((t) => `<a href="#/wheel?t=${encodeURIComponent(t.id)}">${esc(V.tname(t.id))}</a>`).join('')}</p><button class="ghost" data-act="rvMore" data-s="${s.id}">Add one to today</button></div>` : ''}</section>`;
  };
  // why one subject has most of the day
  const taken = () => {
    const f = R.focus(), e = f && (A.state.exams || []).find((x) => x.id === f.exam); if (!e) return '';
    const what = esc((/^(Paper|Component)/.test(e.name) ? (A.subject(e.subjectId) || {}).name + ' ' : '') + e.name), d = R.gap(R.today(), e.date), two = f.whole.length > 1;
    return `<p class="rvf">${two ? 'You have two exams tomorrow with weak topics, so today is all for them.' : f.whole.length ? `Your ${what} is tomorrow and parts of it are still weak, so ${Object.keys(f.share).length > 1 ? 'that comes first today' : 'today is all for that'}.` : `Your ${what} is in ${V.plural(d, 'day')} and parts of it are still weak, so ${f.close.length > 1 ? 'your next exams have' : 'it has'} more of today.`} Anything put off is caught up afterwards.</p>`;
  };
  A.routes.revise = {
    render() {
      const l = R.list(), B = R.behind(), did = l.filter(R.done).length, left = sum(l.filter((p) => !R.done(p)));
      return `<div class="dhead"><h1>Revise <i>today.</i></h1><dl><div><dt>Left</dt><dd>${left ? mins(left) : 'Done'}</dd></div><div><dt>Topics</dt><dd>${did} of ${l.length}</dd></div></dl><button class="ghost rvday" data-act="rvDay">${R.dayOff() ? 'I have school today' : 'Day off today'}</button></div>${taken()}<div class="rvg">${V.subjects().map((s) => column(s, l, B.find((b) => b.sid === s.id))).join('')}</div>`;
    }
  };

  const again = () => { A.save(); A.render(); };
  const said = (id, t) => { const d = R.backIn(id); return d ? `${t}. It’s big, so it comes back in about ${V.plural(d, 'day')}` : t; };
  A.acts.rvTick = (el) => {
    const id = el.dataset.t, was = (R.list().find((p) => p.id === id) || {}).again, r = R.tick(id), n = V.tname(id), c = A.fc.topicCards(id).length; again();
    if (r === 'on') A.toast(said(id, n + (c && !was ? ' is revised. Its cards join Today' : was ? ' is done again' : ' is revised'))); else if (r === 'part') A.toast(A.parts.unsaid(id) ? 'Done for today. Open Revise and tap the parts you’ve done, so their cards join Today' : 'Done for today. The rest of ' + n + ' comes next time');
  };
  A.acts.rvParts = (el) => { const id = el.dataset.t, at = scrollY; openParts.add(id); A.render(); scrollTo(0, at); const b = V.$$('[data-act=rvPart]').find((z) => z.dataset.t === id); if (b) b.focus({ preventScroll: true }); };
  A.acts.rvPart = (el) => {
    const id = el.dataset.t, x = el.dataset.p, r = R.part(id, x), at = scrollY, on = r === 'on' || A.parts.done(id).includes(x); again(); scrollTo(0, at);
    const b = V.$$('[data-act=rvPart]').find((z) => z.dataset.t === id && z.dataset.p === x); if (b) b.focus({ preventScroll: true });
    A.toast(r === 'on' ? said(id, 'That’s all of ' + V.tname(id)) : on ? x + ' is done. Cards and qualis can use it now' : x + ' is out. Cards and qualis leave it alone');
  };
  A.acts.rvAll = (el) => { const id = el.dataset.t; R.finish(id); again(); A.toast(said(id, V.tname(id) + ' is revised. Its cards join Today')); };
  A.acts.rvSkip = (el) => { R.notToday(el.dataset.t); again(); };
  A.acts.rvDay = () => { const off = !R.dayOff(); R.setDay(off); again(); A.toast(off ? 'Day off: today has more on it' : 'School day: today has less on it'); };
  A.acts.rvMore = (el) => { R.more(el.dataset.s); again(); };
  A.acts.rvCards = (el) => { const p = R.list().find((x) => x.id === el.dataset.t); if (p) A.fc.start('', false, { ids: R.cards(p), label: V.tname(p.id), empty: 'Those cards are done for today' }); };
})();

/* The season: one lap of the circuit is the school year, or the same year as a calendar. */
(function () {
  const A = window.A, V = A.v4, C = window.Circuit, esc = A.esc, B = C.VIEW, $ = V.$, $$ = V.$$;
  const FROM = '2026-11-30', DAYS = 189; // to 7 June 2027
  const dayNo = (key) => A.daysBetweenKeys(FROM, key), keyOf = (n) => A.dayKey(A.fromKey(FROM) + n * A.DAY);
  V.lapAt = (key) => Math.round(A.clamp(dayNo(key) / DAYS, 0, 0.9985) * 900);
  V.lapPath = (a, b) => { let s = ''; for (let i = a; i <= Math.max(b, a + 1); i++) { const p = C.at(i); s += (s ? 'L' : 'M') + (p[0] - B.x).toFixed(1) + ' ' + (p[1] - B.y).toFixed(1); } return s; };
  const dm = (key) => V.date(key, { day: 'numeric', month: 'short' });

  let look = 'track', sel = null, day = null, mon = null;
  try { look = localStorage.getItem('arete.season') || look; } catch (e) { /* blocked */ }
  const today = () => V.today();
  const races = () => (A.state.exams || []).filter((e) => e.date && e.date >= FROM && dayNo(e.date) <= DAYS + 40).sort((a, b) => (a.date < b.date ? -1 : 1));
  const past = (e) => !!e.result || e.date < today();
  const sprintOf = (id) => A.sprint.byId(id);
  const sprintName = (s) => A.sprint.title(s).replace(/ of \d+\. /, ', ').replace(/^Sprint\. /, 'Sprint, ');
  const onDay = (key) => races().filter((e) => e.date === key).map((e) => ({ k: 'e:' + e.id, n: e.name, c: A.color(e.subjectId), big: !past(e), s: e.result ? `${e.result.got} out of ${e.result.outOf}${e.result.grade ? ', grade ' + e.result.grade : ''}` : past(e) ? 'No result yet' : (e.topicIds || []).length ? `${Math.round(A.examReadiness(e) * 100)}% ready` : V.date(e.date) }))
    .concat(A.sprint.all().filter((s) => s.day === key).map((s) => ({ k: 's:' + s.id, n: sprintName(s), c: A.color(s.subjectId), s: s.status === 'done' ? `Finished P${s.pos}` : s.status === 'dns' ? 'Missed' : `${s.marks} marks` })));

  /* ---------- the panel on the left ---------- */
  const meters = (e) => { const tgt = e.target || (A.subject(e.subjectId) || {}).target || 'A'; return (e.topicIds || []).map((id) => [V.tname(id), Math.round(A.readiness(id, tgt) * 100)]).sort((a, b) => a[1] - b[1]).slice(0, 5).map(([n, v]) => `<div class="meter" style="--c:${A.color(e.subjectId)}"><span>${esc(n)}</span><span>${v}%</span><i><b style="width:${v}%"></b></i></div>`).join(''); };
  const ago = (key) => { const n = V.daysTo(key); return n === 0 ? 'Today' : n > 0 ? 'In ' + V.plural(n, 'day') : V.plural(-n, 'day') + ' ago'; };
  const back = '<button class="ghost" data-act="v4pick" data-k="">Back to today</button>';
  const side = () => {
    const [kind, id] = sel ? [sel[0], sel.slice(2)] : [''];
    if (kind === '@') {
      const l = onDay(id), d = V.dayOf(id);
      return `<p class="mono">${ago(id)}</p><h2 class="big">${V.date(id)}</h2>${d.g ? `<p class="dayg">${V.rk(d.g)}${d.p} out of 100</p>` : ''}<div class="tasks">${l.map((x) => `<button data-act="v4pick" data-k="${esc(x.k)}"><b style="color:${x.c}">${esc(x.n)}</b><small>${esc(x.s)}</small></button>`).join('') || `<p class="soft">${id < today() ? 'Nothing logged.' : 'Nothing booked.'}</p>`}</div><div class="grow"></div><p class="acts">${back}</p>`;
    }
    const s = kind === 's' && sprintOf(id), e = kind === 'e' && (A.state.exams || []).find((x) => x.id === id);
    if (s) {
      const open = A.sprint.isOpen(s), ex = (A.state.exams || []).find((x) => x.id === s.examId);
      return `<p class="mono" style="color:${A.color(s.subjectId)}">${esc((A.subject(s.subjectId) || {}).name || '')}</p><h2 class="big">${esc(sprintName(s))}</h2><p class="soft">${V.date(s.day)}, ${s.marks} marks.</p><p class="say">${s.status === 'done' ? `You finished P${s.pos}${s.pts ? ` and took ${V.plural(s.pts, 'point')}` : ''}.` : s.status === 'dns' ? 'You did not sit this one.' : ex && (ex.topicIds || []).length ? esc(A.topicsLabel(s.subjectId, ex.topicIds)) + '. Sit it on the day or the day after.' : 'Pick the test topics first.'}</p><div class="grow"></div><p class="acts">${open ? `<button class="go" data-act="spSit" data-id="${s.id}">Sit the sprint</button>` : ex && s.status === 'booked' && !(ex.topicIds || []).length ? `<a class="go" href="#/countdown?id=${ex.id}">Pick topics</a>` : ''}${back}</p>`;
    }
    if (e && past(e)) {
      const r = e.result;
      return `<p class="mono">${V.date(e.date)}</p><h2 class="big">${esc(e.name)}</h2>${r ? `<p class="score">${r.got}<small> / ${r.outOf}</small> ${r.grade ? V.rk(r.grade, true) : ''}</p>` : '<p class="soft">No result yet.</p>'}${r && (r.parts || []).length ? `<div>${r.parts.map((x) => `<div class="meter" style="--c:${A.color(e.subjectId)}"><span>${esc(x.n)}</span><span>${x.got} / ${x.of}</span><i><b style="width:${100 * x.got / x.of}%"></b></i></div>`).join('')}</div>` : ''}${r && r.note ? `<p class="soft">${esc(r.note)}</p>` : ''}<div class="grow"></div><p class="acts">${r ? '' : `<a class="go" href="#/calendar">Add the result</a>`}${back}</p>`;
    }
    if (e) {
      const has = (e.topicIds || []).length, sp = A.sprint.all().filter((x) => x.examId === e.id && x.status === 'booked').map((x) => dm(x.day));
      return `<p class="mono">${V.date(e.date)}, ${ago(e.date).toLowerCase()}</p><h2 class="big">${esc(e.name)}${has ? `. ${Math.round(A.examReadiness(e) * 100)}% ready` : ''}</h2><div class="grow">${has ? meters(e) : '<p class="soft say">Its topics are not picked yet.</p>'}</div>${sp.length ? `<p class="soft">${sp.length > 1 ? 'Sprints on ' + sp.slice(0, -1).join(', ') + ' and ' + sp[sp.length - 1] : 'Sprint on ' + sp[0]}.</p>` : ''}<p class="acts">${has ? `<a class="go" href="#/test?exam=${e.id}">Practise it</a>` : `<a class="go" href="#/countdown?id=${e.id}">Pick topics</a>`}${back}</p>`;
    }
    const n = V.nextExam(), d = n ? V.daysTo(n.date) : 0;
    return `<h2 class="huge">${n ? (d ? `${V.plural(d, 'day')} to the <i>${esc(n.name)}.</i>` : `${esc(n.name)} <i>today.</i>`) : 'The <i>season.</i>'}</h2><div class="tasks">${V.legs().map((x) => `<button data-act="v4leg" data-k="${x.k}"${x.score != null ? ' class="done"' : ''}><b>${esc(x.long)}</b>${x.score != null ? `<em>${V.rk(V.letter(x.score))}</em>` : `<em>${x.min} min</em>`}</button>`).join('')}</div>
      <div class="rates">${V.subjects().map((s) => { const r = A.subjectRating(s), w = A.valueAgo(s.id, 7), up = r != null && w != null ? Math.round(r - w) : 0; return `<div style="--c:${s.color}"><span>${esc(s.name)}</span><b>${r == null ? '–' : A.fmt(r)}</b>${r == null ? 'No rating yet' : up ? `${up > 0 ? 'Up' : 'Down'} ${Math.abs(up)} this week` : 'Level this week'}</div>`; }).join('')}</div>`;
  };

  /* ---------- the calendar ---------- */
  const month = () => {
    const t = new Date(A.fromKey(today())), base = new Date(2026, 11, 1), now = (t.getFullYear() - 2026) * 12 + t.getMonth() - 11;
    if (mon === null) mon = A.clamp(now, 0, 6);
    const first = new Date(2026, 11 + mon, 1, 12), lead = (first.getDay() + 6) % 7, len = new Date(2026, 12 + mon, 0).getDate(), rows = Math.ceil((lead + len) / 7);
    return `<div class="phead"><h2>${first.toLocaleDateString('en-GB', { month: 'long', year: 'numeric' })}</h2><div class="acts"><a class="ghost" href="#/calendar">Edit dates</a><button class="ghost arr" data-act="v4mon" data-d="-1" aria-label="Month before"${mon ? '' : ' disabled'}>‹</button><button class="ghost arr" data-act="v4mon" data-d="1" aria-label="Month after"${mon < 6 ? '' : ' disabled'}>›</button></div></div><div class="mgrid" style="grid-template-rows:auto repeat(${rows},minmax(74px,1fr))">${['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'].map((d) => `<span class="mh">${d}</span>`).join('')}${Array.from({ length: rows * 7 }, (_, i) => {
      if (i < lead || i >= lead + len) return '<div class="mc out"></div>';
      const key = A.dayKey(new Date(first.getFullYear(), first.getMonth(), i - lead + 1, 12).getTime()), g = key <= today() ? V.dayOf(key).g : '';
      return `<div class="mc${key === today() ? ' now' : ''}${key < today() ? ' gone' : ''}${sel === '@:' + key ? ' sel' : ''}"><button class="mday" data-act="v4pick" data-k="@:${key}" aria-label="${V.date(key)}">${i - lead + 1}</button>${g ? `<span class="mg">${V.rk(g)}</span>` : ''}${onDay(key).map((x) => `<button class="mev${x.big ? ' big' : ''}" style="--c:${x.c}" data-act="v4pick" data-k="${esc(x.k)}">${esc(x.n)}</button>`).join('')}</div>`;
    }).join('')}</div>`;
  };

  /* ---------- the circuit ---------- */
  const at = () => day || today();
  const place = () => {
    const box = $('#mapbox'), air = $('#air'); if (!box || !box.clientWidth) return;
    const W = box.clientWidth, H = box.clientHeight, aw = air.offsetWidth, ah = air.offsetHeight, e = sel && sel[0] === 'e' && races().find((x) => x.id === sel.slice(2)), z = e ? (W < 700 ? 1.9 : 2.1) : 1, ox = (W - aw) / 2, oy = (H - ah) / 2; let tx = 0, ty = 0;
    const world = (i) => { const p = C.at(i); return [(p[0] - B.x) / B.w, (p[1] - B.y) / B.h]; };
    if (e) { const [x, y] = world(V.lapAt(e.date)); tx = A.clamp(W * 0.5 - ox - x * aw * z, W - ox - aw * z, -ox); ty = A.clamp(H * 0.5 - oy - y * ah * z, H - oy - ah * z, -oy); }
    air.style.transform = `translate(${tx}px,${ty}px) scale(${z})`;
    const taken = [], put = (el, key) => { const [x, y] = world(V.lapAt(key)), X = ox + tx + x * aw * z, Y = oy + ty + y * ah * z; el.style.transform = `translate(${X - 22}px,${Y - 22}px)`; el.style.opacity = X < 8 || Y < 8 || X > W - 8 || Y > H - 8 ? 0 : 1; return [X, Y]; };
    // each label takes the first side where it does not cover another one
    const label = (el, X, Y) => {
      const s = $('span', el), w = s.offsetWidth, h = s.offsetHeight, side4 = { t: [X - w / 2, Y - 14 - h], r: [X + 14, Y - h / 2], b: [X - w / 2, Y + 12], l: [X - 14 - w, Y - h / 2] };
      const pick = Object.keys(side4).find((k) => { const [a, b] = side4[k]; return a > 4 && b > 4 && a + w < W - 4 && b + h < H - 4 && !taken.some((q) => a < q[0] + q[2] + 6 && a + w + 6 > q[0] && b < q[1] + q[3] + 4 && b + h + 4 > q[1]); });
      el.dataset.at = pick || 't'; el.classList.toggle('quiet', !pick); if (pick) taken.push([...side4[pick], w, h]);
    };
    const you = $('#youpin'), me = put(you, at()); label(you, ...me);
    $$('#pins [data-date]').forEach((b) => { const p = put(b, b.dataset.date); if (!b.classList.contains('past')) label(b, ...p); });
    const i = V.lapAt(at()); $('#lapline').innerHTML = `<path d="${V.lapPath(0, i)}" stroke="#f7d6cf" stroke-width="2.1" opacity=".95"/>`;
  };
  // draws the parts that change, so the map glides instead of being replaced
  const draw = () => {
    const k = at(), off = k !== today(), track = look === 'track';
    $('#side').innerHTML = side();
    $$('#pins [data-date]').forEach((b) => b.setAttribute('aria-pressed', b.dataset.k === sel));
    $('#scrub').value = dayNo(k); $('#youtag').textContent = off ? dm(k) : 'Today'; $('#driveto').textContent = V.date(k, { weekday: 'short', day: 'numeric', month: 'long' }) + ', ' + ago(k).toLowerCase();
    $('#mapcap').innerHTML = sel || off ? '<button class="ghost" data-act="v4pick" data-k="">Whole season</button>' : '';
    $('#mapbox').hidden = $('#weeks').hidden = !track; $('#month').hidden = track;
    $$('#look button').forEach((b) => b.setAttribute('aria-pressed', b.dataset.look === look));
    if (track) place(); else $('#month').innerHTML = month();
  };
  A.acts.v4pick = (el) => { const k = el.dataset.k; sel = !k || (k === sel && el.closest('#pins')) ? null : k; day = sel && sel[0] === '@' ? sel.slice(2) : null; draw(); if (innerWidth < 1000 && sel) $('#side').scrollIntoView({ block: 'nearest', behavior: V.calm ? 'auto' : 'smooth' }); };
  A.acts.v4mon = (el) => { mon = A.clamp(mon + +el.dataset.d, 0, 6); $('#month').innerHTML = month(); };
  A.acts.v4look = (el) => { look = el.dataset.look; try { localStorage.setItem('arete.season', look); } catch (e) { /* blocked */ } sel = null; day = null; if (document.startViewTransition && !V.calm) document.startViewTransition(draw); else draw(); };

  A.routes.season = {
    render() {
      return `<section class="map bg" id="mapbox" aria-label="The season as a lap"><div class="air" id="air"><img src="${V.img('circuit')}" alt="A race circuit seen from above. One lap is the school year."><svg id="lapline" viewBox="0 0 ${B.w} ${B.h}" aria-hidden="true"></svg></div><div id="pins">${races().map((e) => `<button class="pin${past(e) ? ' past' : ''}" data-act="v4pick" data-k="e:${esc(e.id)}" data-date="${e.date}" data-at="t" style="--c:${A.color(e.subjectId)}" aria-label="${esc(e.name)}, ${V.date(e.date)}"><span>${esc(e.name)}<small>${dm(e.date)}</small></span></button>`).join('')}<div class="pin you" data-at="t" id="youpin"><span id="youtag">Today</span></div></div><div class="mapcap" id="mapcap"></div></section>
        <section class="month" id="month" aria-label="Calendar" hidden></section>
        <div class="over"><div class="seg" id="look" role="group" aria-label="Season view"><button data-act="v4look" data-look="track">Track</button><button data-act="v4look" data-look="calendar">Calendar</button></div><section class="today" id="side" aria-live="polite"></section><div class="drive" id="weeks"><span id="driveto"></span><input id="scrub" type="range" min="0" max="${DAYS}" aria-label="Drive through the season"></div></div>`;
    },
    mount(q) {
      const e = q.on && races().find((x) => x.date === q.on); sel = e ? 'e:' + e.id : null; day = null; mon = null;
      draw(); $('#scrub').oninput = (ev) => { sel = null; day = keyOf(+ev.target.value); draw(); };
    }
  };
  addEventListener('resize', () => { if (V.key() === 'season') place(); });
})();

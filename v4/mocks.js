/* Mocks: three leather books. Open one, and its pages list the exam's topics in order of importance. Pick how hard and
   how many marks, and the paper opens. The papers themselves are the app's own (A.startPaper, test.js A.acts.tMock2). */
(function () {
  const A = window.A, V = A.v4, esc = A.esc, $ = V.$, $$ = V.$$;
  A.routes['test/list'] = Object.assign({}, A.routes.test); // every topic with its lessons, cards and last drills

  const INK = { cs: '#d13445', maths: '#3a6be0', econ: '#cf9a26' }, BOOKS = Object.keys(INK);
  const touch = matchMedia('(hover:none)').matches, narrow = () => innerWidth < 900;
  let open = '', leaf = 0, picked = '', examId = '', moving = false, lit = '';
  const books = () => BOOKS.filter((k) => A.subject(k));
  const exam = (sid) => V.examsOf(sid).find((e) => e.id === examId) || V.examFor(sid);

  /* ---------- the topics of one book, most important first ---------- */
  let memo = {};
  const list = (sid) => {
    const e = exam(sid), sig = [sid, e.id, A.state.questions.length, A.state.matches.length].join();
    if (memo.sig === sig) return memo.l;
    const have = new Set(A.paperPool({ subjectId: sid }).map((q) => q.topicId)), ord = e.order || [], pri = e.priorityIds || [], tgt = e.target || A.subject(sid).target || 'A';
    const at = (id) => { const i = ord.indexOf(id); return i < 0 ? 1e9 : i; };
    const l = (e.topicIds || []).filter((id) => A.topic(id)).map((id) => ({ id, sub: '', n: V.tname(id), pri: pri.includes(id), w: V.worth((e.stats || {})[id]), has: have.has(id), ready: A.readiness(id, tgt) }))
      .sort((a, b) => b.pri - a.pri || (ord.length ? at(a.id) - at(b.id) : a.ready - b.ready));
    // the drill on areas under parametric curves sits with the topic it belongs to
    const area = A.parametricArea, i = l.findIndex((x) => x.id === area.topic);
    if (i >= 0 && A.paperPool({ subjectId: sid, topicIds: [area.topic], sub: area.sub }).length) l.splice(i + 1, 0, Object.assign({}, l[i], { sub: area.sub, n: area.title, w: 0, has: true }));
    memo = { sig, l }; return l;
  };
  const key = (x) => x.id + '|' + x.sub;

  /* ---------- the shelf ---------- */
  const front = (k) => `<span class="fr4"><img class="art" src="${V.img('cover-' + k)}" alt=""><img class="glow4" src="${V.img('glow-' + k)}" alt=""><span class="sheen"></span></span>`;
  const shelf = () => `<div class="bk3 bg"><div class="stage4">${books().map((k) => {
    const e = V.examFor(k), n = e && V.daysTo(e.date), when = e ? (n ? V.plural(n, 'day') : 'Today') : 'No mock yet';
    return `<button class="b4" data-act="v4book" data-mk="${k}" style="--k:${INK[k]}" aria-label="Open ${esc(A.subject(k).name)}, ${when}"><span class="vol">${front(k)}</span><span class="cap4">${when}<small>${e ? Math.round(A.examReadiness(e) * 100) + '% ready' : ''}</small></span></button>`;
  }).join('')}</div></div>`;

  // point at a book: it leans towards you and light wakes up in its gold. The room stays black
  const light = (k) => {
    if (k === lit || !$('.bk3')) return; lit = k;
    $$('.b4').forEach((b) => { const on = b.dataset.mk === k; b.classList.toggle('on', on); if (!on) { const v = $('.vol', b); v.style.setProperty('--tx', '0deg'); v.style.setProperty('--ty', '0deg'); } });
    $('.bk3').classList.toggle('some', !!k);
  };
  const lean = (b, e) => { const r = b.getBoundingClientRect(), u = (e.clientX - r.left) / r.width - 0.5, v = (e.clientY - r.top) / r.height - 0.5, w = $('.vol', b); w.style.setProperty('--ty', u * 30 + 'deg'); w.style.setProperty('--tx', -v * 20 + 'deg'); w.style.setProperty('--gx', (u + 0.5) * 100 + '%'); w.style.setProperty('--gy', (v + 0.5) * 100 + '%'); };
  // a touch screen has no pointer to hover, so the books light up in turn
  const tour = () => {
    if (!touch || V.calm) return;
    let i = -1; const next = () => { if (!open && !moving && $('.bk3')) light(books()[i = (i + 1) % books().length]); };
    A.ui.intervals.push(setInterval(next, 3600)); setTimeout(next, 700);
  };

  /* ---------- the open book ---------- */
  const tome = (k) => `<div class="bg tablet" style="--k:${INK[k]}"></div><div class="tome ${k}" style="--bk:url(${new URL(V.img('open-' + k), location.href.split('#')[0]).href})"><section class="pg pgl">${head(k)}</section><section class="pg pgr"></section></div>`;
  const head = (k) => {
    const e = exam(k), marks = e.marks || 100, mins = Math.ceil(marks * (A.PAPER_PACE[k] || 1.2) * (1 + (Number((A.state.prefs || {}).extra) || 0) / 100)), rest = V.examsOf(k).filter((x) => x !== e);
    return `<div class="pgh"><h1>${esc(A.subject(k).name)}<button class="lock-dot" data-act="entryGoals" aria-label="View entry requirements">.</button></h1><p>${esc(e.name)}, ${V.date(e.date, { day: 'numeric', month: 'long' })}. ${marks} marks, ${mins >= 60 ? `${Math.floor(mins / 60)} h${mins % 60 ? ' ' + mins % 60 + ' min' : ''}` : mins + ' min'}.</p><div class="hrow">${V.gseg()}<button class="go" data-act="v4mock" data-e="${esc(e.id)}">Sit the whole mock</button></div><p class="tl4">${rest.map((x) => `<a href="#/test?exam=${encodeURIComponent(x.id)}">${esc(x.name)}</a>`).join('')}<a href="#/test/list?exam=${encodeURIComponent(e.id)}">Lessons and decks</a><a href="#/unseen">Unseen papers</a></p></div>`;
  };
  // the topics, dealt out over as many pages as they need
  let headH = 230; // how tall the first page's heading is, remembered while another page is open
  const deal = (k) => {
    const L = list(k); if (narrow()) return [L];
    const H = $('.tome').clientHeight, row = 40, inner = H * 0.87 - 20, hd = headH = $('.pgl .pgh') ? $('.pgl .pgh').offsetHeight : headH, out = [], cap = Math.floor(inner / row) - 2; let i = 0;
    if (L.length <= cap) return [[], L];
    while (i < L.length) { const n = Math.max(4, Math.floor((out.length ? inner : inner - hd - 16) / row) - 2); out.push(L.slice(i, i + n)); i += n; }
    return out;
  };
  const rows = (k, l) => {
    const L = list(k), any = L.some((x) => x.pri), stats = L.some((x) => x.w);
    return `<ol>${l.map((x) => {
      const i = L.indexOf(x), g = A.topicGrade(x.id), sec = !any ? (i ? '' : 'Topics') : i === 0 && x.pri ? 'Priority' : !x.pri && (i === 0 || L[i - 1].pri) ? 'Also on the paper' : '';
      return `${sec ? `<li class="sec">${sec}${i === 0 && stats ? '<b>Marks a paper</b>' : ''}</li>` : ''}<li class="ct${key(x) === picked ? ' on' : ''}${x.has ? '' : ' none'}" data-n="${esc(key(x))}"><button class="nm" data-act="v4row"${x.has ? '' : ' disabled'}>${V.rk(g ? g.g : '')}<span>${esc(x.n)}</span></button><i></i><em>${x.has ? (x.w ? Math.round(x.w * 10) / 10 : '') : 'No questions yet'}</em>${x.has ? `<div class="mk">${V.marksFor(k).map((m) => `<button data-act="v4sit" data-m="${m}"${V.mkHas(k, x.id, m) ? '' : ' disabled'} aria-label="${m === 'mcq' ? 'Multiple choice' : m + ' marks'} on ${esc(x.n)}">${V.mkLabel(m)}</button>`).join('')}<small>${k === 'econ' ? '' : 'marks'}</small></div>` : ''}</li>`;
    }).join('')}</ol>`;
  };
  const fill = () => {
    const P = deal(open), one = P.length === 1; leaf = Math.max(0, Math.min(leaf, Math.ceil(P.length / 2) - 1));
    const a = P[leaf * 2] || [], b = P[leaf * 2 + 1] || [];
    $('.pgl').innerHTML = (leaf ? '' : head(open)) + (a.length ? rows(open, a) : `<img class="orn" src="${V.img('mark-' + open)}" alt="">`) + (leaf ? '<button class="turn l" data-act="v4turn" data-d="-1" aria-label="Back a page"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m14.5 6-6 6 6 6"/></svg></button>' : '');
    $('.pgr').innerHTML = one ? '' : rows(open, b) + ((leaf + 1) * 2 < P.length ? '<button class="turn r" data-act="v4turn" data-d="1" aria-label="Turn the page"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m9.5 6 6 6-6 6"/></svg></button>' : '');
  };
  // the page lifts, turns over the spine and lands
  const flip = (d) => {
    const T = $('.tome'), old = [$('.pgl').innerHTML, $('.pgr').innerHTML]; leaf += d; fill(); if (V.calm) return;
    const now = [$('.pgl').innerHTML, $('.pgr').innerHTML], f = document.createElement('div'); f.className = 'lf ' + (d > 0 ? 'fwd' : 'rev'); f.inert = true;
    f.innerHTML = `<div class="fa"><section class="pg ${d > 0 ? 'pgr' : 'pgl'}">${d > 0 ? old[1] : old[0]}</section></div><div class="fb"><section class="pg ${d > 0 ? 'pgl' : 'pgr'}">${d > 0 ? now[0] : now[1]}</section></div>`;
    const keep = $(d > 0 ? '.pgl' : '.pgr', T); keep.innerHTML = d > 0 ? old[0] : old[1]; T.append(f);
    f.animate([{ transform: 'rotateY(0)' }, { transform: `rotateY(${d > 0 ? -180 : 180}deg)` }], { duration: 760, easing: 'cubic-bezier(.45,.05,.25,1)', fill: 'forwards' }).onfinish = () => { keep.innerHTML = d > 0 ? now[0] : now[1]; f.remove(); };
  };

  /* ---------- the book leaves the shelf, comes to you, and its cover swings open. Going back runs it the other way ---------- */
  const room = () => $('#v-mocks');
  const draw = () => {
    const b = $('.mast .back'); document.body.classList.toggle('inbook', !!open);
    if (b) { b.lastChild.textContent = open ? 'Mocks' : 'Home'; b.setAttribute('href', open ? '#/test' : '#/'); }
    if (open) { if (!list(open).some((x) => key(x) === picked)) picked = key(list(open).find((x) => x.has) || list(open)[0]); room().innerHTML = tome(open); fill(); } else { lit = ''; room().innerHTML = shelf(); }
  };
  // a flat picture mapped onto any four corners
  const quad = (w, h, q) => {
    const [[x0, y0], [x1, y1], [x2, y2], [x3, y3]] = q, a = x1 - x2, b = x3 - x2, c = x0 - x1 + x2 - x3, d = y1 - y2, e = y3 - y2, f = y0 - y1 + y2 - y3, D = a * e - b * d, g = (c * e - b * f) / D, k = (a * f - c * d) / D;
    return `matrix3d(${[(x1 - x0 + g * x1) / w, (y1 - y0 + g * y1) / w, 0, g / w, (x3 - x0 + k * x3) / h, (y3 - y0 + k * y3) / h, 0, k / h, 0, 0, 1, 0, x0, y0, 0, 1].map((n) => +n.toFixed(9)).join(',')})`;
  };
  const ease = (u) => (u < 0.5 ? 4 * u * u * u : 1 - (2 - 2 * u) ** 3 / 2), clamp = (u) => Math.max(0, Math.min(1, u));
  const go = (k, out) => { open = out ? '' : k; if (!out) { leaf = 0; picked = ''; } draw(); };
  const lift = (k, out) => {
    if (moving) return;
    if (V.calm || narrow()) { go(k, out); return; }
    moving = true;
    const im = new Image(), O = document.createElement('div'); im.src = V.img('open-' + k); O.className = 'opening';
    im.decode().catch(() => {}).then(() => {
      if (!room()) { moving = false; return; }
      let scene, S, FR, size, T;
      const box = () => { const r = $('.tome').getBoundingClientRect(); T = [r.left, r.top, r.width, r.height]; };
      const grab = () => {
        const f = $(`.b4[data-mk="${k}"] .fr4`); size = [f.offsetWidth, f.offsetHeight];
        S = [[0, 0], [100, 0], [100, 100], [0, 100]].map(([x, y]) => { const i = document.createElement('i'); i.style.cssText = `position:absolute;width:0;height:0;left:${x}%;top:${y}%`; f.append(i); const r = i.getBoundingClientRect(); i.remove(); return [r.left, r.top]; });
        scene = $('.bk3').cloneNode(true); $(`[data-mk="${k}"] .vol`, scene).style.visibility = 'hidden';
        FR = f.cloneNode(true); FR.style.cssText = `width:${size[0]}px;height:${size[1]}px`;
      };
      if (out) { box(); go(k, true); grab(); } else { grab(); go(k, false); box(); }
      const tm = $('.tome'), [X, Y, W, H] = T, mid = X + W / 2, hw = W / 2, [fw, fh] = size; if (tm) tm.style.visibility = 'hidden';
      O.innerHTML = '<div class="o1"></div><div class="o2"></div><div class="o3"></div>'; O.prepend(scene);
      if (out) { const t = document.createElement('div'); t.className = 'tablet'; t.style.setProperty('--k', INK[k]); O.prepend(t); }
      document.body.append(O);
      const [base, cover, back] = ['.o1', '.o2', '.o3'].map((x) => $(x, O));
      [base, back].forEach((x, i) => { x.style.cssText = `width:${hw}px;height:${H}px;background-image:url(${im.src});background-position:${i ? 0 : 100}% 0`; });
      cover.append(FR); cover.style.cssText = `width:${fw}px;height:${fh}px;--k:${INK[k]}`;
      // where the closed cover sits once it is in front of you: over the right-hand page
      const L = mid - W * 0.004, R = X + W * 0.995, t = Y + H * 0.024, b = Y + H * 0.976, C = [[L, t], [R, t], [R, b], [L, b]];
      const page = (q) => { const at = (u, v) => { const l = [q[0][0] + (q[3][0] - q[0][0]) * v, q[0][1] + (q[3][1] - q[0][1]) * v], r = [q[1][0] + (q[2][0] - q[1][0]) * v, q[1][1] + (q[2][1] - q[1][1]) * v]; return [l[0] + (r[0] - l[0]) * u, l[1] + (r[1] - l[1]) * u]; }, a = (mid - L) / (R - L), z = (mid + hw - L) / (R - L); return [at(a, -0.025), at(z, -0.025), at(z, 1.025), at(a, 1.025)]; };
      const frame = (p) => {
        // it keeps its own shape while closed, and widens to the page as it turns
        const a = ease(clamp(p / 0.52)), h = ease(clamp((p - 0.42) / 0.58)) * Math.PI, sh = L + (b - t) * fw / fh, x4 = sh + (R - sh) * Math.min(1, h / 1.5), q = S.map((s, i) => [s[0] + ((i === 1 || i === 2 ? x4 : C[i][0]) - s[0]) * a, s[1] + (C[i][1] - s[1]) * a]);
        scene.style.opacity = 1 - Math.min(1, p / 0.4); base.style.transform = quad(hw, H, page(q)); base.style.opacity = Math.min(1, p * 14);
        const wd = q[1][0] - q[0][0], f = 1 / (1 - Math.sin(h) * 0.3), cy = (q[0][1] + q[3][1]) / 2, x1 = q[0][0] + wd * Math.cos(h) * f, tilt = (i) => cy + (q[i][1] - cy) * f, over = h > Math.PI / 2;
        cover.style.visibility = over ? 'hidden' : ''; back.style.visibility = over ? '' : 'hidden';
        if (!over) { cover.style.transform = quad(fw, fh, h < 0.001 ? q : [q[0], [x1, tilt(1)], [x1, tilt(2)], q[3]]); cover.style.filter = `brightness(${1 - Math.sin(h) * 0.5})`; return; }
        const xl = q[0][0] + (x1 - q[0][0]) * hw / (R - L), top = tilt(1), bot = tilt(2), m = (bot - top) * 0.025, n = (q[3][1] - q[0][1]) * 0.025;
        back.style.transform = quad(hw, H, [[xl, top - m], [mid, q[0][1] - n], [mid, q[3][1] + n], [xl, bot + m]]); back.style.filter = `brightness(${0.55 - 0.45 * Math.cos(h)})`;
      };
      const t0 = performance.now(), dur = out ? 900 : 1250; frame(out ? 1 : 0);
      const tick = (now) => {
        const u = clamp((now - t0) / dur); frame(out ? 1 - u : u);
        if (u < 1 && room()) { requestAnimationFrame(tick); return; }
        if (tm) { tm.style.visibility = ''; $$('.pg', tm).forEach((x) => x.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 320 })); }
        O.remove(); moving = false;
      };
      requestAnimationFrame(tick);
    });
  };

  /* ---------- actions ---------- */
  A.acts.v4book = (el) => {
    const k = el.dataset.mk; examId = '';
    if (!exam(k)) { A.toast('No ' + A.subject(k).name + ' mock yet. Pick its topics on the Countdown page.'); return; }
    if (moving) return;
    lift(k); history.pushState(null, '', '#/test?exam=' + encodeURIComponent(exam(k).id)); // so the browser's own Back shuts the book
  };
  A.acts.v4row = (el) => { picked = el.closest('.ct').dataset.n; $$('.ct').forEach((c) => c.classList.toggle('on', c.dataset.n === picked)); };
  A.acts.v4sit = (el) => { const [id, sub] = el.closest('.ct').dataset.n.split('|'); V.drill(open, id, el.dataset.m === 'mcq' ? 'mcq' : +el.dataset.m, V.rank(), sub); };
  A.acts.v4mock = (el) => { V.rank(); if (!A.paperInProgress() || confirm('A paper is already running. Throw it away and start this one?')) A.acts.tMock2(el); };
  A.acts.v4turn = (el) => { if (!$('.lf')) flip(+el.dataset.d); };
  Swipe(() => open && !moving && V.key() === 'mocks' && $('.tome') && !$('.lf'), (d) => { if (!$(`.tome .turn.${d > 0 ? 'r' : 'l'}`) || narrow()) return false; flip(d); });
  document.addEventListener('click', (e) => {
    if (!open || V.key() !== 'mocks' || !e.target.closest('.mast .back')) return;
    e.preventDefault(); if (moving) return;
    lift(open, true); history.replaceState(null, '', '#/test');
  });
  let rz = 0; addEventListener('resize', () => { clearTimeout(rz); rz = setTimeout(() => { if (open && !moving && $('.tome')) fill(); }, 120); });

  A.routes.test = {
    render(q) {
      const e = (q.exam && A.focusExams().find((x) => x.id === q.exam)) || (q.subject && V.examFor(q.subject)), k = e && books().includes(e.subjectId) ? e.subjectId : '';
      if (k !== open || !k) { leaf = 0; picked = ''; }
      open = k; examId = k ? e.id : ''; moving = false;
      return '';
    },
    mount() {
      $$('.opening').forEach((o) => o.remove()); draw(); tour();
      V.listen(room(), {
        pointermove: (e) => { if (e.pointerType === 'touch' || moving || open) return; const b = e.target.closest('.b4'); light(b ? b.dataset.mk : ''); if (b && !V.calm) lean(b, e); },
        pointerleave: () => { if (!open && !moving && !touch) light(''); },
        focusin: (e) => { const b = e.target.closest('.b4'); if (b && b.matches(':focus-visible')) light(b.dataset.mk); }
      });
    }
  };
})();

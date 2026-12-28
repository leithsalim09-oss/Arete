/* Logging a real past paper (#/past): pick its front cover, put your marks in the margin in red pen, then see where Areté is too easy
   or too hard (past-papers.js works that out). The paper shows its shape and marks only, never a question or its topic, until you compare.
   Its own cover and page numbers are private files (docs/private-files.md); until they are here Areté's drawing stands in. */
(function () {
  const A = window.A, V = A.v4, P = A.past, esc = A.esc, $ = V.$, $$ = V.$$, L = 'abcdefgh';
  const sum = (a) => a.reduce((x, y) => x + (y || 0), 0), two = (n) => String(n).padStart(2, '0');
  const link = (id, at) => (at === 'end' ? '#/past/result?id=' : '#/past/mark?id=') + id + (at > 1 ? '&at=' + at : '');

  /* ---------- the paper's own front cover ----------
     A cover is an SVG with "@12" where a shape is one its subject's covers share: number 12 in past/<subject>.json */
  const shared = {}, urls = {};
  const own = (x) => {
    const s = A.signedFile && A.signedFile(`past/${x.id}.svg`), j = s && A.signedFile(`past/${x.sid}.json`); if (!j) return '';
    const u = urls[x.id]; if (u && u.s === s && u.j === j) return u.u;
    if (!shared[x.sid] || shared[x.sid].j !== j) shared[x.sid] = { j, l: JSON.parse(j) };
    return (urls[x.id] = { s, j, u: URL.createObjectURL(new Blob([s.replace(/"@(\d+)"/g, (_, i) => `"${shared[x.sid].l[i]}"`)], { type: 'image/svg+xml' })) }).u;
  };
  const cover = (x, on) => {
    const u = own(x), n = x.pick || x.sid === 'econ' ? 0 : x.qs.length;
    return `<div class="pl-pg pl-cover">${u ? `<img src="${u}" alt="${esc(x.title)}, front cover" draggable="false">` : A.examCover({ sid: x.sid, paper: { ref: x.ref, no: x.no, name: x.name }, mins: x.mins, marks: x.of, day: x.day, n, choose: x.pick, mcq: x.no === 3, secs: x.sid === 'econ' && x.no === 3 ? ['A', 'B'] : null, card: true })}${on || ''}</div>`;
  };
  const serial = (x) => {
    let s = null; try { s = JSON.parse(A.signedFile && A.signedFile('past/serials.json') || 'null'); } catch (e) { /* not a file we can read: Areté's own stands in */ }
    return s && s[x.id] || (x.sid === 'maths' ? ['ARETE', ''] : ' ');
  };
  const sheet = (x, n, html, last) => `<div class="pl-pg">${A.sheet({ sid: x.sid, paper: { no: x.no, ref: x.ref }, serial: serial(x), n, last, html })}</div>`;

  /* ---------- marks in red pen ---------- */
  const rnd = (a, b, c) => { const v = Math.sin(a * 127.1 + b * 311.7 + c * 74.7) * 43758.5; return v - Math.floor(v); };
  const TICK = '<path d="M2 11.5 6.5 17C9.5 10.5 14 5 20 1.5"/>', CROSS = '<path d="M4 3C8 7.500 12 12 16 17M16.500 3.500C12 7.500 7.500 12 4 16.500"/>';
  const pen = (d, st) => `<svg class="pl-tk" viewBox="0 0 22 19" aria-hidden="true"${st ? ` style="${st}"` : ''}>${d}</svg>`;
  // one tick for each mark, up to six, always in the same places
  const ticks = (i, j, v, of) => {
    if (v == null || v > of) return ''; const n = Math.min(v, 6), at = (k, m) => `left:${8 + k * (74 / Math.max(m, 3)) + rnd(i, j, k) * 9}%;top:${of >= 9 ? 8 + rnd(j, k, i) * 62 : 4 + rnd(j, k, i) * 34}%`;
    return n ? Array.from({ length: n }, (_, k) => pen(TICK, at(k, n) + `;rotate:${rnd(k, i, j) * 14 - 7}deg`)).join('') : pen(CROSS, at(1, 3));
  };

  /* ---------- the pages ---------- */
  let x = null, z = null, was = '', wrong = {}, say = ''; // the open paper, your record of it, the last page shown, marks typed that are too big, and a message for the next page
  const room = (n) => 2.4 + Math.min(n, 9) * 0.55; // how much of the page a part takes
  const part = (i, j, lab) => {
    const n = x.qs[i][j].of, v = z.m[i][j], few = n <= 8, br = x.sid === 'maths' ? `(${n})` : x.sid === 'cs' ? `[${n}]` : `[${n} marks]`;
    return `<div class="pl-p" style="--g:${room(n)}">${lab}<div class="pl-rule"><span id="pt${i}-${j}">${ticks(i, j, v, n)}</span></div><span class="pl-of">${br}</span>
      ${few ? `<span class="pl-pick">${Array.from({ length: n + 1 }, (_, k) => `<button type="button" tabindex="-1" data-v="${k}" aria-pressed="${v === k}" aria-label="${k} out of ${n}">${k}</button>`).join('')}</span>` : ''}
      <input class="pl-m" id="pm${i}-${j}" data-i="${i}" data-j="${j}" value="${v == null ? '' : v}" placeholder=" " autocomplete="off" maxlength="2" inputmode="${few ? 'none' : 'numeric'}" aria-label="Your mark for question ${i + 1}${x.qs[i].length > 1 ? ' part ' + L[j] : ''}, out of ${n}"></div>`;
  };
  const list = (a, b) => `<div class="pl-qz">${x.qs.slice(a, b).map((q, k) => {
    const i = a + k; return `<div class="pl-q" style="--g:${sum(q.map((p) => room(p.of)))}">${q.map((_, j) => part(i, j, `<b>${j ? '' : i + 1 + '.'}</b><span>${q.length > 1 ? `(${x.sid === 'cs' ? `<i>${L[j]}</i>` : L[j]})` : ''}</span>`)).join('')}<div class="pl-tot">${x.sid === 'maths' ? `(Total for Question ${i + 1} is ${sum(q.map((p) => p.of))} marks)` : ''}</div></div>`;
  }).join('')}</div>`;
  const boxed = (i) => `<span class="pl-bx">${[...two(i + 1)].map((c) => `<b>${c}</b>`).join('')}</span>`;
  const aqa = (ids) => `<div class="pl-qz">${ids.map((i) => part(i, 0, boxed(i))).join('')}</div>`;
  const choose = (b) => `<div class="pl-sec"><b>Section ${b ? 'B' : 'A'}</b><br>${b ? 'Answer <b>one</b> essay from this section.' : 'Answer <b>EITHER</b> Context 1 <b>OR</b> Context 2.'}</div>
    <div class="pl-pq">${(b ? ['Essay 1', 'Essay 2', 'Essay 3'] : ['Context 1', 'Context 2']).map((n, k) => `<button type="button" data-act="ppPick" data-k="${b ? 'e' : 'c'}" data-n="${k}" aria-pressed="${z[b ? 'e' : 'c'] === k}"><i></i>${n}</button>`).join('')}</div>${aqa(P.asked(x, z).slice(b ? 4 : 0, b ? 6 : 4))}`;
  const mcq = () => `<div class="pl-sec"><b>Section A</b><br>Tap each question you got right. The rest count as 0.</div>
    <div class="pl-mcq">${Array.from({ length: 30 }, (_, i) => `<button type="button" data-act="ppRight" data-i="${i}" aria-pressed="${z.m[i][0] === 1}" aria-label="Question ${i + 1} right">${boxed(i)}<span>${z.m[i][0] ? pen(TICK) : ''}</span></button>`).join('')}</div>`;
  // which questions go on which of the four pages, so that the fullest page is as empty as it can be
  const deal = () => {
    const w = x.qs.map((q) => sum(q.map((p) => room(p.of))) + 2), n = w.length, memo = {};
    const best = (a, left) => {
      if (left === 1) return { m: sum(w.slice(a)), cut: [] }; const key = a + '|' + left; if (memo[key]) return memo[key];
      let out = null; for (let b = a + 1; b <= n - left + 1; b++) { const rest = best(b, left - 1), m = Math.max(sum(w.slice(a, b)), rest.m); if (!out || m < out.m) out = { m, cut: [b, ...rest.cut] }; }
      return (memo[key] = out);
    };
    const c = [0, ...best(0, 4).cut, n]; return [0, 1, 2, 3].map((i) => [c[i], c[i + 1]]);
  };
  const pages = () => (x.pick ? [() => choose(false), () => choose(true)] : x.sid === 'econ' ? [mcq, () => `<div class="pl-sec"><b>Section B</b><br>Answer <b>all</b> questions in this section.</div>${aqa([30, 31, 32])}`] : deal().map(([a, b]) => () => list(a, b)));
  const spreadOf = (i) => (x.sid === 'econ' ? 1 : Math.floor(deal().findIndex(([a, b]) => i >= a && i < b) / 2) + 1);

  /* ---------- the three pages of the app ---------- */
  const desk = (bar, l, r, at) => {
    const now = x.id + at, dir = !was.startsWith(x.id) ? 'fwd' : was === now ? '' : at === 'end' || +was.slice(x.id.length) < at ? 'fwd' : 'bck'; was = now;
    return `<header class="pl-bar">${bar}</header><section class="pl-book ${dir}">${l}${r}</section>`;
  };
  const gone = () => { location.replace('#/past'); return ''; };
  const chosen = {};
  const pickOf = (sid) => { const l = P.of(sid); return l.find((p) => p.id === chosen[sid]) || l.find((p) => (P.rec(p.id) || {}).at === 0) || l[0]; };
  const state = (p) => { const r = P.rec(p.id); return !r ? '' : r.at ? `, ${P.total(p, r)} out of ${p.of}` : ', started'; };
  A.routes.past = {
    render: () => { was = ''; return `<div class="shelf5"><h1>Which paper did you do?</h1><div class="pl-covers">${P.SUBJECTS.filter(A.subject).map((sid) => {
      const p = pickOf(sid), r = P.rec(p.id), n = esc(A.subject(sid).name), to = link(p.id, r && r.at ? 'end' : 1);
      return `<div class="pl-cv"><button type="button" data-act="ppOpen" data-to="${to}" aria-label="Open ${n}, ${p.title}">${cover(p)}</button><div><select data-sid="${sid}" aria-label="${n} paper">${P.of(sid).map((o) => `<option value="${o.id}"${o === p ? ' selected' : ''}>${o.title}${state(o)}</option>`).join('')}</select><button type="button" class="go" data-act="ppOpen" data-to="${to}">${r && r.at ? 'See result' : 'Open'}</button></div></div>`;
    }).join('')}</div></div>`; },
    mount: () => V.listen($('.shelf5'), { change: (e) => { const s = e.target; if (!s.matches('select')) return; chosen[s.dataset.sid] = s.value; A.render(); const n = $(`select[data-sid=${s.dataset.sid}]`); if (n) n.focus(); } })
  };
  const err = () => { const t = say; say = ''; return `<span class="pl-err" role="status">${esc(t)}</span>`; };
  const tally = () => `${P.total(x, z)} out of ${x.of} so far`;
  const title = () => `${esc(A.subject(x.sid).name)}, ${x.title}`;
  A.routes['past/mark'] = {
    render: (q) => {
      if (!x || x.id !== q.id || !z || (P.rec(q.id) && P.rec(q.id) !== z)) { x = P.get(q.id); z = x && P.open(q.id); wrong = {}; } if (!x || !A.subject(x.sid)) return gone();
      chosen[x.sid] = x.id; const all = pages(), of = all.length / 2, at = Math.min(of, Math.max(1, +q.at || 1)), end = at === of;
      return desk(`<div><h1>${title()}</h1><p><span id="ppTally">${tally()}</span><label>Done on <input type="date" id="ppDay" value="${z.day}" max="${A.dayKey()}" required></label></p></div>
        <div class="acts">${err()}<button class="ghost" data-act="ppClear">Clear marks</button><button class="ghost" data-act="ppOpen" data-to="${at > 1 ? link(x.id, at - 1) : '#/past'}">${at > 1 ? 'Page back' : 'Choose another paper'}</button>${end ? '<button class="go" id="ppNext" data-act="ppCompare">Compare with Areté</button>' : `<button class="go" id="ppNext" data-act="ppOpen" data-to="${link(x.id, at + 1)}">Turn over</button>`}</div>`,
      sheet(x, at * 2, all[at * 2 - 2]()), sheet(x, at * 2 + 1, all[at * 2 - 1](), end), at);
    },
    mount: () => {
      const go = (inp) => { const l = $$('.pl-m'), n = l[l.indexOf(inp) + 1]; (n || $('#ppNext')).focus(); };
      const set = (inp, v) => {
        const i = +inp.dataset.i, j = +inp.dataset.j, of = x.qs[i][j].of, ok = v == null || v <= of; z.m[i][j] = ok ? v : null; if (ok) delete wrong[i + '-' + j]; else wrong[i + '-' + j] = v; P.keep(z);
        inp.value = v == null ? '' : v; inp.classList.toggle('bad', !ok); $(`#pt${i}-${j}`).innerHTML = ticks(i, j, v, of); $$('.pl-pick button', inp.closest('.pl-p')).forEach((b) => b.setAttribute('aria-pressed', String(v === +b.dataset.v)));
        $('.pl-err').textContent = ok ? '' : `Question ${i + 1}${x.qs[i].length > 1 ? L[j] : ''} is out of ${of}.`; $('#ppTally').textContent = tally(); return ok;
      };
      V.listen($('#v-past'), {
        input: (e) => { const t = e.target; if (!t.matches('.pl-m')) return; const s = t.value.replace(/\D/g, ''), v = s === '' ? null : +s, of = x.qs[t.dataset.i][t.dataset.j].of; if (set(t, v) && v != null && (s.length > 1 || v * 10 > of)) go(t); },
        change: (e) => { if (e.target.id !== 'ppDay') return; const v = e.target.value; if (!v || v > A.dayKey()) { e.target.value = z.day; return; } z.day = v; if (P.rec(z.id)) P.keep(z); },
        focusin: (e) => { if (e.target.matches('.pl-m')) e.target.select(); },
        keydown: (e) => { if (e.key === 'Enter' && e.target.matches('.pl-m')) { e.preventDefault(); go(e.target); } },
        pointerdown: (e) => { if (e.target.closest('.pl-pick button')) e.preventDefault(); }, // the mark keeps the focus, so the strip stays open
        click: (e) => { const p = e.target.closest('.pl-p'), b = e.target.closest('.pl-pick button'); if (!p) return; const inp = $('.pl-m', p); if (b) { set(inp, +b.dataset.v); go(inp); } else if (e.target !== inp) inp.focus(); }
      });
      if (jump) { const el = $(jump); jump = ''; if (el) el.focus({ preventScroll: true }); }
    }
  };
  let jump = '';

  const WORD = { easy: 'too easy', hard: 'too hard' };
  A.routes['past/result'] = {
    render: (q) => {
      x = P.get(q.id); z = x && P.rec(q.id); wrong = {}; if (!x || !z || !z.at || !A.subject(x.sid)) return gone();
      chosen[x.sid] = x.id; const rows = P.compare(x.id), times = P.times(), n = (k) => rows.filter((r) => r.k === k).length, c = (k) => V.plural(k, 'topic'), e = n('easy'), h = n('hard'), judged = rows.length - n('few');
      const head = !judged ? 'Too few marks in Areté to compare yet' : e && h ? `Areté is too easy on ${c(e)}, too hard on ${h}` : e || h ? `Areté is too ${e ? 'easy' : 'hard'} on ${c(e || h)}` : 'Areté matches the real paper';
      const cell = (r) => (WORD[r.k] ? `<td class="red">${WORD[r.k]}${times[r.tid + '|' + r.k] > 1 ? `<small>on ${times[r.tid + '|' + r.k]} papers</small>` : ''}</td>` : `<td class="mut">${r.k === 'ok' ? 'About right' : 'Too few marks'}</td>`);
      const table = /^cs-201[78]-2$/.test(x.id) && own(x), old = x.id === 'cs-2017-2', pos = x.sid === 'maths' ? `left:82.7%;top:${own(x) ? P.boxAt(x) : 43.1}%` : table ? `left:86.5%;top:${old ? 76.6 : 74.2}%` : x.sid === 'cs' ? 'left:80%;top:44%' : 'left:79%;top:9%', ring = x.sid !== 'maths' && !table;
      const score = `<div class="pl-score${ring ? '' : table ? ' cell' : ' box'}" style="${pos}">${P.total(x, z)}${ring ? '<svg viewBox="0 0 84 60" aria-hidden="true"><path d="M70 12C52-2 12 0 4 24-3 46 24 60 50 56 78 52 88 30 72 14 66 8 58 5 50 4"/></svg>' : ''}</div>`;
      return desk(`<div><h1>${head}</h1><p>${title()}, done ${V.date(z.day, { day: 'numeric', month: 'long', year: 'numeric' })}</p></div>
        <div class="acts">${err()}<button class="ghost" data-act="ppOpen" data-to="#/past">Choose another paper</button><button class="ghost" data-act="ppOpen" data-to="${link(x.id, 1)}">Change my marks</button>${e || h ? '<button class="go" data-act="ppCopy">Copy what to fix</button>' : ''}</div>`,
      cover(x, score), sheet(x, 3, `<div class="pl-rs"><p>Your marks on the real paper, next to your exam style marks in Areté on the same topic in the ${P.DAYS / 7} weeks before.</p>
        <table style="--rh:calc(var(--u)*${Math.min(10, 80 / rows.length).toFixed(2)})"><colgroup><col style="width:14%"><col style="width:36%"><col style="width:14%"><col style="width:14%"><col style="width:22%"></colgroup><thead><tr><th>Question</th><th>Topic</th><th>Real paper</th><th>Areté</th><th>Areté is</th></tr></thead><tbody>${rows.map((r) => `<tr><td>${r.qs.join(', ')}</td><td>${esc(r.name)}</td><td>${r.real}%</td><td>${r.ours == null ? 'None' : r.ours + '%'}</td>${cell(r)}</tr>`).join('')}</tbody></table>
        <p>A gap of ${P.GAP} points or more counts. One paper is a hint, and a second paper on the same topic makes it firm. Under ${P.REAL} marks here or ${P.OURS} in Areté is too few.</p></div>`, true), 'end');
    }
  };

  A.acts.ppOpen = (el) => { location.hash = el.dataset.to; };
  A.acts.ppPick = (el) => { z[el.dataset.k] = +el.dataset.n; if (P.rec(z.id)) P.keep(z); A.render(); };
  A.acts.ppRight = (el) => { const i = +el.dataset.i, on = z.m[i][0] !== 1; for (let k = 0; k < 30; k++) if (z.m[k][0] == null) z.m[k][0] = 0; z.m[i][0] = on ? 1 : 0; P.keep(z); el.setAttribute('aria-pressed', on); $('span:last-child', el).innerHTML = on ? pen(TICK) : ''; $('#ppTally').textContent = tally(); $('.pl-err').textContent = ''; };
  A.acts.ppClear = () => { if (P.rec(z.id) && !confirm('Clear every mark on this paper?')) return; P.drop(z.id); A.save(); z = null; A.render(); };
  A.acts.ppCompare = () => {
    const g = P.gap(x, z);
    if (!g) { z.at = Date.now(); P.keep(z); location.hash = link(x.id, 'end'); return; }
    const [i, j] = g, m = x.sid === 'econ' && x.no === 3 && i < 30; say = m ? 'Tap the Section A questions you got right.' : wrong[i + '-' + j] ? `Question ${i + 1}${x.qs[i].length > 1 ? L[j] : ''} is out of ${x.qs[i][j].of}.` : `Question ${i + 1}${x.qs[i].length > 1 ? L[j] : ''} needs a mark.`;
    jump = m ? '' : `#pm${i}-${j}`; const to = link(x.id, spreadOf(i)); if (location.hash === to) A.render(); else location.hash = to;
  };
  A.acts.ppCopy = async () => { const words = P.note(), ok = await window.COPY.words(words); $('.pl-err').textContent = ok ? 'Copied, and saved in Brain. Paste it into Claude.' : 'It could not be copied. It is saved in Brain as “' + P.NOTE + '”.'; };
})();

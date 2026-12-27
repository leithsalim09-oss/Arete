// Marks a right and a wrong answer to every case of a card and lints its wording. tools/play/check.js runs it on the cards in
// the repo; the app runs it on a card ChatGPT has fixed (card-fixes.js) before that card is ever dealt.
// $\overline{A\cdot B}$ as it would be typed: NOT(A.B)
const plainBool = l => { let s = l.replace(/<[^>]*>|&nbsp;/g, ' ').replace(/^[^$]*\$/, '').replace(/\$[^$]*$/, '').replace(/\\cdot/g, '.').replace(/\\oplus/g, ' XOR ').replace(/^\s*=/, ''); for (let i = 0; i < 6; i++) s = s.replace(/\\overline\{((?:[^{}])*)\}/g, 'NOT($1)'); return s; };
window.CHECKCARDS = cards => {
  const T = PK, bad = [], n = {levels: 0, cases: 0, parts: 0}; const say = (w, m) => bad.push(w + ': ' + m);
  const ids = new Set();
  for (const c of cards) {
    for (const k of ['id', 'name', 'subj', 'topic', 'start', 'why']) if (!c[k]) say(c.id, 'no ' + k);
    if (ids.has(c.id)) say(c.id, 'id used twice'); ids.add(c.id);
    if (!c[c.start]) say(c.id, 'start level missing'); if (!['cs', 'econ', 'maths'].includes(c.subj)) say(c.id, 'subj must be cs, econ or maths');
    for (const lv of ['J', 'Q', 'K']) if (c[lv]) {
      n.levels++; const cs = T.casesOf(c[lv]) || [null];
      cs.forEach((_, ci) => {
        n.cases++; const w = `${c.id} ${lv}${cs.length > 1 ? ' case ' + (ci + 1) : ''}`; let L; try { L = T.level(c, lv, ci); } catch (e) { return say(w, 'will not open: ' + e.message); }
        const left = JSON.stringify(L).match(/(?<![\w}^_])\{(\w+)\}/g); if (left) { const real = left.filter(x => !/^\{(R|\d+|[a-z]|pmatrix)\}$/.test(x)); if (real.length) say(w, 'slot not filled ' + real); }
        L.parts.forEach((q, pi) => { try {
          n.parts++; const K = T.KINDS[q.kind]; if (!K) return say(w, 'unknown kind ' + q.kind);
          const st = {changed() {}}, no = {changed() {}}; let el = document.createElement('div');
          const words = [...(q.points || []).map(x => x.text), ...(q.steps || []).map(x => typeof x === 'string' ? x : x.say), ...(q.rows && q.cols && q.kind === 'compare' ? q.rows.flatMap(r => r.cells.map(x => x.text)) : [])];
          if (!q.code && !['sql', 'asm', 'algo'].includes(q.kind)) words.forEach(t => { if (/\((?!x\)|1\))|\be\.g\.|\/| etc/.test(t.replace(/\$[^$]*\$|<[^>]+>|d[uy]\/dx/g, ''))) say(w, 'aside in “' + t + '”'); });
          if (q.kind === 'type') q.points.forEach(x => {
            const list = a => Array.isArray(a) && a.length > 0;
            if (!x.re && !(list(x.ways) && x.ways.every(a => list(a) && a.every(g => list(g) && g.every(s => typeof s === 'string' && s && !s.includes('|')))))) say(w, 'ways must be a list of ways, each a list of groups, each a list of words, in “' + x.text + '”');
          });
          if (q.kind === 'type' && (q.need || q.points.length) > (q.plan ? 8 : 4)) say(w, `more than ${q.plan ? 8 : 4} marks to type`);
          if (q.kind === 'order' && q.steps.length > 6) say(w, 'more than 6 steps');
          const same = (a, m) => { if (new Set(a).size !== a.length) say(w, m); };
          if (q.kind === 'pick' && q.plots) { q.plots.forEach(d => T.plotHTML(d, true)); same(q.plots.map(d => JSON.stringify(d.curves)), 'two graphs the same'); st.val = q.answer; no.val = (q.answer + 1) % q.plots.length; if (!q.plots[q.answer]) say(w, 'answer is not an option'); }
          else if (q.kind === 'pick') { same(q.options, 'two options the same'); if (!(q.answer in q.options)) say(w, 'answer is not an option'); st.val = q.answer; no.val = (q.answer + 1) % q.options.length; const L = q.options.map(o => o.length), m = Math.max(...L.filter((_, i) => i !== q.answer)); if (L[q.answer] > m * 1.6 && L[q.answer] > 30) say(w, 'the right option is much longer than the others'); }
          if (q.kind === 'multi') { same(q.options, 'two options the same'); st.set = new Set(q.answers); no.set = new Set(q.options.map((_, i) => i).filter(i => !q.answers.includes(i))); if (!no.set.size) no.set.add(0), no.half = true; }
          if (q.kind === 'fields') { st.set = new Set(q.answers); no.set = new Set([1]); if (q.answers.includes(1)) no.set = new Set([2]); q.rows.forEach(r => r.length !== q.cols.length && say(w, 'row length')); }
          if (q.kind === 'spot') { st.val = q.wrong; no.val = (q.wrong + 1) % q.lines.length; if (!q.lines[q.wrong]) say(w, 'the wrong line is missing'); }
          if (q.kind === 'trace') { st.v = q.rows.map(r => r.map(x => Array.isArray(x) ? String(x[0]) : '')); no.v = q.rows.map(r => r.map(x => Array.isArray(x) ? 'zzzz' : '')); q.rows.forEach(r => r.length !== q.cols.length && say(w, 'row length')); if (!q.rows.flat().some(Array.isArray)) say(w, 'no blanks'); if (q.rows.flat().filter(Array.isArray).length > 24) say(w, 'more than 24 blanks'); }
          if (q.kind === 'label') {
            const S = T.slotsOf(q), E = T.endsOf(q); st.fill = S.map(x => String(x.slot)); st.ends = E.map(l => l.ends); no.fill = S.map(() => 'zzzz'); no.ends = E.map(l => l.ends.map(v => v === 'one' ? 'many' : 'one'));
            if (!S.length && !E.length) say(w, 'nothing to label'); const ids = q.boxes.map(b => b.id); (q.links || []).forEach(l => [l.from, l.to].forEach(k => { if (!Array.isArray(k) && !ids.includes(k)) say(w, 'link to a box that is not there: ' + k); }));
            if (new Set(st.fill).size < S.length && !q.reuse && !S.some(x => x.g)) say(w, 'two slots share a label: fine if you mean it, else use reuse or g');
            q.boxes.forEach(b => { if (b.at[0] - b.w / 2 < 0 || b.at[0] + b.w / 2 > (q.w || 100) || b.at[1] - b.h / 2 < 0 || b.at[1] + b.h / 2 > (q.h || 60)) say(w, 'box ' + b.id + ' is off the edge'); });
            q.boxes.filter(b => !b.frame).forEach((b, i, a) => a.slice(i + 1).forEach(d => { if (Math.abs(b.at[0] - d.at[0]) < (b.w + d.w) / 2 - .5 && Math.abs(b.at[1] - d.at[1]) < (b.h + d.h) / 2 - .5) say(w, `boxes ${b.id} and ${d.id} overlap`); }));
          }
          if (q.kind === 'tree') { st.res = q.add.map(() => true); no.res = q.add.map(() => false); same([...(q.start || []), ...q.add], 'a value is in the tree twice'); if (q.add.length + (q.start || []).length > 12) say(w, 'too many values for the picture'); }
          if (q.kind === 'type' && !q.code) { const said = [L.ctx || '', ...L.parts.slice(0, pi + 1).map(x => x.prompt || '')].join(' ').replace(/<[^>]+>/g, ' '); q.points.forEach(x => { if (T.markPoint(said, x).hit) say(w, 'copying out the question earns “' + x.text + '”'); }); }
          if (q.kind === 'type') { st.val = q.model.replace(/\$/g, ''); no.val = 'I do not know this one'; }
          if (q.kind === 'gaps') { st.vals = q.gaps.map(g => g[0]); no.vals = q.gaps.map(() => 'zzzz'); const k = (q.prompt.match(/\[\[\d+\]\]/g) || []).length; if (k !== q.gaps.length) say(w, 'gaps in the text and answers differ'); }
          if (q.kind === 'num') { st.val = String(q.answer); no.val = String(q.answer + 1.37 + (q.tol || 0)); (q.near || []).forEach(x => { if (Math.abs(x.v - q.answer) <= q.tol) say(w, 'near answer is right'); }); }
          if (q.kind === 'order') { st.order = q.steps.map((_, i) => i); st.seq = st.order.slice(); no.order = st.order; no.seq = st.order.slice().reverse(); same(q.steps, 'two steps the same'); }
          if (q.kind === 'tiles') { st.fill = q.answer.slice(); no.fill = q.answer.map((a, i) => q.answer[(i + 1) % q.answer.length]); }
          if (q.kind === 'sort') { if (q.items.length < q.show) say(w, 'too few items'); K.draw(q, el, st); st.put = st.pool.map(i => q.items[i].bin); no.pool = st.pool; no.put = st.put.map(x => (x + 1) % q.bins.length); q.bins.forEach((_, i) => { if (!q.items.some(t => t.bin === i)) say(w, 'nothing goes in ' + q.bins[i]); }); }
          if (q.kind === 'compare') { st.v = q.rows.map(r => r.cells.map(x => x.text)); no.v = q.rows.map(() => ['zzz', 'zzz']); no.swap = q.rows.map(r => r.cells.map(x => x.text).reverse()); const s = K.mark(q, {v: no.swap}); if (s.got > 1) say(w, `answers the wrong way round score ${s.got}`); }
          if (['sql', 'asm', 'algo'].includes(q.kind)) { st.val = q.model; no.val = {sql: 'SELECT * FROM NOTHING', asm: 'ADD', algo: 'I do not know'}[q.kind]; q.points.forEach(x => { if (!x.re && !x.chk) say(w, 'no re on “' + x.text + '”'); if (x.re && !new RegExp(x.re, 'im').test(q.kind === 'sql' ? q.model.replace(/\s+/g, ' ') : q.model)) say(w, 'model misses “' + x.text + '”'); }); }
          if (q.kind === 'sql') { const r = ENG.checkSql(q.model, q.model, q.db ? TABLES[q.db].tables : []); if (r.what === 'create' ? r.err : !r.ok || !r.out.rows.length) say(w, 'model does not run or finds nothing' + (r.err ? ': ' + r.err : '')); if (r.what === 'create' && !q.points.every(x => x.chk)) say(w, 'every point of a CREATE TABLE needs chk'); }
          if (q.kind === 'algo') { const r = ENG.checkCode(q.model, q.tests); if (!r.ok) say(w, 'the model algorithm does not pass its tests: ' + (r.err || JSON.stringify(r.r.find(x => !x.ok)).slice(0, 300))); if (q.points.length > 9) say(w, 'more than 9 marks'); }
          if (q.kind === 'asm') { const r = ENG.checkAsm(q.model, q.tests, q.set, q.forever, q); if (!r.ok) say(w, 'the model program does not pass its tests' + (r.err ? ': ' + r.err : '')); }
          if (q.kind === 'bool') { st.val = q.model.map(l => plainBool(l)).join('\n'); no.val = 'Q'; const r = ENG.checkBool(st.val, q.from, q.answer, q.marks); if (!r.done || r.bad) say(w, 'the model working is wrong: ' + (r.bad ? r.bad.s : st.val.split('\n').pop())); if (!ENG.boolSame(ENG.boolParse(q.from), ENG.boolParse(q.answer))) say(w, 'the answer is not equal to the question'); }
          if (q.kind === 'draw') {
            q.curves.forEach(c => { const z = T.scene(q, 0).cur[c.id]; if (T.polyOf(z).length < 2) say(w, `curve ${c.id} is empty`); });
            const D = T.scene(q, q.steps.length); D.dots.forEach(d => d.at.some(v => !isFinite(v)) && say(w, 'a point on the diagram cannot be found: ' + (d.px || d.qx || '')));
            [0, 1].forEach(k => ['px', 'qx'].forEach((f, ax) => { const L = D.dots.filter(d => d.panel === k && d[f]); L.forEach((d, i) => L.slice(i + 1).forEach(z => { const g = Math.abs(d.at[1 - ax] - z.at[1 - ax]); if (d[f] !== z[f] && g < .5) say(w, `${d[f]} and ${z[f]} are in the same place`); if (d[f] === z[f] && g > .5) say(w, `${d[f]} is in two places`); })); }));
            if (/NaN/.test(T.svgOf(q, D))) say(w, 'the diagram has a broken shape');
            st.res = []; no.res = []; st.k = no.k = q.steps.length;
            q.steps.forEach((s, i) => {
              const sc = T.scene(q, i); let a, x;
              if (s.do === 'shift') { a = {curve: s.curve, dir: s.dir}; x = {curve: s.curve, dir: -s.dir}; if (![1, -1].includes(s.dir)) say(w, `step ${i + 1} dir must be 1 or -1`); if (!sc.cur[s.curve]) say(w, `step ${i + 1} no curve ${s.curve}`); if (!(T.reach(sc, s) >= 5)) say(w, `step ${i + 1} the shift is too small to see`); if (s.through) { const t = T.place(sc, s.through), k = sc.cur[s.curve], d = s.axis === 'y' ? t[1] - T.onX(k, t[0])[1] : t[0] - T.onY(k, t[1])[0]; if (Math.sign(d) !== s.dir) say(w, `step ${i + 1} dir does not match through`); } }
              if (s.do === 'choose') { same(s.options, 'two options the same'); a = {i: s.answer}; x = {i: (s.answer + 1) % s.options.length}; }
              if (s.do === 'curve') { a = {curve: s.curve}; x = {curve: 'none'}; if (!sc.cur[s.curve]) say(w, `step ${i + 1} no curve ${s.curve}`); }
              if (s.do === 'level') { const y = T.place(sc, s.of)[1], z = typeof s.y === 'number' ? s.y : T.place(sc, s.y)[1]; if ((s.side === 'below') !== (z < y)) say(w, `step ${i + 1} the line is on the wrong side`); if (Math.abs(z - y) < 8) say(w, `step ${i + 1} the line is too close to tell`); a = {at: [50, z]}; x = {at: [50, 2 * y - z]}; }
              if (s.do === 'point') { const t = T.place(sc, s.at); if (t.some(v => !isFinite(v))) return say(w, `step ${i + 1} the point cannot be found`); if (t.some(v => v < 3 || v > 97)) say(w, `step ${i + 1} is off the diagram ${t.map(v => v.toFixed(1))}`); a = {at: [t[0] + 2, t[1] - 2]}; x = {at: [t[0] + 12, t[1] + 12]}; }
              if (s.do === 'gap') { const [u, v] = T.gapEnds(sc, s), L = Math.hypot(u[0] - v[0], u[1] - v[1]); if (!(L >= 10)) say(w, `step ${i + 1} gap too small to tap`); a = {at: [(u[0] + v[0]) / 2, (u[1] + v[1]) / 2]}; x = {at: s.under != null ? [u[0] + 20, a.at[1]] : [a.at[0], u[1] + 20]}; }
              if (s.do === 'area') { const z = T.outline(sc, s.corners); if (z.flat().some(v => !isFinite(v))) return say(w, `step ${i + 1} a corner cannot be found`); const m = [0, 1].map(k => z.reduce((t, r) => t + r[k], 0) / z.length); const xs = z.map(r => r[0]), ys = z.map(r => r[1]); if (Math.max(...ys) - Math.min(...ys) < 5 || Math.max(...xs) - Math.min(...xs) < 5) say(w, 'area too small to tap'); a = {at: m}; x = {at: [97, 97]}; }
              if (a && a.at) a.panel = s.panel || 0; if (x && x.at) x.panel = s.panel || 0;
              st.res[i] = !!T.judge(q, i, a); no.res[i] = !!T.judge(q, i, x);
              if (!st.res[i]) say(w, `step ${i + 1} right answer marked wrong`); if (no.res[i]) say(w, `step ${i + 1} wrong answer marked right`);
            });
          }
          const R = K.mark(q, st), W = K.mark(q, no);
          if (R.got !== R.total) say(w, `part ${pi + 1} ${q.kind}: right answer got ${R.got} of ${R.total}`);
          if (W.got > 0 && !no.half) say(w, `part ${pi + 1} ${q.kind}: wrong answer got ${W.got} of ${W.total}`);
          if ((JSON.stringify(q).includes('undefined') ? /NaN|\[object/ : /undefined|NaN|\[object/).test(R.html + W.html)) say(w, `part ${pi + 1} ${q.kind}: broken text on the back`);
          if (/katex-error/.test(R.html)) say(w, 'maths does not render');
          K.draw(q, document.createElement('div'), {changed() {}}); if (q.plot) T.plotHTML(q.plot);
          } catch (e) { say(w, `part ${pi + 1} ${q.kind} breaks: ${e.message}`); }
        });
      });
    }
  }
  return {bad, n, cards: ids.size};
};

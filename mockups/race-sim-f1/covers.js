/* Front covers for Race sim papers: A.examCover(o) draws the front page of the real paper for its subject.
   covers/*.svg is page 1 of the real paper (June 2025 for Maths and Economics, June 2023 for Computer Science), logo, serial number and
   barcode included, without the lines that change: date, time, marks and number of questions. Those are written over it here, in
   hundredths of the page's width, so a cover is right as a small card, a full page and on A4. Only for the private app. */
(function () {
  const A = window.A, esc = A.esc;
  // where the baseline falls in a line of its own height, for each typeface
  const BASE = { ss: 0.812, os: 0.888, ar: 0.8465 };
  const n2 = (v) => +v.toFixed(3);
  const at = (x, y, w, h) => `left:calc(var(--u)*${n2(x)});top:calc(var(--u)*${n2(y)});${w ? `width:calc(var(--u)*${n2(w)});` : ''}${h ? `height:calc(var(--u)*${n2(h)});` : ''}`;
  // a line of type: x and baseline, size, typeface, words. o: extra class, w: width it must keep to, r: right edge instead of x
  const t = (f, x, y, size, html, cls, w) => `<div class="${f} ${cls || ''}" style="${at(x, y - BASE[f] * size, w)}font-size:calc(var(--u)*${size})">${html}</div>`;
  const words = (m, sep) => { const h = Math.floor(m / 60), r = m % 60; return [h ? h + (h === 1 ? ' hour' : ' hours') : '', r ? r + (r === 1 ? ' minute' : ' minutes') : ''].filter(Boolean).join(sep || ' ') || '0 minutes'; };
  const date = (ts, o) => new Date(ts).toLocaleDateString('en-GB', o || { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' }).replace(',', '');
  const part = (ts) => { const h = new Date(ts).getHours(); return h < 12 ? 'Morning' : h < 17 ? 'Afternoon' : 'Evening'; };

  /* ---------- which real paper a set of topics belongs to ---------- */
  const C1 = /^(Programming|Algorithms|Data structures)$/, C1T = /^(Boolean logic|Software development)$/, C2T = /^Hash tables$/;
  A.realPaper = (sid, ids) => {
    const ts = (ids || []).map((id) => (A.topic(id) || {}).topic).filter(Boolean), g = ts.map((x) => x.group || '');
    if (sid === 'maths') {
      const st = g.includes('Statistics'), me = g.includes('Mechanics'), pure = g.some((x) => !/^(Statistics|Mechanics)$/.test(x)) || !g.length;
      return pure ? { ref: '9MA0/01', no: 1, name: 'Pure Mathematics' } : st && me ? { ref: '9MA0/03', no: 3, name: 'Statistics and Mechanics' } : st ? { ref: '9MA0/31', no: 31, name: 'Statistics' } : { ref: '9MA0/32', no: 32, name: 'Mechanics' };
    }
    if (sid === 'econ') {
      const mi = g.includes('Microeconomics'), ma = g.includes('Macroeconomics');
      return mi && !ma ? { ref: '7136/1', no: 1, name: 'Markets and Market Failure' } : ma && !mi ? { ref: '7136/2', no: 2, name: 'National and International Economy' } : { ref: '7136/3', no: 3, name: 'Economic Principles and Issues' };
    }
    const one = ts.length && ts.every((x) => (C1.test(x.group) && !C2T.test(x.name)) || C1T.test(x.name));
    return one ? { ref: 'A500U10-1', no: 1, name: 'Programming and System Development' } : { ref: 'A500U20-1', no: 2, name: 'Computer Architecture, Data, Communication and Applications' };
  };

  /* ---------- the lines that change with each paper, over the real page ----------
     k: a small shift where one paper's page sits lower than its sister's */
  const small = (x, y, board, cls, w) => t('ar', x, y, 0.9, `Areté practice paper. Not published by ${board}.`, cls, w);
  const maths = (o) => {
    const T = (x, y, s, h, c) => t('ss', x, y, s, h, c), q = o.n === 1 ? 'is 1 question' : `are ${o.n} questions`;
    const count = o.paper.no === 1 ? `${o.n ? `There ${q} in this question paper. ` : ''}The total mark for this paper is ${o.marks}.` : `The total mark for this part of the examination is ${o.marks}.${o.n ? ` There ${q}.` : ''}`;
    return `${T(19.58, 30.97, 3.7, esc(date(o.ts)), 'b')}${T(18.89, 36.33, 2.02, o.paper.no === 1 ? `${part(o.ts)} (Time: ${words(o.mins)})` : part(o.ts))}${T(18.71, o.paper.no === 32 ? 110.9 : o.paper.no === 1 ? 110.5 : 110.78, 2.02, count)}${small(6.08, 136.9, 'Pearson')}`;
  };
  const econ = (o) => {
    const three = o.paper.no === 3, k = o.paper.no === 1 ? 0.44 : 0, T = (x, y, h, c) => t('ar', x, y, 1.848, h, c), L = (y, h) => t('ar', 7.06, y + 0.12, 2.5, '•') + T(9.07, y, h);
    const row = (x, y, s, r) => `<div class="os when" style="${at(x, y - BASE.os * s, r - x)}font-size:calc(var(--u)*${s})"><span>${esc(date(o.ts))}</span><span>${part(o.ts)}</span><span>Time allowed: ${words(o.mins)}</span></div>`;
    if (three) return row(6.67, 72.22, 2.52, 91.69) + T(8.58, 113.8, `The maximum mark for this paper is ${o.marks}.`) + small(53.56, 140, 'AQA');
    // a full paper has the real choice of context and essay; a shorter one says to answer everything
    const rules = o.choose ? L(68.33 + k, 'In <b>Section A</b>, answer <b>EITHER</b> Context 1 <b>OR</b> Context 2.') + L(70.57 + k, 'In <b>Section B</b>, answer <b>ONE</b> essay.') : L(68.33 + k, 'Answer <b>all</b> questions.');
    const y = o.choose ? 75.04 + k : 72.8 + k;
    return row(7.16, 43.57 + k, 2.2, 91.2) + rules + t('ar', 7.16, y, 2.02, 'Information', 'b') + L(y + 2.17, 'The marks for questions are shown in brackets.') + L(y + 4.35, `The maximum mark for this paper is ${o.marks}.`)
      + (o.choose ? L(y + 6.52, 'There are 40 marks for <b>Section A</b> and 40 marks for <b>Section B</b>.') + t('ar', 7.16, y + 11.03, 2.02, 'Advice', 'b') + L(y + 13.21, 'You are advised to spend 1 hour on <b>Section A</b> and 1 hour on <b>Section B</b>.') : '') + small(o.paper.no === 1 ? 9.56 : 8.61, 140, 'AQA');
  };
  const cs = (o) => {
    const two = o.paper.no === 2, day = `${date(o.ts)} – ${part(o.ts)}`.replace(/^(\w+)/, '$1,').toUpperCase();
    return `<div class="ar b day" style="${at(23.26, two ? 38.77 : 36.8, 0, 3.55)}font-size:calc(var(--u)*2.35)">${esc(day)}</div>${t('ar', 24.26, two ? 56.45 : 51.46, 2.35, words(o.mins))}
      ${t('ar', 9.58, two ? 129.27 : 128.93, 1.848, `The total number of marks available is ${o.marks}.`)}${small(30, 138, 'WJEC', 'ctr', 40)}`;
  };

  const DRAW = { maths, econ, cs };
  const FILE = { maths: (n) => `edexcel-9ma0-${n === 1 ? '01' : n === 32 ? '32' : '31'}`, econ: (n) => `aqa-7136-${n}`, cs: (n) => `eduqas-a500u${n}0-1` };
  /* o: sid, topicIds, paper (ref, no, name; worked out from the topics if missing), mins, marks, ts, n (questions),
     choose (a full Economics paper, with its choice of context and essay), card (a picture of the paper, hidden from screen readers) */
  A.examCover = (o) => {
    const f = DRAW[o.sid]; if (!f) return '';
    o = Object.assign({ ts: Date.now() }, o); o.paper = Object.assign(A.realPaper(o.sid, o.topicIds), o.paper);
    return `<section class="xc xc-${o.sid}"${o.card ? ' aria-hidden="true"' : ' aria-label="Front cover"'}><img src="covers/${FILE[o.sid](o.paper.no)}.svg" alt="" draggable="false"><div>${f(o)}</div></section>`;
  };
  A.bareTopic = (id) => (((A.topic(id) || {}).topic || {}).name || '').replace(/^[\d.]+\s+/, '');
})();

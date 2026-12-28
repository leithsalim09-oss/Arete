/* Front covers for Race sim papers and mocks: A.examCover(o) draws the front page of the real paper for its subject.
   Every position and type size is measured from the real June 2025 papers (Edexcel 9MA0/01, AQA 7136/2 and 7136/3, Eduqas
   A500U20-1), in hundredths of the page's width, so one cover is right as a small card, a full page and on A4 (docs/exam-sheet.md).
   Signed in, the cover is the board's own page (REAL below). Signed out, Areté's own logo, serial number and barcode stand in the same places. */
(function () {
  const A = window.A, esc = A.esc;
  // where the baseline falls in a line of its own height, for each typeface
  const BASE = { ss: 0.812, os: 0.888, ar: 0.8465, dg: 0.85 };
  const n2 = (v) => +v.toFixed(3);
  const at = (x, y, w, h) => `left:calc(var(--u)*${n2(x)});top:calc(var(--u)*${n2(y)});${w ? `width:calc(var(--u)*${n2(w)});` : ''}${h ? `height:calc(var(--u)*${n2(h)});` : ''}`;
  // a line of type: x and baseline, size, typeface, words. o: extra class, w: width it must keep to, r: right edge instead of x
  const t = (f, x, y, size, html, cls, w) => `<div class="${f} ${cls || ''}" style="${at(x, y - BASE[f] * size, w)}font-size:calc(var(--u)*${size})">${html}</div>`;
  A.xt = t; A.xat = at; // the pages (exam-pages.js) are drawn the same way
  const box = (x, y, x1, y1, cls) => `<i class="${cls || 'bx'}" style="${at(x, y, x1 - x, y1 - y)}"></i>`;
  const words = (m, sep) => { const h = Math.floor(m / 60), r = m % 60; return [h ? h + (h === 1 ? ' hour' : ' hours') : '', r ? r + (r === 1 ? ' minute' : ' minutes') : ''].filter(Boolean).join(sep || ' ') || '0 minutes'; };
  // a real past paper (o.day) has its own date in words, and no time of day
  const date = (o) => o.day || new Date(o.ts).toLocaleDateString('en-GB', { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' }).replace(',', '');
  const part = (o) => { if (o.day) return ''; const h = new Date(o.ts).getHours(); return h < 12 ? 'Morning' : h < 17 ? 'Afternoon' : 'Evening'; };
  const whose = (o) => (o.day ? 'Drawn by Areté.' : 'Areté practice paper.');
  const stamp = (o) => (o.day ? o.day : `${date(o)} – ${part(o)}`.replace(/^(\w+)/, '$1,')).toUpperCase();

  /* ---------- a real Code 39 barcode of the paper's own number ---------- */
  const CH = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ-', BITS = [0x034, 0x121, 0x061, 0x160, 0x031, 0x130, 0x070, 0x025, 0x124, 0x064, 0x109, 0x049, 0x148, 0x019, 0x118, 0x058, 0x00D, 0x10C, 0x04C, 0x01C, 0x103, 0x043, 0x142, 0x013, 0x112, 0x052, 0x007, 0x106, 0x046, 0x016, 0x181, 0x0C1, 0x1C0, 0x091, 0x190, 0x0D0, 0x085];
  A.barcode = (s) => {
    let x = 0, d = '';
    ['*', ...String(s).toUpperCase(), '*'].forEach((c) => { const b = c === '*' ? 0x094 : BITS[CH.indexOf(c)]; if (b == null) return; for (let i = 8; i >= 0; i--) { const w = b >> i & 1 ? 2.5 : 1; if (i % 2 === 0) d += `M${x} 0h${w}v10h-${w}z`; x += w; } x += 1; });
    return `<svg class="bar39" viewBox="0 0 ${x - 1} 10" preserveAspectRatio="none" aria-hidden="true"><path d="${d}"/></svg>`;
  };
  // the serial number in the corner: this paper's own, the same every time it is drawn
  const serial = (o) => { let h = 7; for (const c of (o.ts || 0) + (o.ids || []).join() + o.marks) h = (h * 31 + c.charCodeAt(0)) >>> 0; return 'A' + (10000 + h % 90000) + 'A'; };
  A.coverCode = (p) => serial({ ts: p.start, ids: p.topicIds, marks: p.marks });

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

  /* ---------- Edexcel 9MA0 ---------- */
  const maths = (o) => {
    const T = (x, y, s, h, c, w) => t('ss', x, y, s, h, c, w), B = box;
    const cells = (a, b, n) => { let h = B(a, 16.74, b, 21.44); for (let i = 1; i < n; i++) h += B(a + (b - a) * i / n - 0.17, 16.74, a + (b - a) * i / n + 0.17, 21.44, 'ln'); return h; };
    const li = (y, h) => B(16.35, y - 1.18, 17.45, y - 0.08, 'dot') + T(18.71, y, 2.02, h);
    const total = `The total mark for this paper is ${o.marks}.`, code = o.code;
    return `<div>${B(95.47, 4.93, 100, 5.52, 'blk')}${B(95.47, 135.9, 100, 136.49, 'blk')}
      ${B(16.36, 6.24, 89.83, 64.82, 'bx out')}${T(24.67, 8.1, 1.51, 'Please check the examination details below before entering your candidate information', 'sb')}
      ${B(18.85, 8.97, 87.46, 14.08)}${B(60.15, 8.97, 60.49, 14.08, 'ln')}${T(20.12, 10.79, 1.51, 'Candidate surname')}${T(61.78, 10.79, 1.51, 'Other names')}
      ${T(19.21, 15.91, 1.85, 'Centre Number')}${T(41.24, 15.91, 1.85, 'Candidate Number')}${cells(19.38, 39.66, 5)}${cells(41.34, 58.46, 4)}
      ${T(18.9, 25.42, 3.36, 'Pearson Edexcel Level 3 GCE', 'b')}${B(18.75, 27.39, 87.37, 32.23)}${T(19.58, 31.01, 3.7, esc(date(o)), 'b')}
      ${T(18.89, 36.33, 2.02, `${part(o)} (Time: ${words(o.mins)})`)}
      ${B(18.89, 38.41, 87.36, 54.21, 'bx sq')}${B(51.88, 33.3, 87.37, 38.5, 'bx ref')}${B(62.57, 33.3, 87.4, 38.5, 'gr')}${T(52.65, 35.34, 2.02, 'Paper', 'b')}${T(52.65, 37.69, 2.02, 'reference', 'b')}${T(64.97, 37.74, 4.87, esc(o.paper.ref), 'b w')}
      ${B(81.56, 38.57, 84.42, 41.08, 'lg')}${B(84.42, 38.57, 87.28, 41.08, 'gr')}${B(82.5, 39.3, 83.5, 40.3, 'gd')}${B(85.35, 39.3, 86.35, 40.3, 'wd')}
      ${T(20.26, 42.36, 4.03, 'Mathematics', 'b')}${T(20.26, 45.86, 2.69, 'Advanced', 'b')}${T(20.29, 49.05, 3.02, `PAPER ${o.paper.no}: <span>${esc(o.paper.name)}</span>`, 'b cut', 66)}${o.topic ? T(20.29, 52.3, 2.3, esc(o.topic), 'sb cut', 66) : ''}
      ${B(18.8, 55.78, 76.94, 63.54)}${B(77.95, 55.77, 87.37, 63.53)}${T(19.92, 57.82, 2.02, 'You must have:', 'b')}${T(19.92, 60.17, 2.02, 'Mathematical Formulae and Statistical Tables (Green), calculator')}${T(78.59, 57.98, 1.68, 'Total Marks')}
      ${['Candidates may use any calculator allowed by Pearson regulations.', 'Calculators must not have the facility for symbolic algebra manipulation,', 'differentiation and integration, or have retrievable mathematical formulae', 'stored in them.'].map((l, i) => T(20, [67.17, 69.47, 71.78, 74.3][i], 2.02, l, 'b')).join('')}
      ${T(16.19, 77.77, 2.35, 'Instructions', 'sb')}${li(80.64, 'Use <b>black</b> ink or ball-point pen.')}${li(82.82, 'If pencil is used for diagrams/sketches/graphs it must be dark (HB or B).')}${li(85, '<b>Fill in the boxes</b> at the top of this page with your name,')}${T(18.71, 86.98, 2.02, 'centre number and candidate number.')}
      ${li(89.37, 'Answer <b>all</b> questions and ensure that your answers to parts of questions are')}${T(18.71, 91.35, 2.02, 'clearly labelled.')}${li(93.74, 'Answer the questions in the spaces provided')}${T(18.71, 95.71, 2.02, '– <em>there may be more space than you need.</em>')}
      ${li(98.1, 'You should show sufficient working to make your methods clear. Answers without')}${T(18.71, 100.08, 2.02, 'working may not gain full credit.')}${li(102.6, 'Inexact answers should be given to three significant figures unless otherwise stated.')}
      ${T(16.19, 105.64, 2.35, 'Information', 'sb')}${li(108.5, 'A booklet ‘Mathematical Formulae and Statistical Tables’ is provided.')}${li(110.69, o.n ? `There ${o.n === 1 ? 'is 1 question' : `are ${o.n} questions`} in this question paper. ${total}` : total)}${li(112.88, 'The marks for <b>each</b> question are shown in brackets')}${T(18.71, 114.97, 2.02, '– <em>use this as a guide as to how much time to spend on each question.</em>')}
      ${T(16.19, 118.22, 2.35, 'Advice', 'sb')}${li(121.08, 'Read each question carefully before you start to answer it.')}${li(123.27, 'Try to answer every question.')}${li(125.62, 'Check your answers if you have time at the end.')}
      ${T(82.54, 124.58, 2.02, 'Turn over', 'sb it')}${B(91.89, 123.17, 93.07, 124.54, 'tri')}
      ${T(6.08, 132.55, 3.36, code)}${T(6.08, 134.2, 1.01, whose(o))}${T(6.08, 135.38, 1.01, 'Not published by Pearson.')}
      <div class="bar" style="${at(33.6, 127.4, 33.1, 6.3)}">${A.barcode(code + '01')}</div>${T(33.6, 134.9, 1.6, [...(code + '01' + String((o.n || 0) + 1).padStart(2, '0'))].map((c) => `<span>${c}</span>`).join(''), 'dgt', 33.1)}
      <div class="roundel" style="${at(84.8, 126.9, 5.6, 5.6)}font-size:calc(var(--u)*4.6)">A</div>${t('se', 81.1, 135.38, 3.7, 'Areté', 'ctr', 13)}</div>`;
  };
  BASE.se = 0.8465;

  /* ---------- AQA 7136 ---------- */
  const econ = (o) => {
    const three = o.paper.no === 3, x = three ? 6.67 : 7.16, X1 = three ? 91.5 : 92; let y;
    const T = (a, b, s, h, c, w) => t('ar', a, b, s, h, c, w), H = (h) => { y += 2.23; const r = T(x, y, 2.02, h, 'b'); return r; };
    const P = (h) => { y += 2.2; return T(x, y, 1.848, h); }, L = (h) => { y += 2.2; return T(x - 0.1, y + 0.12, 2.5, '•') + T(x + 1.91, y, 1.848, h); }, C = (h) => { y += 2.19; return T(x + 1.91, y, 1.848, h); }, gap = () => { y += 2.18; return ''; };
    const secs = o.secs && o.secs.length > 1 ? o.secs : null, when = three ? 72.23 : 43.54, ws = three ? 2.52 : 2.2, top = three ? 52.27 : 25;
    y = three ? 74.49 : 45.95;
    const cells = (a, n, w) => Array.from({ length: n }, (_, i) => box(a + i * w, 24.79, a + (i + 1) * w + 0.08, 29.65, 'bx thin')).join('');
    const cand = three ? `${box(6.8, 19.07, 91.37, 46.68, 'bx thin')}${T(9.51, 22.94, 1.848, 'Please write clearly in block capitals.')}${T(9.51, 28.44, 1.848, 'Centre number')}${T(52.41, 28.44, 1.848, 'Candidate number')}${cells(23.38, 5, 4.75)}${cells(69.61, 4, 4.74)}
      ${T(9.51, 35.12, 1.848, 'Surname')}${T(9.51, 39.41, 1.848, 'Forename(s)')}${T(9.51, 43.76, 1.848, 'Candidate signature')}${box(28.02, 35.58, 88.76, 35.68, 'blk')}${box(28.02, 39.87, 88.76, 39.97, 'blk')}${box(28.02, 44.15, 88.76, 44.25, 'blk')}${T(28.02, 46, 1.848, 'I declare this is my own work.')}` : box(7.16, 20, 91.92, 20.16, 'blk');
    const marks = three && secs ? `<table class="exam" style="${at(74.91, 76.64, 16.55)}font-size:calc(var(--u)*1.51)"><tr><th colspan="2">For Examiner’s Use</th></tr><tr><td class="wh">Section</td><td>Mark</td></tr>${secs.map((s) => `<tr><td class="wh">${esc(s)}</td><td></td></tr>`).join('')}<tr><td><b>TOTAL</b></td><td></td></tr></table>` : '';
    // the rules of a paper with a choice of context and essay, in the words of the real one
    const pick = () => (o.choose ? L('In <b>Section A</b>, answer <b>EITHER</b> Context 1 <b>OR</b> Context 2.') + L('In <b>Section B</b>, answer <b>ONE</b> essay.') : '');
    const split = () => (o.secMarks && secs ? L(`There are ${o.secMarks[0]} marks for <b>Section A</b> and ${o.secMarks[1]} marks for <b>Section B</b>.`) : '');
    const PEN = 'Use black ink or black ball-point pen.&nbsp; Pencil should only be used for drawing.', ROUGH = 'Do all rough work in this answer book.&nbsp; Cross through any work that you do not want to be marked.';
    const body = three
      ? H('Materials') + P('For this paper you must have:') + L('a calculator.') + gap() + H('Instructions') + (o.choose ? '' : L('Answer <b>all</b> questions.')) + L(PEN) + pick() + L('Fill in the boxes at the top of this page.') + L('You must answer the questions in the spaces provided.&nbsp; Do not write outside the box around each') + C('page or on blank pages.') + L(ROUGH) + gap() + H('Information') + L(`The maximum mark for this paper is ${o.marks}.`) + L('The marks for questions are shown in brackets.') + split()
      : H('Materials') + P('For this paper you must have:') + L('a calculator.') + gap() + H('Instructions') + L(PEN) + L(`The <b>Paper Reference</b> is ${o.paper.ref}.`) + (pick() || L('Answer <b>all</b> questions.')) + L('You must answer the questions in the spaces provided.&nbsp; Do not write outside the box around each') + C('page or on blank pages.') + L(ROUGH) + gap() + H('Information') + L('The marks for questions are shown in brackets.') + L(`The maximum mark for this paper is ${o.marks}.`) + split();
    const tail = (o.mcq ? L('No deductions will be made for wrong answers.') : '') + (o.advice ? gap() + H('Advice') + L(o.advice) : '');
    return `<div>${t('os', x - 0.2, 17.05, 9.7, 'ARETÉ', 'xb')}${cand}
      ${t('os', x + 0.1, top, 4.54, 'A-level')}${t('os', x + 0.1, top + 6.13, 4.54, 'ECONOMICS', 'sb')}${t('os', x + 0.1, three ? 63.15 : 35.22, 2.52, `${o.paper.no ? `Paper ${o.paper.no}&nbsp; ` : ''}${esc(o.topic || o.paper.name)}`, 'cut', 84)}
      ${box(x, three ? 67.41 : 38.72, X1, three ? 67.91 : 39.23, 'blk')}
      <div class="os when" style="${at(x, when - BASE.os * ws, X1 - x)}font-size:calc(var(--u)*${ws})"><span>${esc(date(o))}</span><span>${part(o)}</span><span>Time allowed: ${words(o.mins)}</span></div>
      ${body}${tail}${marks}
      ${box(x, three ? 130.01 : 128.06, X1, three ? 130.11 : 128.16, 'blk')}
      ${three ? `<div class="bar" style="${at(7.58, 132.5, 32, 4.1)}">${A.barcode(o.code)}</div>${t('ar', 7.58, 138.2, 1.6, [...o.code].map((c) => `<span>${c}</span>`).join(''), 'dgt', 32)}` : ''}
      ${T(three ? 45 : 8.61, 138.85, 1.17, whose(o) + ' Not published by AQA.')}${t('os', three ? 80.99 : 82.02, 138.48, 3.37, esc(o.paper.ref), 'sb')}</div>`;
  };

  /* ---------- Eduqas A500U ---------- */
  const BOOK = '<svg viewBox="0 0 70 38" aria-hidden="true"><path d="M2 8c12-1 24 5 32 17 0-2 1-5 2-7C44 9 54 3 68 1v24c-14-1-25 3-34 12C25 29 14 25 2 26z"/><path d="M38 17C46 9 56 5 68 4M39 21c8-7 17-10 29-11" stroke="#fff" stroke-width="1.6" fill="none"/></svg>';
  const cs = (o) => {
    const T = (a, b, s, h, c, w) => t('ar', a, b, s, h, c, w), sub = o.topic || o.paper.name;
    // the component's name runs over two lines on the real paper; a wide one is wrapped by the browser, so what follows is placed under it
    const day = stamp(o);
    return `<div>${box(95.84, 2.71, 97.74, 11.47, 'blk')}
      <div class="lg1" style="${at(14.9, 20.9, 6.2, 3.7)}">${BOOK}</div>${t('os', 10.4, 29.4, 4.3, 'areté', 'sb')}${T(10.6, 32.6, 1.5, 'Practice paper', 'b')}
      ${T(24.26, 24.57, 2.69, 'GCE A LEVEL', 'b')}${T(24.26, 31.96, 2.69, esc(o.paper.ref))}
      <div class="bar" style="${at(50.9, 27.6, 17.9, 1.25)}">${A.barcode(o.code)}</div>${T(50.9, 29.99, 1.11, esc(o.code), 'ctr', 17.9)}
      <div class="lg1" style="${at(83.2, 20.6, 7.2, 4.3)}">${BOOK}</div>${t('os', 74.6, 30.4, 5.6, 'areté', 'sb')}
      <div class="ar b day" style="${at(23.26, 36.8, 0, 3.55)}font-size:calc(var(--u)*2.35)">${esc(day)}</div>
      ${T(24.26, 44.39, 2.69, `COMPUTER SCIENCE – A level component ${o.paper.no}`, 'b')}
      <div class="ar name" style="${at(24.26, 45.05, 58)}font-size:calc(var(--u)*2.35)"><b>${esc(sub)}</b><p>${words(o.mins)}</p>${o.extra ? `<p>${esc(o.extra)}</p>` : ''}</div>
      ${T(9.58, 97.26, 1.848, 'ADDITIONAL MATERIALS', 'b')}${T(9.58, 100.79, 1.848, 'None.')}
      ${T(9.58, 106.84, 1.848, 'INSTRUCTIONS TO CANDIDATES', 'b')}${T(9.58, 109.86, 1.848, 'Use black ink or black ball-point pen.')}${T(9.58, 112.55, 1.848, 'Answer <b>all</b> questions.')}${T(9.58, 115.24, 1.848, 'Write your answers in the space under each question.')}
      ${T(9.58, 121.28, 1.848, 'INFORMATION FOR CANDIDATES', 'b')}${T(9.58, 124.64, 1.848, 'The number of marks is given in brackets at the end of each question or part-question; you are')}${T(9.58, 126.66, 1.848, 'advised to divide your time accordingly.')}${T(9.58, 129.35, 1.848, `The total number of marks available is ${o.marks}.`)}${T(9.58, 132.03, 1.848, 'You are reminded of the need for good English and orderly, clear presentation in your answers.')}
      ${T(30, 136.55, 1.01, whose(o) + ' Not published by WJEC.', 'ctr', 40)}${T(77.98, 136.55, 1.01, `(${esc(o.code)})`)}</div>`;
  };

  /* ---------- the real front page ----------
     Page 1 of the board's own paper, logo, serial number and barcode included, without the lines that change: date, time, marks and
     number of questions. Those are written over it here. The pages are private files (docs/private-files.md), so they only come after
     you sign in; until then the covers above stand in for them. k: a small shift where one paper's page sits lower than its sister's */
  const small = (o, x, y, board, cls, w) => t('ar', x, y, 0.9, `${whose(o)} Not published by ${board}.`, cls, w);
  const mathsReal = (o) => {
    const T = (x, y, s, h, c) => t('ss', x, y, s, h, c), q = o.n === 1 ? 'is 1 question' : `are ${o.n} questions`;
    const count = o.paper.no === 1 ? `${o.n ? `There ${q} in this question paper. ` : ''}The total mark for this paper is ${o.marks}.` : `The total mark for this part of the examination is ${o.marks}.${o.n ? ` There ${q}.` : ''}`;
    return `${T(19.58, 30.97, 3.7, esc(date(o)), 'b')}${T(18.89, 36.33, 2.02, o.paper.no === 1 ? `${part(o)} (Time: ${words(o.mins)})` : part(o))}${T(18.71, o.paper.no === 32 ? 110.9 : o.paper.no === 1 ? 110.5 : 110.78, 2.02, count)}${small(o, 6.08, 136.9, 'Pearson')}`;
  };
  const econReal = (o) => {
    const three = o.paper.no === 3, k = o.paper.no === 1 ? 0.44 : 0, T = (x, y, h, c) => t('ar', x, y, 1.848, h, c), L = (y, h) => t('ar', 7.06, y + 0.12, 2.5, '•') + T(9.07, y, h);
    const row = (x, y, s, r) => `<div class="os when" style="${at(x, y - BASE.os * s, r - x)}font-size:calc(var(--u)*${s})"><span>${esc(date(o))}</span><span>${part(o)}</span><span>Time allowed: ${words(o.mins)}</span></div>`;
    if (three) return row(6.67, 72.22, 2.52, 91.69) + T(8.58, 113.8, `The maximum mark for this paper is ${o.marks}.`) + small(o, 53.56, 140, 'AQA');
    // a full paper has the real choice of context and essay; a shorter one says to answer everything
    const rules = o.choose ? L(68.33 + k, 'In <b>Section A</b>, answer <b>EITHER</b> Context 1 <b>OR</b> Context 2.') + L(70.57 + k, 'In <b>Section B</b>, answer <b>ONE</b> essay.') : L(68.33 + k, 'Answer <b>all</b> questions.');
    const y = o.choose ? 75.04 + k : 72.8 + k;
    return row(7.16, 43.57 + k, 2.2, 91.2) + rules + t('ar', 7.16, y, 2.02, 'Information', 'b') + L(y + 2.17, 'The marks for questions are shown in brackets.') + L(y + 4.35, `The maximum mark for this paper is ${o.marks}.`)
      + (o.choose ? L(y + 6.52, 'There are 40 marks for <b>Section A</b> and 40 marks for <b>Section B</b>.') + t('ar', 7.16, y + 11.03, 2.02, 'Advice', 'b') + L(y + 13.21, 'You are advised to spend 1 hour on <b>Section A</b> and 1 hour on <b>Section B</b>.') : '') + small(o, o.paper.no === 1 ? 9.56 : 8.61, 140, 'AQA');
  };
  const csReal = (o) => {
    const two = o.paper.no === 2, day = stamp(o);
    return `<div class="ar b day" style="${at(23.26, two ? 38.77 : 36.8, 0, 3.55)}font-size:calc(var(--u)*2.35)">${esc(day)}</div>${t('ar', 24.26, two ? 56.45 : 51.46, 2.35, words(o.mins))}
      ${t('ar', 9.58, two ? 129.27 : 128.93, 1.848, `The total number of marks available is ${o.marks}.`)}${small(o, 30, 138, 'WJEC', 'ctr', 40)}`;
  };

  const DRAW = { maths, econ, cs }, REAL = { maths: mathsReal, econ: econReal, cs: csReal };
  const FILE = { maths: (n) => `edexcel-9ma0-${n < 3 ? '0' + n : n === 32 ? '32' : '31'}`, econ: (n) => `aqa-7136-${n}`, cs: (n) => `eduqas-a500u${n}0-1` };
  // a private picture as an address an <img> can use, or '' while it isn't here
  const urls = {};
  A.signedPicture = (name) => { const s = A.signedFile && A.signedFile(name); if (!s) return ''; const u = urls[name]; if (u && u.s === s) return u.u; return (urls[name] = { s, u: URL.createObjectURL(new Blob([s], { type: 'image/svg+xml' })) }).u; };
  /* o: sid, topicIds, topic (the line that says what this paper is on), paper (ref, no, name; worked out from the topics if missing),
     mins, marks, ts or day (a past paper's own date, in words), n (questions), secs, secMarks, choose, mcq, advice, code, extra, card (a picture of the paper, hidden from screen readers) */
  A.examCover = (o) => {
    const f = DRAW[o.sid]; if (!f) return '';
    o = Object.assign({ ts: Date.now() }, o); o.paper = Object.assign(A.realPaper(o.sid, o.topicIds), o.paper); o.code = o.code || serial(o);
    const pic = A.signedPicture(`covers/${FILE[o.sid](o.paper.no)}.svg`), say = o.card ? ' aria-hidden="true"' : ' aria-label="Front cover"';
    return pic ? `<section class="xc xr xc-${o.sid}"${say}><img src="${pic}" alt="" draggable="false"><div>${REAL[o.sid](o)}</div></section>` : `<section class="xc xc-${o.sid}"${say}>${f(o)}</section>`;
  };
  // the cover of a paper from the bank, a mock or an unseen paper
  A.paperCover = (p, more) => {
    const own = (A.unseen && A.unseen.cover(p)) || null, mock = A.paperIsMock(p), ids = p.topicIds && p.topicIds.length ? p.topicIds : [p.topicId], o = { sid: p.subjectId, topicIds: ids, mins: Math.round(p.limit / 60000), marks: p.marks, ts: p.start, code: A.coverCode(p) };
    if (own) Object.assign(o, A.unseen.front(p)); // never its topics: they would give it away
    else if (mock) { o.topic = A.paperMockName(p); if (p.subjectId === 'cs') { o.extra = o.topic; o.topic = ''; } }
    else o.topic = p.sub && ids.length === 1 ? p.sub : ids.length === 1 ? A.bareTopic(ids[0]) : p.subjectId === 'maths' ? ids.length <= 3 ? ids.map(A.bareTopic).join(', ') : ids.length + ' topics' : '';
    return A.examCover(Object.assign(o, more));
  };
  // the real paper a paper in progress stands for
  A.paperOf = (p) => { const own = A.unseen && A.unseen.cover(p) ? A.unseen.front(p) : null, ids = p.topicIds && p.topicIds.length ? p.topicIds : [p.topicId]; return Object.assign(A.realPaper(p.subjectId, own && own.topicIds || ids), own && own.paper); };
  A.bareTopic = (id) => (((A.topic(id) || {}).topic || {}).name || '').replace(/^[\d.]+\s+/, '');
})();

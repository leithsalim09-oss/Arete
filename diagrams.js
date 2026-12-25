/* Draws what a question describes: maths in plain text, economics diagrams, logic circuits, code blocks.
   Claude writes a few lines of description. Areté draws it the same way every time. */
(function () {
  const A = window.A;
  const esc = A.esc;

  /* ---------- plain-text maths to readable HTML ----------
     Questions are stored as plain text (x^2, sqrt(x), C(7,3), 3 x 4). This turns them into clean maths:
     superscripts that never swallow a full stop, real minus signs, a times sign, stacked binomials.
     The full list of conventions is in docs/question-format.md. */
  const BINOM = (n, r) => `<span class="binom" aria-label="${n} choose ${r}"><span>${n}</span><span>${r}</span></span>`;
  const FRAC = (a, b) => `<span class="frac"><span>${a}</span><span>${b}</span></span>`;
  const ROOT = (x) => `<span class="sqrt"><span class="surd">√</span><span class="rad">${x}</span></span>`;
  // integral and sum signs with limits: upper over lower to the right of ∫, above and below Σ
  const INT = (lo, hi) => `<span class="int"><span class="isym">∫</span>${lo || hi ? `<span class="lims"><span>${hi}</span><span>${lo}</span></span>` : ''}</span>`;
  const SUM = (lo, hi) => `<span class="sumop"><span>${hi === "inf" ? "∞" : hi}</span><span class="ssym">Σ</span><span>${lo}</span></span>`;
  // the limits after an evaluated bracket: [x^3/3 - 2x] from 0 to 3
  const LIMS = (lo, hi) => `<span class="lims ev"><span>${hi}</span><span>${lo}</span></span>`;
  // Greek letters written as words. "sigma notation" is the topic name, so it stays a word.
  const GREEK = { pi: 'π', theta: 'θ', alpha: 'α', beta: 'β', mu: 'μ', sigma: 'σ', lambda: 'λ', phi: 'φ', Phi: 'Φ', rho: 'ρ', delta: 'δ', Delta: 'Δ' };
  const L = 'A-Za-zΑ-ω'; // letters, Greek included
  // a pair of brackets with up to four levels of brackets inside: (x), (sqrt(x)(1 + sqrt(x))), ((2x - 3)(x + 2)^2)
  let G = '\\([^()]*\\)';
  for (let i = 0; i < 4; i++) G = `\\((?:[^()]|${G})*\\)`;
  // one term of a fraction: 3, 0.5, x, 2x, x^2, 3x^2, e followed by a power already turned into a token
  const TERM = `(?:\\d{1,5}(?:\\.\\d+)?[${L}]?|[${L}])(?:\\^-?\\d+|\\^[${L}]|\\u0002\\d+\\u0003)?`;
  // a function of one term: sin x, cos 2x, sin^2 x, ln(x), tan(3x)
  const FN = `(?:sin|cos|tan|sec|cosec|cot|ln|log)(?:\\^-?\\d+)? ?(?:\\d*[${L}](?![${L}])|${G})`;
  // a fraction side: a function, a root, brackets with an optional number or letter in front and a power after
  // (2(x + 1), n(n + 1)(2n + 1), (3x - 1)^4), a differential (dx, as in dx/sqrt(x)) or one term
  const ATOM = `(?:${FN}|\\d*(?:sqrt|√)(?:${G}|\\d+|[${L}])|\\d*[${L}]?(?:${G})+(?:\\^-?\\d+|\\u0002\\d+\\u0003)?|d[${L}](?![${L}(])|${TERM})`;
  const FRAC_RE = new RegExp(`(^|[^\\w.)/^√\\u0003${L}])(${ATOM}) ?\\/ ?(${ATOM})(?![\\w(/^\\u0002${L}]|\\.\\d)`, 'g');
  // index of the bracket that closes the one at i, or -1
  const close = (s, i) => { for (let d = 0, j = i; j < s.length; j++) { if (s[j] === '(') d++; else if (s[j] === ')' && --d === 0) return j; } return -1; };
  const unwrap = (s) => (s[0] === '(' && close(s, 0) === s.length - 1 ? s.slice(1, -1) : s);
  const gcd = (a, b) => (b ? gcd(b, a % b) : a);
  // a limit: 0, -1, 2pi, π/2, ln 2, e^2
  // a limit: ln(2), sqrt(2) and e^(2) keep their bracket, then a short word like 3, pi/4, ln 2
  const LIM = '((?:ln )?(?:[^\\s()]{0,8}\\([^\\s()]{1,8}\\)|[^\\s]{1,12}?))';
  const INT_WORDS = new RegExp(`(?:\\bthe )?\\b[Ii]ntegral from ${LIM} to ${LIM} of `, 'g');
  const SUM_WORDS = new RegExp(`(?:\\bthe )?\\b[Ss]um from ([a-z] ?= ?[^\\s]{1,6}) to ([^\\s]{1,8}) of `, 'g');
  // int_0^1, \int_0^(pi/2), ∫_{1}^{4}, sum_(r=1)^n
  const SCRIPT = '(\\([^()]*(?:\\([^()]*\\)[^()]*)*\\)|\\{[^}]*\\}|[^\\s^]+?)';
  const OP_SCRIPTS = new RegExp(`(?:\\\\int|\\bint|∫|\\\\sum|\\bsum|Σ)_${SCRIPT}\\^${SCRIPT}(?:\\s+|$)`, 'g');
  const unbrace = (s) => (/^\{.*\}$/.test(s) ? s.slice(1, -1) : unwrap(s));
  // sqrt(...), √(...), √3, √x: the bracket becomes the bar over the root
  const roots = (t, inSup, tok, keep) => {
    let out = '', i = 0;
    for (;;) {
      const m = /(?:\bsqrt|√)(?=\(|\d|[A-Za-zΑ-ω]|\u0002)/g;
      m.lastIndex = i;
      const r = m.exec(t);
      if (!r) return out + t.slice(i);
      const s = r.index + r[0].length;
      let inner, end;
      if (t[s] === '(') { end = close(t, s); if (end < 0) return out + t.slice(i); inner = t.slice(s + 1, end); end++; }
      else { const n = /^(?:\d+(?:\.\d+)?|[A-Za-zΑ-ω]|\u0002\d+\u0003)/.exec(t.slice(s)); inner = n[0]; end = s + inner.length; }
      out += t.slice(i, r.index) + keep(ROOT(render(inner, inSup, tok)));
      i = end;
    }
  };
  // brackets around something tall (a stacked fraction, a root over one, a sum) grow to fit it
  const TALL = /class="(?:frac|binom|sumop)"/;
  const growBrackets = (t, tok) => {
    const PAIR = { '(': ')', '[': ']' }, HIDE = { '(': '\u0010', ')': '\u0011', '[': '\u0012', ']': '\u0013' }, BIG = { '(': '\u0014', ')': '\u0015', '[': '\u0016', ']': '\u0017' };
    const deep = (h, n = 0) => TALL.test(h) || (n < 6 && (h.match(/\u0002\d+\u0003/g) || []).some((k) => deep(tok[+k.slice(1, -1)] || '', n + 1)));
    const tall = (s) => /[\u0014-\u0017]/.test(s) || deep(s);
    for (let prev = ''; prev !== t;) {
      prev = t;
      t = t.replace(/([(\[])([^()[\]]*)([)\]])/g, (m, o, x, c) => (PAIR[o] !== c ? m : (tall(x) ? BIG : HIDE)[o] + x + (tall(x) ? BIG : HIDE)[c]));
    }
    return t.replace(/[\u0010-\u0013]/g, (c) => '()[]'[c.charCodeAt(0) - 0x10]).replace(/[\u0014-\u0017]/g, (c) => `<span class="bigp">${'()[]'[c.charCodeAt(0) - 0x14]}</span>`);
  };
  // tok is shared with the inner calls for fraction sides, so a power already set aside on one side (e^(2x)) is put back
  const render = (t, inSup, tok = []) => {
    const keep = (h) => '\u0002' + (tok.push(h) - 1) + '\u0003';
    t = t.replace(/\bdtheta\b/g, 'dθ');
    // whole runs of letters, so 2theta and 2pi work too
    t = t.replace(/[A-Za-z]+(?!\s+notation)/g, (w) => GREEK[w] || w);
    // integrals and sums with limits, in words or with _ and ^: "the integral from 1 to 4 of", int_0^1, sum_(r=1)^n
    // \u0001 after the sign becomes a word joiner, so what follows stays on its line (spacing comes from CSS)
    t = t.replace(INT_WORDS, (m, a, b) => keep(INT(render(a, true, tok), render(b, true, tok))) + '\u0001')
      .replace(SUM_WORDS, (m, a, b) => keep(SUM(render(a, true, tok), render(b, true, tok))) + '\u0001')
      .replace(OP_SCRIPTS, (m, a, b) => keep((/sum|Σ/.test(m) ? SUM : INT)(render(unbrace(a), true, tok), render(unbrace(b), true, tok))) + '\u0001')
      .replace(/(?:\\int\b|∫) ?/g, () => keep(INT('', '')) + '\u0001')
      // an evaluated bracket: [2 ln(1 + u)] from 1 to 2
      .replace(new RegExp(`\\] ?from ${LIM} to ${LIM}(?=[\\s,.;:)]|$)`, 'g'), (m, a, b, off, s) => (s.lastIndexOf('[', off) < 0 ? m : ']' + keep(LIMS(render(a, true, tok), render(b, true, tok)))));
    // vectors between two points: vec(AB) is AB with an arrow over it, as on the paper
    t = t.replace(/(?<![a-z])vec\(([A-Z]{1,2})\)/g, (m, v) => keep(`<span class="vec">${v}</span>`));
    // binomial coefficients: C(7,3), 7C3, nCr, (7 choose 3)
    t = t.replace(/\bC\(\s*(\d+|[a-z])\s*,\s*(\d+|[a-z])\s*\)/g, (m, n, r) => keep(BINOM(n, r)))
      .replace(/\b(\d+|n)C(\d+|r)\b/g, (m, n, r) => keep(BINOM(n, r)))
      .replace(/\(\s*(\d+|n)\s+choose\s+(\d+|r)\s*\)/g, (m, n, r) => keep(BINOM(n, r)));
    // fractional powers written without brackets: (1 + 2x)^-1/2 is (1 + 2x) to the power -1/2, not (1 + 2x)^-1 over 2.
    // A negative fraction is always a power. A positive one only when it is a proper fraction in lowest terms
    // (x^1/2, x^2/3, x^3/4), because x^2/2, x^4/4 or x^2/4 in an integral or a log means x squared over 2 or 4.
    t = t.replace(/\^-(\d+)\/(\d+)(?!\d|\.\d)/g, (m, a, b) => keep('<sup>−' + a + '/' + b + '</sup>'))
      .replace(/\^(\d+)\/(\d+)(?!\d|\.\d)/g, (m, a, b) => (+a < +b && gcd(+a, +b) === 1 ? keep('<sup>' + a + '/' + b + '</sup>') : m));
    // bracketed powers are read as written, with a slash kept flat inside them: x^(n+1), x^{n+1}, x^(3/2)
    t = t.replace(/\^\(([^()]+)\)|\^\{([^}]+)\}/g, (m, a, b) => keep('<sup>' + render(a || b, true) + '</sup>'));
    // e^2x and e^-3x are e to the power 2x: exponentials are written that way far more often than e squared times x
    t = t.replace(/(^|[^\w])e\^(-?\d*(?:\.\d+)?[A-Za-z]?)(?![A-Za-z(])/g, (m, p, e) => (e && e !== '-' ? p + 'e' + keep('<sup>' + render(e, true) + '</sup>') : m));
    // derivatives stack: dy/dx, d^2y/dx^2, d/dx
    t = t.replace(/(^|[^\w])d(\^2)?([A-Za-z]?)\/d([A-Za-z])(\^2)?(?![\w])/g, (m, p, n2, y, x, d2) => p + keep(FRAC('d' + (n2 ? '<sup>2</sup>' : '') + y, 'd' + x + (d2 ? '<sup>2</sup>' : ''))));
    // spaces just inside brackets are dropped: ln( sin x ) is ln(sin x)
    t = t.replace(/\(\s+/g, '(').replace(/\s+\)/g, ')');
    // fractions stack: 1/2, x/(x^2 + 1), (x - μ)/σ, 3x^2/2, 1/(sqrt(x)(1 + sqrt(x))), n(n + 1)/2, dx/sqrt(x).
    // Years (2008/09), m/s and labels like I/O or A/B stay as written.
    if (!inSup) {
      t = t.replace(FRAC_RE, (m, p, a, b) => (/^\d{4}$/.test(a) || (a === 'm' && b === 's') || /^[A-Z]$/.test(a) && /^[A-Z]$/.test(b) ? m : p + keep(FRAC(render(unwrap(a), false, tok), render(unwrap(b), false, tok)))));
    }
    t = roots(t, inSup, tok, keep);
    // other powers: x^2, x^-1, x^1.5, x^n, 2^n. A full stop after a power ends the sentence. x^2y is x squared times y.
    t = t.replace(/\^(-?\d+(?:\.\d+)?|-?[A-Za-zΑ-ω])(?![\d])/g, (m, e) => keep('<sup>' + render(e, true) + '</sup>'));
    t = t.replace(/\blog_([A-Za-z0-9]+)/g, 'log<sub>$1</sub>')
      .replace(/_\(([^)]+)\)/g, '<sub>$1</sub>').replace(/(^|[^A-Za-z])_([A-Za-z0-9]+)/g, '$1<sub>$2</sub>').replace(/([A-Za-z])_([0-9]+)/g, '$1<sub>$2</sub>')
      // u_n+1 and u_n-1 with no spaces are the next and previous terms, u with subscript n+1
      .replace(/(^|[^A-Za-z])([A-Za-z])_([a-z])([+-]\d+)(?=[\s=,.;:)]|$)/g, '$1$2<sub>$3$4</sub>')
      // S_n, u_n, a_r: a single letter with a single letter subscript (not a word like total_cost)
      .replace(/(^|[^A-Za-z])([A-Za-z])_([A-Za-z])(?![A-Za-z])/g, '$1$2<sub>$3</sub>')
      // S_inf, S_infinity
      .replace(/([A-Za-z])_inf(?:inity)?\b/g, '$1<sub>∞</sub>');
    t = t.replace(/&lt;=/g, '≤').replace(/&gt;=/g, '≥').replace(/!=/g, '≠');
    t = t.replace(/\+\/-/g, '±').replace(/-&gt;/g, '→');
    // multiplication: "3 x 4", "3 x (x^2 term)", "x x (...)" and "3 * 4" become ×. The letter x is only a times sign
    // with spaces on both sides, a number, bracket or single letter before it, and a number, bracket or letter after it.
    t = t.replace(/(\d|\)|\u0003|(?:^|[^A-Za-z&;])[A-Za-zθπ]) x (?=[\d(√θπ\u0002]|[A-Za-z](?![A-Za-z]))/g, '$1 × ')
      .replace(/ \* /g, ' × ').replace(/(\d)\*(?=\d)/g, '$1×');
    // minus signs: a hyphen used as minus becomes −, a hyphen inside a word (supply-side, x-axis) stays
    t = t.replace(/ - /g, ' − ')
      .replace(/(^|[\s(\[=,>:])-(?=[\d.(√\u0002A-Za-zΑ-ω])/g, '$1−')
      .replace(/\b(\d{4})-(\d{2,4})\b/g, '$1&#8209;$2') // year ranges keep a hyphen
      .replace(/(\d|\)|\u0003)-(?=[\d(A-Za-z√\u0002Α-ω])/g, '$1−')
      // 2x-3, (n-1), x-y: a single letter, not part of a word, minus a number, bracket or single letter
      .replace(/(^|[^A-Za-z&;Α-ω])([A-Za-z])-(?=\d|\(|\u0002|[A-Za-zΑ-ω](?![A-Za-z]))/g, '$1$2−')
      .replace(/&#8209;/g, '-');
    // dx stays on the line of what it follows, and a line never starts with = or an operator
    t = t.replace(/([)\u0003\w]) (d[A-Za-z])(?![A-Za-z])/g, '$1&nbsp;$2').replace(/ ([=≤≥≠<>+−×]|&lt;|&gt;) /g, '&nbsp;$1 ');
    // keep ∫ with what follows it, and a fraction with the dx after it, on one line
    t = t.replace(/(\u0002\d+\u0003)\u0001(\u0002\d+\u0003|[^\s\u0002]+)/g, (m, a, b) => keep('<span class="nw">' + a + b + '</span>'))
      .replace(/(\u0002\d+\u0003)(?: |&nbsp;)(d[A-Za-z])(?![A-Za-z])/g, (m, a, d) => keep('<span class="nw">' + a + '&nbsp;' + d + '</span>'));
    t = growBrackets(t, tok).replace(/\u0001/g, '\u2060');
    for (let i = 0; i < 6 && /\u0002/.test(t); i++) t = t.replace(/\u0002(\d+)\u0003/g, (m, i) => (tok[+i] != null ? tok[+i] : ''));
    return t;
  };
  // Value tables written as text rows, "x | 1 | 1.5 | 2" then "y | 0.5 | 0.8 | 1.1", show as a real table
  const TROW = /^(?![^|]*\([^)|]*\|)[^|\n]{1,14} \| .*\|/;
  A.mathHtml = (s) => {
    const lines = String(s == null ? '' : s).split('\n');
    if (!lines.some((l) => TROW.test(l))) return render(esc(s));
    const out = [];
    for (let i = 0; i < lines.length;) {
      if (!TROW.test(lines[i])) { out.push(render(esc(lines[i]))); i++; continue; }
      let rows = '';
      for (; i < lines.length && TROW.test(lines[i]); i++) {
        rows += '<tr>' + lines[i].split('|').map((c, j) => (j ? '<td>' : '<th>') + render(esc(c.trim())) + (j ? '</td>' : '</th>')).join('') + '</tr>';
      }
      out.push('<table class="qtab">' + rows + '</table>');
    }
    return out.join('\n');
  };
  // "(2 marks)" at the end of a question or part: the marks are already shown in a badge, so drop the text
  // and a bare "(6)" after the end of a sentence, or "[6]" anywhere at the end, as on exam papers
  A.stripMarks = (s) => String(s == null ? '' : s).replace(/\s*[([]\s*\d+\s*marks?\s*[)\]]\s*\.?\s*$/i, '').replace(/([.?!])\s*[([]\d{1,2}[)\]]\s*$/, '$1').replace(/\s+\[\d{1,2}\]\s*$/, '');

  /* ---------- sanitise an SVG that Claude wrote by hand ---------- */
  const cleanSvg = (s) => String(s || '').replace(/<script[\s\S]*?<\/script>/gi, '').replace(/<foreignObject[\s\S]*?<\/foreignObject>/gi, '').replace(/\son[a-z]+\s*=\s*("[^"]*"|'[^']*'|[^\s>]+)/gi, '').replace(/javascript:/gi, '');

  const sub = (label) => esc(label).replace(/([A-Za-z])(\d)$/, '$1<tspan baseline-shift="sub" font-size="9">$2</tspan>');

  /* ---------- economics: curves, points, guides, shifts ---------- */
  const X = (x) => 56 + x * 2.9;
  const Y = (y) => 246 - y * 2.2;
  const inter = (a, b) => {
    const m1 = (a[1][1] - a[0][1]) / (a[1][0] - a[0][0] || 1e-9), m2 = (b[1][1] - b[0][1]) / (b[1][0] - b[0][0] || 1e-9);
    const c1 = a[0][1] - m1 * a[0][0], c2 = b[0][1] - m2 * b[0][0];
    if (a[1][0] === a[0][0]) return [a[0][0], m2 * a[0][0] + c2];
    if (b[1][0] === b[0][0]) return [b[0][0], m1 * b[0][0] + c1];
    const x = (c2 - c1) / (m1 - m2);
    return [x, m1 * x + c1];
  };
  const axes = (s) => {
    const F = 'font-family="Inter, sans-serif"';
    let o = `<svg viewBox="0 0 380 290" role="img" aria-label="${esc(s.alt || 'Diagram')}"><defs><marker id="dah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#B9ADFF"/></marker></defs>`;
    o += '<line x1="56" y1="246" x2="56" y2="14" stroke="#8DA3AB" stroke-width="1.5"/><line x1="56" y1="246" x2="360" y2="246" stroke="#8DA3AB" stroke-width="1.5"/>';
    o += `<text x="12" y="130" fill="#8DA3AB" font-size="12" ${F} transform="rotate(-90 12 130)" text-anchor="middle">${esc(s.yLabel || '')}</text><text x="208" y="276" fill="#8DA3AB" font-size="12" ${F} text-anchor="middle">${esc(s.xLabel || '')}</text>`;
    const by = {};
    (s.curves || []).forEach((c) => {
      if (!c || !Array.isArray(c.pts) || c.pts.length < 2) return;
      by[c.id] = c.pts;
      const p = c.pts, col = c.color || '#E7EEF0';
      o += `<line x1="${X(p[0][0])}" y1="${Y(p[0][1])}" x2="${X(p[1][0])}" y2="${Y(p[1][1])}" stroke="${esc(col)}" stroke-width="2.4" stroke-linecap="round"${c.dashed ? ' stroke-dasharray="5 4"' : ''}/>`;
      o += `<text x="${X(p[1][0]) + (c.dx == null ? 6 : c.dx)}" y="${Y(p[1][1]) + (c.dy == null ? 4 : c.dy)}" fill="${esc(col)}" font-size="13" ${F}>${sub(c.label || c.id)}</text>`;
    });
    (s.shifts || []).forEach((h) => {
      const a = by[h.from], b = by[h.to]; if (!a || !b) return;
      const t = h.at == null ? 0.6 : h.at, pt = (l) => [l[0][0] + (l[1][0] - l[0][0]) * t, l[0][1] + (l[1][1] - l[0][1]) * t], f = pt(a), g = pt(b);
      o += `<line x1="${X(f[0])}" y1="${Y(f[1])}" x2="${X(g[0]) - 4}" y2="${Y(g[1])}" stroke="#B9ADFF" stroke-width="1.6" marker-end="url(#dah)"/>`;
    });
    (s.points || []).forEach((p) => {
      const at = p.intersect ? (by[p.intersect[0]] && by[p.intersect[1]] ? inter(by[p.intersect[0]], by[p.intersect[1]]) : null) : p.at;
      if (!at) return;
      const x = X(at[0]), y = Y(at[1]);
      if (p.guides) {
        o += `<line x1="56" y1="${y}" x2="${x}" y2="${y}" stroke="#8DA3AB" stroke-dasharray="3 3"/><line x1="${x}" y1="246" x2="${x}" y2="${y}" stroke="#8DA3AB" stroke-dasharray="3 3"/>`;
        if (p.yTick) o += `<text x="50" y="${y + 4}" fill="#E7EEF0" font-size="12" text-anchor="end" ${F}>${sub(p.yTick)}</text>`;
        if (p.xTick) o += `<text x="${x}" y="260" fill="#E7EEF0" font-size="12" text-anchor="middle" ${F}>${sub(p.xTick)}</text>`;
      }
      o += `<circle cx="${x}" cy="${y}" r="4.5" fill="#F0A89F"/>${p.label ? `<text x="${x + 8}" y="${y - 8}" fill="#F7D6CF" font-size="13" font-weight="600" ${F}>${sub(p.label)}</text>` : ''}`;
    });
    return o + '</svg>';
  };

  /* ---------- computer science: logic circuit ---------- */
  const logic = (s) => {
    const W = { AND: 38, OR: 38, NOT: 36 }, pos = {};
    let o = `<svg viewBox="0 0 420 220" role="img" aria-label="${esc(s.alt || 'Logic circuit')}">`;
    (s.inputs || []).forEach((n) => { pos[n.id] = { out: [40, n.y] }; o += `<text x="14" y="${n.y + 5}" fill="#E7EEF0" font-size="14" font-family="IBM Plex Mono, monospace">${esc(n.id)}</text>`; });
    const gates = {};
    (s.gates || []).forEach((g) => { if (!W[g.type]) return; gates[g.id] = g; g.ins = g.type === 'NOT' ? [[g.x, g.y + 20]] : [[g.x, g.y + 12], [g.x, g.y + 28]]; g.out = [g.x + W[g.type], g.y + 20]; });
    const src = (id) => (pos[id] ? pos[id].out : gates[id] ? gates[id].out : null);
    const wire = (a, b) => { const mx = (a[0] + b[0]) / 2; return `<path d="M${a[0]} ${a[1]} H${mx} V${b[1]} H${b[0]}" fill="none" stroke="#8DA3AB" stroke-width="1.6"/>`; };
    Object.keys(gates).forEach((k) => { const g = gates[k]; (g.from || []).forEach((id, i) => { const a = src(id); if (a && g.ins[i]) o += wire(a, g.ins[i]); }); });
    Object.keys(gates).forEach((k) => {
      const g = gates[k], t = `translate(${g.x},${g.y})`, st = 'fill="rgba(247,214,207,0.08)" stroke="#F7D6CF" stroke-width="1.8"';
      if (g.type === 'AND') o += `<path transform="${t}" d="M0 0 H18 A20 20 0 0 1 18 40 H0 Z" ${st}/>`;
      else if (g.type === 'OR') o += `<path transform="${t}" d="M0 0 Q22 0 38 20 Q22 40 0 40 Q12 20 0 0 Z" ${st}/>`;
      else o += `<path transform="${t}" d="M0 0 L28 20 L0 40 Z" ${st}/><circle transform="${t}" cx="32" cy="20" r="4" ${st}/>`;
      o += `<text x="${g.x + (g.type === 'NOT' ? 3 : 12)}" y="${g.y + 24}" fill="#8DA3AB" font-size="8" font-family="IBM Plex Mono, monospace" letter-spacing="0.3">${g.type}</text>`;
    });
    const og = s.output && gates[s.output.from];
    if (og) o += `<line x1="${og.out[0]}" y1="${og.out[1]}" x2="${og.out[0] + 50}" y2="${og.out[1]}" stroke="#8DA3AB" stroke-width="1.6"/><text x="${og.out[0] + 58}" y="${og.out[1] + 5}" fill="#F0A89F" font-size="15" font-weight="600" font-family="IBM Plex Mono, monospace">${esc(s.output.label || 'Q')}</text>`;
    return o + '</svg>';
  };

  A.diagramHtml = (d, caption) => {
    if (!d || typeof d !== 'object') return '';
    let svg = '';
    if (d.type === 'axes') svg = axes(d); else if (d.type === 'logic') svg = logic(d); else if (d.type === 'svg' && d.svg) svg = cleanSvg(d.svg); else return '';
    return `<figure class="dia"><figcaption class="mono">${esc(caption || 'Figure 1')}</figcaption>${svg}</figure>`;
  };
  A.codeHtml = (lines) => (Array.isArray(lines) && lines.length ? `<div class="code" role="region" aria-label="Code">${lines.map((l, i) => `<div><i>${i + 1}</i>${esc(l)}</div>`).join('')}</div>` : '');
})();

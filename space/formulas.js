/* The A level Maths part of Pearson's formulae booklet (pages 11 to 22), set in KaTeX and checked against the official PDF.
   [part, section, topic codes it belongs to, lines]. A line in $…$ is maths; a list is a table row. */
window.FORMULAS = [
  ['Pure', 'Mensuration', '', ['Surface area of sphere $=4\\pi r^2$', 'Area of curved surface of cone $=\\pi r\\times$ slant height']],
  ['Pure', 'Arithmetic series', '1.4.2 1.4.3', ['$S_n=\\tfrac12 n(a+l)=\\tfrac12 n[2a+(n-1)d]$']],
  ['Pure', 'Binomial series', '1.4.0 1.4.6', ['$(a+b)^n=a^n+\\binom n1a^{n-1}b+\\binom n2a^{n-2}b^2+\\dots+\\binom nr a^{n-r}b^r+\\dots+b^n\\quad(n\\in\\mathbb N)$', 'where $\\binom nr={}^nC_r=\\dfrac{n!}{r!(n-r)!}$', '$(1+x)^n=1+nx+\\dfrac{n(n-1)}{1\\times2}x^2+\\dots+\\dfrac{n(n-1)\\dots(n-r+1)}{1\\times2\\times\\dots\\times r}x^r+\\dots\\quad(|x|<1,\\ n\\in\\mathbb R)$']],
  ['Pure', 'Logarithms and exponentials', '1.6', ['$\\log_a x=\\dfrac{\\log_b x}{\\log_b a}$', '$e^{x\\ln a}=a^x$']],
  ['Pure', 'Geometric series', '1.4.4 1.4.5', ['$S_n=\\dfrac{a(1-r^n)}{1-r}$', '$S_\\infty=\\dfrac{a}{1-r}$ for $|r|<1$']],
  ['Pure', 'Trigonometric identities', '1.5', ['$\\sin(A\\pm B)=\\sin A\\cos B\\pm\\cos A\\sin B$', '$\\cos(A\\pm B)=\\cos A\\cos B\\mp\\sin A\\sin B$', '$\\tan(A\\pm B)=\\dfrac{\\tan A\\pm\\tan B}{1\\mp\\tan A\\tan B}\\quad(A\\pm B\\neq(k+\\tfrac12)\\pi)$', '$\\sin A+\\sin B=2\\sin\\dfrac{A+B}2\\cos\\dfrac{A-B}2$', '$\\sin A-\\sin B=2\\cos\\dfrac{A+B}2\\sin\\dfrac{A-B}2$', '$\\cos A+\\cos B=2\\cos\\dfrac{A+B}2\\cos\\dfrac{A-B}2$', '$\\cos A-\\cos B=-2\\sin\\dfrac{A+B}2\\sin\\dfrac{A-B}2$']],
  ['Pure', 'Small angle approximations', '1.5.2', ['$\\sin\\theta\\approx\\theta$', '$\\cos\\theta\\approx1-\\dfrac{\\theta^2}2$', '$\\tan\\theta\\approx\\theta$', 'where $\\theta$ is measured in radians']],
  ['Pure', 'Differentiation', '1.7', ['First principles', "$f'(x)=\\displaystyle\\lim_{h\\to0}\\dfrac{f(x+h)-f(x)}h$", ['$f(x)$', "$f'(x)$"], ['$\\tan kx$', '$k\\sec^2kx$'], ['$\\sec kx$', '$k\\sec kx\\tan kx$'], ['$\\cot kx$', '$-k\\operatorname{cosec}^2kx$'], ['$\\operatorname{cosec}kx$', '$-k\\operatorname{cosec}kx\\cot kx$'], ['$\\dfrac{f(x)}{g(x)}$', "$\\dfrac{f'(x)g(x)-f(x)g'(x)}{(g(x))^2}$"]]],
  ['Pure', 'Integration (+ constant)', '1.8', [['$f(x)$', '$\\int f(x)\\,dx$'], ['$\\sec^2kx$', '$\\tfrac1k\\tan kx$'], ['$\\tan kx$', '$\\tfrac1k\\ln|\\sec kx|$'], ['$\\cot kx$', '$\\tfrac1k\\ln|\\sin kx|$'], ['$\\operatorname{cosec}kx$', '$-\\tfrac1k\\ln|\\operatorname{cosec}kx+\\cot kx|$, $\\tfrac1k\\ln|\\tan(\\tfrac12kx)|$'], ['$\\sec kx$', '$\\tfrac1k\\ln|\\sec kx+\\tan kx|$, $\\tfrac1k\\ln|\\tan(\\tfrac12kx+\\tfrac14\\pi)|$'], '$\\displaystyle\\int u\\dfrac{dv}{dx}\\,dx=uv-\\int v\\dfrac{du}{dx}\\,dx$']],
  ['Pure', 'Numerical methods', '1.9', ['The trapezium rule', '$\\displaystyle\\int_a^b y\\,dx\\approx\\tfrac12h\\{(y_0+y_n)+2(y_1+y_2+\\dots+y_{n-1})\\}$, where $h=\\dfrac{b-a}n$', "The Newton-Raphson iteration for solving $f(x)=0$", "$x_{n+1}=x_n-\\dfrac{f(x_n)}{f'(x_n)}$"]],
  ['Statistics', 'Probability', '2.3', ["$P(A')=1-P(A)$", '$P(A\\cup B)=P(A)+P(B)-P(A\\cap B)$', '$P(A\\cap B)=P(A)P(B|A)$', "$P(A|B)=\\dfrac{P(B|A)P(A)}{P(B|A)P(A)+P(B|A')P(A')}$", 'For independent events $A$ and $B$', '$P(B|A)=P(B)$', '$P(A|B)=P(A)$', '$P(A\\cap B)=P(A)P(B)$']],
  ['Statistics', 'Standard deviation', '2.2', ['Standard deviation $=\\sqrt{\\text{Variance}}$', 'Interquartile range $=\\text{IQR}=Q_3-Q_1$', 'For a set of $n$ values $x_1,x_2,\\dots,x_i,\\dots,x_n$', '$S_{xx}=\\sum(x_i-\\bar x)^2=\\sum x_i^2-\\dfrac{(\\sum x_i)^2}n$', 'Standard deviation $=\\sqrt{\\dfrac{S_{xx}}n}$ or $\\sqrt{\\dfrac{\\sum x^2}n-\\bar x^2}$']],
  ['Statistics', 'Discrete distributions', '2.4', [['Distribution of $X$', 'Binomial $B(n,p)$'], ['$P(X=x)$', '$\\binom nx p^x(1-p)^{n-x}$'], ['Mean', '$np$'], ['Variance', '$np(1-p)$']]],
  ['Statistics', 'Sampling distributions', '2.5', ['For a random sample of $n$ observations from $N(\\mu,\\sigma^2)$', '$\\dfrac{\\bar X-\\mu}{\\sigma/\\sqrt n}\\sim N(0,1)$']],
  ['Mechanics', 'Kinematics', '3.2', ['For motion in a straight line with constant acceleration', '$v=u+at$', '$s=ut+\\tfrac12at^2$', '$s=vt-\\tfrac12at^2$', '$v^2=u^2+2as$', '$s=\\tfrac12(u+v)t$']]
];

/* The booklet's real pages are Pearson's, so they are private files (docs/private-files.md) that come down after signing in. Without them the
   booklet is the typeset list above. Numbers are the PDF's pages: the front, A level Maths, then the tables it uses. */
(function () {
  const PAGES = [['01', 'Front cover'], ['03', 'Contents'], ['09', 'Pure Mathematics'], ['10', 'Trigonometry and differentiation'], ['11', 'Integration, numerical methods and probability'], ['12', 'Statistics and Mechanics'],
    ['33', 'Binomial cumulative distribution function'], ['34', 'Binomial, continued'], ['35', 'Binomial, continued'], ['36', 'Binomial, continued'], ['37', 'Binomial, continued'], ['38', 'Percentage points of the normal distribution'], ['41', 'Critical values for correlation coefficients'], ['42', 'Random numbers']];
  let kept = null;
  window.FORMULA_PAGES = () => {
    let A = window.A; try { if (!(A && A.signedFile) && window.parent !== window) A = window.parent.A; } catch (_) { /* opened by itself */ }
    const text = A && A.signedFile ? PAGES.map(([no]) => A.signedFile(`formulae/${no}.svg`)) : [];
    if (!text.length || text.some((t) => !t)) return null; // signed out, or not all here yet
    return (kept = kept || PAGES.map(([no, alt], i) => ({ no, alt, src: URL.createObjectURL(new Blob([text[i]], { type: 'image/svg+xml' })) })));
  };
})();

/* Draws the booklet into el: Pure, Statistics and Mechanics buttons, a search box, and the paper. Used by the window in Space (windows.js) and
   the one in Lessons (v4/formulas.js). codes: topic codes like 1.8.4, whose sections are tinted and opened at. note: the words on those. */
window.FormulaBook = function (el, { codes = [], note = 'For this page', dark = false } = {}) {
  // where things are on the real pages: [page, how far down it]
  const START = { Pure: ['09', 0.02], Statistics: ['11', 0.57], Mechanics: ['12', 0.69], Tables: ['33', 0] };
  const WHERE = { Mensuration: ['09', 0.13], 'Arithmetic series': ['09', 0.23], 'Binomial series': ['09', 0.32], 'Logarithms and exponentials': ['09', 0.51], 'Geometric series': ['09', 0.63], 'Trigonometric identities': ['10', 0.05], 'Small angle approximations': ['10', 0.36], Differentiation: ['10', 0.53],
    'Integration (+ constant)': ['11', 0.07], 'Numerical methods': ['11', 0.44], Probability: ['11', 0.6], 'Standard deviation': ['12', 0.05], 'Discrete distributions': ['12', 0.27], 'Sampling distributions': ['12', 0.42], Kinematics: ['12', 0.73] };
  const $ = (s, r = el) => r.querySelector(s), $$ = (s, r = el) => [...r.querySelectorAll(s)], esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  const tex = (m) => { try { return window.katex.renderToString(m, { throwOnError: false, output: 'html', strict: false }); } catch (_) { return esc(m); } }, inline = (t) => t.split('$').map((x, i) => (i % 2 ? tex(x) : esc(x))).join('');
  const fits = (s) => s[2].split(' ').some((c) => c && codes.some((x) => x === c || x.startsWith(c + '.'))), PARTS = ['Pure', 'Statistics', 'Mechanics'];
  const lines = (l) => { // rows next to each other are one table, and the first row is its headings
    let out = '', open = false;
    l.forEach((r) => {
      if (Array.isArray(r)) { const t = open ? 'td' : 'th'; out += `${open ? '' : '<table>'}<tr>${r.map((c) => `<${t}>${inline(c)}</${t}>`).join('')}</tr>`; open = true; return; }
      if (open) { out += '</table>'; open = false; }
      out += `<p class="${/^\$/.test(r) ? 'fk-eq' : r.includes('$') ? 'fk-mix' : 'fk-say'}">${inline(r)}</p>`;
    });
    return out + (open ? '</table>' : '');
  };
  let part = ''; const head = (s) => (s[0] === part ? '' : `<div class="fk-part" data-part="${s[0]}">${(part = s[0])}</div>`);
  el.innerHTML = `<div class="fk-bar">${PARTS.map((p) => `<button type="button" data-p="${p}">${p}</button>`).join('')}<input type="search" placeholder="Find" aria-label="Find a formula" autocomplete="off"></div>
    <div class="fk${dark ? ' dark' : ''}" tabindex="0" role="region" aria-label="Formula booklet">${window.FORMULAS.map((s) => `${head(s)}<section class="fk-sec${fits(s) ? ' mine' : ''}"><h3>${esc(s[1])}${fits(s) ? `<em>${esc(note)}</em>` : ''}</h3>${lines(s[3])}</section>`).join('')}<p class="fk-none" hidden>Nothing in the booklet matches that.</p></div>`;
  const real = window.FORMULA_PAGES();
  if (real) { // the booklet's own pages. The typeset list stays for searching
    const own = document.createElement('div'); own.className = 'fk-real' + (dark ? ' dark' : ''); own.tabIndex = 0; own.setAttribute('role', 'region'); own.setAttribute('aria-label', 'Formula booklet');
    own.innerHTML = real.map((p) => `<img src="${p.src}" data-page="${p.no}" alt="${esc(p.alt)}" width="595" height="842">`).join(''); $('.fk').before(own);
    $('.fk-bar input').insertAdjacentHTML('beforebegin', '<button type="button" data-p="Tables">Tables</button>');
    const list = $('.fk'), search = $('input'), rows = $$('.fk-sec'), text = window.FORMULAS.map((s) => [s[0], s[1], ...s[3].flat()].join(' ').toLowerCase());
    const top = ([no, down]) => { const i = $(`[data-page="${no}"]`, own); return i.offsetTop + i.offsetHeight * down; };
    const here = () => { const l = Object.keys(START).filter((k) => top(START[k]) <= own.scrollTop + 80); $$('[data-p]').forEach((b) => b.setAttribute('aria-pressed', b.dataset.p === l[l.length - 1])); };
    const seek = () => { const q = search.value.trim().toLowerCase(); let n = 0; rows.forEach((x, i) => { x.hidden = !text[i].includes(q); n += !x.hidden; }); $$('.fk-part').forEach((x) => { x.hidden = true; }); $('.fk-none').hidden = !!n; list.hidden = !q; own.hidden = !!q; list.scrollTop = 0; };
    list.hidden = true; search.oninput = seek; own.onscroll = here;
    $('.fk-bar').onclick = (e) => { const b = e.target.closest('[data-p]'); if (!b) return; if (search.value) { search.value = ''; seek(); } own.scrollTop = top(START[b.dataset.p]); };
    const first = window.FORMULAS.find(fits); requestAnimationFrame(() => { if (first) own.scrollTop = top(WHERE[first[1]]) - 12; here(); });
    return { dark: () => { list.classList.toggle('dark'); return own.classList.toggle('dark'); } };
  }
  const book = $('.fk'), find = $('input'), secs = $$('.fk-sec'), heads = $$('.fk-part'), words = window.FORMULAS.map((s) => [s[0], s[1], ...s[3].flat()].join(' ').toLowerCase());
  const spy = () => { const p = heads.filter((x) => !x.hidden && x.offsetTop <= book.scrollTop + 60).pop(); $$('[data-p]').forEach((b) => b.setAttribute('aria-pressed', !!p && b.dataset.p === p.dataset.part)); };
  const look = () => { const q = find.value.trim().toLowerCase(); let n = 0; secs.forEach((x, i) => { x.hidden = !!q && !words[i].includes(q); n += !x.hidden; }); heads.forEach((x) => { x.hidden = !!q; }); $('.fk-none').hidden = !!n; book.scrollTop = 0; spy(); };
  const to = (x, up = 0) => { if (x) book.scrollTop = x.offsetTop - up; };
  book.onscroll = spy; find.oninput = look; $('.fk-bar').onclick = (e) => { const b = e.target.closest('[data-p]'); if (!b) return; if (find.value) { find.value = ''; look(); } to($(`[data-part="${b.dataset.p}"]`)); };
  requestAnimationFrame(() => { to($('.mine'), 12); spy(); });
  return { dark: () => book.classList.toggle('dark') }; // swaps white paper for dark, and says which it is now
};

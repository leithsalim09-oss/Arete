// The calculator itself: keys, status bar, tabs, menus and the HOME screen. Apps register in window.CGA.
(function () {
  const C = window.CG,
    { Menu, Ask, Entry, Graph, esc, maths, value, dec, PEN, niceStep } = window.CGS;
  const $ = (id) => document.getElementById(id);
  const apps = (window.CGA = {});
  const SHIFT = { x: '→', frac: 'mixed', '√': 'root', '^': 'logb', 'x²': 'log', exp: 'ln', ',': ':', sin: 'asin', cos: 'acos', tan: 'atan', '(': '=', 7: 'π', 8: '∠', 9: 'i', DEL: 'INS', AC: 'OFF', 4: '[', 5: ']', 1: 'r', 2: 'θ', '+': '°', '−': '−', 0: 'CLIP', '.': 'PASTE', '×10': 'CAPT', FORMAT: 'FMENU', EXE: '≈', ALPHA: 'LOCK' };
  const ALPHA = { x: 'A', frac: 'B', '√': 'C', '^': 'D', 'x²': 'E', exp: 'F', ',': 'G', sin: 'H', cos: 'I', tan: 'J', '(': 'K', ')': 'L', 7: 'M', 8: 'N', 9: 'O', 4: 'P', 5: 'Q', 6: 'R', '×': 'S', '÷': 'T', 1: 'U', 2: 'V', 3: 'W', '+': 'x', '−': 'Y', 0: 'Z', FORMAT: 'Ans' };
  // on menus and the HOME screen the keys from x to ) pick options A to L without ALPHA
  const LETTER = Object.fromEntries(['x', 'frac', '√', '^', 'x²', 'exp', ',', 'sin', 'cos', 'tan', '(', ')'].map((k, i) => [k, 'ABCDEFGHIJKL'[i]]));
  const HOME = ['Calculate', 'Statistics', 'Distribution', 'Spreadsheet', 'Graph&Table', 'Dyna Graph', 'Conic Graphs', '3D Graph', 'Recursion', 'Equation', 'Num Ineq', 'Python', 'Base-N', 'Financial', 'Geometry', 'Database', 'Prob Sim', 'E-CON5', 'Memory', 'System', 'Exam Mode'];
  // the UK order of the first twelve is from Casio's own UK picture
  const LAND = { International: [...HOME], 'United Kingdom': ['Calculate', 'Equation', 'Distribution', 'Statistics', 'Graph&Table', 'Num Ineq', 'Recursion', 'Conic Graphs', '3D Graph', 'Dyna Graph', 'Spreadsheet', 'Database', 'Geometry', 'Python', 'Base-N', 'Financial', 'Prob Sim', 'E-CON5', 'Memory', 'System', 'Exam Mode'] };
  const ui = (window.CGU = {
    country(c) {
      this.opt.country = c;
      HOME.splice(0, HOME.length, ...(LAND[c] || LAND.International));
      this.home = 0;
    },
    app: null, stack: [], shift: false, alpha: false, lock: false, on: true, home: 0, clip: null, pins: [], recent: [], opt: { grid: 'Line', axes: 'Scale', label: true, deriv: false, coord: true, eq: true, sigma: false, union: true, format: 'Decimal', numbers: true, simul: false, vwin: true, country: 'International' },
    open(m) {
      this.stack.push(m);
    },
    close(all) {
      all ? (this.stack = []) : this.stack.pop();
    },
    msg(text, title = '') {
      this.stack.push({ note: text, title });
    },
    menu: (t, items, opt) => ui.open(new Menu(t, items, opt)),
    ask: (t, fields, done) => ui.open(new Ask(t, fields, done)),
    start(name) {
      this.stack = [];
      this.drawn = false;
      if (!apps[name]) return this.msg('This app is not in the emulator yet.', name);
      const a = (this.app = apps[name]);
      if (a.oneway && a.tab) ((a.tab = 0), (a.page = null));
      this.app.enter?.();
    },
    tab(i) {
      const a = this.app;
      const was = a.tab;
      a.leave?.(was);
      a.tab = i;
      a.hidden = false;
      try {
        a.show?.(i);
      } catch (err) {
        // stay where the mistake can be put right
        if (a.tab === i) a.tab = was;
        throw err;
      }
    },
  });
  const tick = (label, options, get, set, live = true) => live && options.length === 2 && options[0] === 'On' ? { t: label, tog: get() === 'On', run: () => set(get() === 'On' ? 'Off' : 'On') } : live && { t: label, right: String(get()), sub: () => options.map((o) => ({ t: String(o), on: get() === o, run: () => set(o) })) };

  // ---------- SETTINGS ----------
  const S = C.S;
  const common = {
    angle: () => tick('Angle', ['Degree', 'Radian', 'Gradian'], () => ({ Deg: 'Degree', Rad: 'Radian', Gra: 'Gradian' })[S.angle], (v) => {
      S.angle = { Degree: 'Deg', Radian: 'Rad', Gradian: 'Gra' }[v];
      keep();
    }),
    pi: () => tick('√π Result', ['On', 'Off'], () => (S.pi ? 'On' : 'Off'), (v) => ((S.pi = v === 'On'), apps.Calculate.wipe(), keep())),
    display: () => ({
      t: 'Display', right: S.display,
      sub: () => ['Fix', 'Sci', 'Norm'].map((k) => ({ t: k, sub: () => (k === 'Norm' ? [1, 2] : k === 'Fix' ? [0, 1, 2, 3, 4, 5, 6, 7, 8, 9] : [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]).map((n) => ({ t: k + n, on: S.display === k + n, run: () => ((S.display = k + n), keep()) })) })),
    }),
    fraction: () => {
      const ic = (f) => `<span class="fc ink ${f}"><i></i><i></i></span>`;
      return { t: 'Fraction Result', icon: ic(S.fraction), sub: () => ['improper', 'mixed'].map((f) => ({ t: 'Fraction', h: ic(f), on: S.fraction === f, run: () => ((S.fraction = f), keep()) })) };
    },
    complex: () => tick('Complex Mode', ['Real', 'a+bi', 'r∠θ'], () => S.complex, (v) => ((S.complex = v), keep())),
    format: () => ({ ...tick('FORMAT Key', ['√π ↔ Decimal', 'Format Menu'], () => (ui.opt.format === 'Decimal' ? '√π ↔ Decimal' : 'Format Menu'), (v) => ((ui.opt.format = v === 'Format Menu' ? v : 'Decimal'), keep())), right: ui.opt.format === 'Decimal' ? 'Toggle' : 'Menu' }),
    simplify: () => tick('Simplify', ['Auto', 'Manual'], () => S.simplify, (v) => ((S.simplify = v), keep())),
    x10: () => ({ ...tick('×10□ Key', ['Power', 'Sci Notation (line)', 'Sci Notation'], () => ({ Power: 'Power', Line: 'Sci Notation (line)', Sci: 'Sci Notation' })[S.x10], (v) => ((S.x10 = { Power: 'Power', 'Sci Notation': 'Sci' }[v] || 'Line'), keep())), right: S.x10 === 'Line' ? '×10' : '×10□' }),
    numbers: () => tick('Show Option Numbers', ['On', 'Off'], () => (ui.opt.numbers ? 'On' : 'Off'), (v) => ((ui.opt.numbers = v === 'On'), keep())),
    vwin: () => onoff('Show V-Win Settings', 'vwin'),
    q: () => tick('Q1Q3 Type', ['Standard', 'OnData'], () => S.q, (v) => ((S.q = v), keep())),
    sigma: () => onoff('Σ Display', 'sigma'),
    deriv: () => onoff('Derivative', 'deriv'),
    coord: () => onoff('Coord', 'coord'),
    eq: () => onoff('Show Equation', 'eq'),
    grid: () => tick('Grid', ['On', 'Off', 'Line'], () => ui.opt.grid, (v) => ((ui.opt.grid = v), keep())),
    axes: () => tick('Axes', ['On', 'Off', 'Scale'], () => ui.opt.axes, (v) => ((ui.opt.axes = v), keep())),
    union: () => tick('Ineq Region Type', ['Intersection', 'Union'], () => (ui.opt.union ? 'Union' : 'Intersection'), (v) => ((ui.opt.union = v === 'Union'), keep())),
  };
  // the order they come in on the real menus
  const ORDER = ['vwin', 'q', 'angle', 'coord', 'grid', 'axes', 'eq', 'complex', 'display', 'fraction', 'simplify', 'pi', 'x10', 'sigma', 'union', 'deriv', 'numbers', 'format'];
  const onoff = (t, k) => tick(t, ['On', 'Off'], () => (ui.opt[k] ? 'On' : 'Off'), (v) => ((ui.opt[k] = v === 'On'), keep()));
  function keep() {
    try {
      localStorage.setItem('cg100-new', JSON.stringify({ S: { ...S }, opt: ui.opt }));
    } catch (e) {
      /* private window: settings last until it closes */
    }
  }
  try {
    const old = JSON.parse(localStorage.getItem('cg100-new') || 'null');
    if (old) (Object.assign(S, old.S), Object.assign(ui.opt, old.opt));
  } catch (e) {
    /* start from the factory settings */
  }
  ui.country(ui.opt.country);

  // ---------- CATALOG ----------
  // [name, what it inserts, commas]. Templates have no bracket.
  const CAT = {
    'Function Analysis': [['1st Derivative (d/dx)', 'diff'], ['2nd Derivative (d²/dx²)', 'diff2'], ['Integration (∫)', 'int'], ['Summation (Σ)', 'sum'], ['Solve Equation (SolveN)', 'SolveN('], ['Solve Equation (Solve)', 'Solve(', 1], ['Remainder of Integer÷Integer', 'Rmdr'], ['Integer Part of Int÷Int', 'Int÷'], ['Simplification', '▶Simp'], ['Function Minimum', 'FMin(', 2], ['Function Maximum', 'FMax(', 2]],
    Probability: [['Factorial (!)', '!'], ['Permutation (P)', 'nPr'], ['Combination (C)', 'nCr'], ['Random Number (0 to 1)', 'Ran#'], ['Random Integer (n to m)', 'RanInt#(', 1], ['Random Number (Normal)', 'RanNorm#(', 1], ['Random Number (Binomial)', 'RanBin#(', 1], ['Random Num (0 to 1) to List', 'RanList#('], ['Random Sample from List', 'RanSamp#(', 1]],
    'Numeric Calc': [['GCD', 'GCD(', 1], ['LCM', 'LCM(', 1], ['Absolute Value', 'abs'], ['Integer Part', 'Int('], ['Fraction Part', 'Frac('], ['Round Off', 'Rnd'], ['Largest Integer', 'Intg('], ['Round Internal', 'RndFix('], ['Division Remainder', 'MOD(', 1], ['Remainder Exponentiation', 'MOD_Exp(', 2]],
    Vector: [['Vector', 'Vct'], ['Dot Product', 'DotP(', 1], ['Cross Product', 'CrossP(', 1], ['2-Vector Angle', 'Angle(', 1], ['Unit Vector', 'UnitV('], ['Vector Norm', 'Norm(']],
    Matrix: [['Matrix', 'Mat'], ['Inverse Matrix', '⁻¹'], ['Determinant', 'Det('], ['Matrix Transpose', 'Trn('], ['Matrix Identity', 'Identity('], ['Row Echelon Form', 'Ref('], ['Reduced Row Echelon Form', 'Rref('], ['Matrix Augment', 'Augment(', 1], ['Dimensions', 'Dim(']],
    'Complex Number': [['Norm of a Complex Number', 'abs'], ['Argument', 'Arg('], ['Complex Conjugate', 'Conjg('], ['Real Part', 'ReP('], ['Imaginary Part', 'ImP('], ['▶r∠θ', '▶r∠θ'], ['▶a+bi', '▶a+bi']],
    Statistics: [['{}', '{'], ['List', 'List'], ['Dimensions', 'Dim('], ['Generate Sequence', 'Seq(', 4], ['Minimum', 'Min('], ['Maximum', 'Max('], ['Mean', 'Mean('], ['Median', 'Median('], ['Combine Lists', 'Augment(', 1], ['Sum of List Elements', 'Sum('], ['List Product', 'Prod('], ['Cumulative Frequency', 'Cuml('], ['Data Percentages', 'Percent('], ['List Data Diff', 'ΔList('], ['Sample Standard Deviation', 'StdDev('], ['Population Standard Deviation', 'StdDevσ('], ['Unbiased Variance', 'Variance('], ['Population Variance', 'Varianceσ('], ['List to Matrix', 'List→Mat(', 1], ['Matrix to List', 'Mat→List(', 1]],
    Distribution: [['Normal Probability P(t)', 'P('], ['Normal Probability Q(t)', 'Q('], ['Normal Probability R(t)', 'R('], null, ['Normal Probability Density', 'NormPD(', 2], ['Normal Cumulative Dist', 'NormCD(', 3], ['Inverse Normal Cumulative Dist', 'InvNormCD(', 2], ['Student-t Prob Density', 'tPD(', 1], ['Student-t Cumulative Dist', 'tCD(', 2], ['Inverse Student-t Cumulative Dist', 'InvTCD(', 1], ['χ² Probability Density', 'ChiPD(', 1], ['χ² Cumulative Dist', 'ChiCD(', 2], ['Inverse χ² Cumulative Dist', 'InvChiCD(', 1], ['F Probability Density', 'FPD(', 2], ['F Cumulative Dist', 'FCD(', 3], ['Inverse F Cumulative Dist', 'InvFCD(', 2], ['Binomial Probability', 'BinomialPD(', 2], ['Binomial Cumulative Dist', 'BinomialCD(', 3], ['Inverse Binomial Cumulative Dist', 'InvBinomialCD(', 2], ['Poisson Probability', 'PoissonPD(', 1], ['Poisson Cumulative Dist', 'PoissonCD(', 2], ['Inverse Poisson Cumulative Dist', 'InvPoissonCD(', 1], ['Geometric Probability', 'GeoPD(', 1], ['Geometric Cumulative Dist', 'GeoCD(', 2], ['Inverse Geometric Cumulative Dist', 'InvGeoCD(', 1], ['Hypergeometric Probability', 'HypergeoPD(', 3], ['Hypergeometric Cumulative Dist', 'HypergeoCD(', 4], ['Inverse Hypergeometric Cumulative', 'InvHypergeoCD(', 3]],
    'Angle/Coord/Sexa': [['Degrees', '°'], ['Radians', 'ʳ'], ['Gradians', 'ᵍ'], ['Rectangular to Polar', 'Pol(', 1], ['Polar to Rectangular', 'Rec(', 1], ['Degs Mins Secs', '°'], ['Decimal to Sexagesimal', '▶DMS']],
    'Hyperbolic Calc': [['sinh', 'sinh('], ['cosh', 'cosh('], ['tanh', 'tanh('], ['sinh⁻¹', 'asinh('], ['cosh⁻¹', 'acosh('], ['tanh⁻¹', 'atanh(']],
    'Engineer Symbol': [['Milli', 'm'], ['Micro', 'μ'], ['Nano', 'n'], ['Pico', 'p'], ['Femto', 'f'], ['Kilo', 'k'], ['Mega', 'M'], ['Giga', 'G'], ['Tera', 'T'], ['Peta', 'P'], ['Exa', 'E']].map(([n, c]) => [n, `⟪${c}⟫`]),
  };
  const SYMBOL = ['=', '≠', '<', '>', '≤', '≥', '→', '~', ',', '%', '{', '}', '[', ']', '(', ')', ':', 'e', 'i', 'π', '∠', 'x²', '⁻¹', 'cbrt', 'root', 'n', 't', 'r', 'θ'].map((s) => [{ 'x²': '²', cbrt: '³√(' + ')', root: 'ˣ√' }[s] || s, s]);
  // how each one is listed under All: the way it is typed, such as NormPD(,,)
  const LINE = { diff: 'd/dx(,)', diff2: 'd²/dx²(,)', int: '∫(,,)', sum: 'Σ(,,,)', abs: 'Abs()', logb: 'logab(,)', nPr: 'P', nCr: 'C', 'asinh(': 'sinh⁻¹()', 'acosh(': 'cosh⁻¹()', 'atanh(': 'tanh⁻¹()', 'asin(': 'sin⁻¹()', 'acos(': 'cos⁻¹()', 'atan(': 'tan⁻¹()', 'StdDevσ(': 'StdDev_σ()', 'Varianceσ(': 'Variance_σ²()', '{': '{}' };
  const everything = () => {
    const extra = ['sin(', 'cos(', 'tan(', 'asin(', 'acos(', 'atan(', 'log(', 'ln(', 'logb', 'mixed', 'Ans'].map((w) => [w, w]);
    const seen = {};
    for (const [, what, n = 0] of [...Object.values(CAT).flat().filter(Boolean), ...extra]) {
      const t = LINE[what] || (what === 'mixed' ? 'a b/c' : what.endsWith('(') ? what + ','.repeat(n) + ')' : what.replace(/[⟪⟫]/g, ''));
      if (/^[A-Za-z]/.test(t)) seen[t] = [what, n];
    }
    const at = (l) => Object.entries(seen).filter(([t]) => t[0].toUpperCase() === l).sort(([a], [b]) => (a.toLowerCase() < b.toLowerCase() ? -1 : 1));
    return [...'ABCDEFGHIJKLMNOPQRSTUVWXYZ'].map((l) => ({ t: l, title: 'Catalog > All > ' + l, em: l, sub: () => at(l).map(([t, s]) => ({ t, run: () => insert(s, t) })) })).concat({ t: 'Symbol', title: 'Catalog > All > Symbol', em: '', sub: () => SYMBOL.map(([t, s]) => ({ t, run: () => insert([s], t) })) });
  };
  const conversions = () => [
    { t: '▶', run: () => insert(['⇨'], '▶') },
    ...[...new Set(Object.values(C.UNIT).map((u) => u[0]))].map((kind) => ({ t: kind, title: 'Catalog > ' + kind, sub: () => Object.entries(C.UNIT).filter(([, u]) => u[0] === kind).map(([t]) => ({ t, run: () => insert([t], t) })) })),
  ];
  function insert(spec, name) {
    const [what, commas = 0] = spec;
    const e = ui.app?.entry?.();
    ui.close(true);
    if (!e) return ui.msg('There is nowhere to type on this screen.');
    if (what === 'Vct' || what === 'Mat' || what === 'List') return ui.menu(name, names(what).map((n) => ({ t: n.replace(/(List|Mat|Vct)/, '$1 '), run: () => e.put(n) })));
    if (what.endsWith('(')) e.call(what, commas);
    else if (!e.key(what)) e.put(what);
    if (name) ui.recent = [[name, spec], ...ui.recent.filter((r) => r[0] !== name)].slice(0, 9);
  }
  const names = (k) => (k === 'List' ? [...Array.from({ length: 26 }, (_, i) => 'List' + (i + 1)), 'ListAns'] : [...[...'ABCDEFGHIJKLMNOPQRSTUVWXYZ'].map((l) => k + l), k + 'Ans']);
  const catalog = () =>
    ui.menu('Catalog', [
      { t: 'History (Pin)', right: ui.recent.length ? '›' : 'No Data', run: () => ui.recent.length && ui.menu('Catalog > History', ui.recent.map(([n, s]) => ({ t: n, run: () => insert(s, n) }))) },
      ...Object.entries(CAT).map(([k, l]) => ({ t: k, title: 'Catalog > ' + k, sub: () => l.filter(Boolean).map(([n, ...s]) => ({ t: n, run: () => insert(s, n) })) })),
      { t: 'Unit Conversions', title: 'Catalog > Unit Conversions', sub: conversions },
      { t: 'All', title: 'Catalog > All', sub: everything },
    ], { sel: 1 });
  const variables = () =>
    ui.menu('Variable', [
      { t: 'Alpha', sub: () => [...'ABCDEFGHIJKLMNOPQRSTUVWxYZ', 'r', 'θ'].map((v) => ({ h: `${v} = ${C.VARS[v] ? value(C.VARS[v]) : '0'}`, t: v, run: () => insert([v]) })) },
      { t: 'Function', sub: () => apps['Graph&Table'].lines.map((l, i) => l.type === 'y=' && !l.e.empty && { h: `y${i + 1} = ${maths(l.e.root)}`, t: '', run: () => {
        const e = ui.app?.entry?.();
        ui.close(true);
        e ? e.call(`y${i + 1}`) : 0;
        if (e) {
          // y1 is stored as a name followed by an ordinary bracket
          const row = e.rowAt();
          row.splice(e.i - 1, 1, `y${i + 1}`, '(');
          e.i++;
        }
      } }).filter(Boolean) },
      ...['Vct', 'Mat', 'List'].map((k) => ({ t: { Vct: 'Vector', Mat: 'Matrix', List: 'List' }[k], sub: () => names(k).map((n) => ({ t: n.replace(/(List|Mat|Vct)/, '$1 '), right: C.VARS[n] ? (C.VARS[n].mat ? `${C.VARS[n].length}×${C.VARS[n][0].length}` : String(C.VARS[n].length)) : 'None', run: () => insert([n]) })) })),
    ]);

  // ---------- a graph you can move, trace and solve on ----------
  class View {
    // curves(): [{f, color, label, lo, hi}], extra(graph) draws points under the readout
    constructor(win, curves, extra, opt = {}) {
      this.gr = new Graph(win);
      this.first = { ...this.gr.w };
      this.curves = curves;
      this.extra = extra;
      this.mode = null;
      Object.assign(this, opt);
    }
    html() {
      const m = this.mode;
      return `<canvas id="cv" style="height:${this.height}px"></canvas>${m?.num ? `<div class="ptnum"><span>${m.ask}=</span><span class="mono sm">${m.num.html()}</span></div>` : ''}`;
    }
    // 192 dots: the tabs cover the bottom 24 until they are hidden
    get height() {
      return this.tall || 192;
    }
    paint(cv) {
      this.scene();
      this.gr.end(cv);
    }
    scene() {
      const gr = this.gr;
      gr.grid = ui.opt.grid;
      gr.axes = ui.opt.axes;
      gr.begin(this.height);
      const cs = this.curves();
      this.extra?.(gr, 'under');
      for (const c of cs) this.trace1(c);
      this.extra?.(gr, 'over');
      for (const s of gr.sketch) this.stroke(s);
      const m = this.mode;
      if (!m) return;
      const c = m.cs[m.at] || cs[0];
      const top = c?.label && ui.opt.eq ? c.label : '';
      if (m.area) {
        const [a, b] = m.area;
        gr.shade(c.f, m.other ? m.other.f : () => 0, a, b, c.color);
      }
      if (m.lines) m.lines.forEach((t, i) => gr.text(t, i % 2 ? 194 : 3, gr.H - (i < 2 ? 28 : 6), '#000', 'left', 'big'));
      if (top) gr.text(top.replace(/\^2(?!\d)/g, '²').replace(/\^3(?!\d)/g, '³'), 2, 15, c.color, 'left', 'curly');
      const H = gr.H;
      if (m.name && !(m.p && m.name.includes('ER:'))) gr.text(m.name, 380, m.p ? H - 28 : H - 32, '#000', 'right');
      else if (m.name) gr.text(m.name, 380, H - 28, '#000', 'right');
      if (m.p) {
        if (m.kind === 'trace') this.note(m.p);
        gr.dot(m.p[0], m.p[1], '#ff00ff', 'plus');
        gr.text(`X=${dec(m.p[0])}`, 3, H - 6, '#000', 'left', 'big');
        gr.text(`Y=${dec(m.p[1])}`, 194, H - 6, '#000', 'left', 'big');
        if (ui.opt.deriv && m.kind === 'trace' && c?.f) {
          let d = NaN;
          try {
            d = C.tidyFloat(C.derivative(c.f, m.p[0]));
          } catch (e) {
            /* no gradient here */
          }
          gr.text(`dy/dx=${dec(d)}`, 4, H - 27);
        }
      }
      if (m.line) gr.text(m.line, 3, H - (m.p ? 27 : 6), '#000', 'left', m.p ? '' : 'big');
    }
    trace1(c) {
      const gr = this.gr;
      if (c.points) return gr.path(c.points(gr), c.color, c.w || 3);
      if (c.vertical !== undefined) return gr.line(gr.X(c.vertical), 0, gr.X(c.vertical), gr.H, c.color, 3);
      gr.path(gr.curve(c.f, c.lo, c.hi), c.color, c.w || 3, c.dash);
    }
    stroke(s) {
      const gr = this.gr,
        k = '#0a9a3c';
      if (s.v !== undefined) gr.line(gr.X(s.v), 0, gr.X(s.v), gr.H, k, 1.5);
      else if (s.h !== undefined) gr.line(0, gr.Y(s.h), 384, gr.Y(s.h), k, 1.5);
      else if (s.f) gr.path(gr.curve(s.f), k, 1.5);
      else {
        if (s.note) this.note(s.p);
        gr.dot(...s.p, s.c || k);
      }
    }
    // dotted lines to the axes and the coordinates beside the point
    note([x, y]) {
      if (!ui.opt.coord) return;
      const gr = this.gr,
        [p, q] = [gr.X(x), gr.Y(y)],
        at = (v, top) => Math.max(3, Math.min(top, v));
      gr.beat = 0;
      gr.line(p, q, p, at(gr.Y(0), gr.H - 3), '#000', 1, 3);
      gr.beat = 0;
      gr.line(p, q, at(gr.X(0), 381), q, '#000', 1, 3);
      const s = `(${window.CGS.short(C.num(x), 6)},${window.CGS.short(C.num(y), 6)})`,
        wide = gr.wide(s, 'fine');
      gr.text(s, p + 9 + wide > 382 ? p - 9 - wide : p + 9, Math.max(16, Math.min(gr.H - 26, q + 10)), '#000', 'left', 'fine');
    }
    get usable() {
      return this.curves().filter((c) => c.f);
    }
    begin(kind, more = {}) {
      const cs = more.cs || this.usable;
      if (!cs.length) return ui.msg('There is no graph this works on.');
      this.mode = { kind, cs, at: 0, ...more };
      return this.mode;
    }
    startTrace(kind = 'trace', more) {
      const m = this.begin(kind, more);
      if (!m) return;
      const w = this.gr.w;
      const c = m.cs[0];
      let x = C.tidyFloat((w.xmin + w.xmax) / 2, 1e-9);
      if (c.lo > x || c.hi < x) x = (Math.max(w.xmin, c.lo) + Math.min(w.xmax, c.hi)) / 2;
      this.goTo(x);
    }
    goTo(x) {
      const m = this.mode;
      m.p = [x, C.tidyFloat(m.cs[m.at].f(x), 1e-12)];
    }
    // which graph? up and down choose, OK accepts
    pick(name, then, cs = this.usable) {
      if (!cs.length) return ui.msg('There is no graph this works on.');
      if (cs.length === 1) return then(cs[0]);
      this.mode = { kind: 'pick', cs, at: 0, name: name.toUpperCase(), then };
    }
    spots(name, c, xs, f = c.f) {
      if (!xs.length) return (this.mode = null), ui.msg('Not Found');
      this.mode = { kind: 'spots', cs: [c], at: 0, name: { 'Maximum Value': 'MAX', 'Minimum Value': 'MIN', Intersection: 'INTERSECT', 'y-Intercept': 'Y-ICEPT' }[name] || name.toUpperCase(), xs, n: 0, f };
      this.mode.p = [xs[0], C.tidyFloat(f(xs[0]), 1e-10)];
    }
    range(c) {
      const w = this.gr.w;
      return [Math.max(w.xmin, c.lo ?? -Infinity), Math.min(w.xmax, c.hi ?? Infinity)];
    }
    turning(c, s) {
      const [a, b] = this.range(c),
        n = 800,
        out = [],
        x = (i) => a + ((b - a) * i) / n,
        g = (t) => s * c.f(t);
      for (let i = 1; i < n; i++) {
        const [p, q, r] = [g(x(i - 1)), g(x(i)), g(x(i + 1))];
        if (q <= p && q <= r && !(q === p && q === r)) {
          const m = C.golden(g, x(i - 1), x(i + 1));
          // skip the drop beside an asymptote
          if (Number.isFinite(c.f(m)) && Math.abs(c.f(m)) < 1e6 && !out.some((o) => Math.abs(o - m) < (b - a) / 1e4)) out.push(m);
        }
      }
      return out;
    }
    crossings(c, d) {
      const [a, b] = this.range(c),
        [e, f] = this.range(d);
      return C.roots((x) => c.f(x) - d.f(x), Math.max(a, e), Math.min(b, f));
    }
    pair(name, then) {
      const cs = this.usable;
      if (cs.length < 2) return ui.msg('Two graphs are needed.');
      if (cs.length === 2) return then(cs[0], cs[1]);
      this.pick(name + ' 1st', (c) => this.pick(name + ' 2nd', (d) => then(c, d), cs.filter((o) => o !== c)));
    }
    solve() {
      const at = (c, x) => [x, c.f(x)];
      const area = (kind) => () => {
        const run = (c, d) => {
          const f = d ? (x) => c.f(x) - d.f(x) : c.f;
          const xs = kind === 'free' ? null : kind === 'Root' ? C.roots(c.f, ...this.range(c)) : kind === 'Intersection' ? this.crossings(c, d) : [...new Set([...C.roots(c.f, ...this.range(c)), ...this.usable.filter((o) => o !== c).flatMap((o) => this.crossings(c, o))])].sort((a, b) => a - b);
          if (xs && xs.length < 2) return (this.mode = null), ui.msg('Not Found');
          this.mode = { kind: 'area', cs: [c], at: 0, other: d, g: f, xs, n: 0, name: 'LOWER', hint: 'Move, then [OK]' };
          const w = this.gr.w;
          this.mode.p = at(c, xs ? xs[0] : (w.xmin + w.xmax) / 2);
        };
        if (kind === 'Intersection') this.pair('∫dx', run);
        else this.pick('∫dx', (c) => run(c));
      };
      return [
        { t: 'Root', run: () => this.pick('Root', (c) => this.spots('Root', c, C.roots(c.f, ...this.range(c)))) },
        { t: 'Maximum Value', run: () => this.pick('Maximum', (c) => this.spots('Maximum Value', c, this.turning(c, -1))) },
        { t: 'Minimum Value', run: () => this.pick('Minimum', (c) => this.spots('Minimum Value', c, this.turning(c, 1))) },
        { t: 'Intersection', run: () => this.pair('Intersection', (c, d) => this.spots('Intersection', c, this.crossings(c, d))) },
        { t: '∫dx', sub: () => [{ t: '∫dx', run: area('free') }, { t: 'Root', run: area('Root') }, { t: 'Intersection', run: area('Intersection') }, { t: 'Mixed', run: area('Mixed') }] },
        { t: 'y-Intercept', run: () => this.pick('y-Intercept', (c) => (Number.isFinite(c.f(0)) ? this.spots('y-Intercept', c, [0]) : ui.msg('Not Found'))) },
        { t: 'x-Cal', run: () => this.pick('x-Cal', (c) => ui.ask('x-Cal', [{ t: 'y' }], (y) => this.spots('x-Cal', c, C.roots((x) => c.f(x) - y, ...this.range(c)), c.f))) },
        { t: 'y-Cal', run: () => this.pick('y-Cal', (c) => ui.ask('y-Cal', [{ t: 'x' }], (x) => (Number.isFinite(c.f(x)) ? this.spots('y-Cal', c, [x]) : ui.msg('Math ERROR')))) },
      ];
    }
    tools(extra = []) {
      const gr = this.gr,
        w = gr.w;
      const line = (inv) => () => this.pick('Tangent', (c) => {
        this.startTrace('touch', { cs: [c], inv, name: inv ? 'NORMAL' : 'TANGENT', hint: 'Move, then [OK]' });
      });
      return [
        this.usable.length && { t: 'Trace', run: () => this.startTrace() },
        this.usable.length && { t: 'Graph Solve', sub: () => this.solve() },
        { t: 'View Window', run: () => this.window() },
        { t: 'Zoom', sub: () => [
          { t: 'Zoom Auto', run: () => this.auto() },
          { t: 'Zoom In', run: () => gr.zoom(0.5) }, { t: 'Zoom Out', run: () => gr.zoom(2) },
          { t: 'Zoom Square', run: () => {
            const hx = (w.xmax - w.xmin) / 2, hy = (hx * (this.height - 6)) / 378, m = (w.ymin + w.ymax) / 2;
            gr.saved = { ...w };
            Object.assign(w, { ymin: m - hy, ymax: m + hy });
          } },
          { t: 'Zoom Original', run: () => Object.assign(w, this.first) },
          { t: 'Zoom Previous', run: () => gr.saved && Object.assign(w, gr.saved) },
        ] },
        { t: 'Sketch', sub: () => [
          { t: 'Clear Screen', run: () => (gr.sketch = []) },
          { t: 'Tangent Line', run: line(false) }, { t: 'Normal Line', run: line(true) },
          { t: 'Vertical Line', run: () => ui.ask('Vertical Line', [{ t: 'x' }], (x) => gr.sketch.push({ v: x })) },
          { t: 'Horizontal Line', run: () => ui.ask('Horizontal Line', [{ t: 'y' }], (y) => gr.sketch.push({ h: y })) },
          { t: 'Plot', run: () => ui.ask('Plot', [{ t: 'x' }, { t: 'y' }], (x, y) => gr.sketch.push({ p: [x, y] })) },
        ] },
        ...extra,
      ];
    }
    window(first) {
      const w = this.gr.w;
      const presets = {
        Initialize: { xmin: -6.3, xmax: 6.3, xs: 1, ymin: -3.1, ymax: 3.1, ys: 1 },
        Trigonometric: () => {
          const t = C.perTurn();
          return { xmin: -1.5 * t, xmax: 1.5 * t, xs: t / 4, ymin: -1.6, ymax: 1.6, ys: 0.5 };
        },
        Standard: { xmin: -10, xmax: 10, xs: 1, ymin: -10, ymax: 10, ys: 1 },
      };
      // first: a button at the top of the list, such as Draw
      const list = (sel) => {
        const go = (k, t) => ({ t, val: `<u>${esc(dec(Number(w[k].toPrecision(9))))}</u>`, run: () => {
          const at = ui.last;
          ui.ask(t + ':', [{ t }], (v) => {
            const n = { ...w, [k]: v };
            if (n.xmin >= n.xmax || n.ymin >= n.ymax || n.t0 >= n.t1 || !(n.xs >= 0 && n.ys >= 0 && n.dt > 0)) throw new C.CalcError('Range ERROR');
            Object.assign(w, n);
            list(at);
          });
          ui.stack.at(-1).one = true;
        } });
        ui.menu('View Window', [
          first && { t: '', h: `<span class="go">${first.t}</span>`, cls: 'btn', run: first.run },
          { t: 'Pre-set Windows', sub: () => Object.entries(presets).map(([t, p]) => ({ t, run: () => (Object.assign(w, typeof p === 'function' ? p() : p), first && list(0)) })) },
          go('xmin', 'x Minimum'), go('xmax', 'x Maximum'), go('xs', 'x Scale'), go('ymin', 'y Minimum'), go('ymax', 'y Maximum'), go('ys', 'y Scale'),
          ...(this.param ? [go('t0', 'T/θ Minimum'), go('t1', 'T/θ Maximum'), go('dt', 'T/θ Pitch')] : []),
        ], { sel: sel || 0, next: first?.run });
      };
      list(0);
    }
    auto() {
      const w = this.gr.w;
      let lo = Infinity,
        hi = -Infinity;
      for (const c of this.usable) {
        const ys = Array.from({ length: 401 }, (_, i) => c.f(w.xmin + ((w.xmax - w.xmin) * i) / 400)).filter(Number.isFinite).sort((a, b) => a - b);
        if (!ys.length) continue;
        lo = Math.min(lo, ys[Math.floor(ys.length * 0.01)]);
        hi = Math.max(hi, ys[Math.floor((ys.length - 1) * 0.99)]);
      }
      if (lo > hi) return;
      const pad = (hi - lo) * 0.1 || 1;
      this.gr.saved = { ...w };
      Object.assign(w, { ymin: lo - pad, ymax: hi + pad, ys: niceStep(hi - lo + 2 * pad, 7) });
    }
    key(k) {
      const m = this.mode,
        gr = this.gr,
        w = gr.w;
      const arrows = { '←': -1, '→k': 1 }[k];
      if (!m) {
        const p = { '←': [-0.1, 0], '→k': [0.1, 0], '↑': [0, 0.1], '↓': [0, -0.1] }[k];
        if (p) return gr.pan(...p), true;
        if (k === '+' || k === '−') return gr.zoom(k === '+' ? 0.5 : 2), true;
        return false;
      }
      if (m.num) {
        if (k === 'EXE' || k === 'OK') {
          const x = m.num.empty ? m.p[0] : m.num.value().f;
          m.num = null;
          this.goTo(x);
          if (m.kind === 'trace' || m.kind === 'touch') return true;
        } else if (k === 'Back' || k === 'AC') return (m.num = null), true;
        else return m.num.key(k), true;
      }
      if (k === 'Back' || k === 'AC') return (this.mode = null), true;
      if (m.kind === 'pick') {
        if (k === '↑' || k === '↓') m.at = (m.at + (k === '↓' ? 1 : -1) + m.cs.length) % m.cs.length;
        if (k === 'OK' || k === 'EXE') {
          const c = m.cs[m.at];
          this.mode = null;
          m.then(c);
        }
        return true;
      }
      if (arrows) {
        if (m.xs) {
          m.n = (m.n + arrows + m.xs.length) % m.xs.length;
          m.p = [m.xs[m.n], C.tidyFloat((m.f || m.cs[0].f)(m.xs[m.n]), 1e-10)];
        } else if (!m.done) {
          const st = (w.xmax - w.xmin) / 126;
          this.goTo(C.tidyFloat(Math.round((m.p[0] + arrows * st) / st) * st, 1e-9));
          if (m.p[0] < w.xmin) gr.pan(-0.25, 0);
          if (m.p[0] > w.xmax) gr.pan(0.25, 0);
        }
        return true;
      }
      if ((k === '↑' || k === '↓') && m.kind === 'trace') {
        m.at = (m.at + (k === '↓' ? 1 : -1) + m.cs.length) % m.cs.length;
        this.goTo(m.p[0]);
        return true;
      }
      if (['trace', 'touch', 'area'].includes(m.kind) && !m.xs && !m.done && (/^[0-9.−π]$/.test(k) || k === '√' || k === 'frac')) {
        m.num = new Entry();
        m.ask = 'x';
        m.num.key(k);
        return true;
      }
      if (k === 'OK' || k === 'EXE') {
        if (m.kind === 'trace') gr.sketch.push({ p: m.p, c: m.cs[m.at].color, note: true });
        if (m.kind === 'touch') {
          const [x, y] = m.p;
          let d = C.tidyFloat(C.derivative(m.cs[0].f, x));
          if (m.inv && d === 0) gr.sketch.push({ v: x });
          else {
            if (m.inv) d = -1 / d;
            gr.sketch.push({ f: (t) => y + d * (t - x) });
            const c = C.tidyFloat(y - d * x);
            m.line = `y=${dec(d)}x${c < 0 ? '−' : '+'}${dec(Math.abs(c))}`;
          }
        }
        if (m.kind === 'area') {
          if (m.lower === undefined) {
            m.lower = m.p[0];
            m.name = 'UPPER';
            if (m.xs) this.key('→k');
          } else if (!m.done) {
            const [a, b] = [m.lower, m.p[0]];
            m.area = a < b ? [a, b] : [b, a];
            const v = C.tidyFloat(C.integrate(m.g, a, b));
            // breaking at every sign change gives the true shaded area as well
            const cuts = [m.area[0], ...C.roots(m.g, ...m.area), m.area[1]];
            const A = cuts.slice(1).reduce((s, c, i) => s + Math.abs(C.integrate(m.g, cuts[i], c)), 0);
            const five = (x) => dec(Number(x.toPrecision(5)));
            m.name = '';
            m.lines = [`LOWER=${five(a)}`, `UPPER=${five(b)}`, `∫dx=${five(v)}`, `▱=${five(C.tidyFloat(A))}`];
            m.hint = 'Press [↩] to finish';
            m.done = true;
            m.p = null;
          }
        }
        return true;
      }
      return true;
    }
  }

  // ---------- HOME ----------
  // drawn after the pictures in Casio's manual: n navy, b blue, o orange (f = filled)
  const ic = {
    Calculate: '<path class="b" d="M13 4l8 8m0-8l-8 8" stroke-width="3"/><path class="k" d="M31 8h12" stroke-width="2.400"/><path class="k" d="M37 2v3M37 11v3" stroke-width="3"/><path class="k" d="M10.500 21.500h13M17 15v13" stroke-width="3.200"/><path class="y" d="M31 21.500h12" stroke-width="3.200"/>',
    Statistics: '<path class="bf" d="M17 12V1.500A10.500 10.500 0 0 0 10 20z"/><circle cx="17" cy="12" r="11"/><path d="M17 1v11h11M17 12l-7.500 8"/><path d="M24 30V17h27v13z" fill="var(--g)" stroke="none"/><path class="nf" d="M25 29v-9h6v9zM33 29V15h6v14zM41 29V9h6v20z"/><path d="M23 29.500h27" stroke-width="2"/>',
    Distribution: '<path class="of" d="M9 27q7-4 10-15v15z"/><path d="M4 25C17 22 15 4 24 4s7 18 20 21M24 1v27"/><path d="M0 28.500h48" stroke-width="2"/>',
    Spreadsheet: '<path class="bf" d="M13 10h9v6h-9z"/><path class="of" d="M33 16h9v6h-9z"/><path d="M5 3h38v26H5zM5 9.500h38M11 16h32M11 22.500h32M11.500 3v26M22 9.500V29M32.500 9.500V29" stroke-width="2"/>',
    'Graph&Table': '<path class="b" d="M5 19Q9 2 14 3t9 16M27 10V1" stroke-width="3"/><path d="M0 17L32 4" stroke-width="1.800"/><path d="M24 13h24v16H24z" class="nf"/><path d="M27 18.500h8.500v8H27zM37.500 18.500H46v8h-8.500z" fill="var(--g)" stroke="none"/><path d="M29 21h4.500M29 24.300h4.500M39.500 21H44M39.500 24.300H44" stroke-width="1.600"/>',
    'Dyna Graph': '<path d="M4 5q19 41 40 0M24 1v28M0 25.500h48"/><path class="o" d="M15 4q8 43 18 0" stroke-width="3.200"/>',
    'Conic Graphs': '<path d="M24 1L6.500 24M24 1l17 23M24 28.500c-10 0-17-3-17.500-6 1-2.500 6-4.500 12-5M41 24c-1 2.500-8 4.500-17 4.500"/><path class="bf" d="M31 10q-6 1-12 9l13 9z"/><path d="M31 10v18M31.500 10q-6 1-12.500 8.500L32 28"/>',
    '3D Graph': '<path d="M10 11H8L2 26h40l5-15h-9"/><path d="M10 17a14 14 0 0 1 28 0z" fill="var(--g)" stroke="none"/><path d="M10 17a14 14.500 0 0 1 28 0"/><ellipse class="of" cx="24" cy="17.500" rx="14" ry="4.500"/><ellipse cx="24" cy="17.500" rx="14" ry="4.500"/><path d="M14 26.500q10 7 20 0"/>',
    Recursion: '<text x="24" y="12">u<tspan font-size="11">n</tspan> =</text><text x="24" y="28"><tspan class="ot">A</tspan><tspan font-size="11">n</tspan>+<tspan class="ot">B</tspan></text>',
    Equation: '<text x="24" y="14" font-size="15"><tspan class="bt">a</tspan>X<tspan font-size="8" dy="-6">2</tspan><tspan dy="6">+</tspan><tspan class="bt">b</tspan>X</text><text x="24" y="28" font-size="15">+<tspan class="bt">c</tspan>=0</text>',
    'Num Ineq': '<text x="26" y="21" font-size="16"><tspan class="ot">a</tspan>&lt;X&lt;<tspan class="ot">b</tspan></text>',
    Python: '<path class="nf" d="M18 1h11q5 0 5 5v7q0 3-4 3H19q-5 0-5 5v1h-2q-3-6 0-12h12V8.500H17V4q0-3 1-3z"/><path class="nf" d="M30 30H20q-5 0-5-4v-6q0-3 4-3h11q5 0 5-5v-2h2q4 6 0 12.500H25V24h7v3q0 3-2 3z"/><path d="M20 4.500v.1M29 26.500v.1" stroke="var(--g)" stroke-width="2.600"/>',
    'Base-N': '<path d="M12 27h9v-5h11v-5h12v-5"/><text x="5" y="29" font-size="12">2</text><text x="16" y="24" font-size="12" class="ot">8</text><text x="28" y="19" font-size="12" class="bt">10</text><text x="41" y="13" font-size="12">16</text>',
    Financial: '<path d="M3 8h33v18H3z"/><text x="19.500" y="22" font-size="14" class="bt">£</text><path class="o" d="M12 30h30V13" stroke-width="2.600"/>',
    Geometry: '<path d="M4 26C2 12 14 3 25 3s22 9 20 23z"/><path class="b" d="M7 24L30 7l13 15" stroke-width="2.400"/>',
    Database: '<path class="bf" d="M4 2h5v5H4zM39 2h5v5h-5zM25 9h5v5h-5zM32 9h5v5h-5zM39 9h5v5h-5zM32 16h5v5h-5zM39 16h5v5h-5zM39 23h5v5h-5z"/><path class="nf" d="M4 9h5v5H4zM4 16h5v5H4zM4 23h5v5H4zM11 16h5v5h-5zM11 23h5v5h-5zM18 16h5v5h-5zM18 23h5v5h-5zM25 16h5v5h-5zM25 23h5v5h-5zM32 23h5v5h-5z"/><text x="17" y="13" font-size="14">H</text>',
    'Prob Sim': '<path d="M4 13l12-5 9 5v13l-10 4-11-5zM4 13l11 5 10-5M15 18v12"/><path class="bf" d="M9 21h2.500v2.500H9zM19 21h2.500v2.500H19zM14 11.500h3v2h-3z"/><circle class="o" cx="36" cy="14" r="9" stroke-width="2.400"/><path d="M31 19l10-10"/>',
    'E-CON5': '<path d="M1 16h9l4-11 7 21 6-17 4 9h16" stroke-width="2.200"/>',
    Memory: '<path class="nf" d="M3 6h16l4 4h20v18H3z"/><path d="M8 15h30M8 20h30" stroke="var(--g)"/>',
    System: '<circle cx="24" cy="15" r="9" stroke-width="4"/><path d="M24 1v5M24 24v5M10 15h5M33 15h5M14 5l4 4M30 21l4 4M34 5l-4 4M18 21l-4 4" stroke-width="3.500"/>',
    'Exam Mode': '<path d="M9 2h26v27H9z"/><path d="M14 9h16M14 15h9" /><path class="o" d="M21 20l5 6L41 9" stroke-width="3.200"/>',
  };
  const homeScreen = () => {
    const top = Math.max(0, Math.min(Math.floor(HOME.length / 4) - 2, Math.floor(ui.home / 4) - 1));
    ui.homeTop = Math.floor(ui.home / 4) < (ui.homeTop || 0) ? Math.floor(ui.home / 4) : Math.floor(ui.home / 4) > (ui.homeTop || 0) + 2 ? Math.floor(ui.home / 4) - 2 : ui.homeTop || 0;
    return `<div class="homes">${HOME.slice(ui.homeTop * 4, ui.homeTop * 4 + 12)
      .map((n, j) => {
        const i = ui.homeTop * 4 + j;
        return `<div class="app ${i === ui.home ? 'sel' : ''} ${apps[n] ? '' : 'none'}" data-app="${i}"><div class="ico"><svg viewBox="0 0 50 31">${ic[n]}</svg><em>${'123456789ABCDEFGHIJKLMNOP'[i]}</em></div><span>${esc(n)}</span></div>`;
      })
      .join('')}<div class="bar" style="top:${(ui.homeTop / 6) * 100}%;height:50%"></div></div>`;
  };

  // ---------- the whole screen ----------
  const battery = '<svg class="bat" viewBox="0 0 12 18"><path d="M4 1h4v2h3v14H1V3h3z" fill="none" stroke="#fff" stroke-width="1.5"/><path d="M3 5h6v10H3z" fill="#fff"/></svg>';
  const chevrons = '<svg class="up" viewBox="0 0 16 16"><circle cx="8" cy="8" r="7.500" fill="#f6f7f4"/><path d="M4 8l4-4 4 4M4 12l4-4 4 4" fill="none" stroke="#000" stroke-width="1.700"/></svg>';
  // a graph takes the whole screen while it is being traced, or once the tabs have been put away
  const full = (a) => a.full?.() || !!(ui.drawn && (a.hidden || a.view?.().mode));
  function status(a) {
    if (!ui.app) return `${battery}${ui.opt.country && ui.opt.country !== 'International' ? `<span class="land">${{ 'United Kingdom': 'UK', 'United States': 'US' }[ui.opt.country]}</span>` : ''}<strong>HOME</strong>`;
    const mode = ui.drawn && a.view?.().mode;
    if (mode) return `${battery}<span class="hint">${mode.kind === 'pick' ? '[▲][▼]: Choose graph, [OK]' : mode.hint || '[OK]: Show coordinates'}</span>`;
    if (a.bare) return battery + (a.head?.() ? `<span class="hint">${a.head()}</span>` : '');
    if (a.head?.()) return `${battery}<span class="hint">${a.head()}</span>${full(a) && a.tabs ? chevrons : ''}`;
    if (a.money) return `${battery}<span style="margin-left:92px">${S.display}</span>${a.tab ? '<span class="sp" style="margin-left:auto;margin-right:78px">365</span>' : ''}`;
    const key = a.typing?.()?.mark ? '<span class="sh"><svg width="8" height="11" viewBox="0 0 8 11" fill="none" stroke="#000"><path d="M.5 2h7v8.5h-7z"/><path d="M2.5 1.5h3" stroke-width="3"/></svg></span>' : ui.shift ? '<span class="sh">S</span>' : ui.alpha || ui.lock ? `<span class="al">A${ui.lock ? '🔒︎' : ''}</span>` : '';
    return `${battery}<span class="kk">${key}</span>${a.pi && S.pi ? '<span class="sp">√π</span>' : '<span class="sp no"></span>'}<span>${S.angle}</span><span>${S.display}</span><span class="fc ${S.fraction}"><i></i><i></i></span>${a.cx ? `<span>${S.complex}</span>` : ''}${a.sheet ? '<span style="margin-left:-5px">SHEET</span>' : ''}${a.tabs && full(a) ? chevrons : ''}`;
  }
  function tabs(a) {
    const t = a.tabs,
      i = a.tab;
    if (!t || full(a)) return full(a) && !a.view().mode ? '<div class="peek"></div>' : '';
    const ring = !a.oneway,
      last = i > 0 && i === t.length - 1; // the last tab shows the one before it
    const name = (n) => (typeof t[n] === 'function' ? t[n]() : t[n]);
    const more = '<svg class="more" viewBox="0 0 8 24"><path d="M1 0l5 12-5 12"/></svg>';
    const back = `<i data-key="Prev">${ring || i > 0 ? '<svg viewBox="0 0 16 16"><path d="M2 3v10M14 8H5M9 4L5 8l4 4"/></svg>' : ''}${last ? (ring ? '<svg class="more" viewBox="0 0 8 24"><path d="M7 5v14"/></svg>' : more) : ''}</i>`;
    const on = '<svg viewBox="0 0 16 16"><path d="M14 3v10M2 8h9M7 4l4 4-4 4"/></svg>';
    if (last) return `<div class="tabs last ${ring ? 'ring' : 'way'}">${back}<div class="t" data-key="Prev">${name(i - 1)}</div><div class="t on">${name(i)}</div><i data-key="Next">${ring ? on : ''}</i></div>`;
    return `<div class="tabs ${ring ? 'ring' : 'way'}">${back}<div class="t on ${i > 0 && !ring ? 'cut' : ''}">${name(i)}</div><div class="t ${!ring && t[i + 2] === undefined ? 'end' : ''}" data-key="Next">${name(i + 1)}${!ring && t[i + 2] !== undefined ? more : ''}</div><i data-key="Next">${on}</i></div>`;
  }
  const lcd = $('lcd');
  function render() {
    const a = ui.app;
    document.body.classList.toggle('shifted', ui.shift);
    document.body.classList.toggle('alphed', ui.alpha || ui.lock);
    if (!ui.on) return (lcd.innerHTML = ''), lcd.classList.add('off');
    lcd.classList.remove('off');
    let body;
    try {
      body = a ? a.html() : homeScreen();
    } catch (err) {
      body = '';
      if (!(err instanceof C.CalcError)) console.error(err);
      if (!ui.stack.length) ui.msg(err instanceof C.CalcError ? err.message : 'Syntax ERROR');
    }
    ui.drawn = !!a?.view && body.includes('id="cv"');
    const over = ui.stack.map((m, i) => {
      const inner = m.note ? `<div class="pop note"><h4>${esc(m.title)}</h4><p>${m.html || esc(m.note)}</p><div class="ok sel" data-key="OK">OK</div></div>` : m.html();
      return i === ui.stack.length - 1 ? `<div class="veil">${inner}</div>` : '';
    }).join('');
    lcd.innerHTML = `<div class="stat">${status(a || {})}</div><div class="body ${!a?.tabs || full(a) ? 'full' : ''} ${ui.opt.numbers ? '' : 'nonum'}">${body}</div>${a ? tabs(a) : ''}${over}`;
    const cv = $('cv');
    if (cv && a?.view) a.view().paint(cv);
    const c = lcd.querySelector('.veil .caret, .veil .slot.on') || lcd.querySelector('.caret, .slot.on');
    if (c) {
      // keep the cursor in sight in a long line
      const box = c.closest('.line, .fv, .foot, .val');
      if (box) {
        const [p, q] = [c.getBoundingClientRect(), box.getBoundingClientRect()];
        const z = q.width / box.offsetWidth || 1;
        if (p.right > q.right - 8 * z) box.scrollLeft += (p.right - q.right) / z + 30;
      }
    }
    // a line too long for the screen ends in a blue arrow
    lcd.querySelectorAll('.hist .line').forEach((n) => (n.classList.contains('ans') ? n.firstElementChild.offsetWidth : n.scrollWidth - n.scrollLeft) > n.clientWidth + 1 && n.classList.add('more'));
    lcd.querySelectorAll('.line.now, .line.sel').forEach((n) => n.scrollIntoView({ block: 'nearest', inline: 'nearest' }));
    lcd.scrollTop = 0;
    $('say').textContent = a ? '' : HOME[ui.home];
    ui.after?.();
  }

  // ---------- keys ----------
  const shield = (f) => {
    try {
      f();
    } catch (err) {
      if (!(err instanceof C.CalcError)) console.error(err);
      ui.msg(err instanceof C.CalcError ? err.message : 'Syntax ERROR', 'ERROR');
    }
  };
  function choose(m, i) {
    const it = m.items[i];
    if (!it) return;
    m.sel = ui.last = i;
    if (it.sub) {
      const items = (typeof it.sub === 'function' ? it.sub() : it.sub).filter(Boolean);
      const inside = ui.stack[0]?.stay ? 'Settings > ' + it.t : items.some((x) => 'on' in x) ? it.t + ':' : it.t;
      return items.length ? ui.menu(it.title || inside, items) : ui.msg('No Data');
    }
    const settings = ui.stack[0]?.stay;
    ui.close(true);
    it.run?.();
    // SETTINGS stays open after a choice, so several can be changed in one go
    if (settings && !ui.stack.length) press('SETTINGS');
  }
  function press(k, raw = false) {
    if (ui.onkey?.(k)) return;
    if (!ui.on) {
      if (k === 'ON') ui.on = true;
      return render();
    }
    if (k === 'SHIFT' && !raw) {
      ui.shift = !ui.shift;
      ui.alpha = false;
      return render();
    }
    if (k === 'ALPHA' && !raw) {
      if (ui.shift) ((ui.lock = true), (ui.shift = false));
      else if (ui.lock) ui.lock = false;
      else ui.alpha = !ui.alpha;
      return render();
    }
    const arrow = ['↑', '↓', '←', '→k', 'OK', 'EXE', 'DEL', 'Back', 'AC', 'HOME', 'ON', 'Prev', 'Next', 'PageUp', 'PageDown', 'SETTINGS', 'CATALOG', 'TOOLS', 'VARIABLE'].includes(k);
    let far = false;
    if (!raw) {
      if (ui.shift) (SHIFT[k] ? (k = SHIFT[k]) : (far = arrow), (ui.shift = false));
      else if ((ui.alpha || ui.lock) && ALPHA[k]) k = ALPHA[k];
      if (!arrow) ui.alpha = false;
    }
    shield(() => act(k, far));
    render();
  }
  function act(k, far) {
    const top = ui.stack.at(-1),
      a = ui.app;
    if (k === 'HOME') {
      ui.stack = [];
      ui.app = null;
      ui.lock = ui.alpha = false;
      return;
    }
    if (k === 'OFF') return (ui.on = false);
    if (k === 'ON') return ui.stack.length ? ui.close(true) : 0;
    if (top) {
      if (k === 'Back') return ui.close();
      if (k === 'AC') return ui.close(true);
      if (top.note) return ['OK', 'EXE'].includes(k) ? ui.close() : 0;
      if (top instanceof Menu) {
        if (k === 'Next' && top.next) return ui.close(true), top.next();
        if (k === '↑' || k === '↓') return top.move(k === '↑' ? -1 : 1);
        if (k === 'PageUp' || k === 'PageDown') return top.move(k === 'PageUp' ? -5 : 5);
        if (k === '←') return ui.stack.length > 1 && ui.close();
        if (k === 'OK' || k === 'EXE' || (k === '→k' && top.items[top.sel]?.sub)) return choose(top, top.sel);
        const i = top.letter(LETTER[k] || k);
        if (i >= 0) return choose(top, i);
      }
      if (top instanceof Ask) {
        const f = top.fields[top.sel];
        const last = top.fields.length;
        if (k === 'OK' || k === 'EXE') {
          top.commit();
          if (top.one) return ui.close(), top.finish();
          if (top.sel < last) top.sel++;
          else {
            ui.close();
            top.finish();
          }
          return;
        }
        if (top.one && (k === '↑' || k === '↓')) return f.e.key(k);
        if (k === '↑' || k === '↓') {
          if (f && !f.e.empty && f.e.key(k)) return;
          top.commit();
          return (top.sel = Math.max(0, Math.min(last, top.sel + (k === '↑' ? -1 : 1))));
        }
        if (k === 'CATALOG') return;
        if (f) f.e.key(k);
      }
      if (['SETTINGS', 'CATALOG', 'TOOLS', 'VARIABLE'].includes(k)) ui.close(true);
      else return;
    }
    if (!a) {
      const n = HOME.length,
        d = { '←': -1, '→k': 1, '↑': -4, '↓': 4, PageUp: -12, PageDown: 12 }[k];
      if (d) return (ui.home = Math.abs(d) === 1 ? (ui.home + d + n) % n : Math.max(0, Math.min(n - 1, ui.home + d)));
      if (k === 'OK' || k === 'EXE') return ui.start(HOME[ui.home]);
      const i = '123456789ABCDEFGHIJKLMNOP'.indexOf(LETTER[k] || k);
      if (i >= 0 && i < n) return ui.start(HOME[(ui.home = i)]);
      return;
    }
    if (k === 'SETTINGS') {
      ui.menu('Settings', [...(a.settings || ['angle', 'display', 'fraction', 'complex', 'format', 'numbers'])].sort((p, q) => ORDER.indexOf(p) - ORDER.indexOf(q)).map((s) => common[s]()).filter(Boolean));
      return (ui.stack[0].stay = true);
    }
    if (k === 'CATALOG') return catalog();
    if (k === 'VARIABLE') return variables();
    if (k === 'TOOLS') {
      const items = (a.tools?.() || []).filter(Boolean);
      return items.length ? ui.menu('Tools', items) : ui.msg('No tools on this screen.');
    }
    const e = a.typing?.();
    if (k === 'CAPT') return ui.msg('Screen capture is not in the emulator.');
    if (k === 'CLIP') return e && (e.mark = { path: e.path.map((p) => [...p]), i: e.i });
    if (e?.mark) {
      // SHIFT 0 starts a pick, the arrows stretch it, OK offers Copy and Cut
      if (k === 'OK') {
        const done = (cut) => () => {
          const got = e.take(cut);
          if (got.length) ui.clip = got;
        };
        return ui.menu('Clip:', [{ t: 'Copy', run: done(false) }, { t: 'Cut', run: done(true) }]);
      }
      if (k === 'Back' || k === 'AC') return (e.mark = null);
      if (!['←', '→k', '↑', '↓'].includes(k)) e.mark = null;
    }
    if (k === 'PASTE') return ui.clip && a.entry?.()?.put(...ui.clip);
    if (far && (k === '←' || k === '→k') && e) return e.home(k === '→k');
    if (ui.drawn && a.tabs && !a.view().mode && (k === 'PageDown' || k === 'PageUp')) return (a.hidden = k === 'PageDown');
    if (a.key(k, far)) return;
    if (ui.drawn && a.tabs && !a.view().mode && (k === 'OK' || k === 'EXE' || k === 'AC')) return (a.hidden = true);
    if ((k === 'Next' || k === 'Prev') && a.tabs) {
      const n = a.tabs.length,
        to = a.tab + (k === 'Next' ? 1 : -1);
      if (a.oneway && (to < 0 || to >= n)) return;
      if (a.go) return a.go((to + n) % n, k);
      return ui.tab((to + n) % n);
    }
    if (k === 'Back' && a.tabs && a.oneway && a.tab > 0) return ui.tab(a.tab - 1);
  }

  Object.assign(ui, { press, render, View, HOME, common, tick, keep, shield, names });

  // ---------- pointer and computer keyboard ----------
  lcd.addEventListener('click', (ev) => {
    const t = ev.target.closest('[data-key],[data-pick],[data-app],[data-row],[data-cell]');
    if (!t) return;
    const top = ui.stack.at(-1),
      d = t.dataset;
    if (d.key) return press(d.key, true);
    if (ui.guided?.()) return; // practice follows the keys
    shield(() => {
      if (d.pick !== undefined && top instanceof Menu) choose(top, +d.pick);
      else if (d.pick !== undefined && top) {
        top.commit();
        top.sel = +d.pick;
        if (top.sel === top.fields.length) act('OK');
      } else if (d.app) ui.start(HOME[(ui.home = +d.app)]);
      else if (!top && d.row !== undefined) {
        const f = ui.app.form?.();
        if (f) {
          if (f.sel !== +d.row) f.commit();
          f.sel = +d.row;
          if (!f.rows[f.sel].num) act('OK');
        } else if (ui.app.choose) ui.app.choose(+d.row);
      } else if (!top && d.cell) {
        const g = ui.app.grid?.();
        if (g) {
          g.commit();
          [g.r, g.c] = d.cell.split(',').map(Number);
        }
      }
    });
    render();
  });
  // drag a graph with the mouse or a finger, scroll to zoom
  let drag = null;
  lcd.addEventListener('pointerdown', (ev) => {
    if (ev.target.id === 'cv' && ui.app?.view && !ui.stack.length) drag = [ev.clientX, ev.clientY, ev.target.getBoundingClientRect()];
  });
  window.addEventListener('pointermove', (ev) => {
    if (!drag) return;
    const [x, y, box] = drag; // a finger or mouse moves the window
    if (Math.hypot(ev.clientX - x, ev.clientY - y) < 2) return;
    ui.app.view().gr.pan(-(ev.clientX - x) / box.width, (ev.clientY - y) / box.height);
    drag = [ev.clientX, ev.clientY, box];
    ui.app.view().paint($('cv'));
  });
  window.addEventListener('pointerup', () => (drag = null));
  lcd.addEventListener('wheel', (ev) => {
    if (ev.target.id === 'cv' && ui.app?.view && !ui.stack.length) {
      ev.preventDefault();
      ui.app.view().gr.zoom(ev.deltaY > 0 ? 1.15 : 1 / 1.15);
      ui.app.view().paint($('cv'));
    }
  }, { passive: false });
  const KEYS = { Enter: 'EXE', Backspace: 'DEL', Delete: 'AC', Escape: 'Back', ArrowUp: '↑', ArrowDown: '↓', ArrowLeft: '←', ArrowRight: '→k', '*': '×', '/': 'frac', '-': '−', '^': '^', Home: 'HOME', PageUp: 'PageUp', PageDown: 'PageDown', F1: 'TOOLS', F2: 'CATALOG', F3: 'SETTINGS', F4: 'VARIABLE', F5: 'FORMAT', '[': 'Prev', ']': 'Next', '\\': '÷' };
  let word = '';
  window.addEventListener('keydown', (ev) => {
    if (ev.ctrlKey || ev.metaKey || ev.altKey || ev.target.closest('input,textarea,select')) return;
    let k = KEYS[ev.key] || ev.key;
    if (k.length > 1 && !Object.values(KEYS).includes(k)) return;
    ev.preventDefault();
    if (/^[a-z]$/.test(k)) {
      // typing sin, cos, tan, ln, log, sqrt, pi or ans on a computer works too
      word = (word + k).slice(-5);
      const names = { sin: 'sin', cos: 'cos', tan: 'tan', ln: 'ln', log: 'log', sqrt: '√', pi: 'π', ans: 'Ans', int: 'int', abs: 'abs' };
      const hit = Object.keys(names).find((n) => word.endsWith(n));
      if (hit) {
        const e = ui.app?.typing?.();
        for (let i = 1; i < hit.length; i++) if (['x', 'e', 'i', 'r', 'n', 't'].includes(hit[i - 1]) && e) e.key('DEL');
        word = '';
        return press(names[hit], true);
      }
      if ('xeirnt'.includes(k) && ui.app && !ui.stack.length) return press(k, true);
      if (ui.stack.length || !ui.app) return press(k.toUpperCase(), true);
      return;
    }
    word = '';
    if (/^[A-Z]$/.test(k) && k === 'X') k = 'x';
    flash(k);
    press(k, true);
  });
  // the graph is a picture, so its letters must be there before it is drawn
  Promise.all(['LCDtext', 'LCDfine', 'LCDxs', 'LCDx', 'LCDmono'].map((n) => document.fonts.load(`17px ${n}`))).then(render, () => {});
  const flash = (k) => {
    const b = document.querySelector(`#keys [data-k="${CSS.escape(k)}"]`);
    if (!b) return;
    b.classList.add('hit');
    setTimeout(() => b.classList.remove('hit'), 110);
  };
})();

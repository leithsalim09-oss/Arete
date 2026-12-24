// The calculator itself: keys, status bar, tabs, menus and the HOME screen. Apps register in window.CGA.
(function () {
  const C = window.CG,
    { Menu, Ask, Entry, Graph, esc, maths, value, dec, PEN, niceStep } = window.CGS;
  const $ = (id) => document.getElementById(id);
  const apps = (window.CGA = {});
  const SHIFT = { x: '→', frac: 'mixed', '√': 'root', '^': 'logb', 'x²': 'log', exp: 'ln', ',': ':', sin: 'asin', cos: 'acos', tan: 'atan', '(': '=', 7: 'π', 8: '∠', 9: 'i', DEL: 'INS', AC: 'OFF', 4: '[', 5: ']', 1: 'r', 2: 'θ', '+': '°', '−': '−', 0: 'CLIP', '.': 'PASTE', FORMAT: 'FMENU', EXE: '≈', ALPHA: 'LOCK' };
  const ALPHA = { x: 'A', frac: 'B', '√': 'C', '^': 'D', 'x²': 'E', exp: 'F', ',': 'G', sin: 'H', cos: 'I', tan: 'J', '(': 'K', ')': 'L', 7: 'M', 8: 'N', 9: 'O', 4: 'P', 5: 'Q', 6: 'R', '×': 'S', '÷': 'T', 1: 'U', 2: 'V', 3: 'W', '+': 'x', '−': 'Y', 0: 'Z', FORMAT: 'Ans' };
  const HOME = ['Calculate', 'Statistics', 'Distribution', 'Spreadsheet', 'Graph&Table', 'Dyna Graph', 'Conic Graphs', '3D Graph', 'Recursion', 'Equation', 'Num Ineq', 'Python', 'Base-N', 'Financial', 'Geometry', 'Database', 'Prob Sim', 'E-CON5', 'Memory', 'System', 'Exam Mode'];
  const ui = (window.CGU = {
    app: null, stack: [], shift: false, alpha: false, lock: false, on: true, home: 0, clip: null, pins: [], recent: [], opt: { grid: 'Line', axes: 'Scale', label: true, deriv: false, coord: true, eq: true, sigma: false, union: true, format: 'Decimal', numbers: true, simul: false },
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
      try {
        a.show?.(i);
      } catch (err) {
        // stay where the mistake can be put right
        if (a.tab === i) a.tab = was;
        throw err;
      }
    },
  });
  const tick = (label, options, get, set, live = true) => live && { t: label, right: undefined, sub: () => options.map((o) => ({ t: String(o), on: get() === o, run: () => set(o) })) };

  // ---------- SETTINGS ----------
  const S = C.S;
  const common = {
    angle: () => tick('Angle', ['Degree', 'Radian', 'Gradian'], () => ({ Deg: 'Degree', Rad: 'Radian', Gra: 'Gradian' })[S.angle], (v) => {
      S.angle = { Degree: 'Deg', Radian: 'Rad', Gradian: 'Gra' }[v];
      keep();
    }),
    pi: () => tick('π Result', ['On', 'Off'], () => (S.pi ? 'On' : 'Off'), (v) => ((S.pi = v === 'On'), apps.Calculate.wipe(), keep())),
    display: () => ({
      t: 'Display',
      sub: () => ['Fix', 'Sci', 'Norm'].map((k) => ({ t: k, sub: () => (k === 'Norm' ? [1, 2] : k === 'Fix' ? [0, 1, 2, 3, 4, 5, 6, 7, 8, 9] : [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]).map((n) => ({ t: k + n, on: S.display === k + n, run: () => ((S.display = k + n), keep()) })) })),
    }),
    fraction: () => tick('Fraction Result', ['d/c', 'a b/c'], () => (S.fraction === 'mixed' ? 'a b/c' : 'd/c'), (v) => ((S.fraction = v === 'd/c' ? 'improper' : 'mixed'), keep())),
    complex: () => tick('Complex Mode', ['Real', 'a+bi', 'r∠θ'], () => S.complex, (v) => ((S.complex = v), keep())),
    format: () => tick('FORMAT Key', ['Decimal', 'Format Menu'], () => ui.opt.format, (v) => ((ui.opt.format = v), keep())),
    numbers: () => tick('Show Option Numbers', ['On', 'Off'], () => (ui.opt.numbers ? 'On' : 'Off'), (v) => ((ui.opt.numbers = v === 'On'), keep())),
    q: () => tick('Q1Q3 Type', ['Standard', 'OnData'], () => S.q, (v) => ((S.q = v), keep())),
    sigma: () => onoff('Σ Display', 'sigma'),
    deriv: () => onoff('Derivative', 'deriv'),
    coord: () => onoff('Coord', 'coord'),
    eq: () => onoff('Show Equation', 'eq'),
    grid: () => tick('Grid', ['On', 'Off', 'Line'], () => ui.opt.grid, (v) => ((ui.opt.grid = v), keep())),
    axes: () => tick('Axes', ['On', 'Off', 'Scale'], () => ui.opt.axes, (v) => ((ui.opt.axes = v), keep())),
    union: () => tick('Ineq Region Type', ['Intersection', 'Union'], () => (ui.opt.union ? 'Union' : 'Intersection'), (v) => ((ui.opt.union = v === 'Union'), keep())),
  };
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

  // ---------- CATALOG ----------
  // [name, what it inserts, commas]. Templates have no bracket.
  const CAT = {
    'Function Analysis': [['1st Derivative(d/dx)', 'diff'], ['2nd Derivative(d²/dx²)', 'diff2'], ['Integration(∫)', 'int'], ['Summation(Σ)', 'sum'], ['Solve Equation(SolveN)', 'SolveN('], ['Solve Equation(Solve)', 'Solve(', 1], ['Remainder', 'Rmdr'], ['Integer Part of Quotient', 'Int÷'], ['Function Minimum', 'FMin(', 2], ['Function Maximum', 'FMax(', 2], ['Logarithm(logab)', 'logb'], ['Logarithm(log)', 'log('], ['Natural Log(ln)', 'ln(']],
    Probability: [['Factorial(!)', '!'], ['Permutation(P)', 'nPr'], ['Combination(C)', 'nCr'], ['Random Number', 'Ran#'], ['Random Integer', 'RanInt#(', 1], ['Random Normal', 'RanNorm#(', 1], ['Random Binomial', 'RanBin#(', 1], ['Random List', 'RanList#(']],
    'Numeric Calc': [['Absolute Value', 'abs'], ['Greatest Common Divisor', 'GCD(', 1], ['Least Common Multiple', 'LCM(', 1], ['Integer Part', 'Int('], ['Fraction Part', 'Frac('], ['Round', 'Rnd('], ['Largest Integer', 'Intg('], ['Round to a Set Place', 'RndFix(', 1], ['Modulo', 'MOD(', 1], ['Power Root(ˣ√)', 'root'], ['Cube Root', 'cbrt'], ['Mixed Fraction', 'mixed']],
    Vector: [['Vector', 'Vct'], ['Dot Product', 'DotP(', 1], ['Cross Product', 'CrossP(', 1], ['Angle', 'Angle(', 1], ['Unit Vector', 'UnitV('], ['Norm', 'Norm(']],
    Matrix: [['Matrix', 'Mat'], ['Inverse(⁻¹)', '⁻¹'], ['Determinant', 'Det('], ['Transpose', 'Trn('], ['Identity', 'Identity('], ['Row Echelon Form', 'Ref('], ['Reduced Row Echelon', 'Rref('], ['Augment', 'Augment(', 1], ['Dimension', 'Dim(']],
    'Complex Number': [['Absolute Value', 'abs'], ['Argument', 'Arg('], ['Conjugate', 'Conjg('], ['Real Part', 'ReP('], ['Imaginary Part', 'ImP('], ['Imaginary Unit(i)', 'i'], ['Angle(∠)', '∠']],
    Statistics: [['List Braces', '{'], ['List', 'List'], ['Dimension', 'Dim('], ['Sequence', 'Seq(', 4], ['Minimum', 'Min('], ['Maximum', 'Max('], ['Mean', 'Mean('], ['Median', 'Median('], ['Augment', 'Augment(', 1], ['Sum', 'Sum('], ['Product', 'Prod('], ['Cumulative Sum', 'Cuml('], ['Percentage', 'Percent('], ['Differences(ΔList)', 'ΔList('], ['Sample Std Deviation', 'StdDev('], ['Population Std Deviation', 'StdDevσ('], ['Sample Variance', 'Variance('], ['Population Variance', 'Varianceσ(']],
    Distribution: [['Normal Probability P(t)', 'P('], ['Normal Probability Q(t)', 'Q('], ['Normal Probability R(t)', 'R('], null, ['Normal Probability Density', 'NormPD(', 2], ['Normal Cumulative Dist', 'NormCD(', 3], ['Inverse Normal Cumulative Dist', 'InvNormCD(', 2], ['Student-t Prob Density', 'tPD(', 1], ['Student-t Cumulative Dist', 'tCD(', 2], ['Inverse Student-t Cumulative Dist', 'InvTCD(', 1], ['χ² Probability Density', 'ChiPD(', 1], ['χ² Cumulative Dist', 'ChiCD(', 2], ['Inverse χ² Cumulative Dist', 'InvChiCD(', 1], ['F Probability Density', 'FPD(', 2], ['F Cumulative Dist', 'FCD(', 3], ['Inverse F Cumulative Dist', 'InvFCD(', 2], ['Binomial Probability', 'BinomialPD(', 2], ['Binomial Cumulative Dist', 'BinomialCD(', 3], ['Inverse Binomial Cumulative Dist', 'InvBinomialCD(', 2], ['Poisson Probability', 'PoissonPD(', 1], ['Poisson Cumulative Dist', 'PoissonCD(', 2], ['Inverse Poisson Cumulative Dist', 'InvPoissonCD(', 1], ['Geometric Probability', 'GeoPD(', 1], ['Geometric Cumulative Dist', 'GeoCD(', 2], ['Inverse Geometric Cumulative Dist', 'InvGeoCD(', 1], ['Hypergeometric Probability', 'HypergeoPD(', 3], ['Hypergeometric Cumulative Dist', 'HypergeoCD(', 4], ['Inverse Hypergeometric Cumulative', 'InvHypergeoCD(', 3]],
    'Angle/Coord/Sexa': [['Degrees(°)', '°'], ['Radians(ʳ)', 'ʳ'], ['Gradians(ᵍ)', 'ᵍ'], ['Rectangular to Polar', 'Pol(', 1], ['Polar to Rectangular', 'Rec(', 1]],
    'Hyperbolic Calc': [['sinh', 'sinh('], ['cosh', 'cosh('], ['tanh', 'tanh('], ['sinh⁻¹', 'asinh('], ['cosh⁻¹', 'acosh('], ['tanh⁻¹', 'atanh(']],
    Symbol: ['=', '≠', '<', '>', '≤', '≥', '→', ',', '%', '{', '}', '[', ']', 'e', 'i', 'π', 'n', 't', 'r', 'θ'].map((s) => [s, s]),
  };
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
      { t: 'History', right: ui.recent.length ? '›' : 'No Data', run: () => ui.recent.length && ui.menu('Catalog > History', ui.recent.map(([n, s]) => ({ t: n, run: () => insert(s, n) }))) },
      ...Object.entries(CAT).map(([k, l]) => ({ t: k, title: 'Catalog > ' + k, sub: () => l.filter(Boolean).map(([n, ...s]) => ({ t: n, run: () => insert(s, n) })) })),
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
      return `<canvas id="cv" style="height:${this.tall || 168}px"></canvas>${m?.num ? `<div class="ptnum"><span>${m.ask}=</span><span class="mono sm">${m.num.html()}</span></div>` : ''}`;
    }
    paint(cv) {
      const gr = this.gr;
      gr.grid = ui.opt.grid;
      gr.axes = ui.opt.axes;
      gr.begin(cv, this.tall || 168);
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
      if (top && !m.name) gr.text(top, 4, 13, c.color);
      if (m.name) gr.text(m.name, 4, 13);
      if (m.p) {
        gr.dot(m.p[0], m.p[1], '#e0201b', 'plus');
        const H = gr.H;
        gr.text(`x=${dec(m.p[0])}`, 4, H - 5);
        gr.text(`y=${dec(m.p[1])}`, 190, H - 5);
        if (ui.opt.deriv && m.kind === 'trace' && c?.f) {
          let d = NaN;
          try {
            d = C.tidyFloat(C.derivative(c.f, m.p[0]));
          } catch (e) {
            /* no gradient here */
          }
          gr.text(`dy/dx=${dec(d)}`, 4, H - 23);
        }
      }
      if (m.line) gr.text(m.line, 4, gr.H - (m.p ? 23 : 5));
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
      else gr.dot(...s.p, k);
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
      this.mode = { kind: 'pick', cs, at: 0, name: `${name}: choose with ▲▼, OK`, then };
    }
    spots(name, c, xs, f = c.f) {
      if (!xs.length) return (this.mode = null), ui.msg('Not Found');
      this.mode = { kind: 'spots', cs: [c], at: 0, name, xs, n: 0, f };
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
          this.mode = { kind: 'area', cs: [c], at: 0, other: d, g: f, xs, n: 0, name: '∫dx  Lower: move, then OK' };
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
        this.startTrace('touch', { cs: [c], inv, name: (inv ? 'Normal' : 'Tangent') + ': move, then OK' });
      });
      return [
        this.usable.length && { t: 'Trace', run: () => this.startTrace() },
        this.usable.length && { t: 'Graph Solve', sub: () => this.solve() },
        { t: 'View Window', run: () => this.window() },
        { t: 'Zoom', sub: () => [
          { t: 'Zoom Auto', run: () => this.auto() },
          { t: 'Zoom In', run: () => gr.zoom(0.5) }, { t: 'Zoom Out', run: () => gr.zoom(2) },
          { t: 'Zoom Square', run: () => {
            const hx = (w.xmax - w.xmin) / 2, hy = (hx * (this.tall || 168)) / 384, m = (w.ymin + w.ymax) / 2;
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
    window() {
      const w = this.gr.w;
      const presets = {
        Initialize: { xmin: -6.3, xmax: 6.3, xs: 1, ymin: -3.1, ymax: 3.1, ys: 1 },
        Trigonometric: () => {
          const t = C.perTurn();
          return { xmin: -1.5 * t, xmax: 1.5 * t, xs: t / 4, ymin: -1.6, ymax: 1.6, ys: 0.5 };
        },
        Standard: { xmin: -10, xmax: 10, xs: 1, ymin: -10, ymax: 10, ys: 1 },
      };
      ui.menu('View Window', [
        { t: 'Set Values', run: () => ui.ask('View Window', [['x min', 'xmin'], ['x max', 'xmax'], ['x scale', 'xs'], ['y min', 'ymin'], ['y max', 'ymax'], ['y scale', 'ys']].map(([t, k]) => ({ t, v: w[k] })), (...v) => {
          if (v[0] >= v[1] || v[3] >= v[4]) throw new C.CalcError('Range ERROR');
          Object.assign(w, { xmin: v[0], xmax: v[1], xs: Math.abs(v[2]), ymin: v[3], ymax: v[4], ys: Math.abs(v[5]) });
        }) },
        this.param && { t: 'T/θ Range', run: () => ui.ask('T/θ Range', [{ t: 'min', v: w.t0 }, { t: 'max', v: w.t1 }, { t: 'pitch', v: w.dt }], (a, b, d) => Object.assign(w, { t0: a, t1: b, dt: Math.abs(d) || 0.1 })) },
        ...Object.entries(presets).map(([t, p]) => ({ t, run: () => Object.assign(w, typeof p === 'function' ? p() : p) })),
      ]);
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
        if (m.kind === 'trace') gr.sketch.push({ p: m.p });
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
            m.name = '∫dx  Upper: move, then OK';
            if (m.xs) this.key('→k');
          } else if (!m.done) {
            const [a, b] = [m.lower, m.p[0]];
            m.area = a < b ? [a, b] : [b, a];
            const v = C.tidyFloat(C.integrate(m.g, a, b));
            // breaking at every sign change gives the true shaded area as well
            const cuts = [m.area[0], ...C.roots(m.g, ...m.area), m.area[1]];
            const A = cuts.slice(1).reduce((s, c, i) => s + Math.abs(C.integrate(m.g, cuts[i], c)), 0);
            m.name = `LOWER=${dec(a)}  UPPER=${dec(b)}`;
            m.line = `∫dx=${dec(v)}  AREA=${dec(C.tidyFloat(A))}`;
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
  const ic = {
    Calculate: '<path d="M9 4l7 7m0-7l-7 7M9 21h7m-3.5-3.5v7M25 7h8" /><path d="M25 19h8M25 23h8" class="o"/>',
    Statistics: '<circle cx="13" cy="13" r="9" class="f"/><path d="M13 4v9l-7 6"/><path class="s" d="M22 24v-6h3v6zM27 24V13h3v11zM32 24V8h3v16z"/>',
    Distribution: '<path class="of" d="M5 23q7-1 10-10v10z"/><path d="M4 23c12 0 10-19 17-19s5 19 17 19M21 4v20M3 24h36"/>',
    Spreadsheet: '<path class="f" d="M5 4h32v21H5z"/><path d="M5 9h32M5 14h32M5 19h32M13 4v21M25 4v21"/><path class="s" d="M13 9h12v5H13z"/>',
    'Graph&Table': '<path d="M3 18h20M10 3v21"/><path class="o" d="M4 6q7 28 14-1"/><path class="w" d="M23 10h16v15H23z"/><path d="M23 15h16M23 20h16M30 10v15"/>',
    'Dyna Graph': '<path d="M3 20h36M21 3v22M7 5q14 34 28 0"/><path class="o" d="M13 4q8 34 16 0"/>',
    'Conic Graphs': '<path class="f" d="M7 21L21 3l14 18q-14 7-28 0z"/><ellipse class="o" cx="21" cy="14" rx="10" ry="3.5" transform="rotate(-18 21 14)"/>',
    '3D Graph': '<circle class="f" cx="21" cy="13" r="10"/><ellipse class="o" cx="21" cy="14" rx="17" ry="4.5"/>',
    Recursion: '<text x="21" y="12">aₙ₊₁=</text><text x="21" y="25" class="ot">Aaₙ+B</text>',
    Equation: '<text x="21" y="12">aX²+bX</text><text x="21" y="25">+c=0</text>',
    'Num Ineq': '<text x="21" y="18"><tspan class="ot">a</tspan>&lt;X&lt;<tspan class="ot">b</tspan></text>',
    Python: '<path class="s" d="M14 3q7-2 13 0v7q0 3-3 3h-8q-4 0-4 4H9q-4-4 0-10h12V6h-7z"/><path class="os" d="M28 25q-7 2-13 0v-7q0-3 3-3h8q4 0 4-4h3q4 4 0 10H21v1h7z"/>',
    'Base-N': '<text x="21" y="12">DEC HEX</text><text x="21" y="25" class="ot">BIN OCT</text>',
    Financial: '<path class="f" d="M5 7h26v14H5z"/><text x="18" y="18">£</text><path class="o" d="M10 24h26V11"/>',
    Geometry: '<path class="f" d="M6 23L18 4l16 19z"/><circle class="o" cx="20" cy="17" r="6"/>',
    Database: '<path class="f" d="M8 7v13q13 8 26 0V7"/><ellipse class="w" cx="21" cy="7" rx="13" ry="4"/><path d="M8 13q13 8 26 0"/>',
    'Prob Sim': '<rect class="f" x="7" y="5" width="18" height="18" rx="3"/><path class="s" d="M11 9h2v2h-2zM19 9h2v2h-2zM15 13h2v2h-2zM11 17h2v2h-2zM19 17h2v2h-2z"/><circle class="o" cx="31" cy="18" r="6"/>',
    'E-CON5': '<path d="M3 14h7l3-9 6 18 5-14 3 5h12"/>',
    Memory: '<rect class="f" x="9" y="4" width="24" height="20" rx="2"/><path d="M14 4v8h14V4M14 24v-7h14v7"/>',
    System: '<circle cx="21" cy="14" r="4"/><path d="M21 3v5M21 20v5M10 14h5M27 14h5M13 6l4 4M25 18l4 4M29 6l-4 4M17 18l-4 4"/>',
    'Exam Mode': '<path class="f" d="M10 3h22v22H10z"/><path class="o" d="M15 13l4 5 8-10"/>',
  };
  const homeScreen = () => {
    const top = Math.max(0, Math.min(Math.floor(HOME.length / 4) - 2, Math.floor(ui.home / 4) - 1));
    ui.homeTop = Math.floor(ui.home / 4) < (ui.homeTop || 0) ? Math.floor(ui.home / 4) : Math.floor(ui.home / 4) > (ui.homeTop || 0) + 2 ? Math.floor(ui.home / 4) - 2 : ui.homeTop || 0;
    return `<div class="homes">${HOME.slice(ui.homeTop * 4, ui.homeTop * 4 + 12)
      .map((n, j) => {
        const i = ui.homeTop * 4 + j;
        return `<div class="app ${i === ui.home ? 'sel' : ''} ${apps[n] ? '' : 'none'}" data-app="${i}"><div class="ico"><svg viewBox="0 0 42 28">${ic[n]}</svg><em>${'123456789ABCDEFGHIJKLMNOP'[i]}</em></div><span>${esc(n)}</span></div>`;
      })
      .join('')}<div class="bar" style="top:${(ui.homeTop / 6) * 100}%;height:50%"></div></div>`;
  };

  // ---------- the whole screen ----------
  const battery = '<svg class="bat" viewBox="0 0 12 18"><path d="M4 1h4v2h3v14H1V3h3z" fill="none" stroke="#fff" stroke-width="1.5"/><path d="M3 5h6v10H3z" fill="#fff"/></svg>';
  function status(a) {
    if (!ui.app) return `${battery}<strong>HOME</strong>`;
    if (a.head?.()) return `${battery}<span class="hint">${a.head()}</span><svg class="up" viewBox="0 0 16 16"><circle cx="8" cy="8" r="7.500" fill="#f6f7f4"/><path d="M4 8l4-4 4 4M4 12l4-4 4 4" fill="none" stroke="#000" stroke-width="1.700"/></svg>`;
    const key = ui.shift ? '<span class="sh">S</span>' : ui.alpha || ui.lock ? `<span class="al">A${ui.lock ? '🔒︎' : ''}</span>` : '';
    return `${battery}<span class="kk">${key}</span>${a.pi && S.pi ? '<span class="sp">√π</span>' : '<span class="sp no"></span>'}<span>${S.angle}</span><span>${S.display}</span><span class="fc ${S.fraction}"><i></i><i></i></span>${a.cx ? `<span>${S.complex}</span>` : ''}`;
  }
  function tabs(a) {
    const t = a.tabs,
      i = a.tab;
    if (!t || a.full?.()) return '';
    const ring = !a.oneway;
    const lead = ring || i > 0,
      next = ring ? (i + 1) % t.length : i + 1;
    const name = (n) => (typeof t[n] === 'function' ? t[n]() : t[n]);
    return `<div class="tabs ${ring ? 'ring' : 'way'}"><i data-key="Prev">${lead ? '<svg viewBox="0 0 16 16"><path d="M2 3v10M14 8H5M9 4L5 8l4 4"/></svg>' : ''}</i><div class="t on ${lead && !ring ? 'cut' : ''}">${name(i)}</div>${t[next] !== undefined ? `<div class="t ${!ring && t[next + 1] === undefined ? 'end' : ''}" data-key="Next">${name(next)}${!ring && t[next + 1] !== undefined ? '<svg class="more" viewBox="0 0 8 24"><path d="M1 0l5 12-5 12"/></svg>' : ''}</div><i data-key="Next"><svg viewBox="0 0 16 16"><path d="M14 3v10M2 8h9M7 4l4 4-4 4"/></svg></i>` : '<div class="t"></div><i></i>'}</div>`;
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
    const over = ui.stack.map((m, i) => {
      const inner = m.note ? `<div class="pop note"><h4>${esc(m.title)}</h4><p>${m.html || esc(m.note)}</p><div class="ok sel" data-key="OK">OK</div></div>` : m.html();
      return i === ui.stack.length - 1 ? `<div class="veil">${inner}</div>` : '';
    }).join('');
    lcd.innerHTML = `<div class="stat">${status(a || {})}</div><div class="body ${!a?.tabs || a.full?.() ? 'full' : ''} ${ui.opt.numbers ? '' : 'nonum'}">${body}</div>${a ? tabs(a) : ''}${over}`;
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
    lcd.querySelectorAll('.line.now, .line.sel').forEach((n) => n.scrollIntoView({ block: 'nearest', inline: 'nearest' }));
    lcd.scrollTop = 0;
    $('say').textContent = a ? '' : HOME[ui.home];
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
    m.sel = i;
    if (it.sub) {
      const items = (typeof it.sub === 'function' ? it.sub() : it.sub).filter(Boolean);
      return items.length ? ui.menu(it.title || (items.some((x) => 'on' in x) ? it.t + ':' : it.t), items) : ui.msg('No Data');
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
        if (k === '↑' || k === '↓') return top.move(k === '↑' ? -1 : 1);
        if (k === 'PageUp' || k === 'PageDown') return top.move(k === 'PageUp' ? -5 : 5);
        if (k === '←') return ui.stack.length > 1 && ui.close();
        if (k === 'OK' || k === 'EXE' || (k === '→k' && top.items[top.sel]?.sub)) return choose(top, top.sel);
        const i = top.letter(k === 'x' ? 'X' : k);
        if (i >= 0) return choose(top, i);
      }
      if (top instanceof Ask) {
        const f = top.fields[top.sel];
        const last = top.fields.length;
        if (k === 'OK' || k === 'EXE') {
          top.commit();
          if (top.sel < last) top.sel++;
          else {
            ui.close();
            top.finish();
          }
          return;
        }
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
      const i = '123456789ABCDEFGHIJKLMNOP'.indexOf(k);
      if (k.length === 1 && i >= 0 && i < n) return ui.start(HOME[(ui.home = i)]);
      return;
    }
    if (k === 'SETTINGS') {
      ui.menu('Settings', (a.settings || ['angle', 'display', 'fraction', 'complex', 'format', 'numbers']).map((s) => common[s]()).filter(Boolean));
      return (ui.stack[0].stay = true);
    }
    if (k === 'CATALOG') return catalog();
    if (k === 'VARIABLE') return variables();
    if (k === 'TOOLS') {
      const items = (a.tools?.() || []).filter(Boolean);
      return items.length ? ui.menu('Tools', items) : ui.msg('No tools on this screen.');
    }
    const e = a.typing?.();
    if (k === 'CLIP') return e && ((ui.clip = window.CGS.clone(e.root)), ui.msg('Copied the whole line. SHIFT then . pastes it.'));
    if (k === 'PASTE') return ui.clip && a.entry?.()?.put(...ui.clip);
    if (far && (k === '←' || k === '→k') && e) return e.home(k === '→k');
    if (a.key(k, far)) return;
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
    const [x, y, box] = drag;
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
  const flash = (k) => {
    const b = document.querySelector(`#keys [data-k="${CSS.escape(k)}"]`);
    if (!b) return;
    b.classList.add('hit');
    setTimeout(() => b.classList.remove('hit'), 110);
  };
})();

// Calculate, Equation, Num Ineq and Base-N
(function () {
  const C = window.CG,
    U = window.CGU,
    apps = window.CGA,
    { Entry, Form, Grid, draw, maths, value, mono, esc, clone, dec } = window.CGS;
  const S = C.S;
  const modeOf = (h) => h.mode || 'std';

  // A page for choosing one matrix or vector, then editing it
  class Store {
    constructor(kind) {
      this.kind = kind;
      this.sel = 0;
      this.names = [...'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'Ans'].map((l) => kind + l);
      this.open = null;
    }
    html() {
      if (this.open && !C.VARS[this.open]) this.open = null;
      if (this.open) return `<div class="ttl">${mono(this.open.replace(this.kind, this.kind + ' '))}</div>${this.g.html(6)}`;
      this.top = Math.max(0, Math.min(this.sel - 3, this.names.length - 7));
      return this.names.slice(this.top, this.top + 7).map((n, j) => {
        const v = C.VARS[n];
        return `<div class="fr ${this.top + j === this.sel ? 'sel' : ''}" data-row="${this.top + j}">${mono(n.replace(this.kind, this.kind + ' ').padEnd(8))}<b class="col">:</b><span class="fv">${mono(v ? `${v.length}×${v[0].length}` : 'None')}</span></div>`;
      }).join('');
    }
    size() {
      const n = this.names[this.sel];
      U.ask('Dimension', [{ t: 'm (rows)', v: C.VARS[n]?.length || (this.kind === 'Vct' ? 1 : 2) }, { t: 'n (columns)', v: C.VARS[n]?.[0].length || (this.kind === 'Vct' ? 3 : 2) }], (r, c) => {
        if (![r, c].every((v) => Number.isInteger(v) && v > 0 && v < 1000) || (this.kind === 'Vct' && r > 1 && c > 1)) throw new C.CalcError('Dimension ERROR');
        const old = C.VARS[n];
        C.VARS[n] = C.mat(Array.from({ length: r }, (_, i) => Array.from({ length: c }, (_, j) => old?.[i]?.[j] || C.int(0))));
        this.edit(n);
      });
    }
    edit(n) {
      this.open = n;
      const m = () => C.VARS[n];
      this.g = new Grid({ cols: () => m()[0].length, rows: () => m().length, head: (c) => c + 1, get: (r, c) => m()[r]?.[c], set: (r, c, v) => (m()[r][c] = v), across: true, cls: 'box', width: 84 });
    }
    key(k) {
      if (this.open && C.VARS[this.open]) {
        if (this.g.key(k)) return true;
        if (k === 'Back' || k === 'OK' || k === 'AC') return (this.open = null), true;
        return false;
      }
      const n = this.names.length;
      if (k === '↑' || k === '↓') return (this.sel = (this.sel + (k === '↑' ? -1 : 1) + n) % n), true;
      if (k === 'OK' || k === 'EXE') return C.VARS[this.names[this.sel]] ? this.edit(this.names[this.sel]) : this.size(), true;
      return false;
    }
    tools() {
      const n = this.names[this.sel];
      return [
        { t: 'Dimension', run: () => this.size() },
        { t: 'Delete', run: () => (delete C.VARS[n], (this.open = null)) },
        { t: 'Delete All', run: () => (this.names.forEach((v) => delete C.VARS[v]), (this.open = null)) },
      ];
    }
  }

  // ---------- Calculate ----------
  const calc = (apps.Calculate = {
    pi: true, cx: true, tabs: ['Calculation', 'Vector', 'Matrix'], tab: 0,
    settings: ['pi', 'angle', 'display', 'fraction', 'complex', 'format', 'numbers'],
    hist: [], e: new Entry(), at: null, // at: which history line is highlighted
    stores: [null, new Store('Vct'), new Store('Mat')],
    wipe() {
      this.hist = [];
      this.at = null;
    },
    typing() {
      return this.tab ? this.stores[this.tab].g?.e : this.at !== null && this.edit ? this.edit : this.e;
    },
    entry() {
      if (this.tab) {
        const g = this.stores[this.tab].g;
        return this.stores[this.tab].open ? (g.e = g.e || new Entry()) : null;
      }
      if (this.at !== null && !this.edit) this.at = null;
      return this.typing();
    },
    grid() {
      return this.tab ? this.stores[this.tab].g : null;
    },
    choose(i) {
      if (this.tab) {
        this.stores[this.tab].sel = i;
        this.stores[this.tab].key('OK');
      }
    },
    html() {
      if (this.tab) return this.stores[this.tab].html();
      const lines = this.hist.flatMap((h, i) => {
        const on = (p) => this.at === i * 2 + p && !this.edit;
        const editing = this.at === i * 2 && this.edit;
        return [
          `<div class="line ${on(0) || editing ? 'now' : ''} ${on(0) ? 'sel' : ''}"><span class="mono">${editing ? this.edit.html() : draw(h.row)}</span></div>`,
          `<div class="line ans ${on(1) ? 'sel' : ''}">${h.err ? `<span class="err">${esc(h.err)}</span>` : value(h.v, modeOf(h))}</div>`,
        ];
      });
      return `<div class="hist">${lines.join('')}<div class="line ${this.at === null ? 'now' : ''}"><span class="mono">${this.at === null ? this.e.html() || '<i class="caret"></i>' : draw(this.e.root)}</span></div></div>`;
    },
    work(h) {
      try {
        h.v = C.evaluate(h.row);
        h.err = null;
        C.VARS.Ans = C.isNum(h.v) ? h.v : C.VARS.Ans;
        if (h.v.mat) {
          C.VARS.MatAns = h.v;
          if (h.v.length === 1 || h.v[0].length === 1) C.VARS.VctAns = h.v;
        } else if (C.isList(h.v)) C.VARS.ListAns = h.v;
      } catch (err) {
        if (!(err instanceof C.CalcError)) throw err;
        h.v = null;
        h.err = err.message;
      }
    },
    run(mode) {
      if (this.edit) {
        const from = this.at / 2;
        this.hist[from].row = clone(this.edit.root);
        this.hist[from].mode = mode;
        for (let i = from; i < this.hist.length; i++) this.work(this.hist[i]);
        this.edit = null;
        this.at = null;
        return;
      }
      if (this.e.empty) return;
      const h = { row: clone(this.e.root), mode };
      this.work(h);
      if (h.err) return U.msg(h.err, 'ERROR'); // the entry stays put so it can be mended
      this.hist.push(h);
      if (this.hist.length > 30) this.hist.shift();
      this.e = new Entry();
    },
    key(k) {
      if (this.tab) return this.stores[this.tab].key(k);
      if (k === 'EXE') return this.run('std'), true;
      if (k === '≈') return this.run('dec'), true;
      const h = this.at === null ? this.hist.at(-1) : this.hist[this.at >> 1];
      if (k === 'OK') {
        if (this.at === null || this.edit) this.run('std');
        else if (this.at % 2 && h.v && C.isNum(h.v)) {
          U.clip = C.show(h.v, modeOf(h));
          this.at = null;
          U.msg('Answer copied. SHIFT then . pastes it.');
        }
        return true;
      }
      if (k === 'FORMAT' && U.opt.format === 'Decimal') {
        if (h?.v) h.mode = modeOf(h) === 'dec' ? 'std' : modeOf(h) === 'std' && !hasExact(h.v) ? 'frac' : 'dec';
        if (h?.mode === 'frac') this.toFraction(h);
        return true;
      }
      if (k === 'FMENU' || k === 'FORMAT') return h?.v && this.format(h), true;
      if (this.edit) {
        if (k === 'Back' || k === 'AC') return (this.edit = null), true;
        this.edit.key(k);
        return true;
      }
      if (this.at !== null) {
        if (k === '↑') return (this.at = Math.max(0, this.at - 1)), true;
        if (k === '↓') return (this.at = this.at + 1 >= this.hist.length * 2 ? null : this.at + 1), true;
        if (k === '←' || k === '→k') {
          if (this.at % 2 === 0) {
            this.edit = new Entry(h.row);
            this.edit.home(k === '←');
          }
          return true;
        }
        if (k === 'DEL') return this.drop(), true;
        this.at = null;
        if (k === 'AC' || k === 'Back') return true;
      }
      if (k === 'AC') {
        if (this.e.empty) this.wipe();
        this.e = new Entry();
        return true;
      }
      if (this.e.empty && this.hist.length && ['+', '−', '×', '÷', 'x²', '^', '!', 'frac'].includes(k) && !(k === '−' && U.negative)) this.e.put('Ans');
      if (this.e.key(k)) return true;
      if (k === '↑' && this.hist.length) return (this.at = this.hist.length * 2 - 1), true;
      return ['↓', '←', '→k'].includes(k);
    },
    drop() {
      if (!this.hist.length) return;
      this.hist.splice(this.at === null ? -1 : this.at >> 1, 1);
      this.at = null;
      this.edit = null;
    },
    // a decimal answer turned into a fraction, as FORMAT does when one exists
    toFraction(h) {
      const f = C.isNum(h.v) && h.v.real && !h.v.e && C.fractionOf(h.v.f, 99999, 5e-13);
      h.mode = 'std';
      if (f) h.v = C.num(0, C.rat(...f));
    },
    format(h) {
      const set = (m) => () => (h.mode = m);
      U.menu('Format', [
        { t: 'Standard ↔ Decimal', run: () => (h.mode = modeOf(h) === 'dec' ? 'std' : 'dec') },
        { t: 'Improper ↔ Mixed Fraction', run: () => {
          this.toFraction(h);
          h.mode = h.mixed ? 'std' : 'mixed';
          h.mixed = !h.mixed;
        } },
        { t: 'Sexagesimal', run: set('dms') },
        { t: 'Decimal', run: set('dec') },
      ]);
    },
    tools() {
      if (this.tab) return this.stores[this.tab].tools();
      const h = this.hist[this.at === null ? this.hist.length - 1 : this.at >> 1];
      return [
        { t: 'Undo', run: () => this.typing().undo() },
        { t: 'Prime Factorization', run: () => {
          let v = h?.v;
          if (!this.e.empty) v = this.e.value();
          if (!v || !C.isNum(v) || !v.real || !Number.isInteger(v.f) || v.f < 2 || v.f >= 1e10) throw new C.CalcError('Argument ERROR');
          const row = C.factorise(v.f).flatMap(([p, n], i) => [...(i ? ['×'] : []), ...String(p), ...(n > 1 ? [{ k: 'pow', r: [[...String(n)]] }] : [])]);
          U.msg('.', 'Prime Factorization');
          U.stack.at(-1).html = null;
          U.stack.at(-1).note = ' ';
          U.stack.at(-1).html = maths(row, 'sm');
        } },
        { t: 'm×n Matrix', run: () => U.ask('Matrix size', [{ t: 'rows', v: 2 }, { t: 'columns', v: 2 }], (r, c) => {
          if (![r, c].every((v) => Number.isInteger(v) && v > 0 && v < 7)) throw new C.CalcError('Dimension ERROR');
          this.entry().template('mat', Array.from({ length: r }, () => Array.from({ length: c }, () => [])));
        }) },
        { t: 'Delete Line', run: () => this.drop() },
        { t: 'Delete All', run: () => this.wipe() },
      ];
    },
  });
  const hasExact = C.hasExact;

  // ---------- a page of three or more large choices ----------
  const icon = {
    sim: '<svg viewBox="0 0 74 40"><path d="M8 3Q4 3 4 9v6q0 5-3 5 3 0 3 5v6q0 6 4 6" fill="none" stroke="currentColor" stroke-width="1.6"/><g font-family="CGtext" font-weight="bold" font-size="16" fill="currentColor"><text x="10" y="17"><tspan fill="#5b9cf0">a</tspan>X+<tspan fill="#5b9cf0">b</tspan>y=<tspan fill="#5b9cf0">c</tspan></text><text x="10" y="35"><tspan fill="#5b9cf0">d</tspan>X+<tspan fill="#5b9cf0">e</tspan>y=<tspan fill="#5b9cf0">f</tspan></text></g></svg>',
    poly: '<svg viewBox="0 0 74 40"><g font-family="CGtext" font-weight="bold" font-size="17" fill="currentColor"><text x="8" y="17"><tspan fill="#2f77e0">a</tspan>X<tspan font-size="10" dy="-6">2</tspan><tspan dy="6">+</tspan><tspan fill="#2f77e0">b</tspan>X</text><text x="14" y="35">+<tspan fill="#2f77e0">c</tspan>=0</text></g></svg>',
    solve: '<svg viewBox="0 0 74 40"><text x="16" y="26" font-family="CGtext" font-weight="bold" font-size="18" fill="currentColor"><tspan fill="#2f77e0">a</tspan>X=<tspan fill="#2f77e0">b</tspan></text></svg>',
  };
  const choices = (title, items, sel, n = 3) => {
    const top = Math.max(0, Math.min(sel - (n - 1), items.length - n) < 0 ? 0 : Math.min(items.length - n, Math.max(0, sel - n + 1)));
    return `${title ? `<div class="ttl">${mono(title)}</div>` : ''}<div class="big3">${items.slice(top, top + n).map(([t, svg], j) => `<div class="ch ${top + j === sel ? 'sel' : ''} ${n > 3 ? 'slim' : ''}" data-row="${top + j}"><span>${t}</span>${svg || ''}</div>`).join('')}${items.length > n ? `<div class="bar" style="top:${(144 * top) / items.length}px;height:${(144 * n) / items.length}px"></div>` : ''}</div>`;
  };
  const sup = (n) => ['', '', '²', '³', '⁴', '⁵', '⁶'][n];
  // Up, down, digits and OK on a page of choices
  const walk = (k, sel, n, set, go) => {
    if (k === '↑' || k === '↓') return set((sel + (k === '↑' ? -1 : 1) + n) % n), true;
    if (k === 'OK' || k === 'EXE' || k === 'Next') return go(), true;
    if (/^[1-9]$/.test(k) && +k <= n) return set(+k - 1), go(), true;
    return false;
  };
  window.CGchoices = choices;
  window.CGwalk = walk;

  const answers = (rows, sel) => {
    let top = Math.max(0, Math.min(sel - 2, rows.length - 4));
    return `<div class="res">${rows.slice(top, top + 6).map((r, j) => `<div class="rr ${top + j === sel ? 'sel' : ''}" style="height:auto;min-height:27px" data-row="${top + j}">${mono(r[0])}<b class="col">=</b>${r[1]}</div>`).join('')}</div>`;
  };

  // ---------- Equation ----------
  const NAMES = ['x', 'y', 'z', 't', 'u', 'v'];
  const eq = (apps.Equation = {
    pi: true, cx: true, oneway: true, tab: 0, type: 0, n: [0, 0], sel: 0, hold: {},
    settings: ['pi', 'angle', 'display', 'fraction', 'complex', 'numbers'],
    get tabs() {
      return this.type === 2 ? ['Type', 'Setup', 'Result'] : ['Type', this.type ? 'Degree' : 'Unknowns', 'Editor', 'Result'];
    },
    enter() {
      this.tab = 0;
    },
    key(k) {
      if (this.tab === 0) return walk(k, this.type, 3, (v) => (this.type = v), () => U.tab(1));
      if (this.type === 2) return this.solverKey(k);
      if (this.tab === 1) return walk(k, this.n[this.type], 5, (v) => (this.n[this.type] = v), () => this.go(2));
      if (this.tab === 2) {
        if (this.g.key(k)) return true;
        if (k === 'EXE' || k === 'OK' || k === 'Next') return this.solve(), true;
        return false;
      }
      return this.look(k);
    },
    look(k) {
      if (k === '↑' || k === '↓') return (this.sel = (this.sel + (k === '↑' ? -1 : 1) + this.out.length) % this.out.length), true;
      if (k === 'FORMAT') return (this.decimal = !this.decimal), true;
      if (k === 'OK' || k === 'EXE' || k === 'Back') return (this.tab = this.type === 2 ? 1 : 2), true;
      return false;
    },
    go(i) {
      if (this.type !== 2 && i === 2) this.edit();
      if (this.type !== 2 && i === 3) return this.solve();
      if (this.type === 2 && i === 2) return this.runSolver();
      this.tab = i;
    },
    edit() {
      const n = this.n[this.type] + 2,
        key = this.type + ':' + n;
      const m = (this.hold[key] = this.hold[key] || (this.type ? [Array.from({ length: n + 1 }, () => C.int(0))] : Array.from({ length: n }, () => Array.from({ length: n + 1 }, () => C.int(0)))));
      if (this.g?.data !== m) {
        const heads = this.type ? Array.from({ length: n + 1 }, (_, i) => (n - i ? `a${'₀₁₂₃₄₅₆'[n - i]}` : 'a₀')) : [...'abcdef'.slice(0, n), '='].map((l, i) => (i === n ? '=' : ['x', 'y', 'z', 't', 'u', 'v'][i]));
        this.g = new Grid({ data: m, cols: n + 1, rows: m.length, head: (c) => heads[c], get: (r, c) => m[r][c], set: (r, c, v) => {
          if (!C.isNum(v)) throw new C.CalcError('Argument ERROR');
          m[r][c] = v;
        }, across: true, side: (r) => (this.type ? '' : r + 1), sideW: this.type ? 6 : 26, cls: 'box', width: n > 3 ? 74 : 0 });
      }
      this.tab = 2;
    },
    solve() {
      this.g.commit();
      const m = this.g.data;
      this.sel = 0;
      this.decimal = false;
      if (this.type) {
        const roots = C.polynomial(m[0]);
        if (!roots.length) return U.msg('No Real Roots');
        this.out = roots.map((r, i) => ['x' + '₁₂₃₄₅₆'[i], r.x, r.times]);
      } else {
        const r = C.simultaneous(m);
        if (typeof r === 'string') return U.msg(r);
        this.out = r.map((v, i) => [NAMES[i], v]);
      }
      this.tab = 3;
    },
    // Solver
    e: new Entry(), vals: {}, forVar: 'x', row: 0, lo: -9e99, hi: 9e99,
    vars() {
      const found = new Set();
      const walkRow = (r) => r.forEach((t) => (typeof t === 'object' ? window.CGS.slots(t).forEach(walkRow) : /^[A-Zxrθnt]$/.test(t) && found.add(t)));
      walkRow(this.e.root);
      return [...found];
    },
    form() {
      return this.type === 2 && this.tab === 1 ? this.f : null;
    },
    get f() {
      if (!this.sf)
        this.sf = new Form('', () => {
          const vs = this.vars();
          if (!vs.includes(this.forVar) && vs.length) this.forVar = vs.includes('x') ? 'x' : vs[0];
          return [
            { t: 'Eq', num: { text: true, get: () => this.e.root, set: (r) => (this.e = new Entry(r)) } },
            vs.length > 0 && { t: 'SolveFor', v: () => mono(this.forVar), menu: () => vs.map((v) => ({ t: v, on: v === this.forVar, run: () => (this.forVar = v) })) },
            ...vs.map((v) => ({ t: ' ' + v, num: { get: () => C.VARS[v] || C.int(0), set: (n) => (C.VARS[v] = n) } })),
            vs.length > 0 && { t: 'Lower', num: { get: () => C.num(this.lo), set: (n) => (this.lo = n.f) } },
            vs.length > 0 && { t: 'Upper', num: { get: () => C.num(this.hi), set: (n) => (this.hi = n.f) } },
            vs.length > 0 && { button: 'Execute', run: () => this.runSolver() },
          ];
        });
      return this.sf;
    },
    solverKey(k) {
      if (this.tab === 2) return this.look(k);
      if (k === 'Next') return this.f.commit(), this.runSolver(), true;
      return this.f.key(k, U);
    },
    runSolver() {
      this.f.commit();
      if (this.e.empty) throw new C.CalcError('Syntax ERROR');
      let ast = C.parse(this.e.root);
      const sides = ast[0] === 'rel' ? ast[2] : [ast, ['num', C.int(0)]];
      ast = ['bin', '−', sides[0], sides[1]];
      const f = C.asFunction(ast, this.forVar),
        start = (C.VARS[this.forVar] || C.int(0)).f;
      const { x } = C.newton(f, start, this.lo, this.hi);
      C.VARS[this.forVar] = C.recover(x);
      const side = (s) => C.recover(C.tidyFloat(C.asFunction(s, this.forVar)(x)));
      this.out = [[this.forVar, C.VARS[this.forVar]], ['Lft', side(sides[0])], ['Rgt', side(sides[1])]];
      this.sel = 0;
      this.decimal = false;
      this.tab = 2;
    },
    grid() {
      return this.type !== 2 && this.tab === 2 ? this.g : null;
    },
    entry() {
      if (this.type === 2 && this.tab === 1) {
        const r = this.f.rows[this.f.sel];
        return r.num ? (this.f.e = this.f.e || new Entry(r.num.text ? r.num.get() : [])) : null;
      }
      return this.tab === 2 && this.type !== 2 ? (this.g.e = this.g.e || new Entry()) : null;
    },
    typing() {
      return this.type === 2 ? this.sf?.e : this.g?.e;
    },
    choose(i) {
      if (this.tab === 0) this.type = i;
      else if (this.tab === 1) this.n[this.type] = i;
      else return (this.sel = i);
      this.key('OK');
    },
    html() {
      if (this.tab === 0) return choices('Equation', [['Simultaneous', icon.sim], ['Polynomial', icon.poly], ['Solver', icon.solve]], this.type);
      if (this.type === 2 && this.tab === 1) return this.f.html();
      if (this.tab === 1)
        return this.type
          ? choices('Polynomial', [2, 3, 4, 5, 6].map((n) => [`Degree ${n}`, `<span style="text-align:right">a${'₀₁₂₃₄₅₆'[n]}X${sup(n)}+${n > 2 ? '…+' : 'a₁X+'}a₀=0</span>`]), this.n[1], 5).replaceAll('slim', 'slim')
          : choices('Simultaneous', [2, 3, 4, 5, 6].map((n) => [`${n} Unknowns`, `<span style="text-align:right">${NAMES.slice(0, n).join(', ')}</span>`]), this.n[0], 5);
      if (this.tab === 2 && this.type !== 2) return `<div class="ttl">${mono(this.type ? `a${this.g.cols - 1}X^${this.g.cols - 1}+…=0`.replace('^', '') && 'Coefficients' : 'aX+bY=c'.replace('aX+bY=c', this.n[0] ? 'Coefficients' : 'aX+bY=c'))}</div>${this.g.html(6)}`;
      return answers(this.out.map(([t, v, times]) => [t, value(v, this.decimal ? 'dec' : 'std') + (times > 1 ? `<span class="side" style="position:static;margin-left:auto">×${times}</span>` : '')]), this.sel);
    },
    tools() {
      if (this.tab === 2 && this.type !== 2) return [{ t: 'Clear All', run: () => this.g.data.forEach((r) => r.fill(C.int(0))) }, { t: 'Solve', run: () => this.solve() }];
      if (this.type === 2 && this.tab === 1) return [{ t: 'Clear Equation', run: () => ((this.e = new Entry()), (this.f.e = null), (this.f.sel = 0)) }];
      return [];
    },
  });

  // ---------- Num Ineq ----------
  const SIGNS = ['>', '<', '≥', '≤'];
  apps['Num Ineq'] = {
    pi: true, oneway: true, tabs: ['Degree', 'Editor', 'Result'], tab: 0, n: 0, sign: 0, hold: {},
    settings: ['pi', 'display', 'fraction', 'numbers'],
    head: null,
    data() {
      const n = this.n + 2;
      return (this.hold[n] = this.hold[n] || Array.from({ length: n + 1 }, () => C.int(0)));
    },
    build() {
      const m = this.data(),
        n = m.length - 1;
      this.g = new Grid({ cols: n + 1, rows: 1, head: (c) => `a${'₀₁₂₃₄₅₆'[n - c]}`, get: (_, c) => m[c], set: (_, c, v) => (m[c] = v), across: true, side: () => '', sideW: 6, cls: 'box', width: n > 3 ? 74 : 0 });
    },
    grid() {
      return this.tab === 1 ? this.g : null;
    },
    entry() {
      return this.tab === 1 ? (this.g.e = this.g.e || new Entry()) : null;
    },
    typing() {
      return this.g?.e;
    },
    choose(i) {
      if (!this.tab) ((this.n = i), this.go(1));
    },
    go(i) {
      if (i === 1 && this.tab === 0) this.build();
      if (i === 2) return this.solve();
      this.tab = i;
    },
    key(k) {
      if (this.tab === 0) return walk(k, this.n, 5, (v) => (this.n = v), () => this.go(1));
      if (this.tab === 1) {
        if (this.g.key(k)) return true;
        if (['EXE', 'OK', 'Next'].includes(k)) return this.solve(), true;
        return false;
      }
      if (k === 'FORMAT') return (this.decimal = !this.decimal), true;
      if (k === 'OK' || k === 'EXE') return (this.tab = 1), true;
      return false;
    },
    solve() {
      this.g.commit();
      const m = this.data(),
        sign = SIGNS[this.sign];
      const keep = S.complex;
      S.complex = 'Real';
      let roots;
      try {
        roots = C.polynomial(m).map((r) => r.x).sort((a, b) => a.f - b.f);
      } finally {
        S.complex = keep;
      }
      const at = (x) => m.reduce((s, c) => s * x + c.f, 0);
      const good = (y) => (sign[0] === '>' || sign === '≥' ? y > 0 : y < 0),
        eq = '≥≤'.includes(sign);
      const pts = [-Infinity, ...roots.map((r) => r.f), Infinity];
      const mid = pts.slice(1).map((b, i) => {
        const a = pts[i];
        return good(at(a === -Infinity ? (b === Infinity ? 0 : b - 1) : b === Infinity ? a + 1 : (a + b) / 2));
      });
      const lt = eq ? '≤' : '<',
        out = [];
      let from = null;
      for (let i = 0; i < mid.length; i++) {
        const joined = eq && mid[i] && mid[i - 1]; // both sides hold and the root itself counts
        if (mid[i] && !joined) from = i;
        const goesOn = eq && mid[i] && mid[i + 1];
        if (mid[i] && !goesOn) out.push([from ? roots[from - 1] : null, i < roots.length ? roots[i] : null]);
        // a lone root, such as (x−1)² ≤ 0
        if (eq && i < roots.length && !mid[i] && !mid[i + 1]) out.push([roots[i]]);
      }
      const x = '<b class="x">x</b>',
        cmp = `<b>${esc(lt)}</b>`;
      const w = (v) => value(v, this.decimal ? 'dec' : 'std');
      this.out = () => (!out.length ? mono('No Solution') : out.length === 1 && out[0].length === 2 && !out[0][0] && !out[0][1] ? mono('All Real Numbers') : out.map((r) => (r.length === 1 ? `<span class="mono">${x}<b>=</b></span>${w(r[0])}` : `${r[0] ? w(r[0]) + `<span class="mono">${cmp}</span>` : ''}<span class="mono">${x}</span>${r[1] ? `<span class="mono">${cmp}</span>` + w(r[1]) : ''}`)).map((h) => `<div class="line">${h}</div>`).join(''));
      this.decimal = false;
      this.tab = 2;
    },
    html() {
      if (this.tab === 0) return choices('Num Ineq', [2, 3, 4, 5, 6].map((n) => [`Degree ${n}`]), this.n, 5);
      const n = this.n + 2;
      const f = Array.from({ length: n + 1 }, (_, i) => `a${n - i}${n - i ? 'X' + (n - i > 1 ? sup(n - i) : '') : ''}`).join('+');
      if (this.tab === 1) return `<div class="ttl" style="font-size:18px">${esc(n < 5 ? f : `a${n}X${sup(n)}+…+a0`)} ${esc(SIGNS[this.sign])} 0</div>${this.g.html(6)}`;
      return this.out();
    },
    tools() {
      return [{ t: 'Inequality Type', sub: () => SIGNS.map((s, i) => ({ t: `f(X) ${s} 0`, on: i === this.sign, run: () => (this.sign = i) })) }, this.tab === 1 && { t: 'Clear All', run: () => this.data().fill(C.int(0)) }];
    },
    show(i) {
      if (i === 1) U.menu('Inequality Type:', SIGNS.map((s, j) => ({ t: `f(X) ${s} 0`, on: j === this.sign, run: () => (this.sign = j) })));
    },
  };
  const ineqGo = apps['Num Ineq'].go;
  apps['Num Ineq'].go = function (i) {
    const from = this.tab;
    ineqGo.call(this, i);
    if (from === 0 && this.tab === 1) this.show(1);
  };

  // ---------- Base-N ----------
  apps['Base-N'] = {
    settings: ['numbers'], base: 10, s: '', out: null,
    typing: () => null,
    head() {
      return `Base-N   ${{ 10: 'Dec', 16: 'Hex', 2: 'Bin', 8: 'Oct' }[this.base]}`;
    },
    parse() {
      const ok = { 10: /^\d+$/, 16: /^[\dA-F]+$/, 2: /^[01]+$/, 8: /^[0-7]+$/ }[this.base];
      const bad = () => {
        throw new C.CalcError('Syntax ERROR');
      };
      const toks = this.s.replace(/(and|or|xnor|xor|Not|Neg)/g, ' $1 ').match(/and|or|xnor|xor|Not|Neg|[0-9A-F]+|[+−×÷()]/g) || bad();
      let i = 0;
      const w = (n) => BigInt.asIntN(32, n);
      const fits = (n) => (n > 2147483647n || n < -2147483648n ? bad2() : n);
      const bad2 = () => {
        throw new C.CalcError('Math ERROR');
      };
      const atom = () => {
        const t = toks[i++];
        if (t === '−' || t === 'Neg') return -atom();
        if (t === 'Not') return ~atom();
        if (t === '(') {
          const v = or();
          if (toks[i] === ')') i++;
          return v;
        }
        if (!t || !ok.test(t)) bad();
        const v = [...t].reduce((n, c) => n * BigInt(this.base) + BigInt(parseInt(c, 16)), 0n);
        return this.base === 10 ? fits(v) : v < 2n ** 32n ? w(v) : bad2();
      };
      const mul = () => {
        let v = atom();
        while (toks[i] === '×' || toks[i] === '÷') {
          const o = toks[i++],
            b = atom();
          if (o === '÷' && !b) bad2();
          v = fits(o === '×' ? v * b : v / b);
        }
        return v;
      };
      const add = () => {
        let v = mul();
        while (toks[i] === '+' || toks[i] === '−') v = toks[i++] === '+' ? fits(v + mul()) : fits(v - mul());
        return v;
      };
      const and = () => {
        let v = add();
        while (toks[i] === 'and') (i++, (v &= add()));
        return v;
      };
      const or = () => {
        let v = and();
        while (['or', 'xor', 'xnor'].includes(toks[i])) {
          const o = toks[i++],
            b = and();
          v = o === 'or' ? v | b : o === 'xor' ? v ^ b : ~(v ^ b);
        }
        return v;
      };
      const v = or();
      if (i < toks.length) bad();
      return w(v);
    },
    key(k) {
      if (k === 'x') k = '';
      if (/^[0-9A-F+−×÷()]$/.test(k)) return (this.s += k), true;
      if (k === 'DEL') return (this.s = this.s.replace(/(and|or|xor|xnor|Not|Neg|.)$/, '')), true;
      if (k === 'AC') return (this.s = ''), (this.out = null), true;
      if (k === 'EXE' || k === 'OK') return (this.out = this.parse()), true;
      return false;
    },
    html() {
      const say = (b) => {
        if (this.out === null) return '';
        const v = b === 10 ? this.out : BigInt.asUintN(32, this.out);
        return v.toString(b).toUpperCase().replace('-', '−');
      };
      return `<div class="line"><span class="mono">${[...this.s].map((c) => `<b>${c}</b>`).join('')}<i class="caret"></i></span></div>${[['Dec', 10], ['Hex', 16], ['Oct', 8], ['Bin', 2]].map(([t, b]) => `<div class="fr ${b === this.base ? 'sel' : ''}" data-row="${b}">${mono(t)}<b class="col">:</b><span class="mono" style="font-size:${b === 2 ? 14 : 24}px">${say(b)}</span></div>`).join('')}`;
    },
    choose(b) {
      this.base = b;
    },
    tools() {
      return [
        { t: 'Number Base', sub: () => [10, 16, 2, 8].map((b) => ({ t: { 10: 'Decimal', 16: 'Hexadecimal', 2: 'Binary', 8: 'Octal' }[b], on: b === this.base, run: () => {
          if (this.out !== null) this.s = '';
          this.base = b;
        } })) },
        { t: 'Hex Digits', sub: () => [...'ABCDEF'].map((l) => ({ t: l, run: () => (this.s += l) })) },
        { t: 'Logic', sub: () => ['and', 'or', 'xor', 'xnor', 'Not', 'Neg'].map((l) => ({ t: l, run: () => (this.s += l) })) },
      ];
    },
  };
})();

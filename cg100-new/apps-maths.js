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
      if (this.open) return this.page();
      this.top = Math.max(0, Math.min(this.sel - 3, this.names.length - 6));
      return `<div class="ttl">${mono(this.kind === 'Vct' ? 'Vector' : 'Matrix')}</div>` + this.names.slice(this.top, this.top + 6).map((n, j) => {
        const v = C.VARS[n];
        const on = this.top + j === this.sel;
        return `<div class="fr st ${on ? 'sel' : ''}" data-row="${this.top + j}">${mono(' ' + n.replace(this.kind, this.kind + ' ').padEnd(10))}<b class="col">:</b><span class="fv">${mono(v ? `${v.length}×${v[0].length}` : 'None')}</span><i>${on ? '•••' : '›'}</i></div>`;
      }).join('') + `<div class="bar" style="top:${24 + (144 * this.top) / this.names.length}px;height:${(144 * 6) / this.names.length}px"></div>`;
    }
    // the letter at the top left, underlined column numbers and the entries between square brackets
    page() {
      const g = this.g,
        m = C.VARS[this.open],
        R = m.length,
        K = m[0].length;
      g.r = Math.min(g.r, R - 1);
      g.c = Math.min(g.c, K - 1);
      g.top = Math.max(g.r - 3, Math.min(g.top || 0, g.r));
      g.left = Math.max(g.c - 3, Math.min(g.left || 0, g.c));
      const cs = [...Array(Math.min(4, K)).keys()].map((i) => i + g.left),
        rs = [...Array(Math.min(4, R)).keys()].map((i) => i + g.top);
      const heads = cs.map((c, i) => `<u style="left:${51 + 83 * i}px">${c + 1}</u>`).join('');
      const rows = rs.map((r, j) => `<b style="top:${31 + 24 * j}px">${r + 1}</b>${cs.map((c, i) => `<span class="${r === g.r && c === g.c ? 'sel' : ''}" data-cell="${r},${c}" style="left:${51 + 83 * i}px;top:${31 + 24 * j}px">${window.CGS.short(m[r][c], 6)}</span>`).join('')}`).join('');
      const tall = 24 * rs.length - 11;
      return `<div class="mtx"><em>${mono(this.open.replace(this.kind, ''))}</em>${heads}${rows}<s style="left:41px;height:${tall}px"></s><s class="r" style="left:${43 + 83 * cs.length}px;height:${tall}px"></s></div>${g.foot()}`;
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
        if ((k !== 'OK' || this.g.e) && this.g.key(k)) return true;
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
      if (this.open) {
        const m = C.VARS[this.open],
          g = this.g,
          zero = () => C.int(0),
          keep = (rows) => {
            if (!rows.length || !rows[0].length) return (delete C.VARS[this.open], (this.open = null));
            if (rows.length > 999 || rows[0].length > 999 || (this.kind === 'Vct' && rows.length > 1 && rows[0].length > 1)) throw new C.CalcError('Dimension ERROR');
            C.VARS[this.open] = C.mat(rows);
          };
        const row = (at) => () => keep([...m.slice(0, at), m[0].map(zero), ...m.slice(at)]),
          col = (at) => () => keep(m.map((r) => [...r.slice(0, at), zero(), ...r.slice(at)]));
        return [
          { t: 'Row', title: 'Tools > Row', sub: () => [{ t: 'Delete', run: () => keep(m.filter((_, i) => i !== g.r)) }, { t: 'Insert', run: row(g.r) }, { t: 'Add', run: row(g.r + 1) }] },
          { t: 'Column', title: 'Tools > Column', sub: () => [{ t: 'Delete', run: () => keep(m.map((r) => r.filter((_, i) => i !== g.c))) }, { t: 'Insert', run: col(g.c) }, { t: 'Add', run: col(g.c + 1) }] },
          { t: 'Edit', run: () => g.e || g.key('OK') },
        ];
      }
      return [
        { t: 'Dimension', run: () => this.size() },
        { t: 'Delete', run: () => (delete C.VARS[n], (this.open = null)) },
        { t: 'Delete All', run: () => (this.names.forEach((v) => delete C.VARS[v]), (this.open = null)) },
      ];
    }
  }

  // ---------- Calculate ----------
  const calc = (apps.Calculate = {
    get pi() {
      return this.tab === 0;
    },
    cx: true, tabs: ['Calculation', 'Vector', 'Matrix'], tab: 0,
    settings: ['angle', 'complex', 'display', 'fraction', 'simplify', 'pi', 'x10', 'numbers', 'format'],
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
          `<div class="line ans ${on(1) ? 'sel' : ''}">${h.err ? `<span class="err">${esc(h.err)}</span>` : h.show && modeOf(h) !== 'dec' ? `<span class="mono">${draw(h.show)}</span>` : value(h.v, modeOf(h))}</div>`,
        ];
      });
      return `<div class="hist">${lines.join('')}<div class="line ${this.at === null ? 'now' : ''}"><span class="mono">${this.at === null ? this.e.html() || '<i class="caret"></i>' : draw(this.e.root)}</span></div>${this.bar()}</div>`;
    },
    // the scroll bar is always there on this screen
    bar() {
      const all = Math.max(7, this.hist.length * 2 + 1),
        top = this.at === null ? all - 7 : Math.min(all - 7, Math.max(0, this.at - 3));
      return `<div class="bar" style="top:${1 + (top / all) * 166}px;height:${(7 / all) * 166}px"></div>`;
    },
    // the unreduced fraction that SIMP works on, and what is shown for it
    simp(h) {
      const cut = h.row.indexOf('▶Simp'),
        left = cut < 0 ? h.row : h.row.slice(0, cut),
        num = (r) => r.length && r.every((c) => /^\d$/.test(c)) && Number(r.join(''));
      const plain = left.length === 1 && left[0].k === 'frac' && left[0].r.map(num);
      let f = plain && plain[0] && plain[1] ? plain : left[0] === 'Ans' && left.length === 1 ? this.raw : null;
      const show = ([p, q], by) => [...(by ? ['F', '=', ...String(by), ','] : []), { k: 'frac', r: [[...String(p)], [...String(q)]] }];
      h.show = null;
      if (cut < 0) {
        this.raw = C.S.simplify === 'Manual' && C.S.complex === 'Real' ? f : null;
        if (this.raw) h.show = show(f);
        return;
      }
      if (!f) {
        const v = C.evaluate(left);
        f = C.isNum(v) && v.real && C.fractionOf(v.f, 99999, 5e-13);
        f = f && f.map(Number);
      }
      if (!f) throw new C.CalcError('Argument ERROR');
      const [p, q] = f,
        both = (n) => p % n === 0 && q % n === 0,
        typed = h.row.slice(cut + 1);
      let by = typed.length ? num(typed) : 2;
      if (!typed.length) while (by <= Math.min(p, q) && !both(by)) by++;
      if (!typed.length && !both(by)) by = 1;
      if (!by || !both(by)) throw new C.CalcError('Argument ERROR');
      this.raw = [p / by, q / by];
      h.show = show(this.raw, by);
    },
    work(h) {
      const END = { '▶DMS': 'dms', '▶r∠θ': 'polar', '▶a+bi': 'rect' };
      try {
        const last = h.row.at(-1),
          simp = h.row.indexOf('▶Simp');
        const row = END[last] ? h.row.slice(0, -1) : simp >= 0 ? h.row.slice(0, simp) : h.row;
        if (END[last]) h.mode = END[last];
        h.v = last === 'Rnd' && h.row.length === 1 ? C.evaluate(['RndFix(', 'Ans', ',', C.S.display.startsWith('Fix') ? C.S.display.slice(3) : '9', ')']) : C.evaluate(row);
        this.simp(h);
        // the ÷ key, a typed decimal point and SolveN give decimals, the fraction key gives a fraction. FORMAT swaps them
        const has = (row) => row.some((t) => (typeof t === 'object' ? window.CGS.slots(t).some(has) : ['÷', '.', 'SolveN('].includes(t) || (t === 'Ans' && this.byKey)));
        const through = has(row);
        const whole = C.isNum(h.v) && (!h.v.real || Number.isInteger(h.v.f));
        this.byKey = through && !whole;
        if (this.byKey && !h.show && h.mode === 'std') h.mode = 'dec';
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
    // 1+1×10² becomes 1+(1×10²) once it is worked out
    brackets(row) {
      row.forEach((t) => typeof t === 'object' && window.CGS.slots(t).forEach((s) => this.brackets(s)));
      for (let i = row.length - 1; i > 0; i--) {
        if (row[i] !== '×₁₀' || row[i + 1]?.k !== 'pow' || row[i + 2] === '°') continue;
        let a = i;
        while (/^[0-9.]$/.test(row[a - 1] ?? '')) a--;
        if (a === i || (row[a - 1] === '(' && row[i + 2] === ')')) continue;
        row.splice(i + 2, 0, ')');
        row.splice(a, 0, '(');
      }
      return row;
    },
    run(mode) {
      if (this.edit) {
        const from = this.at / 2;
        this.hist[from].row = this.brackets(clone(this.edit.root));
        this.hist[from].mode = mode;
        for (let i = from; i < this.hist.length; i++) this.work(this.hist[i]);
        this.edit = null;
        this.at = null;
        return;
      }
      // EXE on an empty line works the last calculation out again, so Ans moves on
      if (this.e.empty && (this.at !== null || !this.hist.length)) return;
      const h = { row: this.brackets(clone(this.e.empty ? this.hist.at(-1).row : this.e.root)), mode };
      this.work(h);
      if (h.err) return U.msg(h.err, 'ERROR'); // the entry stays put so it can be mended
      this.hist.push(h);
      this.noAns = false;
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
      const had = JSON.stringify(this.e.root).includes('"Ans"');
      if (k === 'AC') {
        if (this.e.empty) this.wipe();
        if (had) this.noAns = true;
        this.e = new Entry();
        return true;
      }
      // a line that starts with one of these carries on from the last answer. The fraction key starts a new fraction,
      // and once Ans has been deleted it stays away until the next calculation
      if (this.e.empty && this.hist.length && !this.noAns && ['+', '−', '×', '÷', 'x²', '^', '!', '▶Simp'].includes(k) && !(k === '−' && U.negative)) this.e.put('Ans');
      if (this.e.key(k)) {
        if (k === 'DEL' && had && this.e.empty) this.noAns = true;
        return true;
      }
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
        { t: '√π (Standard) ↔ Decimal', run: () => (h.mode = modeOf(h) === 'dec' ? 'std' : 'dec') },
        { t: 'a b/c ↔ d/c', run: () => {
          this.toFraction(h);
          h.mode = h.mixed ? 'std' : 'mixed';
          h.mixed = !h.mixed;
        } },
        { t: 'Sexagesimal', run: set('dms') },
        { t: 'ENG Notation', run: () => (h.mode = 'eng' + (h.mode?.startsWith('eng') ? Number(h.mode.slice(3)) + 1 : 0)) },
        { t: 'Reverse ENG Notation', run: () => (h.mode = 'eng' + (h.mode?.startsWith('eng') ? Number(h.mode.slice(3)) - 1 : -1)) },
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
        { t: 'm×n', run: () => U.ask('Dimension', [{ t: 'm (rows)', v: 2 }, { t: 'n (columns)', v: 2 }], (r, c) => {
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
    sim: '<svg viewBox="0 0 74 40"><path d="M8 3Q4 3 4 9v6q0 5-3 5 3 0 3 5v6q0 6 4 6" fill="none" stroke="currentColor" stroke-width="1.6"/><g font-family="LCDtext" font-size="16" fill="currentColor"><text x="10" y="17"><tspan fill="#5b9cf0">a</tspan>X+<tspan fill="#5b9cf0">b</tspan>y=<tspan fill="#5b9cf0">c</tspan></text><text x="10" y="35"><tspan fill="#5b9cf0">d</tspan>X+<tspan fill="#5b9cf0">e</tspan>y=<tspan fill="#5b9cf0">f</tspan></text></g></svg>',
    poly: '<svg viewBox="0 0 74 40"><g font-family="LCDtext" font-size="17" fill="currentColor"><text x="8" y="17"><tspan fill="#2f77e0">a</tspan>X<tspan font-size="10" dy="-6">2</tspan><tspan dy="6">+</tspan><tspan fill="#2f77e0">b</tspan>X</text><text x="14" y="35">+<tspan fill="#2f77e0">c</tspan>=0</text></g></svg>',
    solve: '<svg viewBox="0 0 74 40"><text x="16" y="26" font-family="LCDtext" font-size="18" fill="currentColor"><tspan fill="#2f77e0">a</tspan>X=<tspan fill="#2f77e0">b</tspan></text></svg>',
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

  // a question with its answers listed under it, as the calculator asks for a degree or a type
  const asked = (title, q, now, items, sel) => {
    const n = title ? 4 : 5,
      top = Math.max(0, Math.min(sel - n + 1, items.length - n));
    return `<div class="ttl">${mono(title)}</div><div class="fm">${q}</div><div class="fm">Current ${now}<b>:</b></div>${items.slice(top, top + n).map((t, j) => `<div class="fm pick ${top + j === sel ? 'sel' : ''}" data-row="${top + j}">${t}</div>`).join('')}${items.length > n ? `<div class="bar" style="top:${43 + (57 * top) / items.length}%;height:${(57 * n) / items.length}%"></div>` : ''}`;
  };
  const powX = (p, X = 'X') => (p ? X + (p > 1 ? `<sup>${p}</sup>` : '') : '');
  const polyName = (n, X) => {
    const t = Array.from({ length: n + 1 }, (_, i) => `a<sub>${n - i}</sub>${powX(n - i, X)}`);
    return (n > 3 ? [t[0], t[1], '⋯', t[n]] : t).join('+');
  };
  // small raised and lowered figures as letters of the medium font
  const small = (h) => h.replace(/<sub>(.)<\/sub>/g, (m, c) => (c === 'n' ? 'ₙ' : '₀₁₂₃₄₅₆'[c])).replace(/<sup>(.)<\/sup>/g, (m, c) => '⁰¹²³⁴⁵⁶'[c]);
  // number cells written into the formula: signs on the left, the letter after each box
  const coefficients = (g, data, tail, lead) => {
    const K = data[0].length,
      see = data.length > 1 || lead ? (K > 4 ? 4 : K) : K;
    g.left = Math.max(0, Math.min(Math.max(g.left, g.c - see + 1), g.c));
    const cell = (r, c) => {
      const v = data[r][c],
        neg = v.real && v.f < 0,
        first = c === 0 || (lead && c === K - 1);
      return `<span class="cf ${r === g.r && c === g.c ? 'sel' : ''}" data-cell="${r},${c}"><b>${neg ? '−' : first ? '' : '+'}</b><span class="mono sm">${window.CGS.short(neg ? C.neg(v) : v, 5)}</span></span><span class="sx">${small(tail(c))}</span>`;
    };
    if (!lead) {
      const lines = [];
      for (let c = 0; c < K; c += 3) lines.push([...Array(Math.min(3, K - c)).keys()].map((i) => cell(0, c + i)).join(''));
      return `<div class="eqs poly">${lines.map((l) => `<div class="rw">${l}</div>`).join('')}`;
    }
    const cs = [...Array(see).keys()].map((i) => g.left + i),
      top = Math.max(0, Math.min(g.r - 2, data.length - 4)),
      rs = data.map((_, i) => i).slice(top, top + 4);
    return `<div class="eqs sim ${see === 3 ? 'three' : ''}">${rs.map((i) => `<div class="rw"><i>${i + 1}</i>${cs.map((c) => cell(i, c)).join('')}</div>`).join('')}<u></u></div>`;
  };
  // X1, X2 and so on between brackets, with the chosen one written out in full at the foot
  const solutions = (rows, sel, mode, room = 5) => {
    const top = Math.max(0, Math.min(sel - 2, rows.length - room));
    return `<div class="eqs ans2">${rows.slice(top, top + room).map(([t, v, times], j) => `<div class="rw"><span class="lbl">${small(t)}</span><span class="cf ${top + j === sel ? 'sel' : ''}" data-row="${top + j}"><span class="mono sm">${window.CGS.short(v, v.real ? 6 : 13)}</span></span>${times > 1 ? `<span class="times">×${times}</span>` : ''}</div>`).join('')}</div><div class="foot">${rows[sel] ? value(rows[sel][1], mode) : ''}</div>`;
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
        this.out = roots.map((r, i) => ['X' + (i + 1), r.x, r.times]);
        if (m[0].length === 3) {
          const [a, b, c] = m[0];
          this.out.push(['Δ', C.sub(C.mul(b, b), C.mul(C.int(4), C.mul(a, c)))]);
        }
      } else {
        const r = C.simultaneous(m);
        if (typeof r === 'string') return U.msg(r);
        this.out = r.map((v, i) => ['XYZTUV'[i], v]);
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
        this.sf = new Form('Solver', () => {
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
        return this.type ? asked('Polynomial', 'Degree?', 'Degree ', [2, 3, 4, 5, 6].map((n) => polyName(n)), this.n[1]) : asked('Simultaneous', 'Number of Unknowns?', 'Unknowns ', [2, 3, 4, 5, 6].map((n) => `${n} Unknowns`), this.n[0]);
      const n = this.n[this.type] + 2;
      if (this.type !== 2) {
        const title = small(`<div class="eqt">${this.type ? polyName(n) + '=0' : [...'abcdef'].slice(0, n).map((l, i) => (n > 4 && i > 1 && i < n - 1 ? (i === 2 ? '⋯' : '') : `${l}<sub>n</sub>${'XYZTUV'[i]}`)).filter(Boolean).join('+') + `=${'abcdefg'[n]}<sub>n</sub>`}</div>`);
        if (this.tab === 2) return title + (this.type ? coefficients(this.g, this.g.data, (c) => powX(n - c)) + '<div class="rw end">=0</div></div>' : coefficients(this.g, this.g.data, (c) => (c === n ? '' : 'XYZTUV'[c] + (c === n - 1 ? '=' : '')), true)) + this.g.foot();
        return title + solutions(this.out, this.sel, this.decimal ? 'dec' : 'std');
      }
      return `<div class="ttl">${mono('Solver')}</div><div class="line eq2" style="color:#00f">${mono('Eq:')}${maths(this.e.root)}</div>${answers(this.out.map(([t, v]) => [t, value(v, this.decimal ? 'dec' : 'std')]), -1)}`;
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
    pi: true, oneway: true, tabs: ['Degree', 'Type', 'Editor', 'Result'], tab: 0, n: 0, sign: 0, sel: 0, hold: {},
    settings: ['pi', 'angle', 'display', 'fraction', 'numbers'],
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
      return this.tab === 2 ? this.g : null;
    },
    entry() {
      return this.tab === 2 ? (this.g.e = this.g.e || new Entry()) : null;
    },
    typing() {
      return this.g?.e;
    },
    choose(i) {
      if (this.tab === 3) return (this.sel = i);
      this[this.tab ? 'sign' : 'n'] = i;
      this.go(this.tab + 1);
    },
    go(i) {
      if (i === 2 && this.tab < 2) this.build();
      if (i === 3) return this.solve();
      this.tab = i;
    },
    key(k) {
      if (this.tab === 0) return walk(k, this.n, 5, (v) => (this.n = v), () => this.go(1));
      if (this.tab === 1) return walk(k, this.sign, 4, (v) => (this.sign = v), () => this.go(2));
      if (this.tab === 2) {
        if (this.g.key(k)) return true;
        if (['EXE', 'OK', 'Next'].includes(k)) return this.solve(), true;
        return false;
      }
      if (k === 'FORMAT') return (this.decimal = !this.decimal), true;
      if ((k === '↑' || k === '↓') && this.roots.length) return (this.sel = (this.sel + (k === '↑' ? -1 : 1) + this.roots.length) % this.roots.length), true;
      if (k === 'OK' || k === 'EXE' || k === 'Back') return (this.tab = 2), true;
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
        if (mid[i] && !goesOn) out.push([from, i < roots.length ? i + 1 : 0]);
        // a lone root, such as (x−1)² ≤ 0
        if (eq && i < roots.length && !mid[i] && !mid[i + 1]) out.push([i + 1]);
      }
      this.where = !out.length
        ? 'No Solution'
        : out.length === 1 && out[0].length === 2 && !out[0][0] && !out[0][1]
          ? 'All Real Numbers'
          : out.map((r) => (r.length === 1 ? `X=X${r[0]}` : `${r[0] ? `X${r[0]}${esc(lt)}` : ''}X${r[1] ? `${esc(lt)}X${r[1]}` : ''}`)).join(', ');
      this.roots = roots.map((v, i) => ['X' + (i + 1), v]);
      this.sel = 0;
      this.decimal = false;
      this.tab = 3;
    },
    html() {
      const n = this.n + 2,
        sign = esc(SIGNS[this.sign]);
      if (this.tab === 0) return asked('Numeric Inequality', 'Degree of Inequality?', 'Degree ', [2, 3, 4, 5, 6].map((d) => polyName(d)), this.n);
      if (this.tab === 1) return asked('Type', 'Type of Inequality?', 'Type ', SIGNS.map((t) => `${polyName(n)}${esc(t)}0`), this.sign);
      const title = small(`<div class="eqt">${polyName(n)}${sign}0</div>`);
      if (this.tab === 2) return title + coefficients(this.g, [this.data()], (c) => powX(n - c)) + `<div class="rw end">${sign}0</div></div>` + this.g.foot();
      return `${title}<div class="where">${this.where}</div>${this.roots.length ? solutions(this.roots, this.sel, this.decimal ? 'dec' : 'std', 4) : ''}`;
    },
    tools() {
      return this.tab === 2 ? [{ t: 'Clear All', run: () => this.data().fill(C.int(0)) }, { t: 'Solve', run: () => this.solve() }] : [];
    },
  };

  // ---------- Base-N ----------
  const BASES = { 10: 'Decimal', 16: 'Hexadecimal', 2: 'Binary', 8: 'Octal' };
  apps['Base-N'] = {
    settings: ['numbers'], base: 10, t: [], p: 0, done: false, out: null, bare: true,
    typing: () => null,
    head: () => '',
    get s() {
      return this.t.join('');
    },
    put(k) {
      if (this.done) {
        // an operator carries on from the last answer
        const v = this.out !== null && /^([+−×÷]|and|or|xor|xnor)$/.test(k) ? (this.base === 10 ? this.out : BigInt.asUintN(32, this.out)).toString(this.base).toUpperCase().replace('-', '−') : '';
        this.t = [...v];
        this.p = this.t.length;
        this.done = false;
      }
      this.t.splice(this.p++, 0, k);
    },
    parse() {
      const ok = { 10: /^\d+$/, 16: /^[\dA-F]+$/, 2: /^[01]+$/, 8: /^[0-7]+$/ };
      const bad = () => {
        throw new C.CalcError('Syntax ERROR');
      };
      const toks = this.s.match(/and|or|xnor|xor|Not|Neg|[hbdo]?[0-9A-F]+|[+−×÷()]/g) || bad();
      let i = 0;
      const w = (n) => BigInt.asIntN(32, n);
      const fits = (n) => (n > 2147483647n || n < -2147483648n ? bad2() : n);
      const bad2 = () => {
        throw new C.CalcError('Math ERROR');
      };
      const atom = () => {
        let t = toks[i++];
        if (t === '−' || t === 'Neg') return -atom();
        if (t === 'Not') return ~atom();
        if (t === '(') {
          const v = or();
          if (toks[i] === ')') i++;
          return v;
        }
        // h, d, b or o in front of a number names its base
        const mark = { h: 16, d: 10, b: 2, o: 8 }[t?.[0]],
          base = mark || this.base;
        if (mark) t = t.slice(1);
        if (!t || !ok[base].test(t)) bad();
        const v = [...t].reduce((n, c) => n * BigInt(base) + BigInt(parseInt(c, 16)), 0n);
        return base === 10 ? fits(v) : v < 2n ** 32n ? w(v) : bad2();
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
      if (/^[0-9A-F+−×÷()]$/.test(k)) return this.put(k), true;
      if (k === '←' || k === '→k') {
        if (this.done) ((this.done = false), (this.p = k === '←' ? this.t.length : 0));
        else this.p = (this.p + (k === '←' ? this.t.length : 1)) % (this.t.length + 1);
        return true;
      }
      if (k === 'DEL') {
        this.done = false;
        if (this.p) this.t.splice(--this.p, 1);
        return true;
      }
      if (k === 'AC') return ((this.t = []), (this.p = 0), (this.done = false), (this.out = null)), true;
      if (k === 'EXE' || k === 'OK') {
        if (this.t.length) ((this.out = this.parse()), (this.done = true));
        return true;
      }
      if (k === 'FORMAT') return (this.base = { 10: 16, 16: 2, 2: 8, 8: 10 }[this.base]), true;
      return false;
    },
    html() {
      const u = BigInt.asUintN(32, this.out ?? 0n),
        bin = u.toString(2).padStart(32, '0').match(/.{4}/g);
      const rows = [['Hex', u.toString(16).toUpperCase().padStart(8, '0')], ['Dec', String(this.out ?? 0n).replace('-', '−')], ['Oct', u.toString(8).padStart(11, '0')], ['Bin', `${bin.slice(0, 4).join(' ')}<br>${bin.slice(4).join(' ')}`]];
      const show = this.t.map((c, i) => `${!this.done && i === this.p ? '<i class="caret"></i>' : ''}${[...c].map((l) => `<b class="${/^[A-F]$/.test(c) ? 'hx' : ''}">${l}</b>`).join('')}`).join('');
      return `<div class="line bn"><span class="mono">${show}${!this.done && this.p === this.t.length ? '<i class="caret"></i>' : ''}</span></div><div class="bb" data-key="FORMAT">[${BASES[this.base]}] <i>⇄</i></div>${rows.map(([t, v]) => `<div class="bv"><b>${t}</b><span>${this.out === null ? (t === 'Bin' ? '<br>' : '') : v}</span></div>`).join('')}`;
    },
    choose(b) {
      this.base = b;
    },
    tools() {
      return [
        { t: 'Number Base', sub: () => [10, 16, 2, 8].map((b) => ({ t: BASES[b], on: b === this.base, run: () => (this.base = b) })) },
        { t: 'Hex Digits', sub: () => [...'ABCDEF'].map((l) => ({ t: l, run: () => this.put(l) })) },
        { t: 'Logic', sub: () => ['and', 'or', 'xor', 'xnor', 'Not', 'Neg'].map((l) => ({ t: l, run: () => this.put(l) })) },
        { t: 'Base Prefix', sub: () => [['d', 'Decimal'], ['h', 'Hexadecimal'], ['b', 'Binary'], ['o', 'Octal']].map(([l, n]) => ({ t: `${l} (${n})`, run: () => this.put(l) })) },
      ];
    },
  };
})();

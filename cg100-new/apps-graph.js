// Graph&Table, Dyna Graph, Conic Graphs and Recursion
(function () {
  const C = window.CG,
    U = window.CGU,
    apps = window.CGA,
    { Entry, Form, Grid, draw, maths, mono, value, esc, PEN, niceStep, dec } = window.CGS;
  const COLOURS = Object.keys(PEN);
  const text = (row) => C.text(row).replace(/\bnPr\b/g, 'P');
  const colourMenu = (get, set) => COLOURS.map((c) => ({ h: `<span class="sw" style="background:${PEN[c]}"></span> ${c}`, t: c, on: get() === c, run: () => set(c) }));
  window.CGcolours = colourMenu;

  // Split off a trailing [a,b] range or [A=1,2,3] family from a typed function
  function split(row) {
    let depth = 0;
    for (let i = 0; i < row.length; i++) {
      const t = row[i];
      if (typeof t !== 'string') continue;
      if (t.endsWith('(') || t === '{') depth++;
      if (t === ')' || t === '}') depth--;
      if (!depth && t === ',' && row[i + 1] === '[') {
        const inside = row.slice(i + 2, row.at(-1) === ']' ? -1 : undefined);
        const parts = [[]];
        let d = 0;
        for (const s of inside) {
          if (typeof s === 'string' && s.endsWith('(')) d++;
          if (s === ')') d--;
          s === ',' && !d ? parts.push([]) : parts.at(-1).push(s);
        }
        return { body: row.slice(0, i), parts };
      }
    }
    return { body: row, parts: null };
  }
  // One typed line can give several curves: a list or a family of values
  function curvesOf(row, v) {
    const { body, parts } = split(row);
    const ast = C.parse(body);
    if (parts && parts[0][1] === '=') {
      const name = parts[0][0];
      return [parts[0].slice(2), ...parts.slice(1)].map((p) => {
        const val = C.evaluate(p);
        return { f: C.asFunction(ast, v, { [name]: val }), ast };
      });
    }
    const [lo, hi] = parts ? parts.map((p) => C.evaluate(p).f) : [];
    const lists = [];
    const find = (e) => Array.isArray(e) && (e[0] === 'list' ? lists.push(e) : e.forEach(find));
    find(ast);
    if (lists.length) {
      const n = lists[0][1].length;
      if (lists.some((l) => l[1].length !== n)) throw new C.CalcError('Dimension ERROR');
      const pick = (e, i) => (!Array.isArray(e) ? e : e[0] === 'list' ? e[1][i] : e[0] === 'num' ? e : e.map((x) => pick(x, i)));
      return Array.from({ length: n }, (_, i) => ({ f: C.asFunction(pick(ast, i), v), lo, hi }));
    }
    return [{ f: C.asFunction(ast, v), lo, hi }];
  }
  window.CGcurves = curvesOf;

  const TYPES = { 'y=': 'x', 'r=': 'θ', Param: 'T', 'x=': 'Y', 'y>': 'x', 'y<': 'x', 'y≥': 'x', 'y≤': 'x' };
  const gt = (apps['Graph&Table'] = {
    tabs: ['Function', 'Graph', 'Table'], tab: 0, sel: 0, type: 'y=',
    settings: ['angle', 'grid', 'axes', 'eq', 'deriv', 'union', 'display', 'complex', 'numbers'],
    cx: true, edit: false, dom: { a: -3, b: 3, s: 1 },
    lines: Array.from({ length: 20 }, (_, i) => ({ type: 'y=', e: new Entry(), e2: new Entry(), on: true, color: ['Blue', 'Red', 'Green', 'Magenta', 'Black', 'Cyan'][i % 6] })),
    full() {
      return this.tab === 1 && this.v.mode;
    },
    get rows() {
      // parametric functions take two lines
      return this.lines.flatMap((l, i) => (l.type === 'Param' ? [[l, i, 0], [l, i, 1]] : [[l, i, 0]]));
    },
    cur() {
      const [l, i, p] = this.rows[this.sel];
      return { l, i, e: p ? l.e2 : l.e };
    },
    publish() {
      for (const k in C.FNS) delete C.FNS[k];
      this.lines.forEach((l, i) => {
        if (l.type === 'y=' && !l.e.empty)
          try {
            C.FNS[i + 1] = C.parse(split(l.e.root).body);
          } catch (err) {
            /* reported when it is drawn */
          }
      });
    },
    make() {
      this.publish();
      const out = [];
      this.lines.forEach((l, i) => {
        if (!l.on || l.e.empty || (l.type === 'Param' && l.e2.empty)) return;
        const color = PEN[l.color],
          name = { 'y=': 'y', 'r=': 'r', 'x=': 'x', Param: 'x' }[l.type] || 'y',
          label = `${name}${i + 1}${'<>≤≥'.includes(l.type[1]) ? l.type[1] : '='}${text(l.e.root)}`;
        if (l.type === 'Param') {
          const [x, y] = [l.e, l.e2].map((e) => curvesOf(e.root, 'T')[0]);
          out.push({ color, label, i, l, points: (g) => this.sweep(g, (t) => [x.f(t), y.f(t)], x.lo, x.hi), table: [x.f, y.f] });
        } else if (l.type === 'r=') {
          for (const c of curvesOf(l.e.root, 'θ')) {
            const k = (2 * Math.PI) / C.perTurn();
            out.push({ color, label, i, l, points: (g) => this.sweep(g, (t) => [c.f(t) * Math.cos(t * k), c.f(t) * Math.sin(t * k)], c.lo, c.hi), table: [c.f] });
          }
        } else if (l.type === 'x=') {
          const c = curvesOf(l.e.root, 'Y')[0];
          out.push({ color, label, i, l, points: (g) => {
            const { ymin, ymax } = g.w;
            return Array.from({ length: 401 }, (_, j) => {
              const y = ymin + ((ymax - ymin) * j) / 400, x = c.f(y);
              return Number.isFinite(x) ? [g.X(x), g.Y(y)] : null;
            });
          } });
        } else for (const c of curvesOf(l.e.root, 'x')) out.push({ ...c, color, label, i, l, ineq: '<>≤≥'.includes(l.type[1]) ? l.type[1] : null, dash: '<>'.includes(l.type[1]) ? [5, 4] : [], table: [c.f] });
      });
      return out;
    },
    sweep(g, at, lo, hi) {
      const w = g.w,
        out = [],
        a = lo ?? w.t0,
        b = hi ?? w.t1;
      const n = Math.min(4000, Math.max(200, Math.ceil(Math.abs((b - a) / w.dt)) * 4));
      for (let i = 0; i <= n; i++) {
        const [x, y] = at(a + ((b - a) * i) / n);
        out.push(Number.isFinite(x + y) ? [g.X(x), g.Y(y)] : null);
      }
      return out;
    },
    shadeIneq(gr) {
      const list = this.cs.filter((c) => c.ineq);
      if (!list.length) return;
      const g = gr.g,
        W = 192,
        H = Math.round(gr.H / 2);
      const hit = (c, x, y) => {
        const v = c.f(x);
        return Number.isFinite(v) && (c.ineq === '>' || c.ineq === '≥' ? y > v : y < v);
      };
      const cells = [];
      for (let i = 0; i < W; i++) {
        const x = gr.w.xmin + ((i + 0.5) / W) * (gr.w.xmax - gr.w.xmin);
        const vs = list.map((c) => c.f(x));
        for (let j = 0; j < H; j++) {
          const y = gr.w.ymax - ((j + 0.5) / H) * (gr.w.ymax - gr.w.ymin);
          const on = list.filter((c, k) => Number.isFinite(vs[k]) && (c.ineq === '>' || c.ineq === '≥' ? y > vs[k] : y < vs[k]));
          if (U.opt.union ? on.length : on.length === list.length) cells.push([i, j, on[0].color]);
        }
      }
      g.save();
      g.imageSmoothingEnabled = false;
      const tint = {};
      for (const [i, j, c] of cells) ((g.fillStyle = tint[c] = tint[c] || gr.dither(c)), g.fillRect(i * 2, j * 2, 2, 2));
      g.restore();
    },
    view() {
      return this.v;
    },
    show(i) {
      this.edit = false;
      if (i === 1) {
        this.cs = this.make();
        this.v.mode = null;
        if (!this.cs.length) ((this.tab = 0), U.msg('No function to draw. Type one first.'));
      }
      if (i === 2) this.table();
    },
    table() {
      const cs = this.make().filter((c) => c.table);
      if (!cs.length) return (this.tab = 0), U.msg('No function for a table. Type one first.');
      if (this.made !== this.key0()) {
        this.made = this.key0();
        this.fill();
      }
      const cols = [];
      for (const c of cs) {
        c.table.forEach((f, j) => cols.push({ h: c.l.type === 'Param' ? (j ? 'yt' : 'xt') + (c.i + 1) : (c.l.type === 'r=' ? 'r' : 'y') + (c.i + 1), f }));
        if (U.opt.deriv) c.table.forEach((f) => cols.push({ h: `y'${c.i + 1}`, f: (x) => C.tidyFloat(C.derivative(f, x)) }));
      }
      this.cols = cols;
      const first = cs[0].l.type === 'Param' ? 'T' : cs[0].l.type === 'r=' ? 'θ' : 'x';
      const num = (f, x) => {
        try {
          const y = f(x.f);
          return Number.isFinite(y) ? C.recover(C.tidyFloat(y, 1e-13)) : 'ERROR';
        } catch (err) {
          return 'ERROR';
        }
      };
      const old = this.g;
      this.g = new Grid({ cols: () => cols.length + 1, rows: () => this.xs.length, head: (c) => (c ? cols[c - 1].h : `<i>${first}</i>`), get: (r, c) => (c ? num(cols[c - 1].f, this.xs[r]) : this.xs[r]), sideW: 1, side: () => '', width: cols.length > 2 ? 0 : 0, r: old?.r || 0, c: 0,
        set: (r, c, v) => {
          if (c) throw new C.CalcError('Only the x column can be changed');
          this.xs[r] = v;
        }, drop: (r) => this.xs.length > 1 && this.xs.splice(r, 1) });
      this.g.width = Math.max(92, Math.floor(374 / Math.min(4, cols.length + 1)));
    },
    key0() {
      return JSON.stringify(this.dom);
    },
    fill() {
      const { a, b, s } = this.dom;
      const n = Math.floor((b - a) / s + 1e-9);
      if (!(s !== 0) || n < 0 || n > 998) throw new C.CalcError('Range ERROR');
      this.xs = Array.from({ length: n + 1 }, (_, i) => C.recover(Number((a + i * s).toPrecision(13))));
    },
    typing() {
      return this.tab === 0 && this.edit ? this.cur().e : this.tab === 2 ? this.g?.e : null;
    },
    entry() {
      if (this.tab === 2) return (this.g.e = this.g.e || new Entry());
      if (this.tab) return null;
      this.edit = true;
      this.arm();
      return this.cur().e;
    },
    arm() {
      const { l, e } = this.cur();
      if (l.e.empty && l.e2.empty) l.type = this.type;
      this.keepE = e;
      this.before = window.CGS.clone(e.root);
    },
    grid() {
      return this.tab === 2 ? this.g : null;
    },
    choose(i) {
      if (this.tab === 0) ((this.sel = i), (this.edit = false));
    },
    accept() {
      const { l, e } = this.cur();
      if (!e.empty) C.parse(split(e.root).body); // complain now, not on the graph
      this.edit = false;
      this.publish();
      this.sel = Math.min(this.rows.length - 1, this.sel + 1);
    },
    key(k) {
      if (this.tab === 1) return this.v.key(k) || this.graphKey(k);
      if (this.tab === 2) {
        if (this.g.key(k)) return true;
        if (k === 'Back') return U.tab(0), true;
        return k === 'EXE' || k === 'OK';
      }
      if (this.edit) {
        const e = this.cur().e;
        if (k === 'EXE' || k === 'OK') return this.accept(), true;
        if (k === 'Back') return e.set(this.before), (this.edit = false), true;
        if (k === 'AC') return e.empty ? (this.edit = false) : e.set([]), true;
        if (k === 'Next' || k === 'Prev') return this.accept(), false;
        const v = { 'r=': 'θ', Param: 'T', 'x=': 'Y' }[this.cur().l.type];
        if (k === 'x' && v) return e.put(v), true;
        return e.key(k), true;
      }
      const n = this.rows.length;
      if (k === '↑' || k === '↓') return (this.sel = (this.sel + (k === '↑' ? -1 : 1) + n) % n), true;
      if (k === 'PageUp' || k === 'PageDown') return (this.sel = Math.max(0, Math.min(n - 1, this.sel + (k === 'PageUp' ? -6 : 6)))), true;
      const { l, e } = this.cur();
      if (k === 'OK') return e.empty ? 0 : (l.on = !l.on), true;
      if (k === 'EXE') return U.tab(1), true;
      if (k === 'DEL') return l.e.set([]), l.e2.set([]), this.publish(), true;
      if (k === 'AC') return U.ask('Delete all functions?', [], () => this.clear()), true;
      if (k === '→k' || k === '←') {
        if (e.empty) return true;
        this.edit = true;
        this.arm();
        e.home(k === '←');
        return true;
      }
      if (['Next', 'Prev', 'Back'].includes(k)) return false;
      this.edit = true;
      this.arm();
      e.set([]);
      return this.key(k);
    },
    graphKey(k) {
      if (k === 'Back') return U.tab(0), true;
      return false;
    },
    clear() {
      this.lines.forEach((l) => (l.e.set([]), l.e2.set([]), (l.type = 'y=')));
      this.sel = 0;
      this.publish();
    },
    html() {
      if (this.tab === 1) return this.v.html();
      if (this.tab === 2) return this.g ? this.g.html(7) : '';
      const rows = this.rows;
      this.sel = Math.min(this.sel, rows.length - 1);
      this.top = Math.min(Math.max(this.top || 0, this.sel - 6), this.sel);
      return `<div class="hist" style="padding:0">${rows.slice(this.top, this.top + 7).map(([l, i, p], j) => {
        const r = this.top + j,
          on = r === this.sel,
          e = p ? l.e2 : l.e;
        const blank = l.e.empty && l.e2.empty;
        const type = blank ? this.type : l.type;
        const n = type === 'Param' ? (p ? 'yt' : 'xt') + (i + 1) + '=' : type[0] + (i + 1) + (type[1] || '=');
        return `<div class="line ${on ? 'now' : ''} ${on && !this.edit ? 'sel' : ''}" data-row="${r}" style="padding-left:2px"><svg width="18" height="18" viewBox="0 0 18 18" style="flex:none;opacity:${e.empty ? 0.25 : 1}"><rect x="2" y="2" width="14" height="14" fill="#fff" stroke="#333" stroke-width="1.5"/>${l.on && !e.empty ? `<path d="M4 9l4 4 7-10" fill="none" stroke="${PEN[l.color]}" stroke-width="2.6"/>` : ''}</svg><span class="mono" style="color:${on && !this.edit ? '#fff' : PEN[l.color]};margin:0 2px;zoom:.86">${[...n].map((c) => `<b style="min-width:13px">${esc(c)}</b>`).join('')}</span><span class="mono">${on && this.edit ? e.html() || '<i class="caret"></i>' : draw(e.root)}</span></div>`;
      }).join('')}</div>`;
    },
    tools() {
      if (this.tab === 1) return this.v.tools([{ t: 'Table with x-values', run: () => U.tab(2) }]);
      if (this.tab === 2)
        return [
          { t: 'Set Table Domain', run: () => U.ask('Table Domain', [{ t: 'Start', v: this.dom.a }, { t: 'End', v: this.dom.b }, { t: 'Step', v: this.dom.s }], (a, b, s) => {
            this.dom = { a, b, s };
            this.fill();
            this.made = this.key0();
          }) },
          { t: 'Graph Points', run: () => this.plot(false) },
          { t: 'Graph Points (Joined)', run: () => this.plot(true) },
          { t: 'Insert Row', run: () => this.xs.splice(this.g.r, 0, C.int(0)) },
          { t: 'Delete Row', run: () => this.xs.length > 1 && this.xs.splice(this.g.r, 1) },
          { t: 'Store List', sub: () => U.names('List').slice(0, 26).map((n) => ({ t: n.replace('List', 'List '), run: () => {
            C.VARS[n] = this.xs.map((_, r) => this.g.get(r, this.g.c)).filter((v) => typeof v !== 'string');
            U.msg(`Saved to ${n}`);
          } })) },
        ];
      const { l } = this.cur();
      return [
        { t: 'Function Type', sub: () => Object.keys(TYPES).map((t) => ({ t: { 'y=': 'y=f(x)', 'r=': 'r=f(θ)', Param: 'Param', 'x=': 'x=f(y)' }[t] || t + 'f(x)', on: this.type === t, run: () => {
          this.type = t;
          if (l.e.empty) l.type = t;
        } })) },
        { t: 'Change Symbol', sub: () => ['y=', 'y>', 'y<', 'y≥', 'y≤'].map((t) => ({ t, on: l.type === t, run: () => TYPES[l.type] === 'x' && (l.type = t) })) },
        { t: 'Line Color', sub: () => colourMenu(() => l.color, (c) => (l.color = c)) },
        { t: 'View Window', run: () => this.v.window() },
        { t: 'Linear Equation', run: () => U.ask('y−y₁=m(x−x₁)', [{ t: 'm', v: 1 }, { t: 'x₁', v: 0 }, { t: 'y₁', v: 0 }], (m, x, y) => {
          l.type = 'y=';
          l.e.set([...C.show(C.recover(m)), '(', 'x', ...(x < 0 ? ['+'] : ['−']), ...C.show(C.recover(Math.abs(x))), ')', ...(y < 0 ? ['−'] : ['+']), ...C.show(C.recover(Math.abs(y)))]);
          this.publish();
        }) },
        { t: 'Delete', sub: () => [{ t: 'Delete', run: () => (l.e.set([]), l.e2.set([]), this.publish()) }, { t: 'Delete All', run: () => this.clear() }] },
      ];
    },
    plot(join) {
      const c = Math.max(1, this.g.c);
      const pts = this.xs.map((x, r) => [x.f, this.g.get(r, c)]).filter((p) => typeof p[1] !== 'string').map(([x, y]) => [x, y.f]);
      this.cs = [];
      this.tab = 1;
      this.v.mode = null;
      this.plotted = { pts, join };
      this.v.extra = (gr, when) => {
        this.shadeWhen(gr, when);
        if (when !== 'over' || !this.plotted || this.cs.length) return;
        if (join) gr.path(pts.map(([x, y]) => [gr.X(x), gr.Y(y)]), PEN.Blue, 1.5);
        pts.forEach(([x, y]) => gr.dot(x, y, PEN.Red));
      };
    },
    shadeWhen(gr, when) {
      if (when === 'under') this.shadeIneq(gr);
    },
  });
  gt.v = new U.View({}, () => gt.cs || [], (gr, when) => gt.shadeWhen(gr, when), { param: true });

  // ---------- Dyna Graph: a formula with letters you can turn up and down ----------
  apps['Dyna Graph'] = {
    oneway: true, tabs: ['Function', 'Setup', 'Graph'], tab: 0, cx: true, sel: 0, vals: { A: C.int(1) }, step: 1,
    settings: ['angle', 'grid', 'axes', 'display'],
    READY: ['Ax+B', 'A(x-B)^2+C', 'Ax^2+Bx+C', 'Ax^3+Bx^2+Cx+D', 'Asin(Bx+C)', 'Acos(Bx+C)', 'Atan(Bx+C)'],
    e: new Entry(),
    entry() {
      return this.tab === 0 ? this.e : null;
    },
    typing() {
      return this.tab === 0 ? this.e : this.f?.e;
    },
    form() {
      return this.tab === 1 ? this.f : null;
    },
    vars() {
      const out = new Set();
      const look = (r) => r.forEach((t) => (typeof t === 'object' ? window.CGS.slots(t).forEach(look) : /^[A-Z]$/.test(t) && out.add(t)));
      look(this.e.root);
      return [...out].slice(0, 5);
    },
    get v() {
      return (this._v = this._v || new U.View({}, () => (this.fn ? [{ f: C.asFunction(this.fn, 'x', this.vals), color: PEN.Blue, label: '' }] : [])));
    },
    view() {
      return this.v;
    },
    show(i) {
      if (i > 0) {
        this.fn = C.parse(this.e.root.length ? this.e.root : ['(']);
        this.vars().forEach((v) => (this.vals[v] = this.vals[v] || C.int(v === 'A' ? 1 : 0)));
        this.pick = this.vars().includes(this.pick) ? this.pick : this.vars()[0];
        if (!this.pick) throw ((this.tab = 0), new C.CalcError('Use a letter such as A in the formula'));
        this.f = this.f || new Form('Dyna Setup', () => [
          { t: 'Dynamic', v: () => mono(this.pick), menu: () => this.vars().map((v) => ({ t: v, on: v === this.pick, run: () => (this.pick = v) })) },
          ...this.vars().map((v) => ({ t: ' ' + v, num: { get: () => this.vals[v], set: (n) => (this.vals[v] = n) } })),
          { t: 'Step', num: { get: () => C.recover(this.step), set: (n) => (this.step = n.f) } },
          { button: 'Draw Graph', run: () => U.tab(2) },
        ]);
      }
    },
    html() {
      if (this.tab === 0) return `<div class="ttl">${mono('Dynamic Func:y=')}</div><div class="line"><span class="mono">y=${this.e.html() || '<i class="caret"></i>'}</span></div><div style="padding:52px 8px;color:#555">TOOLS has ready-made formulas. Letters A to E become values you can change.</div>`;
      if (this.tab === 1) return this.f.html();
      return `${this.v.html()}<div class="line" style="position:absolute;left:0;top:0;background:#fbfcfad8;color:#1b1bd6">${this.vars().map((v) => `<span class="mono sm" style="${v === this.pick ? 'background:#000;color:#fff;' : ''}margin-right:6px;padding:0 3px">${v}=${C.text(C.show(this.vals[v], 'dec'))}</span>`).join('')}</div>`;
    },
    key(k) {
      if (this.tab === 0) {
        if (k === 'EXE' || k === 'OK' || k === 'Next') return U.tab(1), true;
        if (k === 'AC') return this.e.set([]), true;
        return this.e.key(k);
      }
      if (this.tab === 1) return this.f.key(k, U);
      if (this.v.mode) return this.v.key(k);
      const d = { '←': -1, '→k': 1 }[k];
      if (d) {
        this.vals[this.pick] = C.recover(Number((this.vals[this.pick].f + d * this.step).toPrecision(12)));
        return true;
      }
      if (k === '↑' || k === '↓') {
        const vs = this.vars();
        this.pick = vs[(vs.indexOf(this.pick) + (k === '↓' ? 1 : -1) + vs.length) % vs.length];
        return true;
      }
      return this.v.key(k);
    },
    tools() {
      if (this.tab === 2) return this.v.tools([{ t: 'Set Step', run: () => U.ask('Step', [{ t: 'Step', v: this.step }], (s) => (this.step = s)) }]);
      return [{ t: 'Built-in Function', sub: () => this.READY.map((s) => ({ t: 'y=' + s.replace('^2', '²').replace('^3', '³').replaceAll('-', '−'), run: () => {
        this.e.set(C.tokenize(s.replace(/([A-D])x\^(\d)/g, '$1x^$2')).flatMap((t, i, a) => (t === '^' ? [{ k: 'pow', r: [[a[i + 1]]] }] : a[i - 1] === '^' ? [] : [t])));
        this.tab = 0;
      } })) }];
    },
  };

  // ---------- Conic Graphs ----------
  const CON = [
    ['x=A(y−K)²+H', ['A', 'H', 'K'], 'xp'], ['y=A(x−H)²+K', ['A', 'H', 'K'], 'yp'],
    ['(x−H)²+(y−K)²=R²', ['H', 'K', 'R'], 'circle'], ['x²+y²+Dx+Ey+F=0', ['D', 'E', 'F'], 'circle2'],
    ['(x−H)²÷A²+(y−K)²÷B²=1', ['A', 'B', 'H', 'K'], 'ell'], ['(x−H)²÷A²−(y−K)²÷B²=1', ['A', 'B', 'H', 'K'], 'hx'], ['(y−K)²÷A²−(x−H)²÷B²=1', ['A', 'B', 'H', 'K'], 'hy'],
  ];
  const conic = (apps['Conic Graphs'] = {
    oneway: true, tabs: ['Select', 'Setup', 'Graph'], tab: 0, sel: 0, settings: ['grid', 'axes', 'display'], c: { A: 1, B: 1, H: 0, K: 0, R: 1, D: 0, E: 0, F: -1 },
    shape() {
      const { A, B, H, K, D, E, F } = this.c;
      let R = this.c.R,
        [h, k] = [H, K];
      const kind = CON[this.sel][2];
      if (kind === 'circle2') {
        [h, k] = [-D / 2, -E / 2];
        const r2 = h * h + k * k - F;
        if (r2 <= 0) throw new C.CalcError('Range ERROR');
        R = Math.sqrt(r2);
      }
      if ((kind === 'circle' && !(R > 0)) || (['ell', 'hx', 'hy'].includes(kind) && !(A * B)) || ('xpyp'.includes(kind) && !A)) throw new C.CalcError('Range ERROR');
      return { kind, A: Math.abs(A) * (kind[1] === 'p' ? Math.sign(A) : 1), B: Math.abs(B), H: h, K: k, R };
    },
    get v() {
      return (this._v = this._v || new U.View({}, () => this.curves(), (gr, w) => w === 'over' && this.mark && this.mark.pts?.forEach((p) => gr.dot(...p))));
    },
    curves() {
      const s = this.shape(),
        col = PEN.Blue,
        out = [];
      const pair = (g, lo, hi) => [1, -1].forEach((q) => out.push({ f: (x) => s.K + q * g(x), color: col, lo, hi, label: CON[this.sel][0] }));
      if (s.kind === 'yp') out.push({ f: (x) => s.A * (x - s.H) ** 2 + s.K, color: col, label: CON[this.sel][0] });
      if (s.kind === 'xp') pair((x) => Math.sqrt((x - s.H) / s.A));
      if (s.kind.startsWith('circle')) pair((x) => Math.sqrt(s.R ** 2 - (x - s.H) ** 2), s.H - s.R, s.H + s.R);
      if (s.kind === 'ell') pair((x) => s.B * Math.sqrt(1 - ((x - s.H) / s.A) ** 2), s.H - s.A, s.H + s.A);
      if (s.kind === 'hx') pair((x) => s.B * Math.sqrt(((x - s.H) / s.A) ** 2 - 1));
      if (s.kind === 'hy') pair((x) => s.A * Math.sqrt(((x - s.H) / s.B) ** 2 + 1));
      return out;
    },
    view() {
      return this.v;
    },
    form() {
      return this.tab === 1 ? this.f : null;
    },
    get f() {
      return (this._f = this._f || new Form('Conic Setup', () => [...CON[this.sel][1].map((n) => ({ t: n, num: { get: () => C.recover(this.c[n]), set: (v) => (this.c[n] = v.f) } })), { button: 'Draw Graph', run: () => U.tab(2) }]));
    },
    entry() {
      const r = this.tab === 1 && this.f.rows[this.f.sel];
      return r && r.num ? (this.f.e = this.f.e || new Entry()) : null;
    },
    typing() {
      return this.f.e;
    },
    choose(i) {
      this.sel = i;
      U.tab(1);
    },
    show(i) {
      this.mark = null;
      if (i === 2) {
        this.f.commit();
        this.v.mode = null;
        try {
          this.shape();
        } catch (err) {
          this.tab = 1;
          throw err;
        }
      }
    },
    html() {
      if (this.tab === 0) return window.CGchoices('Select Equation', CON.map((c) => [c[0]]), this.sel, 6);
      return this.tab === 1 ? this.f.html() : this.v.html();
    },
    key(k) {
      if (this.tab === 0) return window.CGwalk(k, this.sel, CON.length, (v) => (this.sel = v), () => U.tab(1));
      return this.tab === 1 ? this.f.key(k, U) : this.v.key(k);
    },
    facts() {
      const s = this.shape(),
        p = (x, y) => [C.tidyFloat(x), C.tidyFloat(y)],
        { A, B, H, K, R, kind } = s;
      const out = [];
      const say = (t, pts, note) => out.push({ t, run: () => ((this.mark = { pts }), U.msg(note || pts.map(([x, y]) => `(${dec(x)}, ${dec(y)})`).join('  '), t)) });
      if (kind.startsWith('circle')) say('Center', [p(H, K)]), say('Radius', [p(H, K)], `r = ${dec(R)}`);
      if (kind === 'yp') say('Vertex', [p(H, K)]), say('Focus', [p(H, K + 1 / (4 * A))]), say('Directrix', [], `y = ${dec(K - 1 / (4 * A))}`);
      if (kind === 'xp') say('Vertex', [p(H, K)]), say('Focus', [p(H + 1 / (4 * A), K)]), say('Directrix', [], `x = ${dec(H - 1 / (4 * A))}`);
      if (kind === 'ell') {
        const c = Math.sqrt(Math.abs(A * A - B * B));
        say('Center', [p(H, K)]), say('Focus', A >= B ? [p(H - c, K), p(H + c, K)] : [p(H, K - c), p(H, K + c)]), say('Eccentricity', [], `e = ${dec(c / Math.max(A, B))}`);
      }
      if (kind === 'hx' || kind === 'hy') {
        const c = Math.hypot(A, B),
          x = kind === 'hx';
        say('Center', [p(H, K)]), say('Focus', x ? [p(H - c, K), p(H + c, K)] : [p(H, K - c), p(H, K + c)]), say('Vertex', x ? [p(H - A, K), p(H + A, K)] : [p(H, K - A), p(H, K + A)]);
        const m = x ? B / A : A / B;
        say('Asymptotes', [], `gradients ±${dec(m)} through (${dec(H)}, ${dec(K)})`), say('Eccentricity', [], `e = ${dec(c / A)}`);
      }
      return out;
    },
    tools() {
      return this.tab === 2 ? this.v.tools([{ t: 'Conic Solve', sub: () => this.facts() }]) : [];
    },
  });

  // ---------- Recursion ----------
  const KINDS = [['aₙ = general term', 0], ['aₙ₊₁ = two-term', 1], ['aₙ₊₂ = three-term', 2]];
  const rec = (apps.Recursion = {
    tabs: ['Sequence', 'Table'], tab: 0, sel: 0, kind: 1, first: 1, start: 1, end: 10, cx: true, edit: false, graph: false,
    settings: ['sigma', 'angle', 'display', 'grid', 'axes', 'numbers'],
    seqs: ['u', 'v', 'w'].map((n, i) => ({ n, e: new Entry(), on: true, a: [C.int(0), C.int(0)], color: ['Blue', 'Red', 'Green'][i] })),
    get rows() {
      const k = this.kind,
        f = this.first;
      return this.seqs.flatMap((s) => [{ s, h: `${s.n}${['ₙ', 'ₙ₊₁', 'ₙ₊₂'][k]}` }, ...Array.from({ length: k }, (_, j) => ({ s, j, h: `${s.n}${'₀₁₂'[f + j]}` }))]);
    },
    ent() {
      return this.edit ? this.ed : null;
    },
    typing() {
      return this.tab === 0 ? this.ent() : null;
    },
    entry() {
      if (this.tab) return null;
      if (!this.edit) this.begin(this.rows[this.sel].j === undefined);
      return this.ed;
    },
    begin(keep) {
      const r = this.rows[this.sel];
      this.ed = new Entry(!keep ? [] : r.j === undefined ? r.s.e.root : C.show(r.s.a[r.j]));
      this.edit = true;
    },
    // the entry uses names such as "un" and "un+1"; the engine wants single names
    check(row) {
      const ast = C.parse(row.map((t) => (NAMES[t] ? NAMES[t] : t)));
      return ast;
    },
    accept() {
      const r = this.rows[this.sel];
      if (r.j === undefined) {
        if (!this.ed.empty) this.check(this.ed.root);
        r.s.e = new Entry(this.ed.root);
      } else if (!this.ed.empty) r.s.a[r.j] = this.ed.value();
      this.edit = false;
      this.sel = Math.min(this.rows.length - 1, this.sel + 1);
    },
    choose(i) {
      this.sel = i;
      this.edit = false;
    },
    build() {
      const use = this.seqs.filter((s) => s.on && !s.e.empty);
      if (!use.length) throw new C.CalcError('No sequence. Type one first');
      const k = this.kind,
        f = k ? this.first : 0;
      if (!(this.end > this.start) || this.end - this.start > 998 || this.start < 0) throw new C.CalcError('Range ERROR');
      const asts = use.map((s) => this.check(s.e.root));
      const vals = use.map(() => ({}));
      if (k) use.forEach((s, i) => s.a.slice(0, k).forEach((a, j) => (vals[i][f + j] = a)));
      const at = (n) => {
        // names seen from term n: un, un+1, vn, ...
        const env = { n: C.int(n) };
        use.forEach((s, i) => [0, 1].forEach((d) => vals[i][n + d] && (env[s.n + d] = vals[i][n + d])));
        return env;
      };
      const slim = (v) => (v.e && v.e.some((t) => String(t.p).length + String(t.q).length > 24) ? C.num(v.f) : v);
      if (!k) for (let n = this.start; n <= this.end; n++) asts.forEach((a, i) => (vals[i][n] = slim(C.run(a, at(n)))));
      else for (let n = f; n + k <= this.end; n++) {
        const env = at(n);
        asts.forEach((a, i) => (vals[i][n + k] = slim(C.run(a, env))));
      }
      const from = Math.max(this.start, f);
      this.ns = Array.from({ length: this.end - from + 1 }, (_, i) => from + i);
      this.cols = use.map((s, i) => ({ h: `${s.n}ₙ`, color: PEN[s.color], get: (n) => vals[i][n] }));
      if (U.opt.sigma) use.forEach((s, i) => {
        let sum = C.int(0);
        const tot = {};
        for (let n = k ? f : this.start; n <= this.end; n++) tot[n] = sum = slim(C.add(sum, vals[i][n]));
        this.cols.push({ h: `Σ${s.n}ₙ`, color: PEN[['Magenta', 'Cyan', 'Black'][i]], get: (n) => tot[n] });
      });
      this.g = new Grid({ cols: () => this.cols.length + 1, rows: () => this.ns.length, head: (c) => (c ? this.cols[c - 1].h : '<i>n</i>'), get: (r, c) => (c ? this.cols[c - 1].get(this.ns[r]) : C.int(this.ns[r])), sideW: 1, side: () => '' });
      this.g.width = Math.max(92, Math.floor(374 / Math.min(4, this.cols.length + 1)));
      this.web = asts;
    },
    grid() {
      return this.tab === 1 && !this.graph ? this.g : null;
    },
    show(i) {
      this.graph = false;
      this.edit = false;
      if (i === 1)
        try {
          this.build();
        } catch (err) {
          this.tab = 0;
          throw err;
        }
    },
    view() {
      return this.v;
    },
    draw(mode) {
      const w = this.v.gr.w;
      this.graph = mode;
      this.v.mode = null;
      this.steps = 0;
      if (mode === 'web') {
        const f = C.asFunction(this.web[0], this.seqs.find((s) => s.on && !s.e.empty).n + '0');
        this.webF = f;
        const xs = this.ns.map((n) => this.cols[0].get(n).f);
        const lo = Math.min(0, ...xs), hi = Math.max(...xs), p = (hi - lo) * 0.2 || 1;
        Object.assign(w, { xmin: lo - p, xmax: hi + p, ymin: lo - p, ymax: hi + p, xs: niceStep(hi - lo + 2 * p), ys: niceStep(hi - lo + 2 * p, 6) });
        return;
      }
      const ys = this.cols.flatMap((c) => this.ns.map((n) => c.get(n).f));
      const lo = Math.min(0, ...ys), hi = Math.max(0, ...ys), p = (hi - lo) * 0.12 || 1, a = this.ns[0], b = this.ns.at(-1);
      Object.assign(w, { xmin: a - (b - a) * 0.12 - 0.5, xmax: b + (b - a) * 0.06 + 0.5, xs: Math.max(1, niceStep(b - a)), ymin: lo - p, ymax: hi + p, ys: niceStep(hi - lo + 2 * p, 6) });
    },
    key(k) {
      if (this.tab === 1) {
        if (this.graph) {
          if (this.graph === 'web' && (k === 'EXE' || k === 'OK')) return this.steps++, true;
          if (this.v.key(k)) return true;
          if (k === 'Back') return (this.graph = false), true;
          return false;
        }
        if (this.g.key(k)) return true;
        if (k === 'Back') return U.tab(0), true;
        return false;
      }
      if (this.edit) {
        if (k === 'EXE' || k === 'OK') return this.accept(), true;
        if (k === 'Back' || k === 'AC') return (this.edit = false), true;
        if (k === 'Next') return this.accept(), false;
        if (k === 'x') return this.ed.put(this.kind ? this.rows[this.sel].s.n + 'ₙ' : 'n'), true;
        return this.ed.key(k), true;
      }
      const n = this.rows.length;
      if (k === '↑' || k === '↓') return (this.sel = (this.sel + (k === '↑' ? -1 : 1) + n) % n), true;
      const r = this.rows[this.sel];
      if (k === 'OK') return (r.s.on = !r.s.on), true;
      if (k === 'EXE') return U.tab(1), true;
      if (k === 'DEL') return r.j === undefined ? r.s.e.set([]) : (r.s.a[r.j] = C.int(0)), true;
      if (k === '→k' || k === '←') return this.begin(true), this.ed.home(k === '←'), true;
      if (['Next', 'Prev', 'Back', 'AC', 'PageUp', 'PageDown'].includes(k)) return false;
      this.begin(false);
      return this.key(k);
    },
    html() {
      if (this.tab === 1) return this.graph ? this.v.html() : this.g.html(7);
      const top = Math.max(0, this.sel - 6);
      return `<div class="hist" style="padding:0">${this.rows.slice(top, top + 7).map((r, j) => {
        const i = top + j,
          on = i === this.sel;
        return `<div class="line ${on ? 'now' : ''} ${on && !this.edit ? 'sel' : ''}" data-row="${i}"><svg width="18" height="18" viewBox="0 0 18 18" style="flex:none;${r.j === undefined ? '' : 'visibility:hidden'}"><rect x="2" y="2" width="14" height="14" fill="#fff" stroke="#333" stroke-width="1.5"/>${r.s.on && !r.s.e.empty ? `<path d="M4 9l4 4 7-10" fill="none" stroke="${PEN[r.s.color]}" stroke-width="2.6"/>` : ''}</svg><span style="font:italic bold 19px/24px Georgia,serif;color:${on && !this.edit ? '#fff' : PEN[r.s.color]};margin:0 5px;white-space:nowrap">${r.h}=</span><span class="mono">${on && this.edit ? this.ed.html() || '<i class="caret"></i>' : r.j === undefined ? draw(r.s.e.root) : draw(C.show(r.s.a[r.j]))}</span></div>`;
      }).join('')}</div>`;
    },
    tools() {
      if (this.tab === 1 && this.graph) return this.v.tools();
      const dom = { t: 'Set Table Domain', run: () => U.ask('Table Domain', [{ t: 'Start', v: this.start }, { t: 'End', v: this.end }], (a, b) => {
        [this.start, this.end] = [Math.round(a), Math.round(b)];
        if (this.tab === 1) this.build();
      }) };
      if (this.tab === 1)
        return [dom, { t: 'Graph Points', run: () => this.draw('pts') }, { t: 'Graph Points (Joined)', run: () => this.draw('join') }, this.kind === 1 && { t: 'Web Graph', run: () => this.draw('web') }, { t: 'Store List', sub: () => U.names('List').slice(0, 26).map((n) => ({ t: n.replace('List', 'List '), run: () => (C.VARS[n] = this.ns.map((_, r) => this.g.get(r, this.g.c))) })) }];
      return [
        { t: 'Type', sub: () => KINDS.map(([t, k]) => ({ t, on: k === this.kind, run: () => ((this.kind = k), (this.sel = 0)) })) },
        this.kind > 0 && { t: 'First Term', sub: () => [0, 1].map((f) => ({ t: 'a' + '₀₁'[f], on: f === this.first, run: () => (this.first = f) })) },
        dom,
        { t: 'n, uₙ, vₙ …', sub: () => ['n', 'uₙ', ...(this.kind === 2 ? ['uₙ₊₁'] : []), 'vₙ', ...(this.kind === 2 ? ['vₙ₊₁'] : []), 'wₙ'].map((t) => ({ t, run: () => this.entry()?.put(t) })) },
        { t: 'Delete All', run: () => this.seqs.forEach((s) => s.e.set([])) },
      ];
    },
  });
  const NAMES = { 'uₙ': 'u0', 'vₙ': 'v0', 'wₙ': 'w0', 'uₙ₊₁': 'u1', 'vₙ₊₁': 'v1', 'wₙ₊₁': 'w1' };
  rec.v = new U.View({}, () => (rec.graph === 'web' ? [{ f: rec.webF, color: PEN.Blue, label: '' }, { f: (x) => x, color: PEN.Black, label: 'y=x' }] : []), (gr, when) => {
    if (when !== 'over') return;
    if (rec.graph === 'web') {
      let x = rec.cols[0].get(rec.ns[0]).f;
      const pts = [[gr.X(x), gr.Y(0)]];
      for (let i = 0; i < rec.steps; i++) {
        const y = rec.webF(x);
        if (!Number.isFinite(y)) break;
        pts.push([gr.X(x), gr.Y(y)], [gr.X(y), gr.Y(y)]);
        x = y;
      }
      gr.path(pts, PEN.Red, 1.4);
      gr.dot(...(rec.steps ? [x, x] : [x, 0]), PEN.Red);
      gr.text('EXE: next step', 4, 13);
      return;
    }
    for (const c of rec.cols) {
      if (rec.graph === 'join') gr.path(rec.ns.map((n) => [gr.X(n), gr.Y(c.get(n).f)]), c.color, 1.5);
      rec.ns.forEach((n) => gr.dot(n, c.get(n).f, c.color));
    }
  });
})();

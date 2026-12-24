// Distribution and Statistics
(function () {
  const C = window.CG,
    U = window.CGU,
    apps = window.CGA,
    { Entry, Form, Grid, mono, value, esc, PEN, niceStep, dec } = window.CGS;
  const choices = window.CGchoices,
    walk = window.CGwalk,
    colours = window.CGcolours,
    D = C.D;

  // ---------- Distribution ----------
  // the little bell pictures: which part is shaded for ≤, between, ≥ and =
  const bell = (i) => {
    const cut = [[4, 17], [14, 23], [20, 33], null][i];
    const y = (x) => 17 - 14 * Math.exp(-(((x - 18.5) / 6) ** 2) / 2);
    const area = cut ? `M${cut[0]} 17` + Array.from({ length: cut[1] - cut[0] + 1 }, (_, k) => `L${cut[0] + k} ${y(cut[0] + k).toFixed(1)}`).join('') + `L${cut[1]} 17z` : '';
    const line = 'M3 17' + Array.from({ length: 31 }, (_, k) => `L${3 + k} ${y(3 + k).toFixed(1)}`).join('');
    return `<svg class="tail" viewBox="0 0 37 20" width="36" height="20"><path d="${area}" fill="currentColor" opacity=".45"/><path d="${line}" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M1 17.500h35M18.500 3v14" stroke="currentColor" stroke-width="1.3"/></svg>`;
  };
  const TAILS = ['(X≤)', '(≤X≤)', '(X≥)', '(X=)'];
  const bars = `<svg viewBox="0 0 66 36"><path d="M2 33h62" stroke="currentColor" stroke-width="2"/>${Array.from({ length: 15 }, (_, i) => `<path d="M${5 + i * 4} 32V${(32 - 30 * Math.exp(-(((i - 7) / 3.2) ** 2) / 2)).toFixed(1)}" stroke="#6da0e8" stroke-width="2.3"/>`).join('')}</svg>`;
  const hill = (d) => `<svg viewBox="0 0 66 36"><path d="${d}" fill="#9cc8f8" stroke="#2f6fd0" stroke-width="1.7"/><path d="M2 33h62" stroke="currentColor" stroke-width="2"/></svg>`;
  const norm = hill('M4 32C24 32 24 3 33 3S42 32 62 32z').replace('</svg>', '<path d="M33 2v31" stroke="currentColor" stroke-width="1.8"/></svg>');
  const skew = hill('M4 32C10 30 12 4 21 4S34 30 62 32z');
  const p1 = (n, t = n, v = 0) => ({ n, t, v });
  const DIST = [
    { name: 'Binomial', svg: bars, disc: true, params: [p1('n', 'Numtrial', 1), p1('p', 'p', 0)], cd: (a, b, q) => D.binCD(a, b, q.n, q.p), pd: (x, q) => D.binPD(x, q.n, q.p), inv: (a, q) => D.invBin(a, q.n, q.p), lo: 0, span: (q) => [q.n * q.p, Math.sqrt(q.n * q.p * (1 - q.p))], max: (q) => q.n },
    { name: 'Normal', svg: norm, params: [p1('m', 'μ', 0), p1('s', 'σ', 1)], cd: (a, b, q) => D.normCD(a, b, q.s, q.m), pd: (x, q) => D.normPD(x, q.s, q.m), inv: (a, q) => D.invNorm(a, q.s, q.m), span: (q) => [q.m, q.s] },
    { name: 'Poisson', svg: bars, disc: true, params: [p1('l', 'λ', 1)], cd: (a, b, q) => D.poiCD(a, b, q.l), pd: (x, q) => D.poiPD(x, q.l), inv: (a, q) => D.invPoi(a, q.l), lo: 0, span: (q) => [q.l, Math.sqrt(q.l)] },
    { name: 'Geometric', svg: bars, disc: true, params: [p1('p', 'p', 0.5)], cd: (a, b, q) => D.geoCD(a, b, q.p), pd: (x, q) => D.geoPD(x, q.p), inv: (a, q) => D.invGeo(a, q.p), lo: 1, span: (q) => [1 / q.p, Math.sqrt(1 - q.p) / q.p] },
    { name: 'Hypergeometric', svg: bars, disc: true, params: [p1('n', 'n', 1), p1('M', 'M', 1), p1('N', 'N', 2)], cd: (a, b, q) => D.hypCD(a, b, q.n, q.M, q.N), pd: (x, q) => D.hypPD(x, q.n, q.M, q.N), inv: (a, q) => D.invHyp(a, q.n, q.M, q.N), lo: 0, span: (q) => [(q.n * q.M) / q.N, Math.sqrt(q.n * (q.M / q.N) * (1 - q.M / q.N)) || 1], max: (q) => Math.min(q.n, q.M) },
    { name: 'Student-t', svg: norm, params: [p1('v', 'df', 1)], cd: (a, b, q) => D.tCD(a, b, q.v), pd: (x, q) => D.tPD(x, q.v), inv: (a, q) => D.invT(a, q.v), span: () => [0, 1.2] },
    { name: 'χ²', svg: skew, params: [p1('v', 'df', 1)], cd: (a, b, q) => D.chiCD(a, b, q.v), pd: (x, q) => (x <= 0 ? NaN : D.chiPD(x, q.v)), inv: (a, q) => D.invChi(a, q.v), lo: 0, span: (q) => [q.v, Math.sqrt(2 * q.v)] },
    { name: 'F', svg: skew, params: [p1('a', 'n:df', 1), p1('b', 'd:df', 1)], cd: (a, b, q) => D.fCD(a, b, q.a, q.b), pd: (x, q) => (x <= 0 ? NaN : D.fPD(x, q.a, q.b)), inv: (a, q) => D.invF(a, q.a, q.b), lo: 0, span: () => [1.2, 0.95] },
  ];
  const di = (apps.Distribution = {
    oneway: true, tabs: ['Select', 'Setup', 'Results'], tab: 0, sel: 0, tail: 0, list: false, z: false, color: 'Blue', xs: { x: C.int(0), lo: C.int(0), hi: C.int(0) }, lists: ['List1', 'List2'],
    settings: ['display', 'fraction', 'grid', 'numbers'],
    q: DIST.map((d) => Object.fromEntries(d.params.map((p) => [p.n, C.recover(p.v)]))),
    get d() {
      return DIST[this.sel];
    },
    full() {
      return this.tab === 2;
    },
    head() {
      return this.tab === 2 && !this.list ? '[TOOLS][OK]: Edit/View Value' : null;
    },
    get f() {
      return (this._f = this._f || Object.assign(new Form('', () => {
        const d = this.d,
          num = (o, n, t, after) => ({ t: ' ' + t, num: { get: () => o[n], set: (v) => ((o[n] = v), after?.()) } });
        const li = (i, t) => ({ t: ' ' + t, v: () => mono(this.lists[i].replace('List', 'List ')), menu: () => U.names('List').slice(0, 26).map((n) => ({ t: n.replace('List', 'List '), on: n === this.lists[i], run: () => (this.lists[i] = n) })) });
        if (!d.disc && this.tail === 3) this.tail = 0;
        return [
          { t: 'Tail', v: () => bell(this.tail) + mono(TAILS[this.tail]), menu: () => TAILS.slice(0, d.disc ? 4 : 3).map((t, i) => ({ h: `${bell(i)} ${esc(t)}`, t, on: i === this.tail, run: () => (this.tail = i) })) },
          { t: ' Data', v: () => mono(this.list ? 'List' : 'Variable'), menu: () => ['Variable', 'List'].map((t, i) => ({ t, on: this.list === !!i, run: () => (this.list = !!i) })) },
          d.name === 'Normal' && { t: ' DisplayZ', v: () => mono(this.z ? 'On' : 'Off'), menu: () => ['On', 'Off'].map((t) => ({ t, on: this.z === (t === 'On'), run: () => (this.z = t === 'On') })) },
          ...(this.list ? (this.tail === 1 ? [li(0, 'L.List'), li(1, 'U.List')] : [li(0, 'List')]) : this.tail === 1 ? [num(this.xs, 'lo', 'Lower'), num(this.xs, 'hi', 'Upper')] : [num(this.xs, 'x', 'x')]),
          ...d.params.map((p) => num(this.q[this.sel], p.n, p.t)),
          !this.list && { t: ' Color', v: () => `<span class="sw" style="background:${PEN[this.color]}"></span>`, menu: () => colours(() => this.color, (c) => (this.color = c)) },
          { button: 'Execute', run: () => U.tab(2) },
        ];
      }), { wide: 9 }));
    },
    form() {
      return this.tab === 1 ? this.f : null;
    },
    entry() {
      const r = this.tab === 1 && this.f.rows[this.f.sel];
      return r && r.num ? (this.f.e = this.f.e || new Entry()) : this.tab === 2 && !this.list ? (this.ed = this.ed || new Entry()) : null;
    },
    typing() {
      return this.tab === 1 ? this.f.e : this.ed;
    },
    choose(i) {
      if (this.tab === 0) {
        this.sel = i;
        U.tab(1);
      }
    },
    par() {
      return Object.fromEntries(Object.entries(this.q[this.sel]).map(([k, v]) => [k, v.f]));
    },
    ok() {
      const d = this.d,
        q = this.par(),
        n = d.name,
        whole = (...v) => v.every((x) => Number.isInteger(x) && x >= 0),
        bad = () => {
          throw new C.CalcError('Out of Domain');
        };
      if (n === 'Binomial' && !(whole(q.n) && q.n < 1e5 && q.p >= 0 && q.p <= 1)) bad();
      if (n === 'Normal' && !(q.s > 0)) bad();
      if (n === 'Poisson' && !(q.l > 0 && q.l < 1000)) bad();
      if (n === 'Geometric' && !(q.p > 0 && q.p <= 1)) bad();
      if (n === 'Hypergeometric' && !(whole(q.n, q.M, q.N) && q.n <= q.N && q.M <= q.N)) bad();
      if (n === 'Student-t' && !(q.v > 0)) bad();
      if (n === 'χ²' && !(whole(q.v) && q.v)) bad();
      if (n === 'F' && !(whole(q.a, q.b) && q.a && q.b)) bad();
      return q;
    },
    prob(x, hi) {
      const d = this.d,
        q = this.par();
      if (this.tail === 3) return d.pd(x, q);
      // whole tails run to the very end of the distribution
      if (this.tail === 0) return d.disc ? d.cd(d.lo, x, q) : d.cd(-Infinity > x ? x : -9.99e99, x, q);
      if (this.tail === 2) return d.disc ? (x <= d.lo ? 1 : this.up(x, q)) : d.cd(x, 9.99e99, q);
      return x > hi ? 0 : d.cd(x, hi, q);
    },
    up(x, q) {
      const d = this.d;
      const m = d.max ? d.max(q) : Infinity;
      if (d.name === 'Geometric') return (1 - q.p) ** (Math.ceil(x) - 1);
      return d.cd(x, m, q);
    },
    show(i) {
      if (i !== 2) return;
      this.f.commit();
      try {
        const q = this.ok();
        if (this.list) return this.runList();
        this.at = this.tail === 1 ? 'lo' : 'x';
        this.ed = null;
        this.work();
        this.frame(q);
      } catch (err) {
        this.tab = 1;
        throw err;
      }
    },
    work() {
      const { x, lo, hi } = this.xs;
      this.p = this.tail === 1 ? this.prob(lo.f, hi.f) : this.prob(x.f);
    },
    frame(q) {
      const d = this.d;
      let [m, s] = d.span(q);
      if (!(s > 0)) s = 1;
      let a = m - 3.9 * s,
        b = m + 3.9 * s;
      if (d.lo !== undefined) a = Math.max(a, d.lo - (b - Math.max(a, d.lo)) * 0.08);
      if (['χ²', 'F'].includes(d.name)) b = d.name === 'F' ? 5 : m + 4.5 * s;
      if (d.max) b = Math.min(b, d.max(q) + 1);
      const g = this.v.gr;
      const top = d.disc ? Math.max(...Array.from({ length: 60 }, (_, i) => d.pd(Math.round(m) - 30 + i, q)).filter(Number.isFinite)) : Math.max(...Array.from({ length: 200 }, (_, i) => d.pd(a + ((b - a) * (i + 1)) / 200, q)).filter(Number.isFinite));
      const H = Math.min(top, d.disc ? 1 : d.name === 'χ²' && q.v < 3 ? 0.6 : d.name === 'F' ? Math.min(top, 1.2) : top) * 1.08;
      Object.assign(g.w, { xmin: a, xmax: b, xs: d.disc ? Math.max(1, niceStep(b - a)) : niceStep(b - a), ymin: -H * 0.17, ymax: H, ys: H });
      g.noY = true;
    },
    get v() {
      return (this._v = this._v || new U.View({}, () => [], (gr, w) => w === 'over' && this.paint(gr), { tall: 144 }));
    },
    view() {
      return this.v;
    },
    paint(gr) {
      const d = this.d,
        q = this.par(),
        col = PEN[this.color],
        g = gr.g,
        { x, lo, hi } = this.xs;
      const [a, b] = this.tail === 0 ? [-Infinity, x.f] : this.tail === 1 ? [lo.f, hi.f] : this.tail === 2 ? [x.f, Infinity] : [x.f, x.f];
      const base = gr.Y(0);
      if (d.disc) {
        const wide = Math.max(1, Math.min(14, (gr.X(1) - gr.X(0)) * 0.72));
        for (let k = Math.max(d.lo, Math.ceil(gr.w.xmin)); k <= gr.w.xmax && !(d.max && k > d.max(q)); k++) {
          const y = d.pd(k, q),
            on = k >= a && k <= b;
          g.fillStyle = on ? col : '#fff';
          g.globalAlpha = on ? 0.55 : 1;
          g.fillRect(gr.X(k) - wide / 2, gr.Y(y), wide, base - gr.Y(y));
          g.globalAlpha = 1;
          g.strokeStyle = col;
          g.lineWidth = 1;
          if (wide > 2) g.strokeRect(gr.X(k) - wide / 2, gr.Y(y), wide, base - gr.Y(y));
        }
      } else {
        const f = (t) => d.pd(t, q),
          A = Math.max(a, gr.w.xmin, d.lo ?? -Infinity),
          B = Math.min(b, gr.w.xmax);
        if (B > A) gr.shade((t) => (Number.isFinite(f(t)) ? f(t) : f(A + (B - A) * 1e-4)), () => 0, A, B, col);
        gr.path(gr.curve(f), col, 2.4);
        if (this.z && d.name === 'Normal')
          [lo, hi, x].forEach((v, i) => {
            if ((this.tail === 1) === i < 2 && v.f > gr.w.xmin && v.f < gr.w.xmax) gr.text(`z=${dec(Number(((v.f - q.m) / q.s).toPrecision(6)))}`, gr.X(v.f), gr.H - 26 - (i === 1 ? 15 : 0), '#111', 'center');
          });
      }
      gr.line(0, base, 384, base, '#222', 1);
      if (d.disc && gr.w.xmin < 0) gr.text('0', gr.X(0), base + 14, '#222', 'center');
    },
    runList() {
      const get = (n) => C.VARS[n] || (() => {
        throw new C.CalcError('Invalid Data');
      })();
      const A = get(this.lists[0]),
        B = this.tail === 1 ? get(this.lists[1]) : null;
      if (B && A.length !== B.length) throw new C.CalcError('Dimension ERROR');
      const rows = A.map((v, i) => [v, ...(B ? [B[i]] : []), C.num(this.prob(v.f, B?.[i].f))]);
      this.table = rows;
      this.g = new Grid({ cols: rows[0].length, rows: rows.length, head: (c) => (B ? ['Lower', 'Upper', 'p'] : ['x', 'p'])[c], get: (r, c) => rows[r][c], width: 150 - (B ? 40 : 0) });
    },
    grid() {
      return this.tab === 2 && this.list ? this.g : null;
    },
    html() {
      if (this.tab === 0) return choices('Select Distribution', DIST.map((d) => [d.name, d.svg]), this.sel);
      if (this.tab === 1) {
        this.f.title = this.d.name;
        return this.f.html();
      }
      if (this.list) return this.g.html(8);
      const box = (k, v) => `<span data-row="${k}" style="display:inline-flex;justify-content:flex-end;min-width:70px;padding:0 2px;${this.at === k ? 'background:#000;color:#fff' : ''}"><span class="mono sm">${this.at === k && this.ed ? this.ed.html() : esc(dec(v))}</span></span>`;
      const P = (s) => `<span class="mono sm">${[...s].map((c) => `<b style="min-width:10px">${esc(c)}</b>`).join('')}</span>`;
      const { x, lo, hi } = this.xs;
      const left = this.tail === 1 ? P('P(') + box('lo', lo.f) + P('≤X≤') + box('hi', hi.f) : P(`P(X${['≤', '', '≥', '='][this.tail]}`) + box('x', x.f);
      const line = this.tail === 1;
      return `<div style="height:48px"><div class="line" style="height:24px">${left}${P(')=')}${line ? '' : box('p', this.p)}</div><div class="line" style="height:24px;gap:18px">${line ? P(' p=') + box('p', this.p) : this.d.params.map((p) => P(`${p.t === 'Numtrial' ? 'n' : p.t}=${dec(this.q[this.sel][p.n].f)}`)).join('')}</div></div>${this.v.html()}`;
    },
    order() {
      return this.tail === 1 ? ['lo', 'hi', 'p'] : ['x', 'p'];
    },
    commit() {
      const v = this.ed.empty ? null : this.ed.value();
      this.ed = null;
      if (!v) return;
      if (this.at !== 'p') return (this.xs[this.at] = v), this.work();
      const d = this.d,
        q = this.par();
      if (this.tail === 3) throw new C.CalcError('Not available for X=');
      if (!(v.f > 0 && v.f < 1)) throw new C.CalcError('Out of Domain');
      if (this.tail === 1) {
        if (d.name !== 'Normal' && d.name !== 'Student-t') throw new C.CalcError('Not available for this tail');
        // the middle area, the same distance either side of the mean
        const a = C.tidyFloat(d.inv((1 - v.f) / 2, q), 1e-12);
        this.xs.lo = C.num(a);
        this.xs.hi = C.num(C.tidyFloat(2 * d.span(q)[0] - a, 1e-12));
        return this.work();
      }
      if (d.disc) {
        // the smallest x whose tail reaches the area, then its true probability is shown
        let k = this.tail === 0 ? d.inv(v.f, q) : null;
        if (k === null) {
          k = d.inv(1 - v.f, q) + 2;
          while (k > d.lo && this.up(k, q) < v.f - 1e-14) k--;
        }
        this.xs.x = C.int(k);
        return this.work();
      }
      this.xs.x = C.num(C.tidyFloat(d.inv(this.tail === 0 ? v.f : 1 - v.f, q), 1e-12));
      this.p = v.f;
    },
    key(k) {
      if (this.tab === 0) return walk(k, this.sel, DIST.length, (v) => (this.sel = v), () => U.tab(1));
      if (this.tab === 1) return this.f.key(k, U);
      if (this.list) return this.g.key(k);
      const o = this.order(),
        i = o.indexOf(this.at);
      if (this.ed) {
        if (k === 'EXE' || k === 'OK') return this.commit(), true;
        if (k === 'Back' || k === 'AC') return (this.ed = null), true;
        this.ed.key(k);
        return true;
      }
      if (k === '←' || k === '→k') return (this.at = o[(i + (k === '→k' ? 1 : -1) + o.length) % o.length]), true;
      if (/^[0-9.−]$/.test(k) || ['frac', '√', 'π'].includes(k)) return (this.ed = new Entry()), this.ed.key(k), true;
      if (k === 'OK' || k === 'EXE') return this.peek(), true;
      if (k === '+' || k === '↑' || k === '↓') return this.v.key(k === '↑' ? '+' : k === '↓' ? '−' : k);
      return false;
    },
    peek() {
      const v = this.at === 'p' ? this.p : this.xs[this.at].f;
      U.ask('Edit/View Value', [{ t: this.at === 'lo' ? 'Lower' : this.at === 'hi' ? 'Upper' : this.at, v: C.num(v) }], (n) => {
        if (n === v) return;
        this.ed = new Entry(C.show(C.recover(n), 'dec'));
        this.commit();
      });
    },
    tools() {
      if (this.tab === 2 && this.list)
        return [{ t: 'Save Probabilities in List', sub: () => U.names('List').slice(0, 26).map((n) => ({ t: n.replace('List', 'List '), run: () => ((C.VARS[n] = this.table.map((r) => r.at(-1))), U.msg(`Saved to ${n}`)) })) }];
      if (this.tab !== 2) return [{ t: 'Input Descriptions', run: () => U.msg({ Binomial: 'Numtrial: number of trials. p: chance of success.', Normal: 'μ: mean. σ: standard deviation, not variance.', Poisson: 'λ: mean.', Geometric: 'p: chance of success.', Hypergeometric: 'n: sample. M: successes in N. N: population.', 'Student-t': 'df: degrees of freedom.', 'χ²': 'df: degrees of freedom.', F: 'n:df and d:df: degrees of freedom.' }[this.d.name], this.d.name) }];
      return [
        { t: 'Edit/View Value', run: () => this.peek() },
        { t: 'Tail', sub: () => TAILS.slice(0, this.d.disc ? 4 : 3).map((t, i) => ({ h: `${bell(i)} ${esc(t)}`, t, on: i === this.tail, run: () => {
          this.tail = i;
          this.at = i === 1 ? 'lo' : 'x';
          this.work();
        } })) },
        { t: 'View Window', run: () => {
          const w = this.v.gr.w;
          U.msg(`x: ${dec(+w.xmin.toPrecision(4))} to ${dec(+w.xmax.toPrecision(4))}`, 'View Window');
        } },
      ];
    },
  });

  // ---------- Statistics ----------
  // a power of ten is drawn raised, and a little smaller so that the row fits
  const figure = (v) => (dec(v).includes('^') ? `<span class="tight">${value(C.num(v), 'dec')}</span>` : mono(dec(v)));
  const L = (n) => C.VARS[n] || [];
  const nums = (n) => {
    if (!L(n).length) throw new C.CalcError('Invalid Data');
    return L(n).map((v) => v.f);
  };
  const freq = (n) => (n === '1' ? null : nums(n));
  const listMenu = (o, k, one) => [...(one ? [{ t: '1', on: o[k] === '1', run: () => (o[k] = '1') }] : []), ...U.names('List').slice(0, 26).map((n) => ({ t: n.replace('List', 'List '), on: o[k] === n, run: () => (o[k] = n) }))];
  const pickList = (t, o, k, one) => ({ t, v: () => mono(o[k].replace('List', 'List ')), menu: () => listMenu(o, k, one) });
  const pick = (t, o, k, opts, names) => ({ t, v: () => mono((names || opts)[opts.indexOf(o[k])]), menu: () => opts.map((v, i) => ({ t: String((names || opts)[i]), on: o[k] === v, run: () => (o[k] = v) })) });
  const field = (t, o, k) => ({ t, num: { get: () => C.recover(o[k]), set: (v) => (o[k] = v.f) } });
  const G1 = ['None', 'Scatter Plot', 'xy Line Graph', 'Box Plot', 'Histogram', 'Broken Line', 'Bar Graph', 'Pie Chart', 'Normal Prob Plot', 'Normal Density Curve'];
  const BLURB = { calc: 'Summary Statistics', graph: 'Draw Statistics Graph', test: 'Hypothesis Test', ci: 'Confidence Interval' };
  const TESTS = { z1: '1-Sample Z', t1: '1-Sample t', z2: '2-Sample Z', p1: '1-Proportion Z', r: 'Lin Regression t (PMCC)', gof: 'χ² Goodness of Fit', chi: 'χ² Two-Way' };
  const CIS = { zi: '1-Sample Z Interval', ti: '1-Sample t Interval' };
  const st = (apps.Statistics = {
    oneway: true, tab: 0, page: null, cx: true, sel: 0, wins: null, subs: {},
    settings: ['angle', 'display', 'q', 'grid', 'axes', 'fraction', 'numbers'],
    o: { calc: '1', x: 'List1', y: 'List2', f: '1', x1: 'List1', f1: '1', reg: 'ax+b', test: 'z1', ci: 'zi', data: 'Variable', side: '≠', m0: 0, s: 1, m: 0, n: 10, s2: 1, m2: 0, n2: 10, p0: 0.5, xx: 0, xl: 'List1', fl: '1', yl: 'List2', obs: 'List1', exp: 'List2', df: 1, mat: 'MatA', c: 0.95 },
    gs: [1, 2, 3].map((i) => ({ type: i === 1 ? 'Scatter Plot' : 'None', x: 'List1', y: 'List2', f: '1', mark: 'square', color: ['Blue', 'Red', 'Green'][i - 1], out: 'Off', box: 'Black', start: null, wid: null })),
    get tabs() {
      return !this.page ? ['List Editor', 'Setup'] : this.page === 'graph' ? ['List Editor', 'Setup', 'Graph', 'Results'] : ['List Editor', 'Setup', 'Results'];
    },
    get g() {
      return (this._g = this._g || new Grid({
        cols: 26, rows: () => Math.max(...[...Array(26)].map((_, i) => L('List' + (i + 1)).length)) + 1, width: 84, sideW: 40, head: (c) => 'List ' + (c + 1), sub: (c) => this.subs[c] || '',
        get: (r, c) => L('List' + (c + 1))[r],
        set: (r, c, v) => {
          const n = 'List' + (c + 1);
          const l = L(n);
          if (C.isList(v)) return (C.VARS[n] = [...v]);
          if (!C.isNum(v)) throw new C.CalcError('Argument ERROR');
          if (r > l.length) r = this._g.r = l.length;
          l[r] = v;
          C.VARS[n] = l;
        },
        drop: (r, c) => L('List' + (c + 1)).splice(r, 1),
      }));
    },
    grid() {
      return this.tab === 0 ? this.g : null;
    },
    typing() {
      return this.tab === 0 ? this.g.e : this.tab === 1 && this.page ? this.f.e : null;
    },
    entry() {
      if (this.tab === 0) return (this.g.e = this.g.e || new Entry());
      const r = this.tab === 1 && this.page && this.f.rows[this.f.sel];
      return r && r.num ? (this.f.e = this.f.e || new Entry()) : null;
    },
    get f() {
      return (this._f = this._f || Object.assign(new Form('', () => this.fields()), { wide: 11 }));
    },
    form() {
      return this.tab === 1 && this.page ? this.f : null;
    },
    fields() {
      const o = this.o,
        go = (label) => ({ button: label, run: () => U.tab(2) });
      if (this.page === 'calc') {
        const two = o.calc !== '1';
        return [
          pick('Calc', o, 'calc', ['1', '2', 'reg'], ['1-Variable', '2-Variable', 'Regression']),
          o.calc === 'reg' && { t: 'Model', v: () => `<span style="font-size:17px">${C.REG[o.reg].name}</span>`, menu: () => Object.entries(C.REG).map(([k, r]) => ({ t: r.name, on: o.reg === k, run: () => (o.reg = k) })) },
          ...(two ? [pickList('2Var XList', o, 'x'), pickList('2Var YList', o, 'y'), pickList('2Var Freq', o, 'f', true)] : [pickList('1Var XList', o, 'x1'), pickList('1Var Freq', o, 'f1', true)]),
          go('Execute'),
        ];
      }
      if (this.page === 'graph') {
        return [
          ...this.gs.flatMap((g, i) => {
            const t = g.type,
              two = ['Scatter Plot', 'xy Line Graph'].includes(t);
            return [
              { t: `Graph${i + 1}`, v: () => mono(t.length > 9 ? t.slice(0, 9) : t), menu: () => G1.map((n) => ({ t: n, on: n === t, run: () => (g.type = n) })) },
              ...(t === 'None' ? [] : [pickList('XList', g, 'x'), two && pickList('YList', g, 'y'), !['Bar Graph', 'Pie Chart', 'Normal Prob Plot'].includes(t) && pickList('Freq', g, 'f', true), (two || t === 'Normal Prob Plot') && pick('MarkType', g, 'mark', ['square', 'cross', 'dot'], ['□', '×', '•']), t === 'Box Plot' && pick('Outliers', g, 'out', ['On', 'Off']), { t: 'Color', v: () => `<span class="sw" style="background:${PEN[g.color]}"></span>`, menu: () => colours(() => g.color, (c) => (g.color = c)) }]),
            ].filter(Boolean);
          }),
          go('Draw Graph'),
        ];
      }
      const side = (n) => ({ t: n, v: () => mono(o.side + { z1: 'μ0', t1: 'μ0', z2: 'μ2', p1: 'p0', r: '0' }[o.test]), menu: () => ['≠', '<', '>'].map((s) => ({ t: s, on: o.side === s, run: () => (o.side = s) })) });
      const data = pick('Data', o, 'data', ['Variable', 'List']);
      const li = o.data === 'List';
      if (this.page === 'test') {
        const k = o.test;
        const head = { t: 'Test', v: () => `<span style="font-size:18px">${TESTS[k]}</span>`, menu: () => Object.entries(TESTS).map(([v, t]) => ({ t, on: v === k, run: () => (o.test = v) })) };
        const by = {
          z1: () => [data, side('μ'), field('μ0', o, 'm0'), field('σ', o, 's'), ...(li ? [pickList('List', o, 'xl'), pickList('Freq', o, 'fl', true)] : [field('x̄', o, 'm'), field('n', o, 'n')])],
          t1: () => [data, side('μ'), field('μ0', o, 'm0'), ...(li ? [pickList('List', o, 'xl'), pickList('Freq', o, 'fl', true)] : [field('x̄', o, 'm'), field('sx', o, 's'), field('n', o, 'n')])],
          z2: () => [side('μ1'), field('σ1', o, 's'), field('σ2', o, 's2'), field('x̄1', o, 'm'), field('n1', o, 'n'), field('x̄2', o, 'm2'), field('n2', o, 'n2')],
          p1: () => [side('p'), field('p0', o, 'p0'), field('x', o, 'xx'), field('n', o, 'n')],
          r: () => [side('β & ρ'), pickList('XList', o, 'xl'), pickList('YList', o, 'yl'), pickList('Freq', o, 'fl', true)],
          gof: () => [pickList('Observed', o, 'obs'), pickList('Expected', o, 'exp'), field('df', o, 'df')],
          chi: () => [{ t: 'Observed', v: () => mono(o.mat.replace('Mat', 'Mat ')), menu: () => U.names('Mat').map((n) => ({ t: n.replace('Mat', 'Mat '), on: o.mat === n, run: () => (o.mat = n) })) }],
        }[k]();
        return [head, ...by, go('Execute')];
      }
      return [
        { t: 'Interval', v: () => `<span style="font-size:18px">${CIS[o.ci]}</span>`, menu: () => Object.entries(CIS).map(([v, t]) => ({ t, on: v === o.ci, run: () => (o.ci = v) })) },
        data, field('C-Level', o, 'c'), (o.ci === 'zi' || !li) && field(o.ci === 'zi' ? 'σ' : 'sx', o, 's'),
        ...(li ? [pickList('List', o, 'xl'), pickList('Freq', o, 'fl', true)] : [field('x̄', o, 'm'), field('n', o, 'n')]), go('Execute'),
      ];
    },
    choose(i) {
      if (this.tab === 1 && !this.page) this.open(i);
      else if (this.tab > 1) this.sel = i;
    },
    open(i) {
      this.page = Object.keys(BLURB)[i];
      this.f.sel = this.f.top = 0;
      this.f.e = null;
    },
    show(i) {
      if (i === 0) this.page = null;
      if (i > 1) {
        this.f.commit();
        try {
          this.page === 'graph' ? (i === 2 ? this.draw() : this.summary()) : this.results();
        } catch (err) {
          this.tab = this.page === 'graph' && i === 3 ? 2 : 1;
          throw err;
        }
      }
    },
    one(x, f) {
      const r = C.oneVar(nums(x), freq(f));
      return [['x̄', r.mean], ['Σx', r.sum], ['Σx²', r.sq], ['σx', r.sigma], ['sx', r.s], ['n', r.n], ['minX', r.min], ['Q1', r.q1], ['Med', r.med], ['Q3', r.q3], ['maxX', r.max], ...r.modes.slice(0, 5).map((m, i) => [i ? `Mod${i + 1}` : 'Mod', m]), ['Mod:n', r.modes.length], ['Mod:F', r.modeF]];
    },
    two(x, y, f) {
      const r = C.twoVar(nums(x), nums(y), freq(f)),
        X = r.x,
        Y = r.y;
      return [['x̄', X.mean], ['Σx', X.sum], ['Σx²', X.sq], ['σx', X.sigma], ['sx', X.s], ['n', X.n], ['ȳ', Y.mean], ['Σy', Y.sum], ['Σy²', Y.sq], ['σy', Y.sigma], ['sy', Y.s], ['Σxy', r.xy], ['minX', X.min], ['maxX', X.max], ['minY', Y.min], ['maxY', Y.max]];
    },
    results() {
      const o = this.o;
      this.sel = 0;
      this.reg = null;
      if (this.page === 'calc') {
        if (o.calc === '1') [this.title, this.out] = ['1-Variable', this.one(o.x1, o.f1)];
        else if (o.calc === '2') [this.title, this.out] = ['2-Variable', this.two(o.x, o.y, o.f)];
        else {
          this.reg = C.regression(o.reg, nums(o.x), nums(o.y), freq(o.f));
          [this.title, this.out] = [this.reg.name, this.reg.vals];
          this.formula = this.reg.form;
        }
        return;
      }
      let v = { m0: o.m0, s: o.s, m: o.m, n: o.n, side: o.side, s1: o.s, s2: o.s2, m1: o.m, n1: o.n, m2: o.m2, n2: o.n2, p0: o.p0, x: o.xx, c: o.c, df: o.df };
      const k = this.page === 'test' ? o.test : o.ci;
      const bad = () => {
        throw new C.CalcError('Out of Domain');
      };
      if (o.data === 'List' && ['z1', 't1', 'zi', 'ti'].includes(k)) {
        const r = C.oneVar(nums(o.xl), freq(o.fl));
        v = { ...v, m: r.mean, n: r.n, s: k[0] === 't' ? r.s : o.s };
      }
      if (['z1', 't1', 'zi', 'ti'].includes(k) && !(v.s > 0 && v.n > (k[0] === 't' ? 1 : 0))) bad();
      if (k === 'z2' && !(v.s1 > 0 && v.s2 > 0 && v.n1 > 0 && v.n2 > 0)) bad();
      if (k === 'p1' && !(v.p0 > 0 && v.p0 < 1 && v.n > 0 && v.x >= 0 && v.x <= v.n)) bad();
      if (k.length === 2 && k[1] === 'i' && !(v.c > 0 && v.c < 1)) bad();
      if (k === 'r') v = { ...v, xs: nums(o.xl), ys: nums(o.yl), fs: freq(o.fl) };
      if (k === 'gof') v = { obs: nums(o.obs), exp: nums(o.exp), df: o.df };
      if (k === 'chi') {
        if (!C.VARS[o.mat]) throw new C.CalcError('Invalid Data');
        v = { obs: C.VARS[o.mat].map((r) => r.map((c) => c.f)) };
      }
      this.out = C.T[k](v);
      if (this.out.exp) C.VARS.MatB = C.mat(this.out.exp.map((r) => r.map((x) => C.recover(x))));
      this.formula = { z1: `μ${o.side}${dec(o.m0)}`, t1: `μ${o.side}${dec(o.m0)}`, z2: `μ1${o.side}μ2`, p1: `p${o.side}${dec(o.p0)}`, r: `β${o.side}0 & ρ${o.side}0`, chi: 'Expected → Mat B' }[k];
      this.title = TESTS[k] || CIS[k];
    },
    summary() {
      const g = this.gs.find((q) => q.type !== 'None');
      this.sel = 0;
      this.formula = null;
      if (this.reg) [this.title, this.out, this.formula] = [this.reg.name, this.reg.vals, this.reg.form];
      else if (['Scatter Plot', 'xy Line Graph'].includes(g.type)) [this.title, this.out] = ['2-Variable', this.two(g.x, g.y, g.f)];
      else [this.title, this.out] = ['1-Variable', this.one(g.x, ['Bar Graph', 'Pie Chart', 'Normal Prob Plot'].includes(g.type) ? '1' : g.f)];
    },
    // ---------- drawing ----------
    get v() {
      return (this._v = this._v || new U.View({}, () => (this.regs || []).map((r) => ({ f: r.f, color: PEN[r.color], label: r.form })), (gr, when) => {
        if (this.pie || this.bar) return when === 'over' && this.plain(gr);
        if (when === 'over') this.active.forEach((g, i) => this.one1(gr, g, i));
      }));
    },
    view() {
      return this.v;
    },
    draw() {
      this.active = this.gs.filter((g) => g.type !== 'None');
      const act = this.active;
      if (!act.length) throw new C.CalcError('No graph chosen');
      const two = (g) => ['Scatter Plot', 'xy Line Graph'].includes(g.type);
      if (act.some(two) && !act.every(two)) throw new C.CalcError('Condition ERROR');
      this.pie = act.some((g) => g.type === 'Pie Chart');
      this.bar = act.some((g) => g.type === 'Bar Graph');
      if ((this.pie || this.bar) && act.length > 1) throw new C.CalcError('Condition ERROR');
      this.regs = [];
      this.reg = null;
      this.v.mode = null;
      const gr = this.v.gr;
      gr.sketch = [];
      const xs = act.flatMap((g) => nums(g.x));
      act.forEach((g) => two(g) && nums(g.x).length !== nums(g.y).length && (() => {
        throw new C.CalcError('Dimension ERROR');
      })());
      act.forEach((g) => (g.f !== '1' ? nums(g.f).length !== nums(g.x).length : false) && (() => {
        throw new C.CalcError('Dimension ERROR');
      })());
      const pad = (l, k = 0.1) => {
        const [a, b] = [Math.min(...l), Math.max(...l)],
          p = (b - a) * k || 1;
        return [a - p, b + p, niceStep(b - a + 2 * p)];
      };
      const [xmin, xmax, xsz] = pad(xs);
      Object.assign(gr.w, { xmin, xmax, xs: xsz });
      gr.noY = !act.some(two) && !act.some((g) => ['Histogram', 'Broken Line', 'Normal Density Curve', 'Normal Prob Plot'].includes(g.type));
      if (act.every(two)) {
        const [a, b, s] = pad(act.flatMap((g) => nums(g.y)));
        Object.assign(gr.w, { ymin: a, ymax: b, ys: niceStep(b - a, 6) });
      } else Object.assign(gr.w, { ymin: -2.4, ymax: 6.2 - 0, ys: 2 });
      const hist = act.find((g) => ['Histogram', 'Broken Line'].includes(g.type));
      if (hist && !this.pie && !this.bar) {
        const r = C.oneVar(nums(hist.x), freq(hist.f));
        const w = niceStep(r.max - r.min || 1, Math.max(4, Math.min(10, Math.ceil(Math.sqrt(r.n)))));
        this.bins = { start: Math.floor(r.min / w) * w, w };
        this.fitBins();
      }
      if (act.some((g) => g.type === 'Normal Density Curve')) {
        const top = Math.max(...act.filter((g) => g.type === 'Normal Density Curve').map((g) => 0.4 / C.oneVar(nums(g.x), freq(g.f)).s));
        Object.assign(gr.w, { ymin: -top * 0.2, ymax: top * 1.15, ys: niceStep(top * 1.3, 5) });
      }
      if (act.some((g) => g.type === 'Normal Prob Plot')) Object.assign(gr.w, { ymin: -3, ymax: 3, ys: 1 });
      this.v.first = { ...gr.w };
    },
    classes(g) {
      const { start, w } = this.bins,
        fs = freq(g.f),
        out = new Map();
      nums(g.x).forEach((x, i) => {
        const k = Math.floor((x - start) / w + 1e-9);
        out.set(k, (out.get(k) || 0) + (fs ? fs[i] : 1));
      });
      return out;
    },
    fitBins() {
      const gr = this.v.gr,
        { start, w } = this.bins;
      const tops = this.active.filter((g) => ['Histogram', 'Broken Line'].includes(g.type)).map((g) => this.classes(g));
      const last = Math.max(...tops.flatMap((t) => [...t.keys()])),
        H = Math.max(...tops.flatMap((t) => [...t.values()]));
      Object.assign(gr.w, { xmin: start - w * 0.6, xmax: start + (last + 1.6) * w, xs: niceStep((last + 2) * w), ymin: -H * 0.16, ymax: H * 1.1, ys: Math.max(1, niceStep(H, 5)) });
    },
    one1(gr, g, row) {
      const xs = nums(g.x),
        col = PEN[g.color],
        c = gr.g;
      const fs = ['Bar Graph', 'Pie Chart', 'Normal Prob Plot'].includes(g.type) ? null : freq(g.f);
      if (g.type === 'Scatter Plot') return nums(g.y).forEach((y, i) => (!fs || fs[i]) && gr.dot(xs[i], y, col, g.mark));
      if (g.type === 'xy Line Graph') {
        const ys = nums(g.y);
        gr.path(xs.map((x, i) => [gr.X(x), gr.Y(ys[i])]), col, 1.6);
        return ys.forEach((y, i) => gr.dot(xs[i], y, col, g.mark));
      }
      if (g.type === 'Box Plot') {
        const r = C.oneVar(xs, fs),
          y = gr.Y(0) - 26 - 40 * row,
          iqr = r.q3 - r.q1;
        const kept = g.out === 'On' ? xs.filter((x, i) => (!fs || fs[i]) && x >= r.q1 - 1.5 * iqr && x <= r.q3 + 1.5 * iqr) : [r.min, r.max];
        const [a, b] = [Math.min(...kept), Math.max(...kept)];
        gr.line(gr.X(a), y, gr.X(r.q1), y, '#111', 1.3);
        gr.line(gr.X(r.q3), y, gr.X(b), y, '#111', 1.3);
        for (const e of [a, b]) gr.line(gr.X(e), y - 9, gr.X(e), y + 9, '#111', 1.3);
        c.globalAlpha = 0.45;
        c.fillStyle = col;
        c.fillRect(gr.X(r.q1), y - 15, gr.X(r.q3) - gr.X(r.q1), 30);
        c.globalAlpha = 1;
        c.strokeStyle = '#222';
        c.lineWidth = 1.3;
        c.strokeRect(gr.X(r.q1), y - 15, gr.X(r.q3) - gr.X(r.q1), 30);
        gr.line(gr.X(r.med), y - 15, gr.X(r.med), y + 15, '#111', 1.6);
        if (g.out === 'On') xs.forEach((x, i) => {
          if ((fs && !fs[i]) || (x >= r.q1 - 1.5 * iqr && x <= r.q3 + 1.5 * iqr)) return;
          c.strokeStyle = PEN.Red;
          c.lineWidth = 1.7;
          c.strokeRect(gr.X(x) - 3.5, y - 3.5, 7, 7);
        });
        return;
      }
      if (g.type === 'Histogram' || g.type === 'Broken Line') {
        const { start, w } = this.bins,
          m = this.classes(g);
        if (g.type === 'Broken Line') {
          const last = Math.max(...m.keys());
          return gr.path(Array.from({ length: last + 3 }, (_, k) => [gr.X(start + (k - 0.5) * w), gr.Y(m.get(k - 1) || 0)]), col, 2);
        }
        for (const [k, n] of m) {
          const [x, y] = [gr.X(start + k * w), gr.Y(n)];
          c.globalAlpha = 0.45;
          c.fillStyle = col;
          c.fillRect(x, y, gr.X(start + (k + 1) * w) - x, gr.Y(0) - y);
          c.globalAlpha = 1;
          c.strokeStyle = '#222';
          c.lineWidth = 1;
          c.strokeRect(x, y, gr.X(start + (k + 1) * w) - x, gr.Y(0) - y);
        }
        return;
      }
      if (g.type === 'Normal Density Curve') {
        const r = C.oneVar(xs, fs);
        return gr.path(gr.curve((x) => D.normPD(x, r.s, r.mean)), col, 2);
      }
      if (g.type === 'Normal Prob Plot') {
        const s = [...xs].sort((a, b) => a - b);
        s.forEach((x, i) => gr.dot(x, D.invNorm((i + 0.5) / s.length), col, g.mark));
      }
    },
    plain(gr) {
      const g = this.active[0],
        xs = nums(g.x),
        c = gr.g;
      if (xs.some((x) => x < 0) && this.pie) throw new C.CalcError('Out of Domain');
      c.fillStyle = '#fbfcfa';
      c.fillRect(0, 0, 384, gr.H);
      const cols = ['Blue', 'Red', 'Green', 'Magenta', 'Cyan', 'Yellow'].map((n) => PEN[n]);
      const sum = xs.reduce((a, b) => a + b, 0);
      if (this.pie) {
        let a = -Math.PI / 2;
        xs.slice(0, 20).forEach((x, i) => {
          const b = a + (2 * Math.PI * x) / sum;
          c.beginPath();
          c.moveTo(110, gr.H / 2);
          c.arc(110, gr.H / 2, 70, a, b);
          c.closePath();
          c.globalAlpha = 0.6;
          c.fillStyle = cols[i % 6];
          c.fill();
          c.globalAlpha = 1;
          c.strokeStyle = '#222';
          c.lineWidth = 1;
          c.stroke();
          if (i < 9) gr.text(`${i + 1}: ${dec(Number(((100 * x) / sum).toPrecision(4)))}%`, 225, 22 + i * 17, cols[i % 6]);
          a = b;
        });
      } else {
        const hi = Math.max(0, ...xs), lo = Math.min(0, ...xs), k = (gr.H - 34) / (hi - lo || 1), w = 350 / xs.length;
        xs.forEach((x, i) => {
          const y0 = 14 + hi * k;
          c.globalAlpha = 0.55;
          c.fillStyle = PEN[g.color];
          c.fillRect(22 + i * w + w * 0.12, y0 - Math.max(0, x) * k, w * 0.76, Math.abs(x) * k);
          c.globalAlpha = 1;
          if (xs.length < 16) gr.text(String(i + 1), 22 + (i + 0.5) * w, gr.H - 4, '#222', 'center');
          if (xs.length < 9) gr.text(dec(x), 22 + (i + 0.5) * w, y0 - Math.max(0, x) * k - 2, '#222', 'center');
        });
        gr.line(16, 14 + hi * k, 378, 14 + hi * k, '#222', 1);
      }
    },
    html() {
      if (this.tab === 0) return this.g.html(7);
      if (this.tab === 1) {
        if (!this.page) return choices('', Object.values(BLURB).map((t) => [t]), this.pickN || 0, 4).replaceAll('class="ch', 'style="height:42px;" class="ch').replaceAll('slim', '');
        return this.f.html();
      }
      if (this.page === 'graph' && this.tab === 2) return this.v.html();
      const rows = this.out,
        n = this.formula ? 5 : 6;
      const top = Math.max(0, Math.min(this.sel - n + 1, rows.length - n));
      return `<div class="ttl"><span style="font-size:19px;line-height:24px">${esc(this.title)}</span></div>${this.formula ? `<div class="rr" style="font-size:19px">${esc(this.formula)}</div>` : ''}${rows.slice(top, top + n).map(([l, v], j) => `<div class="rr ${top + j === this.sel ? 'sel' : ''}" data-row="${top + j}">${mono(l)}<b class="col">=</b>${figure(typeof v === 'number' ? C.tidyFloat(v, 1e-13) : v.f)}</div>`).join('')}${rows.length > n ? `<div class="bar" style="top:${24 + (120 * top) / rows.length}px;height:${(120 * n) / rows.length}px"></div>` : ''}`;
    },
    go(i) {
      if (i === 2 && !this.page) return;
      if (this.tab === 1 && i === 0 && this.page) return (this.page = null);
      if (this.tab === 1 && !this.page && i > 1) return;
      U.tab(i);
    },
    key(k) {
      if (this.tab === 0) return this.g.key(k);
      if (this.tab === 1) {
        if (!this.page) {
          if (k === 'Next') return this.open(this.pickN || 0), true;
          return walk(k, this.pickN || 0, 4, (v) => (this.pickN = v), () => this.open(this.pickN));
        }
        if (this.f.key(k, U)) return true;
        if (k === 'Back') return (this.page = null), true;
        return false;
      }
      if (this.page === 'graph' && this.tab === 2) {
        if (this.pie || this.bar) return false;
        return this.v.key(k);
      }
      const n = this.out.length;
      if (k === '↑' || k === '↓') return (this.sel = (this.sel + (k === '↑' ? -1 : 1) + n) % n), true;
      if (k === 'PageUp' || k === 'PageDown') return (this.sel = Math.max(0, Math.min(n - 1, this.sel + (k === 'PageUp' ? -5 : 5)))), true;
      return false;
    },
    tools() {
      const g = this.g,
        n = 'List' + (g.c + 1);
      if (this.tab === 0)
        return [
          { t: 'Sort', sub: () => [1, -1].map((s) => ({ t: s > 0 ? 'Ascending' : 'Descending', run: () => U.menu('Sort with it', [{ t: 'Only this list', run: () => (C.VARS[n] = [...L(n)].sort((a, b) => s * (a.f - b.f))) }, ...U.names('List').slice(0, 26).filter((m) => m !== n && L(m).length && L(m).length === L(n).length).map((m) => ({ t: m.replace('List', 'List '), run: () => {
            const o = L(n).map((_, i) => i).sort((a, b) => s * (L(n)[a].f - L(n)[b].f));
            [C.VARS[n], C.VARS[m]] = [o.map((i) => L(n)[i]), o.map((i) => L(m)[i])];
          } }))]) })) },
          { t: 'Insert', run: () => L(n).length > g.r && L(n).splice(g.r, 0, C.int(0)) },
          { t: 'Delete', sub: () => [{ t: 'Delete Cell', run: () => L(n).splice(g.r, 1) }, { t: 'Delete List', run: () => ((C.VARS[n] = []), (g.r = 0)) }, { t: 'Delete All', run: () => (U.names('List').forEach((m) => delete C.VARS[m]), (g.r = 0)) }] },
          { t: 'Jump to Top', run: () => (g.r = 0) },
          { t: 'Jump to Bottom', run: () => (g.r = L(n).length) },
        ];
      if (this.page === 'graph' && this.tab === 2 && !this.pie && !this.bar) {
        const s = this.active.find((q) => ['Scatter Plot', 'xy Line Graph'].includes(q.type));
        return [
          s && { t: 'Regression Graph', sub: () => Object.entries(C.REG).map(([k, r]) => ({ t: r.name, run: () => {
            this.reg = { ...C.regression(k, nums(s.x), nums(s.y), freq(s.f)), color: ['Red', 'Green', 'Magenta'][this.regs.length % 3] };
            this.regs.push(this.reg);
          } })) },
          this.regs.length > 0 && { t: 'Clear Regression', run: () => ((this.regs = []), (this.reg = null)) },
          this.bins && this.active.some((q) => ['Histogram', 'Broken Line'].includes(q.type)) && { t: 'Start and Width', run: () => U.ask('Classes', [{ t: 'Start', v: this.bins.start }, { t: 'Width', v: this.bins.w }], (a, w) => {
            if (!(w > 0)) throw new C.CalcError('Range ERROR');
            this.bins = { start: a, w };
            this.fitBins();
          }) },
          ...this.v.tools(),
        ];
      }
      if (this.tab > 1 && this.reg)
        return [
          { t: 'Predict y', run: () => U.ask('Predict y', [{ t: 'x' }], (x) => U.msg(`y = ${dec(C.tidyFloat(this.reg.f(x), 1e-13))}`, `x = ${dec(x)}`)) },
          { t: 'Save Residuals', sub: () => U.names('List').slice(0, 26).map((m) => ({ t: m.replace('List', 'List '), run: () => {
            const [x, y] = this.page === 'graph' ? [this.active[0].x, this.active[0].y] : [this.o.x, this.o.y];
            const ys = nums(y);
            C.VARS[m] = nums(x).map((v, i) => C.num(C.tidyFloat(ys[i] - this.reg.f(v))));
          } })) },
        ];
      return [];
    },
  });
})();

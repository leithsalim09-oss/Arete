// Distribution and Statistics
(function () {
  const C = window.CG,
    U = window.CGU,
    apps = window.CGA,
    { Entry, Form, Grid, mono, value, esc, PEN, niceStep, dec } = window.CGS,
    CGS = window.CGS;
  // a value cut to six places, as the boxes on the results page show it
  const fit = (v, n = 6) => (dec(v).length <= n && !dec(v).includes('^') ? dec(v) : CGS.short(C.num(v), n));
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
      }), { wide: 9, quiet: true, fix: 0 }));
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
      // four standard deviations each side for bars, a little more for a curve, as the real one draws them
      const reach = (d.disc ? 4 : 4.43) * s;
      let a = m - reach,
        b = m + reach;
      if (d.disc && reach < 3) [a, b] = [m - 3, m + 3];
      if (['χ²', 'F'].includes(d.name)) [a, b] = [0, d.name === 'F' ? 5 : m + 4.5 * s];
      if (!d.disc && d.lo !== undefined) a = d.lo - (b - d.lo) * 0.08;
      const g = this.v.gr;
      g.bare = true;
      const at = d.disc ? Array.from({ length: 400 }, (_, i) => Math.round(m) - 200 + i) : Array.from({ length: 400 }, (_, i) => a + ((b - a) * (i + 1)) / 400);
      const most = Math.max(...at.map((x) => (d.disc && (x < d.lo || (d.max && x > d.max(q))) ? 0 : d.pd(x, q))).filter(Number.isFinite));
      const H = d.disc ? most * 1.096 : Math.min(most, d.name === 'χ²' && q.v < 3 ? 0.6 : d.name === 'F' ? 1.2 : Infinity);
      Object.assign(g.w, { xmin: a, xmax: b, xs: Math.max(d.disc ? 1 : 0, niceStep(b - a, d.disc ? 14 : 9)), ymin: -H * 0.21, ymax: H, ys: niceStep(H, 3.2) });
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
        const wide = Math.max(1, Math.min(3, Math.floor((gr.X(1) - gr.X(0)) * 0.6)));
        for (let k = Math.max(d.lo, Math.ceil(gr.w.xmin)); k <= gr.w.xmax && !(d.max && k > d.max(q)); k++) {
          const top = Math.round(gr.Y(d.pd(k, q))),
            on = k >= a && k <= b;
          g.fillStyle = on ? col : gr.dither('#000');
          if (Math.floor(base) > top) g.fillRect(Math.floor(gr.X(k)) - (wide >> 1), top, wide, Math.floor(base) - top);
        }
      } else {
        const f = (t) => d.pd(t, q),
          A = Math.max(a, gr.w.xmin, d.lo ?? -Infinity),
          B = Math.min(b, gr.w.xmax);
        if (B > A) gr.shade((t) => (Number.isFinite(f(t)) ? f(t) : f(A + (B - A) * 1e-4)), () => 0, A, B, col);
        gr.path(gr.curve(f), col, 3);
        if (this.z && d.name === 'Normal')
          [lo, hi, x].forEach((v, i) => {
            if ((this.tail === 1) === i < 2 && v.f > gr.w.xmin && v.f < gr.w.xmax) gr.text(`z=${dec(Number(((v.f - q.m) / q.s).toPrecision(6)))}`, gr.X(v.f), gr.H - 26 - (i === 1 ? 15 : 0), '#111', 'center');
          });
      }
      gr.line(3, base, 381, base, '#000', 1);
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
      const N = (v) => [...v].map((c) => `<b style="min-width:12px">${esc(c)}</b>`).join(''),
        P = (t) => `<span class="mono sm tx">${[...t].map((c) => `<b>${esc(c)}</b>`).join('')}</span>`;
      const box = (k, v, w = 72) => `<span class="pbox ${this.at === k ? 'on' : ''}" data-row="${k}" style="width:${w}px"><span class="mono sm">${this.at === k && this.ed ? this.ed.html() : N(fit(v, w === 72 ? 6 : w === 156 ? 13 : 11))}</span></span>`;
      const params = () => this.d.params.map((p) => `<span class="pval">${P(`${p.t}=`)}<span class="mono sm" style="width:76px">${N(fit(this.q[this.sel][p.n].f))}</span></span>`).join('');
      if (this.list) {
        // the row picked out in the table is written out in full above it
        const g = this.g, row = this.table[g.r], v = row.map((q) => q.f), n = row.length;
        g.top = Math.max(0, Math.min(this.table.length - 4, g.r < g.top ? g.r : g.r > g.top + 3 ? g.r - 3 : g.top));
        const flat = (t, w = 72) => `<span class="pbox" style="width:${w}px"><span class="mono sm">${N(fit(t, w === 72 ? 6 : 11))}</span></span>`;
        const top = n === 3 ? P('P(') + flat(v[0]) + P('≤X≤') + flat(v[1]) : P(`P(X${['≤', '', '≥', '='][this.tail]}`) + flat(v[0]);
        const rows = this.table.slice(g.top, g.top + 4);
        const wide = 72 * n + 12 * (n - 1);
        return `<div class="prow">${top}${P(')=')}${flat(v[n - 1], n === 3 ? 134 : 156)}</div><div class="prow">${params()}</div>${rows.map((r2, j) => `<div class="plist" style="top:${51 + 24 * j}px"><i>${g.top + j + 1}</i>${r2.map((q, c) => `<span class="pbox ${g.top + j === g.r && c === g.c ? 'on' : ''}" data-cell="${g.top + j},${c}"><span class="mono sm">${N(fit(q.f))}</span></span>`).join('')}</div>`).join('')}<div class="brk ${g.top + 4 >= this.table.length ? 'end' : ''} ink" style="top:54px;left:36px;width:${wide + 24}px;height:${rows.length * 24 - 8}px"></div><div class="foot">${mono(dec(v[g.c]))}</div>`;
      }
      const { x, lo, hi } = this.xs;
      const left = this.tail === 1 ? P('P(') + box('lo', lo.f) + P('≤X≤') + box('hi', hi.f) : P(`P(X${['≤', '', '≥', '='][this.tail]}`) + box('x', x.f);
      return `<div style="height:48px"><div class="prow">${left}${P(')=')}${box('p', this.p, this.tail === 1 ? 134 : 156)}</div><div class="prow">${params()}</div></div>${this.v.html()}`;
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
      if (/^[0-9.−]$/.test(k) || ['frac', '√', 'π'].includes(k)) return (this.hidden = true), (this.ed = new Entry()), this.ed.key(k), true;
      if (k === 'OK' || k === 'EXE') return (this.hidden = true), this.peek(), true;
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
  const pickList = (t, o, k, one) => ({ t, v: () => mono(o[k]), menu: () => listMenu(o, k, one) });
  const pick = (t, o, k, opts, names) => ({ t, v: () => mono((names || opts)[opts.indexOf(o[k])]), menu: () => opts.map((v, i) => ({ t: String((names || opts)[i]), on: o[k] === v, run: () => (o[k] = v) })) });
  const field = (t, o, k) => ({ t, num: { get: () => C.num(o[k]), set: (v) => (o[k] = v.f) } });
  const G1 = ['None', 'Scatter Plot', 'xy Line Graph', 'Box Plot', 'Histogram', 'Broken Line', 'Bar Graph', 'Pie Chart', 'Normal Prob Plot', 'Normal Density Curve'];
  const BLURB = { calc: 'Calculate Summary Statistics', graph: 'Draw Statistics Graph', test: 'Hypothesis Test', ci: 'Confidence Interval' };
  const HEAD = { calc: 'Calculate Statistics', graph: 'Draw Statistic Graph', test: 'Hypothesis Test', ci: 'Confidence Interval' };
  const TESTS = { z1: '1-Sample Z Test', t1: '1-Sample t Test', z2: '2-Sample Z Test', p1: '1-Proportion Z Test', r: 'Linear Reg t Test', gof: 'χ² GOF Test', chi: 'χ² Two-Way Test' };
  const CIS = { zi: '1-Sample Z Interval', ti: '1-Sample t Interval' };
  const TWO = ['Scatter Plot', 'xy Line Graph'];
  const MARK = { square: '<svg class="mk" viewBox="0 0 16 16"><path d="M1 1h14v14H1z" fill="none" stroke="currentColor" stroke-width="2"/></svg>', cross: '<svg class="mk" viewBox="0 0 16 16"><path d="M2 2l12 12M14 2L2 14" stroke="currentColor" stroke-width="2.4"/></svg>', dot: '<svg class="mk" viewBox="0 0 16 16"><path d="M5 5h6v6H5z" fill="currentColor"/></svg>' };
  const curly = (s) => mono(s).replace(/<b class="">([xy])<\/b>/g, '<b class="x">$1</b>');
  const DOT = { square: 'square', cross: 'big', dot: 'full' }; // how each mark is drawn on the graph
  const NICK = { None: 'None', 'Scatter Plot': 'Scatter', 'xy Line Graph': 'xyLine', 'Box Plot': 'Box', Histogram: 'Hist', 'Broken Line': 'Broken', 'Bar Graph': 'Bar', 'Pie Chart': 'Pie', 'Normal Prob Plot': 'NPPlot', 'Normal Density Curve': 'N-Dis' };
  const REGS = { 'ax+b': 'LinearReg(ax+b)', 'a+bx': 'LinearReg(a+bx)' };
  const st = (apps.Statistics = {
    oneway: true, tab: 0, cx: true, sel: 0, wins: null, subs: {}, gi: null,
    // which kind of work the Setup tab is showing
    get page() {
      return this.kind || 'calc';
    },
    set page(v) {
      if (v) this.kind = v;
    },
    settings: ['angle', 'display', 'q', 'grid', 'axes', 'fraction', 'numbers'],
    o: { calc: '1', x: 'List1', y: 'List2', f: '1', x1: 'List1', f1: '1', reg: 'ax+b', test: 'z1', ci: 'zi', data: 'Variable', side: '≠', m0: 0, s: 1, m: 0, n: 10, s2: 1, m2: 0, n2: 10, p0: 0.5, xx: 0, xl: 'List1', fl: '1', yl: 'List2', obs: 'List1', exp: 'List2', df: 1, mat: 'MatA', c: 0.95 },
    gs: [1, 2, 3].map((i) => ({ type: i === 1 ? 'Scatter Plot' : 'None', x: 'List1', y: 'List2', f: '1', mark: 'square', color: ['Blue', 'Red', 'Green'][i - 1], out: 'Off', box: 'Black', start: null, wid: null })),
    get tabs() {
      return ['List Editor', 'Setup', ...(this.page !== 'graph' ? ['Results', ...(this.page === 'test' && this.o.test !== 'r' ? ['Graph'] : [])] : this.pie ? ['Graph'] : ['Graph', 'Results', ...(this.reg ? ['Regression Graph'] : [])])];
    },
    get plot() {
      return this.page === 'graph' ? this.tab === 2 || this.tab === 4 : this.page === 'test' && this.tab === 3;
    },
    get g() {
      return (this._g = this._g || new Grid({
        cols: 26, rows: () => Math.max(...[...Array(26)].map((_, i) => L('List' + (i + 1)).length)) + 1, width: 84, sideW: 37, cls: 'lists', mode: 'dec', head: (c) => 'List ' + (c + 1), sub: (c) => this.subs[c] || '',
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
      return this.tab === 0 ? this.g.e : this.tab === 1 ? this.f.e : null;
    },
    entry() {
      if (this.tab === 0) return (this.g.e = this.g.e || new Entry());
      const r = this.tab === 1 && this.f.rows[this.f.sel];
      return r && r.num ? (this.f.e = this.f.e || new Entry()) : null;
    },
    get f() {
      return (this._f = this._f || Object.assign(new Form('', () => this.fields()), { quiet: true }));
    },
    form() {
      return this.tab === 1 ? this.f : null;
    },
    kinds() {
      return Object.entries(BLURB).map(([k, t]) => ({ t, on: k === this.page, run: () => this.open(k) }));
    },
    fields() {
      const rows = this.rowsFor();
      this.f.wide = this.page === 'calc' || this.page === 'graph' ? 12 : 9;
      this.f.fix = this.page === 'graph' ? 0 : 2;
      return rows;
    },
    rowsFor() {
      const o = this.o,
        go = { button: 'Execute', run: () => U.tab(2) },
        top = { t: HEAD[this.page], head: true, ask: 'Select Type:', menu: () => this.kinds() };
      if (this.page === 'calc') {
        const two = o.calc !== '1',
          is = (k) => ({ on: o.calc === k, run: () => (o.calc = k) });
        return [
          top,
          { t: two ? (o.calc === '2' ? '2-Variable' : this.regName(o.reg)) : '1-Variable', ask: 'Select Type:', menu: () => [{ t: '1-Variable', ...is('1') }, { t: '2-Variable', ...is('2') }, ...Object.entries(C.REG).map(([k, r]) => ({ t: r.name, on: o.calc === 'reg' && o.reg === k, run: () => Object.assign(o, { calc: 'reg', reg: k }) }))] },
          ...(two ? [pickList(' 2Var XList', o, 'x'), pickList(' 2Var YList', o, 'y'), pickList(' 2Var Freq', o, 'f', true)] : [pickList(' 1Var XList', o, 'x1'), pickList(' 1Var Freq', o, 'f1', true)]),
          go,
        ];
      }
      if (this.page === 'graph') {
        if (this.gi === null) return [top, ...this.gs.map((g, i) => ({ t: `Graph${i + 1}`, wide: 11, open: true, v: () => mono(NICK[g.type]), run: () => ((this.gi = i), (this.f.sel = 0)) })), go];
        const g = this.gs[this.gi],
          t = g.type,
          two = TWO.includes(t),
          plain = ['Bar Graph', 'Pie Chart', 'Normal Prob Plot'].includes(t);
        return [
          { t: `Graph${this.gi + 1}`, head: true, wide: 11, v: () => mono(NICK[t]), menu: () => G1.map((n) => ({ t: n, on: n === t, run: () => (g.type = n) })) },
          ...(t === 'None' ? [] : [
            pickList(t === 'Pie Chart' ? 'Data' : t === 'Bar Graph' ? 'Data1' : 'XList', g, 'x'),
            two && pickList('YList', g, 'y'),
            !plain && pickList('Frequency', g, 'f', true),
            (two || t === 'Normal Prob Plot') && { t: 'Mark Type', v: () => MARK[g.mark], menu: () => Object.keys(MARK).map((m) => ({ h: MARK[m], t: m, on: m === g.mark, run: () => (g.mark = m) })) },
            t === 'Box Plot' && pick('Outliers', g, 'out', ['On', 'Off']),
            t !== 'Box Plot' && { t: 'Color', v: () => `<span class="sw" style="background:${PEN[g.color]}"></span>`, menu: () => colours(() => g.color, (c) => (g.color = c)) },
          ]),
          go,
        ].filter(Boolean);
      }
      const side = (n) => ({ t: n, v: () => mono(o.side + { z1: 'μ0', t1: 'μ0', z2: 'μ2', p1: 'p0', r: '0' }[o.test]), menu: () => ['≠', '<', '>'].map((s) => ({ t: s, on: o.side === s, run: () => (o.side = s) })) });
      const data = pick('Data', o, 'data', ['Variable', 'List']);
      const li = o.data === 'List';
      if (this.page === 'test') {
        const k = o.test;
        const some = (...ks) => () => ks.map((v) => ({ t: TESTS[v], on: v === k, run: () => (o.test = v) }));
        const head = { t: TESTS[k], ask: 'Select Type:', menu: () => [{ t: 'Z Test', sub: some('z1', 'z2', 'p1') }, { t: 't Test', sub: some('t1', 'r') }, { t: 'χ² Test', sub: some('gof', 'chi') }] };
        const by = {
          z1: () => [data, side('μ'), field('μ0', o, 'm0'), field('σ', o, 's'), ...(li ? [pickList('List', o, 'xl'), pickList('Freq', o, 'fl', true)] : [field('x̄', o, 'm'), field('n', o, 'n')])],
          t1: () => [data, side('μ'), field('μ0', o, 'm0'), ...(li ? [pickList('List', o, 'xl'), pickList('Freq', o, 'fl', true)] : [field('x̄', o, 'm'), field('sx', o, 's'), field('n', o, 'n')])],
          z2: () => [side('μ1'), field('σ1', o, 's'), field('σ2', o, 's2'), field('x̄1', o, 'm'), field('n1', o, 'n'), field('x̄2', o, 'm2'), field('n2', o, 'n2')],
          p1: () => [side('p'), field('p0', o, 'p0'), field('x', o, 'xx'), field('n', o, 'n')],
          r: () => [side('β & ρ'), pickList('XList', o, 'xl'), pickList('YList', o, 'yl'), pickList('Freq', o, 'fl', true)],
          gof: () => [pickList('Observed', o, 'obs'), pickList('Expected', o, 'exp'), field('df', o, 'df')],
          chi: () => [{ t: 'Observed', v: () => mono(o.mat.replace('Mat', 'Mat ')), menu: () => U.names('Mat').map((n) => ({ t: n.replace('Mat', 'Mat '), on: o.mat === n, run: () => (o.mat = n) })) }],
        }[k]();
        return [top, head, ...by.map((r) => ({ ...r, t: ' ' + r.t })), go];
      }
      return [
        top,
        { t: CIS[o.ci], ask: 'Select Type:', menu: () => Object.entries(CIS).map(([v, t]) => ({ t, on: v === o.ci, run: () => (o.ci = v) })) },
        ...[data, field('C-Level', o, 'c'), (o.ci === 'zi' || !li) && field(o.ci === 'zi' ? 'σ' : 'sx', o, 's'), ...(li ? [pickList('List', o, 'xl'), pickList('Freq', o, 'fl', true)] : [field('x̄', o, 'm'), field('n', o, 'n')])].filter(Boolean).map((r) => ({ ...r, t: ' ' + r.t })),
        go,
      ];
    },
    open(kind) {
      this.page = kind;
      this.f.sel = this.f.top = 0;
      this.f.e = this.gi = null;
      this.reg = null;
    },
    regName(k) {
      return C.REG[k].short;
    },
    show(i) {
      if (i === 1 && !this.asked) {
        this.asked = true;
        U.menu('Select Type:', this.kinds());
      }
      if (i > 1) {
        this.f.commit();
        try {
          if (this.page === 'test' && i === 3) this.bellWindow();
          else if (this.page !== 'graph') this.results();
          else if (i === 2 && !this.back) this.draw();
          else if (i === 3) this.summary();
        } catch (err) {
          this.tab = i > 2 ? 2 : 1;
          throw err;
        }
      }
      this.back = false;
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
          [this.title, this.out] = [this.regName(o.reg), this.reg.vals];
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
      const g = this.active[0];
      this.sel = 0;
      this.formula = null;
      if (this.reg) [this.title, this.out, this.formula] = [this.regName(this.reg.key), this.reg.vals, this.reg.form];
      else if (['Scatter Plot', 'xy Line Graph'].includes(g.type)) [this.title, this.out] = ['2-Variable', this.two(g.x, g.y, g.f)];
      else [this.title, this.out] = ['1-Variable', this.one(g.x, ['Bar Graph', 'Pie Chart', 'Normal Prob Plot'].includes(g.type) ? '1' : g.f)];
    },
    // ---------- drawing ----------
    get v() {
      return (this._v = this._v || new U.View({}, () => (this.page === 'test' ? [] : this.regs || []).map((r) => ({ f: r.f, color: PEN[r.color], label: r.form, w: 1 })), (gr, when) => {
        if (this.page === 'test') return when === 'over' && this.bell(gr);
        if (this.pie || this.bar) return when === 'over' && this.plain(gr);
        if (when === 'over') this.active.forEach((g, i) => this.one1(gr, g, i));
      }));
    },
    view() {
      return this.v;
    },
    // the curve of a hypothesis test, with the p-value shaded
    bellWindow() {
      const chi = this.out[0][0] === 'χ²',
        gr = this.v.gr;
      gr.sketch = [];
      gr.noY = false;
      gr.bare = true;
      this.v.mode = null;
      const df = Object.fromEntries(this.out).df,
        top = chi && df > 2 ? D.chiPD(df - 2, df) : 0.4;
      const [wide, far] = [chi ? df + 4.5 * Math.sqrt(2 * df) : 3.2, Math.abs(this.out[0][1]) * 1.08];
      const x = far > wide && far < 30 ? far : wide;
      Object.assign(gr.w, { xmin: chi ? -x * 0.12 : -x, xmax: x, xs: niceStep(chi ? x : 2 * x, 6.4), ymin: -top * 0.3, ymax: top * 1.11, ys: chi ? niceStep(top, 4) : 0.1 });
      this.v.first = { ...gr.w };
    },
    bell(gr) {
      const v = Object.fromEntries(this.out),
        [kind, at] = this.out[0],
        f = kind === 'χ²' ? (x) => (x > 0 ? D.chiPD(x, v.df) : NaN) : kind === 't' ? (x) => D.tPD(x, v.n - 1) : (x) => D.normPD(x, 1, 0),
        { xmin, xmax } = gr.w,
        col = PEN.Blue,
        part = (a, b) => b > a && gr.shade((x) => f(x) || 0, () => 0, a, b, col);
      if (kind === 'χ²') part(Math.max(at, 1e-9), xmax);
      else if (this.o.side === '<') part(xmin, Math.min(at, xmax));
      else if (this.o.side === '>') part(Math.max(at, xmin), xmax);
      else part(xmin, -Math.abs(at)), part(Math.abs(at), xmax);
      gr.path(gr.curve(f), col, 3);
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
      gr.bare = false;
      gr.noY = !act.some(two) && !act.some((g) => ['Histogram', 'Broken Line', 'Normal Density Curve', 'Normal Prob Plot'].includes(g.type)) && 'grid';
      if (act.every(two)) {
        // the same margins as the real one leaves: 13% each side, more above than below
        const span = (l) => [Math.min(...l), Math.max(...l) - Math.min(...l) || 1],
          [x, dx] = span(xs),
          [y, dy] = span(act.flatMap((g) => nums(g.y)));
        Object.assign(gr.w, { xmin: x - 0.177 * dx, xmax: x + 1.177 * dx, xs: niceStep(1.354 * dx, 5.4), ymin: y - 0.35 * dy, ymax: y + 1.36 * dy, ys: niceStep(1.5 * dy, 8) });
      } else Object.assign(gr.w, { ymin: -1.3, ymax: 4.5, ys: 1 });
      const hist = act.find((g) => ['Histogram', 'Broken Line'].includes(g.type));
      if (hist && !this.pie && !this.bar) {
        const r = C.oneVar(nums(hist.x), freq(hist.f));
        const w = niceStep(r.max - r.min || 1, Math.max(4, Math.min(10, Math.ceil(Math.sqrt(r.n)))));
        this.bins = { start: Math.floor(r.min / w) * w, w };
        this.fitBins();
      }
      if (act.some((g) => g.type === 'Normal Density Curve')) {
        const top = Math.max(...act.filter((g) => g.type === 'Normal Density Curve').map((g) => 0.4 / C.oneVar(nums(g.x), freq(g.f)).s));
        Object.assign(gr.w, { ymin: -top * 0.33, ymax: top * 1.15, ys: niceStep(top * 1.3, 5) });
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
      Object.assign(gr.w, { xmin: start - w * 0.6, xmax: start + (last + 1.6) * w, xs: niceStep((last + 2) * w), ymin: -H * 0.32, ymax: H * 1.1, ys: Math.max(1, niceStep(H, 5)) });
    },
    one1(gr, g, row) {
      const xs = nums(g.x),
        col = PEN[g.color],
        c = gr.g;
      const fs = ['Bar Graph', 'Pie Chart', 'Normal Prob Plot'].includes(g.type) ? null : freq(g.f);
      if (g.type === 'Scatter Plot') return nums(g.y).forEach((y, i) => (!fs || fs[i]) && gr.dot(xs[i], y, col, DOT[g.mark]));
      if (g.type === 'xy Line Graph') {
        const ys = nums(g.y);
        gr.path(xs.map((x, i) => [gr.X(x), gr.Y(ys[i])]), col, 1);
        return ys.forEach((y, i) => gr.dot(xs[i], y, col, DOT[g.mark]));
      }
      if (g.type === 'Box Plot') {
        const r = C.oneVar(xs, fs),
          y = 44 + 40 * row,
          iqr = r.q3 - r.q1;
        const kept = g.out === 'On' ? xs.filter((x, i) => (!fs || fs[i]) && x >= r.q1 - 1.5 * iqr && x <= r.q3 + 1.5 * iqr) : [r.min, r.max];
        const [a, b] = [Math.min(...kept), Math.max(...kept)];
        const at = (v) => Math.floor(v) + 0.5,
          [q1, q2, q3] = [r.q1, r.med, r.q3].map((v) => at(gr.X(v))),
          my = at(y);
        for (const [e, q] of [[a, q1], [b, q3]]) {
          gr.line(gr.X(e), my, q, my, PEN.Blue, 1);
          gr.line(at(gr.X(e)), my - 9, at(gr.X(e)), my + 9, PEN.Blue, 1);
        }
        gr.box(q1 - 0.5, my - 18.5, q3 - q1, 36, gr.dither(PEN.Yellow), PEN.Green);
        gr.line(q2, my - 18, q2, my + 18, PEN.Green, 1);
        if (g.out === 'On') xs.forEach((x, i) => {
          if ((fs && !fs[i]) || (x >= r.q1 - 1.5 * iqr && x <= r.q3 + 1.5 * iqr)) return;
          for (const e of [4, 3]) gr.box(gr.X(x) - e, my - 0.5 - e, 2 * e, 2 * e, null, PEN.Red);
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
          gr.box(x, y, gr.X(start + (k + 1) * w) - x, gr.Y(0) - y, gr.dither(col), '#000');
        }
        return;
      }
      if (g.type === 'Normal Density Curve') {
        const r = C.oneVar(xs, fs);
        return gr.path(gr.curve((x) => D.normPD(x, r.s, r.mean)), col, 2);
      }
      if (g.type === 'Normal Prob Plot') {
        const s = [...xs].sort((a, b) => a - b);
        s.forEach((x, i) => gr.dot(x, D.invNorm((i + 0.5) / s.length), col, DOT[g.mark]));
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
          const mid = 84;
          c.fillStyle = gr.dither(cols[i % 6]);
          for (let p = -70; p <= 70; p++) for (let q = -70; q <= 70; q++) {
            const at = ((Math.atan2(q, p) + 2.5 * Math.PI) % (2 * Math.PI)) - Math.PI / 2;
            if (p * p + q * q <= 4900 && at >= a && at < b) c.fillRect(110 + p, mid + q, 1, 1);
          }
          gr.line(110, mid, 110 + 70 * Math.cos(a), mid + 70 * Math.sin(a), '#000');
          gr.path(Array.from({ length: 61 }, (_, k) => [110 + 70 * Math.cos(a + ((b - a) * k) / 60), mid + 70 * Math.sin(a + ((b - a) * k) / 60)]), '#000', 1);
          if (i < 9) gr.text(`${i + 1}: ${dec(Number(((100 * x) / sum).toPrecision(4)))}%`, 225, 22 + i * 17, cols[i % 6]);
          a = b;
        });
      } else {
        const hi = Math.max(0, ...xs), lo = Math.min(0, ...xs), k = (134) / (hi - lo || 1), w = 350 / xs.length;
        xs.forEach((x, i) => {
          const y0 = 14 + hi * k;
          gr.box(22 + i * w + w * 0.12, y0 - Math.max(0, x) * k, w * 0.76, Math.abs(x) * k, gr.dither(PEN[g.color]), '#000');
            if (xs.length < 16) gr.text(String(i + 1), 22 + (i + 0.5) * w, 164, '#222', 'center');
          if (xs.length < 9) gr.text(dec(x), 22 + (i + 0.5) * w, y0 - Math.max(0, x) * k - 2, '#222', 'center');
        });
        gr.line(16, 14 + hi * k, 378, 14 + hi * k, '#222', 1);
      }
    },
    lines() {
      const f = this.formula && `<div class="rr">${this.page === 'test' ? mono(this.formula) : curly(this.formula)}</div>`,
        rows = this.out.map(([l, v]) => `<div class="rr">${mono(' ' + l)}<b class="col">=</b>${figure(typeof v === 'number' ? C.tidyFloat(v, 1e-13) : v.f)}</div>`);
      return !f ? rows : this.page === 'test' ? [f, ...rows] : [...rows, f]; // the model comes last, a test's claim first
    },
    html() {
      if (this.tab === 0) return this.g.html(7);
      if (this.tab === 1) return this.f.html();
      if (this.plot) return this.v.html();
      const rows = this.lines(),
        top = this.sel;
      return `<div class="ttl">${mono(this.title)}</div><div class="stats">${rows.slice(top, top + 6).join('')}</div>${rows.length > 6 ? `<div class="bar" style="top:${26 + (144 * top) / rows.length}px;height:${(144 * 6) / rows.length - 4}px"></div>` : ''}`;
    },
    go(i) {
      // from a scatter graph, Results asks what to work out
      if (this.plot && this.tab === 2 && i === 3 && TWO.includes(this.active[0].type)) {
        const s = this.active[0];
        return U.menu('Select Type:', [{ t: '2-Variable', run: () => ((this.reg = null), U.tab(3)) }, ...Object.entries(C.REG).map(([k, r]) => ({ t: r.name, run: () => {
          this.reg = { ...C.regression(k, nums(s.x), nums(s.y), freq(s.f)), key: k, color: ['Blue', 'Red', 'Green', 'Magenta'][this.regs.length % 4] };
          U.tab(3);
        } }))]);
      }
      if (i === 4 && !this.regs.includes(this.reg)) this.regs.push(this.reg);
      this.back = i < this.tab; // going back keeps the graph as it is
      U.tab(i);
    },
    key(k) {
      if (this.tab === 0) return this.g.key(k);
      if (this.tab === 1) {
        if (this.f.key(k, U)) return true;
        if (k === 'Back' && this.gi !== null) return (this.f.sel = this.gi + 1), (this.gi = null), true;
        return false;
      }
      if (this.plot) {
        if (this.page === 'graph' && (this.pie || this.bar)) return false;
        return this.v.key(k);
      }
      const most = Math.max(0, this.lines().length - 6),
        by = { '↑': -1, '↓': 1, PageUp: -6, PageDown: 6 }[k];
      if (by) return (this.sel = Math.max(0, Math.min(most, this.sel + by))), true;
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
      if (this.plot && this.page === 'test') return this.v.tools();
      if (this.plot && !this.pie && !this.bar) {
        return [
          this.regs.length > 0 && { t: 'Clear Regression', run: () => ((this.regs = []), (this.reg = null), (this.tab = 2)) },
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

// Spreadsheet, Financial, Prob Sim, Memory and System
(function () {
  const C = window.CG,
    U = window.CGU,
    apps = window.CGA,
    { Entry, Form, Grid, mono, PEN, dec, maths, clone } = window.CGS;
  const choices = window.CGchoices,
    walk = window.CGwalk;
  const save = (k, v) => {
    try {
      if (v === undefined) return JSON.parse(localStorage.getItem('cg100-new-' + k));
      localStorage.setItem('cg100-new-' + k, JSON.stringify(v));
    } catch {}
    return null;
  };

  // ---------- Spreadsheet: A to Z, 999 rows, formulas start with = ----------
  const col = (c) => String.fromCharCode(65 + c);
  apps.Spreadsheet = {
    settings: ['angle', 'display', 'fraction', 'numbers'], cells: save('sheet') || {}, memo: {},
    get g() {
      return (this._g = this._g || new Grid({
        cols: 26, rows: 999, width: 86, sideW: 34, head: col,
        get: (r, c) => this.at(col(c) + (r + 1)),
        set: (r, c, v) => this.put(r, c, C.show(v)),
        drop: (r, c) => (delete this.cells[col(c) + (r + 1)], this.changed()),
      }));
    },
    changed() {
      this.memo = {};
      save('sheet', this.cells);
    },
    put(r, c, row) {
      const id = col(c) + (r + 1),
        old = this.cells[id];
      this.cells[id] = row;
      this.memo = {};
      try {
        this.solve(id, []);
      } catch (err) {
        old ? (this.cells[id] = old) : delete this.cells[id];
        this.memo = {};
        throw err;
      }
      this.changed();
    },
    // turn A1 and A1:B4 in a formula into names the engine can look up
    link(row, used) {
      const out = [];
      const ref = (i) => {
        if (!/^[A-Z]$/.test(row[i])) return null;
        let j = i + 1,
          n = '';
        while (/^\d$/.test(row[j])) n += row[j++];
        return n && +n > 0 && +n < 1000 ? { c: row[i], n: +n, end: j } : null;
      };
      for (let i = 0; i < row.length; i++) {
        const a = ref(i);
        if (!a) {
          const t = row[i];
          out.push(Array.isArray(t) ? this.link(t, used) : t && typeof t === 'object' ? Object.fromEntries(Object.entries(t).map(([k, v]) => [k, Array.isArray(v) ? this.link(v, used) : v])) : t);
          continue;
        }
        const b = row[a.end] === ':' && ref(a.end + 1);
        if (b) {
          const names = [];
          for (let c = a.c.charCodeAt(0); c <= b.c.charCodeAt(0); c++) for (let n = a.n; n <= b.n; n++) if (this.cells[String.fromCharCode(c) + n]) names.push(String.fromCharCode(c) + n);
          if (!names.length) names.push(a.c + a.n);
          out.push('{', ...names.flatMap((n, k) => (used.add(n), k ? [',', '§' + n] : ['§' + n])), '}');
          i = b.end - 1;
        } else {
          used.add(a.c + a.n);
          out.push('§' + a.c + a.n);
          i = a.end - 1;
        }
      }
      return out;
    },
    solve(id, chain) {
      if (this.memo[id]) return this.memo[id];
      const row = this.cells[id];
      if (!row) return C.int(0);
      if (chain.includes(id)) throw new C.CalcError('Circular ERROR');
      const used = new Set(),
        linked = row[0] === '=' ? this.link(row.slice(1), used) : row;
      const env = {};
      for (const n of used) env['§' + n] = this.solve(n, [...chain, id]);
      const v = C.evaluate(linked, env);
      if (!C.isNum(v)) throw new C.CalcError('Argument ERROR');
      return (this.memo[id] = v);
    },
    at(id) {
      if (!this.cells[id]) return null;
      try {
        return this.solve(id, []);
      } catch {
        return 'ERROR';
      }
    },
    grid() {
      return this.g;
    },
    entry() {
      return (this.g.e = this.g.e || new Entry());
    },
    typing() {
      return this.g.e;
    },
    html() {
      const g = this.g,
        row = this.cells[col(g.c) + (g.r + 1)];
      const html = g.html(7, false);
      return `${html}<div class="foot" style="justify-content:flex-start;text-align:left"><span class="mono">${g.e ? g.e.html() : row ? maths(row, 'sm') : ''}</span></div>`;
    },
    full: () => false,
    key(k) {
      const g = this.g;
      if (g.e && (k === 'EXE' || k === 'OK')) {
        const root = clone(g.e.root);
        const empty = g.e.empty;
        if (!empty) this.put(g.r, g.c, root);
        g.e = null;
        g.r = Math.min(998, g.r + 1);
        return true;
      }
      if (g.e && ['↑', '↓'].includes(k)) {
        if (!g.e.key(k)) this.key('EXE') && k === '↑' && (g.r = Math.max(0, g.r - 2));
        return true;
      }
      if (g.e && !['AC', 'Back'].includes(k)) return g.e.key(k), true;
      if (!g.e && k === 'OK') {
        const row = this.cells[col(g.c) + (g.r + 1)];
        g.e = row ? new Entry(clone(row)) : new Entry();
        return true;
      }
      return g.key(k);
    },
    // move every plain reference in a formula by the same step
    shift(row, dr, dc) {
      const s = JSON.stringify(row);
      const out = [];
      const r = JSON.parse(s);
      for (let i = 0; i < r.length; i++) {
        if (/^[A-Z]$/.test(r[i]) && /^\d$/.test(r[i + 1])) {
          let j = i + 1,
            n = '';
          while (/^\d$/.test(r[j])) n += r[j++];
          const c = r[i].charCodeAt(0) - 65 + dc,
            m = +n + dr;
          if (c < 0 || c > 25 || m < 1) throw new C.CalcError('Range ERROR');
          out.push(col(c), ...String(m));
          i = j - 1;
        } else out.push(r[i] && typeof r[i] === 'object' ? (Array.isArray(r[i]) ? this.shift(r[i], dr, dc) : Object.fromEntries(Object.entries(r[i]).map(([k, v]) => [k, Array.isArray(v) ? this.shift(v, dr, dc) : v]))) : r[i]);
      }
      return out;
    },
    tools() {
      const g = this.g;
      return [
        { t: 'Fill Down', run: () => U.ask('Fill Down', [{ t: 'To row', v: g.r + 6 }], (to) => {
          const row = this.cells[col(g.c) + (g.r + 1)];
          if (!row) throw new C.CalcError('Invalid Data');
          for (let r = g.r + 1; r < Math.min(999, to); r++) this.cells[col(g.c) + (r + 1)] = this.shift(row, r - g.r, 0);
          this.changed();
        }) },
        { t: 'Go to Cell', run: () => U.ask('Go to Cell', [{ t: 'Column (1 to 26)', v: g.c + 1 }, { t: 'Row', v: g.r + 1 }], (c, r) => {
          g.c = Math.max(0, Math.min(25, c - 1));
          g.r = Math.max(0, Math.min(998, r - 1));
        }) },
        { t: 'Save Column in List', sub: () => U.names('List').slice(0, 26).map((n) => ({ t: n.replace('List', 'List '), run: () => (C.VARS[n] = Array.from({ length: 999 }, (_, r) => this.at(col(g.c) + (r + 1))).filter(C.isNum)) })) },
        { t: 'Delete All', run: () => ((this.cells = {}), this.changed()) },
      ];
    },
  };

  // ---------- Financial ----------
  const F = { n: 12, I: 5, PV: -1000, PMT: 0, FV: 0, PY: 12, CY: 12, begin: false, days: 90, cost: 80, sell: 100, margin: 20, rate: 12, k: 12 };
  // rate for one payment period
  const per = (I) => (1 + I / 100 / F.CY) ** (F.CY / F.PY) - 1;
  const future = (i, { n, PV, PMT }) => {
    const g = (1 + i) ** n,
      a = i ? (g - 1) / i : n;
    return -(PV * g + PMT * (F.begin ? 1 + i : 1) * a);
  };
  const CMPD = {
    FV: () => future(per(F.I), F),
    PV: () => {
      const i = per(F.I),
        g = (1 + i) ** F.n,
        a = i ? (g - 1) / i : F.n;
      return -(F.FV + F.PMT * (F.begin ? 1 + i : 1) * a) / g;
    },
    PMT: () => {
      const i = per(F.I),
        g = (1 + i) ** F.n,
        a = i ? (g - 1) / i : F.n;
      return -(F.FV + F.PV * g) / (a * (F.begin ? 1 + i : 1));
    },
    n: () => {
      const i = per(F.I),
        p = F.PMT * (F.begin ? 1 + i : 1);
      const n = i ? Math.log((p - F.FV * i) / (p + F.PV * i)) / Math.log(1 + i) : -(F.PV + F.FV) / p;
      if (!(n >= 0) || !Number.isFinite(n)) throw new C.CalcError('Math ERROR');
      return n;
    },
    'I%': () => {
      const f = (I) => future(per(I), F) - F.FV;
      let a = -99, last = f(a);
      for (let b = -98.5; b <= 1000; b += b < 50 ? 0.5 : 10) {
        const y = f(b);
        if (last * y <= 0 && Number.isFinite(y)) {
          let [lo, hi] = [a, b];
          for (let k = 0; k < 200; k++) {
            const m = (lo + hi) / 2;
            f(lo) * f(m) <= 0 ? (hi = m) : (lo = m);
          }
          return (lo + hi) / 2;
        }
        [a, last] = [b, y];
      }
      throw new C.CalcError('Math ERROR');
    },
  };
  const num = (t, k) => ({ t, num: { get: () => C.recover(F[k]), set: (v) => (F[k] = v.f) } });
  const FIN = {
    'Compound Interest': { rows: () => [num('n', 'n'), num('I%', 'I'), num('PV', 'PV'), num('PMT', 'PMT'), num('FV', 'FV'), num('P/Y', 'PY'), num('C/Y', 'CY'), { t: 'Payment', v: () => mono(F.begin ? 'Begin' : 'End'), menu: () => ['Begin', 'End'].map((t) => ({ t, on: F.begin === (t === 'Begin'), run: () => (F.begin = t === 'Begin') })) }], out: CMPD, put: { n: 'n', 'I%': 'I', PV: 'PV', PMT: 'PMT', FV: 'FV' } },
    'Simple Interest': { rows: () => [num('Days', 'days'), num('I%', 'I'), num('PV', 'PV')], out: { SI: () => ((-F.PV * F.I) / 100) * (F.days / 365), SFV: () => -F.PV * (1 + ((F.I / 100) * F.days) / 365) } },
    'Interest Conversion': { rows: () => [num('n', 'k'), num('I%', 'rate')], out: { 'EFF (nominal to effective)': () => ((1 + F.rate / 100 / F.k) ** F.k - 1) * 100, 'APR (effective to nominal)': () => ((1 + F.rate / 100) ** (1 / F.k) - 1) * F.k * 100 } },
    'Cost, Sell, Margin': { rows: () => [num('Cost', 'cost'), num('Sell', 'sell'), num('Margin%', 'margin')], out: { Cost: () => F.sell * (1 - F.margin / 100), Sell: () => F.cost / (1 - F.margin / 100), 'Margin%': () => (1 - F.cost / F.sell) * 100 }, put: { Cost: 'cost', Sell: 'sell', 'Margin%': 'margin' } },
  };
  apps.Financial = {
    oneway: true, tabs: ['Select', 'Setup', 'Results'], tab: 0, sel: 0, settings: ['display', 'numbers'],
    get kind() {
      return Object.values(FIN)[this.sel];
    },
    get f() {
      return (this._f = this._f || new Form('', () => [...this.kind.rows(), { button: 'Calculate', run: () => U.tab(2) }]));
    },
    form() {
      return this.tab === 1 ? this.f : null;
    },
    entry() {
      const r = this.tab === 1 && this.f.rows[this.f.sel];
      return r && r.num ? (this.f.e = this.f.e || new Entry()) : null;
    },
    typing() {
      return this.tab === 1 ? this.f.e : null;
    },
    choose(i) {
      if (this.tab === 0) {
        this.sel = i;
        U.tab(1);
      }
    },
    show(i) {
      if (i !== 2) return;
      this.f.commit();
      const keys = Object.keys(this.kind.out);
      this.tab = 1;
      U.menu('Find', keys.map((k) => ({ t: k, run: () => {
        const v = C.tidyFloat(this.kind.out[k](), 1e-12);
        if (!Number.isFinite(v)) throw new C.CalcError();
        if (this.kind.put) F[this.kind.put[k]] = v;
        this.res = [k.split(' ')[0], v];
        this.tab = 2;
      } })));
    },
    html() {
      if (this.tab === 0) return choices('Select Calculation', Object.keys(FIN).map((n) => [n]), this.sel);
      if (this.tab === 1) return this.f.html(7);
      return `<div class="ttl">${mono('Result')}</div><div class="rr">${mono(this.res[0])}<b class="col">=</b>${mono(dec(this.res[1]))}</div>`;
    },
    key(k) {
      if (this.tab === 0) return walk(k, this.sel, 4, (v) => (this.sel = v), () => U.tab(1));
      if (this.tab === 1) return this.f.key(k, U);
      return false;
    },
  };

  // ---------- Prob Sim ----------
  const SIM = { 'Coin Toss': ['Tails', 'Heads'], 'Dice Roll': 6, '2 Dice (Sum)': 0, 'Spinner (1 to 5)': 5 };
  apps['Prob Sim'] = {
    oneway: true, tabs: ['Select', 'Results'], tab: 0, sel: 0, settings: ['numbers'], n: 0,
    choose(i) {
      if (this.tab === 0) {
        this.sel = i;
        U.tab(1);
      }
    },
    show(i) {
      if (i === 1) this.count = {}, (this.n = 0), (this.last = null);
    },
    roll(times) {
      const kind = Object.values(SIM)[this.sel];
      const r = (n) => 1 + Math.floor(Math.random() * n);
      for (let k = 0; k < times; k++) {
        const v = kind === 0 ? r(6) + r(6) : Array.isArray(kind) ? kind[r(2) - 1] : r(kind);
        this.count[v] = (this.count[v] || 0) + 1;
        this.last = v;
        this.n++;
      }
    },
    faces() {
      const kind = Object.values(SIM)[this.sel];
      return Array.isArray(kind) ? kind : kind === 0 ? [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12] : Array.from({ length: kind }, (_, i) => i + 1);
    },
    html() {
      if (this.tab === 0) return choices('Select Simulation', Object.keys(SIM).map((n) => [n]), this.sel);
      const fs = this.faces(),
        top = Math.max(1, ...Object.values(this.count));
      return `<div class="ttl" style="font-size:18px;display:flex;justify-content:space-between;padding-right:8px"><span>${Object.keys(SIM)[this.sel]}</span><span style="color:#000">n=${this.n}${this.last === null ? '' : `  last: ${this.last}`}</span></div><svg viewBox="0 0 384 118" width="384" height="118" style="font:12px CGtext">${fs.map((f, i) => {
        const w = 368 / fs.length,
          h = (88 * (this.count[f] || 0)) / top;
        return `<rect x="${8 + i * w + w * 0.14}" y="${100 - h}" width="${w * 0.72}" height="${h}" fill="${PEN.Blue}" fill-opacity=".5" stroke="#222"/><text x="${8 + (i + 0.5) * w}" y="${97 - h}" text-anchor="middle">${this.count[f] || 0}</text><text x="${8 + (i + 0.5) * w}" y="114" text-anchor="middle">${f}</text>`;
      }).join('')}<path d="M6 100.500h372" stroke="#222"/></svg><div class="rr" style="font-size:16px;justify-content:center">[EXE]: 1 more   [+]: 50 more</div>`;
    },
    key(k) {
      if (this.tab === 0) return walk(k, this.sel, 4, (v) => (this.sel = v), () => U.tab(1));
      if (k === 'EXE' || k === 'OK') return this.roll(1), true;
      if (k === '+') return this.roll(50), true;
      return false;
    },
    tools() {
      if (this.tab === 0) return [];
      return [
        { t: 'Run Many', run: () => U.ask('Run Many', [{ t: 'Times (up to 9999)', v: 100 }], (n) => {
          if (!(n > 0 && n <= 9999)) throw new C.CalcError('Range ERROR');
          this.roll(Math.floor(n));
        }) },
        { t: 'Start Again', run: () => this.show(1) },
      ];
    },
  };

  // ---------- Memory ----------
  apps.Memory = {
    sel: 0, settings: ['numbers'],
    rows() {
      const kind = (n) => (/^List/.test(n) ? 'List' : /^Mat/.test(n) ? 'Matrix' : /^Vct/.test(n) ? 'Vector' : 'Variable');
      return Object.keys(C.VARS).filter((n) => C.VARS[n] !== undefined && !(C.isList(C.VARS[n]) && !C.VARS[n].length)).map((n) => [n, kind(n)]);
    },
    html() {
      const r = this.rows();
      this.sel = Math.max(0, Math.min(this.sel, r.length - 1));
      return r.length ? choices('Memory', r.map(([n, k]) => [`${n.replace(/^(List|Mat|Vct)/, '$1 ')} (${k})`]), this.sel, 6) : `<div class="ttl">${mono('Memory')}</div><div class="rr" style="font-size:19px">Nothing is stored.</div>`;
    },
    drop(names) {
      names.forEach((n) => delete C.VARS[n]);
    },
    ask() {
      const n = this.rows()[this.sel]?.[0];
      if (n) U.menu(`Delete ${n}?`, [{ t: 'Yes', run: () => this.drop([n]) }, { t: 'No', run() {} }]);
    },
    choose(i) {
      this.sel = i;
      this.ask();
    },
    key(k) {
      if (k === 'DEL') return this.ask(), true;
      return walk(k, this.sel, Math.max(1, this.rows().length), (v) => (this.sel = v), () => this.ask());
    },
    tools() {
      return [{ t: 'Delete All', run: () => U.menu('Delete All?', [{ t: 'Yes', run: () => this.drop(Object.keys(C.VARS)) }, { t: 'No', run() {} }]) }];
    },
  };

  // ---------- System ----------
  apps.System = {
    sel: 0, settings: ['numbers'],
    items: ['Reset Settings', 'Reset All', 'About'],
    html() {
      return choices('System', this.items.map((t) => [t]), this.sel, 4);
    },
    choose(i) {
      this.sel = i;
      if (i === 2) return U.msg('An fx-CG100 emulator made for Areté. It is not made by Casio.', 'About');
      U.menu(`${this.items[i]}?`, [{ t: 'Yes', run: () => {
        try {
          Object.keys(localStorage).filter((k) => k === 'cg100-new' || (i && k.startsWith('cg100-new-'))).forEach((k) => localStorage.removeItem(k));
        } catch {}
        location.reload();
      } }, { t: 'No', run() {} }]);
    },
    key(k) {
      return walk(k, this.sel, 3, (v) => (this.sel = v), () => this.choose(this.sel));
    },
  };
})();

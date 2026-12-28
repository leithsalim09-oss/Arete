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

  // a page of plain lines in the large type
  const lines = (title, items, sel, n = 6) => {
    const top = Math.max(0, Math.min(sel - n + 1, items.length - n));
    return `<div class="ttl">${mono(title)}</div>${items.slice(top, top + n).map((t, j) => `<div class="fm pick ${top + j === sel ? 'sel' : ''}" data-row="${top + j}">${t}</div>`).join('')}${items.length > n ? `<div class="bar" style="top:${14 + (86 * top) / items.length}%;height:${(86 * n) / items.length}%"></div>` : ''}`;
  };

  // ---------- Spreadsheet: A to Z, 999 rows, formulas start with = ----------
  const col = (c) => String.fromCharCode(65 + c);
  apps.Spreadsheet = {
    settings: ['angle', 'display', 'fraction', 'complex', 'numbers'], cells: save('sheet') || {}, memo: {}, cx: true, sheet: true, oneway: true, tabs: ['Spreadsheet', 'Setup'], tab: 0, page: 'Fill',
    get g() {
      return (this._g = this._g || new Grid({
        cols: 26, rows: 999, width: 82, sideW: 46, head: col, cls: 'sheet', corner: 'SHEE',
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
    // ----- Setup: fill a block with a formula, or list a sequence -----
    fill: { f: [], a: 'A1', b: 'A1' }, seq: { f: [], v: 'X', s: 1, e: 5, d: 1, a: 'A1' },
    get f() {
      const cell = (o, k, t) => ({ t, v: () => mono(o[k]), menu: () => [], run: () => U.ask(t, [{ t: 'Column (A is 1)', v: o[k].charCodeAt(0) - 64 }, { t: 'Row', v: +o[k].slice(1) }], (c, n) => {
        if (!(c >= 1 && c <= 26 && n >= 1 && n <= 999)) throw new C.CalcError('Range ERROR');
        o[k] = col(Math.floor(c) - 1) + Math.floor(n);
      }) });
      const text = (o, t) => ({ t, num: { text: true, get: () => o.f, set: (v) => (o.f = v) } });
      const n = (t, k) => ({ t, num: { get: () => C.num(this.seq[k]), set: (v) => (this.seq[k] = v.f) } });
      this._f = this._f || {};
      const form = (this._f[this.page] = this._f[this.page] || new Form(this.page, () => (this.page === 'Fill'
        ? [text(this.fill, 'Formula'), cell(this.fill, 'a', 'From Cell'), cell(this.fill, 'b', 'To Cell'), { button: 'Execute', run: () => this.doFill() }]
        : [text(this.seq, 'Expression'), { t: 'Variable', v: () => mono(this.seq.v), menu: () => ['X', 'x', 'n', 'A'].map((v) => ({ t: v, on: v === this.seq.v, run: () => (this.seq.v = v) })) }, n('Start', 's'), n('End', 'e'), n('Increment', 'd'), cell(this.seq, 'a', '1st Cell'), { button: 'Execute', run: () => this.doSeq() }])));
      form.wide = 10;
      return form;
    },
    form() {
      return this.tab ? this.f : null;
    },
    doFill() {
      const { f, a, b } = this.fill;
      if (!f.length) throw new C.CalcError('Syntax ERROR');
      const [c0, r0, c1, r1] = [a.charCodeAt(0) - 65, +a.slice(1) - 1, b.charCodeAt(0) - 65, +b.slice(1) - 1];
      if (c1 < c0 || r1 < r0) throw new C.CalcError('Range ERROR');
      for (let r = r0; r <= r1; r++) for (let c = c0; c <= c1; c++) this.cells[col(c) + (r + 1)] = f[0] === '=' ? this.shift(f, r - r0, c - c0) : clone(f);
      this.changed();
      [this.g.r, this.g.c, this.tab] = [r0, c0, 0];
    },
    doSeq() {
      const { f, v, s, e, d, a } = this.seq,
        n = Math.floor((e - s) / d + 1e-9) + 1;
      if (!f.length) throw new C.CalcError('Syntax ERROR');
      if (!(n >= 1) || +a.slice(1) + n > 1000) throw new C.CalcError('Range ERROR');
      const out = Array.from({ length: n }, (_, i) => C.evaluate(f, { [v]: C.recover(s + i * d) }));
      if (!out.every(C.isNum)) throw new C.CalcError('Argument ERROR');
      out.forEach((x, i) => (this.cells[a[0] + (+a.slice(1) + i)] = C.show(x)));
      this.changed();
      [this.g.r, this.g.c, this.tab] = [+a.slice(1) - 1, a.charCodeAt(0) - 65, 0];
    },
    show(i) {
      const id = col(this.g.c) + (this.g.r + 1);
      if (i === 1) this.fill.a = this.fill.b = this.seq.a = id;
    },
    grid() {
      return this.tab ? null : this.g;
    },
    entry() {
      if (this.tab) {
        const r = this.f.rows[this.f.sel];
        return r.num ? (this.f.e = this.f.e || new Entry(r.num.text ? clone(r.num.get()) : [])) : null;
      }
      return (this.g.e = this.g.e || new Entry());
    },
    typing() {
      return this.tab ? this.f.e : this.g.e;
    },
    html() {
      if (this.tab) return this.f.html();
      const g = this.g,
        row = this.cells[col(g.c) + (g.r + 1)];
      const html = g.html(6, false);
      return `${html}<div class="foot" style="justify-content:flex-start;text-align:left"><span class="mono">${g.e ? g.e.html() : row ? maths(row, 'sm') : ''}</span></div>`;
    },
    full: () => false,
    key(k) {
      if (this.tab) return this.f.key(k, U);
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
      const go = (t) => ({ t, run: () => ((this.page = t), this.tab || U.tab(1)) });
      if (this.tab) return [go('Fill'), go('Sequence')];
      return [
        go('Fill'),
        go('Sequence'),
        { t: 'Fill Down', run: () => U.ask('Fill Down', [{ t: 'To row', v: g.r + 6 }], (to) => {
          const row = this.cells[col(g.c) + (g.r + 1)];
          if (!row) throw new C.CalcError('Invalid Data');
          for (let r = g.r + 1; r < Math.min(999, to); r++) this.cells[col(g.c) + (r + 1)] = this.shift(row, r - g.r, 0);
          this.changed();
        }) },
        { t: 'Jump', run: () => U.ask('Jump', [{ t: 'Column (1 to 26)', v: g.c + 1 }, { t: 'Row', v: g.r + 1 }], (c, r) => {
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
  const FIN = {
    'Simple Interest': { rows: { n: 'days', 'I%': 'I', PV: 'PV', SI: 'SI', FV: 'FV' }, out: { SI: () => ((-F.PV * F.I) / 100) * (F.days / 365), 'FV (SI)': () => -F.PV * (1 + ((F.I / 100) * F.days) / 365) } },
    'Compound Interest': { rows: { n: 'n', 'I%': 'I', PV: 'PV', PMT: 'PMT', FV: 'FV', 'P/Y': 'PY', 'C/Y': 'CY' }, out: CMPD, end: true },
    Conversion: { rows: { n: 'k', EFF: 'eff', APR: 'rate' }, out: { EFF: () => ((1 + F.rate / 100 / F.k) ** F.k - 1) * 100, APR: () => ((1 + F.eff / 100) ** (1 / F.k) - 1) * F.k * 100 } },
    'Cost/Sell/Margin': { rows: { Cost: 'cost', Sell: 'sell', 'Mrg%': 'margin' }, out: { Cost: () => F.sell * (1 - F.margin / 100), Sell: () => F.cost / (1 - F.margin / 100), 'Mrg%': () => (1 - F.cost / F.sell) * 100 } },
  };
  Object.keys(F).forEach((k) => typeof F[k] === 'number' && !['PY', 'CY'].includes(k) && (F[k] = 0));
  F.SI = F.eff = 0;
  F.PY = F.CY = 1;
  apps.Financial = {
    oneway: true, tabs: ['Financial', 'Setup'], tab: 0, sel: 0, money: true, settings: ['display', 'numbers'], goal: {},
    get kind() {
      return Object.values(FIN)[this.sel];
    },
    get find() {
      return this.goal[this.sel] || Object.keys(this.kind.out)[0];
    },
    get f() {
      return (this._f = this._f || new Form('', () => [{ solve: true, run: () => this.work() }, ...Object.entries(this.kind.rows).map(([t, k]) => ({ t, num: { get: () => C.recover(F[k]), set: (v) => (F[k] = v.f) } })), this.kind.end && { t: 'Pmt', v: () => mono(F.begin ? 'Begin' : 'End'), menu: () => ['Begin', 'End'].map((t) => ({ t, on: F.begin === (t === 'Begin'), run: () => (F.begin = t === 'Begin') })) }]));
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
      } else if (this.f.sel === i) this.key('OK');
      else {
        this.f.commit();
        this.f.sel = i;
      }
    },
    show(i) {
      if (i === 1) this.f.sel = 0;
    },
    turn(d) {
      const ks = Object.keys(this.kind.out);
      this.goal[this.sel] = ks[(ks.indexOf(this.find) + d + ks.length) % ks.length];
    },
    // work out the chosen value and land on its line
    work() {
      const row = this.find.split(' ')[0],
        v = C.tidyFloat(this.kind.out[this.find](), 1e-12);
      if (!Number.isFinite(v)) throw new C.CalcError('Math ERROR');
      F[this.kind.rows[row]] = v;
      this.f.sel = 1 + Object.keys(this.kind.rows).indexOf(row);
    },
    html() {
      if (this.tab === 0) return lines('Financial', Object.keys(FIN), this.sel);
      const f = this.f,
        rows = f.rows.slice(1),
        top = Math.max(0, Math.min(f.sel - 5, rows.length - 5));
      const go = `<div class="slv ${f.sel === 0 ? 'on' : ''}" data-row="0"><button tabindex="-1" class="go">Solve for</button><span class="ar">&nbsp;:&lt;</span><span>${mono(this.find)}</span><span class="ar" style="text-align:right">&gt;</span></div>`;
      return `<div class="fin"><div class="ttl"><span class="ar" data-key="Prev">&lt;</span>${mono(Object.keys(FIN)[this.sel])}<span class="ar" data-key="Next">&gt;</span></div>${go}${rows.slice(top, top + 5).map((r, j) => {
        const on = top + j + 1 === f.sel;
        return `<div class="fr ${on ? 'sel' : ''}" data-row="${top + j + 1}">${mono(r.t.padEnd(5) + '=')}<span class="fv">${on && f.e ? `<span class="mono">${f.e.html()}</span>` : r.num ? mono(dec(r.num.get().f)) : r.v()}</span>${r.menu ? '<q class="go2">›</q>' : ''}</div>`;
      }).join('')}${rows.length > 5 ? `<div class="bar" style="top:${29 + (71 * top) / rows.length}%;height:${355 / rows.length}%"></div>` : ''}</div>`;
    },
    key(k) {
      if (this.tab === 0) return walk(k, this.sel, 4, (v) => (this.sel = v), () => U.tab(1));
      const f = this.f;
      if (f.sel === 0 && (k === '←' || k === '→k')) return this.turn(k === '←' ? -1 : 1), true;
      const r = f.rows[f.sel];
      if ((k === 'OK' || k === 'EXE') && !f.e && r.t === this.find.split(' ')[0]) return this.work(), true;
      return f.key(k, U);
    },
  };

  // ---------- Prob Sim ----------
  const svg = (d) => `<svg viewBox="0 0 48 42" fill="none" stroke="currentColor" stroke-width="1.6">${d}</svg>`;
  const pip = (x, y) => `<circle cx="${x}" cy="${y}" r="1.500" fill="currentColor"/>`;
  const list = (n, from = 1) => Array.from({ length: n }, (_, i) => from + i);
  const any = (a) => a[Math.floor(Math.random() * a.length)];
  const count = (t, k, max, min = 1) => ({ t, k, max, min });
  // each has its settings, the name of a go, the name of a result, every result, and one go
  const SIM = {
    'Coin Toss': { art: svg('<ellipse cx="17" cy="16" rx="13" ry="9" transform="rotate(-35 17 16)" fill="#cfe3ff"/><ellipse cx="33" cy="27" rx="12" ry="6" transform="rotate(20 33 27)" fill="#cfe3ff"/><path d="M12 19l10-7"/>'), set: { trials: 1, coins: 1 }, ask: [count('Coins', 'coins', 3)], go: 'Toss', word: 'Heads', all: (s) => list(s.coins + 1, 0), one: (s) => list(s.coins).filter(() => Math.random() < 0.5).length },
    'Dice Roll': { art: svg(`<path d="M4 18l13-6 10 7v14l-12 6-11-8z M4 18l11 7 12-6M15 25v14" fill="#cfe3ff"/><path d="M26 8l11-5 8 6v12l-10 5-9-6z M26 8l9 6 10-5M35 14v12" fill="#fff"/>${pip(9, 28)}${pip(21, 28)}${pip(21, 32)}${pip(36, 8)}${pip(31, 18)}${pip(40, 17)}`), set: { trials: 1, dice: 1, sides: 6 }, ask: [count('Dice', 'dice', 3), { t: 'Sides', k: 'sides', of: [4, 6, 8, 12, 20] }], go: 'Roll', word: (s) => (s.dice > 1 ? 'Sum' : 'Dice'), all: (s) => list(s.dice * s.sides - s.dice + 1, s.dice), one: (s) => list(s.dice).reduce((t) => t + 1 + Math.floor(Math.random() * s.sides), 0) },
    Spinner: { art: svg('<circle cx="24" cy="21" r="17" fill="#cfe3ff"/><path d="M24 4v34M7 21h34" stroke-width="1"/><path d="M15 31L33 11M26 13l7-2-1 7" stroke="#0a5ad6" stroke-width="2.500"/>'), set: { trials: 1, parts: 4 }, ask: [count('Regions', 'parts', 8, 2)], go: 'Spin', word: 'Value', all: (s) => list(s.parts), one: (s) => 1 + Math.floor(Math.random() * s.parts) },
    Marbles: { art: svg('<circle cx="15" cy="26" r="10" fill="#8fb8ff"/><circle cx="33" cy="27" r="9" fill="#ff9c8f"/><circle cx="25" cy="12" r="8" fill="#fff"/>'), set: { trials: 1, each: 10, back: true }, ask: [count('Marbles', 'each', 99)], back: true, go: 'Draw', word: 'Type', all: () => [...'ABCDE'], bag: (s) => [...'ABCDE'].flatMap((l) => Array(s.each).fill(l)) },
    'Draw Cards': { art: svg('<rect x="8" y="8" width="18" height="27" rx="2" transform="rotate(-12 17 21)" fill="#fff"/><rect x="21" y="7" width="18" height="27" rx="2" transform="rotate(10 30 20)" fill="#fff"/><path d="M30 14c5 5 6 8 2 9l1 3h-5l1-3c-4-1-3-4 1-9z" fill="currentColor"/>'), set: { trials: 1, back: true }, ask: [], back: true, go: 'Draw', word: 'Value', all: () => list(13), bag: () => list(52, 0).map((i) => 1 + (i % 13)) },
    'Random Numbers': { art: svg('<rect x="5" y="6" width="38" height="29" rx="4" fill="#cfe3ff"/><g fill="currentColor" stroke="none" font-family="LCDtext" font-size="17"><text x="10" y="27">1 7 4</text></g>'), set: { trials: 1, a: 1, b: 10 }, ask: [count('From', 'a', 99, 0), count('To', 'b', 99, 1)], go: 'Try', word: 'Number', all: (s) => list(s.b - s.a + 1, s.a), one: (s) => s.a + Math.floor(Math.random() * (s.b - s.a + 1)) },
  };
  apps['Prob Sim'] = {
    oneway: true, bare: true, tabs: ['Probability', 'Setup', 'Result'], tab: 0, sel: 0, settings: ['numbers'], got: [], at: 0,
    get kind() {
      return Object.values(SIM)[this.sel];
    },
    head() {
      return this.tab === 2 ? `[OK]: ${this.kind.go} Again` : '';
    },
    get f() {
      return (this._f = this._f || new Form('.', () => {
        const s = this.kind.set;
        const n = ({ t, k, max, min }) => ({ t: `# of ${t}`.replace(/# of (From|To)/, '$1'), v: () => mono(String(s[k])), menu: () => [], run: () => {
          U.ask(`Number of ${t} [${min}~${max}]`.replace(/Number of (From|To)/, '$1'), [{ t: '', v: s[k] }], (v) => {
          if (!Number.isInteger(v) || v < min || v > max) throw new C.CalcError('Range ERROR');
          s[k] = v;
          if (s.a > s.b) s.b = s.a + 1;
          });
          U.stack.at(-1).one = true;
        } });
        return [n(count('Trials', 'trials', 999)), ...this.kind.ask.map((a) => (a.of ? { t: a.t, v: () => mono(String(s[a.k])), menu: () => a.of.map((v) => ({ t: String(v), on: v === s[a.k], run: () => (s[a.k] = v) })) } : n(a))), this.kind.back && { t: 'Replacement', v: () => mono(s.back ? 'Yes' : 'No'), menu: () => [true, false].map((v) => ({ t: v ? 'Yes' : 'No', on: v === s.back, run: () => (s.back = v) })) }, { button: 'Execute', run: () => U.tab(2) }];
      }));
    },
    form() {
      return this.tab === 1 ? this.f : null;
    },
    choose(i) {
      if (this.tab === 0) ((this.sel = i), U.tab(1));
      else if (this.tab === 1) ((this.f.sel = i), this.f.key('OK', U));
    },
    show(i) {
      if (i === 1) this.f.sel = 0;
      if (i === 2) {
        this.got = [];
        this.bag = null;
        this.roll();
      }
    },
    roll() {
      const { kind } = this,
        s = kind.set;
      for (let i = 0; i < s.trials && this.got.length < 9999; i++) {
        if (kind.one) this.got.push(kind.one(s));
        else if (s.back) this.got.push(any(kind.bag(s)));
        else {
          this.bag = this.bag || kind.bag(s);
          if (!this.bag.length) {
            U.msg('Nothing is left to draw.');
            break;
          }
          this.got.push(this.bag.splice(Math.floor(Math.random() * this.bag.length), 1)[0]);
        }
      }
      this.at = Math.max(0, this.got.length - 5);
    },
    html() {
      if (this.tab === 0) return choices('Probability Sim', Object.entries(SIM).map(([n, k]) => [n, k.art]), this.sel);
      const { kind } = this,
        s = kind.set;
      if (this.tab === 1) {
        this.f.title = Object.keys(SIM)[this.sel];
        this.f.wide = 12;
        return this.f.html();
      }
      const word = typeof kind.word === 'function' ? kind.word(s) : kind.word,
        all = kind.all(s),
        see = Math.min(all.length, 6);
      this.left = Math.max(0, Math.min(this.left || 0, all.length - see));
      const tally = all.map((v) => this.got.filter((g) => g === v).length),
        most = Math.max(1, ...tally),
        step = [1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, 2000, 5000].find((q) => most / q <= 5) || 5000,
        w = 170 / see;
      const rows = list(5, this.at).filter((i) => i < this.got.length);
      const table = `<table class="tbl" style="left:16px;width:144px"><tr><th><u>${kind.go}</u></th><th><u>${word}</u></th></tr>${rows.map((i) => `<tr><td>${mono(String(i + 1), 'sm')}</td><td>${mono(String(this.got[i]), 'sm')}</td></tr>`).join('')}</table><i class="brk end" style="left:14px;width:146px;height:${rows.length * 23.5 + 2}px"></i>`;
      const bars = list(see, this.left).map((i, j) => {
        const h = (112 * tally[i]) / most,
          x = 200 + j * w;
        return `<rect x="${x + w * 0.12}" y="${138 - h}" width="${w * 0.76}" height="${h}" fill="url(#dith)" stroke="#000"/><text x="${x + w / 2}" y="159" text-anchor="middle">${all[i]}</text>`;
      });
      const marks = list(Math.floor(most / step)).map((i) => `<path d="M194 ${138 - (112 * i * step) / most}h5" stroke="#000"/>`);
      return `<div class="sim2">${table}<svg viewBox="0 0 384 168" width="384" height="168" style="position:absolute;inset:0;pointer-events:none;font:17px LCDtext"><defs><pattern id="dith" width="2" height="2" patternUnits="userSpaceOnUse"><rect width="2" height="2" fill="#fff"/><path d="M0 0h1v1H0zM1 1h1v1H1z" fill="#0000ff"/></pattern></defs><path d="M196 6v132.500h180" fill="none" stroke="#000"/>${marks.join('')}${bars.join('')}${this.left + see < all.length ? '<path d="M376 148l7 6-7 6z" fill="#f0f"/>' : ''}${this.left ? '<path d="M194 148l-7 6 7 6z" fill="#f0f"/>' : ''}</svg></div>`;
    },
    key(k) {
      if (this.tab === 0) return walk(k, this.sel, 6, (v) => (this.sel = v), () => U.tab(1));
      if (this.tab === 1) return this.f.key(k, U);
      if (k === 'EXE' || k === 'OK') return this.roll(), true;
      if (k === '↑' || k === '↓') return (this.at = Math.max(0, Math.min(this.got.length - 5, this.at + (k === '↑' ? -1 : 1)))), true;
      if (k === '←' || k === '→k') return (this.left = Math.max(0, this.left + (k === '←' ? -1 : 1))), true;
      return false;
    },
    tools() {
      if (this.tab !== 2) return [];
      return [
        { t: 'Store in List Memory', run: () => {
          C.VARS.List1 = this.got.map((_, i) => C.int(i + 1));
          C.VARS.List2 = this.got.map((g) => C.int(typeof g === 'string' ? g.charCodeAt(0) - 64 : g));
          U.msg('Stored in List 1 and List 2.');
        } },
        { t: 'Clear Results', run: () => this.show(2) },
      ];
    },
  };

  // ---------- Memory ----------
  const art = {
    data: '<svg class="ic" viewBox="0 0 18 18" fill="none" stroke="currentColor" stroke-width="1.400"><path d="M6 1h8l3 3v12H6"/><path d="M1.500 6h8v11h-8zM3.500 8.500h4M3.500 11.500h1M6.500 11.500h1M3.500 14h1M6.500 14h1"/></svg>',
    reset: '<svg class="ic" viewBox="0 0 18 18" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 5h6a4.500 4.500 0 1 1-4.500 5"/><path d="M7 1.500L3.500 5 7 8.500"/></svg>',
    info: '<svg class="ic" viewBox="0 0 18 18" fill="none" stroke="currentColor" stroke-width="1.300"><circle cx="9" cy="9" r="7.500"/><path d="M9 8v5M9 4.500v2" stroke-width="2"/></svg>',
    talk: '<svg class="ic" viewBox="0 0 18 18"><path d="M5 2h12v8H9l-3 2z" fill="#ff9a1f" stroke="currentColor"/><path d="M1 8h9v6H6l-3 2v-2H1z" fill="currentColor"/></svg>',
    globe: '<svg class="ic" viewBox="0 0 18 18" fill="#4aa3ff" stroke="currentColor" stroke-width="1.200"><circle cx="8" cy="10" r="7"/><path d="M1 10h14M8 3c-4 4-4 10 0 14 4-4 4-10 0-14" fill="none"/></svg>',
    sun: '<svg class="ic" viewBox="0 0 18 18"><circle cx="9" cy="9" r="4.500" fill="#ff9a1f" stroke="currentColor"/><path d="M9 0v3M9 15v3M0 9h3M15 9h3M2.600 2.600l2 2M13.400 13.400l2 2M2.600 15.400l2-2M13.400 4.600l2-2" stroke="currentColor" stroke-width="1.600"/></svg>',
    power: '<svg class="ic" viewBox="0 0 18 18" fill="none" stroke="currentColor"><circle cx="9" cy="9" r="7.800" stroke-width="1.300"/><path d="M6 5.500a4.500 4.500 0 1 0 6 0M9 3.500v5.500" stroke-width="1.800"/></svg>',
    cell: '<svg class="ic" viewBox="0 0 18 18"><path d="M6 1h6v2h3v14H3V3h3z" fill="#ff9a1f" stroke="currentColor" stroke-width="1.400"/><path d="M6 6h6v8H6z" fill="currentColor"/></svg>',
  };
  apps.Memory = {
    sel: 0, bare: true, settings: ['numbers'], tabs: ['Main Memory', 'Storage Memory'], tab: 0,
    head() {
      return this.tab ? '4685824 Bytes Free' : `${61440 - 1956 - this.rows().reduce((s, r) => s + r.size, 0)} Bytes Free`;
    },
    rows() {
      const used = Object.keys(C.VARS).filter((n) => C.VARS[n] !== undefined && !(C.isList(C.VARS[n]) && !C.VARS[n].length));
      const group = (n) => (/^List/.test(n) ? n.replace('List', 'LIST ') : /^Mat/.test(n) ? n.replace('Mat', 'MAT ') : /^Vct/.test(n) ? n.replace('Vct', 'VCT ') : 'ALPHA MEM');
      const out = {};
      for (const n of used) (out[group(n)] = out[group(n)] || { t: group(n), names: [], size: group(n) === 'ALPHA MEM' ? 696 : 28 }).names.push(n);
      Object.values(out).forEach((g) => g.t !== 'ALPHA MEM' && (g.size += 12 * C.VARS[g.names[0]].flat().length));
      return Object.values(out).sort((a, b) => (a.t < b.t ? -1 : 1));
    },
    html() {
      if (this.tab) return `<div class="ttl">${mono('SMEM')}</div><div class="fm">No Files</div>`;
      const r = this.rows();
      this.sel = Math.max(0, Math.min(this.sel, r.length - 1));
      return r.length ? lines('Main Memory', r.map((g) => `${art.data}${g.t}<b>:</b><span class="by">${g.size}</span>`), this.sel) : `<div class="ttl">${mono('Main Memory')}</div><div class="fm">No Data</div>`;
    },
    drop(names) {
      names.forEach((n) => delete C.VARS[n]);
    },
    ask() {
      const g = !this.tab && this.rows()[this.sel];
      if (g) U.menu(`Delete ${g.t}?`, [{ t: 'OK', run: () => this.drop(g.names) }, { t: 'Cancel', run() {} }]);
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
      return [{ t: 'Delete', run: () => this.ask() }, { t: 'Delete All', run: () => U.menu('Delete All?', [{ t: 'OK', run: () => this.drop(Object.keys(C.VARS)) }, { t: 'Cancel', run() {} }]) }];
    },
  };

  // ---------- System ----------
  const wipe = (all) => U.menu(all ? 'Initialize All?' : 'Reset Setup Data?', [{ t: 'OK', run: () => {
    try {
      Object.keys(localStorage).filter((k) => k === 'cg100-new' || (all && k.startsWith('cg100-new-'))).forEach((k) => localStorage.removeItem(k));
    } catch {}
    location.reload();
  } }, { t: 'Cancel', run() {} }]);
  const pick = (k, vs, then) => () => vs.map((v) => ({ t: String(v), on: (U.opt[k] ?? vs[0]) === v, run: () => ((U.opt[k] = v), then?.(v)) }));
  const bright = () => (document.getElementById('lcd').style.filter = U.opt.bright ? `brightness(${0.55 + U.opt.bright * 0.09})` : '');
  bright();
  const SYSTEM = [
    ['Reset', 'reset', () => U.menu('Reset', [{ t: 'Setup Data', run: () => wipe(false) }, { t: 'Initialize All', run: () => wipe(true) }])],
    ['Version', 'info', () => U.msg('fx-CG100 emulator made for Areté. It is not made by Casio.', 'Version')],
    ['Language', 'talk', () => U.menu('Language', [{ t: 'English', on: true, run() {} }])],
    ['Country', 'globe', () => U.menu('Country', ['International', 'United Kingdom'].map((c) => ({ t: c, on: U.opt.country === c, run: () => U.country(c) })))],
    ['Display Settings', 'sun', () => U.menu('Brightness', pick('bright', [5, 4, 3, 2, 1], bright)())],
    ['Power Properties', 'power', () => U.menu('Auto Power Off', pick('sleep', ['10 min', '60 min'])())],
    ['Battery Settings', 'cell', () => U.menu('Battery Settings', pick('cells', ['Alkaline batteries', 'Ni-MH batteries'])())],
  ];
  apps.System = {
    sel: 0, bare: true, settings: ['numbers'],
    html() {
      return lines('System Manager', SYSTEM.map(([t, i]) => `${art[i]}${t}<q>›</q>`), this.sel, 7);
    },
    choose(i) {
      this.sel = i;
      SYSTEM[i][2]();
    },
    key(k) {
      return walk(k, this.sel, SYSTEM.length, (v) => (this.sel = v), () => this.choose(this.sel));
    },
  };
})();

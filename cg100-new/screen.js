// Shared parts of the fx-CG100 screen: the maths entry box, menus, forms, grids and graphs.
// The screen is 384 by 216 dots, laid out in 24-dot rows like the real one.
(function () {
  const C = window.CG;
  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
  const clone = (r) => structuredClone(r);
  const isT = (t) => typeof t === 'object';

  // ---------- drawing an entry ----------
  const slots = (t) => (t.k === 'mat' ? t.r.flat() : t.r);
  const WIDE = { '→': '→', '×₁₀': '×<small>10</small>', 'Int÷': 'Int÷' };
  const NAMES = { ...Object.fromEntries(['Vct', 'Mat', 'List'].flatMap((k) => [...'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'Ans', ...Array.from({ length: 26 }, (_, i) => i + 1)].map((n) => [k + n, `${k} ${n}`]))), 'asin(': 'sin⁻¹(', 'acos(': 'cos⁻¹(', 'atan(': 'tan⁻¹(', 'asinh(': 'sinh⁻¹(', 'acosh(': 'cosh⁻¹(', 'atanh(': 'tanh⁻¹(', 'StdDevσ(': 'StdDev_σ(', 'Varianceσ(': 'Variance_σ²(', nPr: 'P', nCr: 'C', '⇨': '▶', ...Object.fromEntries([...'fpnμmkMGTPE'].map((c) => [`⟪${c}⟫`, c])), 'abs(': 'Abs(' };
  const cell = (c, cls = '') => `<b class="${cls || ('²³'.includes(c) ? 'sq' : '')}">${c === ' ' ? '&nbsp;' : esc(c)}</b>`;
  function draw(row, cur, at = '') {
    const here = cur && cur.at === at;
    if (!row.length) return here ? '<u class="slot on"></u>' : at ? '<u class="slot"></u>' : '';
    let out = '';
    const caret = '<i class="caret"></i>';
    const [lo, hi] = cur?.mark?.at === at ? cur.mark.to : [-1, -1]; // the stretch picked with SHIFT 0
    row.forEach((t, i) => {
      if (i === hi) out += '</span>';
      if (here && cur.i === i) out += caret;
      if (i === lo) out += '<span class="cl">';
      if (!isT(t)) {
        if (WIDE[t]) out += `<b class="w">${WIDE[t]}</b>`;
        else {
          const s = NAMES[t] || t;
          for (const c of s) out += cell(c, c === 'x' && s.length === 1 ? 'x' : /[A-Zyrθ]/.test(c) && s.length === 1 ? 'v' : '');
        }
        return;
      }
      const s = (n) => draw(slots(t)[n], cur, `${at}/${i}.${n}`);
      const T = {
        frac: () => `<span class="frac"><span>${s(0)}</span><span>${s(1)}</span></span>`,
        mixed: () => `<span class="mix">${s(0)}<span class="frac"><span>${s(1)}</span><span>${s(2)}</span></span></span>`,
        sqrt: () => `<span class="rad"><svg viewBox="0 0 12 24" preserveAspectRatio="none"><path d="M1 14l3-2 4 11L11.4 1"/></svg><span>${s(0)}</span></span>`,
        cbrt: () => `<sup class="ix">3</sup><span class="rad"><svg viewBox="0 0 12 24" preserveAspectRatio="none"><path d="M1 14l3-2 4 11L11.4 1"/></svg><span>${s(0)}</span></span>`,
        root: () => `<sup class="ix">${s(0)}</sup><span class="rad"><svg viewBox="0 0 12 24" preserveAspectRatio="none"><path d="M1 14l3-2 4 11L11.4 1"/></svg><span>${s(1)}</span></span>`,
        pow: () => `<span class="pow">${s(0)}</span>`,
        logb: () => `<b>l</b><b>o</b><b>g</b><span class="low">${s(0)}</span><b>(</b>${s(1)}<b>)</b>`,
        abs: () => `<span class="bars">${s(0)}</span>`,
        int: () => `<span class="lim"><span>${s(2)}</span><em class="big">∫</em><span>${s(1)}</span></span>${s(0)}<b class="x">d</b><b class="x">x</b>`,
        diff: () => `<span class="frac fix"><span>d</span><span>d<i>x</i></span></span><b>(</b>${s(0)}<b>)</b><span class="at"><b class="x">x</b><b>=</b>${s(1)}</span>`,
        diff2: () => `<span class="frac fix"><span>d²</span><span>d<i>x</i>²</span></span><b>(</b>${s(0)}<b>)</b><span class="at"><b class="x">x</b><b>=</b>${s(1)}</span>`,
        sum: () => `<span class="lim c"><span>${s(2)}</span><em class="sig">Σ</em><span><b class="x">x</b><b>=</b>${s(1)}</span></span><b>(</b>${s(0)}<b>)</b>`,
        mat: () => `<span class="mat" style="grid-template-columns:repeat(${t.r[0].length},auto)">${slots(t).map((_, n) => `<span>${s(n)}</span>`).join('')}</span>`,
      };
      out += T[t.k]();
    });
    if (hi === row.length) out += '</span>';
    if (here && cur.i === row.length) out += caret;
    return out;
  }

  // ---------- the entry box ----------
  const BLANK = { frac: 2, mixed: 3, sqrt: 1, cbrt: 1, root: 2, pow: 1, logb: 2, abs: 1, int: 3, diff: 2, diff2: 2, sum: 3 };
  // the order the cursor walks through a template
  const WALK = { int: [1, 2, 0], sum: [1, 2, 0] };
  class Entry {
    constructor(row = []) {
      this.set(row);
    }
    set(row) {
      this.root = clone(row);
      this.path = [];
      this.i = this.root.length;
      this.past = [];
      this.fresh = false;
      return this;
    }
    get empty() {
      return !this.root.length;
    }
    rowAt(path = this.path) {
      return path.reduce((r, [n, s]) => slots(r[n])[s], this.root);
    }
    get cur() {
      const at = (path) => path.map(([n, s]) => `/${n}.${s}`).join('');
      const m = this.mark && this.picked();
      return { at: at(this.path), i: this.i, mark: m && { at: at(m.path), to: m.to } };
    }
    html(active = true) {
      return draw(this.root, active ? this.cur : null);
    }
    // what lies between the mark and the cursor, widened to whole fractions and powers when they are in different parts
    picked() {
      const a = [...this.mark.path, [this.mark.i]],
        b = [...this.path, [this.i]];
      let d = 0;
      while (d < Math.min(a.length, b.length) - 1 && a[d][0] === b[d][0] && a[d][1] === b[d][1]) d++;
      const ends = [a, b].map((p) => [p[d][0], p[d][0] + (p.length - 1 > d ? 1 : 0)]);
      return { path: this.path.slice(0, d), to: [Math.min(ends[0][0], ends[1][0]), Math.max(ends[0][1], ends[1][1])] };
    }
    take(cut) {
      const { path, to } = this.picked();
      const row = this.rowAt(path),
        got = clone(row.slice(...to));
      if (cut) {
        this.save();
        row.splice(to[0], to[1] - to[0]);
        [this.path, this.i] = [path, to[0]];
      }
      this.mark = null;
      return got;
    }
    save() {
      this.past.push([clone(this.root), clone(this.path), this.i]);
      if (this.past.length > 60) this.past.shift();
    }
    undo() {
      const p = this.past.pop();
      if (p) [this.root, this.path, this.i] = p;
    }
    put(...tokens) {
      this.save();
      this.rowAt().splice(this.i, 0, ...clone(tokens));
      this.i += tokens.length;
    }
    // text such as "NormCD(,)" goes in with the cursor on its first gap
    call(name, commas = 0) {
      this.save();
      const held = this.held();
      this.rowAt().splice(this.i, 0, name, ...held, ...Array(commas).fill(','), ')');
      this.i += 1 + held.length;
    }
    // SHIFT DEL (INS) hands whatever follows the cursor to the next function typed
    held() {
      if (!this.grab) return [];
      this.grab = false;
      const row = this.rowAt();
      let n = 1;
      if (/^[0-9.]$/.test(row[this.i])) while (/^[0-9.]$/.test(row[this.i + n] ?? '')) n++;
      else if (typeof row[this.i] === 'string' && row[this.i].endsWith('(')) n = this.pair(row, this.i) - this.i + 1 || 1;
      return row.splice(this.i, n);
    }
    template(k, rows) {
      this.save();
      const row = this.rowAt(),
        held = this.held();
      const t = { k, r: rows || Array.from({ length: BLANK[k] }, () => []) };
      if (k === 'frac' && !held.length) {
        // whatever is just before the cursor becomes the top of the fraction
        let from = this.i,
          depth = 0;
        while (from > 0) {
          const p = row[from - 1];
          if (p === ')') depth++;
          else if (typeof p === 'string' && p.endsWith('(')) {
            if (!depth) break;
            depth--;
            if (!depth) {
              from--;
              break;
            }
          } else if (!depth && !(isT(p) ? !['frac', 'mixed'].includes(p.k) : /^[0-9.πeiA-Zxrθnt!]$|^Ans$/.test(p))) break;
          from--;
        }
        if (!depth) t.r[0] = row.splice(from, this.i - from);
        if (t.r[0][0] === '(' && t.r[0].at(-1) === ')' && this.pair(t.r[0], 0) === t.r[0].length - 1) t.r[0] = t.r[0].slice(1, -1);
        if (!depth) this.i = from;
      }
      const order = WALK[k] || [0];
      if (held.length) t.r[order[0]] = held;
      row.splice(this.i, 0, t);
      this.path.push([this.i, k === 'frac' && t.r[0].length ? 1 : order[0]]);
      this.i = held.length && k !== 'frac' ? held.length : 0;
    }
    pair(row, open) {
      let d = 0;
      for (let j = open; j < row.length; j++) {
        if (typeof row[j] !== 'string') continue;
        if (row[j].endsWith('(')) d++;
        if (row[j] === ')' && !--d) return j;
      }
      return -1;
    }
    del() {
      const row = this.rowAt();
      this.save();
      if (this.i === 0) {
        if (!this.path.length) return;
        // backspace at the start of a template opens it up, keeping what was typed
        const [n, s] = this.path.at(-1);
        const parent = this.rowAt(this.path.slice(0, -1));
        const all = slots(parent[n]),
          kept = all.flat();
        parent.splice(n, 1, ...kept);
        this.path.pop();
        this.i = n + all.slice(0, s).flat().length; // the cursor stays where it was, after what came before it
        return;
      }
      const t = row[this.i - 1];
      if (isT(t)) {
        const s = slots(t);
        if (s.every((r) => !r.length)) {
          row.splice(--this.i, 1);
          return;
        }
        this.path.push([this.i - 1, s.length - 1]);
        this.i = s.at(-1).length;
        return;
      }
      if (t.endsWith('(')) {
        const c = this.pair(row, this.i - 1);
        if (c > 0) row.splice(c, 1);
        // the commas that came with a function go with it if nothing was filled in
        if (t !== '(') while (row[this.i] === ',') row.splice(this.i, 1);
      }
      row.splice(--this.i, 1);
    }
    step(dir) {
      const row = this.rowAt();
      const next = row[dir > 0 ? this.i : this.i - 1];
      if (isT(next)) {
        const n = slots(next).length,
          order = WALK[next.k] || [...Array(n).keys()];
        const s = dir > 0 ? order[0] : order.at(-1);
        this.path.push([dir > 0 ? this.i : this.i - 1, s]);
        this.i = dir > 0 ? 0 : slots(next)[s].length;
        return true;
      }
      if (next !== undefined) {
        this.i += dir;
        return true;
      }
      if (!this.path.length) return false;
      const [n, s] = this.path.pop();
      const t = this.rowAt()[n],
        all = slots(t),
        order = WALK[t.k] || [...all.keys()];
      const to = order[order.indexOf(s) + dir];
      if (to === undefined) this.i = n + (dir > 0 ? 1 : 0);
      else {
        this.path.push([n, to]);
        this.i = dir > 0 ? 0 : all[to].length;
      }
      return true;
    }
    climb(dir) {
      // up and down inside a template: top and bottom of a fraction, limits, matrix rows
      for (let d = this.path.length - 1; d >= 0; d--) {
        const [n, s] = this.path[d];
        const t = this.rowAt(this.path.slice(0, d))[n];
        let to = null;
        if (t.k === 'mat') to = s + dir * t.r[0].length;
        else {
          const map = { frac: [[null, 1], [0, null]], mixed: [[1, 2], [null, 2], [1, null]], int: [[2, 1], [0, null], [null, 0]], sum: [[2, 1], [0, null], [null, 0]], logb: [[1, null], [null, 0]], root: [[null, 1], [0, null]], pow: [[null, 'out']] }[t.k];
          to = map ? map[s][dir < 0 ? 0 : 1] : null;
        }
        if (to === 'out') {
          this.path = this.path.slice(0, d);
          this.i = n + 1;
          return true;
        }
        if (to !== null && slots(t)[to]) {
          this.path = [...this.path.slice(0, d), [n, to]];
          this.i = Math.min(this.i, slots(t)[to].length);
          return true;
        }
      }
      return false;
    }
    // past either end of the line the cursor comes round to the other. In a table the arrows go to the next cell instead
    wrap(end) {
      if (this.cell || !this.root.length) return false;
      this.home(end);
      return true;
    }
    home(end) {
      this.path = [];
      this.i = end ? this.root.length : 0;
    }
    // Keys that mean the same in every entry box. Returns false for keys the app must handle.
    key(k) {
      if (!BLANK[k] && !/^(√|exp|\^|\(|a?(sin|cos|tan)|ln|log)$/.test(k)) this.grab = false;
      const plain = { '0': 1, '1': 1, '2': 1, '3': 1, '4': 1, '5': 1, '6': 1, '7': 1, '8': 1, '9': 1, '.': 1, '+': 1, '−': 1, '×': 1, '÷': 1, ')': 1, ',': 1, 'π': 1, i: 1, 'x': 1, '∠': 1, '!': 1, '=': 1, '[': 1, ']': 1, ':': 1, '→': 1, 'θ': 1, '°': 1, Ans: 1, '<': 1, '>': 1, '≤': 1, '≥': 1, e: 1, r: 1, n: 1 };
      if (plain[k] || /^[A-Z]$/.test(k)) return this.put(k), true;
      if (k === 'INS') return (this.grab = this.i < this.rowAt().length), true;
      if (k === '(') return this.call('('), true;
      if (['sin', 'cos', 'tan', 'asin', 'acos', 'atan', 'ln', 'log'].includes(k)) return this.call(k + '('), true;
      if (k === 'x²') return this.put({ k: 'pow', r: [['2']] }), true;
      if (k === '^') return this.template('pow'), true;
      if (k === 'exp') {
        this.put('e');
        return this.template('pow'), true;
      }
      if (k === '×10') {
        if (C.S.x10 === 'Power') this.put('×', '1', '0');
        else this.put('×₁₀');
        if (C.S.x10 !== 'Line') this.template('pow');
        return true;
      }
      if (k === '√') return this.template('sqrt'), true;
      if (BLANK[k]) return this.template(k), true;
      if (k === 'DEL') return this.del(), true;
      if (k === '←') return this.step(-1) || this.wrap(true);
      if (k === '→k') return this.step(1) || this.wrap(false);
      if (k === '↑') return this.climb(-1);
      if (k === '↓') return this.climb(1);
      return false;
    }
    value(env) {
      return C.evaluate(this.root, env);
    }
  }
  // A closing bracket typed straight before one the calculator already added steps over it
  const put = Entry.prototype.put;
  Entry.prototype.put = function (...t) {
    if (t.length === 1 && t[0] === ')' && this.rowAt()[this.i] === ')') this.i++;
    else if (t.length === 1 && t[0] === ',' && this.rowAt()[this.i] === ',') this.i++;
    else put.apply(this, t);
  };

  // ---------- text ----------
  const mono = (s, cls = '') => `<span class="mono ${cls}">${(String(s).match(/.\u0304?/gu) || []).map((c) => (c === ' ' ? '<b>&nbsp;</b>' : c[1] === '\u0304' ? `<b class="ov">${c[0]}</b>` : cell(c))).join('')}</span>`;
  const maths = (row, cls = '') => `<span class="mono ${cls}">${draw(row)}</span>`;
  const value = (v, mode) => (v === null || v === undefined ? '' : maths(C.show(C.isNum(v) ? v : typeof v === 'number' ? C.num(v) : v, mode)));
  const dec = (x) => (Number.isNaN(x) ? '-----' : C.text(C.decimalRow(x)));

  // ---------- menus ----------
  // items: {t: label, h: html, sub: items | function, run: function, on: ticked, right: text}
  class Menu {
    constructor(title, items, opt = {}) {
      Object.assign(this, { title, items: items.filter(Boolean), top: 0, ...opt });
      this.sel = Math.max(0, opt.sel ?? this.items.findIndex((i) => i.on));
      this.show();
    }
    show() {
      const rows = this.rows();
      if (this.sel < this.top) this.top = this.sel;
      if (this.sel >= this.top + rows) this.top = this.sel - rows + 1;
    }
    rows() {
      return Math.min(5, this.items.length);
    }
    html() {
      const n = this.rows(),
        ticks = this.items.some((i) => 'on' in i),
        many = this.items.length > n;
      return `<div class="pop ${this.title.endsWith(':') ? 'q' : /^(Sett|Cata)/.test(this.title) ? 'tall' : ''}"><h4>${esc(this.title)}</h4>${this.items
        .slice(this.top, this.top + n)
        .map((it, j) => {
          const i = this.top + j;
          const label = '123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'[i];
          return `<div class="it ${i === this.sel ? 'sel' : ''}" data-pick="${i}">${ticks ? `<s>${it.on ? '✓' : ''}</s>` : ''}${label ? `<em>${label}</em>` : ''}<span>${it.h || esc(it.t)}</span>${it.icon ? `<q>${it.icon}</q>` : ''}${it.val !== undefined ? `<q class="val">${it.val}</q>` : it.right ? `<q>${esc(it.right)}</q>` : ''}${it.tog === undefined ? '' : `<q class="tog ${it.tog ? 'on' : ''}"></q>`}${it.sub ? '<q class="go2">›</q>' : ''}</div>`;
        })
        .join('')}${many ? `<div class="bar" style="top:${28 + ((n * 24.4 - 4) * this.top) / this.items.length}px;height:${Math.max(14, (n * 24.4 * n) / this.items.length)}px"></div>` : ''}</div>`;
    }
    move(d) {
      const n = this.items.length;
      this.sel = Math.abs(d) > 1 ? Math.min(n - 1, Math.max(0, this.sel + d)) : (this.sel + d + n) % n;
      this.show();
    }
    letter(k) {
      const i = '123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'.indexOf(k);
      return k.length === 1 && i >= 0 && i < this.items.length ? i : -1;
    }
  }
  // A box asking for one or more numbers
  class Ask {
    constructor(title, fields, done) {
      this.title = title;
      this.fields = fields.map((f) => ({ ...f, e: new Entry(), v: f.v }));
      this.done = done;
      this.sel = 0;
    }
    html() {
      if (this.one) {
        const f = this.fields[0];
        return `<div class="pop ask one"><h4>${esc(this.title)}</h4><div class="line"><span class="mono">${f.e.empty && f.v !== undefined ? draw(C.show(C.recover(f.v), 'std')) : f.e.html()}</span></div></div>`;
      }
      return `<div class="pop ask"><h4>${esc(this.title)}</h4>${this.fields.map((f, i) => `<div class="it ${i === this.sel ? 'sel' : ''}" data-pick="${i}"><span>${esc(f.t)}</span><span class="val">${i === this.sel && !f.e.empty ? `<span class="mono sm">${f.e.html()}</span>` : f.row ? maths(f.row, 'sm') : f.v === undefined ? '' : maths(typeof f.v === 'string' ? [...f.v] : C.show(C.isNum(f.v) ? f.v : C.recover(f.v), 'std'), 'sm')}</span></div>`).join('')}<div class="ok ${this.sel === this.fields.length ? 'sel' : ''}" data-pick="${this.fields.length}">OK</div></div>`;
    }
    commit() {
      const f = this.fields[this.sel];
      if (f && !f.e.empty) {
        f.v = f.raw ? f.e.root : f.e.value();
        if (f.raw) f.row = f.e.root;
        else if (!C.isNum(f.v) || !f.v.real) throw new C.CalcError('Argument ERROR');
        f.e = new Entry();
      }
    }
    finish() {
      this.commit();
      return this.done(...this.fields.map((f) => (f.raw ? f.v : C.isNum(f.v) ? f.v.f : f.v)));
    }
  }

  // ---------- forms: the "Label :value" Setup screens ----------
  // rows: {t, v: () => html, num: {get, set}, menu: () => items, button, run}
  class Form {
    constructor(title, rows) {
      this.title = title;
      this.make = rows;
      this.sel = 0;
      this.top = 0;
      this.e = null;
    }
    get rows() {
      return this.make().filter(Boolean);
    }
    html(space = 6) {
      const all = this.rows,
        fix = this.fix || 0, // rows at the top that never scroll away
        rows = all.slice(fix),
        n = (this.title ? space : space + 1) - fix;
      this.sel = Math.min(this.sel, all.length - 1);
      const at = this.sel - fix;
      if (at >= 0 && at < this.top) this.top = at;
      if (at >= this.top + n) this.top = at - n + 1;
      this.top = Math.max(0, Math.min(this.top, rows.length - n));
      const row = (r, i) => {
        const on = i === this.sel;
        if (r.button) return `<div class="fr ${on ? 'press' : ''}" data-row="${i}"><button tabindex="-1" class="go">${esc(r.button)}</button></div>`;
        const v = r.v || r.num ? `<b class="col">:</b><span class="fv">${on && this.e ? `<span class="mono">${this.e.html()}</span>` : r.num ? (r.num.text ? maths(r.num.get()) : value(r.num.get(), 'dec')) : r.v()}</span>` : '';
        const arrow = (r.menu || r.run) && (on || r.head || r.open || !this.quiet);
        return `<div class="fr ${r.head ? 'head' : ''} ${on ? 'sel' : ''}" data-row="${i}">${mono(v ? r.t.padEnd((r.wide || this.wide || 9) + (r.t.match(/\u0304/g) || []).length) : r.t)}${v}${arrow ? '<q class="go2">›</q>' : ''}</div>`;
      };
      const px = 24 * (fix + (this.title ? 1 : 0)), h = 24 * n;
      return `${this.title ? `<div class="ttl">${mono(this.title)}</div>` : ''}<div class="form">${all.slice(0, fix).map(row).join('')}${rows
        .slice(this.top, this.top + n)
        .map((r, j) => row(r, fix + this.top + j))
        .join('')}</div>${rows.length > n ? `<div class="bar" style="top:${px + 2 + (h * this.top) / rows.length}px;height:${(h * n) / rows.length - 4}px"></div>` : ''}`;
    }
    commit() {
      const r = this.rows[this.sel];
      if (this.e && r.num) {
        const v = this.e.empty ? null : r.num.text ? this.e.root : this.e.value();
        if (v && !r.num.text && (!C.isNum(v) || !v.real)) throw new C.CalcError('Argument ERROR');
        if (v) r.num.set(v);
      }
      this.e = null;
    }
    key(k, ui) {
      const rows = this.rows,
        r = rows[this.sel];
      if (k === '↑' || k === '↓') {
        if (this.e && this.e.key(k)) return true;
        this.commit();
        this.sel = (this.sel + (k === '↑' ? -1 : 1) + rows.length) % rows.length;
        return true;
      }
      if (k === 'EXE' || k === 'OK') {
        if (this.e) {
          this.commit();
          this.sel = Math.min(this.rows.length - 1, this.sel + 1);
        } else if (r.run) r.run();
        else if (r.menu) ui.open(new Menu(r.ask || r.t.trim() + ':', r.menu()));
        else if (r.num) this.sel = Math.min(rows.length - 1, this.sel + 1);
        return true;
      }
      if (k === 'AC' || k === 'Back') {
        if (!this.e) return false;
        this.e = null;
        return true;
      }
      if (r.num) {
        if (!this.e) {
          if (k === '←' || k === 'DEL') return false;
          this.e = new Entry(k === '→k' ? (r.num.text ? r.num.get() : C.show(r.num.get(), 'std')) : []);
          if (k === '→k') return this.e.home(), true;
          if (!this.e.key(k)) return (this.e = null), false;
          return true;
        }
        this.e.key(k);
        return true;
      }
      if (r.menu && r.run && k === '→k') return r.run(), true;
      if (r.menu && k === '→k') return ui.open(new Menu(r.ask || r.t.trim() + ':', r.menu())), true;
      return false;
    }
  }

  // ---------- grids: lists, matrices, coefficients, tables ----------
  // opt: {cols, rows, head(c), side(r), get(r,c), set(r,c,num), width, read, corner, cls}
  class Grid {
    constructor(opt) {
      Object.assign(this, { r: 0, c: 0, top: 0, left: 0, e: null, side: (r) => r + 1, sideW: 32 }, opt);
    }
    val(p) {
      return typeof p === 'function' ? p() : p;
    }
    html(space = 7, foot = true) {
      const R = this.val(this.rows),
        K = this.val(this.cols),
        see = this.tbl ? Math.min(K, 4) : Math.min(K, Math.max(1, Math.floor((378 - this.sideW) / (this.width || 84)))),
        lines = this.tbl ? Math.min(4, space) : space - (this.head ? 1 : 0) - (this.sub ? 1 : 0) - (foot ? 1 : 0);
      this.r = Math.max(0, Math.min(this.r, R - 1));
      this.c = Math.max(0, Math.min(this.c, K - 1));
      if (this.r < this.top) this.top = this.r;
      if (this.r >= this.top + lines) this.top = this.r - lines + 1;
      if (this.c < this.left) this.left = this.c;
      if (this.c >= this.left + see) this.left = this.c - see + 1;
      const cs = Array.from({ length: Math.min(see, K - this.left) }, (_, i) => this.left + i),
        rs = Array.from({ length: Math.min(lines, R - this.top) }, (_, i) => this.top + i);
      const w = this.width || Math.floor((378 - this.sideW) / cs.length);
      const at = this.get(this.r, this.c);
      if (this.tbl) return this.table(cs, rs, at, R);
      const cells = (r) =>
        cs.map((c) => {
          const v = this.get(r, c),
            on = r === this.r && c === this.c;
          return `<td class="${on ? 'sel' : ''}" data-cell="${r},${c}" style="width:${w}px">${v === null || v === undefined ? '' : `<span class="mono sm">${typeof v === 'string' ? esc(v) : short(v, Math.floor((w - 7) / 11.5))}</span>`}</td>`;
        });
      return `<table class="grid ${this.cls || ''}" style="width:${w * cs.length + this.sideW}px">${this.head ? `<tr class="hd"><th style="width:${this.sideW}px">${this.corner || ''}</th>${cs.map((c) => `<th class="${c === this.c ? 'on' : ''}">${this.head(c)}</th>`).join('')}</tr>` : ''}${this.sub ? `<tr class="hd"><th>SUB</th>${cs.map((c) => `<th>${esc(this.sub(c))}</th>`).join('')}</tr>` : ''}${rs.map((r) => `<tr><th class="${r === this.r ? 'on' : ''}" style="width:${this.sideW}px">${this.side(r)}</th>${cells(r).join('')}</tr>`).join('')}</table>${foot ? this.foot(at) : ''}`;
    }
    foot(at = this.get(this.r, this.c)) {
      return `<div class="foot">${this.e ? `<span class="mono">${this.e.html()}</span>` : at === null || at === undefined || typeof at === 'string' ? '' : value(at, this.mode)}</div>`;
    }
    // headings over blue lines, four rows of 21 dots between brackets
    table(cs, rs, at, R) {
      const n = cs.length,
        w = n > 3 ? 74 : 72,
        left = n > 3 ? 24 : 48,
        across = n * w + (n - 1) * 12;
      const cell = (r, c) => {
        const v = this.get(r, c),
          on = r === this.r && c === this.c;
        return `<span class="pbox ${on ? 'on' : ''}" data-cell="${r},${c}" style="width:${w}px;${on ? '' : `color:${this.hue?.(c) || '#000'}`}">${v === null || v === undefined ? '' : `<span class="mono sm">${typeof v === 'string' ? esc(v) : short(v, 6)}</span>`}</span>`;
      };
      return `<div class="tbl2"><div class="hd" style="left:${left}px">${cs.map((c) => `<span style="width:${w}px;color:${this.hue?.(c) || '#000'}">${this.head(c)}</span>`).join('')}</div>${rs.map((r, j) => `<div class="rw" style="left:${left}px;top:${51 + 24 * j}px">${cs.map((c) => cell(r, c)).join('')}</div>`).join('')}<i class="brk blue ${rs.at(-1) === R - 1 ? 'end' : ''}" style="top:54px;left:${left - 12}px;width:${across + 22}px;height:${rs.length * 24 - 10}px"></i></div>${this.foot(at)}`;
    }
    commit() {
      if (!this.e) return;
      const v = this.e.empty ? null : this.e.value();
      this.e = null;
      if (v) this.set(this.r, this.c, v);
    }
    key(k) {
      const R = this.val(this.rows),
        K = this.val(this.cols);
      if (k === 'EXE' || k === 'OK') {
        if (!this.e) {
          if (k === 'OK' && this.set && this.get(this.r, this.c)) this.e = new Entry(C.show(this.get(this.r, this.c)));
          else return false;
          return true;
        }
        this.commit();
        if (this.across) {
          if (++this.c >= K) ((this.c = 0), (this.r = (this.r + 1) % R));
        } else this.r = Math.min(this.val(this.rows) - 1, this.r + 1);
        return true;
      }
      if (this.e) {
        if (k === 'AC' || k === 'Back') return (this.e = null), true;
        this.e.cell = true;
        if (this.e.key(k)) return true;
        if (['↑', '↓', '←', '→k'].includes(k)) this.commit();
      }
      const d = { '↑': [-1, 0], '↓': [1, 0], '←': [0, -1], '→k': [0, 1], PageUp: [-5, 0], PageDown: [5, 0] }[k];
      if (d) {
        this.r = Math.max(0, Math.min(R - 1, this.r + d[0]));
        this.c = Math.max(0, Math.min(K - 1, this.c + d[1]));
        return true;
      }
      if (k === 'DEL' && this.drop) return this.drop(this.r, this.c), true;
      if (this.set && !['AC', 'Back', 'DEL'].includes(k)) {
        const e = new Entry();
        if (e.key(k)) return (this.e = e), true;
      }
      return false;
    }
  }
  // a number squeezed into a cell; the full value shows at the foot of the screen
  function short(v, room) {
    if (!C.isNum(v)) return esc(v);
    if (Number.isNaN(v.f)) return 'ERROR';
    const row = C.show(v);
    const plain = C.text(row);
    if (!/[|(^/⌟√π]/.test(plain) && [...plain].length <= room) return esc(plain);
    for (let w = 10; w > 1; w--) {
      // digits that do not fit are cut off, not rounded, as in the real cells
      const m = 10 ** (w - 1 - Math.floor(Math.log10(Math.abs(v.f) || 1))),
        cut = v.real && w < 10 && Number.isFinite(m) ? Math.trunc(+(v.f * m).toPrecision(14)) / m : v.f;
      const s = C.text(C.decimalRow(cut, 'Norm2', w)).replace('×10^', '\u1d07');
      if ([...s].length <= room) return esc(s);
    }
    return esc(C.text(C.decimalRow(v.f, 'Norm2', 2)).replace('×10^', '\u1d07'));
  }

  // ---------- graphs ----------
  const PEN = { Black: '#000', Blue: '#0000ff', Red: '#ff0000', Magenta: '#ff00ff', Green: '#00ff00', Cyan: '#00e0f0', Yellow: '#f0d800' };
  class Graph {
    constructor(win = {}) {
      this.w = { xmin: -6.3, xmax: 6.3, xs: 1, ymin: -3.1, ymax: 3.1, ys: 1, t0: 0, t1: 2 * Math.PI, dt: Math.PI / 100, ...win };
      this.H = 192;
      this.saved = null;
      this.grid = 'Line';
      this.axes = 'Scale';
      this.sketch = [];
    }
    X(x) {
      return 3.5 + ((x - this.w.xmin) / (this.w.xmax - this.w.xmin)) * 378;
    }
    Y(y) {
      return 3.5 + ((this.w.ymax - y) / (this.w.ymax - this.w.ymin)) * (this.H - 6);
    }
    // back from a column or row of dots to x and y
    toX(i) {
      return this.w.xmin + ((i - 3) / 378) * (this.w.xmax - this.w.xmin);
    }
    toY(j) {
      return this.w.ymax - ((j - 3) / (this.H - 6)) * (this.w.ymax - this.w.ymin);
    }
    // graphs leave three dots clear around the edge of the screen
    inside(draw) {
      const g = this.g;
      g.save();
      g.beginPath();
      g.rect(3, 3, 379, this.H - 5);
      g.clip();
      draw();
      g.restore();
    }
    zoom(f, cx = (this.w.xmin + this.w.xmax) / 2, cy = (this.w.ymin + this.w.ymax) / 2) {
      this.saved = { ...this.w };
      const w = this.w,
        hx = ((w.xmax - w.xmin) / 2) * f,
        hy = ((w.ymax - w.ymin) / 2) * f;
      Object.assign(w, { xmin: cx - hx, xmax: cx + hx, ymin: cy - hy, ymax: cy + hy });
    }
    pan(dx, dy) {
      const w = this.w,
        sx = (w.xmax - w.xmin) * dx,
        sy = (w.ymax - w.ymin) * dy;
      Object.assign(w, { xmin: w.xmin + sx, xmax: w.xmax + sx, ymin: w.ymin + sy, ymax: w.ymax + sy });
    }
    // Everything is drawn on a sheet of 384 dots across, one square for each dot of the LCD, then copied up three times
    // as big. Nothing is smoothed, so curves climb in steps as they do on the real one.
    begin(H = this.H) {
      this.H = H;
      const cv = (this.sheet = this.sheet || document.createElement('canvas'));
      cv.width = 384;
      cv.height = H;
      const g = (this.g = cv.getContext('2d'));
      g.fillStyle = '#fbfcfa';
      g.fillRect(0, 0, 384, H);
      this.frame();
      return g;
    }
    end(cv) {
      cv.width = 384 * 3;
      cv.height = this.H * 3;
      const g = cv.getContext('2d');
      g.imageSmoothingEnabled = false;
      g.drawImage(this.sheet, 0, 0, cv.width, cv.height);
    }
    marks(lo, hi, s) {
      if (!(s > 0)) return [];
      while ((hi - lo) / s > 60) s *= 5;
      const out = [];
      for (let k = Math.ceil(lo / s - 1e-9); k * s <= hi + 1e-9 * s; k++) out.push(k ? Number((k * s).toPrecision(12)) : 0);
      return out;
    }
    // one press of a square pen, w dots wide
    press(x, y, w) {
      this.g.fillRect(Math.floor(x - w / 2 + 0.5), Math.floor(y - w / 2 + 0.5), w, w);
    }
    stretch(x1, y1, x2, y2, w, dash) {
      const n = Math.max(1, Math.round(Math.max(Math.abs(x2 - x1), Math.abs(y2 - y1))));
      for (let i = 0; i <= n; i++) if (!dash || (this.beat = (this.beat || 0) + 1) % dash < (dash === 3 ? 1 : dash / 2)) this.press(x1 + ((x2 - x1) * i) / n, y1 + ((y2 - y1) * i) / n, w);
    }
    line(x1, y1, x2, y2, c, w = 1, dash = 0) {
      w = Math.max(1, Math.round(w));
      this.g.fillStyle = c;
      this.stretch(x1, y1, x2, y2, w, dash);
    }
    // a box: filled with a colour or a pattern, with an edge one dot wide
    box(x, y, w, h, fill, edge) {
      const g = this.g,
        [a, b, c, d] = [x, y, x + w, y + h].map(Math.round);
      if (fill) (g.fillStyle = fill), g.fillRect(a, b, c - a, d - b);
      if (!edge) return;
      g.fillStyle = edge;
      g.fillRect(a, b, c - a + 1, 1);
      g.fillRect(a, d, c - a + 1, 1);
      g.fillRect(a, b, 1, d - b + 1);
      g.fillRect(c, b, 1, d - b + 1);
    }
    frame() {
      const { w, H, g } = this;
      const xs = this.marks(w.xmin, w.xmax, w.xs),
        ys = this.marks(w.ymin, w.ymax, w.ys);
      if (this.grid === 'Line') {
        const dot = (v) => Math.floor(v) + 0.5; // lines fall on whole screen dots, as on the real LCD
        xs.forEach((x) => this.line(dot(this.X(x)), 3, dot(this.X(x)), H - 3, '#4ff3ff', 1));
        if (this.noY !== true) ys.forEach((y) => this.line(3, dot(this.Y(y)), 381, dot(this.Y(y)), '#4ff3ff', 1));
      } else if (this.grid === 'On') xs.forEach((x) => ys.forEach((y) => ((g.fillStyle = '#19a7b5'), g.fillRect(Math.floor(this.X(x)), Math.floor(this.Y(y)), 1, 1))));
      if (this.axes === 'Off') return;
      const x0 = this.X(0),
        y0 = this.Y(0);
      const [ax, ay] = [Math.floor(x0), Math.floor(y0)],
        [hasX, hasY] = [y0 >= 3 && y0 < H - 2, x0 >= 3 && x0 < 382],
        ink = '#000';
      g.fillStyle = ink;
      if (hasX) g.fillRect(3, ay, 379, 1);
      if (hasY) g.fillRect(ax, 3, 1, H - 5);
      if (this.axes !== 'Scale') return;
      const lab = (v) => String(Number(v.toPrecision(5)));
      let end = -99;
      for (const x of xs) {
        const p = Math.floor(this.X(x)),
          t = lab(x);
        g.fillStyle = ink;
        g.fillRect(p, hasX ? ay - 3 : H - 5, 1, 3);
        if (!hasX || !x) continue;
        const wide = this.wide(t, 'fine'),
          at = Math.round(p - wide / 2);
        if (at < end + 3 || at < 0 || at + wide > 384) continue;
        this.text(t, at, Math.min(H - 1, ay + 12), ink, 'left', 'fine');
        end = at + wide;
      }
      // an axis outside the window leaves small marks on the edge and no numbers
      let last = 1e9;
      for (const y of this.noY === true ? [] : ys) {
        const p = Math.floor(this.Y(y));
        g.fillStyle = ink;
        g.fillRect(hasY ? ax + 1 : 3, p, 3, 1);
        if (!hasY || this.noY || !y || last - p < 11 || p > H - 5) continue;
        const wide = this.wide(lab(y), 'fine');
        this.text(lab(y), Math.max(0, ax - 1 - wide), p + 5, ink, 'left', 'fine');
        last = p;
      }
      if (hasX && hasY && ax > 12 && ay < H - 6) this.text('O', ax - 13, Math.min(H - 1, ay + 18), ink);
      this.text('x', 372, hasX && ay > 14 ? ay - 4 : H - 9, ink, 'left', 'curly');
      if (!this.noY && !this.bare) this.text('y', hasY && ax < 368 ? ax + 4 : 6, 11, ink, 'left', 'curly');
    }
    // the real LCD shades an area with a chequerboard of single dots
    dither(color) {
      const c = document.createElement('canvas');
      c.width = c.height = 2;
      const q = c.getContext('2d');
      q.fillStyle = color;
      q.fillRect(0, 0, 1, 1);
      q.fillRect(1, 1, 1, 1);
      return this.g.createPattern(c, 'repeat');
    }
    path(points, color, width = 3, dash = 0) {
      this.beat = 0;
      const w = Math.max(1, Math.round(width));
      let pen = null;
      this.inside(() => {
        this.g.fillStyle = color;
        points.forEach((p, i) => {
          if (!p) return (pen = null);
          const q = [p[0], Math.max(-500, Math.min(700, p[1]))];
          if (!pen) return this.press(...(pen = q), w);
          if (Math.max(Math.abs(q[0] - pen[0]), Math.abs(q[1] - pen[1])) < 1 && points[i + 1]) return;
          this.stretch(...pen, ...q, w, dash);
          pen = q;
        });
      });
    }
    // y = f(x) as screen points, lifting the pen where the curve breaks
    curve(f, lo = -Infinity, hi = Infinity) {
      const { w } = this,
        out = [],
        a = Math.max(w.xmin, lo),
        b = Math.min(w.xmax, hi),
        n = Math.max(2, Math.ceil(((b - a) / (w.xmax - w.xmin)) * 768)),
        tall = w.ymax - w.ymin;
      let px, py;
      for (let i = 0; i <= n; i++) {
        const x = a + ((b - a) * i) / n,
          y = f(x);
        if (!Number.isFinite(y)) {
          if (Number.isFinite(py)) this.edge(f, px, x, out);
          out.push(null);
        } else {
          if (i && !Number.isFinite(py)) this.edge(f, x, px, out);
          else if (i && Math.abs(y - py) > tall / 4) {
            let [l, yl, r, yr] = [px, py, x, y];
            for (let k = 0; k < 30; k++) {
              const m = (l + r) / 2,
                ym = f(m);
              if (!Number.isFinite(ym)) break;
              if (Math.abs(ym - yl) > Math.abs(yr - ym)) [r, yr] = [m, ym];
              else [l, yl] = [m, ym];
            }
            if (Math.abs(yr - yl) > Math.abs(y - py) * 0.4) out.push([this.X(l), this.Y(yl)], null, [this.X(r), this.Y(yr)]);
          }
          out.push([this.X(x), this.Y(y)]);
        }
        [px, py] = [x, y];
      }
      return out;
    }
    // walk a curve right up to where it stops existing, so √x starts on the axis
    edge(f, good, bad, out) {
      for (let k = 0; k < 40; k++) {
        const m = (good + bad) / 2;
        if (Number.isFinite(f(m))) good = m;
        else bad = m;
      }
      const y = f(good);
      if (Number.isFinite(y)) out.push([this.X(good), this.Y(y)]);
    }
    shade(f, g2, a, b, color) {
      const { w, g } = this;
      g.fillStyle = this.dither(color);
      for (let i = Math.max(3, Math.floor(this.X(a))); i <= Math.min(381, Math.floor(this.X(b))); i++) {
        const x = Math.min(b, Math.max(a, this.toX(i))),
          [p, q] = [this.Y(f(x)), this.Y(g2(x))].map((v) => Math.floor(Math.max(3, Math.min(this.H - 2, v))));
        g.fillRect(i, Math.min(p, q), 1, Math.abs(p - q));
      }
    }
    // the marks, dot by dot: # ink, o white
    dot(x, y, c = '#e0201b', kind = 'dot') {
      const g = this.g,
        shape = SHAPES[kind],
        n = shape.length >> 1,
        [p, q] = [Math.floor(this.X(x)), Math.floor(this.Y(y))];
      shape.forEach((row, j) => [...row].forEach((t, i) => {
        if (t === ' ') return;
        g.fillStyle = t === '#' ? c : '#fbfcfa';
        g.fillRect(p + i - n, q + j - n, 1, 1);
      }));
    }
    // kind: nothing, 'big' (spaced out), 'fine' (the small numbers), 'curly' (an equation or a letter)
    letters(s, kind) {
      const g = this.g,
        out = [];
      let at = 0;
      for (const c of kind === 'curly' ? s : [s]) {
        const curly = kind === 'curly' && 'xyr'.includes(c);
        const font = `17px ${curly ? 'LCDxs, ' : kind === 'fine' ? 'LCDfine, ' : ''}LCDtext, sans-serif`;
        g.font = font;
        g.letterSpacing = kind === 'big' ? '1px' : '0px';
        out.push([c, at, font]);
        at += Math.round(g.measureText(c).width);
      }
      return [out, at];
    }
    wide(s, kind) {
      return this.letters(s, kind)[1];
    }
    text(s, x, y, c = '#000', align = 'left', kind = '') {
      const g = this.g,
        [parts, wide] = this.letters(s, kind);
      const left = Math.round(align === 'right' ? x - wide : align === 'center' ? x - wide / 2 : x);
      g.textAlign = 'left';
      const put = (dx, dy) => parts.forEach(([t, at, font]) => ((g.font = font), g.fillText(t, left + at + dx, Math.round(y) + dy)));
      // letters keep one clear dot around them
      g.fillStyle = '#fbfcfa';
      for (const [dx, dy] of [[-1, 0], [1, 0], [0, -1], [0, 1]]) put(dx, dy);
      g.fillStyle = c;
      put(0, 0);
      g.letterSpacing = '0px';
    }
  }
  const SHAPES = (() => {
    // the outline of an open cross, two dots thick, straight or turned
    const cross = (turn) => Array.from({ length: 19 }, (_, j) => Array.from({ length: 19 }, (_, i) => {
      let [a, b] = [i - 9, j - 9];
      if (turn) [a, b] = [(a + b) * 0.7071, (a - b) * 0.7071];
      [a, b] = [Math.abs(a), Math.abs(b)];
      const inside = (long, half) => (a <= long && b <= half) || (b <= long && a <= half);
      if (turn) return !inside(9.4, 3.6) ? ' ' : !inside(7.6, 1.9) ? '#' : 'o';
      return a + b <= 2 && a * b <= 1 && !(a === 1 && b === 1 && 0) ? '#' : !inside(9, 3) ? ' ' : inside(7, 1) ? 'o' : '#';
    }).join(''));
    const full = (n) => Array(n).fill('#'.repeat(n));
    return {
      dot: ['  #####  ', ' ####### ', ...Array(5).fill('#########'), ' ####### ', '  #####  '],
      square: ['#########', '#########', ...Array(5).fill('##     ##'), '#########', '#########'],
      full: full(7), plus: cross(false), big: cross(true),
    };
  })();
  const niceStep = (span, n = 8) => {
    const r = span / n,
      p = 10 ** Math.floor(Math.log10(r)),
      m = r / p;
    return (m < 1.5 ? 1 : m < 3.5 ? 2 : m < 7.5 ? 5 : 10) * p;
  };

  window.CGS = { esc, clone, draw, slots, Entry, mono, maths, value, dec, Menu, Ask, Form, Grid, Graph, PEN, niceStep, short };
})();

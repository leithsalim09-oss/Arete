// Shared parts of the fx-CG100 screen: the maths entry box, menus, forms, grids and graphs.
// The screen is 384 by 216 dots, laid out in 24-dot rows like the real one.
(function () {
  const C = window.CG;
  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
  const clone = (r) => structuredClone(r);
  const isT = (t) => typeof t === 'object';

  // ---------- drawing an entry ----------
  const INK = ['#1b1bd6', '#e0301e', '#0a8a3a', '#a01fb0'];
  const slots = (t) => (t.k === 'mat' ? t.r.flat() : t.r);
  const WIDE = { '→': '→', '×₁₀': '×<small>10</small>', 'Int÷': 'Int÷' };
  const NAMES = { 'asin(': 'sin⁻¹(', 'acos(': 'cos⁻¹(', 'atan(': 'tan⁻¹(', 'asinh(': 'sinh⁻¹(', 'acosh(': 'cosh⁻¹(', 'atanh(': 'tanh⁻¹(', 'StdDevσ(': 'StdDev_σ(', 'Varianceσ(': 'Variance_σ²(', nPr: 'P', nCr: 'C', '⇨': '▶', ...Object.fromEntries([...'fpnμmkMGTPE'].map((c) => [`⟪${c}⟫`, c])), 'abs(': 'Abs(' };
  const cell = (c, cls = '') => `<b class="${cls}">${esc(c)}</b>`;
  function draw(row, cur, at = '', depth = 0) {
    const here = cur && cur.at === at;
    if (!row.length) return here ? '<u class="slot on"></u>' : at ? '<u class="slot"></u>' : '';
    let out = '',
      d = depth;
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
          const last = s.at(-1);
          for (const c of s.slice(0, s.length - ('()[]{}'.includes(last) && !/^\[./.test(s) ? 1 : 0))) out += cell(c, c === 'x' && s.length === 1 ? 'x' : /[A-Zyrθ]/.test(c) && s.length === 1 ? 'v' : '');
          if (/^\[./.test(s));
          else if ('([{'.includes(last)) out += `<b style="color:${INK[d++ % 4]}">${last}</b>`;
          else if (')]}'.includes(last)) out += `<b style="color:${INK[Math.max(depth, --d) % 4]}">${last}</b>`;
          if (d < depth) d = depth;
        }
        return;
      }
      const s = (n) => draw(slots(t)[n], cur, `${at}/${i}.${n}`, d);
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
        const [n] = this.path.at(-1);
        const parent = this.rowAt(this.path.slice(0, -1));
        const kept = slots(parent[n]).flat();
        parent.splice(n, 1, ...kept);
        this.path.pop();
        this.i = n;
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
      if (k === '←') return this.step(-1);
      if (k === '→k') return this.step(1);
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
          return `<div class="it ${i === this.sel ? 'sel' : ''}" data-pick="${i}">${ticks ? `<s>${it.on ? '✓' : ''}</s>` : ''}${label ? `<em>${label}</em>` : ''}<span>${it.h || esc(it.t)}</span>${it.val !== undefined ? `<q class="val">${it.val}</q>` : it.right ? `<q>${esc(it.right)}</q>` : ''}${it.tog === undefined ? '' : `<q class="tog ${it.tog ? 'on' : ''}"></q>`}${it.sub ? '<q class="go2">›</q>' : ''}</div>`;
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
      const rows = this.rows,
        n = this.title ? space : space + 1;
      this.sel = Math.min(this.sel, rows.length - 1);
      if (this.sel < this.top) this.top = this.sel;
      if (this.sel >= this.top + n) this.top = this.sel - n + 1;
      this.top = Math.max(0, Math.min(this.top, rows.length - n));
      return `${this.title ? `<div class="ttl">${mono(this.title)}</div>` : ''}<div class="form">${rows
        .slice(this.top, this.top + n)
        .map((r, j) => {
          const i = this.top + j,
            on = i === this.sel;
          if (r.button) return `<div class="fr ${on ? 'press' : ''}" data-row="${i}"><button tabindex="-1" class="go">${esc(r.button)}</button></div>`;
          return `<div class="fr ${on ? 'sel' : ''}" data-row="${i}">${mono(r.t.padEnd(this.wide || 9))}<b class="col">:</b><span class="fv">${on && this.e ? `<span class="mono">${this.e.html()}</span>` : r.num ? (r.num.text ? maths(r.num.get()) : value(r.num.get(), 'std')) : r.v()}</span>${r.menu ? '<q class="go2">›</q>' : ''}</div>`;
        })
        .join('')}${rows.length > n ? `<div class="bar" style="top:${(100 * this.top) / rows.length}%;height:${(100 * n) / rows.length}%"></div>` : ''}</div>`;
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
        else if (r.menu) ui.open(new Menu(r.t.trim() + ':', r.menu()));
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
      if (r.menu && k === '→k') return ui.open(new Menu(r.t.trim() + ':', r.menu())), true;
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
    // headings underlined in the graph's colour, four rows between brackets
    table(cs, rs, at, R) {
      const left = cs.length > 3 ? 20 : 44,
        w = cs.length > 3 ? Math.floor(344 / cs.length) : 86;
      const cell = (r, c) => {
        const v = this.get(r, c);
        return `<td class="${r === this.r && c === this.c ? 'sel' : ''}" data-cell="${r},${c}" style="color:${this.hue?.(c) || '#000'}">${v === null || v === undefined ? '' : `<span class="mono sm">${typeof v === 'string' ? esc(v) : short(v, Math.floor((w - 13) / 11.5))}</span>`}</td>`;
      };
      return `<table class="tbl" style="left:${left}px;width:${w * cs.length}px"><tr>${cs.map((c) => `<th style="color:${this.hue?.(c) || '#000'}"><u>${this.head(c)}</u></th>`).join('')}</tr>${rs.map((r) => `<tr>${cs.map((c) => cell(r, c)).join('')}</tr>`).join('')}</table><i class="brk ${rs.at(-1) === R - 1 ? 'end' : ''}" style="left:${left - 7}px;width:${w * cs.length + 12}px;height:${rs.length * 23.500 + 2}px"></i>${this.foot(at)}`;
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
  const PEN = { Black: '#000', Blue: '#0000ff', Red: '#ff0000', Magenta: '#ff00ff', Green: '#00e000', Cyan: '#00e0f0', Yellow: '#f0d800' };
  class Graph {
    constructor(win = {}) {
      this.w = { xmin: -6.3, xmax: 6.3, xs: 1, ymin: -3.1, ymax: 3.1, ys: 1, t0: 0, t1: 2 * Math.PI, dt: Math.PI / 100, ...win };
      this.H = 168;
      this.saved = null;
      this.grid = 'Line';
      this.axes = 'Scale';
      this.sketch = [];
    }
    X(x) {
      return ((x - this.w.xmin) / (this.w.xmax - this.w.xmin)) * 384;
    }
    Y(y) {
      return ((this.w.ymax - y) / (this.w.ymax - this.w.ymin)) * this.H;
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
    begin(cv, H = this.H) {
      this.H = H;
      const k = 3;
      cv.width = 384 * k;
      cv.height = H * k;
      const g = (this.g = cv.getContext('2d'));
      g.scale(k, k);
      g.fillStyle = '#fbfcfa';
      g.fillRect(0, 0, 384, H);
      this.frame();
      return g;
    }
    marks(lo, hi, s) {
      if (!(s > 0)) return [];
      while ((hi - lo) / s > 60) s *= 5;
      const out = [];
      for (let k = Math.ceil(lo / s - 1e-9); k * s <= hi + 1e-9 * s; k++) out.push(k ? Number((k * s).toPrecision(12)) : 0);
      return out;
    }
    line(x1, y1, x2, y2, c, w = 1) {
      const g = this.g;
      g.strokeStyle = c;
      g.lineWidth = w;
      g.beginPath();
      g.moveTo(x1, y1);
      g.lineTo(x2, y2);
      g.stroke();
    }
    frame() {
      const { w, H, g } = this;
      const xs = this.marks(w.xmin, w.xmax, w.xs),
        ys = this.marks(w.ymin, w.ymax, w.ys);
      if (this.grid === 'Line') {
        const dot = (v) => Math.round(v - 0.5) + 0.5; // lines fall on whole screen dots, as on the real LCD
        xs.forEach((x) => this.line(dot(this.X(x)), 0, dot(this.X(x)), H, '#4ff3ff', 1));
        if (this.noY !== true) ys.forEach((y) => this.line(0, dot(this.Y(y)), 384, dot(this.Y(y)), '#4ff3ff', 1));
      } else if (this.grid === 'On') xs.forEach((x) => ys.forEach((y) => ((g.fillStyle = '#19a7b5'), g.fillRect(this.X(x) - 0.7, this.Y(y) - 0.7, 1.4, 1.4))));
      if (this.axes === 'Off') return;
      const x0 = this.X(0),
        y0 = this.Y(0);
      const [ax, ay] = [Math.round(x0 - 0.5) + 0.5, Math.round(y0 - 0.5) + 0.5],
        [hasX, hasY] = [y0 >= 0 && y0 <= H, x0 >= 0 && x0 <= 384],
        ink = '#222';
      if (hasX) this.line(0, ay, 384, ay, ink, 1);
      if (hasY) this.line(ax, 0, ax, H, ink, 1);
      if (this.axes !== 'Scale') return;
      const lab = (v) => String(Number(v.toPrecision(5)));
      g.fillStyle = ink;
      g.font = '8.5px LCDtext, CGtext, sans-serif';
      const ly = Math.min(H - 2, Math.max(9, y0 + 10));
      g.textAlign = 'center';
      let end = -99;
      for (const x of xs) {
        const p = this.X(x),
          t = lab(x),
          half = g.measureText(t).width / 2;
        if (hasX) this.line(p, ay - 2, p, ay + 2.5, ink, 1);
        if (!x || p - half < end + 4 || p - half < 0 || p + half > 384) continue;
        g.fillText(t, p, ly);
        end = p + half;
      }
      if (!this.noY) {
        g.textAlign = 'right';
        let last = 1e9;
        const lx = Math.min(382, Math.max(20, x0 - 3));
        for (const y of ys) {
          const p = this.Y(y);
          if (hasY) this.line(ax - 2.5, p, ax + 2, p, ink, 1);
          if (!y || last - p < 11 || p < 5 || p > H - 4) continue;
          g.fillText(lab(y), lx, p + 3.5);
          last = p;
        }
      }
      g.fillStyle = '#000';
      g.font = '17px LCDtext, CGtext, sans-serif';
      if (hasX && hasY && x0 > 12 && y0 < H - 6) ((g.textAlign = 'right'), g.fillText('O', x0 - 2, Math.min(H - 1, y0 + 15)));
      g.font = '17px LCDtext, CGtext, sans-serif';
      if (y0 > 14 && y0 < H) ((g.textAlign = 'right'), g.fillText('x', 383, y0 - 4));
      if (x0 > 0 && x0 < 372 && !this.noY) ((g.textAlign = 'left'), g.fillText('y', x0 + 5, 11));
    }
    // the real LCD shades an area with a chequerboard of single dots
    dither(color) {
      const c = document.createElement('canvas');
      c.width = c.height = 2;
      const q = c.getContext('2d');
      q.fillStyle = color;
      q.globalAlpha = 0.3;
      q.fillRect(0, 0, 2, 2);
      q.globalAlpha = 0.5;
      q.fillRect(0, 0, 1, 1);
      q.fillRect(1, 1, 1, 1);
      const p = this.g.createPattern(c, 'repeat');
      return p;
    }
    path(points, color, width = 3, dash = []) {
      const g = this.g;
      g.save();
      g.strokeStyle = color;
      g.lineWidth = width;
      g.lineJoin = 'round';
      g.setLineDash(dash);
      g.beginPath();
      let pen = false;
      for (const p of points) {
        if (!p) {
          pen = false;
          continue;
        }
        const y = Math.max(-2000, Math.min(2000, p[1]));
        pen ? g.lineTo(p[0], y) : g.moveTo(p[0], y);
        pen = true;
      }
      g.stroke();
      g.restore();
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
      const g = this.g,
        n = 200;
      g.save();
      g.imageSmoothingEnabled = false;
      g.fillStyle = this.dither(color);
      g.beginPath();
      for (let i = 0; i <= n; i++) g.lineTo(this.X(a + ((b - a) * i) / n), this.Y(f(a + ((b - a) * i) / n)));
      for (let i = n; i >= 0; i--) g.lineTo(this.X(a + ((b - a) * i) / n), this.Y(g2(a + ((b - a) * i) / n)));
      g.fill();
      g.restore();
    }
    dot(x, y, c = '#e0201b', kind = 'dot') {
      const g = this.g,
        [p, q] = [this.X(x), this.Y(y)];
      g.strokeStyle = g.fillStyle = c;
      g.lineWidth = 1.6;
      g.beginPath();
      if (kind === 'square') g.rect(p - 3, q - 3, 6, 6);
      else if (kind === 'cross') {
        g.moveTo(p - 4, q - 4);
        g.lineTo(p + 4, q + 4);
        g.moveTo(p - 4, q + 4);
        g.lineTo(p + 4, q - 4);
      } else if (kind === 'plus') {
        // the pointer is an open cross
        const [o, i] = [8.5, 2.7];
        [[-i, -o], [i, -o], [i, -i], [o, -i], [o, i], [i, i], [i, o], [-i, o], [-i, i], [-o, i], [-o, -i], [-i, -i]].forEach(([a, b], k) => (k ? g.lineTo(p + a, q + b) : g.moveTo(p + a, q + b)));
        g.closePath();
        g.fillStyle = '#fff';
        g.fill();
      } else g.arc(p, q, 3, 0, 7);
      kind === 'dot' ? g.fill() : g.stroke();
    }
    text(s, x, y, c = '#000', align = 'left', big = false) {
      const g = this.g;
      g.save();
      g.font = big ? '17px LCDtext' : '17px LCDtext, sans-serif';
      if (big) g.letterSpacing = '1px';
      g.textAlign = align;
      g.lineJoin = 'round';
      g.strokeStyle = '#fbfcfa';
      g.lineWidth = 3;
      g.strokeText(s, x, y);
      g.fillStyle = c;
      g.fillText(s, x, y);
      g.restore();
    }
  }
  const niceStep = (span, n = 8) => {
    const r = span / n,
      p = 10 ** Math.floor(Math.log10(r)),
      m = r / p;
    return (m < 1.5 ? 1 : m < 3.5 ? 2 : m < 7.5 ? 5 : 10) * p;
  };

  window.CGS = { esc, clone, draw, slots, Entry, mono, maths, value, dec, Menu, Ask, Form, Grid, Graph, PEN, niceStep, short };
})();

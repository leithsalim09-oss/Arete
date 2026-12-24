// 3D Graph: z = f(x, y), planes, spheres, cylinders and cones that turn with the arrow keys or a finger
(function () {
  const C = window.CG,
    U = window.CGU,
    apps = window.CGA,
    { Entry, maths, PEN } = window.CGS;
  const N = 28;
  const cyl = 'r=<u>R</u> Z:<u>Zmin</u>~<u>Zmax</u>,X=<u>X</u> Y=<u>Y</u>';
  const pic = (d) => `<svg viewBox="0 0 56 32" fill="none" stroke="#000"><rect x="1" y="1" width="54" height="30" rx="3" fill="#fff" stroke-width="1.500"/><path d="M8 2v18L2 30M8 20h46M20 30L54 9" stroke-width=".800"/>${d}</svg>`;
  const net = 'fill="#3fd4f5" stroke="#0a3fb0" stroke-width=".900"';
  const SOLIDS = {
    Plane: { fields: [['A', 1], ['B', 1], ['C', 1], ['D', 0]], text: '<u>A</u>X+<u>B</u>Y+<u>C</u>Z,+<u>D</u>=0', art: pic(`<path d="M27 6l19 9-13 11-19-9zM22.700 9.700l19 9M18.300 13.300l19 9M33.300 9L20.300 20M39.700 12l-13 11" ${net}/>`) },
    Sphere: { fields: [['X', 0], ['Y', 0], ['Z', 0], ['R', 2]], text: '(X−<u>X</u>)²+(Y−<u>Y</u>)²,+(Z−<u>Z</u>)²=<u>R</u>²', art: pic(`<circle cx="30" cy="16" r="11" ${net}/><path d="M19 16h22M20.500 10.500h19M20.500 21.500h19M30 5v22M30 5c-8 6-8 16 0 22M30 5c8 6 8 16 0 22" ${net} style="fill:none"/>`) },
    Cylinder: { fields: [['R', 1], ['Zmin', -2], ['Zmax', 2], ['X', 0], ['Y', 0]], text: cyl, art: pic(`<path d="M21 8v16c0 5 18 5 18 0V8M21 16c0 5 18 5 18 0M26 11v16M34 11v16" ${net}/><ellipse cx="30" cy="8" rx="9" ry="3.500" ${net}/>`) },
    Cone: { fields: [['R', 2], ['Zmin', -2], ['Zmax', 2], ['X', 0], ['Y', 0]], text: cyl, art: pic(`<path d="M30 4L18 24c0 6 24 6 24 0zM30 4l-5 24M30 4l5 24M24 14c0 3 12 3 12 0" ${net}/>`) },
  };
  // functions typed in, with what stands before the equals sign
  const TYPED = { 'Z=': 'Z', 'x-Axis Rotate': 'Y', 'y-Axis Rotate': 'X' };
  const tint = { Blue: [40, 60, 255], Red: [255, 50, 50], Green: [0, 205, 60], Magenta: [245, 40, 245], Cyan: [0, 200, 230], Yellow: [235, 205, 0] };
  const lineOf = (row) => row.map((t) => (t === 'Y' ? 'T' : t === 'X' ? 'x' : t));
  const empty = (f) => !f.row.length && !SOLIDS[f.type];
  const three = {
    tabs: ['Function', 'Graph'], tab: 0, sel: 0, cx: true, page: false, pick: 0, settings: ['angle', 'complex', 'axes', 'display', 'numbers'], a: -1.95, b: 0.38, zoom: 1,
    w: { xmin: -3, xmax: 3, ymin: -3, ymax: 3, zmin: -3, zmax: 3 },
    list: Object.keys(tint).map((c) => ({ type: 'Z=', row: [], on: false, color: c, p: {} })),
    e: null,
    get used() {
      return this.list.reduce((m, f, i) => (empty(f) && !(this.e && i === this.sel) ? m : i + 1), 0);
    },
    // one empty line waits after the last one used
    get n() {
      return Math.min(this.list.length, this.used + 1);
    },
    get cur() {
      return this.list[this.sel] || this.list[this.n - 1];
    },
    entry() {
      if (this.tab || this.page || !TYPED[this.cur.type]) return null;
      if (!this.list[this.sel]) this.sel = this.n - 1;
      return (this.e = this.e || new Entry(window.CGS.clone(this.cur.row)));
    },
    typing() {
      return this.tab === 0 ? this.e : null;
    },
    commit() {
      if (!this.e) return;
      const row = this.e.root;
      if (row.length) C.parse(lineOf(row));
      this.cur.row = row;
      this.cur.on = row.length > 0;
      this.e = null;
    },
    choose(i) {
      if (this.page) {
        this.pick = i;
        return this.solid(Object.keys(SOLIDS)[i]);
      }
      this.commit();
      const again = this.sel === i;
      this.sel = i;
      if (i < 0 || i > 999 || again) this.press();
    },
    // OK on a line of the Function tab
    press() {
      if (this.sel === -1) return this.box();
      if (this.sel === 1000) return U.tab(1);
      empty(this.cur) ? this.types() : U.menu('Tools', this.tools().filter(Boolean));
    },
    types() {
      U.menu('Type:', [{ t: 'Templates', run: () => (this.page = true) }, ...Object.keys(TYPED).map((t) => ({ t, on: this.cur.type === t, run: () => {
        this.e = null;
        Object.assign(this.cur, { type: t, row: this.cur.type === t ? this.cur.row : [] });
        this.entry();
      } }))]);
    },
    leave(i) {
      if (i === 0) ((this.page = false), this.commit());
    },
    html() {
      if (this.tab === 1) return '<canvas id="cv" style="height:168px"></canvas>';
      if (this.page) return window.CGchoices('Select Template', Object.entries(SOLIDS).map(([t, d]) => [t, d.art + '<q class="arr">›</q>']), this.pick);
      const { sel } = this;
      const rows = this.list.slice(0, this.n).map((f, i) => {
        const on = i === sel,
          now = on && this.e,
          d = SOLIDS[f.type];
        const chip = `<i class="chip ${empty(f) ? 'none' : ''} ${f.on ? '' : 'off'}" style="background-color:${f.on ? PEN[f.color] : '#fff'}"></i>`;
        if (d) return [72, `<div class="fnrow tall ${on ? 'sel' : ''}" data-row="${i}">${chip}<div><span class="nm3">${i + 1}:${f.type}</span>${d.text.replace(/<u>(\w+)<\/u>/g, (_, k) => `<u>${String(f.p[k]).replace('-', '−')}</u>`).split(',').map((l, j) => `<div class="eq3" style="padding-left:${j * 14}px">${l}</div>`).join('')}</div></div>`];
        const turns = f.type !== 'Z=' && (!empty(f) || now);
        return [turns ? 50 : 26, `${turns ? `<div class="fnrow ${on && !now ? 'sel' : ''}" data-row="${i}">${chip}<span class="nm3">${i + 1}:${f.type}</span></div>` : ''}<div class="fnrow ${on && !now ? 'sel' : ''} ${now ? 'line now' : ''}" data-row="${i}">${turns ? '<i class="chip none"></i><span class="nm3">&nbsp;</span>' : `${chip}<span class="nm3">${i + 1}:</span>`}<span class="nm3">${empty(f) && !now ? '' : TYPED[f.type] + '='}</span><span class="mono">${now ? this.e.html() || '<i class="caret"></i>' : maths(f.row)}</span></div>`];
      });
      rows.unshift([24, `<div class="fnrow type ${sel === -1 ? 'sel' : ''}" data-row="-1"><span style="flex:1">View Window</span><q>›</q></div>`]);
      rows.push([25, `<div class="gorow ${sel === 1000 ? 'press' : ''}" data-row="1000"><button tabindex="-1" class="go">Execute</button></div>`]);
      const at = sel === -1 ? 0 : sel === 1000 ? rows.length - 1 : sel + 1;
      let top = 0;
      while (top < at && rows.slice(top, at + 1).reduce((t, q) => t + q[0], 0) > 168) top++;
      return rows.slice(top).map((q) => q[1]).join('');
    },
    key(k) {
      if (this.tab === 1) return this.turn(k);
      if (this.page) {
        if (k === 'Back' || k === 'AC') return (this.page = false), true;
        return window.CGwalk(k, this.pick, Object.keys(SOLIDS).length, (v) => (this.pick = v), () => this.solid(Object.keys(SOLIDS)[this.pick]));
      }
      if (k === '↑' || k === '↓') {
        if (this.e?.key(k)) return true;
        this.commit();
        const all = [-1, ...Array(this.n).keys(), 1000];
        this.sel = all[(Math.max(0, all.indexOf(this.sel)) + (k === '↑' ? -1 : 1) + all.length) % all.length];
        return true;
      }
      if (k === 'EXE' || k === 'OK') {
        if (this.e) {
          this.commit();
          this.sel = Math.min(this.n - 1, this.sel + 1);
        } else this.press();
        return true;
      }
      if (k === 'Back' || k === 'AC') return this.e ? ((this.e = null), true) : false;
      if (!this.list[this.sel]) return false;
      if (k === 'DEL' && !this.e) return this.wipe(), true;
      if (!TYPED[this.cur.type]) return false;
      const e = this.e || new Entry(['←', '→k'].includes(k) ? window.CGS.clone(this.cur.row) : []);
      if (!this.e && ['←', '→k'].includes(k)) return empty(this.cur) ? false : ((this.e = e), e.home(k === '←'), true);
      if (!e.key(k) && !this.e) return false;
      this.e = e;
      return true;
    },
    wipe() {
      this.e = null;
      const [f] = this.list.splice(this.cur === this.list[this.sel] ? this.sel : this.n - 1, 1);
      this.list.push(Object.assign(f, { type: 'Z=', row: [], on: false, p: {} }));
    },
    turn(k) {
      const s = 0.13;
      if (k === '←') this.a -= s;
      else if (k === '→k') this.a += s;
      else if (k === '↑') this.b = Math.min(1.5, this.b + s);
      else if (k === '↓') this.b = Math.max(-1.5, this.b - s);
      else if (k === '+') this.zoom *= 1.15;
      else if (k === '−') this.zoom /= 1.15;
      else return false;
      return true;
    },
    solid(type) {
      const d = SOLIDS[type],
        f = this.cur;
      U.ask(type, d.fields.map(([t, v]) => ({ t, v: f.type === type ? f.p[t] : v })), (...v) => {
        const p = Object.fromEntries(d.fields.map(([t], i) => [t, v[i]]));
        if ((p.R !== undefined && !(p.R > 0)) || (type === 'Plane' && !(p.A || p.B || p.C)) || (p.Zmax !== undefined && !(p.Zmax > p.Zmin))) throw new C.CalcError('Range ERROR');
        this.e = null;
        this.page = false;
        Object.assign(f, { type, p, row: [], on: true });
      });
    },
    show(i) {
      if (i === 1 && !this.list.some((f) => f.on)) throw new C.CalcError('No function is stored');
    },
    // points on a surface, u and v from 0 to 1
    surface(f) {
      const { w } = this,
        p = f.p,
        X = (u) => w.xmin + u * (w.xmax - w.xmin),
        Y = (v) => w.ymin + v * (w.ymax - w.ymin),
        turn = 2 * Math.PI;
      if (f.type.endsWith('Rotate')) {
        // a curve swung round an axis
        const ast = C.parse(lineOf(f.row)),
          round = f.type[0] === 'x',
          g = C.asFunction(ast, round ? 'x' : 'T'),
          known = new Map();
        return (u, v) => {
          const t = round ? X(u) : Y(u);
          if (!known.has(u)) known.set(u, g(t));
          const q = known.get(u) * Math.cos(v * turn),
            z = known.get(u) * Math.sin(v * turn);
          return round ? [t, q, z] : [q, t, z];
        };
      }
      if (f.type === 'Z=') {
        const ast = C.parse(lineOf(f.row)),
          lines = new Map();
        // Y is held still while x runs, one line of the net at a time
        return (u, v) => {
          if (!lines.has(v)) lines.set(v, C.asFunction(ast, 'x', { T: C.num(Y(v)) }));
          return [X(u), Y(v), lines.get(v)(X(u))];
        };
      }
      if (f.type === 'Plane') {
        if (p.C) return (u, v) => [X(u), Y(v), -(p.A * X(u) + p.B * Y(v) + p.D) / p.C];
        if (p.B) return (u, v) => [X(u), -(p.A * X(u) + p.D) / p.B, w.zmin + v * (w.zmax - w.zmin)];
        return (u, v) => [-p.D / p.A, Y(u), w.zmin + v * (w.zmax - w.zmin)];
      }
      if (f.type === 'Sphere') return (u, v) => [p.X + p.R * Math.sin(v * Math.PI) * Math.cos(u * turn), p.Y + p.R * Math.sin(v * Math.PI) * Math.sin(u * turn), p.Z + p.R * Math.cos(v * Math.PI)];
      return (u, v) => {
        const r = f.type === 'Cone' ? p.R * (1 - v) : p.R;
        return [p.X + r * Math.cos(u * turn), p.Y + r * Math.sin(u * turn), p.Zmin + v * (p.Zmax - p.Zmin)];
      };
    },
    paint(cv) {
      const k = 3,
        { w } = this;
      cv.width = 384 * k;
      cv.height = 168 * k;
      const g = cv.getContext('2d');
      g.scale(k, k);
      g.fillStyle = '#fbfcfa';
      g.fillRect(0, 0, 384, 168);
      g.lineJoin = 'round';
      const [sa, ca, sb, cb] = [Math.sin(this.a), Math.cos(this.a), Math.sin(this.b), Math.cos(this.b)],
        size = 47 * this.zoom;
      const unit = (x, y, z) => [(2 * (x - w.xmin)) / (w.xmax - w.xmin) - 1, (2 * (y - w.ymin)) / (w.ymax - w.ymin) - 1, (2 * (z - w.zmin)) / (w.zmax - w.zmin) - 1];
      const see = ([x, y, z]) => {
        const p = x * ca - y * sa,
          q = x * sa + y * ca;
        const depth = q * cb - z * sb,
          up = z * cb + q * sb,
          s = size * (6 / (6 + depth));
        return [192 + p * s * 1.25, 84 - up * s, depth];
      };
      const faces = [];
      for (const f of this.list.filter((q) => q.on)) {
        const at = this.surface(f),
          net = [];
        for (let i = 0; i <= N; i++) {
          net.push([]);
          for (let j = 0; j <= N; j++) {
            const q = unit(...at(i / N, j / N));
            net[i].push(q.every(Number.isFinite) && Math.abs(q[2]) <= 1.001 && Math.abs(q[0]) <= 1.6 && Math.abs(q[1]) <= 1.6 ? q : null);
          }
        }
        const base = tint[f.color];
        for (let i = 0; i < N; i++)
          for (let j = 0; j < N; j++) {
            const c = [net[i][j], net[i + 1][j], net[i + 1][j + 1], net[i][j + 1]];
            if (c.some((q) => !q)) continue;
            const [p, q] = [0, 1].map((n) => c[n + 2].map((v, m) => v - c[n][m]));
            const nx = p[1] * q[2] - p[2] * q[1],
              ny = p[2] * q[0] - p[0] * q[2],
              nz = p[0] * q[1] - p[1] * q[0];
            const light = Math.abs(nx * 0.3 - ny * 0.45 + nz * 0.84) / (Math.hypot(nx, ny, nz) || 1),
              high = (c[0][2] + 1) / 2;
            const shade = base.map((v) => Math.round(Math.min(255, v * (0.72 + 0.28 * light) + 50 * high * light)));
            const pts = c.map(see);
            faces.push([pts.reduce((s, q2) => s + q2[2], 0) / 4, pts, `rgb(${shade})`]);
          }
      }
      const line = (a, b, c, d = 1) => {
        const [p, q] = [see(a), see(b)];
        g.strokeStyle = c;
        g.lineWidth = d;
        g.beginPath();
        g.moveTo(p[0], p[1]);
        g.lineTo(q[0], q[1]);
        g.stroke();
      };
      if (U.opt.axes !== 'Off') for (const s of [-1, 1]) for (const t of [-1, 1]) (line([-1, s, t], [1, s, t], '#555', 0.8), line([s, -1, t], [s, 1, t], '#555', 0.8), line([s, t, -1], [s, t, 1], '#555', 0.8));
      faces.sort((a, b) => b[0] - a[0]);
      const axes = [];
      if (U.opt.axes !== 'Off') for (const [n, v] of [['x', [1, 0, 0]], ['y', [0, 1, 0]], ['z', [0, 0, 1]]]) for (let i = -11; i < 11; i++) axes.push([see(v.map((q) => (q * (i + 0.5)) / 10))[2], v.map((q) => (q * i) / 10), v.map((q) => (q * (i + 1)) / 10), n]);
      axes.sort((a, b) => b[0] - a[0]);
      let at = 0;
      const ink = { x: '#000', y: '#000', z: '#000' };
      const axesTo = (d) => {
        while (at < axes.length && axes[at][0] >= d) (line(axes[at][1], axes[at][2], ink[axes[at][3]], 1), at++);
      };
      for (const [d, pts, c] of faces) {
        axesTo(d);
        g.beginPath();
        pts.forEach((p) => g.lineTo(p[0], p[1]));
        g.closePath();
        g.fillStyle = c;
        g.fill();
        g.strokeStyle = '#0000208c';
        g.lineWidth = 0.5;
        g.stroke();
      }
      axesTo(-99);
      if (U.opt.axes !== 'Off') {
        g.font = 'italic bold 16px Georgia, serif';
        g.lineWidth = 3;
        g.strokeStyle = '#fbfcfa';
        g.textAlign = 'center';
        for (const [n, v] of [['x', [1.2, 0, 0]], ['y', [0, 1.2, 0]], ['z', [0, 0, 1.2]]]) {
          const p = see(v);
          g.fillStyle = ink[n];
          g.strokeText(n, p[0], p[1] + 4);
          g.fillText(n, p[0], p[1] + 4);
        }
        // the ends of the z axis, and a small set of axes in the corner
        g.font = '500 13px LCDtext, sans-serif';
        for (const [z, v] of [[1, w.zmax], [-1, w.zmin]]) {
          const c = [[-1, -1], [-1, 1], [1, -1], [1, 1]].map(([x, y]) => see([x, y, z])).sort((a, b) => a[0] - b[0])[0];
          g.fillText(String(+v.toPrecision(4)).replace('-', '−'), c[0] - 11, c[1] + 5);
        }
        const o = see([0, 0, 0]);
        g.font = 'italic bold 14px Georgia, serif';
        for (const [n, v] of [['x', [0.5, 0, 0]], ['y', [0, 0.5, 0]], ['z', [0, 0, 0.5]]]) {
          const p = see(v),
            [dx, dy] = [p[0] - o[0], p[1] - o[1]].map((q) => q / this.zoom);
          g.strokeStyle = '#000';
          g.lineWidth = 1;
          g.beginPath();
          g.moveTo(346, 34);
          g.lineTo(346 + dx * 0.8, 34 + dy * 0.8);
          g.stroke();
          g.fillText(n, 346 + dx * 1.25, 37 + dy * 1.25);
        }
      }
    },
    // the same handles a flat graph has, so dragging and scrolling work
    gr: {
      pan(dx, dy) {
        three.a -= dx * 5;
        three.b = Math.max(-1.5, Math.min(1.5, three.b + dy * 3));
      },
      zoom(f) {
        three.zoom = Math.max(0.3, Math.min(4, three.zoom / f));
      },
    },
    view() {
      return this;
    },
    box() {
        const w = this.w,
          ks = Object.keys(w);
        U.ask('View Window', ks.map((t) => ({ t, v: w[t] })), (...v) => {
          if (v[0] >= v[1] || v[2] >= v[3] || v[4] >= v[5]) throw new C.CalcError('Range ERROR');
          ks.forEach((t, i) => (w[t] = v[i]));
        });
    },
    tools() {
      if (this.page && !this.tab) return [];
      const box = { t: 'View Window', run: () => this.box() };
      if (this.tab === 1)
        return [box, { t: 'View From', sub: () => [['Front', 0, 0], ['Side', Math.PI / 2, 0], ['Top', 0, 1.5], ['Corner', -1.95, 0.38]].map(([t, a, b]) => ({ t, run: () => ((this.a = a), (this.b = b), (this.zoom = 1)) })) }];
      return [
        { t: 'Type', run: () => this.types() },
        !empty(this.cur) && { t: 'Select', tog: this.cur.on, run: () => (this.commit(), (this.cur.on = !this.cur.on)) },
        SOLIDS[this.cur.type] && { t: 'Change Values', run: () => this.solid(this.cur.type) },
        TYPED[this.cur.type] && { t: 'Type Y', run: () => this.entry()?.put('Y') },
        { t: 'Line Color', sub: () => Object.keys(tint).map((c) => ({ t: c, on: this.cur.color === c, run: () => (this.cur.color = c) })) },
        box,
        { t: 'Delete', run: () => this.wipe() },
      ];
    },
  };
  apps['3D Graph'] = three;
})();

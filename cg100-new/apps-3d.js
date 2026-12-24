// 3D Graph: z = f(x, y), planes, spheres, cylinders and cones that turn with the arrow keys or a finger
(function () {
  const C = window.CG,
    U = window.CGU,
    apps = window.CGA,
    { Entry, maths, esc, PEN } = window.CGS;
  const N = 28;
  const SOLIDS = {
    'z=f(x,y)': null,
    Plane: { fields: [['A', 1], ['B', 1], ['C', 1], ['D', 1]], text: 'Ax+By+Cz+D=0' },
    Sphere: { fields: [['X', 0], ['Y', 0], ['Z', 0], ['R', 2]], text: '(x−X)²+(y−Y)²+(z−Z)²=R²' },
    Cylinder: { fields: [['R', 1], ['Zmin', -2], ['Zmax', 2], ['X', 0], ['Y', 0]], text: 'radius R from Zmin to Zmax' },
    Cone: { fields: [['R', 2], ['Zmin', -2], ['Zmax', 2], ['X', 0], ['Y', 0]], text: 'base radius R, Zmin to Zmax' },
  };
  const tint = { Blue: [64, 92, 235], Red: [232, 64, 54], Green: [32, 168, 92] };
  const three = {
    tabs: ['Function', 'Graph'], tab: 0, sel: 0, settings: ['angle', 'axes', 'display'], a: -0.62, b: 0.5, zoom: 1,
    w: { xmin: -3, xmax: 3, ymin: -3, ymax: 3, zmin: -3, zmax: 3 },
    list: ['Blue', 'Red', 'Green'].map((c) => ({ type: 'z=f(x,y)', row: [], on: false, color: c, p: {} })),
    e: null,
    get cur() {
      return this.list[this.sel];
    },
    entry() {
      return this.tab === 0 && this.cur.type === 'z=f(x,y)' ? (this.e = this.e || new Entry(window.CGS.clone(this.cur.row))) : null;
    },
    typing() {
      return this.tab === 0 ? this.e : null;
    },
    commit() {
      if (!this.e) return;
      const row = this.e.root;
      if (row.length) C.parse(row.map((t) => (t === 'Y' ? 'T' : t)));
      this.cur.row = row;
      this.cur.on = row.length > 0;
      this.e = null;
    },
    choose(i) {
      this.commit();
      this.sel = i;
    },
    leave(i) {
      if (i === 0) this.commit();
    },
    html() {
      if (this.tab === 1) return '<canvas id="cv" style="height:168px"></canvas>';
      return this.list.map((f, i) => {
        const on = i === this.sel,
          text = f.type === 'z=f(x,y)' ? (on && this.e ? `<span class="mono">${this.e.html()}</span>` : maths(f.row)) : `<span style="font-size:18px">${f.type}: ${esc(Object.entries(f.p).map(([k, v]) => `${k}=${v}`).join(' '))}</span>`;
        return `<div class="fn3 ${on ? 'sel' : ''}" data-row="${i}" style="color:${on ? '' : PEN[f.color]}"><i class="tick ${f.on ? 'on' : ''}"></i><span class="mono">z${i + 1}=</span>${text}</div>`;
      }).join('') + '<div class="help3">x and Y are the variables. ALPHA then − types Y.<br>TOOLS has ready-made solids.</div>';
    },
    key(k) {
      if (this.tab === 1) return this.turn(k);
      if (k === '↑' || k === '↓') {
        if (this.e?.key(k)) return true;
        this.commit();
        this.sel = (this.sel + (k === '↑' ? 2 : 1)) % 3;
        return true;
      }
      if (k === 'EXE' || k === 'OK') {
        if (this.e) {
          this.commit();
          this.sel = Math.min(2, this.sel + 1);
        } else if (this.cur.type !== 'z=f(x,y)') this.solid(this.cur.type);
        else this.e = new Entry(window.CGS.clone(this.cur.row));
        return true;
      }
      if (k === 'Back' || k === 'AC') return this.e ? ((this.e = null), true) : false;
      if (k === 'DEL' && !this.e) return Object.assign(this.cur, { type: 'z=f(x,y)', row: [], on: false, p: {} }), true;
      if (this.cur.type !== 'z=f(x,y)') return false;
      this.e = this.e || new Entry();
      return this.e.key(k);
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
        Object.assign(f, { type, p, on: true });
      });
    },
    show(i) {
      if (i === 1 && !this.list.some((f) => f.on)) throw new C.CalcError('No graph chosen');
    },
    // points on a surface, u and v from 0 to 1
    surface(f) {
      const { w } = this,
        p = f.p,
        X = (u) => w.xmin + u * (w.xmax - w.xmin),
        Y = (v) => w.ymin + v * (w.ymax - w.ymin),
        turn = 2 * Math.PI;
      if (f.type === 'z=f(x,y)') {
        const ast = C.parse(f.row.map((t) => (t === 'Y' ? 'T' : t))),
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
            const shade = base.map((v) => Math.round(Math.min(255, v * (0.45 + 0.5 * light) + 95 * high * light)));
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
      if (U.opt.axes !== 'Off') for (const s of [-1, 1]) for (const t of [-1, 1]) (line([-1, s, t], [1, s, t], '#b9e9ec'), line([s, -1, t], [s, 1, t], '#b9e9ec'), line([s, t, -1], [s, t, 1], '#b9e9ec'));
      faces.sort((a, b) => b[0] - a[0]);
      const axes = [];
      if (U.opt.axes !== 'Off') for (const [n, v] of [['x', [1, 0, 0]], ['y', [0, 1, 0]], ['z', [0, 0, 1]]]) for (let i = -12; i < 12; i++) axes.push([see(v.map((q) => (q * (i + 0.5)) / 10))[2], v.map((q) => (q * i) / 10), v.map((q) => (q * (i + 1)) / 10), n]);
      axes.sort((a, b) => b[0] - a[0]);
      let at = 0;
      const ink = { x: '#d4322a', y: '#138a48', z: '#1f1fd0' };
      const axesTo = (d) => {
        while (at < axes.length && axes[at][0] >= d) (line(axes[at][1], axes[at][2], ink[axes[at][3]], 1.6), at++);
      };
      for (const [d, pts, c] of faces) {
        axesTo(d);
        g.beginPath();
        pts.forEach((p) => g.lineTo(p[0], p[1]));
        g.closePath();
        g.fillStyle = c;
        g.fill();
        g.strokeStyle = '#0a12403d';
        g.lineWidth = 0.6;
        g.stroke();
      }
      axesTo(-99);
      if (U.opt.axes !== 'Off') {
        g.font = 'bold 14px LCDtext, sans-serif';
        g.textAlign = 'center';
        for (const [n, v] of [['x', [1.32, 0, 0]], ['y', [0, 1.32, 0]], ['z', [0, 0, 1.3]]]) {
          const p = see(v);
          g.fillStyle = ink[n];
          g.fillText(n, p[0], p[1] + 4);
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
    tools() {
      const box = { t: 'View Window', run: () => {
        const w = this.w,
          ks = Object.keys(w);
        U.ask('View Window', ks.map((t) => ({ t, v: w[t] })), (...v) => {
          if (v[0] >= v[1] || v[2] >= v[3] || v[4] >= v[5]) throw new C.CalcError('Range ERROR');
          ks.forEach((t, i) => (w[t] = v[i]));
        });
      } };
      if (this.tab === 1)
        return [box, { t: 'View From', sub: () => [['Front', 0, 0], ['Side', Math.PI / 2, 0], ['Top', 0, 1.5], ['Corner', -0.62, 0.5]].map(([t, a, b]) => ({ t, run: () => ((this.a = a), (this.b = b), (this.zoom = 1)) })) }];
      return [
        { t: 'Function Type', sub: () => Object.keys(SOLIDS).map((t) => ({ t, on: this.cur.type === t, run: () => (SOLIDS[t] ? this.solid(t) : Object.assign(this.cur, { type: t, on: this.cur.row.length > 0 })) })) },
        this.cur.type === 'z=f(x,y)' && { t: 'Type Y', run: () => ((this.e = this.e || new Entry(window.CGS.clone(this.cur.row))), this.e.put('Y')) },
        { t: 'Select', run: () => (this.commit(), (this.cur.on = !this.cur.on && (this.cur.row.length > 0 || this.cur.type !== 'z=f(x,y)'))) },
        box,
        { t: 'Delete', run: () => ((this.e = null), Object.assign(this.cur, { type: 'z=f(x,y)', row: [], on: false, p: {} })) },
      ];
    },
  };
  apps['3D Graph'] = three;
})();

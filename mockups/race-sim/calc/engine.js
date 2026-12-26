// Maths engine for the fx-CG100 emulator. No DOM: it also runs in Node for tools/test-cg100.js.
// Numbers carry a float and, where one exists, an exact form (rationals, surds and powers of pi).
(function (root) {
  class CalcError extends Error {}
  const fail = (m = 'Math ERROR') => {
    throw new CalcError(m);
  };
  const S = { angle: 'Rad', complex: 'Real', display: 'Norm1', fraction: 'improper', pi: true, q: 'Standard', simplify: 'Auto', x10: 'Sci' };

  // ---------- exact numbers: a list of (p/q)·√n·π^k ----------
  const big = BigInt;
  const LIMIT = 10n ** 40n;
  const babs = (a) => (a < 0n ? -a : a);
  const bgcd = (a, b) => {
    a = babs(a);
    b = babs(b);
    while (b) [a, b] = [b, a % b];
    return a;
  };
  function term(p, q, n = 1, k = 0) {
    if (q < 0n) [p, q] = [-p, -q];
    const g = bgcd(p, q) || 1n;
    return { p: p / g, q: q / g, n, k };
  }
  const tidy = (terms) => {
    const by = new Map();
    for (const t of terms) {
      const key = t.n + ',' + t.k;
      const old = by.get(key);
      by.set(key, old ? term(old.p * t.q + t.p * old.q, old.q * t.q, t.n, t.k) : t);
    }
    const out = [...by.values()].filter((t) => t.p);
    if (out.length > 6 || out.some((t) => babs(t.p) > LIMIT || t.q > LIMIT || Math.abs(t.k) > 4)) return null;
    return out;
  };
  const rat = (p, q = 1) => [term(big(p), big(q))].filter((t) => t.p);
  const eAdd = (a, b) => a && b && tidy([...a, ...b]);
  const eNeg = (a) => a && a.map((t) => ({ ...t, p: -t.p }));
  const gcd = (a, b) => {
    a = Math.abs(a);
    b = Math.abs(b);
    while (b) [a, b] = [b, a % b];
    return a;
  };
  const eMul = (a, b) => {
    if (!a || !b) return null;
    const out = [];
    for (const s of a)
      for (const t of b) {
        const g = gcd(s.n, t.n);
        const n = (s.n / g) * (t.n / g);
        if (n > 1e9) return null;
        out.push(term(s.p * t.p * big(g), s.q * t.q, n, s.k + t.k));
      }
    return tidy(out);
  };
  const eInv = (a) => {
    if (!a || !a.length) return null;
    if (a.length === 1) return tidy([term(a[0].q, a[0].p * big(a[0].n), a[0].n, -a[0].k)]);
    if (a.length === 2 && a[0].k === a[1].k) {
      const conj = [a[0], { ...a[1], p: -a[1].p }];
      return eMul(conj, eInv(eMul(a, conj)));
    }
    return null;
  };
  const ratio = (t) => {
    const f = Number(t.p) / Number(t.q);
    return f;
  };
  const eFloat = (a) => a.reduce((s, t) => s + ratio(t) * Math.sqrt(t.n) * Math.PI ** t.k, 0);
  const isRat = (e) => !!e && (e.length === 0 || (e.length === 1 && e[0].n === 1 && e[0].k === 0));
  const ratOf = (e) => (e.length ? e[0] : { p: 0n, q: 1n });
  const eSame = (a, b) => {
    const d = eAdd(a, eNeg(b));
    return !!d && d.length === 0;
  };
  // √N for a positive integer, as [outside, squarefree inside]
  function squareOut(N) {
    if (N > 10n ** 14n) {
      const r = big(Math.round(Math.sqrt(Number(N))));
      return r * r === N ? [r, 1] : null;
    }
    let n = Number(N),
      out = 1;
    for (let d = 2; d * d <= n && d < 1e5; d++) while (n % (d * d) === 0) ((n /= d * d), (out *= d));
    const r = Math.round(Math.sqrt(n));
    if (r * r === n) return [big(out * r), 1];
    return n > 1e9 ? null : [big(out), n];
  }
  const eSqrt = (e) => {
    if (!isRat(e)) return null;
    const { p, q } = ratOf(e);
    if (p === 0n) return [];
    const s = squareOut(p * q);
    return s && tidy([term(s[0], q, s[1])]);
  };
  function bigRoot(n, r) {
    const g = big(Math.round(Number(n) ** (1 / r)));
    for (const t of [g, g - 1n, g + 1n]) if (t >= 0n && t ** big(r) === n) return t;
    return null;
  }

  // ---------- numbers ----------
  class Num {
    constructor(f, e = null, g = 0, h = []) {
      if (e) f = eFloat(e);
      if (h) g = h.length ? eFloat(h) : h === ZERO || g === 0 ? 0 : g;
      if (Number.isNaN(f) || Number.isNaN(g) || Math.abs(f) >= 1e100 || Math.abs(g) >= 1e100) fail();
      this.f = f;
      this.e = e;
      this.g = g;
      this.h = h;
    }
    get real() {
      return this.g === 0;
    }
  }
  const ZERO = [];
  const num = (f, e = null) => new Num(f, e);
  const int = (n) => (Number.isSafeInteger(n) ? num(n, rat(n)) : num(n));
  const cx = (f, e, g, h) => new Num(f, e, g, g === 0 || (h && !h.length) ? ZERO : h || null);
  const PI = num(Math.PI, [term(1n, 1n, 1, 1)]);
  const settle = (r, a, b) => (Math.abs(r) <= 4e-15 * Math.max(Math.abs(a), Math.abs(b)) ? 0 : r);
  const add = (a, b) => cx(settle(a.f + b.f, a.f, b.f), eAdd(a.e, b.e), settle(a.g + b.g, a.g, b.g), eAdd(a.h, b.h));
  const neg = (a) => cx(-a.f, eNeg(a.e), -a.g, eNeg(a.h));
  const sub = (a, b) => add(a, neg(b));
  const mul = (a, b) => {
    if (a.real && b.real) return num(a.f * b.f, (a.e && !a.e.length) || (b.e && !b.e.length) ? [] : eMul(a.e, b.e));
    return cx(
      settle(a.f * b.f - a.g * b.g, a.f * b.f, a.g * b.g),
      eAdd(eMul(a.e, b.e), eNeg(eMul(a.h, b.h))),
      settle(a.f * b.g + a.g * b.f, a.f * b.g, a.g * b.f),
      eAdd(eMul(a.e, b.h), eMul(a.h, b.e)),
    );
  };
  const div = (a, b) => {
    if (b.f === 0 && b.g === 0) fail();
    if (b.real) {
      const i = eInv(b.e);
      return cx(a.f / b.f, eMul(a.e, i), a.g / b.f, a.real ? ZERO : eMul(a.h, i));
    }
    const c = cx(b.f, b.e, -b.g, eNeg(b.h));
    const m = mul(b, c);
    return div(mul(a, c), num(m.f, m.e));
  };
  const needReal = (a) => (a.real ? a : fail());
  const whole = (a) => {
    needReal(a);
    const r = Math.round(a.f);
    if (Math.abs(a.f - r) > 1e-11 * Math.max(1, Math.abs(r))) fail();
    return r;
  };
  const sqrt = (a) => {
    if (a.real) {
      if (a.f >= 0) return num(Math.sqrt(a.f), eSqrt(a.e));
      if (S.complex === 'Real') fail('Non-Real ERROR');
      return cx(0, ZERO, Math.sqrt(-a.f), eSqrt(eNeg(a.e)));
    }
    const m = Math.hypot(a.f, a.g);
    return cx(Math.sqrt((m + a.f) / 2), null, Math.sign(a.g) * Math.sqrt((m - a.f) / 2), null);
  };
  function rootN(a, n) {
    // the real n-th root, exact when both parts of the fraction are perfect powers
    needReal(a);
    if (n === 0) fail();
    if (n < 0) return div(int(1), rootN(a, -n));
    if (n === 2) return sqrt(a);
    if (a.f < 0) {
      if (n % 2 === 0) return S.complex === 'Real' ? fail('Non-Real ERROR') : cpow(a, div(int(1), int(n)));
      return neg(rootN(neg(a), n));
    }
    if (isRat(a.e)) {
      const { p, q } = ratOf(a.e);
      const x = bigRoot(p, n),
        y = bigRoot(q, n);
      if (x !== null && y) return num(0, tidy([term(x, y)]));
      if (n % 2 === 0) {
        const X = bigRoot(p, n / 2),
          Y = bigRoot(q, n / 2);
        if (X !== null && Y) return sqrt(num(0, tidy([term(X, Y)])));
      }
    }
    return num(n === 3 ? Math.cbrt(a.f) : a.f ** (1 / n));
  }
  function cpow(a, b) {
    const m = Math.hypot(a.f, a.g),
      t = Math.atan2(a.g, a.f);
    if (m === 0) return b.f > 0 ? int(0) : fail();
    const r = Math.exp(b.f * Math.log(m) - b.g * t),
      u = b.g * Math.log(m) + b.f * t;
    const clean = (v) => (Math.abs(v) < 1e-14 * r ? 0 : v);
    return cx(clean(r * Math.cos(u)), null, clean(r * Math.sin(u)), null);
  }
  function pow(a, b) {
    if (b.real && Number.isInteger(b.f) && Math.abs(b.f) <= 400) {
      const n = Math.abs(b.f);
      if (a.f === 0 && a.g === 0) return b.f > 0 ? int(0) : fail();
      if (!a.real || a.e) {
        let out = int(1),
          base = a;
        let ok = true;
        try {
          for (let m = n; m; m = Math.floor(m / 2)) {
            if (m % 2) out = mul(out, base);
            if (m > 1) base = mul(base, base);
          }
        } catch (err) {
          ok = false;
        }
        if (ok) return b.f < 0 ? div(int(1), out) : a.real && !out.e ? num(a.f ** b.f) : out;
        if (b.f > 0) fail();
      }
      return num(a.f ** b.f);
    }
    if (a.real && b.real) {
      if (a.f === 0) return b.f > 0 ? int(0) : fail();
      if (isRat(b.e) && b.e.length) {
        const { p, q } = b.e[0];
        if (q <= 1000n && babs(p) <= 1000n) {
          if (a.f < 0 && q % 2n === 0n) return S.complex === 'Real' ? fail('Non-Real ERROR') : cpow(a, b);
          if (a.e || a.f < 0) {
            const r = rootN(a, Number(q));
            if (r.e || a.f < 0) return pow(r, num(0, rat(p)));
            const power = q === 2n && pow(a, num(0, rat(p)));
            if (power && power.e) return sqrt(power);
          }
        }
      }
      if (a.f < 0) return S.complex === 'Real' ? fail('Non-Real ERROR') : cpow(a, b);
      return num(a.f ** b.f);
    }
    return cpow(a, b);
  }

  // ---------- angles and trig ----------
  const perTurn = () => ({ Deg: 360, Rad: 2 * Math.PI, Gra: 400 })[S.angle];
  const toRad = (x) => (x * 2 * Math.PI) / perTurn();
  const fromRad = (x) => (x * perTurn()) / (2 * Math.PI);
  const q4 = (...ts) => ts.map(([p, q, n]) => term(big(p), big(q), n));
  const SIN = { 0: [], 15: q4([1, 4, 6], [-1, 4, 2]), 30: q4([1, 2, 1]), 45: q4([1, 2, 2]), 60: q4([1, 2, 3]), 75: q4([1, 4, 6], [1, 4, 2]), 90: q4([1, 1, 1]) };
  function sinTable(d) {
    d = ((d % 360) + 360) % 360;
    if (d > 180) return eNeg(sinTable(d - 180));
    return SIN[d > 90 ? 180 - d : d];
  }
  // whole number of degrees when the angle is an exact multiple of 15 degrees
  function nice(a) {
    if (!a.e) return null;
    let t;
    if (!a.e.length) return 0;
    if (S.angle === 'Rad') {
      if (a.e.length !== 1 || a.e[0].k !== 1 || a.e[0].n !== 1) return null;
      t = term(a.e[0].p * 180n, a.e[0].q);
    } else {
      if (!isRat(a.e)) return null;
      t = S.angle === 'Deg' ? a.e[0] : term(a.e[0].p * 9n, a.e[0].q * 10n);
    }
    return t.q === 1n && t.p % 15n === 0n ? Number(t.p % 360n) : null;
  }
  const reduce = (x) => toRad(S.angle === 'Rad' ? x : x % perTurn());
  function sin(a) {
    if (!a.real) return complexTrig('sin', a);
    const d = nice(a);
    if (d !== null) return num(0, sinTable(d));
    return num(Math.sin(reduce(a.f)));
  }
  function cos(a) {
    if (!a.real) return complexTrig('cos', a);
    const d = nice(a);
    if (d !== null) return num(0, sinTable(d + 90));
    return num(Math.cos(reduce(a.f)));
  }
  function complexTrig() {
    return fail();
  }
  const tan = (a) => {
    const d = nice(a);
    if (d !== null) return div(sin(a), cos(a));
    needReal(a);
    return num(Math.tan(reduce(a.f)));
  };
  const angleOf = (deg) => {
    if (S.angle === 'Rad') return num(0, tidy([term(big(deg), 180n, 1, 1)].filter((t) => t.p)));
    return num(0, S.angle === 'Deg' ? rat(deg) : rat(deg * 10, 9));
  };
  function inverse(kind, a) {
    needReal(a);
    if (kind !== 'atan' && Math.abs(a.f) > 1) S.complex === 'Real' ? fail(Math.abs(a.f) > 1 ? 'Math ERROR' : '') : fail();
    if (a.e)
      for (let d = kind === 'acos' ? 0 : -90; d <= (kind === 'acos' ? 180 : 90); d += 15) {
        if (kind === 'atan') {
          if (Math.abs(d) === 90) continue;
          const t = eMul(sinTable(d), eInv(sinTable(d + 90)));
          if (t && eSame(t, a.e)) return angleOf(d);
        } else if (eSame(sinTable(kind === 'acos' ? d + 90 : d), a.e)) return angleOf(d);
      }
    return num(fromRad(Math[kind](a.f)));
  }

  // ---------- special functions ----------
  const LG = [0.99999999999980993, 676.5203681218851, -1259.1392167224028, 771.32342877765313, -176.61502916214059, 12.507343278686905, -0.13857109526572012, 9.9843695780195716e-6, 1.5056327351493116e-7];
  const lfTable = [0];
  for (let i = 1; i <= 2000; i++) lfTable.push(lfTable[i - 1] + Math.log(i));
  function lgamma(x) {
    if (Number.isInteger(x) && x >= 1 && x <= 2001) return lfTable[x - 1];
    if (x < 0.5) return Math.log(Math.PI / Math.abs(Math.sin(Math.PI * x))) - lgamma(1 - x);
    if (x > 50) {
      // Stirling keeps more digits than Lanczos for large x
      const i2 = 1 / (x * x);
      return (x - 0.5) * Math.log(x) - x + 0.9189385332046727 + (1 / 12 - i2 * (1 / 360 - i2 * (1 / 1260 - i2 / 1680))) / x;
    }
    x -= 1;
    let a = LG[0];
    for (let i = 1; i < 9; i++) a += LG[i] / (x + i);
    const t = x + 7.5;
    return 0.5 * Math.log(2 * Math.PI) + (x + 0.5) * Math.log(t) - t + Math.log(a);
  }
  function gammaQ(a, x) {
    // upper regularised incomplete gamma; returns [P, Q]
    if (x <= 0) return [0, 1];
    const front = Math.exp(-x + a * Math.log(x) - lgamma(a));
    if (x < a + 1) {
      let s = 1 / a,
        t = s;
      for (let n = 1; n < 10000; n++) {
        t *= x / (a + n);
        s += t;
        if (t < s * 1e-17) break;
      }
      return [s * front, 1 - s * front];
    }
    let b = x + 1 - a,
      c = 1e300,
      d = 1 / b,
      h = d;
    for (let i = 1; i < 10000; i++) {
      const an = -i * (i - a);
      b += 2;
      d = an * d + b;
      if (Math.abs(d) < 1e-300) d = 1e-300;
      c = b + an / c;
      if (Math.abs(c) < 1e-300) c = 1e-300;
      d = 1 / d;
      const del = d * c;
      h *= del;
      if (Math.abs(del - 1) < 1e-16) break;
    }
    return [1 - front * h, front * h];
  }
  function betaI(a, b, x) {
    if (x <= 0) return 0;
    if (x >= 1) return 1;
    if (x > (a + 1) / (a + b + 2)) return 1 - betaI(b, a, 1 - x);
    const front = Math.exp(lgamma(a + b) - lgamma(a) - lgamma(b) + a * Math.log(x) + b * Math.log1p(-x)) / a;
    let c = 1,
      d = 1 - ((a + b) * x) / (a + 1);
    d = 1 / (Math.abs(d) < 1e-300 ? 1e-300 : d);
    let h = d;
    for (let m = 1; m < 5000; m++) {
      for (const an of [
        (m * (b - m) * x) / ((a + 2 * m - 1) * (a + 2 * m)),
        (-(a + m) * (a + b + m) * x) / ((a + 2 * m) * (a + 2 * m + 1)),
      ]) {
        d = 1 + an * d;
        if (Math.abs(d) < 1e-300) d = 1e-300;
        c = 1 + an / c;
        if (Math.abs(c) < 1e-300) c = 1e-300;
        d = 1 / d;
        h *= d * c;
      }
      if (Math.abs(d * c - 1) < 1e-16) break;
    }
    return front * h;
  }
  // lower and upper normal tails
  const phi = (z) => {
    const [p, q] = gammaQ(0.5, (z * z) / 2);
    return z >= 0 ? [0.5 + p / 2, q / 2] : [q / 2, 0.5 + p / 2];
  };
  function between(tail, lo, hi) {
    // probability between two limits from a [lower, upper] tail function, using the smaller tails
    if (lo > hi) return -between(tail, hi, lo);
    const a = tail(lo),
      b = tail(hi);
    return a[0] > 0.5 ? a[1] - b[1] : b[0] - a[0];
  }
  function invert(tail, p, lo, hi) {
    // solve lower tail = p by bisection on whichever tail is smaller
    const low = p <= 0.5;
    for (let i = 0; i < 400; i++) {
      const m = (lo + hi) / 2;
      if (m === lo || m === hi) break;
      if (low ? tail(m)[0] < p : tail(m)[1] > 1 - p) lo = m;
      else hi = m;
    }
    return (lo + hi) / 2;
  }
  const check = (ok, m = 'Out of Domain') => ok || fail(m);
  const isN = (n) => Number.isInteger(n) && n >= 0;
  const choose = (n, r) => {
    if (r < 0 || r > n) return 0;
    let c = 1;
    r = Math.min(r, n - r);
    if (r > 1000) return Math.exp(lgamma(n + 1) - lgamma(r + 1) - lgamma(n - r + 1));
    for (let i = 1; i <= r; i++) c = (c * (n - r + i)) / i;
    return c < 9e15 ? Math.round(c) : c;
  };
  const D = {
    normPD: (x, s = 1, m = 0) => (check(s > 0), Math.exp(-(((x - m) / s) ** 2) / 2) / (s * Math.sqrt(2 * Math.PI))),
    normCD: (a, b, s = 1, m = 0) => (check(s > 0), between(phi, (a - m) / s, (b - m) / s)),
    invNorm(area, s = 1, m = 0, tail = -1) {
      check(s > 0 && area > 0 && area < 1);
      if (tail === 0) area = (1 - area) / 2; // central: returns the lower limit
      const low = area <= 0.5 ? area : 1 - area;
      const z = invert(phi, low, -40, 0);
      const left = area <= 0.5 ? z : -z;
      return m + s * (tail === 1 ? -left : left) || m;
    },
    binPD(x, n, p) {
      check(isN(n) && n < 100000 && p >= 0 && p <= 1);
      if (!Number.isInteger(x) || x < 0 || x > n) return 0;
      if (p === 0) return x === 0 ? 1 : 0;
      if (p === 1) return x === n ? 1 : 0;
      const c = n < 1000 ? choose(n, x) : Infinity;
      const direct = c * p ** x * (1 - p) ** (n - x);
      if (Number.isFinite(direct) && p ** x > 1e-290 && (1 - p) ** (n - x) > 1e-290) return direct;
      return Math.exp(lgamma(n + 1) - lgamma(x + 1) - lgamma(n - x + 1) + x * Math.log(p) + (n - x) * Math.log1p(-p));
    },
    binCD(a, b, n, p) {
      check(isN(n) && n < 100000 && p >= 0 && p <= 1);
      a = Math.max(0, Math.ceil(a));
      b = Math.min(n, Math.floor(b));
      if (a > b) return 0;
      if (a === 0 && b === n) return 1;
      if (n > 2000 && p > 0 && p < 1) {
        const upTo = (k) => (k < 0 ? 0 : k >= n ? 1 : betaI(n - k, k + 1, 1 - p));
        return upTo(b) - upTo(a - 1);
      }
      let s = 0;
      for (let i = a; i <= b; i++) s += D.binPD(i, n, p);
      return Math.min(1, s);
    },
    invBin(area, n, p) {
      check(area >= 0 && area <= 1);
      let s = 0;
      for (let i = 0; i <= n; i++) if ((s += D.binPD(i, n, p)) >= area - 1e-14) return i;
      return n;
    },
    poiPD: (x, l) => (check(l > 0 && l < 1000), isN(x) ? Math.exp(-l + x * Math.log(l) - lgamma(x + 1)) : 0),
    poiCD(a, b, l) {
      check(l > 0 && l < 1000);
      let s = 0;
      for (let i = Math.max(0, Math.ceil(a)); i <= Math.min(Math.floor(b), l + 60 * Math.sqrt(l) + 200); i++) s += D.poiPD(i, l);
      return Math.min(1, s);
    },
    invPoi(area, l) {
      check(area >= 0 && area < 1);
      let s = 0;
      for (let i = 0; i < 1e5; i++) if ((s += D.poiPD(i, l)) >= area - 1e-14) return i;
      return fail();
    },
    geoPD: (x, p) => (check(p > 0 && p <= 1), Number.isInteger(x) && x >= 1 ? p * (1 - p) ** (x - 1) : 0),
    geoCD(a, b, p) {
      check(p > 0 && p <= 1);
      a = Math.max(1, Math.ceil(a));
      b = Math.floor(b);
      return b < a ? 0 : (1 - p) ** (a - 1) - (1 - p) ** b;
    },
    invGeo(area, p) {
      check(area >= 0 && area < 1);
      let i = Math.max(1, Math.ceil(Math.log1p(-area) / Math.log1p(-p) - 1e-9));
      return i;
    },
    hypPD(x, n, M, N) {
      check([n, M, N].every(isN) && n <= N && M <= N);
      if (!isN(x) || x > n || x > M || n - x > N - M) return 0;
      const l = (a, b) => lgamma(a + 1) - lgamma(b + 1) - lgamma(a - b + 1);
      if (N < 60) return (choose(M, x) * choose(N - M, n - x)) / choose(N, n);
      return Math.exp(l(M, x) + l(N - M, n - x) - l(N, n));
    },
    hypCD(a, b, n, M, N) {
      let s = 0;
      for (let i = Math.max(0, Math.ceil(a)); i <= Math.min(n, Math.floor(b)); i++) s += D.hypPD(i, n, M, N);
      return Math.min(1, s);
    },
    invHyp(area, n, M, N) {
      let s = 0;
      for (let i = 0; i <= n; i++) if ((s += D.hypPD(i, n, M, N)) >= area - 1e-14) return i;
      return n;
    },
    tPD: (x, v) => (check(v > 0), Math.exp(lgamma((v + 1) / 2) - lgamma(v / 2) - ((v + 1) / 2) * Math.log1p((x * x) / v)) / Math.sqrt(v * Math.PI)),
    tTail: (v) => (t) => {
      const q = betaI(v / 2, 0.5, v / (v + t * t)) / 2;
      return t >= 0 ? [1 - q, q] : [q, 1 - q];
    },
    tCD: (a, b, v) => (check(v > 0), between(D.tTail(v), a, b)),
    invT: (p, v) => (check(p > 0 && p < 1 && v > 0), p === 0.5 ? 0 : p < 0.5 ? invert(D.tTail(v), p, -1e10, 0) : -invert(D.tTail(v), 1 - p, -1e10, 0)),
    chiPD: (x, v) => (check(v > 0), x < 0 ? 0 : x === 0 ? (v === 2 ? 0.5 : v < 2 ? fail() : 0) : Math.exp((v / 2 - 1) * Math.log(x) - x / 2 - (v / 2) * Math.LN2 - lgamma(v / 2))),
    chiTail: (v) => (x) => gammaQ(v / 2, x / 2),
    chiCD: (a, b, v) => (check(v > 0), between(D.chiTail(v), Math.max(0, a), Math.max(0, b))),
    invChi: (p, v) => (check(p > 0 && p < 1 && v > 0), invert(D.chiTail(v), p, 0, 20 * v + 2000)),
    fPD(x, a, b) {
      check(a > 0 && b > 0);
      if (x <= 0) return 0;
      return Math.exp(lgamma((a + b) / 2) - lgamma(a / 2) - lgamma(b / 2) + (a / 2) * Math.log(a / b) + (a / 2 - 1) * Math.log(x) - ((a + b) / 2) * Math.log1p((a * x) / b));
    },
    fTail: (a, b) => (x) => (x <= 0 ? [0, 1] : [betaI(a / 2, b / 2, (a * x) / (a * x + b)), betaI(b / 2, a / 2, b / (a * x + b))]),
    fCD: (lo, hi, a, b) => (check(a > 0 && b > 0), between(D.fTail(a, b), lo, hi)),
    invF: (p, a, b) => (check(p > 0 && p < 1 && a > 0 && b > 0), invert(D.fTail(a, b), p, 0, 1e9)),
  };

  // ---------- numerical calculus ----------
  const XK = [0.991455371120812639206854697526329, 0.949107912342758524526189684047851, 0.864864423359769072789712788640926, 0.741531185599394439863864773280788, 0.58608723546769113029414483825873, 0.405845151377397166906606412076961, 0.207784955007898467600689403773245, 0];
  const WK = [0.022935322010529224963732008058970, 0.063092092629978553290700663189204, 0.104790010322250183839876322541518, 0.140653259715525918745189590510238, 0.16900472663926790282829543662485, 0.190350578064785409913256402421014, 0.204432940075298892414161999234649, 0.209482141084727828012999174891714];
  const WG = [0.129484966168869693270611432679082, 0.27970539148927666790146777142378, 0.381830050505118944950369775488975, 0.417959183673469387755102040816327];
  function gk(f, a, b) {
    const c = (a + b) / 2,
      h = (b - a) / 2;
    let k = 0,
      g = 0,
      size = 0;
    for (let i = 0; i < 8; i++) {
      const u = f(c - h * XK[i]);
      const v = i === 7 ? 0 : f(c + h * XK[i]);
      k += WK[i] * (u + v);
      size += WK[i] * (Math.abs(u) + Math.abs(v));
      if (i % 2) g += WG[(i - 1) / 2] * (u + v);
    }
    return { a, b, v: k * h, err: Math.abs((k - g) * h), size: size * Math.abs(h) };
  }
  function integrate(f, a, b, tol = 1e-13) {
    if (a === b) return 0;
    const parts = [gk(f, a, b)];
    for (let i = 0; i < 1500; i++) {
      let total = 0,
        err = 0,
        size = 0,
        worst = 0;
      parts.forEach((p, j) => {
        total += p.v;
        err += p.err;
        size += p.size;
        if (p.err > parts[worst].err) worst = j;
      });
      if (!Number.isFinite(total)) fail();
      if (err <= tol * Math.max(Math.abs(total), size * 1e-2, 1e-30) || err < 1e-15 * size) return Math.abs(total) < 1e-14 * size ? 0 : total;
      const p = parts[worst],
        m = (p.a + p.b) / 2;
      if (m === p.a || m === p.b) break;
      parts.splice(worst, 1, gk(f, p.a, m), gk(f, m, p.b));
    }
    const total = parts.reduce((s, p) => s + p.v, 0);
    const err = parts.reduce((s, p) => s + p.err, 0);
    // a part that will not settle means the area is infinite or undefined
    return err < 1e-6 * Math.max(1, Math.abs(total)) ? total : fail('Time Out');
  }
  function derivative(f, x, order = 1) {
    // Ridders' extrapolation, keeping the estimate with the smallest error over several starting steps
    let best = NaN,
      bestErr = Infinity;
    const f0 = f(x);
    if (!Number.isFinite(f0)) fail();
    for (const start of [0.4, 0.1, 0.02, 0.004]) {
      let h = start * Math.max(1, Math.abs(x) / 4);
      const table = [];
      for (let i = 0; i < 12; i++, h /= 1.6) {
        const v = order === 1 ? (f(x + h) - f(x - h)) / (2 * h) : (f(x + h) - 2 * f0 + f(x - h)) / (h * h);
        table[i] = [v];
        if (!Number.isFinite(v)) continue;
        let fac = 2.56;
        for (let j = 1; j <= i; j++) {
          table[i][j] = (table[i][j - 1] * fac - table[i - 1][j - 1]) / (fac - 1);
          fac *= 2.56;
          const e = Math.max(Math.abs(table[i][j] - table[i][j - 1]), Math.abs(table[i][j] - table[i - 1][j - 1]));
          if (e < bestErr) [bestErr, best] = [e, table[i][j]];
        }
      }
    }
    if (order === 1 && Number.isFinite(best)) {
      // a corner such as |x| at 0 has different slopes on each side
      const h = 1e-6 * Math.max(1, Math.abs(x));
      const l = (f0 - f(x - h)) / h,
        r = (f(x + h) - f0) / h;
      if (Math.abs(l - r) > 1e-2 * Math.max(1, Math.abs(l), Math.abs(r)) && Math.abs(l - r) > 100 * h * Math.abs(derivative(f, x + 50 * h, 2) || 0)) fail();
    }
    if (!Number.isFinite(best) || bestErr > 1e-4 * Math.max(1, Math.abs(best))) fail();
    return Math.abs(best) < 1e-12 && bestErr < 1e-10 ? 0 : best;
  }
  function bisect(f, a, b) {
    let fa = f(a);
    if (fa === 0) return a;
    for (let i = 0; i < 200; i++) {
      const m = (a + b) / 2;
      if (m === a || m === b) break;
      const fm = f(m);
      if (fm === 0) return m;
      if (fm > 0 === fa > 0) [a, fa] = [m, fm];
      else b = m;
    }
    return Math.abs(f(a)) < Math.abs(f(b)) ? a : b;
  }
  function golden(f, a, b) {
    const g = (Math.sqrt(5) - 1) / 2;
    let c = b - g * (b - a),
      d = a + g * (b - a);
    for (let i = 0; i < 90; i++) {
      if (f(c) < f(d)) b = d;
      else a = c;
      c = b - g * (b - a);
      d = a + g * (b - a);
    }
    const x = (a + b) / 2;
    // the turning point itself is far sharper on the derivative than on the function
    try {
      const h = 1e-3 * Math.max(1, Math.abs(x)),
        df = (t) => derivative(f, t);
      if (df(x - h) * df(x + h) < 0) return tidyFloat(bisect(df, x - h, x + h));
    } catch (e) {
      /* a corner: keep the golden section answer */
    }
    return tidyFloat(x, 1e-7);
  }
  // Snap a numerical answer to a short decimal when it is within its own error of one
  function tidyFloat(x, tol = 1e-11) {
    if (Math.abs(x) < tol) return 0;
    const r = Number(x.toPrecision(tol > 1e-9 ? 6 : 10));
    return Math.abs(r - x) <= tol * Math.max(1, Math.abs(x)) ? r : x;
  }
  function roots(f, a, b, steps = 1200) {
    const out = [];
    const put = (r) => {
      r = tidyFloat(r);
      if (Math.abs(r) < (b - a) * 1e-12) r = 0;
      if (r >= a - 1e-12 && r <= b + 1e-12 && !out.some((o) => Math.abs(o - r) < (b - a) * 1e-7)) out.push(r);
    };
    const xs = [],
      ys = [];
    for (let i = 0; i <= steps; i++) {
      xs.push(a + ((b - a) * i) / steps);
      ys.push(f(xs[i]));
    }
    const typical = [...ys].filter(Number.isFinite).map(Math.abs).sort((p, q) => p - q);
    const scale = typical[Math.floor(typical.length / 2)] || 1;
    for (let i = 0; i <= steps; i++) {
      if (ys[i] === 0) put(xs[i]);
      if (i && ys[i] * ys[i - 1] < 0) {
        const r = bisect(f, xs[i - 1], xs[i]);
        // a sign change across an asymptote is not a root
        if (Math.abs(f(r)) <= Math.max(Math.abs(ys[i]), Math.abs(ys[i - 1]))) put(r);
      }
      if (i > 1 && ys[i - 1] !== 0 && ys[i] * ys[i - 1] > 0 && ys[i - 2] * ys[i - 1] > 0) {
        const s = Math.sign(ys[i - 1]);
        if (s * ys[i - 1] <= s * ys[i] && s * ys[i - 1] <= s * ys[i - 2]) {
          const g = (t) => s * f(t);
          const m = golden(g, xs[i - 2], xs[i]);
          if (Math.abs(f(m)) < 1e-11 * Math.max(scale, 1e-3)) put(m);
          else if (g(m) < 0) {
            put(bisect(f, xs[i - 2], m));
            put(bisect(f, m, xs[i]));
          }
        }
      }
    }
    return out.sort((p, q) => p - q);
  }

  // ---------- reading an entry ----------
  // An entry is a row: a list of tokens (strings) and templates ({k: name, r: [rows]}).
  const PREFIX = ['sin', 'cos', 'tan', 'asin', 'acos', 'atan', 'sinh', 'cosh', 'tanh', 'asinh', 'acosh', 'atanh', 'ln', 'log', 'sqrt', 'cbrt'];
  const FUNCS = [...PREFIX, 'exp', 'abs', 'Int', 'Frac', 'Intg', 'Rnd', 'RndFix', 'GCD', 'LCM', 'MOD', 'root', 'logb', 'int', 'diff', 'diff2', 'sum', 'SolveN', 'Solve', 'FMin', 'FMax', 'RanInt#', 'RanNorm#', 'RanBin#', 'RanList#', 'Pol', 'Rec', 'Arg', 'Conjg', 'ReP', 'ImP',
    'Det', 'Trn', 'Identity', 'Ref', 'Rref', 'Augment', 'Dim', 'DotP', 'CrossP', 'Angle', 'UnitV', 'Norm', 'Min', 'Max', 'Mean', 'Median', 'Sum', 'Prod', 'Cuml', 'Percent', 'ΔList', 'Seq', 'StdDev', 'StdDevσ', 'Variance', 'Varianceσ',
    'NormPD', 'NormCD', 'InvNormCD', 'BinomialPD', 'BinomialCD', 'InvBinomialCD', 'PoissonPD', 'PoissonCD', 'InvPoissonCD', 'GeoPD', 'GeoCD', 'InvGeoCD', 'HypergeoPD', 'HypergeoCD', 'InvHypergeoCD', 'tPD', 'tCD', 'InvTCD', 'ChiPD', 'ChiCD', 'InvChiCD', 'FPD', 'FCD', 'InvFCD', 'P', 'Q', 'R', 'frac', 'mixed'];
  const FSET = new Set([...FUNCS, 'MOD_Exp', 'RanSamp#', 'List→Mat', 'Mat→List']);
  // engineering symbols: the letter is kept in brackets so that it is not taken for a variable
  const ENGINEER = Object.fromEntries([...'fpnμmkMGTPE'].map((c, i) => [`⟪${c}⟫`, 3 * (i < 5 ? i - 5 : i - 4)]));
  // unit: [kind, size in the kind's own base unit, zero point]
  const UNIT = {};
  const units = (kind, all) => all.forEach(([name, size, zero = 0]) => (UNIT[`[${name}]`] = [kind, size, zero]));
  units('Length', [['fm', 1e-15], ['Å', 1e-10], ['μm', 1e-6], ['mm', 1e-3], ['cm', 0.01], ['m', 1], ['km', 1000], ['AU', 149597870700], ['l.y.', 9460730472580800], ['pc', 3.0856775814913673e16], ['Mil', 2.54e-5], ['in', 0.0254], ['ft', 0.3048], ['yd', 0.9144], ['fath', 1.8288], ['rd', 5.0292], ['mile', 1609.344], ['n mile', 1852]]);
  units('Area', [['cm²', 1e-4], ['m²', 1], ['ha', 1e4], ['km²', 1e6], ['in²', 6.4516e-4], ['ft²', 0.09290304], ['yd²', 0.83612736], ['acre', 4046.8564224], ['mile²', 2589988.110336]]);
  units('Volume', [['cm³', 1e-6], ['mL', 1e-6], ['L', 1e-3], ['m³', 1], ['in³', 1.6387064e-5], ['ft³', 0.028316846592], ['fl_oz(UK)', 2.84130625e-5], ['fl_oz(US)', 2.95735295625e-5], ['gal(US)', 0.003785411784], ['gal(UK)', 0.00454609], ['pt', 4.73176473e-4], ['qt', 9.46352946e-4], ['tsp', 4.92892159375e-6], ['tbsp', 1.478676478125e-5], ['cup', 2.365882365e-4]]);
  units('Time', [['ns', 1e-9], ['μs', 1e-6], ['ms', 1e-3], ['s', 1], ['min', 60], ['h', 3600], ['day', 86400], ['week', 604800], ['yr', 31536000], ['s-yr', 31558149.54], ['t-yr', 31556925.19]]);
  units('Temperature', [['°C', 1, 273.15], ['K', 1], ['°F', 5 / 9, 459.67 * (5 / 9)], ['°R', 5 / 9]]);
  units('Velocity', [['m/s', 1], ['km/h', 1 / 3.6], ['knot', 1852 / 3600], ['ft/s', 0.3048], ['mile/h', 0.44704]]);
  units('Mass', [['u', 1.6605390666e-27], ['mg', 1e-6], ['g', 1e-3], ['kg', 1], ['mton', 1000], ['oz', 0.028349523125], ['lb', 0.45359237], ['slug', 14.593902937], ['ton(short)', 907.18474], ['ton(long)', 1016.0469088]]);
  units('Force', [['N', 1], ['lbf', 4.4482216152605], ['tonf', 9964.01641818352], ['dyne', 1e-5], ['kgf', 9.80665]]);
  units('Pressure', [['Pa', 1], ['kPa', 1000], ['mmH₂O', 9.80665], ['mmHg', 133.322387415], ['atm', 101325], ['inH₂O', 249.08891], ['inHg', 3386.388640341], ['lbf/in²', 6894.757293168], ['bar', 1e5], ['kgf/cm²', 98066.5]]);
  units('Energy', [['eV', 1.602176634e-19], ['J', 1], ['calth', 4.184], ['cal15', 4.1855], ['calIT', 4.1868], ['kcalth', 4184], ['kcal15', 4185.5], ['kcalIT', 4186.8], ['l-atm', 101.325], ['kW·h', 3.6e6], ['ft·lbf', 1.3558179483314], ['Btu', 1055.05585262], ['erg', 1e-7], ['kgf·m', 9.80665]]);
  units('Power', [['W', 1], ['calth/s', 4.184], ['hp', 745.69987158227], ['ft·lbf/s', 1.3558179483314], ['Btu/min', 17.584264210333]]);
  // Turns typed text into a row, for tests and for the computer keyboard
  function tokenize(s) {
    const out = [];
    const re = /\s+|(Ran#|Ans|(?:Mat|Vct|List) ?(?:Ans|[A-Z]|\d+)|[A-Za-zΔσ]+\d?#?\(|\d|->|<=|>=|≤|≥|[^])/gy;
    let m;
    while ((m = re.exec(s))) if (m[1]) out.push({ '*': '×', '/': '÷', '-': '−', '->': '→', '<=': '≤', '>=': '≥' }[m[1]] || m[1]);
    return out;
  }
  const isVar = (t) => typeof t === 'string' && /^([A-Zxrθnt]|[uvw][01]|§[A-Z]\d+)$/.test(t);
  function parse(row) {
    let i = 0;
    const at = () => row[i];
    const bad = () => fail('Syntax ERROR');
    const take = (t) => (row[i] === t ? (i++, true) : false);
    const sub = (r) => (r.length ? parse(r) : bad());
    function statement() {
      let e = relation();
      while (take('→')) {
        const t = row[i++];
        if (isVar(t)) {
          e = ['store', e, t];
          // 10→A~F puts the value in every letter from A to F
          if (take('~')) {
            const code = (v) => (v || '').toUpperCase().charCodeAt(0);
            const last = row[i++];
            if (!/^[A-Zx]$/.test(last || '') || !/^[A-Zx]$/.test(t) || code(last) <= code(t)) bad();
            for (let c = code(t) + 1; c <= code(last); c++) e = ['store', e, c === 88 ? 'x' : String.fromCharCode(c)];
          }
        }
        else if (/^(Mat|Vct|List)/.test(t || '')) {
          const ix = at() === '[' ? index() : null;
          e = ['store', e, t.replace(' ', ''), ix];
        } else bad();
      }
      if (i < row.length) bad();
      return e;
    }
    function relation() {
      const parts = [sum()];
      const ops = [];
      while (['=', '<', '>', '≤', '≥', '≠'].includes(at())) {
        ops.push(row[i++]);
        parts.push(sum());
      }
      return ops.length ? ['rel', ops, parts] : parts[0];
    }
    function sum() {
      let e = product();
      while (at() === '+' || at() === '−') e = ['bin', row[i++], e, product()];
      return e;
    }
    function product() {
      let e = combos();
      while (at() === '×' || at() === '÷' || at() === 'Rmdr' || at() === 'Int÷') e = ['bin', row[i++], e, combos()];
      return e;
    }
    function combos() {
      let e = implied();
      while (['nPr', 'nCr', '∠'].includes(at())) e = ['bin', row[i++], e, implied()];
      return e;
    }
    const starts = () => {
      const t = at();
      if (t === undefined) return false;
      if (typeof t === 'object') return t.k !== 'pow';
      return /^[0-9.(πeiA-Zxrθntuvwy§{[]/.test(t) && !['nPr', 'nCr', 'Rmdr', 'Int÷'].includes(t) ? true : FSET.has(t.slice(0, -1)) && t.endsWith('(');
    };
    function implied() {
      let e = signed();
      while (starts()) e = ['bin', '×', e, postfix()];
      return e;
    }
    function signed() {
      if (take('−')) return ['neg', implied()];
      if (take('+')) return implied();
      return postfix();
    }
    function index() {
      i++;
      const ix = [relation()];
      while (take(',')) ix.push(relation());
      if (!take(']')) bad();
      return ix;
    }
    function postfix() {
      let e = atom();
      for (;;) {
        const t = at();
        if (t && t.k === 'pow') {
          i++;
          e = ['bin', '^', e, sub(t.r[0])];
        } else if (take('^')) e = ['bin', '^', e, at() === '−' ? (i++, ['neg', atom()]) : atom()];
        else if (take('²')) e = ['bin', '^', e, ['num', int(2)]];
        else if (take('⁻¹')) e = ['bin', '^', e, ['num', int(-1)]];
        else if (take('×₁₀')) {
          const p = at();
          let n;
          if (p && p.k === 'pow') (i++, (n = sub(p.r[0])));
          else n = take('−') ? ['neg', atom()] : atom();
          e = ['bin', '×', e, ['bin', '^', ['num', int(10)], n]];
        } else if (ENGINEER[t]) {
          i++;
          e = ['bin', '×', e, ['bin', '^', ['num', int(10)], ['num', int(ENGINEER[t])]]];
        } else if (UNIT[t]) {
          i++;
          const to = take('⇨') && row[i++];
          if (!UNIT[to] || UNIT[to][0] !== UNIT[t][0]) bad();
          e = ['call', 'convert', [e], [t, to]];
        } else if (take('!')) e = ['call', 'fact', [e]];
        else if (take('%')) e = ['bin', '÷', e, ['num', int(100)]];
        else if (t === '°' || t === 'ʳ' || t === 'ᵍ') {
          i++;
          if (t === '°' && /^[0-9.]/.test(at() || '')) {
            // degrees, minutes, seconds
            const m = atom();
            take('°') || take('′') || bad();
            e = ['bin', '+', e, ['bin', '÷', m, ['num', int(60)]]];
            if (/^[0-9.]/.test(at() || '')) {
              const s = atom();
              take('°') || take('″') || bad();
              e = ['bin', '+', e, ['bin', '÷', s, ['num', int(3600)]]];
            }
          } else e = ['call', 'unit', [e], t];
        } else return e;
      }
    }
    function args(end) {
      const a = [];
      if (take(end)) return a;
      do a.push(relation());
      while (take(','));
      if (!take(end) && i < row.length) bad();
      return a;
    }
    function atom() {
      const t = row[i++];
      if (t === undefined) bad();
      if (typeof t === 'object') {
        if (t.k === 'mat') return ['mat', t.r.map((r) => r.map(sub))];
        if (!FSET.has(t.k)) bad();
        return ['call', t.k, t.r.map(sub)];
      }
      if (/^[0-9.]$/.test(t)) {
        let s = t;
        while (typeof at() === 'string' && /^[0-9.]$/.test(at())) s += row[i++];
        if (!/^(\d+\.?\d*|\.\d+)$/.test(s)) bad();
        const [w, d = ''] = s.split('.');
        const e = s.length < 38 ? [term(big((w || '0') + d), 10n ** big(d.length))].filter((x) => x.p) : null;
        return ['num', num(Number(s), e)];
      }
      if (t === '(') {
        const e = relation();
        if (!take(')') && i < row.length) bad();
        return e;
      }
      if (t === '{') return ['list', args('}')];
      if (t === '[') {
        const rows = [];
        while (take('[')) rows.push(args(']'));
        if (!take(']')) bad();
        return ['mat', rows];
      }
      if (t === 'π') return ['num', PI];
      if (t === 'e') return ['num', num(Math.E)];
      if (t === 'i') return ['i'];
      if (t === 'Ans' || isVar(t)) return ['var', t];
      if (/^y\d+$/.test(t)) return ['fn', Number(t.slice(1)), take('(') ? args(')')[0] || bad() : ['var', 'x']];
      if (t === 'Ran#') return ['ran'];
      if (/^(Mat|Vct|List)/.test(t)) {
        const e = ['var', t.replace(' ', '')];
        return at() === '[' ? ['idx', e, index()] : e;
      }
      if (t.endsWith('(') && FSET.has(t.slice(0, -1))) return ['call', t.slice(0, -1), args(')')];
      return bad();
    }
    return statement();
  }

  // ---------- working an entry out ----------
  const isNum = (v) => v instanceof Num;
  const isList = (v) => Array.isArray(v) && !Array.isArray(v[0]) && !v.mat;
  const mat = (rows) => Object.assign(rows, { mat: true });
  const scalar = (v) => (isNum(v) ? v : fail('Argument ERROR'));
  const lift = (f) =>
    function go(a, b) {
      if (isNum(a) && (b === undefined || isNum(b))) return f(a, b);
      if (isList(a) && b === undefined) return a.map((v) => f(v));
      if (a.mat || b?.mat) fail('Argument ERROR');
      if (isList(a) && isList(b)) return a.length === b.length ? a.map((v, i) => f(v, b[i])) : fail('Dimension ERROR');
      return isList(a) ? a.map((v) => f(v, b)) : b.map((v) => f(a, v));
    };
  const mmul = (a, b) => {
    if (a[0].length !== b.length) fail('Dimension ERROR');
    return mat(a.map((r) => b[0].map((_, j) => r.reduce((s, v, k) => add(s, mul(v, b[k][j])), int(0)))));
  };
  const square = (m) => (m.mat && m.length === m[0].length ? m : fail('Dimension ERROR'));
  const identity = (n) => mat(Array.from({ length: n }, (_, i) => Array.from({ length: n }, (_, j) => int(i === j ? 1 : 0))));
  const tiny = (v, size) => v.f === 0 && v.g === 0 ? true : !v.e && Math.hypot(v.f, v.g) < 1e-13 * size;
  function reduceRows(m, full, width = m[0].length) {
    m = mat(m.map((r) => [...r]));
    const size = Math.max(1e-300, ...m.flat().map((v) => Math.abs(v.f)));
    let det = int(1),
      r = 0;
    const pivots = [];
    for (let c = 0; c < width && r < m.length; c++) {
      let p = -1;
      for (let i = r; i < m.length; i++) if (!tiny(m[i][c], size) && (p < 0 || Math.abs(m[i][c].f) > Math.abs(m[p][c].f))) p = i;
      if (p < 0) {
        det = int(0);
        continue;
      }
      if (p !== r) {
        [m[p], m[r]] = [m[r], m[p]];
        det = neg(det);
      }
      det = mul(det, m[r][c]);
      const lead = m[r][c];
      m[r] = m[r].map((v) => div(v, lead));
      for (let i = full ? 0 : r + 1; i < m.length; i++) {
        if (i === r) continue;
        const k = m[i][c];
        m[i] = m[i].map((v, j) => (j === c ? int(0) : sub(v, mul(k, m[r][j]))));
      }
      pivots.push(c);
      r++;
    }
    return { m, det: r < m.length ? int(0) : det, pivots };
  }
  const inverseMat = (m) => {
    const n = square(m).length,
      { m: out, pivots } = reduceRows(m.map((r, i) => [...r, ...identity(n)[i]]), true, n);
    return pivots.length === n ? mat(out.map((r) => r.slice(n))) : fail();
  };
  function binary(op, a, b) {
    if (a.mat || b.mat) {
      if (op === '+' || op === '−') {
        if (!a.mat || !b.mat || a.length !== b.length || a[0].length !== b[0].length) fail('Dimension ERROR');
        return mat(a.map((r, i) => r.map((v, j) => (op === '+' ? add : sub)(v, b[i][j]))));
      }
      if (op === '×') return a.mat && b.mat ? mmul(a, b) : a.mat ? mat(a.map((r) => r.map((v) => mul(v, b)))) : binary('×', b, a);
      if (op === '÷' && !b.mat) return mat(a.map((r) => r.map((v) => div(v, b))));
      if (op === '^' && !b.mat) {
        let n = whole(b),
          base = n < 0 ? inverseMat(a) : square(a),
          out = identity(a.length);
        for (n = Math.abs(n); n; n = Math.floor(n / 2), base = n ? mmul(base, base) : base) if (n % 2) out = mmul(out, base);
        return out;
      }
      fail('Argument ERROR');
    }
    return lift(BIN[op])(a, b);
  }
  const counts = (n, r) => {
    n = whole(n);
    r = whole(r);
    return n < 0 || r < 0 || r > n || n >= 1e10 ? fail() : [n, r];
  };
  const bigNum = (b) => (b < 10n ** 100n ? num(Number(b), b < LIMIT ? rat(b) : null) : fail());
  const BIN = {
    '+': add,
    '−': sub,
    '×': mul,
    '÷': div,
    '^': pow,
    nPr(n, r) {
      [n, r] = counts(n, r);
      let p = 1n;
      for (let k = 0; k < r; k++) if ((p *= big(n - k)) > 10n ** 100n) fail();
      return bigNum(p);
    },
    nCr(n, r) {
      [n, r] = counts(n, r);
      let c = 1n;
      for (let k = 1; k <= Math.min(r, n - r); k++) if ((c = (c * big(n - Math.min(r, n - r) + k)) / big(k)) > 10n ** 100n) fail();
      return bigNum(c);
    },
    '∠': (r, t) => mul(r, S.complex === 'Real' ? fail('Non-Real ERROR') : cx(cos(t).f, cos(t).e, sin(t).f, sin(t).e)),
    Rmdr: (a, b) => int(((whole(a) % whole(b)) + Math.abs(whole(b))) % Math.abs(whole(b))),
    'Int÷': (a, b) => int(Math.floor(whole(a) / whole(b))),
  };
  const real1 = (f) => (a) => num(f(needReal(a).f));
  function logb(b, a) {
    needReal(a);
    needReal(b);
    if (b.f <= 0 || b.f === 1) fail();
    if (a.f <= 0) return a.f === 0 || S.complex === 'Real' ? fail(a.f === 0 ? 'Math ERROR' : 'Non-Real ERROR') : fail();
    if (isRat(a.e) && isRat(b.e))
      for (let q = 1; q <= 6; q++) {
        const p = Math.round((q * Math.log(a.f)) / Math.log(b.f));
        if (Math.abs(p) > 200 || Math.abs((q * Math.log(a.f)) / Math.log(b.f) - p) > 1e-9) continue;
        const l = pow(b, int(p)),
          r = pow(a, int(q));
        if (l.e && r.e && eSame(l.e, r.e)) return num(0, rat(p, q));
      }
    return num(b.f === 10 ? Math.log10(a.f) : b.f === 2 ? Math.log2(a.f) : Math.log(a.f) / Math.log(b.f));
  }
  const ln = (a) => {
    if (!a.real || (a.f < 0 && S.complex !== 'Real')) return cx(Math.log(Math.hypot(a.f, a.g)), null, Math.atan2(a.g, a.f), null);
    if (a.f <= 0) fail(a.f < 0 ? 'Non-Real ERROR' : 'Math ERROR');
    return a.e && eSame(a.e, rat(1)) ? int(0) : num(Math.log(a.f));
  };
  const step = (f) => (a) => {
    needReal(a);
    if (isRat(a.e)) {
      const { p, q } = ratOf(a.e);
      return num(0, tidy([f.big(p, q)].filter((t) => t.p)));
    }
    return num(f.num(a.f));
  };
  const trunc = step({ big: (p, q) => term(p / q, 1n), num: Math.trunc });
  const floor = step({ big: (p, q) => term((p - (((p % q) + q) % q)) / q, 1n), num: Math.floor });
  const gc = (a, b) => int(gcd(whole(a), whole(b)));
  const normal = () => {
    let u;
    while (!(u = Math.random()));
    return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * Math.random());
  };
  const vec = (v) => (v.mat && (v.length === 1 || v[0].length === 1) ? v.flat() : fail('Argument ERROR'));
  const dot = (a, b) => (a.length === b.length ? a.reduce((s, v, i) => add(s, mul(v, b[i])), int(0)) : fail('Dimension ERROR'));
  const list = (v) => (isList(v) ? v : fail('Argument ERROR'));
  const total = (l) => list(l).reduce(add, int(0));
  const mean = (l) => div(total(l), int(l.length || fail()));
  const spread = (l, ddof) => {
    if (list(l).length <= ddof) fail();
    const m = mean(l);
    return div(l.reduce((s, v) => add(s, mul(sub(v, m), sub(v, m))), int(0)), int(l.length - ddof));
  };
  const byValue = (l) => [...list(l)].sort((a, b) => a.f - b.f);
  // Distribution functions take plain floats, and a list for the first value gives a list back
  const dist = (f) => (first, ...rest) => {
    const r = rest.map((v) => needReal(scalar(v)).f);
    return isList(first) ? first.map((v) => num(f(v.f, ...r))) : num(f(needReal(scalar(first)).f, ...r));
  };
  // CDs accept (x, parameters) or (lower, upper, parameters)
  const cd = (f, params, from = 0) => (...a) => {
    if (a.length === params + 1) a = [int(from), ...a];
    if (a.length !== params + 2) fail('Argument ERROR');
    return dist(f)(...a);
  };
  const rnd = (a) => {
    const m = S.display.match(/^(Fix|Sci)(\d+)$/);
    const f = m ? (m[1] === 'Fix' ? Number(fix(a.f, +m[2])) : Number(a.f.toPrecision(+m[2]))) : Number(a.f.toPrecision(10));
    return decimalNum(f);
  };
  const decimalNum = (f) => {
    const s = String(f);
    return /^-?\d+(\.\d+)?$/.test(s) ? num(f, tidy([term(big(s.replace('.', '')), 10n ** big((s.split('.')[1] || '').length))].filter((t) => t.p))) : num(f);
  };
  const F = {
    sin, cos, tan,
    asin: (a) => inverse('asin', a), acos: (a) => inverse('acos', a), atan: (a) => inverse('atan', a),
    sinh: real1(Math.sinh), cosh: real1(Math.cosh), tanh: real1(Math.tanh),
    asinh: real1(Math.asinh), acosh: real1((x) => (x < 1 ? fail() : Math.acosh(x))), atanh: real1((x) => (Math.abs(x) >= 1 ? fail() : Math.atanh(x))),
    ln, log: (a) => logb(int(10), a), sqrt, cbrt: (a) => rootN(a, 3), exp: (a) => pow(num(Math.E), a),
    abs: (a) => (a.real ? (a.f < 0 ? neg(a) : a) : sqrt(add(mul(num(a.f, a.e), num(a.f, a.e)), mul(num(a.g, a.h), num(a.g, a.h))))),
    Int: trunc, Intg: floor, Frac: (a) => sub(a, trunc(a)), Rnd: (a) => rnd(needReal(a)),
    fact(a) {
      const n = whole(a);
      if (n < 0 || n > 69) fail();
      let p = 1n;
      for (let k = 2n; k <= big(n); k++) p *= k;
      return bigNum(p);
    },
    Arg: (a) => (a.f === 0 && a.g === 0 ? int(0) : a.f === 0 ? angleOf(a.g > 0 ? 90 : -90) : a.f > 0 ? F.atan(div(num(a.g, a.h), num(a.f, a.e))) : add(F.atan(div(num(a.g, a.h), num(a.f, a.e))), angleOf(a.g >= 0 ? 180 : -180))),
    Conjg: (a) => cx(a.f, a.e, -a.g, eNeg(a.h)), ReP: (a) => num(a.f, a.e), ImP: (a) => num(a.g, a.h),
    P: real1((z) => phi(z)[0]), Q: real1((z) => Math.abs(phi(z)[0] - 0.5)), R: real1((z) => phi(z)[1]),
  };
  const F2 = {
    root: (n, a) => (Number.isInteger(n.f) ? rootN(a, n.f) : pow(a, div(int(1), n))),
    logb, GCD: gc, frac: div,
    LCM: (a, b) => int(Math.abs(whole(a) * whole(b)) / (gcd(whole(a), whole(b)) || fail())),
    MOD: (a, b) => sub(a, mul(b, floor(div(a, b)))),
    RndFix: (a, n) => decimalNum(Number(fix(a.f, whole(n)))),
  };
  const G = {
    mixed: (w, n, d) => (w.f < 0 ? sub(w, div(n, d)) : add(w, div(n, d))),
    Pol: (x, y) => [F.abs(cx(x.f, x.e, y.f, y.e)), F.Arg(cx(x.f, x.e, y.f, y.e))],
    Rec: (r, t) => [mul(r, cos(t)), mul(r, sin(t))],
    'RanInt#': (a, b, n) => {
      const one = () => int(whole(a) + Math.floor(Math.random() * (whole(b) - whole(a) + 1)));
      return n ? Array.from({ length: whole(n) }, one) : one();
    },
    'RanNorm#': (s, m, n) => (n ? Array.from({ length: whole(n) }, () => num(m.f + s.f * normal())) : num(m.f + s.f * normal())),
    'RanBin#': (n, p, k) => {
      const one = () => int(Array.from({ length: whole(n) }, () => Math.random() < p.f).filter(Boolean).length);
      return k ? Array.from({ length: whole(k) }, one) : one();
    },
    MOD_Exp(n, p, m) {
      let [b, k, q] = [n, p, m].map((v) => BigInt(whole(v)));
      if (k < 0n || q <= 0n) fail('Argument ERROR');
      let r = 1n % q;
      for (b = ((b % q) + q) % q; k > 0n; k >>= 1n, b = (b * b) % q) if (k & 1n) r = (r * b) % q;
      return int(Number(r));
    },
    'RanSamp#'(l, n, once) {
      const left = [...list(l)],
        k = whole(n);
      if (k < 1 || (once?.f && k > left.length)) fail('Argument ERROR');
      return Array.from({ length: k }, () => (once?.f ? left.splice(Math.floor(Math.random() * left.length), 1)[0] : left[Math.floor(Math.random() * left.length)]));
    },
    'List→Mat': (...ls) => (ls.every((l) => list(l).length === ls[0].length) ? mat(ls[0].map((_, i) => ls.map((l) => l[i]))) : fail('Dimension ERROR')),
    'Mat→List': (m, n) => m.map((r) => r[whole(n) - 1] || fail('Dimension ERROR')),
    'RanList#': (n) => Array.from({ length: whole(n) }, () => num(Math.random())),
    Det: (m) => reduceRows(square(m), false).det, Trn: (m) => mat(m[0].map((_, j) => m.map((r) => r[j]))),
    Identity: (n) => identity(whole(n)), Ref: (m) => reduceRows(m, false).m, Rref: (m) => reduceRows(m, true).m,
    Augment: (a, b) => (a.mat ? (a.length === b.length ? mat(a.map((r, i) => [...r, ...b[i]])) : fail('Dimension ERROR')) : [...a, ...b]),
    Dim: (a) => (a.mat ? [int(a.length), int(a[0].length)] : int(a.length)),
    DotP: (a, b) => dot(vec(a), vec(b)), Norm: (a) => sqrt(dot(vec(a), vec(a))),
    CrossP(a, b) {
      [a, b] = [vec(a), vec(b)].map((v) => (v.length === 2 ? [...v, int(0)] : v.length === 3 ? v : fail('Dimension ERROR')));
      return mat([[1, 2], [2, 0], [0, 1]].map(([i, j]) => [sub(mul(a[i], b[j]), mul(a[j], b[i]))]));
    },
    Angle: (a, b) => F.acos(div(G.DotP(a, b), mul(G.Norm(a), G.Norm(b)))),
    UnitV: (a) => binary('÷', a, G.Norm(a)),
    Min: (a, b) => (b ? (a.f < b.f ? a : b) : byValue(a)[0]), Max: (a, b) => (b ? (a.f > b.f ? a : b) : byValue(a).at(-1)),
    Mean: mean, Sum: total, Prod: (l) => list(l).reduce(mul, int(1)),
    Median(l) {
      const s = byValue(l),
        n = s.length;
      return n % 2 ? s[(n - 1) / 2] : div(add(s[n / 2 - 1], s[n / 2]), int(2));
    },
    Cuml: (l) => list(l).map((_, i) => total(l.slice(0, i + 1))), Percent: (l) => l.map((v) => div(mul(v, int(100)), total(l))),
    'ΔList': (l) => list(l).slice(1).map((v, i) => sub(v, l[i])),
    StdDev: (l) => sqrt(spread(l, 1)), 'StdDevσ': (l) => sqrt(spread(l, 0)), Variance: (l) => spread(l, 1), 'Varianceσ': (l) => spread(l, 0),
    NormPD: dist(D.normPD), NormCD: (a, b, s, m) => dist(D.normCD)(a, b, s || int(1), m || int(0)),
    // the manual's tail argument comes first: -1 left, 1 right, 0 centre
    InvNormCD: (...a) => (a.length === 1 ? dist(D.invNorm)(a[0]) : a.length === 3 ? dist(D.invNorm)(...a) : a.length === 4 ? num(D.invNorm(a[1].f, a[2].f, a[3].f, a[0].f)) : fail('Argument ERROR')),
    BinomialPD: dist(D.binPD), BinomialCD: cd(D.binCD, 2), InvBinomialCD: dist(D.invBin),
    PoissonPD: dist(D.poiPD), PoissonCD: cd(D.poiCD, 1), InvPoissonCD: dist(D.invPoi),
    GeoPD: dist(D.geoPD), GeoCD: cd(D.geoCD, 1), InvGeoCD: dist(D.invGeo),
    HypergeoPD: dist(D.hypPD), HypergeoCD: cd(D.hypCD, 3), InvHypergeoCD: dist(D.invHyp),
    tPD: dist(D.tPD), tCD: dist(D.tCD), InvTCD: dist((p, v) => D.invT(1 - p, v)),
    ChiPD: dist(D.chiPD), ChiCD: dist(D.chiCD), InvChiCD: dist((p, v) => D.invChi(1 - p, v)),
    FPD: dist(D.fPD), FCD: dist(D.fCD), InvFCD: dist((p, a, b) => D.invF(1 - p, a, b)),
  };
  // answers found numerically become a fraction only when they agree to every stored digit
  function recover(x) {
    if (Number.isInteger(x)) return int(x);
    const f = fractionOf(x, 9999, 2e-13);
    return f ? num(0, rat(...f)) : num(x);
  }
  function fractionOf(x, most = 1e6, tol = 1e-13) {
    let [h0, h1, k0, k1] = [0, 1, 1, 0],
      y = Math.abs(x);
    if (y > 1e9 || y < 1e-9) return null;
    for (let i = 0; i < 40; i++) {
      const a = Math.floor(y);
      [h0, h1] = [h1, a * h1 + h0];
      [k0, k1] = [k1, a * k1 + k0];
      if (k1 > most) return null;
      if (Math.abs(h1 / k1 - Math.abs(x)) <= tol * Math.abs(x)) return [Math.sign(x) * h1, k1];
      if (y === a) return null;
      y = 1 / (y - a);
    }
    return null;
  }
  const VARS = {};
  const FNS = {}; // graph functions y1, y2, ... as parsed entries
  const getVar = (n, env) => {
    if (env && n in env) return typeof env[n] === 'number' ? int(env[n]) : env[n];
    if (VARS[n] !== undefined) return VARS[n];
    return n.length === 1 || n === 'Ans' ? int(0) : fail('Memory ERROR');
  };
  function asFunction(e, v, env = {}) {
    // a plain float function of one variable, for calculus and graphs. NaN where undefined.
    const inner = { ...env, [v]: 0 };
    const f = quick(e, inner);
    return (x) => {
      inner[v] = x;
      return f();
    };
  }
  function quick(e, env) {
    const [op] = e;
    const nan = (f) => () => {
      try {
        return f();
      } catch (err) {
        return NaN;
      }
    };
    if (op === 'num') return () => (e[1].real ? e[1].f : NaN);
    if (op === 'var') {
      if (e[1] in env) return () => (typeof env[e[1]] === 'number' ? env[e[1]] : env[e[1]].f);
      const v = VARS[e[1]] ?? (e[1].length === 1 || e[1] === 'Ans' ? int(0) : null); // an empty list or matrix has no graph
      return v && isNum(v) ? () => v.f : () => NaN;
    }
    if (op === 'neg') {
      const a = quick(e[1], env);
      return () => -a();
    }
    if (op === 'bin' && ['+', '−', '×', '÷', '^'].includes(e[1])) {
      const a = quick(e[2], env),
        b = quick(e[3], env);
      if (e[1] === '+') return () => a() + b();
      if (e[1] === '−') return () => a() - b();
      if (e[1] === '×') return () => a() * b();
      if (e[1] === '÷')
        return () => {
          const d = b();
          return d === 0 ? NaN : a() / d;
        };
      // odd roots of negatives are real, as they are in Calculate
      let odd = false;
      const p = e[3];
      if ((p[0] === 'call' && p[1] === 'frac') || (p[0] === 'bin' && p[1] === '÷')) {
        const q = p[0] === 'call' ? p[2][1] : p[3];
        const n = p[0] === 'call' ? p[2][0] : p[2];
        if (q[0] === 'num' && n[0] === 'num' && Number.isInteger(q[1].f) && Number.isInteger(n[1].f)) {
          const g = gcd(q[1].f, n[1].f) || 1;
          if ((q[1].f / g) % 2) odd = (n[1].f / g) % 2 ? -1 : 1;
        }
      }
      return () => {
        const x = a(),
          y = b();
        if (x === 0 && y <= 0) return NaN;
        return x < 0 && odd ? odd * (-x) ** y : x ** y;
      };
    }
    if (op === 'fn') {
      const f = FNS[e[1]];
      if (!f) return () => NaN;
      const a = quick(e[2], env),
        g = asFunction(f, 'x');
      return () => g(a());
    }
    if (op === 'call' && e[2].length === 1) {
      const a = quick(e[2][0], env);
      const k = (2 * Math.PI) / perTurn();
      const M = {
        sin: (x) => Math.sin(x * k), cos: (x) => Math.cos(x * k),
        tan: (x) => (Math.abs(Math.cos(x * k)) < 1e-15 ? NaN : Math.tan(x * k)),
        asin: (x) => Math.asin(x) / k, acos: (x) => Math.acos(x) / k, atan: (x) => Math.atan(x) / k,
        sinh: Math.sinh, cosh: Math.cosh, tanh: Math.tanh, asinh: Math.asinh, acosh: Math.acosh, atanh: Math.atanh,
        ln: (x) => (x > 0 ? Math.log(x) : NaN), log: (x) => (x > 0 ? Math.log10(x) : NaN),
        sqrt: Math.sqrt, cbrt: Math.cbrt, abs: Math.abs, exp: Math.exp, Int: Math.trunc, Intg: Math.floor, Frac: (x) => x - Math.trunc(x),
      }[e[1]];
      if (M) return () => M(a());
    }
    if (op === 'call' && e[1] === 'frac') return quick(['bin', '÷', ...e[2]], env);
    if (op === 'call' && e[1] === 'logb') {
      const b = quick(e[2][0], env),
        a = quick(e[2][1], env);
      return () => {
        const [B, A] = [b(), a()];
        return B > 0 && B !== 1 && A > 0 ? Math.log(A) / Math.log(B) : NaN;
      };
    }
    if (op === 'call' && e[1] === 'root') {
      const n = quick(e[2][0], env),
        a = quick(e[2][1], env);
      return () => {
        const [N, A] = [n(), a()];
        return A < 0 && Math.abs(N % 2) === 1 ? -((-A) ** (1 / N)) : A ** (1 / N);
      };
    }
    if (op === 'rel') {
      const ps = e[2].map((p) => quick(p, env));
      return () => (e[1].every((o, i) => compare(o, ps[i](), ps[i + 1]())) ? 1 : 0);
    }
    return nan(() => {
      const v = run(e, env);
      return isNum(v) && v.real ? v.f : NaN;
    });
  }
  const compare = (o, a, b) => ({ '<': a < b, '>': a > b, '≤': a <= b, '≥': a >= b, '=': a === b, '≠': a !== b })[o];
  const LAZY = {
    int(a, env) {
      const [lo, hi] = [real(a[1], env), real(a[2], env)];
      return recover(integrate(asFunction(a[0], 'x', env), lo, hi));
    },
    diff: (a, env) => recover(tidyFloat(derivative(asFunction(a[0], 'x', env), real(a[1], env)))),
    diff2: (a, env) => num(tidyFloat(derivative(asFunction(a[0], 'x', env), real(a[1], env), 2), 5e-10)),
    sum(a, env) {
      // (expression, lower, upper) over x, or (expression, variable, lower, upper)
      const v = a.length === 4 ? (a[1][0] === 'var' ? a[1][1] : fail('Syntax ERROR')) : 'x';
      const [lo, hi] = a.slice(-2).map((e) => whole(run(e, env)));
      if (hi - lo > 1e6) fail('Time Out');
      if (hi < lo) fail();
      let s = int(0);
      if (hi - lo > 3000) {
        const f = asFunction(a[0], v, env);
        let t = 0;
        for (let k = lo; k <= hi; k++) t += f(k);
        return num(t);
      }
      for (let k = lo; k <= hi; k++) s = add(s, scalar(run(a[0], { ...env, [v]: int(k) })));
      return s;
    },
    Seq(a, env) {
      const v = a[1][1],
        [lo, hi] = [real(a[2], env), real(a[3], env)],
        st = a[4] ? real(a[4], env) : 1;
      const out = [];
      if (!st || (hi - lo) / st > 998) fail('Argument ERROR');
      for (let k = 0; k <= Math.floor((hi - lo) / st + 1e-9); k++) out.push(run(a[0], { ...env, [v]: decimalNum(Number((lo + k * st).toPrecision(14))) }));
      return out;
    },
    SolveN(a, env) {
      const e = a[0][0] === 'rel' ? ['bin', '−', a[0][2][0], a[0][2][1]] : a[0];
      const v = a[1]?.[0] === 'var' && a[1][1] !== undefined && a.length !== 3 ? a[1][1] : 'x';
      const lim = a.slice(-2).length === 2 && a.length >= 3 ? a.slice(-2).map((x) => real(x, env)) : null;
      return solveAll(asFunction(e, v, env), lim).map(recover);
    },
    Solve(a, env) {
      const e = a[0][0] === 'rel' ? ['bin', '−', a[0][2][0], a[0][2][1]] : a[0];
      return recover(newton(asFunction(e, 'x', env), a[1] ? real(a[1], env) : 0).x);
    },
    FMin: (a, env) => extreme(a, env, 1),
    FMax: (a, env) => extreme(a, env, -1),
  };
  function extreme(a, env, s) {
    const f = asFunction(a[0], 'x', env),
      lo = real(a[1], env),
      hi = real(a[2], env);
    let best = 0;
    const N = 400,
      xs = Array.from({ length: N + 1 }, (_, i) => lo + ((hi - lo) * i) / N);
    xs.forEach((x, i) => s * f(x) < s * f(xs[best]) && (best = i));
    const x = golden((t) => s * f(t), xs[Math.max(0, best - 1)], xs[Math.min(N, best + 1)]);
    return [num(x), num(tidyFloat(f(x)))];
  }
  function solveAll(f, lim) {
    if (lim) return roots(f, lim[0], lim[1], 4000).slice(0, 10);
    const found = [];
    for (const w of [10, 100, 1000]) for (const r of roots(f, -w, w, 4000)) if (!found.some((o) => Math.abs(o - r) < 1e-7 * Math.max(1, Math.abs(r)))) found.push(r);
    // with too many to list, the ten nearest to zero are the useful ones
    return found.length ? found.sort((a, b) => Math.abs(a) - Math.abs(b)).slice(0, 10).sort((a, b) => a - b) : fail('No Solution');
  }
  function newton(f, x, lo = -Infinity, hi = Infinity) {
    const start = x;
    for (const s of [start, start + 1, start - 1, start + 0.1, start + 5, start - 5, start + 25, start - 25]) {
      x = Math.min(hi, Math.max(lo, s));
      for (let i = 0; i < 80; i++) {
        const y = f(x);
        if (!Number.isFinite(y)) break;
        const h = 1e-6 * Math.max(1, Math.abs(x)),
          d = (f(x + h) - f(x - h)) / (2 * h);
        if (y === 0) return { x: tidyFloat(x), ok: true };
        if (!d || !Number.isFinite(d)) break;
        const nx = Math.min(hi, Math.max(lo, x - y / d));
        if (Math.abs(nx - x) <= 1e-14 * Math.max(1, Math.abs(x))) return Math.abs(f(nx)) < 1e-8 * Math.max(1, Math.abs(d)) ? { x: tidyFloat(nx), ok: true } : fail('No Solution');
        x = nx;
      }
      if (Math.abs(f(x)) < 1e-10) return { x: tidyFloat(x, 1e-7), ok: true };
    }
    return fail('No Solution');
  }
  const real = (e, env) => needReal(scalar(run(e, env))).f;
  function run(e, env = null) {
    switch (e[0]) {
      case 'num':
        return e[1];
      case 'i':
        return S.complex === 'Real' ? cx(0, ZERO, 1, rat(1)) : cx(0, ZERO, 1, rat(1));
      case 'var':
        return getVar(e[1], env);
      case 'ran':
        return num(Math.random());
      case 'neg': {
        const a = run(e[1], env);
        return a.mat ? binary('×', a, int(-1)) : lift(neg)(a);
      }
      case 'bin':
        return binary(e[1], run(e[2], env), run(e[3], env));
      case 'list':
        return e[1].map((x) => scalar(run(x, env)));
      case 'mat': {
        const m = mat(e[1].map((r) => r.map((x) => scalar(run(x, env)))));
        return m.length && m.every((r) => r.length === m[0].length && r.length) ? m : fail('Dimension ERROR');
      }
      case 'fn':
        return FNS[e[1]] ? run(FNS[e[1]], { ...env, x: run(e[2], env) }) : fail('Memory ERROR');
      case 'rel': {
        const v = e[2].map((x) => real(x, env));
        return int(e[1].every((o, i) => compare(o, v[i], v[i + 1])) ? 1 : 0);
      }
      case 'idx': {
        const v = run(e[1], env),
          ix = e[2].map((x) => real(x, env));
        const got = v.mat ? v[ix[0] - 1]?.[ix[1] - 1] : v[ix[0] - 1];
        return got || fail('Dimension ERROR');
      }
      case 'store': {
        const v = run(e[1], env);
        if (e[3]) {
          const target = getVar(e[2]),
            ix = e[3].map((x) => real(x, env));
          if (target.mat ? !target[ix[0] - 1]?.[ix[1] - 1] : !(ix[0] >= 1 && ix[0] <= target.length + 1)) fail('Dimension ERROR');
          if (target.mat) target[ix[0] - 1][ix[1] - 1] = scalar(v);
          else target[ix[0] - 1] = scalar(v);
          return v;
        }
        if (/^(Mat|Vct)/.test(e[2])) {
          if (!v.mat) fail('Argument ERROR');
          if (e[2].startsWith('Vct')) vec(v);
          VARS[e[2]] = mat(v.map((r) => [...r]));
        } else if (e[2].startsWith('List')) VARS[e[2]] = [...list(v)];
        else VARS[e[2]] = scalar(v);
        return v;
      }
      case 'call': {
        const [, f, a, extra] = e;
        const need = (n) => a.length === n || fail('Syntax ERROR');
        if (f === 'convert') {
          const [[, p, p0], [, q, q0]] = extra.map((u) => UNIT[u]);
          return lift((v) => (v.real ? num(Number((((v.f * p + p0 - q0) / q)).toPrecision(13))) : fail()))(run(a[0], env));
        }
        if (f === 'unit') {
          const v = scalar(run(a[0], env)),
            from = { '°': 'Deg', 'ʳ': 'Rad', 'ᵍ': 'Gra' }[extra];
          if (from === S.angle) return v;
          const turn = { Deg: int(360), Rad: mul(int(2), PI), Gra: int(400) };
          return div(mul(v, turn[S.angle]), turn[from]);
        }
        if (LAZY[f]) return a.length ? LAZY[f](a, env) : fail('Syntax ERROR');
        const v = a.map((x) => run(x, env));
        if (F[f]) {
          need(1);
          if (f === 'abs' && v[0].mat) return mat(v[0].map((r) => r.map(F.abs)));
          return lift(F[f])(v[0]);
        }
        if (f === 'log' || F2[f]) {
          need(2);
          return lift(F2[f])(v[0], v[1]);
        }
        if (!G[f] || !v.length) fail('Syntax ERROR');
        try {
          return G[f](...v);
        } catch (err) {
          throw err instanceof CalcError ? err : new CalcError('Argument ERROR');
        }
      }
    }
    return fail('Syntax ERROR');
  }
  function evaluate(row, env) {
    try {
      const v = run(parse(typeof row === 'string' ? tokenize(row) : row), env);
      return v;
    } catch (err) {
      if (err instanceof CalcError) throw err;
      if (err instanceof RangeError) throw new CalcError('Stack ERROR');
      throw new CalcError('Syntax ERROR');
    }
  }

  // ---------- showing answers ----------
  // toFixed rounds the binary value, which turns 2.675 into 2.67. Round the shortest decimal instead.
  function fix(x, n) {
    const m = Math.abs(x) >= 1e21 ? x : Number(Math.round(Number(Math.abs(x) + 'e' + n)) + 'e-' + n);
    return (Number.isNaN(m) ? 0 : Math.sign(x) * m).toFixed(n);
  }
  const digits = (s) => [...s.replace('-', '−')];
  const sciRow = (m, e) => [...digits(m), '×₁₀', { k: 'pow', r: [digits(String(e))] }];
  function decimalRow(x, display = S.display, width = 10) {
    if (x === 0) return display.startsWith('Fix') ? digits(fix(0, +display.slice(3))) : display.startsWith('Sci') ? sciRow((0).toFixed(Math.max(0, +display.slice(3) - 1)), 0) : ['0'];
    if (display.startsWith('Fix')) {
      const s = fix(x, +display.slice(3));
      if (Math.abs(x) < 1e10 && s.replace(/\D/g, '').length <= width + 1) return digits(s);
    }
    if (display.startsWith('Sci')) {
      const [m, e] = x.toExponential(+display.slice(3) - 1).split('e');
      return sciRow(m, +e);
    }
    const [m, e] = x.toExponential(width - 1).split('e');
    const small = display === 'Norm2' ? -9 : -2;
    const trim = (s) => (s.includes('.') ? s.replace(/\.?0+$/, '') : s);
    if (+e >= width || +e < small) return sciRow(trim(m), +e);
    return digits(trim(Number(x.toPrecision(width)).toFixed(Math.max(0, width - 1 - +e))));
  }
  const fracRow = (n, d) => ({ k: 'frac', r: [n, d] });
  const len = (b) => String(babs(b)).length;
  function ratRow(p, q, mixed) {
    const sign = p < 0n ? ['−'] : [];
    p = babs(p);
    if (q === 1n) return len(p) <= 10 ? [...sign, ...digits(String(p))] : null;
    const w = p / q,
      rest = p % q;
    const places = (w ? len(w) + 1 : 0) + len(rest) + 1 + len(q);
    if (places > 10) return null;
    if (mixed && w) return [...sign, { k: 'mixed', r: [w, rest, q].map((v) => digits(String(v))) }];
    return [...sign, fracRow(digits(String(p)), digits(String(q)))];
  }
  function exactRow(e, mixed) {
    if (!e) return null;
    if (isRat(e)) return ratRow(ratOf(e).p, ratOf(e).q, mixed);
    if (e.length === 1 && e[0].k === 1 && e[0].n === 1) {
      const { p, q } = e[0];
      const a = babs(p);
      if (len(a) + len(q) > 9) return null;
      const sign = p < 0n ? ['−'] : [];
      return q === 1n ? [...sign, ...(a === 1n ? [] : digits(String(a))), 'π'] : [...sign, fracRow(digits(String(a)), digits(String(q))), 'π'];
    }
    if (e.length > 2 || e.some((t) => t.k !== 0 || t.n >= 1000)) return null;
    let den = 1n;
    for (const t of e) den = (den * t.q) / bgcd(den, t.q);
    const parts = e.map((t) => ({ c: (t.p * den) / t.q, n: t.n })).sort((a, b) => (a.n === 1 ? -1 : b.n === 1 ? 1 : b.c > 0n && a.c < 0n ? 1 : a.c > 0n && b.c < 0n ? -1 : b.n - a.n));
    if (den >= 100n || parts.some((t) => babs(t.c) >= 100n)) return null;
    const body = [];
    const lone = parts.length === 1;
    parts.forEach((t, i) => {
      const c = babs(t.c);
      if (t.c < 0n ? !lone : i) body.push(t.c < 0n ? '−' : '+');
      if (t.n === 1 || c !== 1n) body.push(...digits(String(c)));
      if (t.n !== 1) body.push({ k: 'sqrt', r: [digits(String(t.n))] });
    });
    const out = den === 1n ? body : [fracRow(body, digits(String(den)))];
    return lone && parts[0].c < 0n ? ['−', ...out] : out;
  }
  function dmsRow(x) {
    const s = Math.round(Math.abs(x) * 3600 * 100) / 100;
    const d = Math.floor(s / 3600),
      m = Math.floor((s - d * 3600) / 60),
      r = Math.round((s - d * 3600 - m * 60) * 100) / 100;
    return digits((x < 0 ? '-' : '') + `${d}°${m}°${r}°`);
  }
  // mode: std, dec, mixed, dms
  function realRow(f, e, mode = 'std') {
    if (mode === 'dms') return dmsRow(f);
    if (mode.startsWith?.('eng') && f) {
      const p = 3 * (Math.floor(Math.floor(Math.log10(Math.abs(f)) + 1e-12) / 3) - Number(mode.slice(3)));
      return sciRow(String(Number((f / 10 ** p).toPrecision(10))).replace('-', '−'), p);
    }
    if (mode !== 'dec') {
      const row = exactRow(S.pi || isRat(e) ? e : null, mode === 'mixed' || (mode === 'std' && S.fraction === 'mixed'));
      if (row && !(S.display.match(/Fix|Sci/) && isRat(e) && ratOf(e).q === 1n)) return row;
    }
    return decimalRow(f);
  }
  function show(v, mode = 'std') {
    if (v.mat) return [{ k: 'mat', r: v.map((r) => r.map((x) => show(x, mode))) }];
    if (isList(v)) return ['{', ...v.flatMap((x, i) => (i ? [',', ...show(x, mode)] : show(x, mode))), '}'];
    if (v.real) return realRow(v.f, v.e, mode);
    if (mode === 'polar' || (mode !== 'rect' && S.complex === 'r∠θ')) return [...show(F.abs(v), mode), '∠', ...show(F.Arg(v), mode)];
    const im = realRow(Math.abs(v.g), v.g < 0 ? eNeg(v.h) : v.h, mode);
    const one = im.length === 1 && im[0] === '1' ? [] : im;
    if (v.f === 0) return [...(v.g < 0 ? ['−'] : []), ...one, 'i'];
    return [...realRow(v.f, v.e, mode), v.g < 0 ? '−' : '+', ...one, 'i'];
  }
  // Is there a different decimal to swap to with FORMAT?
  const hasExact = (v) => text(show(v, 'std')) !== text(show(v, 'dec'));
  const text = (row) =>
    row
      .map((t) =>
        typeof t === 'string'
          ? t === '×₁₀' ? '×10' : t
          : t.k === 'frac' ? (t.r.some((r) => r.length > 1 && r.some((c) => typeof c === 'object' || '+−'.includes(c))) ? `(${text(t.r[0])})/${text(t.r[1])}` : `${text(t.r[0])}/${text(t.r[1])}`)
          : t.k === 'mixed' ? t.r.map(text).join('_')
          : t.k === 'sqrt' ? `√${text(t.r[0])}`
          : t.k === 'pow' ? `^${text(t.r[0])}`
          : t.k === 'mat' ? `[${t.r.map((r) => `[${r.map(text).join(',')}]`).join('')}]`
          : `${t.k}(${t.r.map(text).join(',')})`,
      )
      .join('');

  // ---------- equations ----------
  function simultaneous(rows) {
    // rows of a1..an, constant
    const n = rows.length;
    const { m, pivots } = reduceRows(rows, true, n);
    if (pivots.length === n) return m.map((r) => r[n]);
    const none = m.slice(pivots.length).some((r) => Math.abs(r[n].f) > 1e-11);
    return none ? 'No Solution' : 'Infinitely Many Solutions';
  }
  function polynomial(c) {
    // coefficients from the highest power; roots as Num, exact where the calculator would show one
    c = [...c];
    if (c[0].f === 0) fail('Math ERROR');
    const out = [];
    while (c.length > 3) {
      if (c.at(-1).f === 0 && c.at(-1).real) {
        out.push(int(0));
        c.pop();
        continue;
      }
      const r = rationalRoot(c);
      if (!r) break;
      out.push(r);
      let carry = int(0);
      c = c.map((k) => (carry = add(mul(carry, r), k))).slice(0, -1);
    }
    if (c.length === 3) {
      const [a, b, k] = c,
        two = mul(int(2), a),
        d = sub(mul(b, b), mul(int(4), mul(a, k)));
      const keep = S.complex;
      S.complex = keep === 'Real' ? 'a+bi' : keep;
      const s = sqrt(d);
      S.complex = keep;
      out.push(div(add(neg(b), s), two), div(sub(neg(b), s), two));
    } else if (c.length === 2) out.push(neg(div(c[1], c[0])));
    else out.push(...numericRoots(c.map((k) => k.f)));
    const same = (p, q) => Math.hypot(p.f - q.f, p.g - q.g) < 1e-7 * Math.max(1, Math.hypot(p.f, p.g));
    const uniq = [];
    for (const r of out) {
      const hit = uniq.find((u) => same(u.x, r));
      hit ? hit.times++ : uniq.push({ x: r, times: 1 });
    }
    const list = S.complex === 'Real' ? uniq.filter((u) => u.x.real) : uniq;
    return list.sort((p, q) => q.x.real - p.x.real || q.x.f - p.x.f || q.x.g - p.x.g);
  }
  function rationalRoot(c) {
    if (!c.every((k) => isRat(k.e))) return null;
    let den = 1n;
    for (const k of c) den = (den * ratOf(k.e).q) / bgcd(den, ratOf(k.e).q);
    const n = c.map((k) => (ratOf(k.e).p * den) / ratOf(k.e).q);
    if (babs(n[0]) > 1000000n) return null;
    for (const r of numericRoots(n.map(Number))) {
      if (Math.abs(r.g) > 1e-3) continue;
      const lead = Number(babs(n[0]));
      for (let q = 1; q <= Math.min(lead, 2000); q++) {
        if (lead % q) continue;
        for (const s of [Math.round(r.f * q)]) {
          if (Math.abs(s / q - r.f) > 1e-3 * Math.max(1, Math.abs(r.f)) || !Number.isSafeInteger(s)) continue;
          const v = n.reduce((acc, k, i) => acc * big(s) + k * big(q) ** big(i), 0n);
          if (v === 0n) return num(0, rat(s, q));
        }
      }
    }
    return null;
  }
  function numericRoots(c) {
    const n = c.length - 1,
      a = c.map((k) => k / c[0]);
    const radius = 1 + Math.max(...a.slice(1).map((v, i) => Math.abs(v) ** (1 / (i + 1))));
    let z = Array.from({ length: n }, (_, i) => [radius * Math.cos((2 * Math.PI * i) / n + 0.4), radius * Math.sin((2 * Math.PI * i) / n + 0.4)]);
    const M = (p, q) => [p[0] * q[0] - p[1] * q[1], p[0] * q[1] + p[1] * q[0]];
    const Q = (p, q) => {
      const d = q[0] ** 2 + q[1] ** 2 || 1e-300;
      return [(p[0] * q[0] + p[1] * q[1]) / d, (p[1] * q[0] - p[0] * q[1]) / d];
    };
    for (let it = 0; it < 800; it++) {
      let move = 0;
      z = z.map((p, i) => {
        let v = [1, 0],
          d = [1, 0];
        for (let k = 1; k <= n; k++) v = [M(v, p)[0] + a[k], M(v, p)[1]];
        z.forEach((q, j) => j !== i && (d = M(d, [p[0] - q[0], p[1] - q[1]])));
        const s = Q(v, d);
        move = Math.max(move, Math.hypot(...s) / Math.max(1, Math.hypot(...p)));
        return [p[0] - s[0], p[1] - s[1]];
      });
      if (move < 1e-15) break;
    }
    return z.map(([x, y]) => {
      if (Math.abs(y) < 1e-7 * Math.max(1, Math.abs(x))) {
        // polish a real root, unless it is a repeated one where Newton stalls
        for (let i = 0; i < 6; i++) {
          let v = 0,
            d = 0;
          for (const k of a) [d, v] = [d * x + v, v * x + k];
          if (!d || Math.abs(v / d) > 1e-5 * Math.max(1, Math.abs(x))) break;
          x -= v / d;
        }
        return num(tidyFloat(x));
      }
      return cx(tidyFloat(x), null, tidyFloat(y), null);
    });
  }

  // ---------- statistics ----------
  function weigh(xs, fs) {
    if (fs && fs.length !== xs.length) fail('Dimension ERROR');
    const rows = xs.map((x, i) => [x, fs ? fs[i] : 1]).filter((r) => r[1] !== 0);
    if (rows.some((r) => r[1] < 0)) fail('Out of Domain');
    return rows.length ? rows : fail('Invalid Data');
  }
  function oneVar(xs, fs, type = S.q) {
    const rows = weigh(xs, fs).sort((a, b) => a[0] - b[0]);
    const n = rows.reduce((s, r) => s + r[1], 0);
    const sum = rows.reduce((s, r) => s + r[0] * r[1], 0),
      sq = rows.reduce((s, r) => s + r[0] ** 2 * r[1], 0),
      m = sum / n;
    const ss = rows.reduce((s, r) => s + r[1] * (r[0] - m) ** 2, 0);
    const wholeF = rows.every((r) => Number.isInteger(r[1]));
    const nth = (k) => {
      let c = 0;
      for (const r of rows) if ((c += r[1]) >= k - 1e-12) return r[0];
      return rows.at(-1)[0];
    };
    const mid = (from, to) => (nth(from + Math.floor((to - from) / 2)) + nth(from + Math.ceil((to - from) / 2))) / 2;
    let q1, med, q3;
    if (wholeF) {
      med = mid(1, n);
      if (type === 'OnData') {
        q1 = nth(Math.ceil(n / 4));
        q3 = nth(Math.ceil((3 * n) / 4));
      } else if (n === 1) q1 = q3 = med;
      else {
        const h = Math.floor(n / 2);
        q1 = mid(1, h);
        q3 = mid(n - h + 1, n);
      }
    } else {
      const at = (p) => {
        let c = 0;
        for (let i = 0; i < rows.length; i++) {
          c += rows[i][1] / n;
          if (Math.abs(c - p) < 1e-12 && rows[i + 1]) return (rows[i][0] + rows[i + 1][0]) / 2;
          if (c > p) return rows[i][0];
        }
        return rows.at(-1)[0];
      };
      [q1, med, q3] = [0.25, 0.5, 0.75].map(at);
    }
    const by = new Map();
    rows.forEach((r) => by.set(r[0], (by.get(r[0]) || 0) + r[1]));
    const top = Math.max(...by.values());
    const modes = [...by].filter((r) => r[1] === top).map((r) => r[0]);
    return { mean: m, sum, sq, sigma: Math.sqrt(ss / n), s: n > 1 ? Math.sqrt(ss / (n - 1)) : NaN, n, min: rows[0][0], q1, med, q3, max: rows.at(-1)[0], modes, modeF: top };
  }
  function twoVar(xs, ys, fs) {
    if (xs.length !== ys.length) fail('Dimension ERROR');
    const a = oneVar(xs, fs),
      b = oneVar(ys, fs);
    return { x: a, y: b, xy: xs.reduce((s, x, i) => s + x * ys[i] * (fs ? fs[i] : 1), 0) };
  }
  function leastSquares(basis, xs, ys, fs) {
    // QR by Gram-Schmidt twice: steadier than the normal equations for quartics
    const w = xs.map((_, i) => Math.sqrt(fs ? fs[i] : 1));
    const cols = basis.map((b) => xs.map((x, i) => b(x) * w[i]));
    const y = ys.map((v, i) => v * w[i]);
    const Qm = [],
      R = basis.map(() => basis.map(() => 0));
    const d = (a, b) => a.reduce((s, v, i) => s + v * b[i], 0);
    cols.forEach((c, j) => {
      let v = [...c];
      const size = Math.sqrt(d(v, v));
      for (let pass = 0; pass < 2; pass++)
        for (let k = 0; k < j; k++) {
          const r = d(Qm[k], v);
          R[k][j] += r;
          v = v.map((t, i) => t - r * Qm[k][i]);
        }
      R[j][j] = Math.sqrt(d(v, v));
      if (R[j][j] <= 1e-11 * size) fail();
      Qm.push(v.map((t) => t / R[j][j]));
    });
    const z = Qm.map((q) => d(q, y));
    const out = Array(basis.length).fill(0);
    for (let i = out.length - 1; i >= 0; i--) out[i] = (z[i] - R[i].reduce((s, v, k) => (k > i ? s + v * out[k] : s), 0)) / R[i][i];
    return out;
  }
  const REG = {
    'ax+b': { name: 'Linear Regression(ax+b)', short: 'LinearReg(ax+b)', form: 'y=ax+b' },
    'a+bx': { name: 'Linear Regression(a+bx)', short: 'LinearReg(a+bx)', form: 'y=a+bx' },
    med: { name: 'Med-Med Regression', short: 'Med-MedReg', form: 'y=ax+b' },
    quad: { name: 'Quadratic Regression', short: 'QuadReg', form: 'y=ax²+bx+c', deg: 2 },
    cubic: { name: 'Cubic Regression', short: 'CubicReg', form: 'y=ax³+bx²+cx+d', deg: 3 },
    quart: { name: 'Quartic Regression', short: 'QuartReg', form: 'y=ax⁴+bx³+…+e', deg: 4 },
    log: { name: 'Logarithm Regression', short: 'LogReg', form: 'y=a+b·ln x' },
    expe: { name: 'Exp Regression(a·eᵇˣ)', short: 'ExpReg(a·eᵇˣ)', form: 'y=a·eᵇˣ' },
    expb: { name: 'Exp Regression(a·bˣ)', short: 'ExpReg(a·bˣ)', form: 'y=a·bˣ' },
    power: { name: 'Power Regression', short: 'PowerReg', form: 'y=a·xᵇ' },
    sin: { name: 'Sinusoidal Regression', short: 'SinReg', form: 'y=a·sin(bx+c)+d' },
    logis: { name: 'Logistic Regression', short: 'LogisticReg', form: 'y=c÷(1+a·e⁻ᵇˣ)' },
  };
  function fitCurve(f, start, xs, ys) {
    // Levenberg-Marquardt with numeric slopes
    let p = [...start],
      lam = 1e-3;
    const sse = (q) => xs.reduce((s, x, i) => s + (ys[i] - f(q, x)) ** 2, 0);
    let best = sse(p);
    for (let it = 0; it < 400; it++) {
      const J = xs.map((x) => p.map((v, j) => {
        const h = 1e-6 * Math.max(1e-3, Math.abs(v)), q = [...p], r = [...p];
        q[j] += h;
        r[j] -= h;
        return (f(q, x) - f(r, x)) / (2 * h);
      }));
      const A = p.map((_, a) => p.map((_, b) => J.reduce((s, r) => s + r[a] * r[b], 0)));
      const g = p.map((_, a) => J.reduce((s, r, i) => s + r[a] * (ys[i] - f(p, xs[i])), 0));
      let moved = false;
      for (let t = 0; t < 12; t++) {
        let stepv;
        try {
          stepv = simultaneous(A.map((r, i) => [...r.map((v, j) => num(i === j ? v * (1 + lam) + 1e-300 : v)), num(g[i])]));
        } catch (e) {
          stepv = null;
        }
        if (Array.isArray(stepv)) {
          const q = p.map((v, i) => v + stepv[i].f),
            e = sse(q);
          if (e < best) {
            const gain = best - e;
            [p, best] = [q, e];
            lam /= 5;
            moved = gain > 1e-15 * (best + 1e-300);
            break;
          }
        }
        lam *= 4;
      }
      if (!moved) break;
    }
    return { p, sse: best };
  }
  function regression(type, xs, ys, fs) {
    if (xs.length !== ys.length || (fs && fs.length !== xs.length)) fail('Dimension ERROR');
    if (fs) {
      const keep = xs.map((_, i) => fs[i] > 0);
      [xs, ys, fs] = [xs, ys, fs].map((l) => l.filter((_, i) => keep[i]));
    }
    const wt = (i) => (fs ? fs[i] : 1),
      n = xs.reduce((s, _, i) => s + wt(i), 0);
    let f, vals;
    const sumsq = (g, zs = ys) => zs.reduce((s, y, i) => s + wt(i) * (y - g(xs[i])) ** 2, 0);
    const spreadY = (zs) => {
      const m = zs.reduce((s, y, i) => s + wt(i) * y, 0) / n;
      return zs.reduce((s, y, i) => s + wt(i) * (y - m) ** 2, 0);
    };
    if (REG[type].deg) {
      const deg = REG[type].deg;
      if (xs.length <= deg) fail('Invalid Data');
      const c = leastSquares(Array.from({ length: deg + 1 }, (_, i) => (x) => x ** (deg - i)), xs, ys, fs);
      f = (x) => c.reduce((s, k) => s * x + k, 0);
      vals = c.map((v, i) => ['abcde'[i], v]);
      vals.push(['r²', 1 - sumsq(f) / spreadY(ys)]);
      vals.push(['MSe', n > deg + 1 ? sumsq(f) / (n - deg - 1) : NaN]);
    } else if (type === 'med') {
      const pts = xs.map((x, i) => [x, ys[i]]).sort((a, b) => a[0] - b[0]);
      if (fs) fail('Argument ERROR');
      if (pts.length < 3) fail('Invalid Data');
      const k = Math.floor(pts.length / 3),
        r = pts.length % 3,
        out = r === 2 ? k + 1 : k;
      const med = (l) => {
        const s = [...l].sort((a, b) => a - b);
        return (s[Math.floor((s.length - 1) / 2)] + s[Math.ceil((s.length - 1) / 2)]) / 2;
      };
      const [A, B, C] = [pts.slice(0, out), pts.slice(out, pts.length - out), pts.slice(pts.length - out)].map((g) => [med(g.map((q) => q[0])), med(g.map((q) => q[1]))]);
      const a = (C[1] - A[1]) / (C[0] - A[0]),
        b = (A[1] + B[1] + C[1] - a * (A[0] + B[0] + C[0])) / 3;
      f = (x) => a * x + b;
      vals = [['a', a], ['b', b]];
    } else if (type === 'sin' || type === 'logis') {
      if (xs.length < 4) fail('Invalid Data');
      const hi = Math.max(...ys),
        lo = Math.min(...ys),
        span = Math.max(...xs) - Math.min(...xs);
      const k = (2 * Math.PI) / perTurn();
      const curve = type === 'sin' ? (p, x) => p[0] * Math.sin(p[1] * x + p[2]) + p[3] : (p, x) => p[2] / (1 + p[0] * Math.exp(-p[1] * x));
      let best = null;
      const starts = [];
      if (type === 'sin') for (let w = 0.5; w <= 6; w += 0.5) for (let c = -3; c < 3; c += 1.5) starts.push([(hi - lo) / 2, (2 * Math.PI * w) / span, c, (hi + lo) / 2]);
      else for (const s of [1, 4, 10]) for (const c of [1.05, 1.3, 2]) {
        const b = s / span, a = Math.max(1e-3, ((hi * c) / ys[0] - 1) * Math.exp(b * xs[0]));
        starts.push([a, b, hi * c]);
      }
      for (const s of starts) {
        const r = fitCurve(curve, s, xs, ys);
        if (Number.isFinite(r.sse) && (!best || r.sse < best.sse * (1 - 1e-9))) best = r;
      }
      const p = best.p;
      if (type === 'sin') {
        if (p[0] < 0) ((p[0] = -p[0]), (p[2] += Math.PI));
        p[2] -= 2 * Math.PI * Math.round(p[2] / (2 * Math.PI));
      }
      f = (x) => curve(p, x);
      vals = type === 'sin' ? [['a', p[0]], ['b', p[1] / k], ['c', p[2] / k], ['d', p[3]]] : [['a', p[0]], ['b', p[1]], ['c', p[2]]];
      vals.push(['MSe', n > p.length ? sumsq(f) / (n - p.length) : NaN]);
    } else {
      const lx = ['log', 'power'].includes(type),
        ly = ['expe', 'expb', 'power'].includes(type);
      if ((lx && xs.some((x) => x <= 0)) || (ly && ys.some((y) => y <= 0))) fail();
      const X = lx ? xs.map(Math.log) : xs,
        Y = ly ? ys.map(Math.log) : ys;
      const mx = X.reduce((s, x, i) => s + wt(i) * x, 0) / n,
        my = Y.reduce((s, y, i) => s + wt(i) * y, 0) / n;
      const sxx = X.reduce((s, x, i) => s + wt(i) * (x - mx) ** 2, 0),
        sxy = X.reduce((s, x, i) => s + wt(i) * (x - mx) * (Y[i] - my), 0),
        syy = Y.reduce((s, y, i) => s + wt(i) * (y - my) ** 2, 0);
      if (!sxx) fail();
      const grad = sxy / sxx,
        cut = my - grad * mx,
        r = syy ? sxy / Math.sqrt(sxx * syy) : NaN;
      const line = X.reduce((s, x, i) => s + wt(i) * (Y[i] - cut - grad * x) ** 2, 0);
      f = (x) => {
        const t = cut + grad * (lx ? Math.log(x) : x);
        return ly ? Math.exp(t) : t;
      };
      const A = ly ? Math.exp(cut) : cut,
        B = type === 'expb' ? Math.exp(grad) : grad;
      vals = type === 'ax+b' ? [['a', grad], ['b', cut]] : [['a', A], ['b', B]];
      vals.push(['r', r], ['r²', r * r], ['MSe', n > 2 ? line / (n - 2) : NaN]);
    }
    return { type, ...REG[type], f, vals };
  }
  // Tests return rows of [label, value]. side: '≠', '<' or '>'
  const twoSided = (side, [low, up]) => (side === '<' ? low : side === '>' ? up : 2 * Math.min(low, up));
  const T = {
    z1({ m0, s, m, n, side }) {
      const z = (m - m0) / (s / Math.sqrt(n));
      return [['z', z], ['p', twoSided(side, phi(z))], ['x̄', m], ['n', n]];
    },
    t1({ m0, s, m, n, side }) {
      const t = (m - m0) / (s / Math.sqrt(n));
      return [['t', t], ['p', twoSided(side, D.tTail(n - 1)(t))], ['x̄', m], ['sx', s], ['n', n]];
    },
    z2({ s1, s2, m1, n1, m2, n2, side }) {
      const z = (m1 - m2) / Math.sqrt(s1 ** 2 / n1 + s2 ** 2 / n2);
      return [['z', z], ['p', twoSided(side, phi(z))], ['x̄1', m1], ['x̄2', m2], ['n1', n1], ['n2', n2]];
    },
    p1({ p0, x, n, side }) {
      const z = (x / n - p0) / Math.sqrt((p0 * (1 - p0)) / n);
      return [['z', z], ['p', twoSided(side, phi(z))], ['p̂', x / n], ['n', n]];
    },
    r({ xs, ys, fs, side }) {
      const reg = regression('a+bx', xs, ys, fs),
        v = Object.fromEntries(reg.vals),
        n = fs ? fs.reduce((a, b) => a + b, 0) : xs.length;
      if (n < 3) fail('Invalid Data');
      const t = v.r * Math.sqrt((n - 2) / (1 - v.r * v.r));
      const p = Math.abs(v.r) >= 1 - 1e-15 ? 0 : twoSided(side, D.tTail(n - 2)(t));
      return [['t', t], ['p', p], ['df', n - 2], ['a', v.a], ['b', v.b], ['s', Math.sqrt(v.MSe)], ['r', v.r], ['r²', v.r ** 2]];
    },
    gof({ obs, exp, df }) {
      if (obs.length !== exp.length) fail('Dimension ERROR');
      const c = obs.reduce((s, o, i) => s + (o - exp[i]) ** 2 / exp[i], 0);
      return [['χ²', c], ['p', D.chiTail(df)(c)[1]], ['df', df]];
    },
    chi({ obs }) {
      const R = obs.map((r) => r.reduce((a, b) => a + b, 0)),
        C = obs[0].map((_, j) => obs.reduce((s, r) => s + r[j], 0)),
        n = R.reduce((a, b) => a + b, 0),
        df = (R.length - 1) * (C.length - 1);
      if (!df) fail('Dimension ERROR');
      let c = 0;
      const exp = obs.map((r, i) => r.map((o, j) => ((c += (o - (R[i] * C[j]) / n) ** 2 / ((R[i] * C[j]) / n)), (R[i] * C[j]) / n)));
      return Object.assign([['χ²', c], ['p', D.chiTail(df)(c)[1]], ['df', df]], { exp });
    },
    zi({ s, m, n, c }) {
      const h = (-D.invNorm((1 - c) / 2) * s) / Math.sqrt(n);
      return [['Lower', m - h], ['Upper', m + h], ['x̄', m], ['n', n]];
    },
    ti({ s, m, n, c }) {
      const h = (-D.invT((1 - c) / 2, n - 1) * s) / Math.sqrt(n);
      return [['Lower', m - h], ['Upper', m + h], ['x̄', m], ['sx', s], ['n', n]];
    },
  };
  function factorise(n) {
    const out = [];
    for (let d = 2; d * d <= n; d++) {
      let k = 0;
      while (n % d === 0) ((n /= d), k++);
      if (k) out.push([d, k]);
    }
    if (n > 1) out.push([n, 1]);
    return out;
  }

  const api = { S, Num, CalcError, VARS, FNS, UNIT, D, T, REG, num, int, rat, mat, isNum, isList, parse, tokenize, run, evaluate, asFunction, show, realRow, decimalRow, hasExact, text, integrate, derivative, roots, golden, bisect, newton, recover, tidyFloat, fractionOf, simultaneous, polynomial, oneVar, twoVar, regression, factorise, perTurn, fix, add, sub, mul, div, neg, abs: F.abs };
  if (typeof module !== 'undefined') module.exports = api;
  root.CG = api;
})(typeof window === 'undefined' ? globalThis : window);

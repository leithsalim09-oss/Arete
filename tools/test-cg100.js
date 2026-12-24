// node tools/test-cg100.js: checks the fx-CG100 engine against answers worked out separately with SciPy and SymPy.
const C = require('../cg100-new/engine.js');
let bad = 0,
  n = 0;
const near = (a, b) => Math.abs(a - b) <= 1e-9 * Math.max(1, Math.abs(b));
const check = (what, got, want) => {
  n++;
  const ok = [want].flat().every((w, i) => (typeof w === 'number' ? near([got].flat()[i], w) : [got].flat()[i] === w));
  if (!ok) bad++, console.log(`WRONG ${what}: got ${got}, want ${want}`);
};
const calc = (s) => C.evaluate(s).f;
const text = (s) => C.text(C.show(C.evaluate(s)));
const error = (f) => {
  try {
    f();
    return 'no error';
  } catch (e) {
    return e.message;
  }
};
C.S.angle = 'Rad';
check('order of operations', calc('7×8−4×5'), 36);
check('fraction', text('1÷3+1÷6'), '1/2');
check('surd', text([{ k: 'sqrt', r: [['8']] }]), '2√2');
check('sin π/6', text('sin(π÷6)'), '1/2');
C.S.angle = 'Deg';
check('sin 30°', text('sin(30)'), '1/2');
check('tan 90°', error(() => calc('tan(90)')), 'Math ERROR');
C.S.angle = 'Rad';
check('1÷0', error(() => calc('1÷0')), 'Math ERROR');
const { D, T } = C;
check('normal P(X≤12), N(10,2²)', D.normCD(-9.99e99, 12, 2, 10), 0.8413447460685429);
check('inverse normal', D.invNorm(0.95, 2, 10), 13.289707253902943);
check('binomial P(X≤3), B(10,¼)', D.binCD(0, 3, 10, 0.25), 0.7758750915527344);
check('binomial P(X=3)', D.binPD(3, 10, 0.25), 0.25028228759765625);
check('Poisson P(X≤2), λ=3', D.poiCD(0, 2, 3), 0.42319008112684353);
check('inverse binomial', D.invBin(0.95, 20, 0.3), 9);
check('t', D.tCD(-9.99e99, 2, 5), 0.9490302605850709);
check('χ²', D.chiCD(0, 5, 3), 0.8282028557032669);
const xs = [1, 2, 4, 7, 9],
  ys = [2, 3, 5, 9, 10];
const reg = Object.fromEntries(C.regression('ax+b', xs, ys, null).vals);
check('regression', [reg.a, reg.b, reg.r], [1.0530973451327434, 0.9557522123893805, 0.9933581954]);
const one = C.oneVar(xs, null);
check('one variable', [one.mean, one.sigma, one.s, one.q1, one.med, one.q3], [4.6, 3.006659275674582, 3.361547262794322, 1.5, 4, 8]);
check('z test', T.z1({ m0: 5, s: 2, m: 5.8, n: 9, side: '≠' }).slice(0, 2).map((r) => r[1]), [1.2, 0.2301393404]);
check('simultaneous', C.simultaneous([[2, 1, 5], [1, -1, 1]].map((r) => r.map((x) => C.int(x)))).map((v) => v.f), [2, 1]);
check('quadratic', C.polynomial([1, -5, 6].map((x) => C.int(x))).map((r) => r.x.f).sort(), [2, 3]);
check('recursion names', C.evaluate(['0', '.', '5', 'u0', '+', '3'], { u0: C.int(4) }).f, 5);
console.log(bad ? `${bad} of ${n} wrong` : `All ${n} right`);
process.exitCode = bad ? 1 : 0;

// Guided practice beside the calculator: each skill lights the next key until the answer is on the screen.
(function () {
  const U = window.CGU,
    C = window.CG,
    apps = window.CGA,
    { Entry } = window.CGS;
  const pick = (a, b) => a + Math.floor(Math.random() * (b - a + 1));
  // a number as key presses
  const num = (n) => String(n).replace('-', '−').split('').join(' ');
  const LABEL = { '→k': '▶', '←': '◀', '↑': '▲', '↓': '▼', Next: '⇥', Prev: '⇤', frac: 'fraction', 'x²': 'x²', '^': 'power', Back: '↩' };
  const lists = (rows) => rows.map((l, c) => (c ? '→k ' : '') + l.map((v) => num(v) + ' EXE').join(' ')).join(' ');
  const show = (v, d = 4) => String(Number(v.toFixed(d))).replace('-', '−');
  const data = () => {
    const x = Array.from({ length: 5 }, (_, i) => 2 * i + pick(1, 2)),
      m = pick(2, 4);
    return [x, x.map((v) => m * v + pick(-2, 3))];
  };
  const wipeLists = () => {
    ['List1', 'List2', 'List3'].forEach((n) => delete C.VARS[n]);
    const a = apps.Statistics;
    Object.assign(a.g, { r: 0, c: 0, top: 0, left: 0, e: null });
    Object.assign(a.o, { calc: '1', x1: 'List1', f1: '1', x: 'List1', y: 'List2', f: '1', reg: 'ax+b' });
    a.f.sel = a.f.top = 0;
    Object.assign(a, { asked: false, kind: 'calc', gi: null });
  };
  const wipeGraphs = () => {
    const g = apps['Graph&Table'];
    for (const l of g.lines) Object.assign(l, { type: 'y=', e: new Entry(), e2: new Entry(), on: true });
    Object.assign(g, { tab: 0, sel: 0, type: 'y=', edit: false });
    g.v.mode = null;
    g.hidden = false;
    window.CGU.opt.vwin = true;
    Object.assign(g.v.gr.w, { xmin: -6.3, xmax: 6.3, xs: 1, ymin: -3.1, ymax: 3.1, ys: 1 });
  };
  const wipeEquation = () => Object.assign(apps.Equation, { tab: 0, type: 0, n: [0, 0], g: null });
  const SKILLS = [
    { name: 'Binomial probability', make() {
      const n = pick(10, 40), p = pick(15, 45), x = pick(Math.floor((n * p) / 100) - 1, Math.floor((n * p) / 100) + 2);
      return { ask: `X ~ B(${n}, 0.${p}). Find P(X ≤ ${x}).`, answer: show(C.D.binCD(0, x, n, p / 100)), steps: [['Open Distribution', '3'], ['Choose Binomial', '1'], ['Go down to x and type it', `↓ ↓ ${num(x)} EXE`], ['Type the number of trials', `${num(n)} EXE`], ['Type p', `. ${num(p)} EXE`], ['Move to Results', 'Next']] };
    }, before() {
      const d = apps.Distribution;
      Object.assign(d, { tail: 0, list: false, sel: 0 });
      d.f.sel = d.f.top = 0;
    } },
    { name: 'Inverse normal', make() {
      const m = pick(20, 80), s = pick(2, 9), p = pick(80, 97);
      return { ask: `X ~ N(${m}, ${s}²). Find a so that P(X ≤ a) = 0.${p}.`, answer: show(C.D.invNorm(p / 100, s, m)), steps: [['Open Distribution', '3'], ['Choose Normal', '2'], ['Go down to μ and type the mean', `↓ ↓ ↓ ↓ ${num(m)} EXE`], ['Type σ, not the variance', `${num(s)} EXE`], ['Move to Results', 'Next'], ['Move on to the probability', '→k'], ['Type the probability and the calculator finds x', `. ${num(p)} EXE`], ['Go back to x and press OK to see every digit', '← OK']] };
    }, before() {
      const d = apps.Distribution;
      Object.assign(d, { tail: 0, list: false, sel: 0 });
      d.xs.x = C.int(0);
      d.f.sel = d.f.top = 0;
    } },
    { name: 'Mean and standard deviation', make() {
      const x = Array.from({ length: 6 }, () => pick(3, 25));
      const o = C.oneVar(x, null);
      return { ask: `Find the mean and standard deviation of ${x.join(', ')}.`, answer: `x̄ = ${show(o.mean)}, σx = ${show(o.sigma)}`, steps: [['Open Statistics', '2'], ['Type the data into List 1', lists([x])], ['Move to Setup', 'Next'], ['Choose Calculate Summary Statistics', '1'], ['Move to Results. σx is the one Edexcel uses, sx divides by n − 1', 'Next']] };
    }, before: wipeLists },
    { name: 'PMCC and regression line', make() {
      const [x, y] = data();
      const r = Object.fromEntries(C.regression('ax+b', x, y, null).vals);
      return { ask: `x: ${x.join(', ')}. y: ${y.join(', ')}. Find the regression line and r.`, answer: `y = ${show(r.a)}x ${r.b < 0 ? '−' : '+'} ${show(Math.abs(r.b))}, r = ${show(r.r)}`, steps: [['Open Statistics', '2'], ['Type x into List 1 and y into List 2', lists([x, y])], ['Move to Setup', 'Next'], ['Choose Calculate Summary Statistics', '1'], ['Go down to 1-Variable and open its menu', '↓ OK'], ['Choose Linear Regression(ax+b)', '3'], ['Move to Results', 'Next']] };
    }, before: wipeLists },
    { name: 'Solve a quadratic', make() {
      const [p, q, k] = [pick(2, 7), pick(-6, -1), pick(2, 3)];
      const [B, D] = [k * q - p, -p * q]; // from (kx − p)(x + q)
      return { ask: `Solve ${k}x² ${B < 0 ? '−' : '+'} ${Math.abs(B)}x ${D < 0 ? '−' : '+'} ${Math.abs(D)} = 0.`, answer: `x = ${p % k ? `${p}/${k}` : p / k} and x = ${-q}`, steps: [['Open Equation. Its letter A is the orange one', 'ALPHA x'], ['Choose Polynomial', '2'], ['Choose Degree 2', 'OK'], ['Type the coefficients in order', [k, B, D].map((v) => num(v) + ' EXE').join(' ')], ['Move to Result', 'Next'], ['Go down for the other answer in full', '↓']] };
    }, before: wipeEquation },
    { name: 'Simultaneous equations', make() {
      const [x, y] = [pick(-5, 6), pick(-5, 6)], [a, b, d, e] = [pick(2, 5), pick(1, 4), pick(1, 3), -pick(2, 5)];
      const side = (p, q) => `${p}x ${q < 0 ? '−' : '+'} ${Math.abs(q)}y = ${p * x + q * y}`;
      return { ask: `Solve ${side(a, b)} and ${side(d, e)}.`.replaceAll('-', '−'), answer: `x = ${show(x)}, y = ${show(y)}`, steps: [['Open Equation. Its letter A is the orange one', 'ALPHA x'], ['Choose Simultaneous', '1'], ['Choose 2 Unknowns', 'OK'], ['Type each row', [a, b, a * x + b * y, d, e, d * x + e * y].map((v) => num(v) + ' EXE').join(' ')], ['Move to Result', 'Next']] };
    }, before: wipeEquation },
    { name: 'Where two graphs meet', make() {
      const [a, m] = [pick(1, 4), pick(1, 2)];
      const root = (m - Math.sqrt(m * m + 4 * a)) / 2;
      return { ask: `Find where y = x² − ${a} meets y = ${m}x.`, answer: `first point: x = ${show(root)}, then ▶ for x = ${show((m + Math.sqrt(m * m + 4 * a)) / 2)}`, steps: [['Open Graph&Table', '5'], ['Type the first curve', `x x² − ${num(a)} EXE`], ['Type the line', `${num(m)} x EXE`], ['Move to Graph', 'Next'], ['Choose Draw in the View Window menu', 'OK'], ['Open TOOLS, then Graph Solve', 'TOOLS 2'], ['Choose Intersection', '4'], ['Move on to the second point', '→k']] };
    }, before: wipeGraphs },
    { name: 'Definite integral', make() {
      const [b, n, c] = [pick(2, 5), pick(2, 4), pick(1, 6)];
      return { ask: `Work out ∫ (x${n === 2 ? '²' : n === 3 ? '³' : '⁴'} + ${c}) dx from 0 to ${b}.`, answer: C.text(C.show(C.recover(b ** (n + 1) / (n + 1) + c * b))), steps: [['Open Calculate', '1'], ['Open CATALOG, then Function Analysis', 'CATALOG 2'], ['Choose the integral', '3'], ['Type the lower limit, then the upper one', `0 →k ${b} →k`], ['Type the function', `x ^ ${n} →k + ${c}`], ['Work it out', 'EXE']] };
    } },
    { name: 'Iteration with Ans', make() {
      const a = pick(3, 9);
      let x = 2;
      for (let i = 0; i < 4; i++) x = Math.sqrt(x + a);
      return { ask: `Use xₙ₊₁ = √(xₙ + ${a}) with x₀ = 2 to find x₄.`, answer: show(x), steps: [['Open Calculate', '1'], ['Type the starting value', '2 EXE'], ['Type the formula, with Ans for xₙ', `√ ALPHA FORMAT + ${a} EXE`], ['Press EXE for each new value', 'EXE EXE EXE']] };
    } },
  ];
  // ---------- the panel ----------
  const framed = window !== window.parent;
  const paper = framed && location.hash === '#paper';
  const el = document.createElement('aside');
  el.id = 'practice';
  document.body.append(el);
  const s = { skill: null, task: null, keys: [], at: 0, open: !framed && innerWidth > 860, done: false };
  window.CGP = { SKILLS, s, begin, next: () => s.keys[s.at] };
  const btn = (k) => document.querySelector(`#keys [data-k="${CSS.escape(k)}"]`);
  function expand(task) {
    const out = [];
    task.steps.forEach(([, ks], i) => ks.split(' ').forEach((k) => out.push({ k, step: i })));
    return out;
  }
  function begin(i, again) {
    s.skill = i;
    const d = SKILLS[i];
    if (!again || !s.task) s.task = d.make();
    d.before?.();
    U.stack = [];
    U.on = true;
    U.shift = U.alpha = U.lock = false;
    U.app = null;
    U.home = 0;
    if (apps.Calculate.wipe) apps.Calculate.wipe();
    s.keys = expand(s.task);
    s.at = 0;
    s.done = s.wrong = s.reveal = false;
    U.render();
    draw();
  }
  function light() {
    document.querySelectorAll('#keys .lit').forEach((b) => b.classList.remove('lit'));
    if (s.skill !== null && !s.done && s.open) btn(s.keys[s.at]?.k)?.classList.add('lit');
  }
  const name = (k) => LABEL[k] || k;
  function draw() {
    if (paper) return;
    document.body.classList.toggle('with', s.open);
    document.body.classList.toggle('task', s.open && s.skill !== null);
    const t = s.task;
    let h = `<button class="px" data-do="toggle" aria-expanded="${s.open}">${s.open ? 'Hide practice' : 'Practice'}</button><button class="px" data-do="big" aria-pressed="${document.body.classList.contains('big')}">${document.body.classList.contains('big') ? 'Fit to window' : 'Enlarge'}</button>`;
    if (s.open) {
      if (s.skill === null) h += `<h1>Practise a skill</h1><p>Pick one and the next key lights up until the answer is on the screen.</p><div class="skills">${SKILLS.map((k, i) => `<button data-skill="${i}">${k.name}</button>`).join('')}</div>`;
      else {
        const step = s.keys[s.at]?.step ?? t.steps.length;
        h += `<button class="px back" data-do="list">All skills</button><h1>${SKILLS[s.skill].name}</h1><p class="ask">${t.ask.replaceAll('-', '−')}</p><ol>${t.steps.map(([say, ks], i) => `<li class="${i < step ? 'past' : i === step && !s.done ? 'now' : ''}"><span>${say}</span>${i === step && !s.done ? `<kbd>${s.keys.filter((q) => q.step === i).map((q) => `<b class="${s.keys.indexOf(q) < s.at ? 'was' : s.keys.indexOf(q) === s.at ? 'is' : ''}">${name(q.k)}</b>`).join('')}</kbd>` : ''}</li>`).join('')}</ol>`;
        h += s.done ? `<p class="yes">Done. You should see ${t.answer}</p>` : s.wrong ? `<p class="no">That was ${name(s.wrong)}. The lit key is ${name(s.keys[s.at].k)}.</p>` : '';
        h += `<div class="acts"><button data-do="new">New numbers</button><button data-do="again">Start again</button>${s.done ? '' : '<button data-do="press">Press it for me</button>'}</div>`;
      }
    }
    el.innerHTML = h;
    light();
    window.dispatchEvent(new Event('resize'));
  }
  // runs before every key. Saying true stops the key, so a wrong one cannot spoil the exercise.
  U.onkey = (k) => {
    if (s.skill === null || s.done || !s.open) return false;
    if (k === 'HOME' && s.keys[s.at].k !== 'HOME') return (s.skill = null), setTimeout(draw), false;
    const right = k === s.keys[s.at].k;
    s.wrong = right ? false : k;
    if (right && ++s.at >= s.keys.length) s.done = true;
    setTimeout(draw);
    return !right;
  };
  U.guided = () => s.skill !== null && s.open && !s.done;
  el.addEventListener('click', (ev) => {
    const b = ev.target.closest('button');
    if (!b) return;
    const d = b.dataset;
    if (d.skill !== undefined) return begin(+d.skill);
    if (d.do === 'toggle') s.open = !s.open;
    if (d.do === 'big') document.body.classList.toggle('big');
    if (d.do === 'list') s.skill = null;
    if (d.do === 'new') return begin(s.skill);
    if (d.do === 'again') return begin(s.skill, true);
    if (d.do === 'press') return U.press(s.keys[s.at].k);
    draw();
  });
  // inside Areté, Escape on the HOME screen closes the panel, as the old calculator did
  if (framed) {
    document.body.classList.add('framed');
    addEventListener('keydown', (ev) => ev.key === 'Escape' && (!U.app || !U.on) && !U.stack.length && window.parent.postMessage('arete:close-calculator', location.origin), true);
  }
  draw();
})();

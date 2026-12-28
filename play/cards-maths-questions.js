/* Short real questions to work out on paper. Leith, 27 Dec 2026: "they might aswell just ask me to do the question instead".
   Each one is a whole question with a number to type, like a short part on a real paper: no "what would you do first".
   A question uses its own topic and nothing from another one. If it has to, the card needs a line in NEEDS in parts.js.
   tools/checks/maths-questions.cjs works every answer out again. */
{
const FRAC = 0.0005;
// one box to fill in. more: tol, near (wrong answers people get), t (how the answer is written), unit, prompt
const box = (label, answer, more = {}) => { const {t, near, tol = FRAC, ...rest} = more; return {kind: 'num', label, answer, tol, ...(t ? {answerText: t} : {}), ...(near ? {near: near.map(([v, note]) => ({v, note}))} : {}), ...rest}; };
// a question, its boxes, and the working, which is shown under the last box
const ask = (q, boxes, model) => ({q, p: boxes.map((b, i) => (i === boxes.length - 1 ? {...b, model} : b))});
const work = (...cases) => ({cases: cases.map(({q, p}) => ({p: [{...p[0], prompt: q}, ...p.slice(1)]})), parts: '{p}'}); // the question sits over the first box

CARDS.push(
/* ---------- 1.2.6 Graphs of functions ---------- */
{id: 'ma-absf', name: '|f(x)| against f(|x|)', subj: 'maths', topic: 'The modulus function', spec: '1.2.6', tier: 1, start: 'K', replaces: ['Graph of y = |f(x)| from y = f(x)', 'Graph of y = f(|x|) from y = f(x)'],
  why: 'Papers give one graph and ask about both. They reflect different halves of it.',
  K: work(
    ask('$f(x) = x^2 - 6x + 5$ for all real $x$.', [
      box('Number of solutions of $|f(x)| = 4$', 3, {tol: 0, near: [[2, 'Those come from $f(x) = 4$. $f(x) = -4$ gives one more, at the minimum.'], [4, '$f(x) = -4$ only happens once, at the minimum.']]}),
      box('Number of solutions of $f(|x|) = 6$', 2, {tol: 0, near: [[1, 'If $x$ works then $-x$ works too.']]})],
      '$f$ has its minimum at $(3, -4)$. $f(x) = 4$ has two solutions and $f(x) = -4$ has one, so 3. For $f(|x|) = 6$, let $u = |x|$: $u^2 - 6u - 1 = 0$ has one positive root, which gives two values of $x$.'),
    ask('$f(x) = x^2 - 2x - 8$ for all real $x$.', [
      box('Number of solutions of $|f(x)| = 5$', 4, {tol: 0, near: [[2, 'Solve $f(x) = -5$ as well. The minimum is $-9$, so that has two solutions.']]}),
      box('Number of solutions of $f(|x|) = -8$', 3, {tol: 0, near: [[2, '$x = 0$ and $x = 2$ are right, but $x = -2$ works as well.']]})],
      '$f$ has its minimum at $(1, -9)$, so $f(x) = 5$ and $f(x) = -5$ have two solutions each. For $f(|x|) = -8$, $|x|^2 - 2|x| = 0$, so $|x| = 0$ or $2$ and $x = 0, \\pm 2$.'),
    ask('$f(x) = x^2 - 4x - 5$ for all real $x$. The equation $|f(x)| = k$ has exactly three solutions.', [
      box('$k =$', 9, {tol: 0, near: [[-9, '$|f(x)|$ is never negative. The minimum is reflected up to 9.'], [5, 'That is where it crosses the $y$-axis. Use the turning point.']]}),
      box('Least value of $f(|x|)$', -9, {tol: 0, near: [[0, 'That is the least value of $|f(x)|$.'], [9, '$f(|x|)$ keeps the part below the axis.'], [-5, 'That is at $x = 0$. The turning point is lower.']]})],
      '$f(x) = (x - 2)^2 - 9$. The minimum $(2, -9)$ reflects to $(2, 9)$, and the line $y = 9$ touches it there and cuts the curve twice more. $f(|x|)$ keeps everything where $x \\ge 0$, so it still reaches $-9$.'))
},
{id: 'ma-asym', name: 'Asymptotes of a reciprocal graph', subj: 'maths', topic: 'Graphs of functions', spec: '1.2.6', tier: 1, start: 'K', replaces: ['Asymptotes of y = k/(x + a) + b'],
  why: 'A sketch loses marks without both asymptotes and the crossing points.',
  K: work(
    ask('A curve has equation $y = \\dfrac{4}{x - 3} + 2$. Find its asymptotes and where it crosses the $x$-axis.', [
      box('Vertical asymptote: $x =$', 3, {tol: 0, near: [[-3, 'The denominator is 0 when $x = 3$.']]}), box('Horizontal asymptote: $y =$', 2, {tol: 0}), box('Crosses the $x$-axis at $x =$', 1, {tol: 0, near: [[5, '$\\frac{4}{x - 3} = -2$, so $x - 3 = -2$. Check the sign.']]})],
      '$\\dfrac{4}{x - 3} = -2$ gives $x - 3 = -2$, so $x = 1$.'),
    ask('A curve has equation $y = \\dfrac{6x + 5}{2x - 4}$. Find its asymptotes and where it crosses the $x$-axis.', [
      box('Vertical asymptote: $x =$', 2, {tol: 0, near: [[4, 'Set the whole denominator to 0: $2x - 4 = 0$.']]}), box('Horizontal asymptote: $y =$', 3, {tol: 0, near: [[6, 'Divide by the 2 as well: $6x \\div 2x$.'], [0, 'The numerator has an $x$ in it too.']]}), box('Crosses the $x$-axis at $x =$', -5 / 6, {t: '−5/6', tol: 0.005, near: [[5 / 6, 'Check the sign: $6x + 5 = 0$.']]})],
      'For large $x$, $y \\approx \\dfrac{6x}{2x} = 3$. It crosses where $6x + 5 = 0$.'),
    ask('A curve has equation $y = 5 - \\dfrac{10}{x + 4}$. Find its asymptotes and where it crosses the $x$-axis.', [
      box('Vertical asymptote: $x =$', -4, {tol: 0, near: [[4, 'The denominator is 0 when $x = -4$.']]}), box('Horizontal asymptote: $y =$', 5, {tol: 0}), box('Crosses the $x$-axis at $x =$', -2, {tol: 0, near: [[2, '$x + 4 = 2$, so take the 4 away.'], [-6, '$\\frac{10}{x + 4} = 5$, which is positive.']]})],
      '$\\dfrac{10}{x + 4} = 5$ gives $x + 4 = 2$, so $x = -2$.'))
},
{id: 'ma-modcount', name: 'How many solutions a modulus equation has', subj: 'maths', topic: 'The modulus function', spec: '1.2.6', tier: 1, start: 'K',
  why: 'The value at the corner decides whether there are two solutions, one or none.',
  K: work(
    ask('$f(x) = |3x - 6| - 4$<br><br>(a) $f(x) = k$ has exactly one solution. Find $k$.<br><br>(b) Solve $f(x) = 2$.', [
      box('(a) $k =$', -4, {tol: 0, near: [[2, 'That is the $x$ value of the corner. $k$ is the $y$ value.']]}), box('(b) Smaller $x =$', 0, {tol: 0}), box('Larger $x =$', 4, {tol: 0, near: [[8 / 3, 'Add the 4 first: $|3x - 6| = 6$.']]})],
      'The corner is $(2, -4)$. $|3x - 6| = 6$ gives $3x - 6 = \\pm 6$, so $x = 0$ or $x = 4$.'),
    ask('$f(x) = 10 - 2|x - 3|$<br><br>(a) $f(x) = k$ has exactly one solution. Find $k$.<br><br>(b) Solve $f(x) = 4$.', [
      box('(a) $k =$', 10, {tol: 0, near: [[3, 'That is the $x$ value of the corner. $k$ is the $y$ value.']]}), box('(b) Smaller $x =$', 0, {tol: 0}), box('Larger $x =$', 6, {tol: 0, near: [[9, 'Divide by the 2: $|x - 3| = 3$.']]})],
      'The corner is $(3, 10)$. $2|x - 3| = 6$, so $x - 3 = \\pm 3$.'),
    ask('$f(x) = 3|2x + 1| + 5$<br><br>(a) $f(x) = k$ has exactly one solution. Find $k$.<br><br>(b) Solve $f(x) = 20$.', [
      box('(a) $k =$', 5, {tol: 0, near: [[-0.5, 'That is the $x$ value of the corner. $k$ is the $y$ value.']]}), box('(b) Smaller $x =$', -3, {tol: 0}), box('Larger $x =$', 2, {tol: 0, near: [[7, 'Divide by the 3 as well: $|2x + 1| = 5$.']]})],
      'The corner is $\\left(-\\frac12, 5\\right)$. $3|2x + 1| = 15$, so $2x + 1 = \\pm 5$.'))
},
{id: 'ma-modmax', name: 'The corner of a modulus graph', subj: 'maths', topic: 'The modulus function', spec: '1.2.6', tier: 1, start: 'K',
  why: 'A modulus question usually starts by asking for the vertex and where the graph crosses the axes.',
  K: work(
    ask('Find the vertex of $y = 12 - |2x - 5|$, and where the graph crosses the $y$-axis.', [
      box('Vertex: $x =$', 2.5, {t: '5/2', near: [[5, 'Set the inside to 0: $2x - 5 = 0$.']]}), box('$y =$', 12, {tol: 0}), box('Crosses the $y$-axis at $y =$', 7, {tol: 0, near: [[17, '$|-5| = 5$, and it is taken away.']]})],
      'The inside is 0 at $x = \\frac52$, where $y = 12$. At $x = 0$, $y = 12 - |-5| = 7$.'),
    ask('Find the vertex of $y = 2|x + 3| - 8$, and where the graph crosses the $x$-axis on the right.', [
      box('Vertex: $x =$', -3, {tol: 0, near: [[3, 'Set the inside to 0: $x + 3 = 0$.']]}), box('$y =$', -8, {tol: 0}), box('Crosses the $x$-axis at $x =$', 1, {tol: 0, near: [[-7, 'That is the crossing on the left.'], [5, 'Divide by the 2: $|x + 3| = 4$.']]})],
      'The inside is 0 at $x = -3$, where $y = -8$. $2|x + 3| = 8$ gives $x + 3 = \\pm 4$.'),
    ask('Find the vertex of $y = 9 - 3|x - 2|$, and where the graph crosses the $y$-axis.', [
      box('Vertex: $x =$', 2, {tol: 0, near: [[-2, 'Set the inside to 0: $x - 2 = 0$.']]}), box('$y =$', 9, {tol: 0}), box('Crosses the $y$-axis at $y =$', 3, {tol: 0, near: [[15, '$|-2| = 2$, so you take 6 away.']]})],
      'The inside is 0 at $x = 2$, where $y = 9$. At $x = 0$, $y = 9 - 3 \\times 2 = 3$.'))
},
{id: 'ma-modulus', replaces: ['solve |f(x)| = g(x)'], name: 'Solving a modulus equation', subj: 'maths', topic: 'The modulus function', spec: '1.2.6', tier: 1, start: 'K',
  why: 'Both branches give a value of $x$, and one of them can be false. Keeping it loses the last mark.',
  K: work(
    ask('Solve $|2x - 3| = 5x - 10$. It has one solution.', [box('$x =$', 7 / 3, {t: '7/3', tol: 0.005, near: [[13 / 7, 'That makes $5x - 10$ negative, and a modulus cannot be negative.']]})],
      '$2x - 3 = 5x - 10$ gives $x = \\frac73$. $-(2x - 3) = 5x - 10$ gives $x = \\frac{13}{7}$, but then $5x - 10 < 0$, so reject it.'),
    ask('Solve $30 - 6x = 5|x - 2| + 4$. It has one solution.', [box('$x =$', 36 / 11, {t: '36/11', tol: 0.005, near: [[16, 'That came from the branch for $x < 2$, and 16 is not less than 2.']]})],
      '$x \\ge 2$: $30 - 6x = 5x - 6$ gives $x = \\frac{36}{11}$. $x < 2$: $30 - 6x = 14 - 5x$ gives $x = 16$, which is not less than 2.'),
    ask('Solve $|x - 4| = 2x + 1$. It has one solution.', [box('$x =$', 1, {tol: 0, near: [[-5, 'That makes $2x + 1$ negative, and a modulus cannot be negative.']]})],
      '$x - 4 = 2x + 1$ gives $x = -5$, but then $2x + 1 < 0$. $4 - x = 2x + 1$ gives $x = 1$.'))
},
{id: 'ma-onebranch', name: 'When a line meets a modulus graph twice', subj: 'maths', topic: 'The modulus function', spec: '1.2.6', tier: 1, start: 'K',
  why: 'The two ends of the range are the line through the corner and the line parallel to a branch.',
  K: work(
    ask('The line $y = kx$ meets the graph of $y = |2x - 6|$ at two different points. The range of $k$ is $a < k < b$.', [box('$a =$', 0, {tol: 0, near: [[-2, 'A line sloping down through the origin misses the V until it is steeper than the left branch, and then it only meets it once.']]}), box('$b =$', 2, {tol: 0})],
      'Through the corner $(3, 0)$ the gradient is 0. Parallel to the right branch it is 2, and it then meets only the left branch.'),
    ask('The line $y = kx$ meets the graph of $y = |x - 4| + 3$ at two different points. The range of $k$ is $a < k < b$.', [box('$a =$', 0.75, {t: '3/4', near: [[4 / 3, 'Upside down: the gradient from $O$ to $(4, 3)$ is $3 \\div 4$.'], [0, 'The corner is at $(4, 3)$, not on the $x$-axis.']]}), box('$b =$', 1, {tol: 0})],
      'Through the corner $(4, 3)$ the gradient is $\\frac34$. Parallel to the right branch it is 1.'),
    ask('The line $y = kx + 4$ meets the graph of $y = 2|x - 3| + 1$ at two different points. The range of $k$ is $a < k < b$.', [box('$a =$', -1, {tol: 0, near: [[-2, 'That is parallel to the left branch, and the line passes below the corner. Go through the corner.']]}), box('$b =$', 2, {tol: 0})],
      'Through the corner $(3, 1)$: $3k + 4 = 1$, so $k = -1$. Parallel to the right branch, $k = 2$.'))
},
{id: 'ma-big-modulus', name: 'A full modulus question', subj: 'maths', topic: 'The modulus function', spec: '1.2.6', tier: 1, start: 'K',
  why: 'Each branch only counts on its own side of the vertex. The 2024 report has people keeping roots that fail.',
  K: work(
    ask('$f(x) = 2|x - 3| + 1$<br><br>(a) Find the least value of $f(x)$. <b>[1]</b><br><br>(b) Solve $f(x) = x + 4$. <b>[4]</b>', [
      box('(a) Least value', 1, {tol: 0, near: [[3, 'That is the $x$ value where it happens.']]}), box('(b) Smaller $x =$', 1, {tol: 0}), box('Larger $x =$', 9, {tol: 0})],
      '$x \\ge 3$: $2x - 5 = x + 4$ gives $x = 9$. $x < 3$: $7 - 2x = x + 4$ gives $x = 1$. Both fit their branch.'),
    ask('$f(x) = 4 - |3x - 6|$<br><br>(a) Find the greatest value of $f(x)$. <b>[1]</b><br><br>(b) Solve $f(x) = x - 2$. <b>[4]</b>', [
      box('(a) Greatest value', 4, {tol: 0, near: [[2, 'That is the $x$ value where it happens.']]}), box('(b) Smaller $x =$', 0, {tol: 0}), box('Larger $x =$', 3, {tol: 0})],
      '$x \\ge 2$: $10 - 3x = x - 2$ gives $x = 3$. $x < 2$: $3x - 2 = x - 2$ gives $x = 0$. Both fit their branch.'),
    ask('$f(x) = 3|x - 2| + 4$<br><br>(a) Find the least value of $f(x)$. <b>[1]</b><br><br>(b) Solve $f(x) = 2x + 9$. <b>[4]</b>', [
      box('(a) Least value', 4, {tol: 0, near: [[2, 'That is the $x$ value where it happens.']]}), box('(b) Smaller $x =$', 0.2, {t: '1/5'}), box('Larger $x =$', 11, {tol: 0})],
      '$x \\ge 2$: $3x - 2 = 2x + 9$ gives $x = 11$. $x < 2$: $10 - 3x = 2x + 9$ gives $x = \\frac15$. Both fit their branch.'))
},

/* ---------- 1.2.10 Functions in modelling ---------- */
{id: 'ma-limitation', name: 'Using a model and its limitation', subj: 'maths', topic: 'Functions in modelling', spec: '1.2.10', tier: 2, start: 'K',
  why: 'Modelling questions end with a mark for a limitation, and it has to be about this model.',
  K: work(
    {q: 'A ball is thrown. Its height, $y$ metres, when it has gone $x$ metres along flat ground is modelled by $y = 1.5 + x - 0.02x^2$.', p: [
      box('(a) Greatest height', 14, {tol: 0.01, unit: 'm', near: [[25, 'That is the value of $x$ where it happens. Put it back in.'], [12.5, 'Add the 1.5.']]}),
      box('(b) How far away it lands, to 3 significant figures', 51.5, {tol: 0.06, unit: 'm', near: [[50, 'The ball starts 1.5 m up, so it goes further than that.'], [25, 'That is where it is highest.']], model: '$y = 14 - 0.02(x - 25)^2$, so the greatest height is 14. When $y = 0$, $(x - 25)^2 = 700$ and $x = 25 + \\sqrt{700}$.'}),
      {kind: 'pick', prompt: '(c) Which limitation earns the mark?', options: ['The model does not allow for air resistance on the ball', 'The model has the ball landing, but it might bounce', 'The model starts at 1.5, but the ball started on the ground', 'The model is a curve, and balls travel in straight lines'], answer: 0, why: 'It says what this model leaves out while the ball is in the air.'}]},
    {q: 'The value, £$V$, of a car $t$ years after it is bought is modelled by $V = 20\\,000 - 2500t$.', p: [
      box('(a) Value after 3 years: £', 12500, {tol: 0, near: [[7500, 'That is how much it has lost.']]}),
      box('(b) Value of $t$ when the model gives £4000', 6.4, {tol: 0.001, near: [[1.6, 'It has to lose £16 000, not £4000.']], model: '(a) $20\\,000 - 7500$. (b) $2500t = 16\\,000$.'}),
      {kind: 'pick', prompt: '(c) Which limitation earns the mark?', options: ['The model gives a negative value after 8 years', 'The model gives a value of £20 000 at the start', 'The model may not be right for every type of car', 'The model does not give a value to the nearest penny'], answer: 0, why: 'A car is never worth less than nothing, so the model fails after 8 years.'}]},
    {q: 'The arch of a tunnel is modelled by $y = 4.8 - 0.3x^2$, where $y$ metres is the height above the road at a distance $x$ metres from the middle.', p: [
      box('(a) Width of the tunnel at road level', 8, {tol: 0, unit: 'm', near: [[4, 'That is from the middle to one side.']]}),
      box('(b) Greatest height of a lorry 4 m wide that fits, driving down the middle', 3.6, {tol: 0.001, unit: 'm', near: [[0, 'The lorry goes 2 m each side of the middle, so use $x = 2$.'], [4.8, 'That is the height in the middle. The top corners touch first.']], model: '(a) $x^2 = 16$, so $x = \\pm 4$. (b) At $x = 2$, $y = 4.8 - 1.2$.'}),
      {kind: 'pick', prompt: '(c) A lorry 3.5 m high and 4 m wide wants to use the tunnel. Which comment earns the mark?', options: ['It fits in the model, but it must stay exactly in the middle', 'It does not fit, because the model says it is too high', 'It fits easily, because the tunnel is 4.8 m high', 'You cannot tell, because every model has mistakes in it'], answer: 0, why: 'It has only 0.1 m to spare at the corners, and a real driver cannot stay exactly central.'}]})
},

/* ---------- 1.7.3 Chain, product, quotient ---------- */
{id: 'ma-flipdx', name: 'When x is given in terms of y', subj: 'maths', topic: 'Chain, product and quotient rules', spec: '1.7.3', tier: 1, start: 'K', replaces: ['dy/dx from dx/dy'],
  why: 'Differentiate with respect to $y$, then flip it. Forgetting to flip loses the answer mark.',
  K: work(
    ask('A curve has equation $x = 2y^2 + 5y - 3$. Find the gradient of the curve at the point where $y = 1$.', [box('Gradient', 1 / 9, {t: '1/9', near: [[9, 'That is $\\frac{dx}{dy}$. Flip it.']]})],
      '$\\frac{dx}{dy} = 4y + 5 = 9$, so $\\frac{dy}{dx} = \\frac19$.'),
    ask('A curve has equation $x = (2y - 1)^3$. Find the gradient of the curve at the point where $y = 2$.', [box('Gradient', 1 / 54, {t: '1/54', near: [[54, 'That is $\\frac{dx}{dy}$. Flip it.'], [1 / 27, 'Multiply by the 2 from inside the bracket.']]})],
      '$\\frac{dx}{dy} = 3(2y - 1)^2 \\times 2 = 6 \\times 9 = 54$, so $\\frac{dy}{dx} = \\frac{1}{54}$.'),
    ask('A curve has equation $x = ye^{2y}$. Find the gradient of the curve at the point where $y = 1$, to 3 significant figures.', [box('Gradient', 0.0451, {tol: 0.0001, near: [[22.2, 'That is $\\frac{dx}{dy}$. Flip it.'], [0.0677, 'It is a product, so there are two terms: $e^{2y} + 2ye^{2y}$.']]})],
      '$\\frac{dx}{dy} = e^{2y} + 2ye^{2y} = 3e^2$, so $\\frac{dy}{dx} = \\dfrac{1}{3e^2} = 0.0451$.'))
},
{id: 'ma-rates', name: 'Linking two rates', subj: 'maths', topic: 'Connected rates of change', spec: '1.7.3', tier: 1, start: 'K', replaces: ['Connected rates: dV/dt from dV/dr and dr/dt'],
  why: 'Write the chain first. It tells you whether to multiply or divide.',
  K: work(
    ask('The side of a cube is $x$ cm. It grows at 0.2 cm per second. Find the rate at which the volume is increasing when $x = 4$.', [box('Rate', 9.6, {unit: 'cm³ per second', near: [[12.8, 'That uses $V$. You need $\\frac{dV}{dx} = 3x^2$.'], [240, 'Multiply by $\\frac{dx}{dt}$, do not divide.']]})],
      '$\\frac{dV}{dt} = 3x^2 \\times 0.2 = 48 \\times 0.2$'),
    ask('The area of a circular stain grows at 12 cm² per second. Find the rate at which its radius is increasing when the radius is 3 cm, to 3 significant figures.', [box('Rate', 0.637, {tol: 0.001, unit: 'cm per second', near: [[0.424, 'That uses $A$. You need $\\frac{dA}{dr} = 2\\pi r$.'], [226, 'Divide by $\\frac{dA}{dr}$, do not multiply.']]})],
      '$\\frac{dr}{dt} = 12 \\div 2\\pi r = 12 \\div 6\\pi$'),
    ask('A spherical balloon is filled at 50 cm³ per second. Find the rate at which its radius is increasing when the radius is 5 cm, to 3 significant figures. The volume is $V = \\frac43\\pi r^3$.', [box('Rate', 0.159, {tol: 0.001, unit: 'cm per second', near: [[0.0955, 'That uses $V$. You need $\\frac{dV}{dr} = 4\\pi r^2$.']]})],
      '$\\frac{dr}{dt} = 50 \\div 4\\pi r^2 = 50 \\div 100\\pi$'))
},
{id: 'ma-big-rates', name: 'A full connected rates question', subj: 'maths', topic: 'Connected rates of change', spec: '1.7.3', tier: 1, start: 'K',
  why: 'The second part nearly always uses the rate from the first.',
  K: work(
    ask('Air goes into a spherical balloon at 20 cm³ per second. The volume is $V = \\frac43\\pi r^3$ and the surface area is $S = 4\\pi r^2$. When $r = 5$, find<br><br>(a) $\\dfrac{dr}{dt}$, to 3 significant figures <b>[4]</b><br><br>(b) $\\dfrac{dS}{dt}$ <b>[3]</b>', [
      box('(a)', 0.0637, {tol: 0.0001, unit: 'cm per second', near: [[0.0382, 'That uses $V$. You need $\\frac{dV}{dr}$.']]}), box('(b)', 8, {tol: 0.01, unit: 'cm² per second', near: [[20, 'That uses $S$. You need $\\frac{dS}{dr} = 8\\pi r$.']]})],
      '(a) $\\frac{dV}{dr} = 4\\pi r^2 = 100\\pi$, so $\\frac{dr}{dt} = \\frac{20}{100\\pi}$. (b) $\\frac{dS}{dt} = 8\\pi r \\times \\frac{dr}{dt} = 40\\pi \\times \\frac{1}{5\\pi} = 8$.'),
    ask('Water is poured into an upside-down cone at 6 cm³ per second. When the depth is $h$ cm, the volume of water is $V = \\frac{1}{12}\\pi h^3$. Find, to 3 significant figures,<br><br>(a) the volume when $h = 4$ <b>[1]</b><br><br>(b) the rate at which the depth is increasing when $h = 4$ <b>[4]</b>', [
      box('(a)', 16.8, {tol: 0.06, unit: 'cm³'}), box('(b)', 0.477, {tol: 0.001, unit: 'cm per second', near: [[0.358, 'That uses $V$. You need $\\frac{dV}{dh}$.'], [75.4, 'Divide by $\\frac{dV}{dh}$, do not multiply.']]})],
      '(b) $\\frac{dV}{dh} = \\frac14\\pi h^2 = 4\\pi$, so $\\frac{dh}{dt} = 6 \\div 4\\pi$.'),
    ask('A metal cube with side $x$ cm is heated, and its volume increases at 6 cm³ per minute. When $x = 5$, find<br><br>(a) $\\dfrac{dx}{dt}$ <b>[3]</b><br><br>(b) the rate at which the surface area is increasing <b>[3]</b>', [
      box('(a)', 0.08, {tol: 0.0001, unit: 'cm per minute', near: [[0.048, 'That uses $V = 125$. You need $\\frac{dV}{dx} = 75$.']]}), box('(b)', 4.8, {tol: 0.001, unit: 'cm² per minute', near: [[0.8, 'A cube has 6 faces, so $S = 6x^2$.'], [12, 'That uses $S$. You need $\\frac{dS}{dx} = 12x$.']]})],
      '(a) $6 \\div 3x^2 = 6 \\div 75$. (b) $S = 6x^2$, so $\\frac{dS}{dt} = 12x \\times 0.08 = 60 \\times 0.08$.'))
},

/* ---------- 1.7.2 Applications ---------- */
{id: 'ma-increasing', name: 'Increasing and decreasing', subj: 'maths', topic: 'Tangents and stationary points', spec: '1.7.2', tier: 1, start: 'K', replaces: ['f is increasing when', 'f is decreasing when'],
  why: 'Differentiate, solve the quadratic, then choose between the roots or outside them.',
  K: work(
    ask('$f(x) = x^3 - 6x^2 - 15x + 4$<br><br>$f$ is decreasing for $a < x < b$.', [box('$a =$', -1, {tol: 0, near: [[1, 'Check the signs: $(x - 5)(x + 1) = 0$.']]}), box('$b =$', 5, {tol: 0})],
      "$f'(x) = 3x^2 - 12x - 15 = 3(x - 5)(x + 1)$, which is negative between the roots."),
    ask('$f(x) = 2x^3 - 3x^2 - 36x + 1$<br><br>$f$ is decreasing for $a < x < b$.', [box('$a =$', -2, {tol: 0, near: [[2, 'Check the signs: $(x - 3)(x + 2) = 0$.']]}), box('$b =$', 3, {tol: 0})],
      "$f'(x) = 6x^2 - 6x - 36 = 6(x - 3)(x + 2)$, which is negative between the roots."),
    ask('$f(x) = 5 + 12x - x^3$<br><br>$f$ is increasing for $a < x < b$.', [box('$a =$', -2, {tol: 0, near: [[0, 'Solve $12 - 3x^2 = 0$. It has a negative root as well.']]}), box('$b =$', 2, {tol: 0, near: [[4, 'Square root it: $x^2 = 4$.']]})],
      "$f'(x) = 12 - 3x^2$, which is positive when $x^2 < 4$."))
},
{id: 'ma-normal', name: 'Equation of a normal', subj: 'maths', topic: 'Tangents and stationary points', spec: '1.7.2', tier: 1, start: 'K', replaces: ['Gradient of the normal when the tangent has gradient m'],
  why: 'Answering with the tangent when the question says normal throws away most of the marks.',
  K: work(
    ask('A curve has equation $y = 2x^2 - 6x + 1$. The normal to the curve at $P(3, 1)$ has equation $y = mx + c$.', [box('$m =$', -1 / 6, {t: '−1/6', near: [[6, 'That is the tangent.'], [1 / 6, 'Change the sign as well.']]}), box('$c =$', 1.5, {t: '3/2', near: [[-17, 'That is the tangent.'], [0.5, 'Check the sign of the gradient.']]})],
      '$\\frac{dy}{dx} = 4x - 6 = 6$, so the normal has gradient $-\\frac16$. $1 = -\\frac16 \\times 3 + c$.'),
    ask('A curve has equation $y = 8\\sqrt x - x$. The normal to the curve at $P(4, 12)$ has equation $y = mx + c$.', [box('$m =$', -1, {tol: 0, near: [[1, 'That is the tangent.']]}), box('$c =$', 16, {tol: 0, near: [[8, 'That is the tangent.']]})],
      '$\\frac{dy}{dx} = \\dfrac{4}{\\sqrt x} - 1 = 1$, so the normal has gradient $-1$. $12 = -4 + c$.'),
    ask('A curve has equation $y = \\dfrac{12}{x}$. The normal to the curve at $P(2, 6)$ has equation $y = mx + c$.', [box('$m =$', 1 / 3, {t: '1/3', near: [[-3, 'That is the tangent.'], [-1 / 3, 'Change the sign as well.']]}), box('$c =$', 16 / 3, {t: '16/3', tol: 0.005, near: [[12, 'That is the tangent.']]})],
      '$\\frac{dy}{dx} = -\\dfrac{12}{x^2} = -3$, so the normal has gradient $\\frac13$. $6 = \\frac23 + c$.'))
},
{id: 'ma-big-stationary', name: 'Stationary points in full', subj: 'maths', topic: 'Tangents and stationary points', spec: '1.7.2', tier: 1, start: 'K',
  why: 'Factorise, never divide by something with $x$ in it, or a stationary point disappears.',
  K: work(
    ask('$f(x) = x^2e^{-2x}$<br><br>(a) Find the $x$ values of the two stationary points. <b>[5]</b><br><br>(b) Find the $y$ value of the maximum, to 3 significant figures. <b>[1]</b>', [box('(a) Smaller $x =$', 0, {tol: 0}), box('Larger $x =$', 1, {tol: 0}), box('(b) $y =$', 0.135, {tol: 0.001, near: [[0, 'That is the minimum.'], [7.39, 'The power is negative: $e^{-2}$.']]})],
      "$f'(x) = 2xe^{-2x} - 2x^2e^{-2x} = 2xe^{-2x}(1 - x)$. The maximum is at $x = 1$, where $y = e^{-2}$."),
    ask('$f(x) = (x^2 - 3)e^x$<br><br>(a) Find the $x$ values of the two stationary points. <b>[5]</b><br><br>(b) Find the $y$ value of the maximum, to 3 significant figures. <b>[1]</b>', [box('(a) Smaller $x =$', -3, {tol: 0}), box('Larger $x =$', 1, {tol: 0}), box('(b) $y =$', 0.299, {tol: 0.001, near: [[-5.44, 'That is the minimum, at $x = 1$.']]})],
      "$f'(x) = e^x(x^2 + 2x - 3) = e^x(x + 3)(x - 1)$. The maximum is at $x = -3$, where $y = 6e^{-3}$."),
    ask('$f(x) = x^3 - 3x^2 - 9x + 11$<br><br>(a) Find the $x$ values of the two stationary points. <b>[4]</b><br><br>(b) Find the $y$ value of the maximum. <b>[2]</b>', [box('(a) Smaller $x =$', -1, {tol: 0}), box('Larger $x =$', 3, {tol: 0}), box('(b) $y =$', 16, {tol: 0, near: [[-16, 'That is the minimum, at $x = 3$.']]})],
      "$f'(x) = 3x^2 - 6x - 9 = 3(x - 3)(x + 1)$. $f''(x) = 6x - 6$ is negative at $x = -1$, so that is the maximum, and $f(-1) = 16$."))
},
{id: 'ma-big-optimise', name: 'The least or greatest possible value', subj: 'maths', topic: 'Tangents and stationary points', spec: '1.7.2', tier: 1, start: 'K',
  why: 'Get it in one variable, differentiate, then go back and answer what was asked.',
  K: work(
    ask('A closed cylinder has radius $r$ cm and volume $250\\pi$ cm³.<br><br>(a) Find the value of $r$ that makes its surface area least. <b>[6]</b><br><br>(b) Find the least surface area, to the nearest whole number. <b>[2]</b>', [box('(a) $r =$', 5, {tol: 0.001, near: [[6.3, 'It has two circular ends, so $S = 2\\pi r^2 + 2\\pi rh$.']]}), box('(b)', 471, {tol: 0.6, unit: 'cm²', near: [[314, 'It has two circular ends, so $S = 2\\pi r^2 + 2\\pi rh$.']]})],
      '$h = \\dfrac{250}{r^2}$, so $S = 2\\pi r^2 + \\dfrac{500\\pi}{r}$. $\\frac{dS}{dr} = 4\\pi r - \\dfrac{500\\pi}{r^2} = 0$ gives $r^3 = 125$. Then $S = 50\\pi + 100\\pi$.'),
    ask('An open box has a square base of side $x$ cm, no lid, and volume 32 000 cm³.<br><br>(a) Find the value of $x$ that makes the area of card least. <b>[6]</b><br><br>(b) Find the least area of card. <b>[2]</b>', [box('(a) $x =$', 40, {tol: 0.001, near: [[31.7, 'There is no lid, so the base only counts once.']]}), box('(b)', 4800, {tol: 0.5, unit: 'cm²', near: [[6400, 'There is no lid, so the base only counts once.']]})],
      'The height is $\\dfrac{32\\,000}{x^2}$, so $A = x^2 + \\dfrac{128\\,000}{x}$. $2x - \\dfrac{128\\,000}{x^2} = 0$ gives $x^3 = 64\\,000$. Then $A = 1600 + 3200$.'),
    ask('A farmer has 80 m of fence for three sides of a rectangle. A wall is the fourth side. The two sides that touch the wall are $x$ m long.<br><br>(a) Find the value of $x$ that makes the area greatest. <b>[4]</b><br><br>(b) Find the greatest area. <b>[1]</b>', [box('(a) $x =$', 20, {tol: 0, near: [[40, 'Differentiate $80x - 2x^2$: the second term gives $4x$.']]}), box('(b)', 800, {tol: 0, unit: 'm²', near: [[400, 'The side along the wall is $80 - 2x = 40$, not 20.']]})],
      '$A = x(80 - 2x) = 80x - 2x^2$, so $80 - 4x = 0$ and $x = 20$. Then $A = 20 \\times 40$.'))
},

/* ---------- 1.8.2 Definite integrals and areas ---------- */
{id: 'ma-below', name: 'Areas below the axis', subj: 'maths', topic: 'Definite integrals and areas', spec: '1.8.2', tier: 1, start: 'K', replaces: ['A region below the x-axis gives an integral that is'],
  why: 'Integrating straight across lets the parts cancel. Find where the curve crosses first, then add the sizes.',
  K: work(
    ask('Find the total area between the curve $y = x^2 - 4x$ and the $x$-axis from $x = 0$ to $x = 6$.', [box('Area', 64 / 3, {t: '64/3', tol: 0.04, near: [[0, 'The two parts cancelled. Split it at $x = 4$.'], [32 / 3, 'That is one of the two parts.']]})],
      'It crosses at $x = 4$. From 0 to 4 the integral is $-\\frac{32}{3}$, and from 4 to 6 it is $\\frac{32}{3}$.'),
    ask('Find the total area between the curve $y = x(x - 2)(x - 4)$ and the $x$-axis from $x = 0$ to $x = 4$.', [box('Area', 8, {tol: 0, near: [[0, 'The two parts cancelled. Split it at $x = 2$.'], [4, 'That is one of the two parts.']]})],
      '$y = x^3 - 6x^2 + 8x$. From 0 to 2 the integral is 4, and from 2 to 4 it is $-4$.'),
    ask('Find the total area between the curve $y = 3x^2 - 12$ and the $x$-axis from $x = 0$ to $x = 3$.', [box('Area', 23, {tol: 0, near: [[9, 'The parts cancelled. Split it at $x = 2$.'], [-9, 'The parts cancelled. Split it at $x = 2$.'], [16, 'That is the part below the axis only.']]})],
      '$\\big[x^3 - 12x\\big]$ gives $-16$ from 0 to 2, and 7 from 2 to 3.'))
},
{id: 'ma-big-area', name: 'Area between a line and a curve', subj: 'maths', topic: 'Definite integrals and areas', spec: '1.8.2', tier: 1, start: 'K',
  why: 'Find where they meet, then integrate the top minus the bottom.',
  K: work(
    ask('The curve $C$ has equation $y = x^2 - 2x - 3$ and the line $l$ has equation $y = x + 1$.<br><br>(a) Find the $x$ values where they meet. <b>[2]</b><br><br>(b) Find the exact area between $C$ and $l$. <b>[5]</b>', [box('(a) Smaller $x =$', -1, {tol: 0}), box('Larger $x =$', 4, {tol: 0}), box('(b) Area', 125 / 6, {t: '125/6', tol: 0.04, near: [[-125 / 6, 'Line minus curve, because the line is on top.']]})],
      '$x^2 - 3x - 4 = 0$ gives $-1$ and 4. The area is $\\displaystyle\\int_{-1}^4 (4 + 3x - x^2)\\,dx = \\frac{125}{6}$. It does not matter that some of it is below the axis.'),
    ask('The curve $C$ has equation $y = 6x - x^2$ and the line $l$ has equation $y = 2x$.<br><br>(a) Find the $x$ values where they meet. <b>[2]</b><br><br>(b) Find the exact area between $C$ and $l$. <b>[4]</b>', [box('(a) Smaller $x =$', 0, {tol: 0}), box('Larger $x =$', 4, {tol: 0}), box('(b) Area', 32 / 3, {t: '32/3', tol: 0.04, near: [[80 / 3, 'That is the area under the curve. Take the triangle under the line away.'], [-32 / 3, 'Curve minus line, because the curve is on top.']]})],
      '$4x - x^2 = 0$ gives 0 and 4. The area is $\\displaystyle\\int_0^4 (4x - x^2)\\,dx = 32 - \\frac{64}{3}$.'),
    ask('The curve $C$ has equation $y = x^2 - 4x + 5$ and the line $l$ has equation $y = x + 1$.<br><br>(a) Find the $x$ values where they meet. <b>[2]</b><br><br>(b) Find the exact area between $C$ and $l$. <b>[5]</b>', [box('(a) Smaller $x =$', 1, {tol: 0}), box('Larger $x =$', 4, {tol: 0}), box('(b) Area', 4.5, {t: '9/2', near: [[-4.5, 'Line minus curve, because the line is on top.'], [6, 'That is the area under the curve. Take it away from the area under the line.']]})],
      '$x^2 - 5x + 4 = 0$ gives 1 and 4. The area is $\\displaystyle\\int_1^4 (5x - x^2 - 4)\\,dx = \\frac92$.'))
},

/* ---------- 1.8.4 Integration by substitution ---------- */
{id: 'ma-fof', name: 'When the top is the derivative of the bottom', subj: 'maths', topic: 'Reverse chain rule', spec: '1.8.4', tier: 1, start: 'K', replaces: ['∫ (f\'(x))/(f(x)) dx'],
  why: 'If the top is a multiple of the derivative of the bottom, it is a log. No substitution needed.',
  K: work(
    ask('$\\displaystyle\\int_0^2 \\frac{x}{x^2 + 1}\\,dx = a\\ln 5$. Show your working on paper and find $a$.', [box('$a =$', 0.5, {t: '1/2', near: [[1, 'The derivative of the bottom is $2x$, and you only have $x$.'], [2, 'Divide by the 2, do not multiply.']]})],
      '$\\Big[\\frac12\\ln(x^2 + 1)\\Big]_0^2 = \\frac12\\ln 5 - \\frac12\\ln 1$'),
    ask('$\\displaystyle\\int_0^1 \\frac{6x}{2x^2 + 1}\\,dx = a\\ln 3$. Show your working on paper and find $a$.', [box('$a =$', 1.5, {t: '3/2', near: [[6, 'The derivative of the bottom is $4x$, so divide by 4.'], [3, 'The derivative of the bottom is $4x$, not $2x$.'], [2 / 3, 'Upside down: $6 \\div 4$.']]})],
      '$\\Big[\\frac32\\ln(2x^2 + 1)\\Big]_0^1 = \\frac32\\ln 3 - \\frac32\\ln 1$'),
    ask('$\\displaystyle\\int_0^{\\frac\\pi2} \\frac{\\cos x}{1 + 2\\sin x}\\,dx = a\\ln 3$. Show your working on paper and find $a$.', [box('$a =$', 0.5, {t: '1/2', near: [[-0.5, 'The derivative of $\\sin x$ is $\\cos x$, with no minus.'], [1, 'The derivative of the bottom is $2\\cos x$.'], [2, 'Divide by the 2, do not multiply.']]})],
      '$\\Big[\\frac12\\ln(1 + 2\\sin x)\\Big]_0^{\\pi/2} = \\frac12\\ln 3 - \\frac12\\ln 1$'))
},
{id: 'ma-revchain', name: 'A function and its derivative multiplied', subj: 'maths', topic: 'Reverse chain rule', spec: '1.8.4', tier: 1, start: 'K', replaces: ['∫ f\'(x)(f(x))^n dx'],
  why: 'Spotting it saves a whole substitution. In 2022 people used parts and got stuck.',
  K: work(
    ask('Find the exact value of $\\displaystyle\\int_0^1 x(x^2 + 1)^3\\,dx$.', [box('Answer', 15 / 8, {t: '15/8', near: [[3.75, 'The derivative of the bracket is $2x$, so halve it.'], [2, 'The lower limit gives $\\frac18$, not 0.']]})],
      '$\\Big[\\frac18(x^2 + 1)^4\\Big]_0^1 = 2 - \\frac18$'),
    ask('Find the exact value of $\\displaystyle\\int_0^{\\frac\\pi2} \\cos x\\sin^3 x\\,dx$.', [box('Answer', 0.25, {t: '1/4', near: [[-0.25, 'The derivative of $\\sin x$ is $\\cos x$, with no minus.'], [1 / 3, 'Add 1 to the power before you divide.'], [4, 'Divide by the new power, do not multiply.']]})],
      '$\\Big[\\frac14\\sin^4 x\\Big]_0^{\\pi/2} = \\frac14$'),
    ask('Find the exact value of $\\displaystyle\\int_0^4 \\frac{x}{\\sqrt{x^2 + 9}}\\,dx$.', [box('Answer', 2, {tol: 0, near: [[1, 'The $\\frac12$ from the $2x$ cancels with dividing by the power $\\frac12$.'], [4, 'Halve it: the derivative of the inside is $2x$.'], [5, 'The lower limit gives 3, not 0.']]})],
      '$\\Big[\\sqrt{x^2 + 9}\\Big]_0^4 = 5 - 3$'))
},
{id: 'ma-substitution', replaces: ['definite integral by substitution: what changes with u'], name: 'A substitution with new limits', subj: 'maths', topic: 'Integration by substitution', spec: '1.8.4', tier: 1, start: 'K',
  why: 'Change three things every time: the function, the $dx$ and the limits.',
  K: work(
    ask('Use the substitution $u = 2x + 1$ to find the exact value of $\\displaystyle\\int_0^4 \\frac{x}{\\sqrt{2x + 1}}\\,dx$. <b>[6]</b>', [box('Answer', 10 / 3, {t: '10/3', tol: 0.005, near: [[20 / 3, '$dx = \\frac12\\,du$. The half is missing.']]})],
      '$x = \\frac{u - 1}{2}$, $dx = \\frac12\\,du$ and the limits are 1 and 9. $\\displaystyle\\frac14\\int_1^9 \\big(u^{\\frac12} - u^{-\\frac12}\\big)\\,du = \\frac14\\Big[\\tfrac23u^{\\frac32} - 2u^{\\frac12}\\Big]_1^9 = \\frac{10}{3}$'),
    ask('Use the substitution $u = x - 1$ to find the exact value of $\\displaystyle\\int_2^5 x\\sqrt{x - 1}\\,dx$. <b>[5]</b>', [box('Answer', 256 / 15, {t: '256/15', tol: 0.04, near: [[116 / 15, '$x = u + 1$, not $u - 1$.'], [14 / 3, 'The $x$ in front has to change too: $x = u + 1$.']]})],
      '$x = u + 1$ and the limits are 1 and 4. $\\displaystyle\\int_1^4 \\big(u^{\\frac32} + u^{\\frac12}\\big)\\,du = \\Big[\\tfrac25u^{\\frac52} + \\tfrac23u^{\\frac32}\\Big]_1^4 = \\frac{62}{5} + \\frac{14}{3}$'),
    ask('Use the substitution $u = 1 + x$ to find the exact value of $\\displaystyle\\int_0^3 x\\sqrt{1 + x}\\,dx$. <b>[5]</b>', [box('Answer', 116 / 15, {t: '116/15', tol: 0.04, near: [[256 / 15, '$x = u - 1$, not $u + 1$.'], [14 / 3, 'The $x$ in front has to change too: $x = u - 1$.']]})],
      '$x = u - 1$ and the limits are 1 and 4. $\\displaystyle\\int_1^4 \\big(u^{\\frac32} - u^{\\frac12}\\big)\\,du = \\Big[\\tfrac25u^{\\frac52} - \\tfrac23u^{\\frac32}\\Big]_1^4 = \\frac{62}{5} - \\frac{14}{3}$'))
},
{id: 'ma-subback', name: 'A substitution that gives a log', subj: 'maths', topic: 'Integration by substitution', spec: '1.8.4', tier: 1, start: 'K',
  why: 'With roots or a fraction in it, split the fraction in $u$ before you integrate.',
  K: work(
    ask('Use the substitution $u = 1 + \\sqrt x$ to write $\\displaystyle\\int_1^4 \\frac{1}{1 + \\sqrt x}\\,dx$ in the form $a - 2\\ln b$. <b>[6]</b>', [box('$a =$', 2, {tol: 0, near: [[6, '1 and 4 are values of $x$. In $u$ the limits are 2 and 3.']]}), box('$b =$', 1.5, {t: '3/2', near: [[4, '1 and 4 are values of $x$. In $u$ the limits are 2 and 3.'], [2 / 3, 'Upper limit over lower limit: $\\ln 3 - \\ln 2$.']]})],
      '$x = (u - 1)^2$, so $dx = 2(u - 1)\\,du$. $\\displaystyle\\int_2^3 \\Big(2 - \\frac2u\\Big)\\,du = \\Big[2u - 2\\ln u\\Big]_2^3 = 2 - 2\\ln\\tfrac32$'),
    ask('Use the substitution $u = \\sqrt x$ to write $\\displaystyle\\int_4^{25} \\frac{1}{x + \\sqrt x}\\,dx$ in the form $a\\ln b$, where $a$ and $b$ are both prime. <b>[6]</b>', [box('$a =$', 2, {tol: 0, near: [[1, '$dx = 2u\\,du$, so there is a 2.']]}), box('$b =$', 2, {tol: 0, near: [[26 / 5, '4 and 25 are values of $x$. In $u$ the limits are 2 and 5.'], [5.2, '4 and 25 are values of $x$. In $u$ the limits are 2 and 5.'], [0.5, 'Upper limit over lower limit: $6 \\div 3$.']]})],
      '$x = u^2$, so $dx = 2u\\,du$. $\\displaystyle\\int_2^5 \\frac{2u}{u^2 + u}\\,du = \\int_2^5 \\frac{2}{u + 1}\\,du = 2\\ln 6 - 2\\ln 3$'),
    ask('Use the substitution $u = x + 1$ to write $\\displaystyle\\int_0^3 \\frac{x}{x + 1}\\,dx$ in the form $a - \\ln b$. <b>[4]</b>', [box('$a =$', 3, {tol: 0}), box('$b =$', 4, {tol: 0, near: [[3, '0 and 3 are values of $x$. In $u$ the limits are 1 and 4.']]})],
      '$\\displaystyle\\int_1^4 \\frac{u - 1}{u}\\,du = \\Big[u - \\ln u\\Big]_1^4 = (4 - \\ln 4) - 1$'))
},
{id: 'ma-big-substitution', name: 'A trig substitution in full', subj: 'maths', topic: 'Integration by substitution', spec: '1.8.4', tier: 1, start: 'K',
  why: 'Substitution took 4 of the 5 marks you lost in December. The square needs the double angle before you can integrate it.',
  K: work(
    ask('Use the substitution $x = 2\\sin u$ to show that $\\displaystyle\\int_0^1 \\sqrt{4 - x^2}\\,dx = a\\pi + b\\sqrt3$. <b>[7]</b>', [box('$a =$', 1 / 3, {t: '1/3', near: [[1 / 6, '$4\\cos^2 u = 2 + 2\\cos 2u$. The 2 integrates to $2u$.']]}), box('$b =$', 0.5, {t: '1/2', near: [[1, '$\\int 2\\cos 2u\\,du = \\sin 2u$. You divide by the 2 in $2u$.']]})],
      'The limits are 0 and $\\frac\\pi6$. $\\displaystyle\\int_0^{\\pi/6} 4\\cos^2 u\\,du = \\Big[2u + \\sin 2u\\Big]_0^{\\pi/6} = \\frac\\pi3 + \\frac{\\sqrt3}{2}$'),
    ask('Use the substitution $x = 3\\sin u$ to show that $\\displaystyle\\int_0^{\\frac32} \\frac{x^2}{\\sqrt{9 - x^2}}\\,dx = a\\pi + b\\sqrt3$. <b>[7]</b>', [box('$a =$', 0.75, {t: '3/4', near: [[1.5, '$\\sin^2 u = \\frac12(1 - \\cos 2u)$. The half is missing.']]}), box('$b =$', -9 / 8, {t: '−9/8', near: [[9 / 8, 'Check the sign: $\\sin^2 u = \\frac12(1 - \\cos 2u)$.'], [-9 / 4, '$\\sin^2 u = \\frac12(1 - \\cos 2u)$. The half is missing.']]})],
      'The limits are 0 and $\\frac\\pi6$. $\\displaystyle\\int_0^{\\pi/6} 9\\sin^2 u\\,du = \\frac92\\Big[u - \\tfrac12\\sin 2u\\Big]_0^{\\pi/6} = \\frac{3\\pi}{4} - \\frac{9\\sqrt3}{8}$'),
    ask('Use the substitution $x = 4\\sin u$ to show that $\\displaystyle\\int_0^2 \\sqrt{16 - x^2}\\,dx = a\\pi + b\\sqrt3$. <b>[7]</b>', [box('$a =$', 4 / 3, {t: '4/3', tol: 0.005, near: [[8 / 3, '$\\cos^2 u = \\frac12(1 + \\cos 2u)$. The half is missing.']]}), box('$b =$', 2, {tol: 0, near: [[4, 'Either the half from the double angle is missing, or the 2 from $2u$.']]})],
      'The limits are 0 and $\\frac\\pi6$. $\\displaystyle\\int_0^{\\pi/6} 16\\cos^2 u\\,du = 8\\Big[u + \\tfrac12\\sin 2u\\Big]_0^{\\pi/6} = \\frac{4\\pi}{3} + 2\\sqrt3$'))
},

/* ---------- 1.8.7 Integration by parts ---------- */
{id: 'ma-lnparts', name: 'Parts with ln x', subj: 'maths', topic: 'Integration by parts', spec: '1.8.7', tier: 1, start: 'K', replaces: ['∫ ln x dx'],
  why: '$\\ln x$ is always $u$, even when there is nothing else there. Then $\\frac{dv}{dx} = 1$.',
  K: work(
    ask('Write $\\displaystyle\\int_1^2 \\ln x\\,dx$ in the form $a\\ln 2 + b$. <b>[4]</b>', [box('$a =$', 2, {tol: 0}), box('$b =$', -1, {tol: 0, near: [[-2, 'The lower limit gives $-1$, and taking it away adds 1.'], [1, 'It is $x\\ln x - x$, with a minus.']]})],
      '$\\Big[x\\ln x - x\\Big]_1^2 = (2\\ln 2 - 2) - (0 - 1)$'),
    ask('Write $\\displaystyle\\int_1^3 \\ln x\\,dx$ in the form $a\\ln 3 + b$. <b>[4]</b>', [box('$a =$', 3, {tol: 0}), box('$b =$', -2, {tol: 0, near: [[-3, 'The lower limit gives $-1$, and taking it away adds 1.'], [2, 'It is $x\\ln x - x$, with a minus.'], [-4, 'Two minus signs make a plus: $-3 - (-1)$.']]})],
      '$\\Big[x\\ln x - x\\Big]_1^3 = (3\\ln 3 - 3) - (0 - 1)$'),
    ask('Write $\\displaystyle\\int_1^2 x^3\\ln x\\,dx$ in the form $a\\ln 2 + b$. <b>[5]</b>', [box('$a =$', 4, {tol: 0}), box('$b =$', -15 / 16, {t: '−15/16', near: [[-1, 'The lower limit gives $-\\frac{1}{16}$, not 0.'], [-17 / 16, 'Two minus signs make a plus.'], [15 / 16, 'Parts takes the second integral away.']]})],
      '$\\Big[\\frac{x^4}{4}\\ln x - \\frac{x^4}{16}\\Big]_1^2 = (4\\ln 2 - 1) - \\left(0 - \\frac{1}{16}\\right)$'))
},
{id: 'ma-whichu', name: 'Parts, once or twice', subj: 'maths', topic: 'Integration by parts', spec: '1.8.7', tier: 1, start: 'K', replaces: ['∫ x^n e^(kx) dx by parts: u =', '∫ x^n ln x dx by parts: u ='],
  why: 'Take the power of $x$ as $u$ and it drops by one each time, so $x^2$ needs parts twice.',
  K: work(
    ask('Write $\\displaystyle\\int_0^1 xe^{2x}\\,dx$ in the form $ae^2 + b$. <b>[5]</b>', [box('$a =$', 0.25, {t: '1/4', near: [[0.5, 'Take away the second integral as well.'], [0.75, 'Parts takes the second integral away.']]}), box('$b =$', 0.25, {t: '1/4', near: [[-0.25, 'Two minus signs make a plus: the lower limit is $-\\frac14$.'], [0, '$e^0 = 1$, so the lower limit is not 0.']]})],
      '$\\Big[\\frac12xe^{2x} - \\frac14e^{2x}\\Big]_0^1 = \\left(\\frac12e^2 - \\frac14e^2\\right) + \\frac14$'),
    ask('Write $\\displaystyle\\int_0^1 x^2e^x\\,dx$ in the form $ae + b$. <b>[6]</b>', [box('$a =$', 1, {tol: 0}), box('$b =$', -2, {tol: 0, near: [[2, 'Take the lower limit away: it is $2e^0$.'], [0, '$e^0 = 1$, so the lower limit is not 0.']]})],
      'Parts twice: $\\Big[x^2e^x - 2xe^x + 2e^x\\Big]_0^1 = (e - 2e + 2e) - 2$'),
    ask('Write $\\displaystyle\\int_0^\\pi x^2\\sin x\\,dx$ in the form $a\\pi^2 + b$. <b>[6]</b>', [box('$a =$', 1, {tol: 0, near: [[-1, '$-\\pi^2\\cos\\pi$ is positive, because $\\cos\\pi = -1$.']]}), box('$b =$', -4, {tol: 0, near: [[0, '$2\\cos x$ gives $-2$ at the top and 2 at the bottom.'], [-2, 'The lower limit gives 2, because $\\cos 0 = 1$.']]})],
      'Parts twice: $\\Big[-x^2\\cos x + 2x\\sin x + 2\\cos x\\Big]_0^\\pi = (\\pi^2 - 2) - 2$'))
},
{id: 'ma-big-parts', name: 'A definite integral by parts', subj: 'maths', topic: 'Integration by parts', spec: '1.8.7', tier: 1, start: 'K',
  why: 'The marks go on signs: brackets round the second integral, and round the lower limit.',
  K: work(
    ask('Show that $\\displaystyle\\int_1^e x^2\\ln x\\,dx = \\frac{ae^3 + b}{9}$. <b>[5]</b>', [box('$a =$', 2, {tol: 0, near: [[4, 'Parts takes the second integral away.']]}), box('$b =$', 1, {tol: 0, near: [[-1, '$-\\left(\\frac{e^3}{9} - \\frac19\\right)$ is $-\\frac{e^3}{9} + \\frac19$. The bracket was left out.']]})],
      '$\\Big[\\frac{x^3}{3}\\ln x\\Big]_1^e - \\displaystyle\\int_1^e \\frac{x^2}{3}\\,dx = \\frac{e^3}{3} - \\frac{e^3}{9} + \\frac19$'),
    ask('Show that $\\displaystyle\\int_0^{\\frac\\pi4} x\\cos 2x\\,dx = \\frac\\pi a + b$. <b>[5]</b>', [box('$a =$', 8, {tol: 0, near: [[4, '$v = \\frac12\\sin 2x$, so there is another half.']]}), box('$b =$', -0.25, {t: '−1/4', near: [[0.25, '$\\int \\frac12\\sin 2x\\,dx = -\\frac14\\cos 2x$, and there is already a minus in front.']]})],
      '$\\Big[\\frac12x\\sin 2x + \\frac14\\cos 2x\\Big]_0^{\\pi/4} = \\frac\\pi8 - \\frac14$'),
    ask('Show that $\\displaystyle\\int_0^2 xe^{-x}\\,dx = a + be^{-2}$. <b>[5]</b>', [box('$a =$', 1, {tol: 0, near: [[-1, 'Two minus signs make a plus: the lower limit is $-1$.'], [0, '$e^0 = 1$, so the lower limit is not 0.']]}), box('$b =$', -3, {tol: 0, near: [[-1, 'Both terms are negative: $-2e^{-2} - e^{-2}$.'], [3, '$\\int e^{-x}\\,dx = -e^{-x}$. Check the signs.']]})],
      '$\\Big[-xe^{-x} - e^{-x}\\Big]_0^2 = (-2e^{-2} - e^{-2}) + 1$'))
}
);
}

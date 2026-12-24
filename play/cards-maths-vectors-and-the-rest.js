{
// Staircase and cobweb pictures: the path is worked out from the rule, so it is always drawn right.
(() => {
const web = (g, x0, n) => {
  const X = v => 26 + v * 34, Y = v => 262 - v * 30, c = v => Math.max(0, Math.min(8, v)); let d = '', p = `M${X(x0)} ${Y(0)}`, x = x0;
  for (let v = 0.02; v <= 8; v += 0.04) { const y = g(v); if (y >= 0 && y <= 8) d += `${d ? 'L' : 'M'}${X(v).toFixed(1)} ${Y(y).toFixed(1)}`; }
  for (let i = 0; i < n; i++) { const y = c(g(x)); p += `V${Y(y).toFixed(1)}H${X(y).toFixed(1)}`; x = y; }
  return `<svg viewBox="0 0 310 285" role="img" aria-label="Iteration diagram" style="display:block;width:100%;max-width:330px;margin:0 0 12px"><g fill="none" stroke="currentColor"><path d="M26 14V262H304" stroke-width="1.2"/><path d="M26 262L298 22" stroke-width="1.4" opacity=".55"/><path d="${d}" stroke-width="2"/><path d="${p}" stroke="#8a1f22" stroke-width="1.8"/></g><g fill="currentColor" font-size="13" font-family="serif" font-style="italic"><text x="${X(x0) - 5}" y="278">x₁</text><text x="292" y="278">x</text><text x="10" y="22">y</text><text x="236" y="34">y = x</text></g></svg>`;
};
CARDS.push(
{id: 'ma-web', name: 'Reading an iteration diagram', subj: 'maths', topic: 'Iteration', spec: '1.9.1', tier: 2, start: 'Q',
  why: 'You draw it from the start value: up or down to the curve, then across to the line. The shape and whether it settles are the marks.',
  Q: {cases: [
      {g: web(x => 2 * Math.sqrt(x), 0.5, 6), o: ['Staircase, converging to the root', 'Cobweb, converging to the root', 'Staircase, moving away from the root', 'Cobweb, moving away from the root'], y: 'The curve goes up through the line, so the steps stay on one side. It is flatter than the line, so they close in.'},
      {g: web(x => 6 / (1 + 0.25 * x), 0.7, 6), o: ['Cobweb, converging to the root', 'Staircase, converging to the root', 'Cobweb, moving away from the root', 'Staircase, moving away from the root'], y: 'The curve goes down through the line, so the values jump from side to side. It is not too steep, so they close in.'},
      {g: web(x => x * x / 4, 4.4, 3), o: ['Staircase, moving away from the root', 'Staircase, converging to the root', 'Cobweb, moving away from the root', 'Cobweb, converging to the root'], y: 'The curve is steeper than the line where they cross, so each step takes it further from the root.'},
      {g: web(x => 20 / (x * x), 2.95, 3), o: ['Cobweb, moving away from the root', 'Cobweb, converging to the root', 'Staircase, moving away from the root', 'Staircase, converging to the root'], y: 'The curve goes down through the line and is steep, so it jumps from side to side and gets wider.'}],
    parts: [{kind: 'pick', prompt: '{g}The diagram shows $x_{n+1} = g(x_n)$ starting at $x_1$. What is it?', options: '{o}', answer: 0, why: '{y}'}]},
  K: [{kind: 'order', prompt: 'Put the steps for drawing an iteration diagram in order.', steps: ['Mark $x_1$ on the $x$-axis', 'Go vertically to the curve $y = g(x)$', 'Go horizontally to the line $y = x$', 'Go vertically to the curve again', 'Mark $x_2$ and $x_3$ on the $x$-axis']}]}
);
})();
// ---------- Numerical methods ----------
CARDS.push(
{id: 'ma-signfail', name: 'When a sign change misleads you', subj: 'maths', topic: 'Locating roots', spec: '1.9.0', tier: 1, start: 'Q', replaces: ['A sign change does not prove a root when', 'No sign change but roots between the values when'],
  why: 'Explain why this method fails is a one mark comment. There are only two reasons, one each way round.',
  Q: {cases: [
      {q: 'A curve changes sign between $x = 1$ and $x = 2$, but it has no root there. How can that happen?', p: [{text: 'f is not continuous on the interval', ways: [[['not continuous', "isn't continuous", 'discontinu*', 'asymptote', 'break', 'jump*', 'undefined', 'gap']]]}], m: '$f$ is not continuous on the interval, because there is an asymptote.'},
      {q: 'A curve has the same sign at $x = 1$ and $x = 4$, but it does have roots between them. How can that happen?', p: [{text: 'There is an even number of roots in the interval', ways: [[['even number', 'two roots', '2 roots', 'crosses twice', 'cross twice', 'crosses the axis twice', 'more than one root', 'double root', 'repeated root', 'touches', 'twice']]]}], m: 'There is an even number of roots in the interval, so the sign changes and then changes back.'}],
    parts: [{kind: 'type', prompt: '{q}', points: '{p}', model: '{m}'}]},
  K: {cases: [
      {q: '$f(x) = (x - 2)^2$, with $f(1) = 1$ and $f(3) = 1$. There is a root at 2.', o: ['The curve touches the axis but does not cross it', '$f$ is not continuous at $x = 2$', 'There are two different roots in the interval', 'The interval is not wide enough to find it'], y: 'A repeated root does not change the sign.'},
      {q: '$f(x) = \\dfrac{x}{x - 3}$, with $f(2) = -2$ and $f(4) = 4$. There is no root between 2 and 4.', o: ['$f$ is not continuous at $x = 3$', 'The curve touches the axis but does not cross it', 'There are two different roots in the interval', '$f$ has no roots for any value of $x$'], y: 'There is an asymptote at $x = 3$. The only root is at 0.'},
      {q: '$f(x) = x^3 - 4x$, with $f(-1) = 3$ and $f(3) = 15$. There are roots in the interval.', o: ['There are two roots, so the sign changes back', '$f$ is not continuous in the interval', 'The curve touches the axis but does not cross it', 'There are three roots, so the signs cancel'], y: 'The roots 0 and 2 are both in the interval.'}],
    parts: [{kind: 'pick', prompt: '{q} Why does the sign change test not show this?', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-bounds', name: 'Showing a root to a number of decimal places', subj: 'maths', topic: 'Locating roots', spec: '1.9.0', tier: 1, start: 'Q',
  why: 'Iterating again is not a proof. The 2021 report called this loss very common. Use the bounds of the rounded value.',
  Q: {cases: [
      {q: '1.32 to 2 decimal places', a: 1.315, b: 1.325, n: [{v: 1.31, note: 'That is the next value down. You want everything that rounds to 1.32.'}]},
      {q: '0.7 to 1 decimal place', a: 0.65, b: 0.75, n: [{v: 0.6, note: 'That is the next value down. You want everything that rounds to 0.7.'}]},
      {q: '2.146 to 3 decimal places', a: 2.1455, b: 2.1465, n: [{v: 2.145, note: 'That is the next value down. You want everything that rounds to 2.146.'}]}],
    parts: [{kind: 'num', prompt: 'You have to show that a root is {q}. Which two values of $x$ do you test?', label: 'Lower', answer: '{a}', tol: 0, near: '{n}'}, {kind: 'num', label: 'Upper', answer: '{b}', tol: 0}]},
  K: {cases: [
      {q: 'The iteration $x_{n+1} = \\cos x_n$ gives 0.739. You have to show the root of $x = \\cos x$ is 0.739 to 3 decimal places.', o: ['Test $x - \\cos x$ at 0.7385 and 0.7395', 'Test $\\cos x$ at 0.7385 and 0.7395', 'Iterate until 0.739 comes up twice', 'Test $x - \\cos x$ at 0.738 and 0.740'], y: 'The function has to equal 0 at the root, so rearrange first. $\\cos x$ on its own never changes sign there.'},
      {q: 'The iteration $x_{n+1} = \\sqrt[3]{5x_n - 1}$ gives 2.13. You have to show the root of $x^3 - 5x + 1 = 0$ is 2.13 to 2 decimal places.', o: ['Test $x^3 - 5x + 1$ at 2.125 and 2.135', 'Test $\\sqrt[3]{5x - 1}$ at 2.125 and 2.135', 'Test $x^3 - 5x + 1$ at 2.12 and 2.14', 'Iterate until 2.13 comes up twice'], y: 'Use the function that equals 0, at the two bounds.'}],
    parts: [{kind: 'pick', prompt: '{q} What do you do?', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-nrfail', name: 'When Newton-Raphson fails', subj: 'maths', topic: 'Newton-Raphson', spec: '1.9.2', tier: 1, start: 'Q', replaces: ['Newton-Raphson fails when'],
  why: 'The formula is in the booklet. The reason it fails is not, and it is asked in words.',
  Q: [{kind: 'type', prompt: 'The starting value is at the stationary point $P$. Explain why the Newton-Raphson method fails.', plot: {x: [-1, 5], y: [-3, 5], curves: ['(x-2)^2-2'], points: [[2, -2, 'P', 6, 20]]}, points: [{text: 'The gradient there is 0', ways: [[['gradient', 'derivative', 'slope', "f'", 'dy dx', 'dydx', 'differential'], ['0', 'zero']], [['tangent'], ['horizontal', 'parallel', 'flat']], [['divid*'], ['0', 'zero']]]}, {text: 'So the tangent never meets the x-axis', ways: [[['tangent', 'it', 'line'], ['never', 'not', "doesn't", "won't", "can't", 'cannot'], ['meet*', 'cross*', 'cut*', 'hit*', 'reach*', 'touch*', 'intersect*']], [['parallel'], ['axis', 'x-axis', 'xaxis']], [['divid*', 'division'], ['0', 'zero']]]}], model: 'The gradient there is 0, so the tangent is horizontal and never meets the $x$-axis.'}],
  K: {cases: [
      {q: 'f(x) = x^2 - 6x + 4', a: 3, n: [{v: 0, note: 'Set $f\'(x) = 0$, not $x = 0$.'}], m: '$f\'(x) = 2x - 6 = 0$'},
      {q: 'f(x) = \\ln x - \\frac x4 + 1,\\ x > 0', a: 4, n: [{v: 0.25, note: 'Upside down: $\\frac1x = \\frac14$.'}], m: '$f\'(x) = \\frac1x - \\frac14 = 0$'},
      {q: 'f(x) = xe^{-x} - 0.2', a: 1, n: [{v: 0, note: 'Set $f\'(x) = 0$, not $x = 0$.'}], m: '$f\'(x) = e^{-x}(1 - x) = 0$'}],
    parts: [{kind: 'num', prompt: '${q}$. Which starting value $x_1$ cannot be used in the Newton-Raphson method?', label: '$x_1 =$', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]}
},
{id: 'ma-trapbracket', name: 'What goes in the trapezium rule bracket', subj: 'maths', topic: 'The trapezium rule', spec: '1.9.3', tier: 1, start: 'Q',
  why: 'On 16 December you put $x$ values in the bracket. Only $y$ values go in: the first and last once, the rest doubled.',
  Q: {cases: [
      {T: '\\begin{array}{c|cccc} x & 1 & 1.5 & 2 & 2.5 \\\\ \\hline y & 2 & 3 & 5 & 8 \\end{array}', o: ['$2 + 8 + 2(3 + 5)$', '$1 + 2.5 + 2(1.5 + 2)$', '$2(2 + 3 + 5 + 8)$', '$2 + 8 + 3 + 5$'], a: 6.5, n: [{v: 13, note: 'There is a $\\frac12$ in front as well.'}, {v: 4.5, note: 'The middle values count twice.'}, {v: 2.625, note: 'You used the $x$ values.'}], m: '$\\frac12 \\times 0.5 \\times 26$'},
      {T: '\\begin{array}{c|cccc} x & 0 & 1 & 2 & 3 \\\\ \\hline y & 0 & 1.4 & 2.2 & 2.6 \\end{array}', o: ['$0 + 2.6 + 2(1.4 + 2.2)$', '$0 + 3 + 2(1 + 2)$', '$2(0 + 1.4 + 2.2 + 2.6)$', '$1.4 + 2.6 + 2(2.2)$'], a: 4.9, n: [{v: 9.8, note: 'There is a $\\frac12$ in front as well.'}, {v: 4.5, note: 'You used the $x$ values.'}], m: '$\\frac12 \\times 1 \\times 9.8$'},
      {T: '\\begin{array}{c|ccccc} x & 2 & 2.2 & 2.4 & 2.6 & 2.8 \\\\ \\hline y & 6 & 4 & 3 & 2.5 & 2.2 \\end{array}', o: ['$6 + 2.2 + 2(4 + 3 + 2.5)$', '$2 + 2.8 + 2(2.2 + 2.4 + 2.6)$', '$2(6 + 4 + 3 + 2.5 + 2.2)$', '$6 + 2.2 + 4 + 3 + 2.5$'], a: 2.72, n: [{v: 5.44, note: 'There is a $\\frac12$ in front as well.'}, {v: 1.92, note: 'You used the $x$ values.'}], m: '$\\frac12 \\times 0.2 \\times 27.2$'}],
    parts: [{kind: 'pick', prompt: '${T}$<br><br>What goes in the bracket of the trapezium rule?', options: '{o}', answer: 0, why: 'First and last $y$ values once, the ones in the middle twice.'}, {kind: 'num', after: true, prompt: 'What is the estimate?', label: '', answer: '{a}', tol: 0.001, near: '{n}', model: '{m}'}]},
  K: {cases: [
      {q: '\\int_1^3 f(x)\\,dx$ is 6.5', w: '\\int_1^3 \\left(f(x) + 3\\right)dx', a: 12.5, n: [{v: 9.5, note: 'The 3 is spread over a width of 2, so it adds 6.'}], m: 'It adds a rectangle of width 2 and height 3: $6.5 + 6$.'},
      {q: '\\int_0^3 f(x)\\,dx$ is 4.9', w: '\\int_0^3 \\left(5 - f(x)\\right)dx', a: 10.1, n: [{v: 0.1, note: 'The 5 is spread over a width of 3, so it gives 15.'}], m: 'A rectangle of width 3 and height 5, take away the estimate: $15 - 4.9$.'},
      {q: '\\int_2^4 f(x)\\,dx$ is 2.7', w: '\\int_2^4 2f(x)\\,dx', a: 5.4, n: [{v: 4.7, note: 'Every $y$ value doubles, so the estimate doubles.'}], m: '$2 \\times 2.7$'}],
    parts: [{kind: 'num', prompt: 'An estimate for $\\displaystyle {q}. Use it to estimate $\\displaystyle {w}$.', label: '', answer: '{a}', tol: 0.001, near: '{n}', model: '{m}'}]}
}
);
// ---------- Vectors, and the last line of an answer ----------
CARDS.push(
{id: 'ma-unit', name: 'A vector of a given length', subj: 'maths', topic: 'Vector magnitude and direction', spec: '1.10.1', tier: 1, start: 'Q', replaces: ['Unit vector in the direction of a'],
  why: 'Divide by the length you have, then multiply by the length you want.',
  Q: {cases: [
      {l: 15, q: '3\\mathbf{i} + 4\\mathbf{j}', a: 9, b: 12, n: [{v: 45, note: 'Divide by the length of the vector first.'}, {v: 5, note: 'Divide by the length, 5, then multiply by 15.'}]},
      {l: 26, q: '-5\\mathbf{i} + 12\\mathbf{j}', a: -10, b: 24, n: [{v: -130, note: 'Divide by the length of the vector first.'}]},
      {l: 5, q: '8\\mathbf{i} - 6\\mathbf{j}', a: 4, b: -3, n: [{v: 40, note: 'Divide by the length of the vector first.'}]}],
    parts: [{kind: 'num', prompt: 'Find the vector of length {l} in the direction of ${q}$.', label: '$\\mathbf{i}$ part', answer: '{a}', tol: 0, near: '{n}'}, {kind: 'num', label: '$\\mathbf{j}$ part', answer: '{b}', tol: 0}]},
  K: {cases: [
      {q: 'Find a unit vector in the direction of $2\\mathbf{i} - \\mathbf{j} + 2\\mathbf{k}$.', o: ['$\\frac13(2\\mathbf{i} - \\mathbf{j} + 2\\mathbf{k})$', '$\\frac19(2\\mathbf{i} - \\mathbf{j} + 2\\mathbf{k})$', '$\\frac15(2\\mathbf{i} - \\mathbf{j} + 2\\mathbf{k})$', '$3(2\\mathbf{i} - \\mathbf{j} + 2\\mathbf{k})$'], y: 'The length is $\\sqrt{4 + 1 + 4} = 3$.'},
      {q: 'Find a unit vector in the direction of $\\mathbf{i} + \\mathbf{j}$.', o: ['$\\frac{1}{\\sqrt2}(\\mathbf{i} + \\mathbf{j})$', '$\\frac12(\\mathbf{i} + \\mathbf{j})$', '$\\mathbf{i} + \\mathbf{j}$', '$\\sqrt2(\\mathbf{i} + \\mathbf{j})$'], y: 'The length is $\\sqrt2$, so it is not a unit vector already.'},
      {q: 'A boat travels at 20 km/h in the direction of $4\\mathbf{i} - 3\\mathbf{j}$. What is its velocity?', o: ['$16\\mathbf{i} - 12\\mathbf{j}$', '$80\\mathbf{i} - 60\\mathbf{j}$', '$20\\mathbf{i} - 20\\mathbf{j}$', '$24\\mathbf{i} - 23\\mathbf{j}$'], y: 'The length is 5, and $20 \\div 5 = 4$.'}],
    parts: [{kind: 'pick', prompt: '{q}', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-parallel', name: 'Showing vectors are parallel', subj: 'maths', topic: 'Vector operations', spec: '1.10.2', tier: 1, start: 'Q', replaces: ['a is parallel to b'],
  why: 'One is a number times the other. Then say what that proves about the shape, which was missing in 2019, 2022 and 2023.',
  Q: {cases: [
      {q: '$2\\mathbf{i} + p\\mathbf{j}$ is parallel to $6\\mathbf{i} - 9\\mathbf{j}$', a: -3, n: [{v: 3, note: 'Check the sign.'}, {v: -27, note: 'The first vector is a third of the second.'}], m: '$2 = \\frac13 \\times 6$, so $p = \\frac13 \\times -9$.'},
      {q: '$4\\mathbf{i} + p\\mathbf{j}$ is parallel to $-2\\mathbf{i} + 5\\mathbf{j}$', a: -10, n: [{v: 10, note: 'You multiply by $-2$, so both signs change.'}], m: '$4 = -2 \\times -2$, so $p = -2 \\times 5$.'},
      {q: '$\\mathbf{i} + p\\mathbf{j} - 4\\mathbf{k}$ is parallel to $3\\mathbf{i} + 6\\mathbf{j} - 12\\mathbf{k}$', a: 2, n: [{v: 18, note: 'The first vector is a third of the second.'}], m: '$1 = \\frac13 \\times 3$, so $p = \\frac13 \\times 6$.'}],
    parts: [{kind: 'num', prompt: '{q}. Find $p$.', label: '$p =$', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]},
  K: {cases: [
      {q: 'In quadrilateral $OABC$, you find $\\overrightarrow{CB} = 2\\,\\overrightarrow{OA}$.', o: ['Trapezium: $CB$ and $OA$ are parallel but not equal in length', 'Parallelogram: $CB$ and $OA$ are parallel to each other', 'Rhombus: $CB$ and $OA$ are multiples of each other', 'Kite: $CB$ is twice as long as the side $OA$'], y: 'Parallel because one is a multiple of the other, and different lengths because the number is not 1.'},
      {q: 'In quadrilateral $ABCD$, you find $\\overrightarrow{AB} = \\overrightarrow{DC}$, and $|\\overrightarrow{AB}| \\ne |\\overrightarrow{BC}|$.', o: ['Parallelogram: $AB$ and $DC$ are parallel and equal in length', 'Trapezium: $AB$ and $DC$ are the only parallel sides', 'Rhombus: $AB$ and $DC$ are parallel and equal in length', 'Rectangle: $AB$ and $DC$ are parallel and equal in length'], y: 'Equal vectors give one pair of sides that are parallel and equal, which is enough. The sides are not all equal, so it is not a rhombus.'},
      {q: 'In quadrilateral $ABCD$, you find $\\overrightarrow{AB} = \\overrightarrow{DC}$ and $|\\overrightarrow{AB}| = |\\overrightarrow{BC}|$.', o: ['Rhombus: a parallelogram with all sides equal', 'Trapezium: exactly one pair of parallel sides', 'Square: all of its sides are equal in length', 'Kite: two pairs of sides next to each other are equal'], y: 'You know nothing about the angles, so you cannot say square.'}],
    parts: [{kind: 'pick', prompt: '{q} What do you conclude, and why?', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-collinear', name: 'Showing three points lie on a line', subj: 'maths', topic: 'Vector operations', spec: '1.10.2', tier: 1, start: 'Q', replaces: ['A, B and C are collinear'],
  why: 'Two statements, two marks. Parallel on its own could be two separate lines.',
  Q: {cases: [
      {P: 'A', M: 'B', R: 'C', s: '\\overrightarrow{BC} = 3\\,\\overrightarrow{AB}'},
      {P: 'P', M: 'Q', R: 'R', s: '\\overrightarrow{QR} = \\frac12\\,\\overrightarrow{PQ}'}],
    parts: [{kind: 'type', prompt: 'You have found that ${s}$. Complete the argument that {P}, {M} and {R} lie on a straight line.', points: [{text: 'The two vectors are parallel', ways: [[['parallel', 'same direction', 'multiple']]]}, {text: 'They share the point {M}', ways: [[['share*', 'common', 'both', 'same point', 'through', 'joined', 'pass*', 'meet']]]}], model: '{P}{M} and {M}{R} are parallel, and they share the point {M}, so {P}, {M} and {R} lie on a straight line.'}]},
  K: {cases: [
      {q: '$A(1, 2)$, $B(3, 5)$ and $C(7, k)$', a: 11, n: [{v: 9, note: 'From $A$ to $B$ is 2 across and 3 up. From $B$ to $C$ is 4 across.'}], m: '$\\overrightarrow{AB} = (2, 3)$ and $\\overrightarrow{BC} = (4, k - 5)$, so $k - 5 = 6$.'},
      {q: '$A(0, 1)$, $B(2, -3)$ and $C(5, k)$', a: -9, n: [{v: 3, note: 'It is still going down: $-3 - 6$.'}, {v: -6, note: 'That is how far it drops from $B$. Take it from $-3$.'}], m: '$\\overrightarrow{AB} = (2, -4)$ and $\\overrightarrow{BC} = (3, k + 3)$, so $k + 3 = -6$.'},
      {q: '$A(1, 0, 2)$, $B(2, 3, 1)$ and $C(4, k, -1)$', a: 9, n: [{v: 6, note: 'That is how far it goes from $B$. Add the 3.'}], m: '$\\overrightarrow{AB} = (1, 3, -1)$ and $\\overrightarrow{BC} = (2, k - 3, -2)$, so $k - 3 = 6$.'}],
    parts: [{kind: 'num', prompt: '{q} lie on a straight line. Find $k$.', label: '$k =$', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]}
},
{id: 'ma-ab', name: 'Which way round AB goes', subj: 'maths', topic: 'Position vectors', spec: '1.10.3', tier: 1, start: 'Q', replaces: ['vec(AB) from the position vectors a and b', 'Distance between A and B'],
  why: 'End take away start. Adding instead of subtracting was in the 2023 and 2025 reports.',
  Q: {cases: [
      {q: '$A(2, 5)$ and $B(7, 1)$', w: 'AB', a: 5, b: -4, n: [{v: -5, note: 'That is $\\overrightarrow{BA}$. It is end take away start.'}, {v: 9, note: 'You added them. It is end take away start.'}]},
      {q: '$P(-1, 3)$ and $Q(4, -2)$', w: 'PQ', a: 5, b: -5, n: [{v: -5, note: 'That is $\\overrightarrow{QP}$. It is end take away start.'}, {v: 3, note: 'Take care: $4 - (-1)$.'}]},
      {q: '$A(6, 0)$ and $B(2, 9)$', w: 'BA', a: 4, b: -9, n: [{v: -4, note: 'That is $\\overrightarrow{AB}$. This one starts at $B$.'}, {v: 8, note: 'You added them. It is end take away start.'}]}],
    parts: [{kind: 'num', prompt: '{q}. Find $\\overrightarrow{{w}}$.', label: '$\\mathbf{i}$ part', answer: '{a}', tol: 0, near: '{n}'}, {kind: 'num', label: '$\\mathbf{j}$ part', answer: '{b}', tol: 0}]},
  K: {cases: [
      {q: '$ABCD$ is a parallelogram with $A(1, 2)$, $B(5, 3)$ and $C(7, 8)$. Find $D$.', a: 3, b: 7, n: [{v: 11, note: 'Go from $A$ by the same step as $B$ to $C$. The corners go round in order.'}], m: '$\\overrightarrow{AD} = \\overrightarrow{BC} = (2, 5)$, so $D = (1 + 2, 2 + 5)$.'},
      {q: '$\\overrightarrow{AB} = 3\\mathbf{i} - 7\\mathbf{j}$ and $B$ is $(2, 4)$. Find $A$.', a: -1, b: 11, n: [{v: 5, note: '$\\overrightarrow{AB}$ ends at $B$, so take it away from $B$.'}], m: '$A = B - \\overrightarrow{AB} = (2 - 3, 4 + 7)$.'},
      {q: '$\\overrightarrow{OA} = 2\\mathbf{i} + \\mathbf{j}$, $\\overrightarrow{AB} = \\mathbf{i} - 5\\mathbf{j}$ and $\\overrightarrow{CB} = 4\\mathbf{i} - 6\\mathbf{j}$. Find $C$.', a: -1, b: 2, n: [{v: 7, note: '$\\overrightarrow{CB}$ ends at $B$, so take it away.'}], m: '$B = (3, -4)$ and $C = B - \\overrightarrow{CB} = (3 - 4, -4 + 6)$.'}],
    parts: [{kind: 'num', prompt: '{q}', label: '$x =$', answer: '{a}', tol: 0, near: '{n}'}, {kind: 'num', label: '$y =$', answer: '{b}', tol: 0, model: '{m}'}]}
},
{id: 'ma-ratio', name: 'A point that splits a line in a ratio', subj: 'maths', topic: 'Vector problem solving', spec: '1.10.4', tier: 1, start: 'Q', replaces: ['Position vector of P on AB with AP : PB = m : n'],
  why: 'A ratio $2 : 3$ means two fifths of the way, not two thirds. You also have to start from $A$.',
  Q: {cases: [
      {r: '2 : 3', o: ['$\\mathbf{a} + \\frac25(\\mathbf{b} - \\mathbf{a})$', '$\\mathbf{a} + \\frac23(\\mathbf{b} - \\mathbf{a})$', '$\\frac25(\\mathbf{b} - \\mathbf{a})$', '$\\mathbf{a} + \\frac35(\\mathbf{b} - \\mathbf{a})$'], y: 'Five parts in total, and $P$ is 2 of them from $A$.'},
      {r: '1 : 4', o: ['$\\mathbf{a} + \\frac15(\\mathbf{b} - \\mathbf{a})$', '$\\mathbf{a} + \\frac14(\\mathbf{b} - \\mathbf{a})$', '$\\frac15(\\mathbf{b} - \\mathbf{a})$', '$\\mathbf{a} + \\frac45(\\mathbf{b} - \\mathbf{a})$'], y: 'Five parts in total, and $P$ is 1 of them from $A$.'},
      {r: '3 : 1', o: ['$\\mathbf{a} + \\frac34(\\mathbf{b} - \\mathbf{a})$', '$\\mathbf{a} + 3(\\mathbf{b} - \\mathbf{a})$', '$\\frac34(\\mathbf{b} - \\mathbf{a})$', '$\\mathbf{a} + \\frac14(\\mathbf{b} - \\mathbf{a})$'], y: 'Four parts in total, and $P$ is 3 of them from $A$.'}],
    parts: [{kind: 'pick', prompt: '$P$ is on $AB$ with $AP : PB = {r}$. $A$ and $B$ have position vectors $\\mathbf{a}$ and $\\mathbf{b}$. What is $\\overrightarrow{OP}$?', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {q: '$A(1, 4)$ and $B(11, -1)$. $P$ is on $AB$ with $AP : PB = 2 : 3$. Find $P$.', a: 5, b: 2, n: [{v: 4, note: 'You have $\\frac25$ of $\\overrightarrow{AB}$. Add it to $A$.'}, {v: 7, note: '$P$ is nearer to $A$.'}], m: '$(1, 4) + \\frac25(10, -5)$'},
      {q: '$A(2, 1)$ and $B(5, 3)$. $B$ is between $A$ and $P$ with $AB : BP = 1 : 2$. Find $P$.', a: 11, b: 7, n: [{v: 8, note: '$BP$ is twice $AB$, so go two more steps past $B$.'}, {v: 3, note: '$P$ is past $B$, not between them.'}], m: '$(5, 3) + 2(3, 2)$'},
      {q: '$A(0, 6)$ and $B(8, 2)$. $P$ is on the line through $A$ and $B$ with $AP = 3PB$, and is between them. Find $P$.', a: 6, b: 3, n: [{v: 2, note: '$P$ is nearer to $B$.'}], m: '$(0, 6) + \\frac34(8, -4)$'}],
    parts: [{kind: 'num', prompt: '{q}', label: '$x =$', answer: '{a}', tol: 0, near: '{n}'}, {kind: 'num', label: '$y =$', answer: '{b}', tol: 0, model: '{m}'}]}
},
{id: 'ma-lastline', name: 'The last line of a show that', subj: 'maths', topic: 'Finishing an answer', spec: '1.2.2', tier: 1, start: 'Q',
  why: 'The most common lost mark in every examiner report. Say the result in the question’s own words, with the reason.',
  Q: {cases: [
      {q: 'Show that $x = -4$ is the only real root of $f(x) = 0$. You have $f(x) = (x + 4)(x^2 + x + 2)$, and the quadratic has discriminant $-7$.', o: ['$-7 < 0$ so the quadratic has no real roots, so $x = -4$ is the only real root', '$-7 < 0$ so the discriminant is negative, as was required to be shown', 'So $(x + 4)$ is a factor of $f(x)$, which means that $x = -4$ is a root', 'So $f(x) = 0$ has the three roots $x = -4$ and two from the quadratic'], y: 'This was 2025 Paper 1. Many stopped at $-7$.'},
      {q: 'Show that $OABC$ is a rhombus. You have found that all four sides have length $\\sqrt{29}$.', o: ['All four sides are equal, so $OABC$ is a rhombus', 'The length of each side is $\\sqrt{29}$, as required', 'So $OA = \\sqrt{29}$ and $BC = \\sqrt{29}$ are parallel', 'All four sides are equal, so $OABC$ is a square'], y: 'Say what the lengths show, then name the shape.'},
      {q: 'Determine whether the line meets the circle. Your quadratic has discriminant $-12$.', o: ['$-12 < 0$ so there are no real solutions, so the line does not meet the circle', '$-12 < 0$ so the quadratic has two solutions and the line meets the circle twice', 'The discriminant is $-12$, so the answer to the question is no', 'There are no real solutions, so the quadratic cannot be factorised'], y: 'Reason, then the answer to the question that was asked.'}],
    parts: [{kind: 'pick', prompt: '{q} Which last line earns the mark?', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {q: 'Show that the triangle is isosceles. You have $AB = \\sqrt{20}$, $BC = \\sqrt{20}$ and $AC = 4$.', p: [{text: 'AB = BC', re: ['ab ?= ?bc', 'bc ?= ?ab', '(two|2) sides.*(equal|same)', 'ab and bc are (equal|the same)']}, {text: 'So the triangle is isosceles', re: ['(\\bso\\b|therefore|hence|thus|∴|which means|this means).*isosceles', 'isosceles.*(because|since)']}], m: '$AB = BC$, so the triangle is isosceles.'},
      {q: 'Show that the two curves do not intersect. Your quadratic has discriminant $-8$.', p: [{text: 'There are no real roots', ways: [[['no real', 'no solutions', 'no roots', 'not real']]]}, {text: 'So the curves do not intersect', re: ['(\\bso\\b|therefore|hence|thus|∴|which means|this means).*(no intersection|(not|n.t|never) (intersect|meet|cross|touch))']}], m: '$-8 < 0$ so there are no real roots, so the curves do not intersect.'},
      {q: 'Prove that $n^2 + n$ is even for every integer $n$. You have factorised it as $n(n + 1)$.', p: [{text: 'n and n + 1 are consecutive, so one of them is even', ways: [[['consecutive', 'one of them', 'one is even', 'one must be even', 'next to each other', 'either']]]}, {text: 'So the product is even for every integer n', re: ['(\\bso\\b|therefore|hence|thus|∴|which means|this means).*(n²|n\\^2|n\\(|n2|product|it is|always|all|every|expression).*even', '(\\bso\\b|therefore|hence|thus|∴|which means|this means).*even.*(all|every|any|always)']}], m: '$n$ and $n + 1$ are consecutive so one of them is even, so $n^2 + n$ is even for every integer $n$.'}],
    parts: [{kind: 'type', prompt: '{q} Write the last line.', points: '{p}', model: '{m}'}]}
}
);
// ---------- Mock, second: worth a look once the first set is solid ----------
CARDS.push(
{id: 'ma-fracpower', name: 'Writing it as a power first', subj: 'maths', topic: 'Indices', spec: '1.2.0', tier: 2, start: 'Q', replaces: ['a^(1/n)', 'a^(m/n)'],
  why: 'You cannot differentiate or integrate a root in a denominator until it is one power of $x$.',
  Q: {cases: [
      {q: '\\dfrac{1}{x\\sqrt x}', o: ['$x^{-\\frac32}$', '$x^{-\\frac12}$', '$x^{\\frac32}$', '$x^{-\\frac23}$'], y: '$x \\times x^{\\frac12} = x^{\\frac32}$, and it is on the bottom.'},
      {q: '\\dfrac{x^2}{\\sqrt x}', o: ['$x^{\\frac32}$', '$x^{\\frac52}$', '$x^4$', '$x^{-1}$'], y: 'Dividing takes the powers away: $2 - \\frac12$.'},
      {q: '\\dfrac{5}{2\\sqrt x}', o: ['$\\frac52x^{-\\frac12}$', '$10x^{-\\frac12}$', '$5(2x)^{-\\frac12}$', '$\\frac52x^{\\frac12}$'], y: 'The 2 stays on the bottom. Only the $\\sqrt x$ moves.'},
      {q: '\\sqrt[3]{x^2}', o: ['$x^{\\frac23}$', '$x^{\\frac32}$', '$x^{6}$', '$x^{-\\frac13}$'], y: 'The root goes on the bottom of the fraction.'}],
    parts: [{kind: 'pick', prompt: 'Write ${q}$ as a power of $x$.', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {q: '\\dfrac{3x - 2}{\\sqrt x}', o: ['$3x^{\\frac12} - 2x^{-\\frac12}$', '$3x^{\\frac32} - 2x^{\\frac12}$', '$3x - 2x^{-\\frac12}$', '$3x^{\\frac12} - 2x^{\\frac12}$'], y: 'Divide both terms by $x^{\\frac12}$.'},
      {q: '\\dfrac{(x + 1)^2}{x^3}', o: ['$x^{-1} + 2x^{-2} + x^{-3}$', '$x^{-1} + x^{-3}$', '$x^{-1} + 2x^{-2} + 1$', '$x^{5} + 2x^{4} + x^{3}$'], y: 'Expand the top, then divide each term by $x^3$.'},
      {q: '\\dfrac{4 + x}{2x^2}', o: ['$2x^{-2} + \\frac12x^{-1}$', '$2x^{-2} + 2x^{-1}$', '$8x^{-2} + 2x^{-1}$', '$2x^{-2} + \\frac12x$'], y: 'Divide each term by $2x^2$, so the second one gets $\\frac12$.'}],
    parts: [{kind: 'pick', prompt: 'Get ${q}$ ready to integrate.', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-factorhalf', name: 'The factor theorem with a fraction', subj: 'maths', topic: 'Polynomials', spec: '1.2.5', tier: 2, start: 'Q', replaces: ['Factor theorem: f(a) = 0', 'Factor theorem: f(-b/a) = 0'],
  why: 'In 2022 people used $f(2)$ when they needed $f(-2)$. Set the bracket to 0 and use whatever $x$ comes out.',
  Q: {cases: [
      {q: '(2x + 3)', a: -1.5, t: '−3/2', n: [{v: 1.5, note: 'Solve $2x + 3 = 0$. It is negative.'}, {v: -3, note: 'Solve $2x + 3 = 0$, so divide by 2 as well.'}]}, {q: '(3x - 2)', a: 0.66667, t: '2/3', n: [{v: -0.66667, note: 'Solve $3x - 2 = 0$. It is positive.'}, {v: 2, note: 'Solve $3x - 2 = 0$, so divide by 3 as well.'}, {v: 1.5, note: 'Upside down.'}]},
      {q: '(x + 5)', a: -5, t: '−5', n: [{v: 5, note: 'Solve $x + 5 = 0$. It is negative.'}]}, {q: '(4x - 1)', a: 0.25, t: '1/4', n: [{v: 1, note: 'Solve $4x - 1 = 0$, so divide by 4 as well.'}, {v: 4, note: 'Upside down.'}]}],
    parts: [{kind: 'num', prompt: '${q}$ is a factor of $f(x)$. So $f(k) = 0$. What is $k$?', label: '$k =$', answer: '{a}', answerText: '{t}', tol: 0.004, near: '{n}'}]},
  K: {cases: [
      {q: 'f\\left(-\\frac12\\right) = 0', o: ['$(2x + 1)$', '$(2x - 1)$', '$(x + 2)$', '$(x - 2)$'], y: '$2 \\times -\\frac12 + 1 = 0$.'},
      {q: 'f\\left(\\frac43\\right) = 0', o: ['$(3x - 4)$', '$(3x + 4)$', '$(4x - 3)$', '$(4x + 3)$'], y: '$3 \\times \\frac43 - 4 = 0$.'},
      {q: 'f\\left(-\\frac52\\right) = 0', o: ['$(2x + 5)$', '$(2x - 5)$', '$(5x + 2)$', '$(5x - 2)$'], y: '$2 \\times -\\frac52 + 5 = 0$.'}],
    parts: [{kind: 'pick', prompt: '$f(x)$ is a polynomial and ${q}$. Which of these must be a factor?', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-pfform', name: 'The form for partial fractions', subj: 'maths', topic: 'Partial fractions', spec: '1.2.9', tier: 2, start: 'Q', replaces: ['Form of (px + q)/((ax + b)(cx + d))', 'Form of (px^2 + qx + r)/((ax + b)(cx + d)^2)'],
  why: 'Start with the wrong form and nothing after it can score. A squared bracket needs two fractions.',
  Q: {cases: [
      {q: '\\dfrac{5x + 1}{(x + 1)(x - 2)^2}', o: ['$\\dfrac{A}{x + 1} + \\dfrac{B}{x - 2} + \\dfrac{C}{(x - 2)^2}$', '$\\dfrac{A}{x + 1} + \\dfrac{B}{(x - 2)^2}$', '$\\dfrac{A}{x + 1} + \\dfrac{B}{x - 2} + \\dfrac{C}{x - 2}$', '$\\dfrac{A}{x + 1} + \\dfrac{B}{x - 2}$']}, {q: '\\dfrac{7x}{(2x - 1)(x + 4)}', o: ['$\\dfrac{A}{2x - 1} + \\dfrac{B}{x + 4}$', '$A + \\dfrac{B}{2x - 1} + \\dfrac{C}{x + 4}$', '$\\dfrac{A}{2x - 1} + \\dfrac{B}{(x + 4)^2}$', '$\\dfrac{Ax}{2x - 1} + \\dfrac{Bx}{x + 4}$']},
      {q: '\\dfrac{4}{x^2(x - 3)}', o: ['$\\dfrac Ax + \\dfrac{B}{x^2} + \\dfrac{C}{x - 3}$', '$\\dfrac{A}{x^2} + \\dfrac{B}{x - 3}$', '$\\dfrac Ax + \\dfrac{B}{x - 3}$', '$\\dfrac Ax + \\dfrac Bx + \\dfrac{C}{x - 3}$']}],
    parts: [{kind: 'pick', prompt: 'Which form do you start with for ${q}$?', options: '{o}', answer: 0, why: 'One fraction for each bracket, and a repeated bracket gets both the single and the squared one. $x^2$ is a repeated bracket.'}]},
  K: {cases: [
      {q: '$\\dfrac{A}{x + 1} + \\dfrac{B}{x - 2} + \\dfrac{C}{(x - 2)^2}$ by $(x + 1)(x - 2)^2$', o: ['$A(x - 2)^2 + B(x + 1)(x - 2) + C(x + 1)$', '$A(x - 2)^2 + B(x + 1)(x - 2)^2 + C(x + 1)$', '$A(x - 2) + B(x + 1) + C(x + 1)(x - 2)$', '$A(x - 2)^2 + B(x + 1) + C(x + 1)(x - 2)$'], y: 'For $B$ only one of the $(x - 2)$ brackets cancels.'},
      {q: '$\\dfrac Ax + \\dfrac{B}{x^2} + \\dfrac{C}{x - 3}$ by $x^2(x - 3)$', o: ['$Ax(x - 3) + B(x - 3) + Cx^2$', '$A(x - 3) + B(x - 3) + Cx^2$', '$Ax^2(x - 3) + B(x - 3) + Cx$', '$Ax(x - 3) + Bx(x - 3) + Cx^2$'], y: 'For $A$ only one $x$ cancels, so one is left.'}],
    parts: [{kind: 'pick', prompt: 'You multiply {q}. What do you get?', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-pfdivide', name: 'When to divide before partial fractions', subj: 'maths', topic: 'Partial fractions', spec: '1.2.9', tier: 2, start: 'Q', replaces: ['Before partial fractions, when the degree of the numerator is at least the degree of the denominator'],
  why: 'If the top’s highest power is not lower than the bottom’s, the usual form cannot work. There is a whole number part first.',
  Q: [{kind: 'multi', prompt: 'Which of these need a division first? Tap every one.', need: 3, options: ['$\\dfrac{x^2 + 1}{x^2 - 4}$', '$\\dfrac{2x^2 + 3}{(x + 1)(x - 3)}$', '$\\dfrac{x^3}{x^2 - 1}$', '$\\dfrac{3x}{x^2 - 4}$', '$\\dfrac{5}{(x + 1)(x - 3)}$', '$\\dfrac{x^2}{(x + 1)(x - 2)^2}$'], answers: [0, 1, 2], why: 'Compare the highest powers. In the last one the bottom multiplies out to $x^3$, so it is fine as it is.'}],
  K: {cases: [
      {q: '\\dfrac{6x^2 + 1}{(2x - 1)(x + 3)}', a: 3, n: [{v: 6, note: 'The bottom starts with $2x^2$, so divide by 2.'}], m: 'The bottom starts with $2x^2$, and $6x^2 \\div 2x^2 = 3$.'},
      {q: '\\dfrac{4x^2 - x}{(x - 1)(x + 5)}', a: 4, n: [{v: 1, note: 'Compare the $x^2$ terms.'}], m: 'The bottom starts with $x^2$, and $4x^2 \\div x^2 = 4$.'},
      {q: '\\dfrac{12x^2 + 5}{(3x + 1)(2x - 1)}', a: 2, n: [{v: 12, note: 'The bottom starts with $6x^2$, so divide by 6.'}], m: 'The bottom starts with $6x^2$, and $12x^2 \\div 6x^2 = 2$.'}],
    parts: [{kind: 'num', prompt: '${q}$ is written as a constant plus two partial fractions. State the constant.', label: '', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]}
},
{id: 'ma-limitation', name: 'Giving a limitation of a model', subj: 'maths', topic: 'Functions in modelling', spec: '1.2.10', tier: 2, start: 'Q',
  why: 'One mark, and “it is not accurate” never gets it. Say something the model predicts that cannot be true, or something it leaves out.',
  Q: {cases: [
      {q: 'The height of a tree is modelled by $h = 2 + 0.5t$, where $t$ is in years.', o: ['The model says the tree keeps growing at the same rate for ever', 'The model is not exact, so the real heights will be different', 'The height of a tree is very hard to measure accurately', 'The model says the tree has height 2 metres at the start'], y: 'It names something the model predicts that a real tree does not do.'},
      {q: 'The value of a car is modelled by $V = 20\\,000 - 2500t$, where $t$ is in years.', o: ['The model gives a negative value after 8 years', 'The model gives a value of £20 000 at the start', 'The model may not be right for every type of car', 'The model does not give a value to the nearest penny'], y: 'A value below 0 is impossible, so the model must stop working by then.'},
      {q: 'The number of rabbits on an island is modelled by $N = 80e^{0.1t}$, where $t$ is in months.', o: ['The model has no upper limit, but food and space would run out', 'The model uses $e$, which is not suitable for counting animals', 'The model may be wrong, because rabbits are hard to count', 'The model starts at 80, but there could be more than that'], y: 'Unlimited growth is the usual fault of an exponential model.'},
      {q: 'The path of a ball is modelled by $y = 1.5 + x - 0.02x^2$.', o: ['The model does not allow for air resistance on the ball', 'The model has the ball landing, but it might bounce', 'The model starts at 1.5, but the ball started on the ground', 'The model is a curve, and balls travel in straight lines'], y: 'It names something real that the model leaves out.'}],
    parts: [{kind: 'pick', prompt: '{q} Which limitation earns the mark?', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-paramdomain', name: 'The domain of a parametric curve', subj: 'maths', topic: 'Parametric equations', spec: '1.3.2', tier: 2, start: 'Q',
  why: 'After you find the Cartesian equation there is a mark for the domain. It is the range of $x$ as $t$ moves.',
  Q: {cases: [
      {q: 'x = 2t + 1,\\ -1 \\le t \\le 3', a: -1, b: 7, n: [], m: '$x$ goes from $2(-1) + 1$ to $2(3) + 1$.'},
      {q: 'x = 5 - 2t,\\ 0 \\le t \\le 3', a: -1, b: 5, n: [{v: 5, note: '$x$ goes down as $t$ goes up, so the ends swap.'}], m: '$x$ goes from 5 down to $-1$.'},
      {q: 'x = t^2,\\ -1 \\le t \\le 2', a: 0, b: 4, n: [{v: 1, note: '$t$ passes through 0 on the way.'}], m: '$t = 0$ is inside the range, so $x$ gets down to 0.'},
      {q: 'x = 3\\cos t,\\ 0 \\le t \\le \\pi', a: -3, b: 3, n: [{v: 0, note: '$\\cos\\pi = -1$.'}], m: '$\\cos t$ goes from 1 to $-1$.'}],
    parts: [{kind: 'num', prompt: 'A curve has ${q}$. The domain of its Cartesian equation is $p \\le x \\le q$.', label: '$p =$', answer: '{a}', tol: 0, near: '{n}'}, {kind: 'num', label: '$q =$', answer: '{b}', tol: 0, model: '{m}'}]},
  K: {cases: [
      {q: 'y = t^2 - 4t,\\ 0 \\le t \\le 5', a: -4, b: 5, n: [{v: 0, note: 'The ends give 0 and 5, but it dips lower at $t = 2$.'}], m: 'The turning point at $t = 2$ gives $-4$. The end $t = 5$ gives 5.'},
      {q: 'y = 2 + 3\\sin t,\\ 0 \\le t \\le \\pi', a: 2, b: 5, n: [{v: -1, note: 'Sine is never negative from 0 to $\\pi$.'}], m: '$\\sin t$ goes from 0 up to 1 and back to 0.'},
      {q: 'y = 4\\sin^2 t,\\ 0 \\le t \\le 2\\pi', a: 0, b: 4, n: [{v: -4, note: 'A square is never negative.'}], m: '$\\sin^2 t$ goes from 0 to 1.'}],
    parts: [{kind: 'num', prompt: 'A curve has ${q}$. Its range is $p \\le f(x) \\le q$.', label: '$p =$', answer: '{a}', tol: 0, near: '{n}'}, {kind: 'num', label: '$q =$', answer: '{b}', tol: 0, model: '{m}'}]}
},
{id: 'ma-periodic', name: 'Adding up a periodic sequence', subj: 'maths', topic: 'Sequences', spec: '1.4.1', tier: 2, start: 'Q', replaces: ['Periodic sequence of order k'],
  why: 'A sum of 100 terms that looks impossible is just whole cycles plus a few left over.',
  J: [{kind: 'pick', prompt: 'What does it mean for a sequence to be periodic with order 3?', options: ['$u_{n+3} = u_n$ for every $n$', '$u_{n+1} = 3u_n$ for every $n$', '$u_{n+3} = u_n + 3$ for every $n$', '$u_3 = u_1$ only'], answer: 0, why: 'The same three values repeat for ever.'}],
  Q: {cases: [
      {q: 'repeats the values 2, 5, $-1$ for ever. Find the sum of the first 100 terms.', a: 200, n: [{v: 198, note: '100 is 33 cycles and one more term.'}, {v: 600, note: 'There are 33 cycles, not 100.'}], m: '33 cycles of 6 is 198, and the 100th term is 2.'},
      {q: 'repeats the values 1, 0, $-1$, 3 for ever. Find the sum of the first 50 terms.', a: 37, n: [{v: 36, note: '50 is 12 cycles and two more terms, 1 and 0.'}, {v: 39, note: 'The two left over are 1 and 0, from the start of the cycle.'}], m: '12 cycles of 3 is 36, then add 1 and 0.'},
      {q: 'repeats the values 4, 7, 9 for ever. Find the 50th term.', a: 7, n: [{v: 4, note: '$48$ is the end of a cycle, so the 49th is 4 and the 50th is 7.'}, {v: 9, note: '$48$ is the end of a cycle, so the 49th is 4 and the 50th is 7.'}], m: '$50 = 16 \\times 3 + 2$, so it is the second value.'}],
    parts: [{kind: 'num', prompt: 'A sequence {q}', label: '', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]},
  K: {cases: [
      {q: 'u_1 = 2,\\ u_{n+1} = 1 - \\dfrac{1}{u_n}$. Find $u_{20}', a: 0.5, t: '1/2', n: [{v: 2, note: 'The cycle ends at 18, so the 19th is 2 and the 20th is next.'}, {v: -1, note: 'That is the third value. $20 = 6 \\times 3 + 2$.'}], m: 'It goes $2, \\frac12, -1$ and repeats. $20 = 6 \\times 3 + 2$.'},
      {q: 'u_n = \\cos(n\\pi)$. Find $\\displaystyle\\sum_{n=1}^{25} u_n', a: -1, t: '−1', n: [{v: 0, note: '25 is odd, so one term is left over.'}, {v: 1, note: 'It starts at $-1$, so the one left over is $-1$.'}], m: 'It goes $-1, 1$ and repeats. 12 cycles of 0, then $-1$.'},
      {q: 'u_1 = 5,\\ u_{n+1} = 8 - u_n$. Find $\\displaystyle\\sum_{n=1}^{31} u_n', a: 125, t: '125', n: [{v: 120, note: '31 is odd, so one more 5 is left over.'}, {v: 123, note: 'The one left over is 5, not 3.'}], m: 'It goes $5, 3$ and repeats. 15 cycles of 8, then 5.'}],
    parts: [{kind: 'num', prompt: '${q}$.', label: '', answer: '{a}', answerText: '{t}', tol: 0, near: '{n}', model: '{m}'}]}
},
{id: 'ma-terms', name: 'Counting the terms in a sum', subj: 'maths', topic: 'Sigma notation', spec: '1.4.2', tier: 2, start: 'Q', replaces: ['Number of terms in the sum from r = a to b'],
  why: 'Last take away first, then add 1. Being one out spoils the whole sum.',
  Q: {cases: [
      {a1: '5', b1: '20', a: 16, n: [{v: 15, note: 'Both ends count, so add 1.'}]}, {a1: '0', b1: '12', a: 13, n: [{v: 12, note: '$r = 0$ counts as a term.'}]}, {a1: '11', b1: '50', a: 40, n: [{v: 39, note: 'Both ends count, so add 1.'}]}, {a1: '-3', b1: '6', a: 10, n: [{v: 9, note: 'Both ends count, so add 1.'}, {v: 3, note: 'Take care: $6 - (-3)$.'}]}],
    parts: [{kind: 'num', prompt: 'How many terms are in $\\displaystyle\\sum_{r={a1}}^{{b1}} u_r$?', label: 'Terms:', answer: '{a}', tol: 0, near: '{n}'}]},
  K: {cases: [
      {q: '\\sum_{r=4}^{15} 6', a: 72, n: [{v: 66, note: 'There are 12 terms, not 11.'}, {v: 90, note: 'It starts at $r = 4$, so there are 12 terms.'}, {v: 6, note: 'The 6 is added once for each term.'}], m: '12 terms of 6.'},
      {q: '\\sum_{r=1}^{20} (u_r + 3), \\text{ given } \\sum_{r=1}^{20} u_r = 100', a: 160, n: [{v: 103, note: 'The 3 is added once for each of the 20 terms.'}], m: '$100 + 20 \\times 3$'},
      {q: '\\sum_{r=5}^{20} u_r, \\text{ given } \\sum_{r=1}^{20} u_r = 100 \\text{ and } \\sum_{r=1}^{4} u_r = 18', a: 82, n: [{v: 118, note: 'Take away the terms you do not want.'}], m: '$100 - 18$. Take away up to $r = 4$, not $r = 5$.'}],
    parts: [{kind: 'num', prompt: 'Find $\\displaystyle {q}$.', label: '', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]}
},
{id: 'ma-snun', name: 'A term from a formula for the sum', subj: 'maths', topic: 'Arithmetic series', spec: '1.4.3', tier: 2, start: 'Q', replaces: ['u_n from the sums S_n and S_(n-1)'],
  why: 'It works for any series, and it is the only way in when you are given $S_n$ and nothing else.',
  J: [{kind: 'pick', prompt: 'You are given a formula for $S_n$ and need the 10th term. What do you work out?', options: ['$S_{10} - S_9$', '$S_{10}$', '$S_{11} - S_{10}$', '$S_{10} \\div 10$'], answer: 0, why: '$S_{10}$ has one more term in it than $S_9$, and that is the 10th.'}],
  Q: {cases: [
      {q: 'S_n = n^2 + 3n', w: '5', a: 12, n: [{v: 40, note: 'That is $S_5$, the sum of all five.'}, {v: 14, note: 'That is the 6th term.'}], m: '$S_5 - S_4 = 40 - 28$'},
      {q: 'S_n = 2n^2 - n', w: '10', a: 37, n: [{v: 190, note: 'That is $S_{10}$, the sum of all ten.'}, {v: 41, note: 'That is the 11th term.'}], m: '$S_{10} - S_9 = 190 - 153$'},
      {q: 'S_n = 3^n - 1', w: '4', a: 54, n: [{v: 80, note: 'That is $S_4$, the sum of all four.'}, {v: 162, note: 'That is the 5th term.'}], m: '$S_4 - S_3 = 80 - 26$'}],
    parts: [{kind: 'num', prompt: '${q}$. Find $u_{{w}}$.', label: '', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]}
},
{id: 'ma-sec', name: 'What sec, cosec and cot are', subj: 'maths', topic: 'Reciprocal trig functions', spec: '1.5.3', tier: 2, start: 'Q', replaces: ['sec x', 'cosec x', 'cot x'],
  why: 'Look at the third letter: sec goes with cos, cosec goes with sin, cot goes with tan.',
  Q: {cases: [
      {q: '\\sec x', o: ['$\\dfrac{1}{\\cos x}$', '$\\dfrac{1}{\\sin x}$', '$\\dfrac{1}{\\tan x}$', '$\\cos^{-1}x$']}, {q: '\\operatorname{cosec} x', o: ['$\\dfrac{1}{\\sin x}$', '$\\dfrac{1}{\\cos x}$', '$\\dfrac{1}{\\tan x}$', '$\\sin^{-1}x$']}, {q: '\\cot x', o: ['$\\dfrac{\\cos x}{\\sin x}$', '$\\dfrac{\\sin x}{\\cos x}$', '$\\dfrac{1}{\\sin x}$', '$\\tan^{-1}x$']}],
    parts: [{kind: 'pick', prompt: 'What is ${q}$?', options: '{o}', answer: 0, why: 'The third letter tells you which one it is over. $\\cos^{-1}x$ is the inverse, which is something else.'}]},
  K: {cases: [
      {q: 'State the acute angle $x$ in degrees for which $\\sec x = 2$.', a: 60, n: [{v: 30, note: 'That is $\\operatorname{cosec} x = 2$.'}], m: '$\\cos x = \\frac12$'},
      {q: 'Find the value of $\\operatorname{cosec} 30^\\circ$.', a: 2, n: [{v: 0.5, note: 'That is $\\sin 30^\\circ$. Flip it.'}, {v: 1.155, note: 'That is $\\sec 30^\\circ$.'}], m: '$1 \\div \\frac12$'},
      {q: '$\\cot x = 4$. Find the value of $\\tan x$.', a: 0.25, n: [{v: 4, note: 'Flip it.'}], m: '$1 \\div 4$'},
      {q: '$\\sec\\theta = \\frac53$ and $\\theta$ is acute. Find the value of $\\sin\\theta$.', a: 0.8, n: [{v: 0.6, note: 'That is $\\cos\\theta$.'}], m: '$\\cos\\theta = \\frac35$, so $\\sin\\theta = \\frac45$.'}],
    parts: [{kind: 'num', prompt: '{q}', label: '', answer: '{a}', tol: 0.001, near: '{n}', model: '{m}'}]}
},
{id: 'ma-arcrange', name: 'Ranges of the inverse trig functions', subj: 'maths', topic: 'Inverse trig functions', spec: '1.5.3', tier: 2, start: 'Q', replaces: ['Domain and range of y = arcsin x', 'Domain and range of y = arccos x', 'Domain and range of y = arctan x'],
  why: 'It is why your calculator only gives one answer, and it tells you which one.',
  Q: {cases: [
      {q: '\\arcsin x', o: ['$-\\frac{\\pi}{2} \\le y \\le \\frac{\\pi}{2}$', '$0 \\le y \\le \\pi$', '$-\\frac{\\pi}{2} < y < \\frac{\\pi}{2}$', '$-1 \\le y \\le 1$'], y: 'Both ends are reached: $\\arcsin 1 = \\frac{\\pi}{2}$.'},
      {q: '\\arccos x', o: ['$0 \\le y \\le \\pi$', '$-\\frac{\\pi}{2} \\le y \\le \\frac{\\pi}{2}$', '$0 \\le y \\le 2\\pi$', '$-1 \\le y \\le 1$'], y: 'Cosine is the odd one out: it needs 0 to $\\pi$ to be one-to-one.'},
      {q: '\\arctan x', o: ['$-\\frac{\\pi}{2} < y < \\frac{\\pi}{2}$', '$-\\frac{\\pi}{2} \\le y \\le \\frac{\\pi}{2}$', '$0 < y < \\pi$', '$y \\in \\mathbb{R}$'], y: 'The ends are asymptotes, so they are never reached.'}],
    parts: [{kind: 'pick', prompt: 'State the range of $y = {q}$.', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {q: '\\arcsin(\\sin 150^\\circ)', a: 30, n: [{v: 150, note: '$150^\\circ$ is outside the range of arcsin.'}], m: '$\\sin 150^\\circ = \\frac12$, and arcsin only gives angles from $-90^\\circ$ to $90^\\circ$.'},
      {q: '\\arccos(\\cos 200^\\circ)', a: 160, n: [{v: 200, note: '$200^\\circ$ is outside the range of arccos.'}, {v: -160, note: 'Arccos never gives a negative angle.'}], m: '$\\cos 200^\\circ = \\cos 160^\\circ$, and arccos only gives angles from 0 to $180^\\circ$.'},
      {q: '\\arctan(\\tan 120^\\circ)', a: -60, n: [{v: 120, note: '$120^\\circ$ is outside the range of arctan.'}, {v: 60, note: '$\\tan 120^\\circ$ is negative.'}], m: '$\\tan 120^\\circ = \\tan(-60^\\circ)$, and arctan only gives angles between $-90^\\circ$ and $90^\\circ$.'}],
    parts: [{kind: 'num', prompt: 'State the value of ${q}$ in degrees.', label: '', unit: '°', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]}
},
{id: 'ma-arcdomain', name: 'Domains of the inverse trig functions', subj: 'maths', topic: 'Inverse trig functions', spec: '1.5.3', tier: 2, start: 'Q',
  why: 'Whatever is inside arcsin or arccos has to be between $-1$ and 1.',
  Q: {cases: [
      {q: '\\arcsin 2x', a: -0.5, b: 0.5, n: [{v: -2, note: '$-1 \\le 2x \\le 1$, so halve.'}, {v: -1, note: '$-1 \\le 2x \\le 1$, so halve.'}], m: '$-1 \\le 2x \\le 1$'},
      {q: '\\arccos(x - 3)', a: 2, b: 4, n: [{v: -4, note: '$-1 \\le x - 3 \\le 1$, so add 3.'}], m: '$-1 \\le x - 3 \\le 1$'},
      {q: '\\arcsin\\left(\\dfrac{x + 1}{2}\\right)', a: -3, b: 1, n: [{v: -1.5, note: 'Multiply by 2 first, then take 1 away.'}], m: '$-2 \\le x + 1 \\le 2$'}],
    parts: [{kind: 'num', prompt: 'The largest possible domain of $f(x) = {q}$ is $p \\le x \\le q$.', label: '$p =$', answer: '{a}', tol: 0, near: '{n}'}, {kind: 'num', label: '$q =$', answer: '{b}', tol: 0, model: '{m}'}]},
  K: {cases: [
      {q: 'y = 2\\arccos x', o: ['$0 \\le y \\le 2\\pi$', '$-\\pi \\le y \\le \\pi$', '$0 \\le y \\le \\pi$', '$0 \\le y \\le \\frac{\\pi}{2}$'], y: 'arccos goes from 0 to $\\pi$, and the 2 doubles it.'},
      {q: 'y = \\pi - 2\\arctan x', o: ['$0 < y < 2\\pi$', '$0 \\le y \\le 2\\pi$', '$-\\pi < y < \\pi$', '$\\frac{\\pi}{2} < y < \\frac{3\\pi}{2}$'], y: '$2\\arctan x$ is between $-\\pi$ and $\\pi$, with the ends never reached.'},
      {q: 'y = 3\\arcsin x + \\frac{\\pi}{2}', o: ['$-\\pi \\le y \\le 2\\pi$', '$-\\frac{3\\pi}{2} \\le y \\le \\frac{3\\pi}{2}$', '$0 \\le y \\le \\pi$', '$\\frac{\\pi}{2} \\le y \\le \\frac{7\\pi}{2}$'], y: '$3\\arcsin x$ goes from $-\\frac{3\\pi}{2}$ to $\\frac{3\\pi}{2}$, then add $\\frac{\\pi}{2}$.'}],
    parts: [{kind: 'pick', prompt: 'State the range of ${q}$.', options: '{o}', answer: 0, why: '{y}'}]}
}
);

}

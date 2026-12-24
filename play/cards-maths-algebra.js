{
// ---------- Algebra and functions ----------
CARDS.push(
{id: 'ma-disc', name: 'Which way the discriminant goes', subj: 'maths', topic: 'Quadratics', spec: '1.2.2', tier: 1, start: 'Q', replaces: ['Two distinct real roots', 'One repeated root', 'No real roots', 'Real roots', 'A line is a tangent to a curve when the quadratic from substituting has', 'A line meets a curve at two points when the quadratic from substituting has', 'A line does not meet a curve when the quadratic from substituting has'],
  why: 'The words in the question decide the sign: real, distinct, tangent, does not meet. Getting $\\ge$ and $>$ mixed up loses the final mark.',
  Q: {cases: [
      {q: 'A quadratic equation has two distinct real roots.', a: 0, y: 'Two different roots means strictly more than 0.'},
      {q: 'A quadratic equation has real roots.', a: 1, y: 'Real roots can be equal, so 0 is allowed.'},
      {q: 'A line is a tangent to a curve.', a: 2, y: 'It touches once, so the quadratic you get has one repeated root.'},
      {q: 'A line does not meet a curve.', a: 3, y: 'No intersections means no real roots.'},
      {q: 'A line meets a curve at least once.', a: 1, y: 'At least once includes touching, so 0 is allowed.'}],
    parts: [{kind: 'pick', fixed: true, prompt: '{q} Which condition do you use?', options: ['$b^2 - 4ac > 0$', '$b^2 - 4ac \\ge 0$', '$b^2 - 4ac = 0$', '$b^2 - 4ac < 0$'], answer: '{a}', why: '{y}'}]},
  K: {cases: [
      {q: 'The equation $x^2 + kx + 9 = 0$ has no real roots.', o: ['$-6 < k < 6$', '$k < -6$ or $k > 6$', '$-6 \\le k \\le 6$', '$k < 6$'], y: '$k^2 - 36 < 0$, and less than 0 means between the roots.'},
      {q: 'The quadratic equation $kx^2 + 4x + 1 = 0$ has two distinct real roots.', o: ['$k < 4$, $k \\ne 0$', '$k < 4$', '$k \\le 4$, $k \\ne 0$', '$k > 4$'], y: '$16 - 4k > 0$ gives $k < 4$. If $k = 0$ it is not a quadratic, so that has to be ruled out.'},
      {q: 'The line $y = 2x + k$ is a tangent to the curve $y = x^2 + 3$.', o: ['$k = 2$', '$k = -2$', '$k > 2$', '$k = 4$'], y: '$x^2 - 2x + 3 - k = 0$ has $4 - 4(3 - k) = 0$, so $k = 2$.'},
      {q: 'The equation $x^2 - 2kx + 5k = 0$ has real roots.', o: ['$k \\le 0$ or $k \\ge 5$', '$0 \\le k \\le 5$', '$k < 0$ or $k > 5$', '$k \\ge 5$'], y: '$4k^2 - 20k \\ge 0$, so $4k(k - 5) \\ge 0$, which is outside the roots with both ends included.'}],
    parts: [{kind: 'pick', prompt: '{q} What values can $k$ take?', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-vertex', name: 'Greatest or least value from a completed square', subj: 'maths', topic: 'Quadratics', spec: '1.2.2', tier: 1, start: 'Q', replaces: ['Turning point of y = a(x + p)^2 + q'],
  why: 'Model questions ask for the greatest height and when it happens. Both can be read off: a square is never less than 0.',
  Q: {cases: [
      {q: 'greatest value of $5 - 2(x - 3)^2$', a: 5, b: 3, n: [{v: -3, note: 'The bracket is 0 when $x = 3$. The sign flips.'}]},
      {q: 'least value of $4(x + 2)^2 - 7$', a: -7, b: -2, n: [{v: 2, note: 'The bracket is 0 when $x = -2$. The sign flips.'}]},
      {q: 'greatest value of $11 - (x + 5)^2$', a: 11, b: -5, n: [{v: 5, note: 'The bracket is 0 when $x = -5$. The sign flips.'}]},
      {q: 'least value of $(2x - 3)^2 + 1$', a: 1, b: 1.5, n: [{v: 3, note: 'Set the whole bracket to 0: $2x - 3 = 0$.'}]}],
    parts: [{kind: 'num', prompt: 'State the {q}, and the value of $x$ where it happens.', label: 'Value', answer: '{a}', tol: 0}, {kind: 'num', label: 'At $x =$', answer: '{b}', tol: 0, near: '{n}'}]},
  K: {cases: [
      {q: '$\\dfrac{12}{(x - 1)^2 + 4}$', a: 3, b: 1, m: 'The fraction is greatest when the denominator is least, which is 4. $12 \\div 4 = 3$.', n: [{v: 12, note: 'The denominator is never less than 4.'}]},
      {q: '$\\dfrac{20}{x^2 + 6x + 14}$', a: 4, b: -3, m: '$x^2 + 6x + 14 = (x + 3)^2 + 5$, which is never less than 5. $20 \\div 5 = 4$.', n: [{v: 5, note: 'That is the least value of the denominator.'}]},
      {q: '$\\dfrac{30}{2(x + 4)^2 + 5}$', a: 6, b: -4, m: 'The denominator is never less than 5. $30 \\div 5 = 6$.', n: [{v: 5, note: 'That is the least value of the denominator.'}]}],
    parts: [{kind: 'num', prompt: 'Find the greatest value of {q}, and the value of $x$ where it happens.', label: 'Greatest value', answer: '{a}', tol: 0, near: '{n}'}, {kind: 'num', label: 'At $x =$', answer: '{b}', tol: 0, model: '{m}'}]}
},
{id: 'ma-inout', name: 'Between the roots or outside them', subj: 'maths', topic: 'Inequalities', spec: '1.2.4', tier: 1, start: 'Q', replaces: ['(x - a)(x - b) < 0 with a < b', '(x - a)(x - b) > 0 with a < b'],
  why: 'The roots are easy. The mark is for the right region, and a negative $x^2$ term turns it round.',
  Q: {cases: [
      {q: '(x - 2)(x - 7) > 0', o: ['$x < 2$ or $x > 7$', '$2 < x < 7$', '$x > 2$ and $x > 7$', '$x > 7$'], y: 'The curve is above the axis outside the roots.'},
      {q: '(x + 1)(x - 4) \\le 0', o: ['$-1 \\le x \\le 4$', '$x \\le -1$ or $x \\ge 4$', '$-4 \\le x \\le 1$', '$x \\le 4$'], y: 'The curve is below the axis between the roots.'},
      {q: '(3 - x)(x + 2) > 0', o: ['$-2 < x < 3$', '$x < -2$ or $x > 3$', '$-3 < x < 2$', '$x < 3$'], y: 'The $x^2$ term is negative, so the curve is upside down and sits above the axis between the roots.'},
      {q: '6 - x - x^2 < 0', o: ['$x < -3$ or $x > 2$', '$-3 < x < 2$', '$-2 < x < 3$', '$x < -2$ or $x > 3$'], y: 'It factorises as $(3 + x)(2 - x)$. The curve is upside down, so it is below the axis outside the roots.'}],
    parts: [{kind: 'pick', prompt: 'Solve ${q}$.', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {q: 'x^2 > 16', o: ['$x < -4$ or $x > 4$', '$x > 4$', '$-4 < x < 4$', '$x > \\pm 4$'], y: '$x^2 - 16 > 0$ is a quadratic with roots $-4$ and $4$. Square rooting on its own loses half the answer.'},
      {q: 'x^2 \\le 5x', o: ['$0 \\le x \\le 5$', '$x \\le 5$', '$x \\le 0$ or $x \\ge 5$', '$0 < x < 5$'], y: 'Do not divide by $x$, because it could be negative. $x(x - 5) \\le 0$ is between the roots.'},
      {q: '\\dfrac{3}{x} < 1', o: ['$x < 0$ or $x > 3$', '$x > 3$', '$0 < x < 3$', '$x < 3$'], y: 'Multiply by $x^2$, which is positive: $3x < x^2$, so $x(x - 3) > 0$.'}],
    parts: [{kind: 'pick', prompt: 'Solve ${q}$.', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-set', name: 'Union or intersection', subj: 'maths', topic: 'Inequalities', spec: '1.2.4', tier: 1, start: 'Q', replaces: ['x < a or x > b in set notation', 'a < x < b in set notation'],
  why: 'The examiners said $\\cap$ in place of $\\cup$ lost the last mark in 2022, 2023 and 2025.',
  Q: {cases: [
      {q: '$x < 2$ or $x > 7$', o: ['$\\{x : x < 2\\} \\cup \\{x : x > 7\\}$', '$\\{x : x < 2\\} \\cap \\{x : x > 7\\}$', '$\\{x : 2 < x < 7\\}$', '$\\{x : x > 2\\} \\cup \\{x : x < 7\\}$'], y: 'Two separate pieces are joined with $\\cup$. Nothing is in both, so $\\cap$ would be empty.'},
      {q: '$-1 < x \\le 4$', o: ['$\\{x : x > -1\\} \\cap \\{x : x \\le 4\\}$', '$\\{x : x > -1\\} \\cup \\{x : x \\le 4\\}$', '$\\{x : x < -1\\} \\cap \\{x : x \\ge 4\\}$', '$\\{x : x \\ge -1\\} \\cap \\{x : x < 4\\}$'], y: '$x$ has to satisfy both at once, so it is $\\cap$. With $\\cup$ it would be every real number.'},
      {q: '$x \\le -3$ or $x \\ge 0$', o: ['$\\{x : x \\le -3\\} \\cup \\{x : x \\ge 0\\}$', '$\\{x : x \\le -3\\} \\cap \\{x : x \\ge 0\\}$', '$\\{x : x < -3\\} \\cup \\{x : x > 0\\}$', '$\\{x : -3 \\le x \\le 0\\}$'], y: 'Two separate pieces, so $\\cup$, and both ends are included.'}],
    parts: [{kind: 'pick', prompt: 'Write {q} in set notation.', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {q: '$(x - 1)(x - 6) \\ge 0$', o: ['$\\{x : x \\le 1\\} \\cup \\{x : x \\ge 6\\}$', '$\\{x : x \\le 1\\} \\cap \\{x : x \\ge 6\\}$', '$\\{x : x \\ge 1\\} \\cap \\{x : x \\le 6\\}$', '$\\{x : x < 1\\} \\cup \\{x : x > 6\\}$'], y: 'Outside the roots, so two pieces joined with $\\cup$.'},
      {q: '$x^2 < 9$', o: ['$\\{x : x > -3\\} \\cap \\{x : x < 3\\}$', '$\\{x : x > -3\\} \\cup \\{x : x < 3\\}$', '$\\{x : x < -3\\} \\cup \\{x : x > 3\\}$', '$\\{x : x < 3\\}$'], y: 'Between the roots, so both conditions hold together.'},
      {q: '$|x - 2| > 5$', o: ['$\\{x : x < -3\\} \\cup \\{x : x > 7\\}$', '$\\{x : x < -3\\} \\cap \\{x : x > 7\\}$', '$\\{x : x > -3\\} \\cap \\{x : x < 7\\}$', '$\\{x : x > 7\\}$'], y: 'More than 5 away from 2 gives two separate pieces.'}],
    parts: [{kind: 'pick', prompt: 'Solve {q}. Give your answer in set notation.', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-flip', name: 'When the inequality sign turns round', subj: 'maths', topic: 'Inequalities', spec: '1.2.4', tier: 1, start: 'Q', replaces: ['Multiplying or dividing an inequality by a negative number'],
  why: 'The log of a number below 1 is negative. This is the hidden sign change in every “smallest value of $n$” question.',
  J: [{kind: 'multi', prompt: 'Dividing both sides of an inequality by which of these turns the sign round? Tap every one.', need: 3, options: ['$\\ln 0.9$', '$\\log \\frac12$', '$-3$', '$\\ln 2$', '$0.4$', '$e^{-1}$'], answers: [0, 1, 2], why: 'Only a negative number turns it round. $0.4$ and $e^{-1}$ are small but positive.'}],
  Q: {cases: [
      {q: 'n \\ln 0.9 < \\ln 0.2', o: ['$n > \\dfrac{\\ln 0.2}{\\ln 0.9}$', '$n < \\dfrac{\\ln 0.2}{\\ln 0.9}$', '$n > \\ln\\left(\\dfrac{0.2}{0.9}\\right)$', '$n < \\ln\\left(\\dfrac{0.2}{0.9}\\right)$'], y: '$\\ln 0.9$ is negative, so the sign turns round.'},
      {q: 'n \\ln 1.05 > \\ln 3', o: ['$n > \\dfrac{\\ln 3}{\\ln 1.05}$', '$n < \\dfrac{\\ln 3}{\\ln 1.05}$', '$n > \\ln\\left(\\dfrac{3}{1.05}\\right)$', '$n < \\ln\\left(\\dfrac{3}{1.05}\\right)$'], y: '$\\ln 1.05$ is positive, so the sign stays the same.'},
      {q: 'n \\ln 0.75 \\le \\ln 0.1', o: ['$n \\ge \\dfrac{\\ln 0.1}{\\ln 0.75}$', '$n \\le \\dfrac{\\ln 0.1}{\\ln 0.75}$', '$n \\ge \\ln 0.1 - \\ln 0.75$', '$n \\le \\ln 0.1 - \\ln 0.75$'], y: '$\\ln 0.75$ is negative, so the sign turns round.'}],
    parts: [{kind: 'pick', prompt: '${q}$. What is the next line?', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {q: '0.9^n < 0.2', a: 16, n: [{v: 15, note: 'You need $n > 15.28$, so round up. $0.9^{15}$ is still above 0.2.'}], m: '$n > \\dfrac{\\ln 0.2}{\\ln 0.9} = 15.28$, so $n = 16$.'},
      {q: '0.85^n < 0.1', a: 15, n: [{v: 14, note: 'You need $n > 14.17$, so round up.'}], m: '$n > \\dfrac{\\ln 0.1}{\\ln 0.85} = 14.17$, so $n = 15$.'},
      {q: '200 \\times 0.7^n < 5', a: 11, n: [{v: 10, note: 'You need $n > 10.34$, so round up.'}], m: '$0.7^n < 0.025$, so $n > \\dfrac{\\ln 0.025}{\\ln 0.7} = 10.34$ and $n = 11$.'},
      {q: '1 - 0.6^n > 0.99', a: 10, n: [{v: 9, note: 'You need $n > 9.02$, which is just past 9.'}], m: '$0.6^n < 0.01$, so $n > \\dfrac{\\ln 0.01}{\\ln 0.6} = 9.02$ and $n = 10$.'}],
    parts: [{kind: 'num', prompt: 'Find the smallest integer $n$ for which ${q}$.', label: '$n =$', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]}
},
{id: 'ma-asym', name: 'Asymptotes of a reciprocal graph', subj: 'maths', topic: 'Graphs of functions', spec: '1.2.6', tier: 1, start: 'Q', replaces: ['Asymptotes of y = k/(x + a) + b'],
  why: 'State the equations of the asymptotes is two marks, and they also give you the domain and the range.',
  Q: {cases: [
      {q: 'y = \\dfrac{4}{x - 3} + 2', a: 3, b: 2, n: [{v: -3, note: 'The denominator is 0 when $x = 3$.'}]},
      {q: 'y = 5 - \\dfrac{2}{x + 4}', a: -4, b: 5, n: [{v: 4, note: 'The denominator is 0 when $x = -4$.'}]},
      {q: 'y = \\dfrac{1}{2x - 5} - 3', a: 2.5, b: -3, n: [{v: 5, note: 'Set the whole denominator to 0: $2x - 5 = 0$.'}]}],
    parts: [{kind: 'num', prompt: 'State the equations of the asymptotes of ${q}$.', label: '$x =$', answer: '{a}', tol: 0, near: '{n}'}, {kind: 'num', label: '$y =$', answer: '{b}', tol: 0}]},
  K: {cases: [
      {q: 'y = \\dfrac{3x + 1}{x - 2}', a: 2, b: 3, n: [{v: 0, note: 'The numerator has an $x$ in it too, so $y$ does not tend to 0.'}, {v: 1, note: 'For large $x$ only the $x$ terms matter: $3x \\div x$.'}], m: 'For large $x$, $y \\approx \\dfrac{3x}{x} = 3$.'},
      {q: 'y = \\dfrac{6 - 4x}{2x + 1}', a: -0.5, b: -2, n: [{v: 0, note: 'The numerator has an $x$ in it too, so $y$ does not tend to 0.'}, {v: 3, note: 'Use the $x$ terms: $-4x \\div 2x$.'}], m: 'For large $x$, $y \\approx \\dfrac{-4x}{2x} = -2$.'},
      {q: 'y = \\dfrac{5x}{4 - x}', a: 4, b: -5, n: [{v: 5, note: 'The $x$ on the bottom is negative, so it is $5 \\div -1$.'}, {v: 0, note: 'The numerator has an $x$ in it too, so $y$ does not tend to 0.'}], m: 'For large $x$, $y \\approx \\dfrac{5x}{-x} = -5$.'}],
    parts: [{kind: 'num', prompt: 'State the equations of the asymptotes of ${q}$.', label: '$x =$', answer: '{a}', tol: 0}, {kind: 'num', label: '$y =$', answer: '{b}', tol: 0, near: '{n}', model: '{m}'}]}
},
{id: 'ma-absf', name: '|f(x)| against f(|x|)', subj: 'maths', topic: 'The modulus function', spec: '1.2.6', tier: 1, start: 'Q', replaces: ['Graph of y = |f(x)| from y = f(x)', 'Graph of y = f(|x|) from y = f(x)'],
  why: 'Two graphs that look alike in writing and do opposite things. One changes $y$ values, the other changes $x$ values.',
  J: [{kind: 'pick', prompt: 'Which graph do you get by reflecting everything below the $x$-axis up above it?', options: ['$y = |f(x)|$', '$y = f(|x|)$', '$y = -f(x)$', '$y = f(-x)$'], answer: 0, why: 'The modulus is on the outside, so it makes every $y$ value positive. $f(|x|)$ copies the right side onto the left.'}],
  Q: {cases: [
      {q: 'The point $(-2, -5)$ is on $y = f(x)$. Which point must be on $y = |f(x)|$?', o: ['$(-2, 5)$', '$(2, -5)$', '$(2, 5)$', '$(-2, -5)$'], y: 'The modulus is on the outside, so only the $y$ value changes.'},
      {q: 'The point $(4, -3)$ is on $y = f(x)$. Which two points must be on $y = f(|x|)$?', o: ['$(4, -3)$ and $(-4, -3)$', '$(4, 3)$ and $(-4, 3)$', '$(4, -3)$ and $(4, 3)$', '$(-4, 3)$ and $(4, -3)$'], y: 'The right side stays as it is and is copied onto the left. The $y$ values do not change.'},
      {q: 'The minimum point of $y = f(x)$ is $(3, -8)$. What does it become on $y = |f(x)|$?', o: ['A maximum at $(3, 8)$', 'A minimum at $(3, 8)$', 'A minimum at $(-3, -8)$', 'A maximum at $(-3, 8)$'], y: 'It is reflected in the $x$-axis, so the bottom of the dip becomes the top of a hump.'}],
    parts: [{kind: 'pick', prompt: '{q}', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {q: '$y = f(x)$ crosses the $x$-axis only at $-1$, $2$ and $5$. How many times does $y = f(|x|)$ meet the $x$-axis?', a: 4, n: [{v: 3, note: 'That is $|f(x)|$, which keeps the same roots.'}, {v: 6, note: 'The root at $-1$ is thrown away, because only the right side is copied.'}], m: 'Keep the right side, with roots 2 and 5, and copy it to $-2$ and $-5$.'},
      {q: '$y = f(x)$ crosses the $x$-axis only at $-1$, $2$ and $5$. How many times does $y = |f(x)|$ meet the $x$-axis?', a: 3, n: [{v: 4, note: 'That is $f(|x|)$. The modulus on the outside does not move any roots.'}], m: 'Points on the axis have $y = 0$ and stay where they are.'},
      {q: '$y = f(x)$ crosses the $y$-axis at $-6$. Where does $y = f(|x|)$ cross the $y$-axis?', a: -6, n: [{v: 6, note: 'That is $|f(x)|$. Here the modulus is on $x$, and $|0| = 0$.'}], m: '$f(|0|) = f(0) = -6$.'}],
    parts: [{kind: 'num', prompt: '{q}', label: 'Answer', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]}
},
{id: 'ma-modmax', name: 'The corner of a modulus graph', subj: 'maths', topic: 'The modulus function', spec: '1.2.6', tier: 1, start: 'Q',
  why: 'You called an upside-down V a minimum on 22 December. A minus in front of the modulus makes the corner the greatest value.',
  J: {cases: [
      {q: '12 - |2x - 5|', o: ['An upside-down V with greatest value 12', 'A V with least value 12', 'An upside-down V with greatest value 5', 'A V with least value $-5$'], y: 'You take a modulus away from 12, so the graph can only go down from there.'},
      {q: '|3x + 6| - 4', o: ['A V with least value $-4$', 'An upside-down V with greatest value $-4$', 'A V with least value 6', 'An upside-down V with greatest value 4'], y: 'The modulus is added, so the graph can only go up from $-4$.'}],
    parts: [{kind: 'pick', prompt: 'What does the graph of $y = {q}$ look like?', options: '{o}', answer: 0, why: '{y}'}]},
  Q: {cases: [
      {q: 'greatest value of $12 - |2x - 5|$', a: 12, b: 2.5, n: [{v: 5, note: 'Set the inside to 0: $2x - 5 = 0$.'}]},
      {q: 'least value of $|3x + 6| - 4$', a: -4, b: -2, n: [{v: 2, note: 'Set the inside to 0: $3x + 6 = 0$.'}]},
      {q: 'greatest value of $7 - 2|x - 4|$', a: 7, b: 4, n: [{v: -4, note: 'Set the inside to 0: $x - 4 = 0$.'}]},
      {q: 'least value of $9 + |4x - 1|$', a: 9, b: 0.25, n: [{v: 1, note: 'Set the inside to 0: $4x - 1 = 0$.'}, {v: 4, note: 'Set the inside to 0: $4x = 1$, so $x = \\frac14$.'}]}],
    parts: [{kind: 'num', prompt: 'State the {q}, and the value of $x$ where it happens.', label: 'Value', answer: '{a}', tol: 0}, {kind: 'num', label: 'At $x =$', answer: '{b}', tol: 0, near: '{n}'}]},
  K: {cases: [
      {q: 'least value of $12 - |2x - 5|$ for $0 \\le x \\le 10$', a: -3, n: [{v: 12, note: 'That is the greatest value, at the corner.'}, {v: 7, note: 'That is the value at $x = 0$. Try the other end as well.'}], m: 'It is lowest at one of the ends. $x = 0$ gives 7 and $x = 10$ gives $-3$.'},
      {q: 'greatest value of $|3x - 6| + 1$ for $-2 \\le x \\le 5$', a: 13, n: [{v: 10, note: 'That is the value at $x = 5$. Try the other end as well.'}, {v: 1, note: 'That is the least value, at the corner.'}], m: 'It is highest at one of the ends. $x = -2$ gives 13 and $x = 5$ gives 10.'},
      {q: 'greatest value of $20 - 3|x - 4|$ for $5 \\le x \\le 9$', a: 17, n: [{v: 20, note: 'The corner is at $x = 4$, which is not in the domain.'}, {v: 5, note: 'That is the least value.'}], m: 'The corner at $x = 4$ is outside the domain, so the greatest value is at $x = 5$.'}],
    parts: [{kind: 'num', prompt: 'Find the {q}.', label: '', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]}
},
{id: 'ma-modcount', name: 'How many solutions a modulus equation has', subj: 'maths', topic: 'The modulus function', spec: '1.2.6', tier: 1, start: 'Q',
  why: 'A modulus is never negative. Seeing that first can save you a page of working.',
  Q: {cases: [
      {q: '|2x - 5| = -3', a: 0, n: [{v: 2, note: 'A modulus can never equal a negative number.'}, {v: 1, note: 'A modulus can never equal a negative number.'}], m: 'A modulus is never negative.'},
      {q: '|2x - 5| = 0', a: 1, n: [{v: 2, note: '$+0$ and $-0$ are the same thing.'}], m: 'Only the corner, at $x = \\frac52$.'},
      {q: '|x^2 - 4| = 3', a: 4, n: [{v: 2, note: 'The dip is reflected up to a height of 4, so a line at 3 cuts it as well.'}], m: '$x^2 = 7$ or $x^2 = 1$, with two answers each.'},
      {q: '|x^2 - 4| = 5', a: 2, n: [{v: 4, note: '$x^2 - 4 = -5$ gives $x^2 = -1$, which has no solutions.'}], m: '$x^2 = 9$ gives two. $x^2 = -1$ gives none.'},
      {q: '|x^2 - 4| = 4', a: 3, n: [{v: 4, note: '$x^2 = 0$ only gives one answer.'}, {v: 2, note: 'The line also touches the top of the reflected dip, at $x = 0$.'}], m: '$x^2 = 8$ gives two and $x^2 = 0$ gives one.'}],
    parts: [{kind: 'num', prompt: 'How many real solutions does ${q}$ have?', label: 'Solutions:', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]},
  K: {cases: [
      {q: '|x + 1| + 5 = 2', a: 0, n: [{v: 2, note: 'Get the modulus on its own first: $|x + 1| = -3$.'}], m: '$|x + 1| = -3$, which is impossible.'},
      {q: '3|x - 2| - 7 = -1', a: 2, n: [{v: 0, note: 'Get the modulus on its own first: $|x - 2| = 2$, which is fine.'}], m: '$|x - 2| = 2$, so $x = 0$ or $x = 4$.'},
      {q: '4 - |x - 3| = 6', a: 0, n: [{v: 2, note: 'The greatest value of the left side is 4.'}], m: '$|x - 3| = -2$, which is impossible.'},
      {q: '10 - 2|x + 5| = 10', a: 1, n: [{v: 2, note: 'This is the corner, so there is only one.'}], m: '$|x + 5| = 0$, so $x = -5$ only.'}],
    parts: [{kind: 'num', prompt: 'How many real solutions does ${q}$ have?', label: 'Solutions:', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]}
},
{id: 'ma-onebranch', name: 'How many branches the line crosses', subj: 'maths', topic: 'The modulus function', spec: '1.2.6', tier: 1, start: 'Q',
  why: 'You kept an answer from the wrong branch on 22 December. Compare the line with the corner and with the slope of each branch.',
  J: [{kind: 'pick', prompt: 'You want to know how many times a line crosses $y = |2x - 3|$. Which two things do you compare?', options: ['Where the line is at the corner, and its gradient against $\\pm 2$', 'The two $y$-intercepts, and whether both of them are positive', 'The line’s gradient against 3, and its $x$-intercept', 'The discriminant of each branch, and the sign of $x$'], answer: 0, why: 'Above the corner and less steep than the branches means it cuts both. The discriminant is only for quadratics.'}],
  Q: {cases: [
      {q: '|2x - 3| = 5x - 10', a: 1, n: [{v: 2, note: 'One of your two answers makes the right side negative.'}], m: 'The line is below the corner and steeper than the right branch, so it crosses only that branch, at $x = \\frac73$.'},
      {q: '|2x - 6| = x + 1', a: 2, n: [{v: 1, note: 'At the corner, $x = 3$, the line is at 4, which is above it, and it is less steep than both branches.'}], m: '$x = 7$ and $x = \\frac53$.'},
      {q: '|3x - 6| = 3x + 2', a: 1, n: [{v: 2, note: 'The line is parallel to the right branch, so it never meets it.'}], m: 'It is parallel to the right branch and crosses only the left one, at $x = \\frac23$.'},
      {q: '|2x - 6| = 3 - 2x', a: 0, n: [{v: 1, note: 'Check your value: it makes the right side negative.'}], m: 'The line is parallel to the left branch and is below the corner, so it misses both.'}],
    parts: [{kind: 'num', prompt: 'How many solutions does ${q}$ have?', label: 'Solutions:', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]},
  K: {cases: [
      {q: '$|2x - 6| = kx$', o: ['$0 < k < 2$', '$k > 0$', '$-2 < k < 2$', '$k > 2$'], y: 'The line goes through the origin. It must go above the corner $(3, 0)$, so $k > 0$, and be less steep than the right branch, so $k < 2$.'},
      {q: '$|x - 4| + 3 = kx$', o: ['$\\frac34 < k < 1$', '$0 < k < 1$', '$k > \\frac34$', '$-1 < k < 1$'], y: 'Through the origin and the corner $(4, 3)$ the gradient is $\\frac34$. It must be steeper than that and less steep than 1.'},
      {q: '$|3x + 9| = kx + 3$', o: ['$-3 < k < 1$', '$-3 < k < 3$', '$k < 1$', '$1 < k < 3$'], y: 'The line goes through $(0, 3)$. It hits the corner $(-3, 0)$ when $k = 1$, so it must be less than that. It must also be less steep than the left branch, so $k > -3$.'}],
    parts: [{kind: 'pick', prompt: 'For which values of $k$ does {q} have two distinct solutions?', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-invpoint', name: 'Using an inverse without finding it', subj: 'maths', topic: 'Composite and inverse functions', spec: '1.2.7', tier: 1, start: 'Q', replaces: ['Graph of y = f^-1(x) from y = f(x)'],
  why: 'Few people knew this on Paper 1 in 2025. The inverse swaps $x$ and $y$, so you rarely need its formula.',
  Q: {cases: [
      {q: '(2, 7)', o: ['$(7, 2)$', '$(-2, 7)$', '$(2, \\frac17)$', '$(-7, -2)$']}, {q: '(-1, 4)', o: ['$(4, -1)$', '$(1, 4)$', '$(-1, \\frac14)$', '$(-4, 1)$']}, {q: '(5, -3)', o: ['$(-3, 5)$', '$(5, 3)$', '$(3, -5)$', '$(5, -\\frac13)$']}],
    parts: [{kind: 'pick', prompt: 'The point ${q}$ is on $y = f(x)$. Which point must be on $y = f^{-1}(x)$?', options: '{o}', answer: 0, why: 'The graph is reflected in $y = x$, which swaps the coordinates.'}]},
  K: {cases: [
      {q: '$f(x) = x^3 + x$. Find $f^{-1}(10)$.', a: 2, n: [{v: 1010, note: 'That is $f(10)$. You want the $x$ that makes $f(x) = 10$.'}], m: 'Solve $x^3 + x = 10$, which gives $x = 2$.'},
      {q: '$f(x) = e^x + 2x$. Find $f^{-1}(1)$.', a: 0, n: [{v: 4.718, note: 'That is $f(1)$. You want the $x$ that makes $f(x) = 1$.'}, {v: 4.72, note: 'That is $f(1)$. You want the $x$ that makes $f(x) = 1$.'}], m: 'Solve $e^x + 2x = 1$, which gives $x = 0$.'},
      {q: '$f(x) = \\sqrt{x + 6}$ for $x \\ge -6$. Solve $f(x) = f^{-1}(x)$.', a: 3, n: [{v: -2, note: 'Check it: $f(-2) = 2$, not $-2$.'}], m: '$f$ is increasing, so the graphs meet on $y = x$. Solve $\\sqrt{x + 6} = x$.'},
      {q: '$f(x) = x^2 - 12$ for $x \\ge 0$. Solve $f(x) = f^{-1}(x)$.', a: 4, n: [{v: -3, note: '$-3$ is not in the domain.'}], m: '$f$ is increasing, so the graphs meet on $y = x$. Solve $x^2 - 12 = x$ with $x \\ge 0$.'}],
    parts: [{kind: 'num', prompt: '{q}', label: 'Answer', answer: '{a}', tol: 0.001, near: '{n}', model: '{m}'}]}
},
{id: 'ma-oneone', name: 'When an inverse exists', subj: 'maths', topic: 'Composite and inverse functions', spec: '1.2.7', tier: 1, start: 'Q', replaces: ['f has an inverse only if f is'],
  why: 'Explain why $f$ has no inverse is one mark, and only one phrase earns it.',
  Q: {cases: [{q: '$f(x) = x^2 - 6x,\\ x \\in \\mathbb{R}$'}, {q: '$f(x) = |2x - 5|,\\ x \\in \\mathbb{R}$'}, {q: '$f(x) = \\cos x,\\ 0 \\le x \\le 2\\pi$'}],
    parts: [{kind: 'type', prompt: '{q}. Explain why $f$ has no inverse.', points: [{text: 'f is not one-to-one', ways: [[['not one to one', 'not 1 to 1', "isn't one to one", 'not one one', 'not onetoone', 'not 1to1', 'not oneone', "isn't onetoone", 'many to one', 'manytoone', 'manyone', 'many one', 'two to one', 'not injective']], [['two', 'more than one', 'different', 'several'], ['same']]]}], model: '$f$ is not one-to-one.'}]},
  K: {cases: [
      {q: '$f(x) = x^2 - 6x$ for $x \\le k$', w: 'greatest', a: 3, n: [{v: 6, note: '6 is a root. The graph turns at $x = 3$.'}, {v: 0, note: '0 is a root. The graph turns at $x = 3$.'}], m: 'The turning point is at $x = 3$. Past it, $y$ values start to repeat.'},
      {q: '$f(x) = |2x - 5|$ for $x \\ge k$', w: 'least', a: 2.5, n: [{v: 5, note: 'The corner is where $2x - 5 = 0$.'}], m: 'The corner is at $x = \\frac52$.'},
      {q: '$f(x) = (x + 2)^2 + 1$ for $x \\ge k$', w: 'least', a: -2, n: [{v: 2, note: 'The bracket is 0 at $x = -2$.'}], m: 'The turning point is at $x = -2$.'}],
    parts: [{kind: 'num', prompt: '{q}. Find the {w} value of $k$ for which $f$ has an inverse.', label: '$k =$', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]}
},
{id: 'ma-rangedom', name: 'Range when the domain is restricted', subj: 'maths', topic: 'Composite and inverse functions', spec: '1.2.7', tier: 1, start: 'Q',
  why: 'The range needs both ends, and it is written with $f(x)$, never $x$. Writing it with $x$ lost marks in 2023.',
  Q: {cases: [
      {q: 'f(x) = x^2 + 4x,\\ x \\ge -2', o: ['$f(x) \\ge -4$', '$f(x) \\ge -2$', '$x \\ge -4$', '$f(x) \\ge 0$'], y: 'The turning point is at $x = -2$, where $f(x) = -4$. The range is about $f(x)$, not $x$.'},
      {q: 'f(x) = x^2 + 2x,\\ x \\ge 1', o: ['$f(x) \\ge 3$', '$f(x) \\ge -1$', '$x \\ge 3$', '$f(x) \\ge 1$'], y: 'The turning point at $x = -1$ is outside the domain, so the least value is $f(1) = 3$.'},
      {q: 'f(x) = (x - 4)^2 + 5,\\ x \\le 1', o: ['$f(x) \\ge 14$', '$f(x) \\ge 5$', '$f(x) \\le 14$', '$x \\ge 14$'], y: 'The turning point at $x = 4$ is outside the domain. The least value is $f(1) = 14$, and it goes up from there.'}],
    parts: [{kind: 'pick', prompt: '${q}$. State the range of $f$.', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {q: 'f(x) = 3 - 2e^{-x},\\ x \\ge 0', o: ['$1 \\le f(x) < 3$', '$f(x) < 3$', '$1 < f(x) \\le 3$', '$f(x) \\ge 1$'], y: '$f(0) = 1$, and it climbs towards 3 without reaching it.'},
      {q: 'f(x) = 5 + \\dfrac{4}{x + 1},\\ x \\ge 1', o: ['$5 < f(x) \\le 7$', '$f(x) > 5$', '$5 \\le f(x) \\le 7$', '$f(x) \\le 7$'], y: '$f(1) = 7$, and it falls towards 5 without reaching it.'},
      {q: 'f(x) = x^2 - 4x,\\ 0 \\le x \\le 5', o: ['$-4 \\le f(x) \\le 5$', '$0 \\le f(x) \\le 5$', '$f(x) \\ge -4$', '$-4 \\le f(x) \\le 0$'], y: 'The ends give 0 and 5, but the turning point at $x = 2$ is lower, at $-4$.'}],
    parts: [{kind: 'pick', prompt: '${q}$. State the range of $f$.', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-square', name: 'After you square both sides', subj: 'maths', topic: 'Composite and inverse functions', spec: '1.2.7', tier: 1, start: 'Q',
  why: 'Squaring can create a false answer, and leaving it in loses the last mark.',
  J: [{kind: 'pick', prompt: 'You square both sides of an equation and get two values of $x$. Why must you check them?', options: ['Squaring can create answers that do not fit the original', 'Squaring can lose answers that did fit the original', 'Square roots always have two values', 'One of the two values is always negative'], answer: 0, why: '$a = b$ and $a = -b$ both square to $a^2 = b^2$, so answers to the wrong one get in.'}],
  Q: {cases: [
      {q: '\\sqrt{x + 6} = x', o: ['$x = 3$', '$x = -2$'], a: [0], n: 1, y: 'At $x = -2$ the left side is 2 but the right side is $-2$. $\\sqrt{\\ }$ means the positive root.'},
      {q: '\\sqrt{5 - x} = x + 1', o: ['$x = 1$', '$x = -4$'], a: [0], n: 1, y: 'At $x = -4$ the left side is 3 but the right side is $-3$.'},
      {q: '\\sqrt{3x - 2} = x', o: ['$x = 1$', '$x = 2$'], a: [0, 1], n: 2, y: 'Both work: $1 = 1$ and $2 = 2$. You still have to check.'},
      {q: '\\sqrt{2x + 3} = -x', o: ['$x = -1$', '$x = 3$'], a: [0], n: 1, y: 'At $x = 3$ the right side is $-3$. This time the negative value is the one that works.'}],
    parts: [{kind: 'multi', prompt: 'Squaring both sides of ${q}$ leads to the two values below. Tap every value that is a solution.', options: '{o}', answers: '{a}', need: '{n}', why: '{y}'}]}
},
{id: 'ma-shiftin', name: 'Adding inside the bracket', subj: 'maths', topic: 'Transformations', spec: '1.2.8', tier: 1, start: 'Q', replaces: ['y = f(x + a)'],
  why: 'Inside the bracket it moves the opposite way to what the sign suggests. The word the scheme wants is translation.',
  Q: {cases: [
      {q: '$(6, 4)$', f: 'f(x + 2)', a: 4, b: 4, n: [{v: 8, note: 'Adding inside moves the graph left, so take 2 away.'}]},
      {q: '$(6, 4)$', f: 'f(x - 5)', a: 11, b: 4, n: [{v: 1, note: 'Taking away inside moves the graph right, so add 5.'}]},
      {q: '$(-1, 3)$', f: 'f(x + 4)', a: -5, b: 3, n: [{v: 3, note: 'Adding inside moves the graph left, so take 4 away.'}]},
      {q: '$(2, -7)$', f: 'f(x - 3) + 1', a: 5, b: -6, n: [{v: -1, note: 'Taking away inside moves the graph right, so add 3.'}]}],
    parts: [{kind: 'num', prompt: 'The point {q} is on $y = f(x)$. Where does it go on $y = {f}$?', label: '$x =$', answer: '{a}', tol: 0, near: '{n}'}, {kind: 'num', label: '$y =$', answer: '{b}', tol: 0}]},
  K: {cases: [
      {q: '$y = x^2$ onto $y = (x - 3)^2$', o: ['Translation by $\\begin{pmatrix}3\\\\0\\end{pmatrix}$', 'Translation by $\\begin{pmatrix}-3\\\\0\\end{pmatrix}$', 'Translation by $\\begin{pmatrix}0\\\\3\\end{pmatrix}$', 'Translation by $\\begin{pmatrix}0\\\\-3\\end{pmatrix}$'], y: 'The turning point moves from $x = 0$ to $x = 3$.'},
      {q: '$y = \\ln x$ onto $y = \\ln(x + 4)$', o: ['Translation by $\\begin{pmatrix}-4\\\\0\\end{pmatrix}$', 'Translation by $\\begin{pmatrix}4\\\\0\\end{pmatrix}$', 'Translation by $\\begin{pmatrix}0\\\\4\\end{pmatrix}$', 'Translation by $\\begin{pmatrix}0\\\\\\ln 4\\end{pmatrix}$'], y: 'The asymptote moves from $x = 0$ to $x = -4$.'},
      {q: '$y = \\ln x$ onto $y = \\ln(4x)$', o: ['Translation by $\\begin{pmatrix}0\\\\\\ln 4\\end{pmatrix}$', 'Translation by $\\begin{pmatrix}\\ln 4\\\\0\\end{pmatrix}$', 'Translation by $\\begin{pmatrix}-4\\\\0\\end{pmatrix}$', 'Translation by $\\begin{pmatrix}0\\\\4\\end{pmatrix}$'], y: '$\\ln(4x) = \\ln x + \\ln 4$, so this one is a move up.'},
      {q: '$y = x^2$ onto $y = x^2 + 8x + 19$', o: ['Translation by $\\begin{pmatrix}-4\\\\3\\end{pmatrix}$', 'Translation by $\\begin{pmatrix}4\\\\3\\end{pmatrix}$', 'Translation by $\\begin{pmatrix}-8\\\\19\\end{pmatrix}$', 'Translation by $\\begin{pmatrix}3\\\\-4\\end{pmatrix}$'], y: 'Complete the square: $(x + 4)^2 + 3$.'}],
    parts: [{kind: 'pick', prompt: 'Describe the single transformation that maps {q}.', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-scalein', name: 'Multiplying inside the bracket', subj: 'maths', topic: 'Transformations', spec: '1.2.8', tier: 1, start: 'Q', replaces: ['y = f(ax)'],
  why: '$f(2x)$ halves the $x$ values. Combined changes are where the examiners see the slips.',
  Q: {cases: [
      {q: '$(6, 4)$', f: 'f(2x)', a: 3, b: 4, n: [{v: 12, note: 'You need $2x = 6$, so $x$ is halved.'}]},
      {q: '$(6, 4)$', f: 'f\\left(\\tfrac13 x\\right)', a: 18, b: 4, n: [{v: 2, note: 'You need $\\frac13 x = 6$, so $x$ is multiplied by 3.'}]},
      {q: '$(6, 4)$', f: 'f(-x)', a: -6, b: 4, n: [{v: 6, note: 'You need $-x = 6$. It is a reflection in the $y$-axis.'}]}],
    parts: [{kind: 'num', prompt: 'The point {q} is on $y = f(x)$. Where does it go on $y = {f}$?', label: '$x =$', answer: '{a}', tol: 0, near: '{n}'}, {kind: 'num', label: '$y =$', answer: '{b}', tol: 0}]},
  K: {cases: [
      {f: 'f(2x + 4)', a: 1, b: 4, n: [{v: 5, note: 'Solve $2x + 4 = 6$. Subtract first, then halve.'}, {v: -1, note: 'Solve $2x + 4 = 6$. Subtract first, then halve.'}], m: 'Solve $2x + 4 = 6$, so $x = 1$. The $y$ value does not change.'},
      {f: '2f(x - 1)', a: 7, b: 8, n: [{v: 5, note: 'Solve $x - 1 = 6$.'}], m: 'Solve $x - 1 = 6$, so $x = 7$. Then double the $y$ value.'},
      {f: '5 - f(3x)', a: 2, b: 1, n: [{v: 18, note: 'Solve $3x = 6$.'}], m: 'Solve $3x = 6$, so $x = 2$. Then $5 - 4 = 1$.'}],
    parts: [{kind: 'num', prompt: 'The point $(6, 4)$ is on $y = f(x)$. Where does it go on $y = {f}$?', label: '$x =$', answer: '{a}', tol: 0, near: '{n}'}, {kind: 'num', label: '$y =$', answer: '{b}', tol: 0, model: '{m}'}]}
}
);
// ---------- Circles, binomial and geometric series ----------
CARDS.push(
{id: 'ma-circle', name: 'Centre and radius', subj: 'maths', topic: 'Circles', spec: '1.3.1', tier: 1, start: 'Q', replaces: ['Circle with centre (a, b) and radius r'],
  why: 'Every circle question starts here. The signs flip for the centre, and the right side is the radius squared.',
  Q: {cases: [
      {q: '(x + 3)^2 + (y - 5)^2 = 20', a: -3, b: 5, o: ['$2\\sqrt5$', '$20$', '$10$', '$4\\sqrt5$']},
      {q: '(x - 1)^2 + (y + 6)^2 = 49', a: 1, b: -6, o: ['$7$', '$49$', '$24.5$', '$\\sqrt7$']},
      {q: 'x^2 + (y + 2)^2 = 18', a: 0, b: -2, o: ['$3\\sqrt2$', '$18$', '$9$', '$2\\sqrt3$']}],
    parts: [{kind: 'num', prompt: 'A circle has equation ${q}$. State its centre and radius.', label: 'Centre, $x =$', answer: '{a}', tol: 0}, {kind: 'num', label: 'Centre, $y =$', answer: '{b}', tol: 0}, {kind: 'pick', prompt: 'Radius', options: '{o}', answer: 0, why: 'The signs flip for the centre, and you square root the right side.'}]},
  K: {cases: [
      {q: 'x^2 + y^2 - 6x + 8y = 0', a: 3, b: -4, r: 5, m: '$(x - 3)^2 + (y + 4)^2 = 9 + 16 = 25$'},
      {q: 'x^2 + y^2 + 10x - 4y + 13 = 0', a: -5, b: 2, r: 4, m: '$(x + 5)^2 + (y - 2)^2 = 25 + 4 - 13 = 16$'},
      {q: 'x^2 + y^2 - 14y + 24 = 0', a: 0, b: 7, r: 5, m: '$x^2 + (y - 7)^2 = 49 - 24 = 25$'}],
    parts: [{kind: 'num', prompt: 'A circle has equation ${q}$. State its centre and radius.', label: 'Centre, $x =$', answer: '{a}', tol: 0}, {kind: 'num', label: 'Centre, $y =$', answer: '{b}', tol: 0}, {kind: 'num', label: 'Radius', answer: '{r}', tol: 0, model: '{m}'}]}
},
{id: 'ma-semicircle', name: 'The angle in a semicircle', subj: 'maths', topic: 'Circles', spec: '1.3.1', tier: 1, start: 'J', replaces: ['The angle in a semicircle'],
  why: 'The word diameter is a hint that there is a right angle, and it works backwards too.',
  J: {cases: [
      {q: '$AB$ is a diameter of a circle and $C$ is another point on it. What does this tell you?', o: ['Angle $ACB = 90^\\circ$', 'Angle $ABC = 90^\\circ$', 'Angle $BAC = 90^\\circ$', '$AC = BC$'], y: 'The right angle is at the point that is not on the diameter.'},
      {q: '$P$, $Q$ and $R$ are on a circle and angle $PQR = 90^\\circ$. What does this tell you?', o: ['$PR$ is a diameter', '$PQ$ is a diameter', '$QR$ is a diameter', '$Q$ is the centre'], y: 'The side opposite the right angle is the diameter, so its midpoint is the centre.'}],
    parts: [{kind: 'pick', prompt: '{q}', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {q: '$A(1, 2)$ and $B(7, 10)$ are the ends of a diameter. $C$ is on the circle and $AC = 6$. Find $BC$.', a: 8, n: [{v: 11.66, note: 'The right angle is at $C$, so $AB$ is the hypotenuse.'}, {v: 4, note: 'Use Pythagoras, with the right angle at $C$.'}], m: '$AB = 10$ and angle $ACB = 90^\\circ$, so $BC = \\sqrt{100 - 36} = 8$.'},
      {q: 'Angle $PQR = 90^\\circ$, with $P(0, 0)$ and $R(8, 6)$. Find the radius of the circle through $P$, $Q$ and $R$.', a: 5, n: [{v: 10, note: 'That is the diameter.'}], m: '$PR$ is a diameter with length 10, so the radius is 5.'},
      {q: '$AB$ is a diameter of length 13. $C$ is on the circle and $BC = 5$. Find the area of triangle $ABC$.', a: 30, n: [{v: 32.5, note: 'The base and height must meet at the right angle, which is at $C$.'}, {v: 60, note: 'Remember to halve.'}], m: '$AC = 12$, and the right angle is at $C$, so the area is $\\frac12 \\times 5 \\times 12 = 30$.'}],
    parts: [{kind: 'num', prompt: '{q}', label: '', answer: '{a}', tol: 0.005, near: '{n}', model: '{m}'}]}
},
{id: 'ma-chord', name: 'The centre and a chord', subj: 'maths', topic: 'Circles', spec: '1.3.1', tier: 1, start: 'J', replaces: ['The perpendicular from the centre to a chord'],
  why: 'It makes a right-angled triangle out of the radius, half the chord and the distance to the centre.',
  J: [{kind: 'pick', prompt: '$AB$ is a chord of a circle with centre $C$. Which line helps you?', options: ['The perpendicular from $C$, because it bisects $AB$', 'The tangent at $A$, because it is parallel to $AB$', 'The line $CA$, because it is perpendicular to $AB$', 'The line $CB$, because it bisects angle $ABC$'], answer: 0, why: 'So the perpendicular bisector of any chord goes through the centre.'}],
  K: {cases: [
      {q: 'A chord is 5 from the centre of a circle of radius 13. How long is the chord?', a: 24, n: [{v: 12, note: 'That is half the chord.'}], m: '$\\sqrt{13^2 - 5^2} = 12$ is half the chord, so it is 24.'},
      {q: 'A chord of length 16 is drawn in a circle of radius 10. How far is it from the centre?', a: 6, n: [{v: 12.49, note: 'Halve the chord first.'}], m: 'Half the chord is 8, and $\\sqrt{10^2 - 8^2} = 6$.'},
      {q: 'A chord of length 8 is 3 from the centre. What is the radius?', a: 5, n: [{v: 8.54, note: 'Halve the chord first.'}], m: 'Half the chord is 4, and $\\sqrt{4^2 + 3^2} = 5$.'},
      {q: 'The centre is on the line $x = 4$. The circle cuts the $x$-axis at $x = 1$ and $x = k$. Find $k$.', a: 7, n: [{v: 4, note: 'That is the midpoint of the chord.'}], m: 'The line $x = 4$ bisects the chord, so $k$ is as far right of 4 as 1 is left of it.'}],
    parts: [{kind: 'num', prompt: '{q}', label: '', answer: '{a}', tol: 0.005, near: '{n}', model: '{m}'}]}
},
{id: 'ma-tangentrad', name: 'Tangent and radius', subj: 'maths', topic: 'Circles', spec: '1.3.1', tier: 1, start: 'Q', replaces: ['A tangent and the radius at the point of contact'],
  why: 'You never need calculus for a tangent to a circle. The radius gives you the gradient in one line.',
  J: [{kind: 'pick', prompt: 'You need the tangent to a circle at $P$. How do you find its gradient?', options: ['$-1$ divided by the gradient of the radius to $P$', 'The gradient of the radius to $P$', '$1$ divided by the gradient of the radius to $P$', 'The gradient of the line from $P$ to the origin'], answer: 0, why: 'The tangent is perpendicular to the radius at the point of contact.'}],
  Q: {cases: [
      {q: 'centre $(2, 1)$ passes through $P(5, 3)$', a: -1.5, t: '−3/2', n: [{v: 0.6667, note: 'That is the gradient of the radius.'}, {v: 1.5, note: 'You flipped it but did not change the sign.'}], m: 'The radius has gradient $\\frac23$, so the tangent has gradient $-\\frac32$.'},
      {q: 'centre $(-1, 4)$ passes through $P(3, 2)$', a: 2, t: '2', n: [{v: -0.5, note: 'That is the gradient of the radius.'}, {v: -2, note: 'You flipped it but did not change the sign.'}], m: 'The radius has gradient $-\\frac12$, so the tangent has gradient $2$.'},
      {q: 'centre $(3, -2)$ passes through $P(3, 4)$', a: 0, t: '0', n: [], m: 'The radius is vertical, so the tangent is horizontal.'}],
    parts: [{kind: 'num', prompt: 'A circle with {q}. State the gradient of the tangent at $P$.', label: '', answer: '{a}', answerText: '{t}', tol: 0.001, near: '{n}', model: '{m}'}]},
  K: {cases: [
      {q: 'A circle has radius 5. $T$ is 13 from the centre, and a tangent from $T$ touches the circle at $P$. Find $TP$.', a: 12, n: [{v: 13.93, note: 'The right angle is at $P$, so the 13 is the hypotenuse.'}, {v: 8, note: 'That is the distance from $T$ to the nearest point of the circle.'}], m: 'The right angle is at $P$: $\\sqrt{13^2 - 5^2} = 12$.'},
      {q: 'A circle has centre $(0, 0)$ and radius 6. A tangent from $T(10, 0)$ touches it at $P$. Find $TP$.', a: 8, n: [{v: 11.66, note: 'The right angle is at $P$, so the 10 is the hypotenuse.'}, {v: 4, note: 'That is the distance from $T$ to the nearest point of the circle.'}], m: 'The right angle is at $P$: $\\sqrt{10^2 - 6^2} = 8$.'},
      {q: 'The line $3x + 4y = 50$ is a tangent to a circle with centre $(0, 0)$. The point of contact is $(6, 8)$. Find the radius.', a: 10, n: [{v: 50, note: 'The radius is the distance from the centre to the point of contact.'}], m: 'The radius goes to the point of contact: $\\sqrt{6^2 + 8^2} = 10$.'}],
    parts: [{kind: 'num', prompt: '{q}', label: '', answer: '{a}', tol: 0.005, near: '{n}', model: '{m}'}]}
},
{id: 'ma-furthest', name: 'Nearest and furthest points of a circle', subj: 'maths', topic: 'Circles', spec: '1.3.1', tier: 1, start: 'Q',
  why: 'In 2022 people doubled the radius. In 2024 the two circle version was mostly blank. It is always go through the centre.',
  Q: {cases: [
      {q: '10 from the centre of a circle of radius 4. How far is it from $P$ to the furthest point of the circle?', a: 14, n: [{v: 18, note: 'You added the diameter. You are already at the centre, so add one radius.'}, {v: 6, note: 'That is the nearest point.'}], m: 'Go to the centre, then one radius more: $10 + 4$.'},
      {q: '9 from the centre of a circle of radius 2. How far is it from $P$ to the nearest point of the circle?', a: 7, n: [{v: 11, note: 'That is the furthest point.'}, {v: 5, note: 'Take away one radius, not the diameter.'}], m: 'Go towards the centre and stop one radius early: $9 - 2$.'},
      {q: '3 from the centre of a circle of radius 8, so it is inside. How far is it from $P$ to the nearest point of the circle?', a: 5, n: [{v: 11, note: 'That is the furthest point.'}], m: '$P$ is inside, so go away from the centre: $8 - 3$.'}],
    parts: [{kind: 'num', prompt: 'A point $P$ is {q}', label: '', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]},
  K: {cases: [
      {q: 'A point moves on the circle $(x - 3)^2 + (y - 4)^2 = 4$. Find its greatest distance from the origin.', a: 7, n: [{v: 9, note: 'The radius is 2, not 4.'}, {v: 5, note: 'That is the distance to the centre.'}, {v: 3, note: 'That is the least distance.'}], m: 'The centre is 5 from the origin and the radius is 2.'},
      {q: 'Two circles have radii 2 and 3, and their centres are 13 apart. Find the greatest distance between a point on one and a point on the other.', a: 18, n: [{v: 8, note: 'That is the least distance.'}, {v: 13, note: 'Add both radii.'}], m: 'Through both centres and one radius more at each end: $2 + 13 + 3$.'},
      {q: 'Two circles have radii 4 and 5, and their centres are 12 apart. Find the least distance between a point on one and a point on the other.', a: 3, n: [{v: 21, note: 'That is the greatest distance.'}], m: '$12 - 4 - 5 = 3$'}],
    parts: [{kind: 'num', prompt: '{q}', label: '', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]}
},
{id: 'ma-binfactor', name: 'Taking the number out before expanding', subj: 'maths', topic: 'Binomial expansion', spec: '1.4.6', tier: 1, start: 'Q', replaces: ['(a + bx)^n written to use the (1 + x)^n expansion'],
  why: 'The booklet only gives $(1 + x)^n$. The first mark is for making the bracket start with 1, and the power goes on the number too.',
  Q: {cases: [
      {q: '(4 + 3x)^{\\frac12}', o: ['$2\\left(1 + \\frac{3x}{4}\\right)^{\\frac12}$', '$4\\left(1 + \\frac{3x}{4}\\right)^{\\frac12}$', '$2\\left(1 + 3x\\right)^{\\frac12}$', '$2\\left(1 + \\frac{3x}{2}\\right)^{\\frac12}$'], y: 'Divide the bracket by 4, and take out $4^{\\frac12} = 2$.'},
      {q: '(8 - x)^{\\frac13}', o: ['$2\\left(1 - \\frac{x}{8}\\right)^{\\frac13}$', '$8\\left(1 - \\frac{x}{8}\\right)^{\\frac13}$', '$2\\left(1 - \\frac{x}{2}\\right)^{\\frac13}$', '$2\\left(1 - x\\right)^{\\frac13}$'], y: 'Divide the bracket by 8, and take out $8^{\\frac13} = 2$.'},
      {q: '(2 + 5x)^{-3}', o: ['$\\frac18\\left(1 + \\frac{5x}{2}\\right)^{-3}$', '$2\\left(1 + \\frac{5x}{2}\\right)^{-3}$', '$8\\left(1 + \\frac{5x}{2}\\right)^{-3}$', '$\\frac18\\left(1 + 5x\\right)^{-3}$'], y: 'Divide the bracket by 2, and take out $2^{-3} = \\frac18$.'}],
    parts: [{kind: 'pick', prompt: 'You need to expand ${q}$. What do you write first?', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {q: '\\dfrac{1}{(5 - 2x)^2}', a: 0.04, t: '1/25', n: [{v: 25, note: 'The power is $-2$, so it is $5^{-2}$.'}, {v: 0.2, note: 'The power goes on the 5 as well.'}], m: '$(5 - 2x)^{-2} = 5^{-2}\\left(1 - \\frac{2x}{5}\\right)^{-2}$'},
      {q: '(16 + x)^{\\frac34}', a: 8, t: '8', n: [{v: 16, note: 'The power goes on the 16 as well.'}, {v: 12, note: '$16^{\\frac34}$ is the fourth root cubed, not $16 \\times \\frac34$.'}], m: '$16^{\\frac34} = 2^3 = 8$'},
      {q: '\\dfrac{6}{\\sqrt{9 + 4x}}', a: 2, t: '2', n: [{v: 6, note: 'There is a $9^{-\\frac12}$ to come out as well.'}, {v: 18, note: 'The power is $-\\frac12$, so divide by 3.'}], m: '$6 \\times 9^{-\\frac12} = 6 \\times \\frac13 = 2$'}],
    parts: [{kind: 'num', prompt: 'Write ${q}$ as a number times a bracket that starts with 1. What is the number?', label: '', answer: '{a}', answerText: '{t}', tol: 0.0005, near: '{n}', model: '{m}'}]}
},
{id: 'ma-binvalid', name: 'Where a binomial expansion is valid', subj: 'maths', topic: 'Binomial expansion', spec: '1.4.6', tier: 1, start: 'Q', replaces: ['(a + bx)^n with n not a positive integer is valid for'],
  why: 'One mark on its own. “Very few correct” in 2021. The whole term after the 1 has to be between $-1$ and 1.',
  Q: {cases: [
      {q: '(4 + 3x)^{\\frac12}', a: 1.33333, t: '4/3', n: [{v: 0.75, note: 'Upside down. $\\left|\\frac{3x}{4}\\right| < 1$ gives $|x| < \\frac43$.'}, {v: 0.33333, note: 'You need the bracket to start with 1 first.'}], m: '$\\left|\\frac{3x}{4}\\right| < 1$'},
      {q: '(1 - 2x)^{-1}', a: 0.5, t: '1/2', n: [{v: 2, note: 'Upside down. $|2x| < 1$ gives $|x| < \\frac12$.'}], m: '$|2x| < 1$'},
      {q: '(3 + x)^{-2}', a: 3, t: '3', n: [{v: 1, note: 'You need the bracket to start with 1 first: $\\left|\\frac x3\\right| < 1$.'}, {v: 0.33333, note: 'Upside down. $\\left|\\frac x3\\right| < 1$ gives $|x| < 3$.'}], m: '$\\left|\\frac x3\\right| < 1$'},
      {q: '(9 - 4x)^{\\frac12}', a: 2.25, t: '9/4', n: [{v: 0.44444, note: 'Upside down. $\\left|\\frac{4x}{9}\\right| < 1$ gives $|x| < \\frac94$.'}], m: '$\\left|\\frac{4x}{9}\\right| < 1$'}],
    parts: [{kind: 'num', prompt: 'The expansion of ${q}$ is valid for $|x| < k$. State $k$.', label: '$k =$', answer: '{a}', answerText: '{t}', tol: 0.004, near: '{n}', model: '{m}'}]},
  K: {cases: [
      {q: '\\dfrac{1}{1 + 2x} + \\dfrac{3}{1 - x}', a: 0.5, t: '1/2', n: [{v: 1, note: 'That is only valid for the second part. Both have to work.'}], m: '$|x| < \\frac12$ and $|x| < 1$ must both hold, so take the smaller.'},
      {q: '\\sqrt{\\dfrac{1 + 4x}{1 - x}}', a: 0.25, t: '1/4', n: [{v: 1, note: 'That is only valid for the denominator. Both have to work.'}, {v: 4, note: 'Upside down. $|4x| < 1$.'}], m: '$|x| < \\frac14$ and $|x| < 1$ must both hold, so take the smaller.'},
      {q: '\\dfrac{5}{2 + x} + \\dfrac{1}{3 - x}', a: 2, t: '2', n: [{v: 3, note: 'That is only valid for the second part. Both have to work.'}], m: '$|x| < 2$ and $|x| < 3$ must both hold, so take the smaller.'}],
    parts: [{kind: 'num', prompt: 'The expansion of ${q}$ is valid for $|x| < k$. State the greatest value of $k$.', label: '$k =$', answer: '{a}', answerText: '{t}', tol: 0.001, near: '{n}', model: '{m}'}]}
},
{id: 'ma-binapprox', name: 'Choosing x for a hence approximation', subj: 'maths', topic: 'Binomial expansion', spec: '1.4.6', tier: 1, start: 'Q',
  why: 'You find $x$ by matching the bracket to the number, then check it is in the valid range. In 2019 few knew the smallest $x$ is the most accurate.',
  Q: {cases: [
      {q: '(4 + x)^{\\frac12}', w: '\\sqrt5', a: 1, n: [{v: 5, note: 'Solve $4 + x = 5$.'}]},
      {q: '(1 - 2x)^{\\frac12}', w: '\\sqrt{0.98}', a: 0.01, n: [{v: 0.02, note: 'Solve $1 - 2x = 0.98$.'}, {v: 0.98, note: 'Solve $1 - 2x = 0.98$.'}]},
      {q: '(9 + x)^{\\frac12}', w: '\\sqrt{8.9}', a: -0.1, n: [{v: 0.1, note: 'Solve $9 + x = 8.9$. It is negative.'}]},
      {q: '(8 + 3x)^{\\frac13}', w: '\\sqrt[3]{8.6}', a: 0.2, n: [{v: 0.6, note: 'Solve $8 + 3x = 8.6$.'}]}],
    parts: [{kind: 'num', prompt: 'You have expanded ${q}$. What value of $x$ do you use to estimate ${w}$?', label: '$x =$', answer: '{a}', tol: 0.0001, near: '{n}'}]},
  K: {cases: [
      {q: 'The expansion of $(4 + x)^{\\frac12}$ is used with $x = 5$ to estimate 3. Why is this not suitable?', o: ['The expansion is only valid for $|x| < 4$', 'The expansion has not used enough terms', '$x$ has to be less than 1 for any expansion', '$x$ has to be a negative number here'], y: 'At $x = 5$ the terms do not get smaller, so extra terms do not help.'},
      {q: '$x = -14$, $x = -3.5$ and $x = 2$ could all be put into $(16 + x)^{\\frac12}$ to estimate $\\sqrt2$. Which gives the most accurate estimate?', o: ['$x = 2$, because it is closest to 0', '$x = -14$, because $16 - 14 = 2$', '$x = -3.5$, because it is in the middle', 'They are all equally accurate'], y: 'The closer $x$ is to 0, the smaller the terms you left out. $\\sqrt{18} = 3\\sqrt2$, so $x = 2$ does give $\\sqrt2$.'},
      {q: 'The expansion of $(1 - 9x)^{\\frac12}$ is used with $x = -\\frac29$ to estimate $\\sqrt3$. Why is this not suitable?', o: ['The expansion is only valid for $|x| < \\frac19$', 'The value of $x$ must not be negative', 'The value of $x$ must not be a fraction', 'The expansion is only valid for $|x| < 9$'], y: '$\\frac29$ is bigger than $\\frac19$. Say the range and compare. Finding that the answers do not match does not score.'}],
    parts: [{kind: 'pick', prompt: '{q}', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-ratioeq', name: 'Three terms of a geometric sequence', subj: 'maths', topic: 'Geometric series', spec: '1.4.4', tier: 1, start: 'Q', replaces: ['Common ratio from consecutive terms'],
  why: 'Three terms in $k$ is the usual opening. The ratio is the same both times, and that gives you the equation.',
  Q: {cases: [
      {q: '$k - 4$, $k$ and $2k + 3$', o: ['$\\dfrac{k}{k - 4} = \\dfrac{2k + 3}{k}$', '$\\dfrac{k - 4}{k} = \\dfrac{2k + 3}{k}$', '$k - (k - 4) = (2k + 3) - k$', '$\\dfrac{k}{k - 4} = \\dfrac{k}{2k + 3}$']},
      {q: '$3k$, $k + 6$ and $k$', o: ['$\\dfrac{k + 6}{3k} = \\dfrac{k}{k + 6}$', '$\\dfrac{3k}{k + 6} = \\dfrac{k}{k + 6}$', '$(k + 6) - 3k = k - (k + 6)$', '$\\dfrac{k + 6}{3k} = \\dfrac{k + 6}{k}$']},
      {q: '$\\cos\\theta$, $\\sin\\theta$ and $5$', o: ['$\\dfrac{\\sin\\theta}{\\cos\\theta} = \\dfrac{5}{\\sin\\theta}$', '$\\dfrac{\\cos\\theta}{\\sin\\theta} = \\dfrac{5}{\\sin\\theta}$', '$\\sin\\theta - \\cos\\theta = 5 - \\sin\\theta$', '$\\dfrac{\\sin\\theta}{\\cos\\theta} = \\dfrac{\\sin\\theta}{5}$']}],
    parts: [{kind: 'pick', prompt: '{q} are consecutive terms of a geometric sequence. Which equation do you write?', options: '{o}', answer: 0, why: 'Second over first equals third over second. Subtracting is for arithmetic sequences.'}]},
  K: {cases: [
      {q: '$x$, 6 and 9', w: 'x', a: 4, n: [{v: 3, note: 'That is arithmetic. Here you divide.'}], m: '$\\frac6x = \\frac96$, so $x = 4$.'},
      {q: '3, $x$ and 12, with $x > 0$,', w: 'x', a: 6, n: [{v: 7.5, note: 'That is arithmetic. Here you divide.'}], m: '$\\frac x3 = \\frac{12}{x}$, so $x^2 = 36$.'},
      {q: '20, $-10$ and $x$', w: 'x', a: 5, n: [{v: -5, note: 'The ratio is negative, so the signs take turns.'}, {v: -40, note: 'That is arithmetic. Here you divide.'}], m: 'The ratio is $-\\frac12$, and $-10 \\times -\\frac12 = 5$.'}],
    parts: [{kind: 'num', prompt: '{q} are consecutive terms of a geometric sequence. Find $x$.', label: '$x =$', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]}
},
{id: 'ma-suminf', name: 'When a sum to infinity exists', subj: 'maths', topic: 'Geometric series', spec: '1.4.4', tier: 1, start: 'Q',
  why: 'Explain why the sum to infinity exists is one mark for one statement. $r < 1$ on its own does not get it.',
  J: [{kind: 'multi', prompt: 'Which of these common ratios give a series with a sum to infinity? Tap every one.', need: 3, options: ['$0.9$', '$-0.8$', '$\\frac13$', '$-1$', '$1.02$', '$-\\frac32$'], answers: [0, 1, 2], why: '$r$ has to be strictly between $-1$ and 1. $-\\frac32$ is less than 1, but the terms still grow.'}],
  Q: {cases: [
      {q: '$r = 0.8$', o: ['$|0.8| < 1$', '$0.8 < 1$', '$0.8 > 0$', 'The terms are positive'], y: 'It must say $|r| < 1$, which is the same as $-1 < r < 1$. $r < 1$ on its own would let in $-5$.'},
      {q: '$r = -\\frac23$', o: ['$\\left|-\\frac23\\right| < 1$', '$-\\frac23 < 1$', '$-\\frac23 < 0$', 'The terms change sign'], y: 'The size of $r$ is what matters, not its sign.'}],
    parts: [{kind: 'pick', prompt: 'A geometric series has {q}. Which statement explains why its sum to infinity exists?', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {q: '2x', o: ['$-\\frac12 < x < \\frac12$', '$x < \\frac12$', '$-1 < x < 1$', '$-2 < x < 2$'], y: '$|2x| < 1$.'},
      {q: 'x - 3', o: ['$2 < x < 4$', '$x < 4$', '$-1 < x < 1$', '$-4 < x < -2$'], y: '$-1 < x - 3 < 1$, then add 3.'},
      {q: '\\dfrac{3}{x}', o: ['$x < -3$ or $x > 3$', '$-3 < x < 3$', '$x > 3$', '$-\\frac13 < x < \\frac13$'], y: '$\\left|\\frac3x\\right| < 1$ means $|x| > 3$.'}],
    parts: [{kind: 'pick', prompt: 'A geometric series has common ratio ${q}$. For which values of $x$ does its sum to infinity exist?', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-roundup', name: 'Turning n > 24.3 into an answer', subj: 'maths', topic: 'Geometric series', spec: '1.4.4', tier: 1, start: 'Q',
  why: 'The answer has to fit the story. In 2021 the scheme wanted Year 17, not 15.3 and not 16.',
  Q: {cases: [
      {q: 'You need the first year when the total passes a target, and you get $n > 24.3$.', a: 25, n: [{v: 24, note: 'At 24 the target has not been passed yet.'}], m: 'The first whole number above 24.3.'},
      {q: 'You need the greatest number of rows that can be made, and you get $n < 15.9$.', a: 15, n: [{v: 16, note: '16 breaks the inequality, however close 15.9 is.'}], m: 'The last whole number below 15.9.'},
      {q: 'You need the fewest payments that clear a debt, and you get $n \\ge 7.02$.', a: 8, n: [{v: 7, note: 'Seven payments leave a little bit owing.'}], m: 'The first whole number above 7.02.'}],
    parts: [{kind: 'num', prompt: '{q} What do you write?', label: '$n =$', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]},
  K: {cases: [
      {q: 'The $n$th term of a sequence is $20 \\times 1.5^{n-1}$. Find the first $n$ for which the term is more than 1000.', a: 11, n: [{v: 10, note: '$n - 1 > 9.65$. Add the 1 back before you round.'}], m: '$n - 1 > \\dfrac{\\ln 50}{\\ln 1.5} = 9.65$, so $n > 10.65$ and $n = 11$.'},
      {q: 'A salary is £30 000 in Year 1 and goes up by 4% each year. In which year is it first more than £40 000?', a: 9, n: [{v: 8, note: 'Year 1 uses the power 0, so Year $n$ uses $n - 1$.'}], m: '$1.04^{n-1} > \\frac43$ gives $n - 1 > 7.33$, so $n > 8.33$ and it is Year 9.'},
      {q: 'A model is $V = 500 \\times 1.1^t$, where $t$ is the number of years after the start of 2020. In which year does $V$ pass 1000?', a: 2027, n: [{v: 2028, note: '7.27 years after the start of 2020 is still during 2027.'}], m: '$t = \\dfrac{\\ln 2}{\\ln 1.1} = 7.27$, which is during 2027.'}],
    parts: [{kind: 'num', prompt: '{q}', label: '', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]}
}
);

}

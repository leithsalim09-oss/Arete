{
// ---------- Trigonometry ----------
CARDS.push(
{id: 'ma-obtuse', name: 'The second angle from the sine rule', subj: 'maths', topic: 'Sine and cosine rules', spec: '1.5.0', tier: 1, start: 'K', replaces: ['Sine rule second angle: if sin B = k gives B = θ, the obtuse solution is'],
  why: 'Your calculator only ever gives the acute angle. The question says obtuse because it wants the other one.',
  K: {cases: [
      {q: '$A = 30^\\circ$, $a = 6$, $b = 10$', a: 2, n: [{v: 1, note: 'Try the obtuse angle as well: $123.6 + 30$ is less than 180.'}], m: '$\\sin B = \\frac56$, so $B = 56.4^\\circ$ or $123.6^\\circ$. Both leave room for a third angle.'},
      {q: '$A = 30^\\circ$, $a = 12$, $b = 10$', a: 1, n: [{v: 2, note: 'The obtuse one is $155.4^\\circ$, and adding $30^\\circ$ goes past 180.'}], m: '$\\sin B = \\frac{5}{12}$, so $B = 24.6^\\circ$ or $155.4^\\circ$. The second is too big.'},
      {q: '$A = 30^\\circ$, $a = 4$, $b = 10$', a: 0, n: [{v: 1, note: 'Work out $\\sin B$. It is more than 1.'}, {v: 2, note: 'Work out $\\sin B$. It is more than 1.'}], m: '$\\sin B = \\frac54$, which is impossible.'}],
    parts: [{kind: 'num', prompt: 'How many different triangles have {q}?', label: 'Triangles:', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]}
},
{id: 'ma-period', name: 'Period of a trig model', subj: 'maths', topic: 'Trig graphs', spec: '1.5.2', tier: 1, start: 'K', replaces: ['Period of sin x and cos x', 'Period of tan x'],
  why: 'How long is one cycle, and when is the next high tide, both come from the number in front of $t$.',
  K: {cases: [
      {q: '$H = 5 + 3\\sin\\left(\\frac{\\pi t}{6}\\right)$. Find the first time after $t = 0$ when $H$ is greatest.', a: 3, n: [{v: 12, note: 'That is a full cycle. Sine is greatest a quarter of the way through.'}, {v: 6, note: 'That is half a cycle, where sine is back at 0.'}], m: 'Sine is first 1 at $\\frac{\\pi}{2}$, so $\\frac{\\pi t}{6} = \\frac{\\pi}{2}$ and $t = 3$.'},
      {q: '$H = 12 - 10\\cos\\left(\\frac{\\pi t}{15}\\right)$. Find the first time after $t = 0$ when $H$ is greatest.', a: 15, n: [{v: 30, note: 'That is a full cycle. You want $\\cos = -1$, which is halfway.'}, {v: 7.5, note: 'At a quarter of a cycle cosine is 0. You want $-1$.'}], m: 'You want $\\cos = -1$, so $\\frac{\\pi t}{15} = \\pi$ and $t = 15$.'},
      {q: 'High tides are 12.5 hours apart, and the depth is modelled by $D = a + b\\cos(kt)$ in radians. Find $k$.', a: 0.503, n: [{v: 0.25133, note: 'One full cycle is $2\\pi$, not $\\pi$.'}, {v: 28.8, note: 'The model is in radians.'}], m: '$k = 2\\pi \\div 12.5 = 0.503$'}],
    parts: [{kind: 'num', prompt: '{q}', label: '', answer: '{a}', tol: 0.001, near: '{n}', model: '{m}'}]}
},
{id: 'ma-nosol', name: 'Rejecting a value of sine or cosine', subj: 'maths', topic: 'Trig graphs', spec: '1.5.2', tier: 1, start: 'K',
  why: 'A quadratic in $\\sin x$ often gives one impossible value. You need to say why it goes, not just cross it out.',
  K: {cases: [
      {q: '(\\sin x - 2)(2\\sin x - 1) = 0', a: 2, n: [{v: 4, note: '$\\sin x = 2$ is impossible.'}, {v: 1, note: '$\\sin x = \\frac12$ has two solutions in one turn.'}], m: '$\\sin x = 2$ gives none and $\\sin x = \\frac12$ gives two.'},
      {q: '(\\tan x - 4)(\\tan x + 1) = 0', a: 4, n: [{v: 2, note: 'Tangent can be more than 1, so both parts have solutions.'}], m: 'Tangent can be anything, so each part gives two.'},
      {q: '(3\\cos x - 1)(\\cos x + 1) = 0', a: 3, n: [{v: 4, note: '$\\cos x = -1$ only happens once in a turn.'}, {v: 2, note: '$\\cos x = -1$ does have a solution.'}], m: '$\\cos x = \\frac13$ gives two and $\\cos x = -1$ gives one.'}],
    parts: [{kind: 'num', prompt: 'How many solutions does ${q}$ have for $0 \\le x \\lt 360^\\circ$?', label: 'Solutions:', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]}
},
{id: 'ma-pyth2', name: 'The two identities with sec and cosec', subj: 'maths', topic: 'Trig identities', spec: '1.5.4', tier: 1, start: 'K', replaces: ['sec^2 A', 'cosec^2 A'],
  why: 'Not in the booklet. An equation with $\\sec^2$ and $\\tan$ is a quadratic in disguise once you swap.',
  K: {cases: [
      {q: '$\\sec\\theta = 3$', w: '\\tan^2\\theta', a: 8, n: [{v: 10, note: '$\\tan^2$ is $\\sec^2$ take away 1.'}, {v: 2, note: 'Square the 3 first.'}], m: '$3^2 - 1 = 8$'},
      {q: '$\\cot\\theta = 2$', w: '\\operatorname{cosec}^2\\theta', a: 5, n: [{v: 3, note: '$\\operatorname{cosec}^2$ is $\\cot^2$ add 1.'}], m: '$2^2 + 1 = 5$'},
      {q: '$\\tan\\theta = \\frac12$', w: '\\sec^2\\theta', a: 1.25, n: [{v: 0.75, note: '$\\sec^2$ is $\\tan^2$ add 1.'}, {v: 1.5, note: 'Square the $\\frac12$ first.'}], m: '$\\frac14 + 1 = \\frac54$'}],
    parts: [{kind: 'num', prompt: '{q}. Find the value of ${w}$.', label: '${w} =$', answer: '{a}', tol: 0.001, near: '{n}', model: '{m}'}]}
},
{id: 'ma-sincos', name: 'Turning sin times cos into one term', subj: 'maths', topic: 'Double angle formulae', spec: '1.5.5', tier: 1, start: 'K', replaces: ['sin 2A'],
  why: 'You cannot read a greatest value or integrate easily until $\\sin x\\cos x$ is a single sine.',
  K: {cases: [
      {q: 'State the greatest value of $\\sin x\\cos x$.', a: 0.5, n: [{v: 1, note: '$\\sin x$ and $\\cos x$ are never both 1 at once. Write it as $\\frac12\\sin 2x$.'}], m: '$\\frac12\\sin 2x$ has greatest value $\\frac12$.'},
      {q: 'State the greatest value of $6\\sin x\\cos x$.', a: 3, n: [{v: 6, note: '$\\sin x$ and $\\cos x$ are never both 1 at once. Write it as $3\\sin 2x$.'}], m: '$3\\sin 2x$ has greatest value 3.'},
      {q: '$A$ is acute and $\\sin A = \\frac35$. Find $\\sin 2A$.', a: 0.96, n: [{v: 1.2, note: 'That is $2\\sin A$. Sine can never be more than 1.'}, {v: 0.48, note: 'There is a 2 in front.'}], m: '$2 \\times \\frac35 \\times \\frac45 = \\frac{24}{25}$'}],
    parts: [{kind: 'num', prompt: '{q}', label: '', answer: '{a}', tol: 0.001, near: '{n}', model: '{m}'}]}
},
{id: 'ma-power', name: 'Swapping a square for a double angle', subj: 'maths', topic: 'Double angle formulae', spec: '1.5.5', tier: 1, start: 'K', replaces: ['cos^2 A in terms of cos 2A', 'sin^2 A in terms of cos 2A', '∫ cos^2 x dx', '∫ sin^2 x dx'],
  why: 'You need this every time you integrate $\\sin^2$ or $\\cos^2$. One has a plus and the other a minus.',
  K: {cases: [
      {q: '3 + 4\\sin^2 x', a: 5, b: -2, m: '$3 + 2(1 - \\cos 2x) = 5 - 2\\cos 2x$'},
      {q: '6\\cos^2 x - 1', a: 2, b: 3, m: '$3(1 + \\cos 2x) - 1 = 2 + 3\\cos 2x$'},
      {q: '5\\sin^2 x + \\cos^2 x', a: 3, b: -2, m: '$\\frac52(1 - \\cos 2x) + \\frac12(1 + \\cos 2x) = 3 - 2\\cos 2x$'}],
    parts: [{kind: 'num', prompt: 'Write ${q}$ in the form $p + q\\cos 2x$.', label: '$p =$', answer: '{a}', tol: 0}, {kind: 'num', label: '$q =$', answer: '{b}', tol: 0, model: '{m}'}]}
},
{id: 'ma-rform', name: 'Finding R and α', subj: 'maths', topic: 'Harmonic form', spec: '1.5.5', tier: 1, start: 'K', replaces: ['a cos θ + b sin θ = R cos(θ - α): R and tan α', 'a sin θ + b cos θ = R sin(θ + α): R and tan α'],
  why: 'Usually three marks at the start of a long question, and everything after depends on it.',
  K: {cases: [
      {q: '\\sqrt3\\sin\\theta + \\cos\\theta = R\\sin(\\theta + \\alpha)', a: 2, b: 30, n: [{v: 60, note: 'Upside down. $R\\sin\\alpha = 1$ and $R\\cos\\alpha = \\sqrt3$.'}], m: '$R = \\sqrt{3 + 1} = 2$ and $\\tan\\alpha = \\frac{1}{\\sqrt3}$.'},
      {q: '\\cos\\theta - \\sqrt3\\sin\\theta = R\\cos(\\theta + \\alpha)', a: 2, b: 60, n: [{v: 30, note: 'Upside down. $R\\sin\\alpha = \\sqrt3$ and $R\\cos\\alpha = 1$.'}], m: '$R = \\sqrt{1 + 3} = 2$ and $\\tan\\alpha = \\sqrt3$.'},
      {q: '7\\cos\\theta + 24\\sin\\theta = R\\cos(\\theta - \\alpha)', a: 25, b: 73.74, n: [{v: 16.26, note: 'Upside down. $R\\sin\\alpha = 24$ and $R\\cos\\alpha = 7$.'}, {v: 16.3, note: 'Upside down. $R\\sin\\alpha = 24$ and $R\\cos\\alpha = 7$.'}], m: '$R = \\sqrt{49 + 576} = 25$ and $\\tan\\alpha = \\frac{24}{7}$.'}],
    parts: [{kind: 'num', prompt: '${q}$, where $R > 0$ and $\\alpha$ is acute. Give $\\alpha$ in degrees to 1 decimal place.', label: '$R =$', answer: '{a}', tol: 0}, {kind: 'num', label: '$\\alpha =$', unit: '°', answer: '{b}', tol: 0.051, near: '{n}', model: '{m}'}]}
},
{id: 'ma-rwhere', name: 'Where the greatest value happens', subj: 'maths', topic: 'Harmonic form', spec: '1.5.5', tier: 1, start: 'K', replaces: ['Maximum and minimum of R cos(θ - α)'],
  why: 'And the smallest positive value of $\\theta$ at which it occurs. Set the whole bracket to the angle that gives 1 or $-1$.',
  K: {cases: [
      {q: '$17\\cos(\\theta + 28.1^\\circ)$ is greatest', a: 331.9, n: [{v: -28.1, note: 'It has to be positive, so set the bracket to $360^\\circ$.'}, {v: 28.1, note: 'That makes the bracket $56.2^\\circ$.'}], m: '$\\theta + 28.1 = 0$ gives a negative answer, so use $\\theta + 28.1 = 360$.'},
      {q: '$\\dfrac{20}{9 + 4\\cos(\\theta - 40^\\circ)}$ is greatest', a: 220, n: [{v: 40, note: 'That makes the denominator greatest, so the fraction is least.'}], m: 'You want the least denominator, so $\\cos = -1$ and $\\theta - 40 = 180$.'},
      {q: '$6 - 2\\sin(\\theta + 30^\\circ)$ is greatest', a: 240, n: [{v: 60, note: 'That is where it is least. You are taking the sine away.'}], m: 'You want $\\sin = -1$, so $\\theta + 30 = 270$.'}],
    parts: [{kind: 'num', prompt: 'Find the smallest positive value of $\\theta$ for which {q}.', label: '$\\theta =$', unit: '°', answer: '{a}', tol: 0.01, near: '{n}', model: '{m}'}]}
},
{id: 'ma-radmode', name: 'Radians or degrees', subj: 'maths', topic: 'Solving trig equations', spec: '1.5.6', tier: 1, start: 'K',
  why: 'If the range has $\\pi$ in it, the answer is in radians. Check the calculator before you start.',
  K: {cases: [
      {q: 'Solve $\\cos 2x = 0.3$ for $0 \\le x \\le \\frac\\pi2$. Give your answer in radians to 3 significant figures.', a: 0.633, n: [{v: 36.27, note: 'That is in degrees.'}, {v: 36.3, note: 'That is in degrees.'}, {v: 1.27, note: 'That is $2x$. Halve it.'}], m: '$2x = 1.266$ in radians.'},
      {q: 'Solve $\\tan x = 3$ for $0 \\le x \\le \\frac\\pi2$. Give your answer in radians to 3 significant figures.', a: 1.249, n: [{v: 71.57, note: 'That is in degrees.'}, {v: 71.6, note: 'That is in degrees.'}], m: '$\\tan^{-1} 3 = 1.249$ in radians, so 1.25.'},
      {q: 'Solve $\\sin x = 0.6$ for $\\frac\\pi2 \\le x \\le \\pi$. Give your answer in radians to 3 significant figures.', a: 2.498, n: [{v: 0.644, note: 'That is less than $\\frac\\pi2$. Take it away from $\\pi$.'}, {v: 143.13, note: 'That is in degrees.'}, {v: 143, note: 'That is in degrees.'}], m: '$\\pi - 0.644 = 2.498$, so 2.50.'}],
    parts: [{kind: 'num', prompt: '{q}', label: '', answer: '{a}', tol: 0.0021, near: '{n}', model: '{m}'}]}
}
);
// ---------- Exponentials and logs ----------
CARDS.push(
{id: 'ma-expgraph', name: 'Intercept and asymptote of an exponential', subj: 'maths', topic: 'Exponential graphs', spec: '1.6.0', tier: 1, start: 'K', replaces: ['y = a^x with a > 0: y-intercept and asymptote'],
  why: 'Two easy marks on a sketch. The wrong asymptote was the main slip on the 2025 exponential sketch.',
  K: {cases: [
      {q: '$y = a + be^{-x}$ has asymptote $y = 6$ and crosses the $y$-axis at 2', a: 6, b: -4, m: 'The asymptote gives $a = 6$. At $x = 0$, $6 + b = 2$.'},
      {q: '$y = a + be^{x}$ has asymptote $y = -3$ and crosses the $y$-axis at 4', a: -3, b: 7, m: 'The asymptote gives $a = -3$. At $x = 0$, $-3 + b = 4$.'},
      {q: '$T = a + be^{-kt}$ starts at 25 and tends to 10', a: 10, b: 15, m: 'The long-run value gives $a = 10$. At $t = 0$, $10 + b = 25$.'}],
    parts: [{kind: 'num', prompt: '{q}. Find $a$ and $b$.', label: '$a =$', answer: '{a}', tol: 0}, {kind: 'num', label: '$b =$', answer: '{b}', tol: 0, model: '{m}'}]}
},
{id: 'ma-expneg', name: 'When an exponential equation has no solution', subj: 'maths', topic: 'Exponential equations', spec: '1.6.4', tier: 1, start: 'K',
  why: 'One root of the hidden quadratic is usually negative. You have to reject it with a reason.',
  K: {cases: [
      {q: '(e^x - 2)(e^x + 5) = 0', a: 1, n: [{v: 2, note: '$e^x = -5$ is impossible.'}], m: '$x = \\ln 2$ only.'},
      {q: '(e^x - 1)(e^x - 4) = 0', a: 2, n: [{v: 1, note: '$e^x = 1$ is fine. It gives $x = 0$.'}], m: '$x = 0$ and $x = \\ln 4$.'},
      {q: '3e^{2x} + e^x = 0', a: 0, n: [{v: 1, note: '$e^x = 0$ is impossible and so is $e^x = -\\frac13$.'}, {v: 2, note: '$e^x = 0$ is impossible and so is $e^x = -\\frac13$.'}], m: 'Two positive terms cannot add to 0.'},
      {q: 'e^{2x} - 9 = 0', a: 1, n: [{v: 2, note: '$e^x = -3$ is impossible.'}], m: '$e^x = 3$ only, so $x = \\ln 3$.'}],
    parts: [{kind: 'num', prompt: 'How many real solutions does ${q}$ have?', label: 'Solutions:', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]}
},
{id: 'ma-logaxes', name: 'Which log graph goes with which model', subj: 'maths', topic: 'Log graphs', spec: '1.6.5', tier: 1, start: 'K', replaces: ['y = ax^n as a straight line', 'y = ax^n: plot log y against log x. Gradient and intercept', 'y = kb^x as a straight line', 'y = kb^x: plot log y against x. Gradient and intercept'],
  why: 'Look at the horizontal axis. If $x$ was logged, $x$ was the base. If it was not, $x$ was the power.',
  K: {cases: [
      {q: 'y = 5x^3', w: '$\\log_{10} y$ against $\\log_{10} x$', a: 3, b: 0.699, n: [{v: 5, note: 'The intercept is $\\log_{10} 5$.'}], m: '$\\log_{10} y = \\log_{10} 5 + 3\\log_{10} x$'},
      {q: 'y = 20 \\times 10^{0.4x}', w: '$\\log_{10} y$ against $x$', a: 0.4, b: 1.30, n: [{v: 20, note: 'The intercept is $\\log_{10} 20$.'}], m: '$\\log_{10} y = \\log_{10} 20 + 0.4x$'},
      {q: 'y = 100x^{-2}', w: '$\\log_{10} y$ against $\\log_{10} x$', a: -2, b: 2, n: [{v: 100, note: 'The intercept is $\\log_{10} 100$.'}], m: '$\\log_{10} y = \\log_{10} 100 - 2\\log_{10} x$'}],
    parts: [{kind: 'num', prompt: '${q}$ is plotted as {w}. State the gradient, and the vertical intercept to 3 significant figures.', label: 'Gradient', answer: '{a}', tol: 0.0001}, {kind: 'num', label: 'Intercept', answer: '{b}', tol: 0.005, near: '{n}', model: '{m}'}]}
},
{id: 'ma-logread', name: 'Undoing the log', subj: 'maths', topic: 'Log graphs', spec: '1.6.5', tier: 1, start: 'K',
  why: 'In 2023 people read off $\\log V = 3$ and wrote $V = 3$. In 2024 they used base $e$ when the axis said base 10.',
  K: {cases: [
      {q: '\\log_{10} V = 3 - 0.021t', f: 'V = ab^t', a: 1000, b: 0.953, n: [{v: -0.021, note: 'That is $\\log_{10} b$. Undo the log.'}, {v: 0.979, note: 'The base is 10, not $e$.'}], m: '$a = 10^3$ and $b = 10^{-0.021} = 0.953$'},
      {q: '\\log_{10} P = 2 + 0.3t', f: 'P = ab^t', a: 100, b: 2.00, n: [{v: 0.3, note: 'That is $\\log_{10} b$. Undo the log.'}, {v: 1.35, note: 'The base is 10, not $e$.'}], m: '$a = 10^2$ and $b = 10^{0.3} = 2.00$'},
      {q: '\\log_{10} y = 1 + 2.4\\log_{10} x', f: 'y = ax^b', a: 10, b: 2.4, n: [{v: 251.19, note: 'The gradient is the power itself when both axes are logs.'}, {v: 251, note: 'The gradient is the power itself when both axes are logs.'}], m: '$a = 10^1$, and $b$ is just the gradient.'}],
    parts: [{kind: 'num', prompt: '${q}$. Write this as ${f}$, with constants to 3 significant figures.', label: '$a =$', answer: '{a}', tol: 0.5}, {kind: 'num', label: '$b =$', answer: '{b}', tol: 0.005, near: '{n}', model: '{m}'}]}
},
{id: 'ma-propmodel', name: 'Rate proportional to the amount', subj: 'maths', topic: 'Exponential growth and decay', spec: '1.6.1', tier: 1, start: 'K', replaces: ['A quantity whose rate of change is proportional to its size'],
  why: 'These words mean an exponential model straight away. They also give you the rate without differentiating.',
  K: {cases: [
      {q: '$P = 200e^{0.03t}$. Find the rate of increase of $P$ when $P = 500$.', a: 15, n: [{v: 6, note: 'That is the rate at the start, when $P = 200$.'}, {v: 500, note: 'The rate is 0.03 times the amount.'}], m: '$\\frac{dP}{dt} = 0.03P = 0.03 \\times 500$'},
      {q: '$N = 80e^{0.5t}$. Find the rate of increase of $N$ when $N = 240$.', a: 120, n: [{v: 40, note: 'That is the rate at the start, when $N = 80$.'}], m: '$\\frac{dN}{dt} = 0.5N = 0.5 \\times 240$'},
      {q: '$M = 60e^{-0.2t}$. Find $\\frac{dM}{dt}$ when $M = 10$.', a: -2, n: [{v: 2, note: 'It is decreasing, so the rate is negative.'}, {v: -12, note: 'That is the rate at the start, when $M = 60$.'}], m: '$\\frac{dM}{dt} = -0.2M = -0.2 \\times 10$'}],
    parts: [{kind: 'num', prompt: '{q}', label: '', answer: '{a}', tol: 0.001, near: '{n}', model: '{m}'}]}
},
{id: 'ma-longrun', name: 'What a model does in the long run', subj: 'maths', topic: 'Exponential growth and decay', spec: '1.6.1', tier: 1, start: 'K',
  why: 'As $t$ gets large, $e^{-kt}$ goes to 0. What is left is the limit, and it is also how you judge the model.',
  K: {cases: [
      {q: 'P = \\dfrac{800e^{0.2t}}{5 + 4e^{0.2t}}', a: 200, n: [{v: 160, note: 'The exponentials grow, so the 5 is what stops mattering.'}, {v: 88.89, note: 'That is the value at the start.'}], m: 'Divide top and bottom by $e^{0.2t}$: $\\dfrac{800}{5e^{-0.2t} + 4}$, which tends to $\\frac{800}{4}$.'},
      {q: 'P = \\dfrac{600e^t}{2 + e^t}', a: 600, n: [{v: 300, note: 'The exponentials grow, so the 2 is what stops mattering.'}, {v: 200, note: 'That is the value at the start.'}], m: 'Divide top and bottom by $e^t$: $\\dfrac{600}{2e^{-t} + 1}$, which tends to 600.'},
      {q: 'P = \\dfrac{30t + 10}{2t + 5}', a: 15, n: [{v: 2, note: 'That is the value at the start.'}], m: 'For large $t$ only the $t$ terms matter: $30t \\div 2t$.'}],
    parts: [{kind: 'num', prompt: '${q}$. What does $P$ get close to in the long run?', label: '', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]}
},
{id: 'ma-ratesign', name: 'The sign of a rate', subj: 'maths', topic: 'Exponential growth and decay', spec: '1.6.1', tier: 1, start: 'K',
  why: 'In 2023 a cooling rate of 7.5 needed $\\frac{dH}{dt} = -7.5$, and the missing minus sign spoiled the rest.',
  K: {cases: [
      {q: '$H = 20 + 75e^{-kt}$, and the temperature is falling at 7.5 °C a minute when $t = 0$', a: 0.1, n: [{v: -0.1, note: '$\\frac{dH}{dt} = -75k$ and the rate is $-7.5$. The two minus signs cancel.'}, {v: 0.0789, note: 'The 20 disappears when you differentiate.'}], m: '$\\frac{dH}{dt} = -75ke^{-kt}$, so $-75k = -7.5$.'},
      {q: '$V = 200e^{-kt}$, and the volume is decreasing at 8 litres a minute when $t = 0$', a: 0.04, n: [{v: -0.04, note: '$\\frac{dV}{dt} = -200k$ and the rate is $-8$. The two minus signs cancel.'}], m: '$\\frac{dV}{dt} = -200ke^{-kt}$, so $-200k = -8$.'},
      {q: '$T = 15 + 60e^{-kt}$, and the temperature is falling at 3 °C a minute when $t = 0$', a: 0.05, n: [{v: -0.05, note: '$\\frac{dT}{dt} = -60k$ and the rate is $-3$. The two minus signs cancel.'}, {v: 0.04, note: 'The 15 disappears when you differentiate.'}], m: '$\\frac{dT}{dt} = -60ke^{-kt}$, so $-60k = -3$.'}],
    parts: [{kind: 'num', prompt: '{q}. Find $k$.', label: '$k =$', answer: '{a}', tol: 0.0005, near: '{n}', model: '{m}'}]}
},
);

}

{
// ---------- Trigonometry ----------
CARDS.push(
{id: 'ma-obtuse', name: 'The second angle from the sine rule', subj: 'maths', topic: 'Sine and cosine rules', spec: '1.5.0', tier: 1, start: 'Q', replaces: ['Sine rule second angle: if sin B = k gives B = θ, the obtuse solution is'],
  why: 'Your calculator only ever gives the acute angle. The question says obtuse because it wants the other one.',
  Q: {cases: [
      {q: 'B = 40^\\circ', w: 'B', u: '°', a: 140, n: [{v: 50, note: 'Take it from 180, not 90.'}, {v: 320, note: 'That is the cosine one. For sine take it from 180.'}]},
      {q: 'C = 25.4^\\circ', w: 'C', u: '°', a: 154.6, n: [{v: 64.6, note: 'Take it from 180, not 90.'}]},
      {q: '\\theta = 0.70', w: '\\theta', u: 'radians', a: 2.44, n: [{v: 179.3, note: 'It is in radians, so take it from $\\pi$.'}, {v: 0.87, note: 'Take it from $\\pi$, not $\\frac{\\pi}{2}$.'}]}],
    parts: [{kind: 'num', prompt: 'The sine rule gives ${q}$ on your calculator, but the angle is obtuse. What is ${w}$?', label: '${w} =$', unit: '{u}', answer: '{a}', tol: 0.005, near: '{n}'}]},
  K: {cases: [
      {q: '$A = 30^\\circ$, $a = 6$, $b = 10$', a: 2, n: [{v: 1, note: 'Try the obtuse angle as well: $123.6 + 30$ is less than 180.'}], m: '$\\sin B = \\frac56$, so $B = 56.4^\\circ$ or $123.6^\\circ$. Both leave room for a third angle.'},
      {q: '$A = 30^\\circ$, $a = 12$, $b = 10$', a: 1, n: [{v: 2, note: 'The obtuse one is $155.4^\\circ$, and adding $30^\\circ$ goes past 180.'}], m: '$\\sin B = \\frac{5}{12}$, so $B = 24.6^\\circ$ or $155.4^\\circ$. The second is too big.'},
      {q: '$A = 30^\\circ$, $a = 4$, $b = 10$', a: 0, n: [{v: 1, note: 'Work out $\\sin B$. It is more than 1.'}, {v: 2, note: 'Work out $\\sin B$. It is more than 1.'}], m: '$\\sin B = \\frac54$, which is impossible.'}],
    parts: [{kind: 'num', prompt: 'How many different triangles have {q}?', label: 'Triangles:', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]}
},
{id: 'ma-segment', name: 'Area of a segment', subj: 'maths', topic: 'Arcs, sectors and segments', spec: '1.5.0', tier: 1, start: 'Q', replaces: ['Segment area, radius r, angle θ radians'],
  why: 'Not in the booklet. It is the sector take away the triangle, with the angle in radians.',
  J: [{kind: 'pick', prompt: 'Which is the area of a segment with radius $r$ and angle $\\theta$ radians?', options: ['$\\frac12 r^2(\\theta - \\sin\\theta)$', '$\\frac12 r^2(\\sin\\theta - \\theta)$', '$\\frac12 r^2\\theta - \\sin\\theta$', '$\\frac12 r(\\theta - \\sin\\theta)$'], answer: 0, why: 'Sector $\\frac12 r^2\\theta$, take away triangle $\\frac12 r^2\\sin\\theta$.'}],
  Q: {cases: [
      {r: '6', th: '1.2', a: 4.82, n: [{v: 21.223, note: 'Your calculator is in degrees.'}, {v: 21.6, note: 'That is the whole sector. Take the triangle away.'}, {v: 16.777, note: 'That is the triangle.'}], m: '$\\frac12 \\times 36 \\times (1.2 - \\sin 1.2) = 4.82$'},
      {r: '10', th: '0.9', a: 5.83, n: [{v: 44.215, note: 'Your calculator is in degrees.'}, {v: 45, note: 'That is the whole sector. Take the triangle away.'}], m: '$\\frac12 \\times 100 \\times (0.9 - \\sin 0.9) = 5.83$'},
      {r: '4', th: '2.5', a: 15.2, n: [{v: 19.651, note: 'Your calculator is in degrees.'}, {v: 20, note: 'That is the whole sector. Take the triangle away.'}], m: '$\\frac12 \\times 16 \\times (2.5 - \\sin 2.5) = 15.2$'}],
    parts: [{kind: 'num', prompt: 'Find the area of a segment with radius {r} and angle {th} radians, to 3 significant figures.', label: 'Area', answer: '{a}', tol: 0.05, near: '{n}', model: '{m}'}]}
},
{id: 'ma-exact', name: 'Exact trig values', subj: 'maths', topic: 'Exact values', spec: '1.5.2', tier: 1, start: 'Q', replaces: ['sin, cos and tan of π/6', 'sin, cos and tan of π/4', 'sin, cos and tan of π/3', 'sin, cos and tan of π/2', 'sin, cos and tan of 0'],
  why: 'Exact means no decimals. You use these inside integrals and R form, so they have to be instant.',
  Q: {cases: [
      {q: '\\sin\\frac{\\pi}{6}', o: ['$\\frac12$', '$\\frac{\\sqrt3}{2}$', '$\\frac{\\sqrt2}{2}$', '$\\frac{\\sqrt3}{3}$']}, {q: '\\cos\\frac{\\pi}{6}', o: ['$\\frac{\\sqrt3}{2}$', '$\\frac12$', '$\\frac{\\sqrt2}{2}$', '$\\sqrt3$']},
      {q: '\\tan\\frac{\\pi}{6}', o: ['$\\frac{\\sqrt3}{3}$', '$\\sqrt3$', '$\\frac12$', '$\\frac{\\sqrt3}{2}$']}, {q: '\\sin\\frac{\\pi}{4}', o: ['$\\frac{\\sqrt2}{2}$', '$\\frac12$', '$1$', '$\\frac{\\sqrt3}{2}$']},
      {q: '\\tan\\frac{\\pi}{4}', o: ['$1$', '$\\frac{\\sqrt2}{2}$', '$\\sqrt3$', '$\\frac12$']}, {q: '\\sin\\frac{\\pi}{3}', o: ['$\\frac{\\sqrt3}{2}$', '$\\frac12$', '$\\sqrt3$', '$\\frac{\\sqrt2}{2}$']},
      {q: '\\cos\\frac{\\pi}{3}', o: ['$\\frac12$', '$\\frac{\\sqrt3}{2}$', '$\\frac{\\sqrt3}{3}$', '$\\frac{\\sqrt2}{2}$']}, {q: '\\tan\\frac{\\pi}{3}', o: ['$\\sqrt3$', '$\\frac{\\sqrt3}{3}$', '$\\frac{\\sqrt3}{2}$', '$\\frac12$']}],
    parts: [{kind: 'pick', prompt: 'State the exact value of ${q}$.', options: '{o}', answer: 0, why: 'Sine goes up from $\\frac12$ to $\\frac{\\sqrt2}{2}$ to $\\frac{\\sqrt3}{2}$, and cosine is the same list backwards.'}]},
  K: {cases: [
      {q: '\\sin\\frac{5\\pi}{6}', o: ['$\\frac12$', '$-\\frac12$', '$\\frac{\\sqrt3}{2}$', '$-\\frac{\\sqrt3}{2}$'], y: '$\\pi - \\frac{\\pi}{6}$: same sine as $\\frac{\\pi}{6}$, and sine is positive before $\\pi$.'},
      {q: '\\cos\\frac{2\\pi}{3}', o: ['$-\\frac12$', '$\\frac12$', '$-\\frac{\\sqrt3}{2}$', '$\\frac{\\sqrt3}{2}$'], y: '$\\pi - \\frac{\\pi}{3}$: cosine is negative between $\\frac{\\pi}{2}$ and $\\pi$.'},
      {q: '\\tan\\frac{3\\pi}{4}', o: ['$-1$', '$1$', '$-\\frac{\\sqrt3}{3}$', '$\\sqrt3$'], y: '$\\pi - \\frac{\\pi}{4}$: tangent is negative between $\\frac{\\pi}{2}$ and $\\pi$.'},
      {q: '\\cos\\frac{7\\pi}{6}', o: ['$-\\frac{\\sqrt3}{2}$', '$\\frac{\\sqrt3}{2}$', '$-\\frac12$', '$\\frac12$'], y: '$\\pi + \\frac{\\pi}{6}$: only tangent is positive there.'},
      {q: '\\sin\\left(-\\frac{\\pi}{3}\\right)', o: ['$-\\frac{\\sqrt3}{2}$', '$\\frac{\\sqrt3}{2}$', '$-\\frac12$', '$\\frac12$'], y: '$\\sin(-\\theta) = -\\sin\\theta$.'},
      {q: '\\cos\\left(-\\frac{\\pi}{3}\\right)', o: ['$\\frac12$', '$-\\frac12$', '$\\frac{\\sqrt3}{2}$', '$-\\frac{\\sqrt3}{2}$'], y: '$\\cos(-\\theta) = \\cos\\theta$, so the minus sign goes.'}],
    parts: [{kind: 'pick', prompt: 'State the exact value of ${q}$.', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-period', name: 'Period of a trig model', subj: 'maths', topic: 'Trig graphs', spec: '1.5.2', tier: 1, start: 'Q', replaces: ['Period of sin x and cos x', 'Period of tan x'],
  why: 'How long is one cycle, and when is the next high tide, both come from the number in front of $t$.',
  Q: {cases: [
      {q: 'H = 5 + 3\\sin\\left(\\frac{\\pi t}{6}\\right)', x: ', in radians', a: 12, n: [{v: 6, note: 'Tangent repeats every $\\pi$, but sine needs $2\\pi$.'}, {v: 0.5236, note: 'That is the number in front of $t$. Divide $2\\pi$ by it.'}], m: '$2\\pi \\div \\frac{\\pi}{6} = 12$'},
      {q: 'y = \\cos 4x^\\circ', x: '', a: 90, n: [{v: 1440, note: 'Divide 360 by 4.'}], m: '$360 \\div 4 = 90$'},
      {q: 'y = \\tan 3x^\\circ', x: '', a: 60, n: [{v: 120, note: 'Tangent repeats every 180, not 360.'}], m: '$180 \\div 3 = 60$'},
      {q: 'y = 2\\sin\\left(\\frac12 x\\right)^\\circ', x: '', a: 720, n: [{v: 180, note: 'Divide by $\\frac12$, which doubles it.'}], m: '$360 \\div \\frac12 = 720$. The 2 in front changes the height, not the period.'}],
    parts: [{kind: 'num', prompt: 'State the period of ${q}${x}.', label: 'Period', answer: '{a}', tol: 0.001, near: '{n}', model: '{m}'}]},
  K: {cases: [
      {q: '$H = 5 + 3\\sin\\left(\\frac{\\pi t}{6}\\right)$. Find the first time after $t = 0$ when $H$ is greatest.', a: 3, n: [{v: 12, note: 'That is a full cycle. Sine is greatest a quarter of the way through.'}, {v: 6, note: 'That is half a cycle, where sine is back at 0.'}], m: 'Sine is first 1 at $\\frac{\\pi}{2}$, so $\\frac{\\pi t}{6} = \\frac{\\pi}{2}$ and $t = 3$.'},
      {q: '$H = 12 - 10\\cos\\left(\\frac{\\pi t}{15}\\right)$. Find the first time after $t = 0$ when $H$ is greatest.', a: 15, n: [{v: 30, note: 'That is a full cycle. You want $\\cos = -1$, which is halfway.'}, {v: 7.5, note: 'At a quarter of a cycle cosine is 0. You want $-1$.'}], m: 'You want $\\cos = -1$, so $\\frac{\\pi t}{15} = \\pi$ and $t = 15$.'},
      {q: 'High tides are 12.5 hours apart, and the depth is modelled by $D = a + b\\cos(kt)$ in radians. Find $k$.', a: 0.503, n: [{v: 0.25133, note: 'One full cycle is $2\\pi$, not $\\pi$.'}, {v: 28.8, note: 'The model is in radians.'}], m: '$k = 2\\pi \\div 12.5 = 0.503$'}],
    parts: [{kind: 'num', prompt: '{q}', label: '', answer: '{a}', tol: 0.001, near: '{n}', model: '{m}'}]}
},
{id: 'ma-nosol', name: 'Rejecting a value of sine or cosine', subj: 'maths', topic: 'Trig graphs', spec: '1.5.2', tier: 1, start: 'Q',
  why: 'A quadratic in $\\sin x$ often gives one impossible value. You need to say why it goes, not just cross it out.',
  J: [{kind: 'multi', prompt: 'Which of these have solutions? Tap every one.', need: 4, options: ['$\\cos x = -0.3$', '$\\tan x = 5$', '$\\sin x = -1$', '$\\operatorname{cosec} x = -2$', '$\\sin x = 1.4$', '$\\sec x = 0.5$'], answers: [0, 1, 2, 3], why: '$\\sin x$ and $\\cos x$ stay between $-1$ and 1. $\\tan x$ can be anything. $\\sec x = 0.5$ means $\\cos x = 2$.'}],
  Q: {cases: [{q: '\\sin x = 1.4', f: '\\sin x'}, {q: '\\cos x = -\\frac53', f: '\\cos x'}, {q: '\\sin\\theta = 3', f: '\\sin\\theta'}],
    parts: [{kind: 'type', prompt: 'Your quadratic gives ${q}$. Give the reason there are no solutions from this.', points: [{text: '${f}$ is only ever between −1 and 1', ways: [[['between', 'more than 1', 'greater than 1', 'bigger than 1', 'above 1', 'over 1', 'exceed*', 'less than 1', 'below 1', 'smaller than 1', 'maximum', 'max', 'minimum', 'min', 'range', 'largest', 'greatest', 'least', 'lowest']]]}], model: '$-1 \\le {f} \\le 1$, so ${f}$ is always between $-1$ and $1$.'}]},
  K: {cases: [
      {q: '(\\sin x - 2)(2\\sin x - 1) = 0', a: 2, n: [{v: 4, note: '$\\sin x = 2$ is impossible.'}, {v: 1, note: '$\\sin x = \\frac12$ has two solutions in one turn.'}], m: '$\\sin x = 2$ gives none and $\\sin x = \\frac12$ gives two.'},
      {q: '(\\tan x - 4)(\\tan x + 1) = 0', a: 4, n: [{v: 2, note: 'Tangent can be more than 1, so both parts have solutions.'}], m: 'Tangent can be anything, so each part gives two.'},
      {q: '(3\\cos x - 1)(\\cos x + 1) = 0', a: 3, n: [{v: 4, note: '$\\cos x = -1$ only happens once in a turn.'}, {v: 2, note: '$\\cos x = -1$ does have a solution.'}], m: '$\\cos x = \\frac13$ gives two and $\\cos x = -1$ gives one.'}],
    parts: [{kind: 'num', prompt: 'How many solutions does ${q}$ have for $0 \\le x \\lt 360^\\circ$?', label: 'Solutions:', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]}
},
{id: 'ma-pyth2', name: 'The two identities with sec and cosec', subj: 'maths', topic: 'Trig identities', spec: '1.5.4', tier: 1, start: 'Q', replaces: ['sec^2 A', 'cosec^2 A'],
  why: 'Not in the booklet. An equation with $\\sec^2$ and $\\tan$ is a quadratic in disguise once you swap.',
  Q: {cases: [
      {q: 'has $\\sec^2 x$ and $\\tan x$ in it. Swap $\\sec^2 x$', o: ['$1 + \\tan^2 x$', '$1 - \\tan^2 x$', '$\\tan^2 x - 1$', '$1 + \\cot^2 x$']},
      {q: 'has $\\operatorname{cosec}^2 x$ and $\\cot x$ in it. Swap $\\operatorname{cosec}^2 x$', o: ['$1 + \\cot^2 x$', '$1 - \\cot^2 x$', '$\\cot^2 x - 1$', '$1 + \\tan^2 x$']},
      {q: 'has $\\tan^2 x$ and $\\sec x$ in it. Swap $\\tan^2 x$', o: ['$\\sec^2 x - 1$', '$\\sec^2 x + 1$', '$1 - \\sec^2 x$', '$\\operatorname{cosec}^2 x - 1$']},
      {q: 'has $\\cot^2 x$ and $\\operatorname{cosec} x$ in it. Swap $\\cot^2 x$', o: ['$\\operatorname{cosec}^2 x - 1$', '$\\operatorname{cosec}^2 x + 1$', '$1 - \\operatorname{cosec}^2 x$', '$\\sec^2 x - 1$']}],
    parts: [{kind: 'pick', prompt: 'An equation {q} for…', options: '{o}', answer: 0, why: 'Divide $\\sin^2 x + \\cos^2 x = 1$ by $\\cos^2 x$ to get the $\\sec$ one, or by $\\sin^2 x$ to get the $\\operatorname{cosec}$ one.'}]},
  K: {cases: [
      {q: '$\\sec\\theta = 3$', w: '\\tan^2\\theta', a: 8, n: [{v: 10, note: '$\\tan^2$ is $\\sec^2$ take away 1.'}, {v: 2, note: 'Square the 3 first.'}], m: '$3^2 - 1 = 8$'},
      {q: '$\\cot\\theta = 2$', w: '\\operatorname{cosec}^2\\theta', a: 5, n: [{v: 3, note: '$\\operatorname{cosec}^2$ is $\\cot^2$ add 1.'}], m: '$2^2 + 1 = 5$'},
      {q: '$\\tan\\theta = \\frac12$', w: '\\sec^2\\theta', a: 1.25, n: [{v: 0.75, note: '$\\sec^2$ is $\\tan^2$ add 1.'}, {v: 1.5, note: 'Square the $\\frac12$ first.'}], m: '$\\frac14 + 1 = \\frac54$'}],
    parts: [{kind: 'num', prompt: '{q}. Find the value of ${w}$.', label: '${w} =$', answer: '{a}', tol: 0.001, near: '{n}', model: '{m}'}]}
},
{id: 'ma-sincos', name: 'Turning sin times cos into one term', subj: 'maths', topic: 'Double angle formulae', spec: '1.5.5', tier: 1, start: 'Q', replaces: ['sin 2A'],
  why: 'You cannot read a greatest value or integrate easily until $\\sin x\\cos x$ is a single sine.',
  Q: {cases: [
      {q: '\\sin x\\cos x', o: ['$\\frac12\\sin 2x$', '$\\sin 2x$', '$2\\sin 2x$', '$\\frac12\\cos 2x$'], y: '$\\sin 2x = 2\\sin x\\cos x$, so halve it.'},
      {q: '4\\sin 3x\\cos 3x', o: ['$2\\sin 6x$', '$4\\sin 6x$', '$2\\sin 3x$', '$8\\sin 6x$'], y: '$2\\sin 3x\\cos 3x = \\sin 6x$, and there are two of them.'},
      {q: '\\sin\\frac x2\\cos\\frac x2', o: ['$\\frac12\\sin x$', '$\\sin x$', '$\\frac12\\sin\\frac x4$', '$2\\sin x$'], y: 'The angle doubles from $\\frac x2$ to $x$.'}],
    parts: [{kind: 'pick', prompt: 'Write ${q}$ as a single term.', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {q: 'State the greatest value of $\\sin x\\cos x$.', a: 0.5, n: [{v: 1, note: '$\\sin x$ and $\\cos x$ are never both 1 at once. Write it as $\\frac12\\sin 2x$.'}], m: '$\\frac12\\sin 2x$ has greatest value $\\frac12$.'},
      {q: 'State the greatest value of $6\\sin x\\cos x$.', a: 3, n: [{v: 6, note: '$\\sin x$ and $\\cos x$ are never both 1 at once. Write it as $3\\sin 2x$.'}], m: '$3\\sin 2x$ has greatest value 3.'},
      {q: '$A$ is acute and $\\sin A = \\frac35$. Find $\\sin 2A$.', a: 0.96, n: [{v: 1.2, note: 'That is $2\\sin A$. Sine can never be more than 1.'}, {v: 0.48, note: 'There is a 2 in front.'}], m: '$2 \\times \\frac35 \\times \\frac45 = \\frac{24}{25}$'}],
    parts: [{kind: 'num', prompt: '{q}', label: '', answer: '{a}', tol: 0.001, near: '{n}', model: '{m}'}]}
},
{id: 'ma-power', name: 'Swapping a square for a double angle', subj: 'maths', topic: 'Double angle formulae', spec: '1.5.5', tier: 1, start: 'Q', replaces: ['cos^2 A in terms of cos 2A', 'sin^2 A in terms of cos 2A', '∫ cos^2 x dx', '∫ sin^2 x dx'],
  why: 'You need this every time you integrate $\\sin^2$ or $\\cos^2$. One has a plus and the other a minus.',
  J: [{kind: 'tiles', prompt: 'Fill in both identities.', slots: ['$\\cos^2 x =$', '$\\sin^2 x =$'], tiles: ['$\\frac12\\cos 2x$', '$\\frac12(1 - \\cos 2x)$', '$\\frac12(1 + \\sin 2x)$', '$\\frac12(1 + \\cos 2x)$'], answer: [3, 1]}],
  Q: {cases: [
      {q: '2\\sin^2 x', o: ['$1 - \\cos 2x$', '$1 + \\cos 2x$', '$\\cos 2x - 1$', '$1 - 2\\cos 2x$'], y: 'Sine takes the minus sign. The 2 cancels the half.'},
      {q: '6\\cos^2 x', o: ['$3 + 3\\cos 2x$', '$6 + 6\\cos 2x$', '$3 - 3\\cos 2x$', '$3 + \\cos 2x$'], y: 'Cosine takes the plus sign, and both terms are multiplied by 3.'},
      {q: '1 - \\sin^2 x', o: ['$\\frac12(1 + \\cos 2x)$', '$\\frac12(1 - \\cos 2x)$', '$\\frac12\\cos 2x$', '$1 - \\cos 2x$'], y: 'It is $\\cos^2 x$, so it takes the plus sign.'}],
    parts: [{kind: 'pick', prompt: 'Write ${q}$ in terms of $\\cos 2x$.', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {q: '3 + 4\\sin^2 x', a: 5, b: -2, m: '$3 + 2(1 - \\cos 2x) = 5 - 2\\cos 2x$'},
      {q: '6\\cos^2 x - 1', a: 2, b: 3, m: '$3(1 + \\cos 2x) - 1 = 2 + 3\\cos 2x$'},
      {q: '5\\sin^2 x + \\cos^2 x', a: 3, b: -2, m: '$\\frac52(1 - \\cos 2x) + \\frac12(1 + \\cos 2x) = 3 - 2\\cos 2x$'}],
    parts: [{kind: 'num', prompt: 'Write ${q}$ in the form $p + q\\cos 2x$.', label: '$p =$', answer: '{a}', tol: 0}, {kind: 'num', label: '$q =$', answer: '{b}', tol: 0, model: '{m}'}]}
},
{id: 'ma-angledouble', name: 'The angle after the rewrite', subj: 'maths', topic: 'Double angle formulae', spec: '1.5.5', tier: 1, start: 'Q',
  why: 'Your slip on 16 December: the angle has to double from whatever it was. $3x$ becomes $6x$.',
  Q: {cases: [
      {q: '\\cos^2 3x = \\frac12(1 + \\cos kx)', a: 6, n: [{v: 2, note: 'The angle doubles. It was $3x$, not $x$.'}, {v: 3, note: 'The angle has to double.'}]},
      {q: '\\sin^2 5x = \\frac12(1 - \\cos kx)', a: 10, n: [{v: 2, note: 'The angle doubles. It was $5x$, not $x$.'}, {v: 5, note: 'The angle has to double.'}]},
      {q: '\\cos^2\\frac x2 = \\frac12(1 + \\cos kx)', a: 1, n: [{v: 2, note: 'The angle doubles. It was $\\frac x2$, not $x$.'}, {v: 0.25, note: 'Double it, do not halve it.'}]},
      {q: '\\cos^2 6x = \\frac12(1 + \\cos kx)', a: 12, n: [{v: 2, note: 'The angle doubles. It was $6x$, not $x$.'}, {v: 6, note: 'The angle has to double.'}]}],
    parts: [{kind: 'num', prompt: '${q}$. State $k$.', label: '$k =$', answer: '{a}', tol: 0, near: '{n}'}]},
  K: {cases: [
      {q: '\\cos^2 3x', o: ['$\\frac x2 + \\frac{1}{12}\\sin 6x + c$', '$\\frac x2 + \\frac14\\sin 2x + c$', '$\\frac x2 + \\frac12\\sin 6x + c$', '$\\frac19\\cos^3 3x + c$'], y: '$\\frac12(1 + \\cos 6x)$. Integrating $\\cos 6x$ divides by 6, and $\\frac12 \\times \\frac16 = \\frac{1}{12}$.'},
      {q: '\\sin^2 2x', o: ['$\\frac x2 - \\frac18\\sin 4x + c$', '$\\frac x2 - \\frac14\\sin 2x + c$', '$\\frac x2 + \\frac18\\sin 4x + c$', '$\\frac16\\sin^3 2x + c$'], y: '$\\frac12(1 - \\cos 4x)$. Integrating $\\cos 4x$ divides by 4, and $\\frac12 \\times \\frac14 = \\frac18$.'},
      {q: '\\cos^2\\frac x2', o: ['$\\frac x2 + \\frac12\\sin x + c$', '$\\frac x2 + \\frac14\\sin 2x + c$', '$\\frac x2 - \\frac12\\sin x + c$', '$\\frac23\\cos^3\\frac x2 + c$'], y: '$\\frac12(1 + \\cos x)$, so the angle is just $x$.'}],
    parts: [{kind: 'pick', prompt: 'Find $\\displaystyle\\int {q}\\,dx$.', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-rform', name: 'Finding R and α', subj: 'maths', topic: 'Harmonic form', spec: '1.5.5', tier: 1, start: 'Q', replaces: ['a cos θ + b sin θ = R cos(θ - α): R and tan α', 'a sin θ + b cos θ = R sin(θ + α): R and tan α'],
  why: 'Usually three marks at the start of a long question, and everything after depends on it.',
  Q: {cases: [
      {q: '3\\cos\\theta + 4\\sin\\theta = R\\cos(\\theta - \\alpha)', a: 5, n: [{v: 7, note: 'Square, add, then square root.'}, {v: 25, note: 'Square root it.'}], o: ['$\\frac43$', '$\\frac34$', '$\\frac45$', '$-\\frac43$'], y: '$R\\cos\\alpha = 3$ and $R\\sin\\alpha = 4$. Divide: $\\tan\\alpha = \\frac43$.'},
      {q: '8\\sin\\theta - 15\\cos\\theta = R\\sin(\\theta - \\alpha)', a: 17, n: [{v: 23, note: 'Square, add, then square root.'}, {v: 289, note: 'Square root it.'}], o: ['$\\frac{15}{8}$', '$\\frac{8}{15}$', '$-\\frac{15}{8}$', '$\\frac{15}{17}$'], y: '$R\\cos\\alpha = 8$ and $R\\sin\\alpha = 15$. The minus sign is already in $\\theta - \\alpha$.'},
      {q: '5\\sin\\theta + 12\\cos\\theta = R\\sin(\\theta + \\alpha)', a: 13, n: [{v: 17, note: 'Square, add, then square root.'}, {v: 169, note: 'Square root it.'}], o: ['$\\frac{12}{5}$', '$\\frac{5}{12}$', '$\\frac{12}{13}$', '$-\\frac{12}{5}$'], y: '$R\\cos\\alpha = 5$ and $R\\sin\\alpha = 12$. Divide: $\\tan\\alpha = \\frac{12}{5}$.'}],
    parts: [{kind: 'num', prompt: '${q}$, where $R > 0$ and $\\alpha$ is acute.', label: '$R =$', answer: '{a}', tol: 0, near: '{n}'}, {kind: 'pick', prompt: 'What is $\\tan\\alpha$?', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {q: '\\sqrt3\\sin\\theta + \\cos\\theta = R\\sin(\\theta + \\alpha)', a: 2, b: 30, n: [{v: 60, note: 'Upside down. $R\\sin\\alpha = 1$ and $R\\cos\\alpha = \\sqrt3$.'}], m: '$R = \\sqrt{3 + 1} = 2$ and $\\tan\\alpha = \\frac{1}{\\sqrt3}$.'},
      {q: '\\cos\\theta - \\sqrt3\\sin\\theta = R\\cos(\\theta + \\alpha)', a: 2, b: 60, n: [{v: 30, note: 'Upside down. $R\\sin\\alpha = \\sqrt3$ and $R\\cos\\alpha = 1$.'}], m: '$R = \\sqrt{1 + 3} = 2$ and $\\tan\\alpha = \\sqrt3$.'},
      {q: '7\\cos\\theta + 24\\sin\\theta = R\\cos(\\theta - \\alpha)', a: 25, b: 73.74, n: [{v: 16.26, note: 'Upside down. $R\\sin\\alpha = 24$ and $R\\cos\\alpha = 7$.'}, {v: 16.3, note: 'Upside down. $R\\sin\\alpha = 24$ and $R\\cos\\alpha = 7$.'}], m: '$R = \\sqrt{49 + 576} = 25$ and $\\tan\\alpha = \\frac{24}{7}$.'}],
    parts: [{kind: 'num', prompt: '${q}$, where $R > 0$ and $\\alpha$ is acute. Give $\\alpha$ in degrees to 1 decimal place.', label: '$R =$', answer: '{a}', tol: 0}, {kind: 'num', label: '$\\alpha =$', unit: '°', answer: '{b}', tol: 0.051, near: '{n}', model: '{m}'}]}
},
{id: 'ma-tanalpha', name: 'Which way up tan α goes', subj: 'maths', topic: 'Harmonic form', spec: '1.5.5', tier: 1, start: 'Q',
  why: 'Upside-down $\\tan\\alpha$ was in the 2023 and 2024 reports. It depends on which form you are given, so expand it every time.',
  J: [{kind: 'pick', prompt: 'You have expanded and matched both sides. How do you get $\\tan\\alpha$?', options: ['Divide the $R\\sin\\alpha$ equation by the $R\\cos\\alpha$ equation', 'Divide the $R\\cos\\alpha$ equation by the $R\\sin\\alpha$ equation', 'Divide the second number in the question by the first number', 'Divide the bigger number in the question by the smaller one'], answer: 0, why: '$\\dfrac{R\\sin\\alpha}{R\\cos\\alpha} = \\tan\\alpha$. The order in the question tells you nothing.'}],
  Q: {cases: [
      {q: '3\\sin\\theta + 4\\cos\\theta = R\\sin(\\theta + \\alpha)', o: ['$\\frac43$', '$\\frac34$', '$-\\frac43$', '$-\\frac34$'], y: 'Expand: $R\\sin\\theta\\cos\\alpha + R\\cos\\theta\\sin\\alpha$, so $R\\sin\\alpha = 4$ and $R\\cos\\alpha = 3$.'},
      {q: '3\\sin\\theta + 4\\cos\\theta = R\\cos(\\theta - \\alpha)', o: ['$\\frac34$', '$\\frac43$', '$-\\frac34$', '$-\\frac43$'], y: 'Expand: $R\\cos\\theta\\cos\\alpha + R\\sin\\theta\\sin\\alpha$, so $R\\sin\\alpha = 3$ and $R\\cos\\alpha = 4$.'},
      {q: '2\\cos\\theta - 5\\sin\\theta = R\\cos(\\theta + \\alpha)', o: ['$\\frac52$', '$\\frac25$', '$-\\frac52$', '$-\\frac25$'], y: 'Expand: $R\\cos\\theta\\cos\\alpha - R\\sin\\theta\\sin\\alpha$, so $R\\sin\\alpha = 5$ and $R\\cos\\alpha = 2$.'},
      {q: '\\sin\\theta - 4\\cos\\theta = R\\sin(\\theta - \\alpha)', o: ['$4$', '$\\frac14$', '$-4$', '$-\\frac14$'], y: 'Expand: $R\\sin\\theta\\cos\\alpha - R\\cos\\theta\\sin\\alpha$, so $R\\sin\\alpha = 4$ and $R\\cos\\alpha = 1$.'}],
    parts: [{kind: 'pick', prompt: '${q}$. What is $\\tan\\alpha$?', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-rwhere', name: 'Where the greatest value happens', subj: 'maths', topic: 'Harmonic form', spec: '1.5.5', tier: 1, start: 'Q', replaces: ['Maximum and minimum of R cos(θ - α)'],
  why: 'And the smallest positive value of $\\theta$ at which it occurs. Set the whole bracket to the angle that gives 1 or $-1$.',
  Q: {cases: [
      {q: '$5\\cos(\\theta - 53.1^\\circ)$ is greatest', a: 53.1, n: [{v: 0, note: 'The whole bracket is 0, not $\\theta$.'}], m: '$\\cos$ is 1 at 0, so $\\theta - 53.1 = 0$.'},
      {q: '$13\\sin(\\theta - 67.4^\\circ)$ is greatest', a: 157.4, n: [{v: 67.4, note: 'That makes the sine 0. It is 1 at $90^\\circ$.'}, {v: 22.6, note: 'Add 67.4 to 90, do not take it away.'}], m: '$\\sin$ is 1 at $90^\\circ$, so $\\theta - 67.4 = 90$.'},
      {q: '$5\\cos(\\theta - 53.1^\\circ)$ is least', a: 233.1, n: [{v: 126.9, note: 'Add 53.1 to 180, do not take it away.'}, {v: 53.1, note: 'That is where it is greatest.'}], m: '$\\cos$ is $-1$ at $180^\\circ$, so $\\theta - 53.1 = 180$.'}],
    parts: [{kind: 'num', prompt: 'Find the smallest positive value of $\\theta$ for which {q}.', label: '$\\theta =$', unit: '°', answer: '{a}', tol: 0.01, near: '{n}', model: '{m}'}]},
  K: {cases: [
      {q: '$17\\cos(\\theta + 28.1^\\circ)$ is greatest', a: 331.9, n: [{v: -28.1, note: 'It has to be positive, so set the bracket to $360^\\circ$.'}, {v: 28.1, note: 'That makes the bracket $56.2^\\circ$.'}], m: '$\\theta + 28.1 = 0$ gives a negative answer, so use $\\theta + 28.1 = 360$.'},
      {q: '$\\dfrac{20}{9 + 4\\cos(\\theta - 40^\\circ)}$ is greatest', a: 220, n: [{v: 40, note: 'That makes the denominator greatest, so the fraction is least.'}], m: 'You want the least denominator, so $\\cos = -1$ and $\\theta - 40 = 180$.'},
      {q: '$6 - 2\\sin(\\theta + 30^\\circ)$ is greatest', a: 240, n: [{v: 60, note: 'That is where it is least. You are taking the sine away.'}], m: 'You want $\\sin = -1$, so $\\theta + 30 = 270$.'}],
    parts: [{kind: 'num', prompt: 'Find the smallest positive value of $\\theta$ for which {q}.', label: '$\\theta =$', unit: '°', answer: '{a}', tol: 0.01, near: '{n}', model: '{m}'}]}
},
{id: 'ma-doublespot', name: 'Spot the false double angle', subj: 'maths', topic: 'Double angle formulae', spec: '1.5.5', tier: 1, start: 'Q',
  why: '$\\cos 2A = 2\\cos A$ was your own slip on 16 December. A number in front of the angle never just comes out to the front.',
  Q: {cases: [
      {o: ['$\\cos 2x = 2\\cos x$', '$\\cos 2x = 2\\cos^2 x - 1$', '$\\cos 2x = 1 - 2\\sin^2 x$', '$\\cos 2x = \\cos^2 x - \\sin^2 x$'], y: 'Try $x = 0$: $\\cos 0 = 1$, but $2\\cos 0 = 2$.'},
      {o: ['$\\sin x = 2\\sin 2x\\cos 2x$', '$\\sin 4x = 2\\sin 2x\\cos 2x$', '$\\cos 4x = 2\\cos^2 2x - 1$', '$\\cos x = 1 - 2\\sin^2\\frac x2$'], y: 'The angle on the left is twice the one on the right, so $2\\sin 2x\\cos 2x$ is $\\sin 4x$.'},
      {o: ['$\\cos 6x = 1 - 2\\sin^2 6x$', '$\\sin 6x = 2\\sin 3x\\cos 3x$', '$\\cos 6x = 2\\cos^2 3x - 1$', '$\\cos 6x = \\cos^2 3x - \\sin^2 3x$'], y: 'The angle on the right should be half of $6x$, which is $3x$.'},
      {o: ['$\\sin^2 x = 1 - \\cos 2x$', '$2\\sin^2 x = 1 - \\cos 2x$', '$2\\cos^2 x = 1 + \\cos 2x$', '$(\\sin x + \\cos x)^2 = 1 + \\sin 2x$'], y: 'The half is missing: $\\sin^2 x = \\frac12(1 - \\cos 2x)$.'}],
    parts: [{kind: 'pick', prompt: 'Three of these are true for every $x$. Tap the false one.', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-divide', name: 'Do not divide by a trig function', subj: 'maths', topic: 'Solving trig equations', spec: '1.5.6', tier: 1, start: 'Q',
  why: 'Dividing by something that can be 0 throws solutions away. It was in the 2019, 2023 and 2025 reports.',
  J: {cases: [
      {q: '\\sin x\\cos x = \\cos x', o: ['$\\cos x(\\sin x - 1) = 0$', '$\\sin x = 1$', '$\\tan x = 1$', '$\\sin x\\cos x - 1 = 0$'], y: 'Dividing by $\\cos x$ loses every solution of $\\cos x = 0$.'},
      {q: '2\\sin^2 x = \\sin x', o: ['$\\sin x(2\\sin x - 1) = 0$', '$2\\sin x = 1$', '$\\sin x = \\sqrt{\\frac12}$', '$2\\sin x - 1 = \\sin x$'], y: 'Dividing by $\\sin x$ loses every solution of $\\sin x = 0$.'}],
    parts: [{kind: 'pick', prompt: 'You are solving ${q}$. What is the next line?', options: '{o}', answer: 0, why: '{y}'}]},
  Q: {cases: [
      {q: '$2\\sin x\\cos x = \\sin x$ for $0 \\le x \\lt 360^\\circ$', a: 4, n: [{v: 2, note: 'You divided by $\\sin x$ and lost $0^\\circ$ and $180^\\circ$.'}], m: '$\\sin x = 0$ gives $0^\\circ$ and $180^\\circ$. $\\cos x = \\frac12$ gives $60^\\circ$ and $300^\\circ$.'},
      {q: '$\\sin x\\cos x = \\cos x$ for $0 \\le x \\lt 360^\\circ$', a: 2, n: [{v: 1, note: 'You divided by $\\cos x$ and lost $270^\\circ$.'}, {v: 3, note: '$90^\\circ$ comes from both brackets, so count it once.'}], m: '$\\cos x = 0$ gives $90^\\circ$ and $270^\\circ$. $\\sin x = 1$ gives $90^\\circ$ again.'},
      {q: '$xe^x = 3x$', a: 2, n: [{v: 1, note: 'You divided by $x$ and lost $x = 0$.'}], m: '$x(e^x - 3) = 0$, so $x = 0$ or $x = \\ln 3$.'},
      {q: '$\\sin 2x = \\cos x$ for $0 \\le x \\lt 360^\\circ$', a: 4, n: [{v: 2, note: 'You divided by $\\cos x$ and lost $90^\\circ$ and $270^\\circ$.'}], m: '$\\cos x(2\\sin x - 1) = 0$ gives $90^\\circ$, $270^\\circ$, $30^\\circ$ and $150^\\circ$.'}],
    parts: [{kind: 'num', prompt: 'How many solutions does {q} have?', label: 'Solutions:', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]}
},
{id: 'ma-negcalc', name: 'When the calculator gives a negative angle', subj: 'maths', topic: 'Solving trig equations', spec: '1.5.6', tier: 1, start: 'Q',
  why: 'With a bracket like $2x + 30$, the range moves too. Decide what to keep using the bracket’s range, not $x$’s.',
  J: [{kind: 'pick', prompt: 'You need solutions from $0$ to $360^\\circ$, and your calculator says $-20^\\circ$. What do you do?', options: ['Use it to find the solutions that are in range', 'Ignore it, because there are no solutions', 'Drop the minus sign and use $20^\\circ$', 'Change the calculator to radians and try again'], answer: 0, why: 'It is a real solution, just outside your range. The others come from it.'}],
  Q: {cases: [
      {q: '\\sin(2x + 30^\\circ) = -0.342', r: '0 \\le x \\le 180^\\circ', p: '2x + 30^\\circ = -20^\\circ', a: 85, b: 155, m: 'The bracket goes from $30^\\circ$ to $390^\\circ$. In there sine gives $200^\\circ$ and $340^\\circ$, so $x = 85^\\circ$ and $155^\\circ$.'},
      {q: '\\tan(x + 25^\\circ) = -\\frac13', r: '0 \\le x \\le 360^\\circ', p: 'x + 25^\\circ = -18.4^\\circ', a: 136.6, b: 316.6, m: 'The bracket goes from $25^\\circ$ to $385^\\circ$. In there tangent gives $161.6^\\circ$ and $341.6^\\circ$, so take 25 away.'},
      {q: '\\sin(x - 40^\\circ) = -0.5', r: '0 \\le x \\le 360^\\circ', p: 'x - 40^\\circ = -30^\\circ', a: 10, b: 250, m: 'The bracket goes from $-40^\\circ$ to $320^\\circ$, so $-30^\\circ$ is in range this time. The other is $210^\\circ$.'}],
    parts: [{kind: 'num', prompt: 'You are solving ${q}$ for ${r}$, and your calculator gives ${p}$. Find both solutions.', label: 'Smaller', unit: '°', answer: '{a}', tol: 0.05}, {kind: 'num', label: 'Larger', unit: '°', answer: '{b}', tol: 0.05, model: '{m}'}]}
},
{id: 'ma-radmode', name: 'Radians or degrees', subj: 'maths', topic: 'Solving trig equations', spec: '1.5.6', tier: 1, start: 'J',
  why: 'Calculus only works in radians. Limits typed in with the calculator in degrees lose the whole question.',
  J: [{kind: 'sort', prompt: 'Which mode should your calculator be in?', bins: ['Radians', 'Degrees'], show: 6, items: [
      {text: '$\\displaystyle\\int_0^{1} \\cos x\\,dx$', bin: 0, why: 'All calculus is in radians.'},
      {text: 'Solve $\\sin x = 0.3$ for $0 \\le x \\lt 2\\pi$', bin: 0, why: 'The range has $\\pi$ in it.'},
      {text: 'Arc length $= r\\theta$', bin: 0, why: 'That formula is only true in radians.'},
      {text: '$x_{n+1} = \\cos x_n$', bin: 0, why: 'Iteration with no degree sign means radians.'},
      {text: '$\\sin\\theta \\approx \\theta$', bin: 0, why: 'Small angle approximations are only true in radians.'},
      {text: 'Solve $\\tan x = 2$ for $0 \\le x \\lt 360^\\circ$', bin: 1, why: 'The range is in degrees.'},
      {text: '$H = 5 + 3\\sin(30t)^\\circ$', bin: 1, why: 'There is a degree sign on the model.'},
      {text: 'Bearing of $B$ from $A$', bin: 1, why: 'Bearings are always in degrees.'}]}],
  K: {cases: [
      {q: '$f(x) = x - \\cos x$. Find $f(1)$ to 3 significant figures.', a: 0.460, n: [{v: 0.000152, note: 'Your calculator is in degrees.'}], m: '$1 - \\cos 1 = 0.460$ in radians.'},
      {q: 'Find $\\displaystyle\\int_0^{0.8} \\cos x\\,dx$ to 3 significant figures.', a: 0.717, n: [{v: 0.013962, note: 'Your calculator is in degrees.'}, {v: 0.014, note: 'Your calculator is in degrees.'}], m: '$\\sin 0.8 = 0.717$ in radians.'},
      {q: '$x_{n+1} = 2 + \\sin x_n$ and $x_1 = 2$. Find $x_2$ to 3 significant figures.', a: 2.91, n: [{v: 2.0349, note: 'Your calculator is in degrees.'}, {v: 2.03, note: 'Your calculator is in degrees.'}], m: '$2 + \\sin 2 = 2.91$ in radians.'}],
    parts: [{kind: 'num', prompt: '{q}', label: '', answer: '{a}', tol: 0.0051, near: '{n}', model: '{m}'}]}
}
);
// ---------- Exponentials and logs ----------
CARDS.push(
{id: 'ma-expgraph', name: 'Intercept and asymptote of an exponential', subj: 'maths', topic: 'Exponential graphs', spec: '1.6.0', tier: 1, start: 'Q', replaces: ['y = a^x with a > 0: y-intercept and asymptote'],
  why: 'Two easy marks on a sketch. The wrong asymptote was the main slip on the 2025 exponential sketch.',
  Q: {cases: [
      {q: 'y = 3 + 2e^{-x}', a: 5, b: 3, n: [{v: 0, note: '$2e^{-x}$ tends to 0, which leaves 3.'}]},
      {q: 'y = 4 - e^x', a: 3, b: 4, n: [{v: 0, note: '$e^x$ tends to 0 on the left, which leaves 4.'}]},
      {q: 'y = 2e^{3x} - 1', a: 1, b: -1, n: [{v: 0, note: '$2e^{3x}$ tends to 0 on the left, which leaves $-1$.'}]},
      {q: 'y = 5^x', a: 1, b: 0, n: [{v: 1, note: 'That is the intercept. $5^x$ gets as close to 0 as you like.'}]}],
    parts: [{kind: 'num', prompt: 'Where does ${q}$ cross the $y$-axis, and what is its asymptote?', label: 'Crosses at $y =$', answer: '{a}', tol: 0}, {kind: 'num', label: 'Asymptote $y =$', answer: '{b}', tol: 0, near: '{n}'}]},
  K: {cases: [
      {q: '$y = a + be^{-x}$ has asymptote $y = 6$ and crosses the $y$-axis at 2', a: 6, b: -4, m: 'The asymptote gives $a = 6$. At $x = 0$, $6 + b = 2$.'},
      {q: '$y = a + be^{x}$ has asymptote $y = -3$ and crosses the $y$-axis at 4', a: -3, b: 7, m: 'The asymptote gives $a = -3$. At $x = 0$, $-3 + b = 4$.'},
      {q: '$T = a + be^{-kt}$ starts at 25 and tends to 10', a: 10, b: 15, m: 'The long-run value gives $a = 10$. At $t = 0$, $10 + b = 25$.'}],
    parts: [{kind: 'num', prompt: '{q}. Find $a$ and $b$.', label: '$a =$', answer: '{a}', tol: 0}, {kind: 'num', label: '$b =$', answer: '{b}', tol: 0, model: '{m}'}]}
},
{id: 'ma-lngraph', name: 'Where a log graph crosses and stops', subj: 'maths', topic: 'Log graphs and domain', spec: '1.6.2', tier: 1, start: 'Q', replaces: ['y = ln x: x-intercept and asymptote'],
  why: 'The log is 0 when its inside is 1, and it stops where its inside is 0. That gives the domain as well.',
  Q: {cases: [
      {q: 'y = \\ln x', a: 1, b: 0, n: [{v: 0, note: '$\\ln 0$ does not exist. $\\ln 1 = 0$.'}]},
      {q: 'y = \\ln(x - 3)', a: 4, b: 3, n: [{v: 3, note: 'That is the asymptote. The inside has to be 1.'}]},
      {q: 'y = \\ln(2x - 5)', a: 3, b: 2.5, n: [{v: 2.5, note: 'That is the asymptote. The inside has to be 1.'}]},
      {q: 'y = \\ln(x + 4)', a: -3, b: -4, n: [{v: -4, note: 'That is the asymptote. The inside has to be 1.'}]}],
    parts: [{kind: 'num', prompt: 'Where does ${q}$ cross the $x$-axis, and what is its asymptote?', label: 'Crosses at $x =$', answer: '{a}', tol: 0, near: '{n}'}, {kind: 'num', label: 'Asymptote $x =$', answer: '{b}', tol: 0}]},
  K: {cases: [
      {q: 'f(x) = \\ln(2x - 5)', o: ['$x > \\frac52$', '$x \\ge \\frac52$', '$x > 0$', '$x > 5$'], y: 'The inside must be more than 0, and 0 is not allowed.'},
      {q: 'f(x) = \\ln(6 - x)', o: ['$x < 6$', '$x > 6$', '$x \\le 6$', '$x > 0$'], y: '$6 - x > 0$. Negative values of $x$ are fine.'},
      {q: 'f(x) = \\ln(x - 2) + \\ln(x + 1)', o: ['$x > 2$', '$x > -1$', '$x < -1$ or $x > 2$', '$-1 < x < 2$'], y: 'Both logs have to exist, so $x > 2$ and $x > -1$ together.'}],
    parts: [{kind: 'pick', prompt: '${q}$. State the largest possible domain of $f$.', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-expneg', name: 'When an exponential equation has no solution', subj: 'maths', topic: 'Exponential equations', spec: '1.6.4', tier: 1, start: 'Q',
  why: 'One root of the hidden quadratic is usually negative. You have to reject it with a reason.',
  Q: {cases: [{q: 'e^{2x} = -3', f: 'e^{2x}'}, {q: '2^x = -\\frac12', f: '2^x'}, {q: 'e^{-x} = -5', f: 'e^{-x}'}],
    parts: [{kind: 'type', prompt: 'Your working gives ${q}$. Give the reason there are no solutions from this.', points: [{text: '${f}$ is always positive', ways: [[['positive', 'greater than 0', 'more than 0', 'above 0', 'greater than zero', 'more than zero', 'above zero', 'bigger than 0', 'bigger than zero', "can't be negative", 'cannot be negative', 'never negative', "isn't negative", 'not negative']]]}], model: '${f}$ is positive for every value of $x$.'}]},
  K: {cases: [
      {q: '(e^x - 2)(e^x + 5) = 0', a: 1, n: [{v: 2, note: '$e^x = -5$ is impossible.'}], m: '$x = \\ln 2$ only.'},
      {q: '(e^x - 1)(e^x - 4) = 0', a: 2, n: [{v: 1, note: '$e^x = 1$ is fine. It gives $x = 0$.'}], m: '$x = 0$ and $x = \\ln 4$.'},
      {q: '3e^{2x} + e^x = 0', a: 0, n: [{v: 1, note: '$e^x = 0$ is impossible and so is $e^x = -\\frac13$.'}, {v: 2, note: '$e^x = 0$ is impossible and so is $e^x = -\\frac13$.'}], m: 'Two positive terms cannot add to 0.'},
      {q: 'e^{2x} - 9 = 0', a: 1, n: [{v: 2, note: '$e^x = -3$ is impossible.'}], m: '$e^x = 3$ only, so $x = \\ln 3$.'}],
    parts: [{kind: 'num', prompt: 'How many real solutions does ${q}$ have?', label: 'Solutions:', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]}
},
{id: 'ma-logspot', name: 'Spot the broken log law', subj: 'maths', topic: 'Laws of logs', spec: '1.6.3', tier: 1, start: 'Q', replaces: ['log_a x + log_a y', 'log_a x - log_a y', 'k log_a x', 'log_a(1/x)'],
  why: 'You know the laws. What costs marks is a line that looks like one of them.',
  Q: {cases: [
      {o: ['$\\log(x + 3) = \\log x + \\log 3$', '$\\log 3x = \\log x + \\log 3$', '$\\log\\frac x3 = \\log x - \\log 3$', '$\\log x^3 = 3\\log x$'], y: 'There is no law for the log of a sum. $\\log x + \\log 3 = \\log 3x$.'},
      {o: ['$(\\ln x)^2 = 2\\ln x$', '$\\ln x^2 = 2\\ln x$', '$\\ln\\sqrt x = \\frac12\\ln x$', '$\\ln\\frac1x = -\\ln x$'], y: 'The power has to be on the $x$, not on the whole log.'},
      {o: ['$\\dfrac{\\ln 12}{\\ln 4} = \\ln 3$', '$\\ln 12 - \\ln 4 = \\ln 3$', '$\\ln 12 = \\ln 3 + 2\\ln 2$', '$\\ln 9 = 2\\ln 3$'], y: 'Taking logs away divides the insides. Dividing two logs does nothing useful.'},
      {o: ['$\\ln(5e^x) = 5x$', '$\\ln(5e^x) = x + \\ln 5$', '$\\ln(e^{5x}) = 5x$', '$e^{\\ln 5x} = 5x$'], y: 'The 5 is not a power. $\\ln(5e^x) = \\ln 5 + \\ln e^x = \\ln 5 + x$.'}],
    parts: [{kind: 'pick', prompt: 'Three of these are true for every positive $x$. Tap the false one.', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {q: '\\log_2 x + 2', o: ['$\\log_2 4x$', '$\\log_2 2x$', '$\\log_2(x + 4)$', '$\\log_2 x^2$'], y: '$2 = \\log_2 4$, and adding logs multiplies. Missing this lost marks in 2023.'},
      {q: '2\\log_3 x - 1', o: ['$\\log_3\\dfrac{x^2}{3}$', '$\\log_3(x^2 - 3)$', '$\\log_3\\dfrac{2x}{3}$', '$\\log_3(x^2 - 1)$'], y: '$1 = \\log_3 3$, and taking logs away divides.'},
      {q: '\\ln x + 3', o: ['$\\ln(e^3x)$', '$\\ln 3x$', '$\\ln(x + e^3)$', '$\\ln(x + 3)$'], y: '$3 = \\ln e^3$, and adding logs multiplies.'}],
    parts: [{kind: 'pick', prompt: 'Write ${q}$ as a single logarithm.', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-logreject', name: 'Rejecting a root of a log equation', subj: 'maths', topic: 'Laws of logs', spec: '1.6.3', tier: 1, start: 'Q',
  why: '“A log can’t be negative” scores nothing, because it can. In 2023 the mark was for saying the log of a negative number does not exist.',
  J: [{kind: 'pick', prompt: 'You reject $x = -2$ in $\\log x + \\log(x - 3) = 1$. Which reason earns the mark?', options: ['$\\log(-2)$ is not defined', 'A log can never be negative', '$x$ can never be negative', '$-2$ is not a whole number'], answer: 0, why: 'Logs can be negative: $\\log 0.1 = -1$. It is the inside that has to be positive.'}],
  Q: {cases: [
      {q: '\\log x + \\log(x - 3) = 1', o: ['$x = 5$', '$x = -2$'], a: [0], n: 1, y: '$\\log(-2)$ is not defined.'},
      {q: '2\\ln x = \\ln(x + 6)', o: ['$x = 3$', '$x = -2$'], a: [0], n: 1, y: '$\\ln(-2)$ is not defined on the left side.'},
      {q: '\\ln(x^2) = \\ln(x + 6)', o: ['$x = 3$', '$x = -2$'], a: [0, 1], n: 2, y: 'At $x = -2$ both insides are 4, which is fine. Check the insides, not the sign of $x$.'},
      {q: '\\log_2(x + 1) + \\log_2(x - 1) = 3', o: ['$x = 3$', '$x = -3$'], a: [0], n: 1, y: 'At $x = -3$ both insides are negative, so both logs are not defined.'}],
    parts: [{kind: 'multi', prompt: 'Solving ${q}$ leads to the two values below. Tap every value that is a solution.', options: '{o}', answers: '{a}', need: '{n}', why: '{y}'}]}
},
{id: 'ma-hidden', name: 'The hidden quadratic', subj: 'maths', topic: 'Exponential equations', spec: '1.6.4', tier: 1, start: 'Q',
  why: 'In 2022 people took logs of each term instead. The report called spotting the quadratic the key A grade skill.',
  J: [{kind: 'pick', prompt: '$e^{2x} - 5e^x + 6 = 0$. What do you do first?', options: ['Write it as a quadratic in $e^x$', 'Take the log of each term', 'Divide every term by $e^x$', 'Write it as $e^{2x} - 5e^x = \\ln 6$'], answer: 0, why: '$e^{2x} = (e^x)^2$. You cannot take logs term by term across a sum.'}],
  Q: {cases: [
      {q: 'e^{2x} - 5e^x + 6 = 0', w: 'e^x', o: ['$u^2 - 5u + 6 = 0$', '$2u - 5u + 6 = 0$', '$u^2 - 5u + \\ln 6 = 0$', '$2u^2 - 5u + 6 = 0$'], y: '$e^{2x} = (e^x)^2 = u^2$.'},
      {q: '2^{2x+1} - 9 \\times 2^x + 4 = 0', w: '2^x', o: ['$2u^2 - 9u + 4 = 0$', '$u^2 - 9u + 5 = 0$', '$u^3 - 9u + 4 = 0$', '$u^2 - 9u + 4 = 0$'], y: '$2^{2x+1} = 2 \\times (2^x)^2 = 2u^2$.'},
      {q: 'e^x + 6e^{-x} = 5', w: 'e^x', o: ['$u^2 - 5u + 6 = 0$', '$u - 6u = 5$', '$6u^2 - 5u + 1 = 0$', '$u^2 + 6u - 5 = 0$'], y: '$e^{-x} = \\frac1u$. Multiply through by $u$.'},
      {q: '9^x - 3^{x+1} = 10', w: '3^x', o: ['$u^2 - 3u - 10 = 0$', '$u^2 - u - 13 = 0$', '$3u - 3u - 10 = 0$', '$u^2 - 3u + 10 = 0$'], y: '$9^x = (3^x)^2 = u^2$ and $3^{x+1} = 3u$.'}],
    parts: [{kind: 'pick', prompt: '${q}$. Let $u = {w}$. What does the equation become?', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-logaxes', name: 'Which log graph goes with which model', subj: 'maths', topic: 'Log graphs', spec: '1.6.5', tier: 1, start: 'Q', replaces: ['y = ax^n as a straight line', 'y = ax^n: plot log y against log x. Gradient and intercept', 'y = kb^x as a straight line', 'y = kb^x: plot log y against x. Gradient and intercept'],
  why: 'Look at the horizontal axis. If $x$ was logged, $x$ was the base. If it was not, $x$ was the power.',
  Q: {cases: [
      {q: '$\\log y$ against $\\log x$', o: ['$y = ax^n$, and the gradient is $n$', '$y = ab^x$, and the gradient is $\\log b$', '$y = ax^n$, and the gradient is $\\log n$', '$y = ab^x$, and the gradient is $b$'], y: '$\\log y = \\log a + n\\log x$.'},
      {q: '$\\log y$ against $x$', o: ['$y = ab^x$, and the gradient is $\\log b$', '$y = ax^n$, and the gradient is $n$', '$y = ab^x$, and the gradient is $b$', '$y = ax^n$, and the gradient is $\\log n$'], y: '$\\log y = \\log a + x\\log b$.'},
      {q: '$\\ln P$ against $t$', o: ['$P = Ae^{kt}$, and the gradient is $k$', '$P = At^k$, and the gradient is $k$', '$P = Ae^{kt}$, and the gradient is $\\ln k$', '$P = At^k$, and the gradient is $\\ln k$'], y: '$\\ln P = \\ln A + kt$.'}],
    parts: [{kind: 'pick', prompt: 'You plot {q} and get a straight line. Which model is it, and what is the gradient?', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {q: 'y = 5x^3', w: '$\\log_{10} y$ against $\\log_{10} x$', a: 3, b: 0.699, n: [{v: 5, note: 'The intercept is $\\log_{10} 5$.'}], m: '$\\log_{10} y = \\log_{10} 5 + 3\\log_{10} x$'},
      {q: 'y = 20 \\times 10^{0.4x}', w: '$\\log_{10} y$ against $x$', a: 0.4, b: 1.30, n: [{v: 20, note: 'The intercept is $\\log_{10} 20$.'}], m: '$\\log_{10} y = \\log_{10} 20 + 0.4x$'},
      {q: 'y = 100x^{-2}', w: '$\\log_{10} y$ against $\\log_{10} x$', a: -2, b: 2, n: [{v: 100, note: 'The intercept is $\\log_{10} 100$.'}], m: '$\\log_{10} y = \\log_{10} 100 - 2\\log_{10} x$'}],
    parts: [{kind: 'num', prompt: '${q}$ is plotted as {w}. State the gradient, and the vertical intercept to 3 significant figures.', label: 'Gradient', answer: '{a}', tol: 0.0001}, {kind: 'num', label: 'Intercept', answer: '{b}', tol: 0.005, near: '{n}', model: '{m}'}]}
},
{id: 'ma-logread', name: 'Undoing the log', subj: 'maths', topic: 'Log graphs', spec: '1.6.5', tier: 1, start: 'Q',
  why: 'In 2023 people read off $\\log V = 3$ and wrote $V = 3$. In 2024 they used base $e$ when the axis said base 10.',
  Q: {cases: [
      {q: '\\log_{10} V = 3', w: 'V', a: 1000, n: [{v: 3, note: 'That is the log of $V$, not $V$.'}, {v: 20.086, note: 'The base is 10, not $e$.'}, {v: 20.1, note: 'The base is 10, not $e$.'}], m: '$10^3$'},
      {q: '\\ln P = 4', w: 'P', a: 54.6, n: [{v: 4, note: 'That is the log of $P$, not $P$.'}, {v: 10000, note: '$\\ln$ is base $e$.'}], m: '$e^4 = 54.6$'},
      {q: '\\log_{10} a = 1.7', w: 'a', a: 50.1, n: [{v: 1.7, note: 'That is the log of $a$, not $a$.'}, {v: 5.4739, note: 'The base is 10, not $e$.'}, {v: 5.47, note: 'The base is 10, not $e$.'}], m: '$10^{1.7} = 50.1$'}],
    parts: [{kind: 'num', prompt: '${q}$. Find ${w}$ to 3 significant figures.', label: '${w} =$', answer: '{a}', tol: 0.05, near: '{n}', model: '{m}'}]},
  K: {cases: [
      {q: '\\log_{10} V = 3 - 0.021t', f: 'V = ab^t', a: 1000, b: 0.953, n: [{v: -0.021, note: 'That is $\\log_{10} b$. Undo the log.'}, {v: 0.979, note: 'The base is 10, not $e$.'}], m: '$a = 10^3$ and $b = 10^{-0.021} = 0.953$'},
      {q: '\\log_{10} P = 2 + 0.3t', f: 'P = ab^t', a: 100, b: 2.00, n: [{v: 0.3, note: 'That is $\\log_{10} b$. Undo the log.'}, {v: 1.35, note: 'The base is 10, not $e$.'}], m: '$a = 10^2$ and $b = 10^{0.3} = 2.00$'},
      {q: '\\log_{10} y = 1 + 2.4\\log_{10} x', f: 'y = ax^b', a: 10, b: 2.4, n: [{v: 251.19, note: 'The gradient is the power itself when both axes are logs.'}, {v: 251, note: 'The gradient is the power itself when both axes are logs.'}], m: '$a = 10^1$, and $b$ is just the gradient.'}],
    parts: [{kind: 'num', prompt: '${q}$. Write this as ${f}$, with constants to 3 significant figures.', label: '$a =$', answer: '{a}', tol: 0.5}, {kind: 'num', label: '$b =$', answer: '{b}', tol: 0.005, near: '{n}', model: '{m}'}]}
},
{id: 'ma-propmodel', name: 'Rate proportional to the amount', subj: 'maths', topic: 'Exponential growth and decay', spec: '1.6.1', tier: 1, start: 'Q', replaces: ['A quantity whose rate of change is proportional to its size'],
  why: 'These words mean an exponential model straight away. They also give you the rate without differentiating.',
  Q: {cases: [
      {q: 'The rate of increase of $P$ is proportional to $P$.', o: ['$P = Ae^{kt}$', '$P = A + kt$', '$P = At^k$', '$P = Ake^t$'], y: '$\\frac{d}{dt}(Ae^{kt}) = k \\times Ae^{kt}$, so the rate is $k$ times the amount.'},
      {q: '$P$ increases by the same amount every year.', o: ['$P = A + kt$', '$P = Ae^{kt}$', '$P = At^k$', '$P = A + k^t$'], y: 'The same amount each time is a straight line.'},
      {q: '$P$ increases by the same percentage every year.', o: ['$P = Ab^t$', '$P = A + bt$', '$P = At^b$', '$P = A + b^t$'], y: 'The same percentage means multiplying by the same number each time.'}],
    parts: [{kind: 'pick', prompt: '{q} Which model fits?', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {q: '$P = 200e^{0.03t}$. Find the rate of increase of $P$ when $P = 500$.', a: 15, n: [{v: 6, note: 'That is the rate at the start, when $P = 200$.'}, {v: 500, note: 'The rate is 0.03 times the amount.'}], m: '$\\frac{dP}{dt} = 0.03P = 0.03 \\times 500$'},
      {q: '$N = 80e^{0.5t}$. Find the rate of increase of $N$ when $N = 240$.', a: 120, n: [{v: 40, note: 'That is the rate at the start, when $N = 80$.'}], m: '$\\frac{dN}{dt} = 0.5N = 0.5 \\times 240$'},
      {q: '$M = 60e^{-0.2t}$. Find $\\frac{dM}{dt}$ when $M = 10$.', a: -2, n: [{v: 2, note: 'It is decreasing, so the rate is negative.'}, {v: -12, note: 'That is the rate at the start, when $M = 60$.'}], m: '$\\frac{dM}{dt} = -0.2M = -0.2 \\times 10$'}],
    parts: [{kind: 'num', prompt: '{q}', label: '', answer: '{a}', tol: 0.001, near: '{n}', model: '{m}'}]}
},
{id: 'ma-longrun', name: 'What a model does in the long run', subj: 'maths', topic: 'Exponential growth and decay', spec: '1.6.1', tier: 1, start: 'Q',
  why: 'As $t$ gets large, $e^{-kt}$ goes to 0. What is left is the limit, and it is also how you judge the model.',
  Q: {cases: [
      {q: 'V = 1500 + 8000e^{-0.2t}', w: 'V', a: 1500, n: [{v: 9500, note: 'That is the value at the start.'}, {v: 0, note: 'Only the exponential part goes to 0.'}]},
      {q: 'T = 20 + 60e^{-0.1t}', w: 'T', a: 20, n: [{v: 80, note: 'That is the value at the start.'}, {v: 0, note: 'Only the exponential part goes to 0.'}]},
      {q: 'h = 12 - 10e^{-0.4t}', w: 'h', a: 12, n: [{v: 2, note: 'That is the value at the start.'}]},
      {q: 'N = \\dfrac{900}{3 + 7e^{-t}}', w: 'N', a: 300, n: [{v: 90, note: 'That is the value at the start.'}, {v: 900, note: 'The denominator tends to 3, not 1.'}]}],
    parts: [{kind: 'num', prompt: '${q}$. What does ${w}$ get close to in the long run?', label: '', answer: '{a}', tol: 0, near: '{n}'}]},
  K: {cases: [
      {q: 'P = \\dfrac{800e^{0.2t}}{5 + 4e^{0.2t}}', a: 200, n: [{v: 160, note: 'The exponentials grow, so the 5 is what stops mattering.'}, {v: 88.89, note: 'That is the value at the start.'}], m: 'Divide top and bottom by $e^{0.2t}$: $\\dfrac{800}{5e^{-0.2t} + 4}$, which tends to $\\frac{800}{4}$.'},
      {q: 'P = \\dfrac{600e^t}{2 + e^t}', a: 600, n: [{v: 300, note: 'The exponentials grow, so the 2 is what stops mattering.'}, {v: 200, note: 'That is the value at the start.'}], m: 'Divide top and bottom by $e^t$: $\\dfrac{600}{2e^{-t} + 1}$, which tends to 600.'},
      {q: 'P = \\dfrac{30t + 10}{2t + 5}', a: 15, n: [{v: 2, note: 'That is the value at the start.'}], m: 'For large $t$ only the $t$ terms matter: $30t \\div 2t$.'}],
    parts: [{kind: 'num', prompt: '${q}$. What does $P$ get close to in the long run?', label: '', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]}
},
{id: 'ma-ratesign', name: 'The sign of a rate', subj: 'maths', topic: 'Exponential growth and decay', spec: '1.6.1', tier: 1, start: 'Q',
  why: 'In 2023 a cooling rate of 7.5 needed $\\frac{dH}{dt} = -7.5$, and the missing minus sign spoiled the rest.',
  Q: {cases: [
      {q: 'The temperature $H$ is falling at 7.5 °C a minute.', w: '\\frac{dH}{dt}', a: -7.5, n: [{v: 7.5, note: '$H$ is falling, so its rate of change is negative.'}]},
      {q: 'The radius $r$ of a balloon is growing at 0.2 cm a second.', w: '\\frac{dr}{dt}', a: 0.2, n: [{v: -0.2, note: 'It is growing, so its rate of change is positive.'}]},
      {q: 'Water is leaking out of a tank at 4 litres a minute. $V$ is the volume left.', w: '\\frac{dV}{dt}', a: -4, n: [{v: 4, note: '$V$ is what is left, and it is going down.'}]},
      {q: 'Water runs into a tank at 30 litres a minute and leaks out at 12 litres a minute. $V$ is the volume in the tank.', w: '\\frac{dV}{dt}', a: 18, n: [{v: -18, note: 'More is going in than out.'}, {v: 42, note: 'The leak takes water away.'}]}],
    parts: [{kind: 'num', prompt: '{q} State ${w}$.', label: '${w} =$', answer: '{a}', tol: 0, near: '{n}'}]},
  K: {cases: [
      {q: '$H = 20 + 75e^{-kt}$, and the temperature is falling at 7.5 °C a minute when $t = 0$', a: 0.1, n: [{v: -0.1, note: '$\\frac{dH}{dt} = -75k$ and the rate is $-7.5$. The two minus signs cancel.'}, {v: 0.0789, note: 'The 20 disappears when you differentiate.'}], m: '$\\frac{dH}{dt} = -75ke^{-kt}$, so $-75k = -7.5$.'},
      {q: '$V = 200e^{-kt}$, and the volume is decreasing at 8 litres a minute when $t = 0$', a: 0.04, n: [{v: -0.04, note: '$\\frac{dV}{dt} = -200k$ and the rate is $-8$. The two minus signs cancel.'}], m: '$\\frac{dV}{dt} = -200ke^{-kt}$, so $-200k = -8$.'},
      {q: '$T = 15 + 60e^{-kt}$, and the temperature is falling at 3 °C a minute when $t = 0$', a: 0.05, n: [{v: -0.05, note: '$\\frac{dT}{dt} = -60k$ and the rate is $-3$. The two minus signs cancel.'}, {v: 0.04, note: 'The 15 disappears when you differentiate.'}], m: '$\\frac{dT}{dt} = -60ke^{-kt}$, so $-60k = -3$.'}],
    parts: [{kind: 'num', prompt: '{q}. Find $k$.', label: '$k =$', answer: '{a}', tol: 0.0005, near: '{n}', model: '{m}'}]}
},
{id: 'ma-fullmodel', name: 'Write the whole model', subj: 'maths', topic: 'Exponential growth and decay', spec: '1.6.1', tier: 1, start: 'Q',
  why: 'Finding the constants and stopping lost the last mark in 2022, twice in 2023 and twice in 2025.',
  Q: {cases: [
      {q: 'Find an equation for the model $N = Ae^{kt}$. You have found $A = 250$ and $k = 0.04$.', o: ['$N = 250e^{0.04t}$', '$A = 250$ and $k = 0.04$', '$N = Ae^{kt}$', '$250e^{0.04t}$'], y: 'An equation needs both sides, with the numbers in.'},
      {q: 'Find a complete equation for the model $V = ab^t$. You have found $\\log_{10} a = 3$ and $b = 0.95$.', o: ['$V = 1000 \\times 0.95^t$', '$V = 3 \\times 0.95^t$', '$a = 1000$ and $b = 0.95$', '$V = 950^t$'], y: 'Undo the log first, then write the whole thing out.'},
      {q: 'Find an equation linking $H$ and $t$ in the form $H = pt^2 + qt + r$. You have found $p = -5$, $q = 12$ and $r = 1.5$.', o: ['$H = -5t^2 + 12t + 1.5$', '$p = -5$, $q = 12$, $r = 1.5$', '$-5t^2 + 12t + 1.5 = 0$', '$y = -5x^2 + 12x + 1.5$'], y: 'Use the letters in the question, and start with $H =$.'}],
    parts: [{kind: 'pick', prompt: '{q} What do you write as your final answer?', options: '{o}', answer: 0, why: '{y}'}]}
}
);

}

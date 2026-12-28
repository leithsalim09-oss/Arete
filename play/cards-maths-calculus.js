{
// ---------- Differentiation ----------
CARDS.push(
{id: 'ma-inflect', name: 'Is it a point of inflection?', subj: 'maths', topic: 'Second derivative', spec: '1.7.0', tier: 1, start: 'K', replaces: ['A point of inflection is where'],
  why: '$f\'\'(a) = 0$ is not enough. The mark is for showing the sign changes.',
  K: {cases: [
      {q: '(x - 1)^2(x - 3)', a: 1, n: [{v: 2, note: 'At $x = 1$ the bracket is squared, so the sign does not change.'}], m: 'Only at $x = 3$. The squared bracket never changes sign.'},
      {q: 'x(x + 2)(x - 5)', a: 3, n: [{v: 2, note: '$x = 0$ counts as well.'}], m: 'Each bracket changes sign once, at $x = -2$, $0$ and $5$.'},
      {q: '12x^2', a: 0, n: [{v: 1, note: 'It is 0 at $x = 0$ but positive on both sides.'}], m: '$12x^2$ is never negative, so there is no sign change.'},
      {q: 'x^2(x - 5)', a: 1, n: [{v: 2, note: 'At $x = 0$ the $x$ is squared, so the sign does not change.'}], m: 'Only at $x = 5$. $x^2$ never changes sign.'}],
    parts: [{kind: 'num', prompt: 'A curve has $f\'\'(x) = {q}$. How many points of inflection does it have?', label: '', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]}
},
{id: 'ma-dax', name: 'Differentiating a number to the power x', subj: 'maths', topic: 'Standard derivatives', spec: '1.7.1', tier: 1, start: 'K', replaces: ['d/dx a^x', 'd/dx a^(kx)'],
  why: 'Not knowing $\\frac{d}{dx}2^x$ broke a whole Newton-Raphson question in 2025. It is not in the list of derivatives in the booklet.',
  K: {cases: [
      {q: 'y = 2^x$ at $x = 3', a: 5.55, n: [{v: 12, note: 'That is the power rule. Here $x$ is the power.'}, {v: 8, note: 'Multiply by $\\ln 2$.'}, {v: 11.5, note: 'Multiply by $\\ln 2$, do not divide.'}], m: '$2^3\\ln 2 = 5.55$'},
      {q: 'y = 10^x$ at $x = 0', a: 2.30, n: [{v: 1, note: 'Multiply by $\\ln 10$.'}, {v: 0, note: 'That is the power rule. Here $x$ is the power.'}], m: '$10^0\\ln 10 = 2.30$'},
      {q: 'y = 3 \\times 0.5^x$ at $x = 1', a: -1.04, n: [{v: 1.04, note: '$\\ln 0.5$ is negative, and the curve is decreasing.'}, {v: 3, note: 'That is the power rule. Here $x$ is the power.'}], m: '$3 \\times 0.5\\ln 0.5 = -1.04$'}],
    parts: [{kind: 'num', prompt: 'Find the gradient of ${q}$, to 3 significant figures.', label: 'Gradient', answer: '{a}', tol: 0.006, near: '{n}', model: '{m}'}]}
},
{id: 'ma-vertical', name: 'Tangents parallel to an axis', subj: 'maths', topic: 'Parametric and implicit curves', spec: '1.7.4', tier: 1, start: 'K',
  why: 'A vertical tangent means the bottom of $\\frac{dy}{dx}$ is 0. People set the top to 0 by habit.',
  K: {cases: [
      {q: '$x = t^2 - 4t,\\ y = t^3$', w: 'y', a: 2, n: [{v: 0, note: 'That comes from $\\frac{dy}{dt} = 0$, which is a horizontal tangent.'}], m: '$\\frac{dx}{dt} = 2t - 4 = 0$'},
      {q: '$x = t^3 + t,\\ y = t^2 - 6t$', w: 'x', a: 3, n: [{v: 0, note: '$\\frac{dy}{dt} = 2t - 6$. Set it to 0.'}, {v: 6, note: 'That comes from $y = 0$.'}], m: '$\\frac{dy}{dt} = 2t - 6 = 0$'},
      {q: '$x = t - 4\\sqrt t,\\ y = t^2 + 1$ for $t > 0$', w: 'y', a: 4, n: [{v: 16, note: 'That comes from $x = 0$.'}], m: '$\\frac{dx}{dt} = 1 - \\frac{2}{\\sqrt t} = 0$, so $\\sqrt t = 2$.'}],
    parts: [{kind: 'num', prompt: '{q}. Find the value of $t$ where the tangent is parallel to the ${w}$-axis.', label: '$t =$', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]}
},
);
// ---------- Integration ----------
CARDS.push(
{id: 'ma-intsin', name: 'Integrating sin and cos', subj: 'maths', topic: 'Standard integrals', spec: '1.8.1', tier: 1, start: 'K', replaces: ['∫ cos kx dx', '∫ sin kx dx'],
  why: 'Integrating sine gives the minus sign, and you divide by the number in front of $x$.',
  K: {cases: [
      {q: '\\int_0^{\\frac{\\pi}{4}} \\sin 2x\\,dx', a: 0.5, t: '1/2', n: [{v: -0.5, note: 'Integrating sine gives minus cosine. The curve is above the axis here, so it must be positive.'}, {v: 2, note: 'Divide by the 2, do not multiply.'}], m: '$\\left[-\\frac12\\cos 2x\\right] = 0 - \\left(-\\frac12\\right)$'},
      {q: '\\int_0^{\\pi} \\sin\\frac x2\\,dx', a: 2, t: '2', n: [{v: -2, note: 'Integrating sine gives minus cosine.'}, {v: 0.5, note: 'Dividing by $\\frac12$ doubles it.'}], m: '$\\left[-2\\cos\\frac x2\\right] = 0 - (-2)$'},
      {q: '\\int_0^{\\frac{\\pi}{6}} \\sin 3x\\,dx', a: 0.33333, t: '1/3', n: [{v: -0.33333, note: 'Integrating sine gives minus cosine.'}, {v: 3, note: 'Divide by the 3, do not multiply.'}, {v: 0, note: '$\\cos 0$ is 1, so the lower limit is not 0.'}], m: '$\\left[-\\frac13\\cos 3x\\right] = 0 - \\left(-\\frac13\\right)$'}],
    parts: [{kind: 'num', prompt: 'Find the exact value of $\\displaystyle {q}$.', label: '', answer: '{a}', answerText: '{t}', tol: 0.0004, near: '{n}', model: '{m}'}]}
},
{id: 'ma-intangle', name: 'The angle stays the same', subj: 'maths', topic: 'Standard integrals', spec: '1.8.1', tier: 1, start: 'K',
  why: 'Your slip on 16 December: the $12x$ has to still be $12x$ at the end. Only the number in front changes.',
  K: {cases: [
      {q: '\\int \\frac12(1 - \\cos 4x)\\,dx = \\frac x2 - k\\sin 4x + c', a: 0.125, t: '1/8', n: [{v: 0.5, note: 'Divide by the 4 as well.'}, {v: 0.25, note: 'The $\\frac12$ outside multiplies it as well.'}, {v: 2, note: 'Divide by the 4, do not multiply.'}], m: '$\\frac12 \\times \\frac14 = \\frac18$'},
      {q: '\\int 3(1 + \\cos 2x)\\,dx = 3x + k\\sin 2x + c', a: 1.5, t: '3/2', n: [{v: 3, note: 'Divide by the 2 as well.'}, {v: 6, note: 'Divide by the 2, do not multiply.'}], m: '$3 \\times \\frac12 = \\frac32$'},
      {q: '\\int 2(1 + \\cos 10x)\\,dx = 2x + k\\sin 10x + c', a: 0.2, t: '1/5', n: [{v: 2, note: 'Divide by the 10 as well.'}, {v: 20, note: 'Divide by the 10, do not multiply.'}, {v: -0.2, note: 'Cosine integrates to plus sine.'}], m: '$2 \\times \\frac{1}{10} = \\frac15$'}],
    parts: [{kind: 'num', prompt: '$\\displaystyle {q}$. Find $k$.', label: '$k =$', answer: '{a}', answerText: '{t}', tol: 0.0005, near: '{n}', model: '{m}'}]}
},
{id: 'ma-intexp', name: 'Integrating e to a power', subj: 'maths', topic: 'Standard integrals', spec: '1.8.1', tier: 1, start: 'K', replaces: ['∫ e^(kx) dx'],
  why: 'On 16 December you lost this as the $v$ in integration by parts. Divide by the number in the power, sign included.',
  K: {cases: [
      {q: '\\int_0^{\\ln 2} e^{-x}\\,dx', a: 0.5, t: '1/2', n: [{v: -0.5, note: 'The minus sign comes from dividing by $-1$. Take care with the lower limit.'}, {v: -1.5, note: '$e^{-0} = 1$, so subtracting $-1$ adds 1.'}], m: '$\\left[-e^{-x}\\right] = -\\frac12 + 1$'},
      {q: '\\int_0^{\\ln 3} e^{2x}\\,dx', a: 4, t: '4', n: [{v: 16, note: 'Divide by the 2, do not multiply.'}, {v: 4.5, note: 'The lower limit gives $\\frac12$, not 0.'}, {v: 2.5, note: '$e^{2\\ln 3} = 9$, not 6.'}], m: '$\\left[\\frac12e^{2x}\\right] = \\frac92 - \\frac12$'},
      {q: '\\int_0^{\\ln 4} e^{-\\frac x2}\\,dx', a: 1, t: '1', n: [{v: 0.25, note: 'Dividing by $-\\frac12$ gives $-2$.'}, {v: -1, note: '$\\left[-2e^{-\\frac x2}\\right]$, and subtracting $-2$ adds 2.'}], m: '$\\left[-2e^{-\\frac x2}\\right] = -1 + 2$'}],
    parts: [{kind: 'num', prompt: 'Find the exact value of $\\displaystyle {q}$.', label: '', answer: '{a}', answerText: '{t}', tol: 0.0005, near: '{n}', model: '{m}'}]}
},
{id: 'ma-intlnminus', name: 'The hidden minus in a log integral', subj: 'maths', topic: 'Partial fractions in integration', spec: '1.8.5', tier: 1, start: 'K', replaces: ['∫ 1/(b - ax) dx'],
  why: 'After partial fractions one bracket is often $b - ax$. Dividing by $-a$ is the sign everybody forgets.',
  K: {cases: [
      {q: '\\int_0^2 \\dfrac{1}{5 - 2x}\\,dx', w: '\\ln 5', a: 0.5, t: '1/2', n: [{v: -0.5, note: 'Divide by $-2$. The curve is above the axis, so the answer is positive.'}, {v: 1, note: 'Divide by the $-2$ as well.'}], m: '$\\left[-\\frac12\\ln|5 - 2x|\\right] = 0 + \\frac12\\ln 5$'},
      {q: '\\int_0^1 \\dfrac{6}{4 - 3x}\\,dx', w: '\\ln 4', a: 2, t: '2', n: [{v: -2, note: 'Divide by $-3$. The curve is above the axis, so the answer is positive.'}, {v: 6, note: 'Divide by the $-3$ as well.'}], m: '$\\left[-2\\ln|4 - 3x|\\right] = 0 + 2\\ln 4$'},
      {q: '\\int_1^2 \\dfrac{3}{3 - x}\\,dx', w: '\\ln 2', a: 3, t: '3', n: [{v: -3, note: 'Divide by $-1$. The curve is above the axis, so the answer is positive.'}], m: '$\\left[-3\\ln|3 - x|\\right] = 0 + 3\\ln 2$'}],
    parts: [{kind: 'num', prompt: '$\\displaystyle {q} = k{w}$. Find $k$.', label: '$k =$', answer: '{a}', answerText: '{t}', tol: 0.0005, near: '{n}', model: '{m}'}]}
},
{id: 'ma-limitsum', name: 'The limit of a sum', subj: 'maths', topic: 'Limit of a sum', spec: '1.8.3', tier: 1, start: 'K', replaces: ['The limit as δx -> 0 of the sum of y δx from x = a to x = b'],
  why: 'Many skipped it in 2022. In 2022 and 2025 marks went on missing limits and a missing $dx$.',
  K: {cases: [
      {q: '\\lim_{\\delta x \\to 0} \\sum_{x=0}^{2} 3x^2\\,\\delta x', a: 8, t: '8', n: [{v: 12, note: 'Integrate it. Do not just put the 2 in.'}], m: '$\\int_0^2 3x^2\\,dx = \\left[x^3\\right] = 8$'},
      {q: '\\lim_{\\delta x \\to 0} \\sum_{x=1}^{4} \\frac{1}{\\sqrt x}\\,\\delta x', a: 2, t: '2', n: [{v: 0.5, note: 'Integrating $x^{-\\frac12}$ divides by $\\frac12$, which gives $2\\sqrt x$.'}], m: '$\\int_1^4 x^{-\\frac12}\\,dx = \\left[2\\sqrt x\\right] = 4 - 2$'},
      {q: '\\lim_{\\delta x \\to 0} \\sum_{x=1}^{3} 4x\\,\\delta x', a: 16, t: '16', n: [{v: 18, note: 'The lower limit gives 2, not 0.'}], m: '$\\int_1^3 4x\\,dx = \\left[2x^2\\right] = 18 - 2$'}],
    parts: [{kind: 'num', prompt: 'Find the exact value of $\\displaystyle {q}$.', label: '', answer: '{a}', answerText: '{t}', tol: 0.0005, near: '{n}', model: '{m}'}]}
},
);

}

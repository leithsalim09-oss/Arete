{
// ---------- Differentiation ----------
CARDS.push(
{id: 'ma-convex', name: 'Convex or concave', subj: 'maths', topic: 'Second derivative', spec: '1.7.0', tier: 1, start: 'Q', replaces: ['f is convex when', 'f is concave when'],
  why: 'The first question on Paper 2 in 2023, and many set $f\'(x) = 0$ instead. It is only about the sign of $f\'\'(x)$.',
  J: [{kind: 'pick', prompt: 'Which curve is convex everywhere?', plots: [
      {x: [-3, 3], y: [-1, 8], curves: ['exp(-x)']}, {x: [-3, 3], y: [-8, 1], curves: ['0-exp(-x)']}, {x: [-3, 3], y: [-6, 3], curves: ['2-x^2']}, {x: [-3, 3], y: [-5, 5], curves: ['x^3/4']}], answer: 0, why: 'Convex curves bend upwards, like part of a U. It can be going down and still be convex.'}],
  Q: {cases: [
      {q: 'Show that a curve is convex on an interval.', o: ['$f\'\'(x) \\ge 0$ on the interval', '$f\'(x) \\ge 0$ on the interval', '$f\'\'(x) \\le 0$ on the interval', '$f\'\'(x) = 0$ on the interval'], y: 'Convex: the gradient is increasing, so its derivative is not negative.'},
      {q: 'Show that a curve is concave on an interval.', o: ['$f\'\'(x) \\le 0$ on the interval', '$f\'(x) \\le 0$ on the interval', '$f\'\'(x) \\ge 0$ on the interval', '$f\'\'(x) = 0$ on the interval'], y: 'Concave: the gradient is decreasing, so its derivative is not positive.'},
      {q: 'Show that a curve is increasing on an interval.', o: ['$f\'(x) \\ge 0$ on the interval', '$f\'\'(x) \\ge 0$ on the interval', '$f(x) \\ge 0$ on the interval', '$f\'(x) \\le 0$ on the interval'], y: 'Increasing is about the gradient itself, so it is the first derivative.'}],
    parts: [{kind: 'pick', prompt: '{q} What do you need to show?', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {q: 'f(x) = x^3 - 6x^2 + 5', w: 'convex', o: ['$x \\ge 2$', '$x \\le 2$', '$x \\le 0$ or $x \\ge 4$', '$0 \\le x \\le 4$'], y: '$f\'\'(x) = 6x - 12 \\ge 0$. The answers with 0 and 4 come from $f\'(x)$.'},
      {q: 'f(x) = 6x^2 - x^3', w: 'concave', o: ['$x \\ge 2$', '$x \\le 2$', '$x \\le 0$ or $x \\ge 4$', '$0 \\le x \\le 4$'], y: '$f\'\'(x) = 12 - 6x \\le 0$, which gives $x \\ge 2$.'},
      {q: 'f(x) = x^4 - 6x^2', w: 'concave', o: ['$-1 \\le x \\le 1$', '$x \\le -1$ or $x \\ge 1$', '$-\\sqrt3 \\le x \\le \\sqrt3$', '$x \\le 1$'], y: '$f\'\'(x) = 12x^2 - 12 \\le 0$, which is between the roots.'}],
    parts: [{kind: 'pick', prompt: '${q}$. For which values of $x$ is the curve {w}?', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-inflect', name: 'Is it a point of inflection?', subj: 'maths', topic: 'Second derivative', spec: '1.7.0', tier: 1, start: 'Q', replaces: ['A point of inflection is where'],
  why: '$f\'\'(a) = 0$ is not enough. The mark is for showing the sign changes.',
  Q: [{kind: 'pick', prompt: 'You have found that $f\'\'(3) = 0$. What else must you show for a point of inflection at $x = 3$?', options: ['$f\'\'(x)$ changes sign at $x = 3$', '$f\'(3) = 0$ as well', '$f(3) = 0$ as well', '$f\'(x)$ changes sign at $x = 3$'], answer: 0, why: 'The curve has to change from convex to concave, or the other way round. The gradient there can be anything.'}],
  K: {cases: [
      {q: '(x - 1)^2(x - 3)', a: 1, n: [{v: 2, note: 'At $x = 1$ the bracket is squared, so the sign does not change.'}], m: 'Only at $x = 3$. The squared bracket never changes sign.'},
      {q: 'x(x + 2)(x - 5)', a: 3, n: [{v: 2, note: '$x = 0$ counts as well.'}], m: 'Each bracket changes sign once, at $x = -2$, $0$ and $5$.'},
      {q: '12x^2', a: 0, n: [{v: 1, note: 'It is 0 at $x = 0$ but positive on both sides.'}], m: '$12x^2$ is never negative, so there is no sign change.'},
      {q: 'x^2(x - 5)', a: 1, n: [{v: 2, note: 'At $x = 0$ the $x$ is squared, so the sign does not change.'}], m: 'Only at $x = 5$. $x^2$ never changes sign.'}],
    parts: [{kind: 'num', prompt: 'A curve has $f\'\'(x) = {q}$. How many points of inflection does it have?', label: '', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]}
},
{id: 'ma-dcos', name: 'Differentiating cos', subj: 'maths', topic: 'Standard derivatives', spec: '1.7.1', tier: 1, start: 'Q', replaces: ['d/dx sin kx', 'd/dx cos kx'],
  why: 'Differentiating cosine brings a minus sign. Integrating sine does too. Mixing them up is the slip.',
  Q: {cases: [
      {q: '\\cos 3x', o: ['$-3\\sin 3x$', '$3\\sin 3x$', '$-\\frac13\\sin 3x$', '$-3\\sin x$']}, {q: '\\sin 4x', o: ['$4\\cos 4x$', '$-4\\cos 4x$', '$\\frac14\\cos 4x$', '$4\\cos x$']},
      {q: '6\\cos\\frac x2', o: ['$-3\\sin\\frac x2$', '$3\\sin\\frac x2$', '$-12\\sin\\frac x2$', '$-3\\sin x$']}, {q: '-2\\cos 5x', o: ['$10\\sin 5x$', '$-10\\sin 5x$', '$\\frac25\\sin 5x$', '$-10\\cos 5x$']}],
    parts: [{kind: 'pick', prompt: 'Differentiate ${q}$.', options: '{o}', answer: 0, why: 'Cosine goes to minus sine, sine goes to cosine. Multiply by the number in front of $x$, and leave the angle alone.'}]},
  K: {cases: [
      {q: '\\ln(\\cos x)', o: ['$-\\tan x$', '$\\tan x$', '$\\dfrac{1}{\\cos x}$', '$-\\cot x$'], y: '$\\dfrac{-\\sin x}{\\cos x}$. This one comes back as an integral.'},
      {q: '\\cos^2 x', o: ['$-\\sin 2x$', '$\\sin 2x$', '$2\\cos x$', '$-2\\sin x$'], y: '$2\\cos x \\times (-\\sin x) = -\\sin 2x$.'},
      {q: 'e^{\\cos x}', o: ['$-\\sin x\\,e^{\\cos x}$', '$\\sin x\\,e^{\\cos x}$', '$e^{-\\sin x}$', '$\\cos x\\,e^{\\cos x}$'], y: 'Keep the exponential and multiply by the derivative of the power.'}],
    parts: [{kind: 'pick', prompt: 'Differentiate ${q}$.', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-dax', name: 'Differentiating a number to the power x', subj: 'maths', topic: 'Standard derivatives', spec: '1.7.1', tier: 1, start: 'Q', replaces: ['d/dx a^x', 'd/dx a^(kx)'],
  why: 'Not knowing $\\frac{d}{dx}2^x$ broke a whole Newton-Raphson question in 2025. It is not in the list of derivatives in the booklet.',
  Q: {cases: [
      {q: '2^x', o: ['$2^x\\ln 2$', '$x2^{x-1}$', '$2^x$', '$\\dfrac{2^x}{\\ln 2}$'], y: 'The power rule only works when the power is a number. Dividing by $\\ln 2$ is for integrating.'},
      {q: '5^{3x}', o: ['$3 \\times 5^{3x}\\ln 5$', '$5^{3x}\\ln 5$', '$3x \\times 5^{3x-1}$', '$15^{3x}\\ln 5$'], y: 'Multiply by $\\ln 5$, and by 3 for the power.'},
      {q: '4 \\times 10^x', o: ['$4 \\times 10^x\\ln 10$', '$40^x\\ln 40$', '$4x \\times 10^{x-1}$', '$4 \\times 10^x$'], y: 'The 4 is just a number in front, so it stays.'}],
    parts: [{kind: 'pick', prompt: 'Differentiate ${q}$.', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {q: 'y = 2^x$ at $x = 3', a: 5.55, n: [{v: 12, note: 'That is the power rule. Here $x$ is the power.'}, {v: 8, note: 'Multiply by $\\ln 2$.'}, {v: 11.5, note: 'Multiply by $\\ln 2$, do not divide.'}], m: '$2^3\\ln 2 = 5.55$'},
      {q: 'y = 10^x$ at $x = 0', a: 2.30, n: [{v: 1, note: 'Multiply by $\\ln 10$.'}, {v: 0, note: 'That is the power rule. Here $x$ is the power.'}], m: '$10^0\\ln 10 = 2.30$'},
      {q: 'y = 3 \\times 0.5^x$ at $x = 1', a: -1.04, n: [{v: 1.04, note: '$\\ln 0.5$ is negative, and the curve is decreasing.'}, {v: 3, note: 'That is the power rule. Here $x$ is the power.'}], m: '$3 \\times 0.5\\ln 0.5 = -1.04$'}],
    parts: [{kind: 'num', prompt: 'Find the gradient of ${q}$, to 3 significant figures.', label: 'Gradient', answer: '{a}', tol: 0.006, near: '{n}', model: '{m}'}]}
},
{id: 'ma-increasing', name: 'Increasing and decreasing', subj: 'maths', topic: 'Tangents and stationary points', spec: '1.7.2', tier: 1, start: 'Q', replaces: ['f is increasing when', 'f is decreasing when'],
  why: 'It is an inequality, not $f\'(x) = 0$. In 2024 people picked the inside region when the $x^2$ term was negative.',
  Q: {cases: [
      {q: 'f\'(x) = (x - 1)(x - 5)', w: 'decreasing', o: ['$1 \\le x \\le 5$', '$x \\le 1$ or $x \\ge 5$', '$x \\le 3$', '$x \\ge 3$'], y: '$f\'(x) \\le 0$ between the roots. $x = 3$ is where $f\'\'(x) = 0$.'},
      {q: 'f\'(x) = 3(x + 2)(4 - x)', w: 'decreasing', o: ['$x \\le -2$ or $x \\ge 4$', '$-2 \\le x \\le 4$', '$x \\ge 1$', '$x \\ge 4$'], y: 'The $x^2$ term is negative, so $f\'(x)$ is below the axis outside the roots.'},
      {q: 'f\'(x) = 6 - 2x', w: 'increasing', o: ['$x \\le 3$', '$x \\ge 3$', '$x = 3$', '$x \\le 0$'], y: '$6 - 2x \\ge 0$. Dividing by $-2$ turns the sign round.'}],
    parts: [{kind: 'pick', prompt: '${q}$. For which values of $x$ is $f$ {w}?', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {q: 'f\'(x) = 3x^2 + 5', o: ['Increasing for all $x$, because $3x^2 + 5 > 0$', 'Increasing for all $x$, because $f\'(x) = 0$ has roots', 'Increasing only for $x > 0$, because $x^2$ is positive', 'Decreasing for all $x$, because $f\'(x) = 0$ has no roots'], y: '$3x^2 \\ge 0$, so $f\'(x)$ is at least 5.'},
      {q: 'f\'(x) = \\dfrac{-7}{(x - 2)^2}', o: ['Decreasing wherever it is defined, because $(x - 2)^2 > 0$', 'Increasing wherever it is defined, because $(x - 2)^2 > 0$', 'Decreasing only for $x < 2$, because $x - 2$ is negative', 'Increasing only for $x > 2$, because $x - 2$ is positive'], y: 'A negative number over a positive one is always negative.'},
      {q: 'f\'(x) = x^2 - 4x + 7', o: ['Increasing for all $x$, because it equals $(x - 2)^2 + 3$', 'Increasing for all $x$, because all the terms are positive', 'Increasing only for $x > 2$, because it equals $(x - 2)^2 + 3$', 'Decreasing for $x < 2$, because $-4x$ is negative'], y: 'Complete the square: $f\'(x)$ is never less than 3.'}],
    parts: [{kind: 'pick', prompt: '${q}$. What can you say about $f$, and why?', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-normal', name: 'Tangent or normal', subj: 'maths', topic: 'Tangents and stationary points', spec: '1.7.2', tier: 1, start: 'Q', replaces: ['Gradient of the normal when the tangent has gradient m'],
  why: 'Using the tangent when it asked for the normal was in the 2023 reports for both papers. Flip it and change the sign.',
  Q: {cases: [
      {q: '4', a: -0.25, t: '−1/4', n: [{v: 4, note: 'That is the tangent.'}, {v: 0.25, note: 'Change the sign as well.'}, {v: -4, note: 'Flip it as well.'}]},
      {q: '-\\frac23', a: 1.5, t: '3/2', n: [{v: -1.5, note: 'Change the sign as well.'}, {v: 0.667, note: 'Flip it as well.'}]},
      {q: '\\frac15', a: -5, t: '−5', n: [{v: 5, note: 'Change the sign as well.'}, {v: -0.2, note: 'Flip it as well.'}]}],
    parts: [{kind: 'num', prompt: 'At $P$, $\\dfrac{dy}{dx} = {q}$. State the gradient of the normal at $P$.', label: '', answer: '{a}', answerText: '{t}', tol: 0.001, near: '{n}'}]},
  K: {cases: [
      {q: 'y = x^2 + 1$ at $x = 3', a: -0.16667, t: '−1/6', n: [{v: 6, note: 'That is the tangent.'}, {v: 0.16667, note: 'Change the sign as well.'}, {v: -0.1, note: 'Use the gradient, not the $y$ value.'}], m: '$\\frac{dy}{dx} = 2x = 6$'},
      {q: 'y = \\ln x$ at $x = 2', a: -2, t: '−2', n: [{v: 0.5, note: 'That is the tangent.'}, {v: 2, note: 'Change the sign as well.'}], m: '$\\frac{dy}{dx} = \\frac1x = \\frac12$'},
      {q: 'y = e^{2x}$ at $x = 0', a: -0.5, t: '−1/2', n: [{v: 2, note: 'That is the tangent.'}, {v: -1, note: '$\\frac{dy}{dx} = 2e^{2x}$, not $e^{2x}$.'}], m: '$\\frac{dy}{dx} = 2e^{2x} = 2$'}],
    parts: [{kind: 'num', prompt: 'Find the gradient of the normal to ${q}$.', label: '', answer: '{a}', answerText: '{t}', tol: 0.0011, near: '{n}', model: '{m}'}]}
},
{id: 'ma-flipdx', name: 'When x is given in terms of y', subj: 'maths', topic: 'Chain, product and quotient rules', spec: '1.7.3', tier: 1, start: 'Q', replaces: ['dy/dx from dx/dy'],
  why: '$x = \\sin y$ looks strange, but you just differentiate it the way it is and flip. The 2019 version averaged a third of the marks.',
  J: [{kind: 'pick', prompt: '$x = y^2 + 5y$ and you need $\\dfrac{dy}{dx}$. What is the quickest first step?', options: ['Find $\\dfrac{dx}{dy}$, then flip it', 'Make $y$ the subject, then differentiate', 'Swap $x$ and $y$, then differentiate', 'Find $\\dfrac{dx}{dy}$, then change its sign'], answer: 0, why: '$\\dfrac{dy}{dx} = 1 \\div \\dfrac{dx}{dy}$.'}],
  Q: {cases: [
      {q: 'x = y^2 + y', y: '2', a: 0.2, t: '1/5', n: [{v: 5, note: 'That is $\\frac{dx}{dy}$. Flip it.'}], m: '$\\frac{dx}{dy} = 2y + 1 = 5$'},
      {q: 'x = 3e^{2y}', y: '0', a: 0.16667, t: '1/6', n: [{v: 6, note: 'That is $\\frac{dx}{dy}$. Flip it.'}], m: '$\\frac{dx}{dy} = 6e^{2y} = 6$'},
      {q: 'x = \\tan 4y', y: '0', a: 0.25, t: '1/4', n: [{v: 4, note: 'That is $\\frac{dx}{dy}$. Flip it.'}], m: '$\\frac{dx}{dy} = 4\\sec^2 4y = 4$'}],
    parts: [{kind: 'num', prompt: '${q}$. Find $\\dfrac{dy}{dx}$ when $y = {y}$.', label: '', answer: '{a}', answerText: '{t}', tol: 0.0011, near: '{n}', model: '{m}'}]},
  K: {cases: [
      {q: 'x = \\sin y', o: ['$\\dfrac{1}{\\sqrt{1 - x^2}}$', '$\\sqrt{1 - x^2}$', '$\\dfrac{1}{1 - x^2}$', '$\\dfrac{1}{\\cos x}$'], y: '$\\frac{dy}{dx} = \\frac{1}{\\cos y}$, and $\\cos y = \\sqrt{1 - \\sin^2 y} = \\sqrt{1 - x^2}$.'},
      {q: 'x = \\tan y', o: ['$\\dfrac{1}{1 + x^2}$', '$1 + x^2$', '$\\dfrac{1}{1 - x^2}$', '$\\dfrac{1}{\\sec^2 x}$'], y: '$\\frac{dy}{dx} = \\frac{1}{\\sec^2 y}$, and $\\sec^2 y = 1 + \\tan^2 y = 1 + x^2$.'},
      {q: 'x = e^{3y}', o: ['$\\dfrac{1}{3x}$', '$3x$', '$\\dfrac{1}{3e^x}$', '$\\dfrac{3}{x}$'], y: '$\\frac{dy}{dx} = \\frac{1}{3e^{3y}}$, and $e^{3y} = x$.'}],
    parts: [{kind: 'pick', prompt: '${q}$, with $y$ acute if it is an angle. Find $\\dfrac{dy}{dx}$ in terms of $x$.', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-rates', name: 'Linking two rates', subj: 'maths', topic: 'Connected rates of change', spec: '1.7.3', tier: 1, start: 'Q', replaces: ['Connected rates: dV/dt from dV/dr and dr/dt'],
  why: 'Many left this blank in 2023. Write what you have and what you want, and the missing link is the third rate.',
  Q: {cases: [
      {q: 'You know $\\dfrac{dV}{dt}$ and want $\\dfrac{dr}{dt}$.', o: ['$\\dfrac{dr}{dt} = \\dfrac{dV}{dt} \\div \\dfrac{dV}{dr}$', '$\\dfrac{dr}{dt} = \\dfrac{dV}{dt} \\times \\dfrac{dV}{dr}$', '$\\dfrac{dr}{dt} = \\dfrac{dV}{dr} \\div \\dfrac{dV}{dt}$', '$\\dfrac{dr}{dt} = 1 \\div \\dfrac{dV}{dt}$'], y: '$\\dfrac{dV}{dt} = \\dfrac{dV}{dr} \\times \\dfrac{dr}{dt}$, then divide.'},
      {q: 'You know $\\dfrac{dx}{dt}$ and want $\\dfrac{dA}{dt}$.', o: ['$\\dfrac{dA}{dt} = \\dfrac{dA}{dx} \\times \\dfrac{dx}{dt}$', '$\\dfrac{dA}{dt} = \\dfrac{dA}{dx} \\div \\dfrac{dx}{dt}$', '$\\dfrac{dA}{dt} = \\dfrac{dx}{dA} \\times \\dfrac{dx}{dt}$', '$\\dfrac{dA}{dt} = \\dfrac{dx}{dt} \\div \\dfrac{dA}{dx}$'], y: 'The two $dx$ parts sit diagonally, which is how you know it is the right way round.'},
      {q: 'You know $\\dfrac{dV}{dt}$, and want $\\dfrac{dS}{dt}$. Both $V$ and $S$ are in terms of $r$.', o: ['$\\dfrac{dS}{dt} = \\dfrac{dS}{dr} \\times \\dfrac{dr}{dV} \\times \\dfrac{dV}{dt}$', '$\\dfrac{dS}{dt} = \\dfrac{dS}{dr} \\times \\dfrac{dV}{dr} \\times \\dfrac{dV}{dt}$', '$\\dfrac{dS}{dt} = \\dfrac{dr}{dS} \\times \\dfrac{dr}{dV} \\times \\dfrac{dV}{dt}$', '$\\dfrac{dS}{dt} = \\dfrac{dS}{dr} \\times \\dfrac{dr}{dV} \\div \\dfrac{dV}{dt}$'], y: 'Each bottom matches the next top. $\\dfrac{dr}{dV}$ is $\\dfrac{dV}{dr}$ flipped.'}],
    parts: [{kind: 'pick', prompt: '{q} What do you write?', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {q: 'A cube of side $x$ cm grows so that $\\frac{dx}{dt} = 0.2$. Find $\\frac{dV}{dt}$ when $x = 4$.', a: 9.6, n: [{v: 12.8, note: 'That uses $V$. You need $\\frac{dV}{dx} = 3x^2$.'}, {v: 240, note: 'Multiply by $\\frac{dx}{dt}$, do not divide.'}], m: '$\\frac{dV}{dt} = 3x^2 \\times 0.2 = 48 \\times 0.2$'},
      {q: 'The area of a circle grows at 12 cm² a second. Find $\\frac{dr}{dt}$ when $r = 3$, to 3 significant figures.', a: 0.637, n: [{v: 0.424, note: 'That uses $A$. You need $\\frac{dA}{dr} = 2\\pi r$.'}, {v: 226, note: 'Divide by $\\frac{dA}{dr}$, do not multiply.'}], m: '$\\frac{dr}{dt} = 12 \\div 2\\pi r = 12 \\div 6\\pi$'},
      {q: 'A sphere is filled at 50 cm³ a second. Find $\\frac{dr}{dt}$ when $r = 5$, to 3 significant figures.', a: 0.159, n: [{v: 0.0955, note: 'That uses $V$. You need $\\frac{dV}{dr} = 4\\pi r^2$.'}], m: '$\\frac{dr}{dt} = 50 \\div 4\\pi r^2 = 50 \\div 100\\pi$'}],
    parts: [{kind: 'num', prompt: '{q}', label: '', answer: '{a}', tol: 0.0006, near: '{n}', model: '{m}'}]}
},
{id: 'ma-dyn', name: 'Differentiating y terms', subj: 'maths', topic: 'Implicit differentiation', spec: '1.7.4', tier: 1, start: 'Q', replaces: ['d/dx y^n'],
  why: 'Every $y$ term picks up a $\\frac{dy}{dx}$. In 2024 most people expanded $(x + y)^3$ when the chain rule does it in one line.',
  Q: {cases: [
      {q: 'y^3', o: ['$3y^2\\dfrac{dy}{dx}$', '$3y^2$', '$3\\left(\\dfrac{dy}{dx}\\right)^2$', '$y^3\\dfrac{dy}{dx}$']}, {q: '\\sin y', o: ['$\\cos y\\,\\dfrac{dy}{dx}$', '$\\cos y$', '$-\\cos y\\,\\dfrac{dy}{dx}$', '$\\cos\\left(\\dfrac{dy}{dx}\\right)$']},
      {q: 'e^{2y}', o: ['$2e^{2y}\\dfrac{dy}{dx}$', '$2e^{2y}$', '$e^{2y}\\dfrac{dy}{dx}$', '$2ye^{2y}\\dfrac{dy}{dx}$']}, {q: '\\ln y', o: ['$\\dfrac1y\\dfrac{dy}{dx}$', '$\\dfrac1y$', '$\\dfrac{1}{dy/dx}$', '$y\\,\\dfrac{dy}{dx}$']}],
    parts: [{kind: 'pick', prompt: 'Differentiate ${q}$ with respect to $x$.', options: '{o}', answer: 0, why: 'Differentiate as normal, then multiply by $\\frac{dy}{dx}$ because it is the chain rule.'}]},
  K: {cases: [
      {q: '(x + y)^3', o: ['$3(x + y)^2\\left(1 + \\dfrac{dy}{dx}\\right)$', '$3(x + y)^2\\dfrac{dy}{dx}$', '$3(x + y)^2$', '$3x^2 + 3y^2\\dfrac{dy}{dx}$'], y: 'The inside differentiates to $1 + \\frac{dy}{dx}$. Dropping the 1 was the common slip.'},
      {q: '(2x - y)^2', o: ['$2(2x - y)\\left(2 - \\dfrac{dy}{dx}\\right)$', '$2(2x - y)\\left(2 - y\\right)$', '$-2(2x - y)\\dfrac{dy}{dx}$', '$8x - 2y\\dfrac{dy}{dx}$'], y: 'The inside differentiates to $2 - \\frac{dy}{dx}$.'},
      {q: '\\sin(x + y)', o: ['$\\cos(x + y)\\left(1 + \\dfrac{dy}{dx}\\right)$', '$\\cos(x + y)\\dfrac{dy}{dx}$', '$\\cos x + \\cos y\\,\\dfrac{dy}{dx}$', '$\\cos\\left(1 + \\dfrac{dy}{dx}\\right)$'], y: 'The inside differentiates to $1 + \\frac{dy}{dx}$.'}],
    parts: [{kind: 'pick', prompt: 'Differentiate ${q}$ with respect to $x$.', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-dxy', name: 'Differentiating x times y', subj: 'maths', topic: 'Implicit differentiation', spec: '1.7.4', tier: 1, start: 'Q', replaces: ['d/dx xy'],
  why: 'It is a product, so there are two terms. With a minus in front, both of them change sign.',
  Q: {cases: [
      {q: 'xy', o: ['$y + x\\dfrac{dy}{dx}$', '$x\\dfrac{dy}{dx}$', '$\\dfrac{dy}{dx}$', '$x + y\\dfrac{dy}{dx}$']}, {q: '3x^2y', o: ['$6xy + 3x^2\\dfrac{dy}{dx}$', '$6x\\dfrac{dy}{dx}$', '$6xy\\dfrac{dy}{dx}$', '$6x + 3x^2\\dfrac{dy}{dx}$']},
      {q: 'xy^2', o: ['$y^2 + 2xy\\dfrac{dy}{dx}$', '$2xy\\dfrac{dy}{dx}$', '$y^2 + 2xy$', '$2y\\dfrac{dy}{dx}$']}],
    parts: [{kind: 'pick', prompt: 'Differentiate ${q}$ with respect to $x$.', options: '{o}', answer: 0, why: 'Product rule: the $x$ part differentiated times $y$, plus the $x$ part times the $y$ part differentiated.'}]},
  K: {cases: [
      {q: 'y^2 - 2xy', o: ['$2y\\dfrac{dy}{dx} - 2y - 2x\\dfrac{dy}{dx}$', '$2y\\dfrac{dy}{dx} - 2y + 2x\\dfrac{dy}{dx}$', '$2y\\dfrac{dy}{dx} - 2x\\dfrac{dy}{dx}$', '$2y - 2y - 2x\\dfrac{dy}{dx}$'], y: 'The minus goes on both parts of the product rule. This exact slip lost marks in 2023.'},
      {q: 'x^2 - xy^2', o: ['$2x - y^2 - 2xy\\dfrac{dy}{dx}$', '$2x - y^2 + 2xy\\dfrac{dy}{dx}$', '$2x - 2xy\\dfrac{dy}{dx}$', '$2x - y^2 - 2xy$'], y: 'The minus goes on both parts of the product rule.'},
      {q: 'e^{xy}', o: ['$e^{xy}\\left(y + x\\dfrac{dy}{dx}\\right)$', '$e^{xy}\\left(1 + \\dfrac{dy}{dx}\\right)$', '$ye^{xy}$', '$e^{xy}\\dfrac{dy}{dx}$'], y: 'Chain rule, and the power $xy$ needs the product rule.'}],
    parts: [{kind: 'pick', prompt: 'Differentiate ${q}$ with respect to $x$.', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-vertical', name: 'Tangents parallel to an axis', subj: 'maths', topic: 'Parametric and implicit curves', spec: '1.7.4', tier: 1, start: 'Q',
  why: 'A vertical tangent means the bottom of $\\frac{dy}{dx}$ is 0. People set the top to 0 by habit.',
  Q: {cases: [
      {q: 'A curve has parametric equations in $t$. The tangent is parallel to the $y$-axis.', o: ['$\\dfrac{dx}{dt} = 0$', '$\\dfrac{dy}{dt} = 0$', '$x = 0$', '$t = 0$'], y: 'Vertical means $x$ has stopped changing for a moment.'},
      {q: 'A curve has parametric equations in $t$. The tangent is parallel to the $x$-axis.', o: ['$\\dfrac{dy}{dt} = 0$', '$\\dfrac{dx}{dt} = 0$', '$y = 0$', '$t = 0$'], y: 'Horizontal means $y$ has stopped changing for a moment.'},
      {q: 'A curve has $\\dfrac{dy}{dx} = \\dfrac{2x - y}{x - 2y}$. The tangent is parallel to the $y$-axis.', o: ['$x - 2y = 0$', '$2x - y = 0$', '$x = 0$', '$2x - y = x - 2y$'], y: 'A vertical tangent has the denominator equal to 0.'}],
    parts: [{kind: 'pick', prompt: '{q} What do you set equal to 0?', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {q: '$x = t^2 - 4t,\\ y = t^3$', w: 'y', a: 2, n: [{v: 0, note: 'That comes from $\\frac{dy}{dt} = 0$, which is a horizontal tangent.'}], m: '$\\frac{dx}{dt} = 2t - 4 = 0$'},
      {q: '$x = t^3 + t,\\ y = t^2 - 6t$', w: 'x', a: 3, n: [{v: 0, note: '$\\frac{dy}{dt} = 2t - 6$. Set it to 0.'}, {v: 6, note: 'That comes from $y = 0$.'}], m: '$\\frac{dy}{dt} = 2t - 6 = 0$'},
      {q: '$x = t - 4\\sqrt t,\\ y = t^2 + 1$ for $t > 0$', w: 'y', a: 4, n: [{v: 16, note: 'That comes from $x = 0$.'}], m: '$\\frac{dx}{dt} = 1 - \\frac{2}{\\sqrt t} = 0$, so $\\sqrt t = 2$.'}],
    parts: [{kind: 'num', prompt: '{q}. Find the value of $t$ where the tangent is parallel to the ${w}$-axis.', label: '$t =$', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]}
},
{id: 'ma-rhszero', name: 'What a constant differentiates to', subj: 'maths', topic: 'Implicit differentiation', spec: '1.7.4', tier: 1, start: 'Q',
  why: 'Leaving the 7 on the right side was the first slip listed for the 2023 implicit question.',
  J: [{kind: 'multi', prompt: 'Which of these differentiate to 0? Tap every one.', need: 3, options: ['$e^2$', '$\\ln 5$', '$\\pi^3$', '$e^{2x}$', '$\\ln x$', '$5x$'], answers: [0, 1, 2], why: 'They are just numbers. There is no $x$ in them.'}],
  Q: {cases: [
      {q: 'x^2 + 3xy = 7', o: ['$2x + 3y + 3x\\dfrac{dy}{dx} = 0$', '$2x + 3y + 3x\\dfrac{dy}{dx} = 7$', '$2x + 3x\\dfrac{dy}{dx} = 0$', '$2x + 3\\dfrac{dy}{dx} = 0$'], y: 'The 7 goes to 0, and $3xy$ needs the product rule.'},
      {q: 'y^2 + 4x = \\ln 5', o: ['$2y\\dfrac{dy}{dx} + 4 = 0$', '$2y\\dfrac{dy}{dx} + 4 = \\dfrac15$', '$2y + 4 = 0$', '$2y\\dfrac{dy}{dx} + 4 = \\ln 5$'], y: '$\\ln 5$ is a number, so it goes to 0.'},
      {q: 'x^3 - y^3 = e^2', o: ['$3x^2 - 3y^2\\dfrac{dy}{dx} = 0$', '$3x^2 - 3y^2\\dfrac{dy}{dx} = e^2$', '$3x^2 - 3y^2\\dfrac{dy}{dx} = 2e$', '$3x^2 - 3y^2 = 0$'], y: '$e^2$ is a number, so it goes to 0.'}],
    parts: [{kind: 'pick', prompt: 'Differentiate ${q}$ with respect to $x$.', options: '{o}', answer: 0, why: '{y}'}]}
}
);
// ---------- Integration ----------
CARDS.push(
{id: 'ma-intsin', name: 'Integrating sin and cos', subj: 'maths', topic: 'Standard integrals', spec: '1.8.1', tier: 1, start: 'Q', replaces: ['∫ cos kx dx', '∫ sin kx dx'],
  why: 'Integrating sine gives the minus sign, and you divide by the number in front of $x$.',
  Q: {cases: [
      {q: '\\sin 4x', o: ['$-\\frac14\\cos 4x + c$', '$\\frac14\\cos 4x + c$', '$-4\\cos 4x + c$', '$4\\cos 4x + c$']}, {q: '\\cos 5x', o: ['$\\frac15\\sin 5x + c$', '$-\\frac15\\sin 5x + c$', '$5\\sin 5x + c$', '$-5\\sin 5x + c$']},
      {q: '6\\sin 2x', o: ['$-3\\cos 2x + c$', '$3\\cos 2x + c$', '$-12\\cos 2x + c$', '$12\\cos 2x + c$']}, {q: '\\sin\\frac x3', o: ['$-3\\cos\\frac x3 + c$', '$-\\frac13\\cos\\frac x3 + c$', '$3\\cos\\frac x3 + c$', '$\\frac13\\cos\\frac x3 + c$']}],
    parts: [{kind: 'pick', prompt: 'Find $\\displaystyle\\int {q}\\,dx$.', options: '{o}', answer: 0, why: 'Check by differentiating: it should take you back to the start, sign included.'}]},
  K: {cases: [
      {q: '\\int_0^{\\frac{\\pi}{4}} \\sin 2x\\,dx', a: 0.5, t: '1/2', n: [{v: -0.5, note: 'Integrating sine gives minus cosine. The curve is above the axis here, so it must be positive.'}, {v: 2, note: 'Divide by the 2, do not multiply.'}], m: '$\\left[-\\frac12\\cos 2x\\right] = 0 - \\left(-\\frac12\\right)$'},
      {q: '\\int_0^{\\pi} \\sin\\frac x2\\,dx', a: 2, t: '2', n: [{v: -2, note: 'Integrating sine gives minus cosine.'}, {v: 0.5, note: 'Dividing by $\\frac12$ doubles it.'}], m: '$\\left[-2\\cos\\frac x2\\right] = 0 - (-2)$'},
      {q: '\\int_0^{\\frac{\\pi}{6}} \\sin 3x\\,dx', a: 0.33333, t: '1/3', n: [{v: -0.33333, note: 'Integrating sine gives minus cosine.'}, {v: 3, note: 'Divide by the 3, do not multiply.'}, {v: 0, note: '$\\cos 0$ is 1, so the lower limit is not 0.'}], m: '$\\left[-\\frac13\\cos 3x\\right] = 0 - \\left(-\\frac13\\right)$'}],
    parts: [{kind: 'num', prompt: 'Find the exact value of $\\displaystyle {q}$.', label: '', answer: '{a}', answerText: '{t}', tol: 0.0004, near: '{n}', model: '{m}'}]}
},
{id: 'ma-intangle', name: 'The angle stays the same', subj: 'maths', topic: 'Standard integrals', spec: '1.8.1', tier: 1, start: 'Q',
  why: 'Your slip on 16 December: the $12x$ has to still be $12x$ at the end. Only the number in front changes.',
  Q: {cases: [
      {q: '\\frac12\\cos 12x', o: ['$\\frac{1}{24}\\sin 12x + c$', '$\\frac12\\sin 12x + c$', '$\\frac{1}{24}\\sin x + c$', '$6\\sin 12x + c$'], y: '$\\frac12 \\times \\frac{1}{12} = \\frac{1}{24}$, and the angle does not move.'},
      {q: '3\\cos 6x', o: ['$\\frac12\\sin 6x + c$', '$18\\sin 6x + c$', '$\\frac12\\sin x + c$', '$3\\sin 6x + c$'], y: '$3 \\times \\frac16 = \\frac12$, and the angle does not move.'},
      {q: '\\frac14\\cos\\frac x2', o: ['$\\frac12\\sin\\frac x2 + c$', '$\\frac18\\sin\\frac x2 + c$', '$\\frac12\\sin x + c$', '$\\frac14\\sin\\frac x2 + c$'], y: '$\\frac14 \\div \\frac12 = \\frac12$, and the angle does not move.'}],
    parts: [{kind: 'pick', prompt: 'Find $\\displaystyle\\int {q}\\,dx$.', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {q: '\\int \\frac12(1 - \\cos 4x)\\,dx = \\frac x2 - k\\sin 4x + c', a: 0.125, t: '1/8', n: [{v: 0.5, note: 'Divide by the 4 as well.'}, {v: 0.25, note: 'The $\\frac12$ outside multiplies it as well.'}, {v: 2, note: 'Divide by the 4, do not multiply.'}], m: '$\\frac12 \\times \\frac14 = \\frac18$'},
      {q: '\\int 3(1 + \\cos 2x)\\,dx = 3x + k\\sin 2x + c', a: 1.5, t: '3/2', n: [{v: 3, note: 'Divide by the 2 as well.'}, {v: 6, note: 'Divide by the 2, do not multiply.'}], m: '$3 \\times \\frac12 = \\frac32$'},
      {q: '\\int 4\\cos^2 5x\\,dx = 2x + k\\sin 10x + c', a: 0.2, t: '1/5', n: [{v: 2, note: 'Divide by the 10 as well.'}, {v: 0.4, note: 'The angle has doubled to $10x$, so divide by 10.'}], m: '$4\\cos^2 5x = 2 + 2\\cos 10x$, and $2 \\times \\frac{1}{10} = \\frac15$.'}],
    parts: [{kind: 'num', prompt: '$\\displaystyle {q}$. Find $k$.', label: '$k =$', answer: '{a}', answerText: '{t}', tol: 0.0005, near: '{n}', model: '{m}'}]}
},
{id: 'ma-intexp', name: 'Integrating e to a power', subj: 'maths', topic: 'Standard integrals', spec: '1.8.1', tier: 1, start: 'Q', replaces: ['∫ e^(kx) dx'],
  why: 'On 16 December you lost this as the $v$ in integration by parts. Divide by the number in the power, sign included.',
  Q: {cases: [
      {q: '\\dfrac{dv}{dx} = e^{-3x}', w: 'v', o: ['$-\\frac13e^{-3x}$', '$-3e^{-3x}$', '$\\frac13e^{-3x}$', '$e^{-3x}$'], y: 'Divide by $-3$.'},
      {q: '\\dfrac{dv}{dx} = e^{\\frac x2}', w: 'v', o: ['$2e^{\\frac x2}$', '$\\frac12e^{\\frac x2}$', '$e^{\\frac x2}$', '$-2e^{\\frac x2}$'], y: 'Dividing by $\\frac12$ doubles it.'},
      {q: '\\dfrac{dy}{dx} = 4e^{2x}', w: 'y', o: ['$2e^{2x} + c$', '$8e^{2x} + c$', '$4e^{2x} + c$', '$2e^{x} + c$'], y: 'Divide by 2. The power does not change.'}],
    parts: [{kind: 'pick', prompt: '${q}$. What is ${w}$?', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {q: '\\int_0^{\\ln 2} e^{-x}\\,dx', a: 0.5, t: '1/2', n: [{v: -0.5, note: 'The minus sign comes from dividing by $-1$. Take care with the lower limit.'}, {v: -1.5, note: '$e^{-0} = 1$, so subtracting $-1$ adds 1.'}], m: '$\\left[-e^{-x}\\right] = -\\frac12 + 1$'},
      {q: '\\int_0^{\\ln 3} e^{2x}\\,dx', a: 4, t: '4', n: [{v: 16, note: 'Divide by the 2, do not multiply.'}, {v: 4.5, note: 'The lower limit gives $\\frac12$, not 0.'}, {v: 2.5, note: '$e^{2\\ln 3} = 9$, not 6.'}], m: '$\\left[\\frac12e^{2x}\\right] = \\frac92 - \\frac12$'},
      {q: '\\int_0^{\\ln 4} e^{-\\frac x2}\\,dx', a: 1, t: '1', n: [{v: 0.25, note: 'Dividing by $-\\frac12$ gives $-2$.'}, {v: -1, note: '$\\left[-2e^{-\\frac x2}\\right]$, and subtracting $-2$ adds 2.'}], m: '$\\left[-2e^{-\\frac x2}\\right] = -1 + 2$'}],
    parts: [{kind: 'num', prompt: 'Find the exact value of $\\displaystyle {q}$.', label: '', answer: '{a}', answerText: '{t}', tol: 0.0005, near: '{n}', model: '{m}'}]}
},
{id: 'ma-intln', name: 'When an integral gives a log', subj: 'maths', topic: 'Standard integrals', spec: '1.8.1', tier: 1, start: 'Q', replaces: ['∫ 1/x dx', '∫ 1/(ax + b) dx'],
  why: 'Divide by the number in front of $x$, and only use a log when the bottom is a single linear bracket.',
  Q: {cases: [
      {q: '\\dfrac{1}{2x + 1}', o: ['$\\frac12\\ln|2x + 1| + c$', '$\\ln|2x + 1| + c$', '$2\\ln|2x + 1| + c$', '$-\\dfrac{1}{(2x + 1)^2} + c$']}, {q: '\\dfrac{6}{3x - 2}', o: ['$2\\ln|3x - 2| + c$', '$6\\ln|3x - 2| + c$', '$18\\ln|3x - 2| + c$', '$\\frac12\\ln|3x - 2| + c$']},
      {q: '\\dfrac{5}{x}', o: ['$5\\ln|x| + c$', '$\\ln|5x| + c$', '$\\frac15\\ln|x| + c$', '$-\\dfrac{5}{x^2} + c$']}, {q: '\\dfrac{1}{4x}', o: ['$\\frac14\\ln|x| + c$', '$\\ln|4x| + c$', '$4\\ln|x| + c$', '$-\\dfrac{1}{4x^2} + c$']}],
    parts: [{kind: 'pick', prompt: 'Find $\\displaystyle\\int {q}\\,dx$.', options: '{o}', answer: 0, why: 'Check by differentiating. The chain rule brings the number back out.'}]},
  K: [{kind: 'multi', prompt: 'Which of these integrate to a logarithm? Tap every one.', need: 3, options: ['$\\dfrac{1}{3x - 1}$', '$\\dfrac{x}{x^2 + 4}$', '$\\dfrac{e^x}{e^x + 1}$', '$\\dfrac{1}{(x + 2)^2}$', '$\\dfrac{1}{\\sqrt x}$', '$\\dfrac{x}{(x^2 + 4)^2}$'], answers: [0, 1, 2], why: 'The top has to be a multiple of the derivative of the whole bottom. If the bottom is squared or rooted, treat it as a power.'}]
},
{id: 'ma-intlnminus', name: 'The hidden minus in a log integral', subj: 'maths', topic: 'Partial fractions in integration', spec: '1.8.5', tier: 1, start: 'Q', replaces: ['∫ 1/(b - ax) dx'],
  why: 'After partial fractions one bracket is often $b - ax$. Dividing by $-a$ is the sign everybody forgets.',
  Q: {cases: [
      {q: '\\dfrac{1}{5 - 2x}', o: ['$-\\frac12\\ln|5 - 2x| + c$', '$\\frac12\\ln|5 - 2x| + c$', '$\\ln|5 - 2x| + c$', '$-2\\ln|5 - 2x| + c$']}, {q: '\\dfrac{3}{1 - x}', o: ['$-3\\ln|1 - x| + c$', '$3\\ln|1 - x| + c$', '$-\\frac13\\ln|1 - x| + c$', '$3\\ln|x - 1| + c$']},
      {q: '\\dfrac{8}{7 - 4x}', o: ['$-2\\ln|7 - 4x| + c$', '$2\\ln|7 - 4x| + c$', '$8\\ln|7 - 4x| + c$', '$-32\\ln|7 - 4x| + c$']}],
    parts: [{kind: 'pick', prompt: 'Find $\\displaystyle\\int {q}\\,dx$.', options: '{o}', answer: 0, why: 'The number in front of $x$ is negative, so you divide by a negative.'}]},
  K: {cases: [
      {q: '\\int_0^2 \\dfrac{1}{5 - 2x}\\,dx', w: '\\ln 5', a: 0.5, t: '1/2', n: [{v: -0.5, note: 'Divide by $-2$. The curve is above the axis, so the answer is positive.'}, {v: 1, note: 'Divide by the $-2$ as well.'}], m: '$\\left[-\\frac12\\ln|5 - 2x|\\right] = 0 + \\frac12\\ln 5$'},
      {q: '\\int_0^1 \\dfrac{6}{4 - 3x}\\,dx', w: '\\ln 4', a: 2, t: '2', n: [{v: -2, note: 'Divide by $-3$. The curve is above the axis, so the answer is positive.'}, {v: 6, note: 'Divide by the $-3$ as well.'}], m: '$\\left[-2\\ln|4 - 3x|\\right] = 0 + 2\\ln 4$'},
      {q: '\\int_1^2 \\dfrac{3}{3 - x}\\,dx', w: '\\ln 2', a: 3, t: '3', n: [{v: -3, note: 'Divide by $-1$. The curve is above the axis, so the answer is positive.'}], m: '$\\left[-3\\ln|3 - x|\\right] = 0 + 3\\ln 2$'}],
    parts: [{kind: 'num', prompt: '$\\displaystyle {q} = k{w}$. Find $k$.', label: '$k =$', answer: '{a}', answerText: '{t}', tol: 0.0005, near: '{n}', model: '{m}'}]}
},
{id: 'ma-below', name: 'Areas below the axis', subj: 'maths', topic: 'Definite integrals and areas', spec: '1.8.2', tier: 1, start: 'Q', replaces: ['A region below the x-axis gives an integral that is'],
  why: 'Integrating straight across lets the parts cancel. Find where the curve crosses first, then add the sizes.',
  J: [{kind: 'pick', prompt: 'The shaded region is partly above and partly below the $x$-axis. How do you find its total area?', plot: {x: [-0.5, 5.5], y: [-3, 5], curves: ['(x-1)*(x-4)'], shade: {f: '(x-1)*(x-4)', from: 0, to: 4}}, options: ['Split it where the curve crosses, and make the negative part positive', 'Integrate from 0 to 4 in one go and make the answer positive', 'Integrate from 0 to 4 in one go and double the answer', 'Split it where the curve crosses, and add the two signed answers'], answer: 0, why: 'Below the axis the integral comes out negative, so in one go it takes away from the rest.'}],
  Q: {cases: [
      {q: '$\\displaystyle\\int_0^2 f(x)\\,dx = -3$ and $\\displaystyle\\int_2^5 f(x)\\,dx = 7$, and the curve crosses the axis at $x = 2$.', a: 10, n: [{v: 4, note: 'That is the integral from 0 to 5. The areas add: $3 + 7$.'}], m: '$3 + 7$'},
      {q: '$\\displaystyle\\int_{-1}^1 f(x)\\,dx = 6$ and $\\displaystyle\\int_1^3 f(x)\\,dx = -6$, and the curve crosses the axis at $x = 1$.', a: 12, n: [{v: 0, note: 'The integral from $-1$ to 3 is 0, but the area is not. The areas add: $6 + 6$.'}], m: '$6 + 6$'}],
    parts: [{kind: 'num', prompt: '{q} Find the total area between the curve and the $x$-axis.', label: 'Area', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]},
  K: {cases: [
      {q: '$y = \\cos x$ from $x = 0$ to $x = \\pi$', a: 2, t: '2', n: [{v: 0, note: 'The two halves cancelled. Split it at $x = \\frac{\\pi}{2}$.'}], m: 'From 0 to $\\frac{\\pi}{2}$ it is 1. From $\\frac{\\pi}{2}$ to $\\pi$ it is $-1$.'},
      {q: '$y = x^3$ from $x = -1$ to $x = 1$', a: 0.5, t: '1/2', n: [{v: 0, note: 'The two halves cancelled. Split it at $x = 0$.'}, {v: 0.25, note: 'That is one side only.'}], m: 'Each side has area $\\frac14$.'},
      {q: '$y = 2x - 4$ from $x = 0$ to $x = 5$', a: 13, t: '13', n: [{v: 5, note: 'The parts cancelled. Split it at $x = 2$.'}], m: 'Below the axis there is a triangle of area 4, and above it one of area 9.'}],
    parts: [{kind: 'num', prompt: 'Find the total area between {q} and the $x$-axis.', label: 'Area', answer: '{a}', answerText: '{t}', tol: 0.0005, near: '{n}', model: '{m}'}]}
},
{id: 'ma-paramarea', name: 'Area under a parametric curve', subj: 'maths', topic: 'Definite integrals and areas', spec: '1.8.2', tier: 1, start: 'Q', replaces: ['Area under a parametric curve'],
  why: 'The hardest question of 2022 averaged 1.9 out of 9. The formula and the $t$ limits are the first marks.',
  J: [{kind: 'pick', prompt: 'A curve is given by $x$ and $y$ in terms of $t$. Which integral gives the area under it?', options: ['$\\displaystyle\\int y\\,\\frac{dx}{dt}\\,dt$', '$\\displaystyle\\int y\\,\\frac{dy}{dt}\\,dt$', '$\\displaystyle\\int x\\,\\frac{dy}{dt}\\,dt$', '$\\displaystyle\\int y\\,dt$'], answer: 0, why: 'It is $\\int y\\,dx$ with $dx$ replaced by $\\frac{dx}{dt}\\,dt$. The limits have to become $t$ values as well.'}],
  Q: {cases: [
      {q: '$x = t^2,\\ y = \\dfrac1t$ for $t > 0$', w: '$x = 1$ to $x = 9$', o: ['$\\displaystyle\\int_1^3 2\\,dt$', '$\\displaystyle\\int_1^9 2\\,dt$', '$\\displaystyle\\int_1^3 \\frac1t\\,dt$', '$\\displaystyle\\int_1^9 \\frac1t\\,dt$'], y: '$\\frac1t \\times 2t = 2$. At $x = 1$, $t = 1$ and at $x = 9$, $t = 3$.'},
      {q: '$x = 2t + 1,\\ y = t^2$', w: '$x = 1$ to $x = 5$', o: ['$\\displaystyle\\int_0^2 2t^2\\,dt$', '$\\displaystyle\\int_1^5 2t^2\\,dt$', '$\\displaystyle\\int_0^2 t^2\\,dt$', '$\\displaystyle\\int_0^2 2t(2t + 1)\\,dt$'], y: '$t^2 \\times 2 = 2t^2$. At $x = 1$, $t = 0$ and at $x = 5$, $t = 2$.'},
      {q: '$x = e^t,\\ y = t$', w: '$x = 1$ to $x = e^2$', o: ['$\\displaystyle\\int_0^2 te^t\\,dt$', '$\\displaystyle\\int_1^{e^2} te^t\\,dt$', '$\\displaystyle\\int_0^2 t\\,dt$', '$\\displaystyle\\int_0^2 e^t\\,dt$'], y: '$t \\times e^t$. At $x = 1$, $t = 0$ and at $x = e^2$, $t = 2$.'}],
    parts: [{kind: 'pick', prompt: '{q}. Which integral gives the area under the curve from {w}?', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {q: '$x = 3\\cos t,\\ y = 2\\sin t$, from $x = 0$ to $x = 3$', o: ['$\\displaystyle\\int_{\\frac{\\pi}{2}}^{0} -6\\sin^2 t\\,dt$', '$\\displaystyle\\int_{0}^{\\frac{\\pi}{2}} -6\\sin^2 t\\,dt$', '$\\displaystyle\\int_{0}^{3} -6\\sin^2 t\\,dt$', '$\\displaystyle\\int_{0}^{\\frac{\\pi}{2}} 6\\sin t\\cos t\\,dt$'], y: '$x = 0$ is $t = \\frac{\\pi}{2}$, so that is the lower limit even though it is bigger. Swapping the limits then removes the minus sign.'},
      {q: '$x = 4 - t^2,\\ y = t$ for $t \\ge 0$, from $x = 0$ to $x = 4$', o: ['$\\displaystyle\\int_{2}^{0} -2t^2\\,dt$', '$\\displaystyle\\int_{0}^{2} -2t^2\\,dt$', '$\\displaystyle\\int_{0}^{4} -2t^2\\,dt$', '$\\displaystyle\\int_{0}^{2} (4 - t^2)\\,dt$'], y: '$x = 0$ is $t = 2$ and $x = 4$ is $t = 0$. Keep them in that order.'}],
    parts: [{kind: 'pick', prompt: 'A curve above the $x$-axis has {q}. Which integral gives the area under it?', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-limitsum', name: 'The limit of a sum', subj: 'maths', topic: 'Limit of a sum', spec: '1.8.3', tier: 1, start: 'Q', replaces: ['The limit as δx -> 0 of the sum of y δx from x = a to x = b'],
  why: 'Many skipped it in 2022. In 2022 and 2025 marks went on missing limits and a missing $dx$.',
  Q: {cases: [
      {q: '\\lim_{\\delta x \\to 0} \\sum_{x=1}^{3} \\frac2x\\,\\delta x', o: ['$\\displaystyle\\int_1^3 \\frac2x\\,dx$', '$\\displaystyle\\int_0^3 \\frac2x\\,dx$', '$\\displaystyle\\int \\frac2x\\,dx$', '$\\displaystyle\\sum_{1}^{3} \\frac2x\\,dx$']},
      {q: '\\lim_{\\delta x \\to 0} \\sum_{x=2}^{5} \\frac{1}{\\sqrt x}\\,\\delta x', o: ['$\\displaystyle\\int_2^5 \\frac{1}{\\sqrt x}\\,dx$', '$\\displaystyle\\int_0^5 \\frac{1}{\\sqrt x}\\,dx$', '$\\displaystyle\\int_2^5 \\frac{1}{\\sqrt x}$', '$\\displaystyle\\int \\frac{1}{\\sqrt x}\\,dx$']}],
    parts: [{kind: 'pick', prompt: 'Write $\\displaystyle {q}$ as an integral.', options: '{o}', answer: 0, why: 'The sum becomes $\\int$, $\\delta x$ becomes $dx$, and the $x$ values are the limits.'}]},
  K: {cases: [
      {q: '\\lim_{\\delta x \\to 0} \\sum_{x=0}^{2} 3x^2\\,\\delta x', a: 8, t: '8', n: [{v: 12, note: 'Integrate it. Do not just put the 2 in.'}], m: '$\\int_0^2 3x^2\\,dx = \\left[x^3\\right] = 8$'},
      {q: '\\lim_{\\delta x \\to 0} \\sum_{x=1}^{4} \\frac{1}{\\sqrt x}\\,\\delta x', a: 2, t: '2', n: [{v: 0.5, note: 'Integrating $x^{-\\frac12}$ divides by $\\frac12$, which gives $2\\sqrt x$.'}], m: '$\\int_1^4 x^{-\\frac12}\\,dx = \\left[2\\sqrt x\\right] = 4 - 2$'},
      {q: '\\lim_{\\delta x \\to 0} \\sum_{x=1}^{3} 4x\\,\\delta x', a: 16, t: '16', n: [{v: 18, note: 'The lower limit gives 2, not 0.'}], m: '$\\int_1^3 4x\\,dx = \\left[2x^2\\right] = 18 - 2$'}],
    parts: [{kind: 'num', prompt: 'Find the exact value of $\\displaystyle {q}$.', label: '', answer: '{a}', answerText: '{t}', tol: 0.0005, near: '{n}', model: '{m}'}]}
},
{id: 'ma-fof', name: 'When the top is the derivative of the bottom', subj: 'maths', topic: 'Reverse chain rule', spec: '1.8.4', tier: 1, start: 'Q', replaces: ['∫ (f\'(x))/(f(x)) dx'],
  why: 'Spotting this saves a whole substitution. Check the number in front.',
  Q: {cases: [
      {q: '\\dfrac{2x}{x^2 + 1}', o: ['$\\ln(x^2 + 1) + c$', '$2\\ln(x^2 + 1) + c$', '$2x\\ln(x^2 + 1) + c$', '$\\frac12\\ln(x^2 + 1) + c$'], y: 'The top is exactly the derivative of the bottom.'},
      {q: '\\dfrac{x}{x^2 + 3}', o: ['$\\frac12\\ln(x^2 + 3) + c$', '$\\ln(x^2 + 3) + c$', '$2\\ln(x^2 + 3) + c$', '$x\\ln(x^2 + 3) + c$'], y: 'The bottom differentiates to $2x$, so the top is half of it.'},
      {q: '\\dfrac{e^{2x}}{e^{2x} + 5}', o: ['$\\frac12\\ln(e^{2x} + 5) + c$', '$\\ln(e^{2x} + 5) + c$', '$2\\ln(e^{2x} + 5) + c$', '$\\frac{x}{5} + c$'], y: 'The bottom differentiates to $2e^{2x}$, so the top is half of it.'}],
    parts: [{kind: 'pick', prompt: 'Find $\\displaystyle\\int {q}\\,dx$.', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {q: '\\dfrac{\\cos x}{3 + 2\\sin x}', o: ['$\\frac12\\ln|3 + 2\\sin x| + c$', '$\\ln|3 + 2\\sin x| + c$', '$-\\frac12\\ln|3 + 2\\sin x| + c$', '$\\frac12\\ln|2\\cos x| + c$'], y: 'The bottom differentiates to $2\\cos x$.'},
      {q: '\\dfrac{x + 1}{x^2 + 2x + 7}', o: ['$\\frac12\\ln(x^2 + 2x + 7) + c$', '$\\ln(x^2 + 2x + 7) + c$', '$2\\ln(x^2 + 2x + 7) + c$', '$\\frac12\\ln(2x + 2) + c$'], y: 'The bottom differentiates to $2x + 2 = 2(x + 1)$.'},
      {q: '\\dfrac{\\sin x}{1 + \\cos x}', o: ['$-\\ln|1 + \\cos x| + c$', '$\\ln|1 + \\cos x| + c$', '$\\ln|1 + \\sin x| + c$', '$-\\ln|\\sin x| + c$'], y: 'The bottom differentiates to $-\\sin x$, so there is a minus sign.'},
      {q: '\\dfrac{1}{x\\ln x}', o: ['$\\ln|\\ln x| + c$', '$\\frac12(\\ln x)^2 + c$', '$\\ln|x\\ln x| + c$', '$\\dfrac{1}{\\ln x} + c$'], y: 'Write it as $\\dfrac{1/x}{\\ln x}$. The top is the derivative of $\\ln x$.'}],
    parts: [{kind: 'pick', prompt: 'Find $\\displaystyle\\int {q}\\,dx$.', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-revchain', name: 'A function and its derivative multiplied', subj: 'maths', topic: 'Reverse chain rule', spec: '1.8.4', tier: 1, start: 'Q', replaces: ['∫ f\'(x)(f(x))^n dx'],
  why: 'In 2022 people used parts on $\\sin^2 t\\cos t$. One piece is the derivative of the other, so it is one line.',
  Q: {cases: [
      {q: '\\cos x\\sin^3 x', o: ['$\\frac14\\sin^4 x + c$', '$-\\frac14\\sin^4 x + c$', '$\\frac14\\cos^4 x + c$', '$\\frac13\\sin^4 x + c$'], y: '$\\cos x$ is the derivative of $\\sin x$. Raise the power by one and divide by it.'},
      {q: 'x(x^2 + 1)^5', o: ['$\\frac{1}{12}(x^2 + 1)^6 + c$', '$\\frac16(x^2 + 1)^6 + c$', '$\\frac13(x^2 + 1)^6 + c$', '$\\frac{x^2}{12}(x^2 + 1)^6 + c$'], y: 'Differentiating $(x^2 + 1)^6$ gives $12x(x^2 + 1)^5$.'},
      {q: '\\sec^2 x\\tan^2 x', o: ['$\\frac13\\tan^3 x + c$', '$\\frac13\\sec^3 x + c$', '$\\frac12\\tan^3 x + c$', '$2\\tan x\\sec x + c$'], y: '$\\sec^2 x$ is the derivative of $\\tan x$.'}],
    parts: [{kind: 'pick', prompt: 'Find $\\displaystyle\\int {q}\\,dx$.', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {q: '\\sin x\\cos^4 x', o: ['$-\\frac15\\cos^5 x + c$', '$\\frac15\\cos^5 x + c$', '$-\\frac15\\sin^5 x + c$', '$-\\frac13\\cos^5 x + c$'], y: '$\\cos x$ differentiates to $-\\sin x$, so there is a minus sign.'},
      {q: 'xe^{x^2}', o: ['$\\frac12e^{x^2} + c$', '$e^{x^2} + c$', '$2e^{x^2} + c$', '$xe^{x^2} - e^{x^2} + c$'], y: '$e^{x^2}$ differentiates to $2xe^{x^2}$, so halve it. Parts does not work here.'},
      {q: '\\dfrac{(\\ln x)^2}{x}', o: ['$\\frac13(\\ln x)^3 + c$', '$\\frac12(\\ln x)^3 + c$', '$2\\ln x + c$', '$(\\ln x)^3 + c$'], y: '$\\frac1x$ is the derivative of $\\ln x$.'},
      {q: '\\dfrac{x}{\\sqrt{x^2 + 9}}', o: ['$\\sqrt{x^2 + 9} + c$', '$\\frac12\\sqrt{x^2 + 9} + c$', '$2\\sqrt{x^2 + 9} + c$', '$\\frac12\\ln(x^2 + 9) + c$'], y: '$\\sqrt{x^2 + 9}$ differentiates to $\\dfrac{x}{\\sqrt{x^2 + 9}}$. It is a power, so not a log.'}],
    parts: [{kind: 'pick', prompt: 'Find $\\displaystyle\\int {q}\\,dx$.', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-subback', name: 'Finishing a substitution', subj: 'maths', topic: 'Integration by substitution', spec: '1.8.4', tier: 1, start: 'Q',
  why: 'Your substitution questions lost 4 of the 5 marks dropped in December. No limits means go back to $x$. New limits means you do not.',
  Q: {cases: [
      {q: 'You used $u = 2x + 1$ on an integral with no limits, and have $\\frac13u^{\\frac32}$.', o: ['$\\frac13(2x + 1)^{\\frac32} + c$', '$\\frac13u^{\\frac32} + c$', '$\\frac13(2x + 1)^{\\frac32}$', '$\\frac13x^{\\frac32} + c$'], y: 'Put $x$ back, and add $c$ because there were no limits.'},
      {q: 'You used $u = x^2 + 1$ on an integral from $x = 0$ to $x = 2$. You changed the limits and have $\\left[\\frac12\\ln u\\right]$.', o: ['Put in $u = 5$ and $u = 1$', 'Put in $x = 2$ and $x = 0$ for $u$', 'Put $x^2 + 1$ back and use 5 and 1', 'Put $x^2 + 1$ back and add $c$'], y: 'The limits already match $u$, so there is no need to go back to $x$.'},
      {q: 'You used $u = \\sqrt x$ on an integral with no limits, and have $u^2 - 2\\ln(u + 1)$.', o: ['$x - 2\\ln(\\sqrt x + 1) + c$', '$u^2 - 2\\ln(u + 1) + c$', '$x^2 - 2\\ln(x + 1) + c$', '$x - 2\\ln(\\sqrt x + 1)$'], y: '$u^2 = x$. Then add $c$ because there were no limits.'}],
    parts: [{kind: 'pick', prompt: '{q} What do you do last?', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {q: 'u = x^2 + 1', w: '\\int_0^2 xe^{x^2+1}\\,dx', o: ['$\\displaystyle\\frac12\\int_1^5 e^u\\,du$', '$\\displaystyle\\frac12\\int_0^2 e^u\\,du$', '$\\displaystyle 2\\int_1^5 e^u\\,du$', '$\\displaystyle\\int_1^5 xe^u\\,du$'], y: '$x\\,dx = \\frac12du$, and the limits become 1 and 5. No $x$ is left.'},
      {q: 'u = \\sin x', w: '\\int_0^{\\frac{\\pi}{2}} \\cos x\\sin^2 x\\,dx', o: ['$\\displaystyle\\int_0^1 u^2\\,du$', '$\\displaystyle\\int_0^{\\frac{\\pi}{2}} u^2\\,du$', '$\\displaystyle\\int_0^1 u^2\\cos x\\,du$', '$\\displaystyle -\\int_0^1 u^2\\,du$'], y: '$\\cos x\\,dx = du$, and the limits become $\\sin 0 = 0$ and $\\sin\\frac{\\pi}{2} = 1$.'},
      {q: 'x = 2\\sin\\theta', w: '\\int_0^1 \\frac{1}{\\sqrt{4 - x^2}}\\,dx', o: ['$\\displaystyle\\int_0^{\\frac{\\pi}{6}} 1\\,d\\theta$', '$\\displaystyle\\int_0^1 1\\,d\\theta$', '$\\displaystyle\\int_0^{\\frac{\\pi}{6}} \\frac{1}{2\\cos\\theta}\\,d\\theta$', '$\\displaystyle\\int_0^{30} 1\\,d\\theta$'], y: '$dx = 2\\cos\\theta\\,d\\theta$ and $\\sqrt{4 - x^2} = 2\\cos\\theta$, so they cancel. When $x = 1$, $\\theta = \\frac{\\pi}{6}$, in radians.'}],
    parts: [{kind: 'pick', prompt: 'You use ${q}$ on $\\displaystyle {w}$. What does it become?', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-lnparts', name: 'Integrating ln x', subj: 'maths', topic: 'Integration by parts', spec: '1.8.7', tier: 1, start: 'Q', replaces: ['∫ ln x dx'],
  why: 'There is only one function, so you have to put in the 1 yourself.',
  Q: [{kind: 'pick', prompt: 'You need $\\displaystyle\\int \\ln x\\,dx$. How do you start?', options: ['Parts, with $u = \\ln x$ and $\\frac{dv}{dx} = 1$', 'Parts, with $u = 1$ and $\\frac{dv}{dx} = \\ln x$', 'Write down $\\frac1x + c$ straight away', 'Substitution, with $u = \\frac1x$'], answer: 0, why: '$\\frac1x$ is what you get by differentiating. With $\\frac{dv}{dx} = \\ln x$ you would need the answer already.'}],
  K: {cases: [
      {q: '\\int \\ln x\\,dx', o: ['$x\\ln x - x + c$', '$x\\ln x + x + c$', '$\\dfrac1x + c$', '$x\\ln x - 1 + c$'], y: '$x\\ln x - \\int x \\times \\frac1x\\,dx = x\\ln x - \\int 1\\,dx$.'},
      {q: '\\int_1^e \\ln x\\,dx', o: ['$1$', '$e$', '$e - 1$', '$2e - 1$'], y: '$\\left[x\\ln x - x\\right] = (e - e) - (0 - 1) = 1$.'},
      {q: '\\int \\ln 3x\\,dx', o: ['$x\\ln 3x - x + c$', '$x\\ln 3x - \\frac x3 + c$', '$3x\\ln 3x - 3x + c$', '$\\dfrac{1}{3x} + c$'], y: '$\\ln 3x$ still differentiates to $\\frac1x$, so the second part is the same as for $\\ln x$.'}],
    parts: [{kind: 'pick', prompt: 'Find $\\displaystyle {q}$.', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-whichu', name: 'Choosing u for parts', subj: 'maths', topic: 'Integration by parts', spec: '1.8.7', tier: 1, start: 'Q', replaces: ['∫ x^n e^(kx) dx by parts: u =', '∫ x^n ln x dx by parts: u ='],
  why: 'Pick the wrong one and the integral gets worse. The $\\ln$ always goes first, then the power of $x$.',
  Q: {cases: [
      {q: 'xe^{2x}', o: ['$u = x$', '$u = e^{2x}$', '$u = xe^{2x}$', '$u = 2x$'], y: '$x$ differentiates to 1, and the integral gets easier.'},
      {q: 'x^2\\ln x', o: ['$u = \\ln x$', '$u = x^2$', '$u = x^2\\ln x$', '$u = x$'], y: 'You cannot easily integrate $\\ln x$, so it has to be $u$, even though $x^2$ is there.'},
      {q: 'x\\cos 3x', o: ['$u = x$', '$u = \\cos 3x$', '$u = 3x$', '$u = \\sin 3x$'], y: '$x$ differentiates to 1, and the integral gets easier.'},
      {q: '\\dfrac{\\ln x}{x^2}', o: ['$u = \\ln x$', '$u = x^{-2}$', '$u = x^2$', '$u = \\dfrac1x$'], y: 'You cannot easily integrate $\\ln x$, so it has to be $u$. The other part is $x^{-2}$.'}],
    parts: [{kind: 'pick', prompt: 'You use parts on $\\displaystyle\\int {q}\\,dx$. What do you choose for $u$?', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {q: 'x^2e^{3x}', o: ['Parts twice, starting with $u = x^2$', 'Parts once, with $u = x^2$', 'Reverse chain rule, giving a multiple of $e^{3x}$', 'Parts twice, starting with $u = e^{3x}$'], y: 'After one go you still have $x$ in it, so you need parts again.'},
      {q: 'xe^{x^2}', o: ['Reverse chain rule, giving $\\frac12e^{x^2} + c$', 'Parts once, with $u = x$', 'Parts once, with $u = e^{x^2}$', 'Reverse chain rule, giving $e^{x^2} + c$'], y: '$x$ is half the derivative of $x^2$. Also, $e^{x^2}$ cannot be integrated on its own.'},
      {q: '\\dfrac{\\ln x}{x}', o: ['Reverse chain rule, giving $\\frac12(\\ln x)^2 + c$', 'Parts once, with $u = \\frac1x$', 'Reverse chain rule, giving $\\ln(\\ln x) + c$', 'Partial fractions, then two logs'], y: '$\\frac1x$ is the derivative of $\\ln x$.'}],
    parts: [{kind: 'pick', prompt: 'What is the best way to find $\\displaystyle\\int {q}\\,dx$?', options: '{o}', answer: 0, why: '{y}'}]}
}
);

}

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
{id: 'ma-paramarea', name: 'Area under a parametric curve', subj: 'maths', topic: 'Parametric integration', spec: '1.3.2', tier: 1, start: 'Q', replaces: ['Area under a parametric curve'],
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
);

}

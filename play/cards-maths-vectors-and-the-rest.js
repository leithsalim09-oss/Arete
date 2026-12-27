{
CARDS.push(
{id: 'ma-nrfail', name: 'When Newton-Raphson fails', subj: 'maths', topic: 'Newton-Raphson', spec: '1.9.2', tier: 1, start: 'K', replaces: ['Newton-Raphson fails when'],
  why: 'The formula is in the booklet. The reason it fails is not, and it is asked in words.',
  K: {cases: [
      {q: 'f(x) = x^2 - 6x + 4', a: 3, n: [{v: 0, note: 'Set $f\'(x) = 0$, not $x = 0$.'}], m: '$f\'(x) = 2x - 6 = 0$'},
      {q: 'f(x) = \\ln x - \\frac x4 + 1,\\ x > 0', a: 4, n: [{v: 0.25, note: 'Upside down: $\\frac1x = \\frac14$.'}], m: '$f\'(x) = \\frac1x - \\frac14 = 0$'},
      {q: 'f(x) = xe^{-x} - 0.2', a: 1, n: [{v: 0, note: 'Set $f\'(x) = 0$, not $x = 0$.'}], m: '$f\'(x) = e^{-x}(1 - x) = 0$'}],
    parts: [{kind: 'num', prompt: '${q}$. Which starting value $x_1$ cannot be used in the Newton-Raphson method?', label: '$x_1 =$', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]}
},
{id: 'ma-trapbracket', name: 'What goes in the trapezium rule bracket', subj: 'maths', topic: 'The trapezium rule', spec: '1.9.3', tier: 1, start: 'K',
  why: 'The end of a trapezium rule question often asks for this. The number adds a rectangle, so it is worth its height times the width.',
  K: {cases: [
      {q: '\\int_1^3 f(x)\\,dx$ is 6.5', w: '\\int_1^3 \\left(f(x) + 3\\right)dx', a: 12.5, n: [{v: 9.5, note: 'The 3 is spread over a width of 2, so it adds 6.'}], m: 'It adds a rectangle of width 2 and height 3: $6.5 + 6$.'},
      {q: '\\int_0^3 f(x)\\,dx$ is 4.9', w: '\\int_0^3 \\left(5 - f(x)\\right)dx', a: 10.1, n: [{v: 0.1, note: 'The 5 is spread over a width of 3, so it gives 15.'}], m: 'A rectangle of width 3 and height 5, take away the estimate: $15 - 4.9$.'},
      {q: '\\int_2^4 f(x)\\,dx$ is 2.7', w: '\\int_2^4 2f(x)\\,dx', a: 5.4, n: [{v: 4.7, note: 'Every $y$ value doubles, so the estimate doubles.'}], m: '$2 \\times 2.7$'}],
    parts: [{kind: 'num', prompt: 'An estimate for $\\displaystyle {q}. Use it to estimate $\\displaystyle {w}$.', label: '', answer: '{a}', tol: 0.001, near: '{n}', model: '{m}'}]}
}
);
// ---------- Vectors, and the last line of an answer ----------
CARDS.push(
{id: 'ma-collinear', name: 'Showing three points lie on a line', subj: 'maths', topic: 'Vector operations', spec: '1.10.2', tier: 1, start: 'K', replaces: ['A, B and C are collinear'],
  why: 'Two statements, two marks. Parallel on its own could be two separate lines.',
  K: {cases: [
      {q: '$A(1, 2)$, $B(3, 5)$ and $C(7, k)$', a: 11, n: [{v: 9, note: 'From $A$ to $B$ is 2 across and 3 up. From $B$ to $C$ is 4 across.'}], m: '$\\overrightarrow{AB} = (2, 3)$ and $\\overrightarrow{BC} = (4, k - 5)$, so $k - 5 = 6$.'},
      {q: '$A(0, 1)$, $B(2, -3)$ and $C(5, k)$', a: -9, n: [{v: 3, note: 'It is still going down: $-3 - 6$.'}, {v: -6, note: 'That is how far it drops from $B$. Take it from $-3$.'}], m: '$\\overrightarrow{AB} = (2, -4)$ and $\\overrightarrow{BC} = (3, k + 3)$, so $k + 3 = -6$.'},
      {q: '$A(1, 0, 2)$, $B(2, 3, 1)$ and $C(4, k, -1)$', a: 9, n: [{v: 6, note: 'That is how far it goes from $B$. Add the 3.'}], m: '$\\overrightarrow{AB} = (1, 3, -1)$ and $\\overrightarrow{BC} = (2, k - 3, -2)$, so $k - 3 = 6$.'}],
    parts: [{kind: 'num', prompt: '{q} lie on a straight line. Find $k$.', label: '$k =$', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]}
},
{id: 'ma-ab', name: 'Which way round AB goes', subj: 'maths', topic: 'Position vectors', spec: '1.10.3', tier: 1, start: 'K', replaces: ['vec(AB) from the position vectors a and b', 'Distance between A and B'],
  why: 'End take away start. Adding instead of subtracting was in the 2023 and 2025 reports.',
  K: {cases: [
      {q: '$ABCD$ is a parallelogram with $A(1, 2)$, $B(5, 3)$ and $C(7, 8)$. Find $D$.', a: 3, b: 7, n: [{v: 11, note: 'Go from $A$ by the same step as $B$ to $C$. The corners go round in order.'}], m: '$\\overrightarrow{AD} = \\overrightarrow{BC} = (2, 5)$, so $D = (1 + 2, 2 + 5)$.'},
      {q: '$\\overrightarrow{AB} = 3\\mathbf{i} - 7\\mathbf{j}$ and $B$ is $(2, 4)$. Find $A$.', a: -1, b: 11, n: [{v: 5, note: '$\\overrightarrow{AB}$ ends at $B$, so take it away from $B$.'}], m: '$A = B - \\overrightarrow{AB} = (2 - 3, 4 + 7)$.'},
      {q: '$\\overrightarrow{OA} = 2\\mathbf{i} + \\mathbf{j}$, $\\overrightarrow{AB} = \\mathbf{i} - 5\\mathbf{j}$ and $\\overrightarrow{CB} = 4\\mathbf{i} - 6\\mathbf{j}$. Find $C$.', a: -1, b: 2, n: [{v: 7, note: '$\\overrightarrow{CB}$ ends at $B$, so take it away.'}], m: '$B = (3, -4)$ and $C = B - \\overrightarrow{CB} = (3 - 4, -4 + 6)$.'}],
    parts: [{kind: 'num', prompt: '{q}', label: '$x =$', answer: '{a}', tol: 0, near: '{n}'}, {kind: 'num', label: '$y =$', answer: '{b}', tol: 0, model: '{m}'}]}
},
{id: 'ma-ratio', name: 'A point that splits a line in a ratio', subj: 'maths', topic: 'Vector problem solving', spec: '1.10.4', tier: 1, start: 'K', replaces: ['Position vector of P on AB with AP : PB = m : n'],
  why: 'A ratio $2 : 3$ means two fifths of the way, not two thirds. You also have to start from $A$.',
  K: {cases: [
      {q: '$A(1, 4)$ and $B(11, -1)$. $P$ is on $AB$ with $AP : PB = 2 : 3$. Find $P$.', a: 5, b: 2, n: [{v: 4, note: 'You have $\\frac25$ of $\\overrightarrow{AB}$. Add it to $A$.'}, {v: 7, note: '$P$ is nearer to $A$.'}], m: '$(1, 4) + \\frac25(10, -5)$'},
      {q: '$A(2, 1)$ and $B(5, 3)$. $B$ is between $A$ and $P$ with $AB : BP = 1 : 2$. Find $P$.', a: 11, b: 7, n: [{v: 8, note: '$BP$ is twice $AB$, so go two more steps past $B$.'}, {v: 3, note: '$P$ is past $B$, not between them.'}], m: '$(5, 3) + 2(3, 2)$'},
      {q: '$A(0, 6)$ and $B(8, 2)$. $P$ is on the line through $A$ and $B$ with $AP = 3PB$, and is between them. Find $P$.', a: 6, b: 3, n: [{v: 2, note: '$P$ is nearer to $B$.'}], m: '$(0, 6) + \\frac34(8, -4)$'}],
    parts: [{kind: 'num', prompt: '{q}', label: '$x =$', answer: '{a}', tol: 0, near: '{n}'}, {kind: 'num', label: '$y =$', answer: '{b}', tol: 0, model: '{m}'}]}
}
);
// ---------- Mock, second: worth a look once the first set is solid ----------
CARDS.push(
{id: 'ma-pfdivide', name: 'When to divide before partial fractions', subj: 'maths', topic: 'Partial fractions', spec: '1.2.9', tier: 2, start: 'K', replaces: ['Before partial fractions, when the degree of the numerator is at least the degree of the denominator'],
  why: 'If the top’s highest power is not lower than the bottom’s, the usual form cannot work. There is a whole number part first.',
  K: {cases: [
      {q: '\\dfrac{6x^2 + 1}{(2x - 1)(x + 3)}', a: 3, n: [{v: 6, note: 'The bottom starts with $2x^2$, so divide by 2.'}], m: 'The bottom starts with $2x^2$, and $6x^2 \\div 2x^2 = 3$.'},
      {q: '\\dfrac{4x^2 - x}{(x - 1)(x + 5)}', a: 4, n: [{v: 1, note: 'Compare the $x^2$ terms.'}], m: 'The bottom starts with $x^2$, and $4x^2 \\div x^2 = 4$.'},
      {q: '\\dfrac{12x^2 + 5}{(3x + 1)(2x - 1)}', a: 2, n: [{v: 12, note: 'The bottom starts with $6x^2$, so divide by 6.'}], m: 'The bottom starts with $6x^2$, and $12x^2 \\div 6x^2 = 2$.'}],
    parts: [{kind: 'num', prompt: '${q}$ is written as a constant plus two partial fractions. State the constant.', label: '', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]}
},
{id: 'ma-paramdomain', name: 'The domain of a parametric curve', subj: 'maths', topic: 'Parametric equations', spec: '1.3.2', tier: 2, start: 'K',
  why: 'After you find the Cartesian equation there is a mark for the domain. It is the range of $x$ as $t$ moves.',
  K: {cases: [
      {q: 'y = t^2 - 4t,\\ 0 \\le t \\le 5', a: -4, b: 5, n: [{v: 0, note: 'The ends give 0 and 5, but it dips lower at $t = 2$.'}], m: 'The turning point at $t = 2$ gives $-4$. The end $t = 5$ gives 5.'},
      {q: 'y = 2 + 3\\sin t,\\ 0 \\le t \\le \\pi', a: 2, b: 5, n: [{v: -1, note: 'Sine is never negative from 0 to $\\pi$.'}], m: '$\\sin t$ goes from 0 up to 1 and back to 0.'},
      {q: 'y = 4\\sin^2 t,\\ 0 \\le t \\le 2\\pi', a: 0, b: 4, n: [{v: -4, note: 'A square is never negative.'}], m: '$\\sin^2 t$ goes from 0 to 1.'}],
    parts: [{kind: 'num', prompt: 'A curve has ${q}$. Its range is $p \\le f(x) \\le q$.', label: '$p =$', answer: '{a}', tol: 0, near: '{n}'}, {kind: 'num', label: '$q =$', answer: '{b}', tol: 0, model: '{m}'}]}
},
{id: 'ma-periodic', name: 'Adding up a periodic sequence', subj: 'maths', topic: 'Sequences', spec: '1.4.1', tier: 2, start: 'K', replaces: ['Periodic sequence of order k'],
  why: 'A sum of 100 terms that looks impossible is just whole cycles plus a few left over.',
  K: {cases: [
      {q: 'u_1 = 2,\\ u_{n+1} = 1 - \\dfrac{1}{u_n}$. Find $u_{20}', a: 0.5, t: '1/2', n: [{v: 2, note: 'The cycle ends at 18, so the 19th is 2 and the 20th is next.'}, {v: -1, note: 'That is the third value. $20 = 6 \\times 3 + 2$.'}], m: 'It goes $2, \\frac12, -1$ and repeats. $20 = 6 \\times 3 + 2$.'},
      {q: 'u_n = \\cos(n\\pi)$. Find $\\displaystyle\\sum_{n=1}^{25} u_n', a: -1, t: '−1', n: [{v: 0, note: '25 is odd, so one term is left over.'}, {v: 1, note: 'It starts at $-1$, so the one left over is $-1$.'}], m: 'It goes $-1, 1$ and repeats. 12 cycles of 0, then $-1$.'},
      {q: 'u_1 = 5,\\ u_{n+1} = 8 - u_n$. Find $\\displaystyle\\sum_{n=1}^{31} u_n', a: 125, t: '125', n: [{v: 120, note: '31 is odd, so one more 5 is left over.'}, {v: 123, note: 'The one left over is 5, not 3.'}], m: 'It goes $5, 3$ and repeats. 15 cycles of 8, then 5.'}],
    parts: [{kind: 'num', prompt: '${q}$.', label: '', answer: '{a}', answerText: '{t}', tol: 0, near: '{n}', model: '{m}'}]}
},
{id: 'ma-terms', name: 'Counting the terms in a sum', subj: 'maths', topic: 'Sigma notation', spec: '1.4.2', tier: 2, start: 'K', replaces: ['Number of terms in the sum from r = a to b'],
  why: 'Last take away first, then add 1. Being one out spoils the whole sum.',
  K: {cases: [
      {q: '\\sum_{r=4}^{15} 6', a: 72, n: [{v: 66, note: 'There are 12 terms, not 11.'}, {v: 90, note: 'It starts at $r = 4$, so there are 12 terms.'}, {v: 6, note: 'The 6 is added once for each term.'}], m: '12 terms of 6.'},
      {q: '\\sum_{r=1}^{20} (u_r + 3), \\text{ given } \\sum_{r=1}^{20} u_r = 100', a: 160, n: [{v: 103, note: 'The 3 is added once for each of the 20 terms.'}], m: '$100 + 20 \\times 3$'},
      {q: '\\sum_{r=5}^{20} u_r, \\text{ given } \\sum_{r=1}^{20} u_r = 100 \\text{ and } \\sum_{r=1}^{4} u_r = 18', a: 82, n: [{v: 118, note: 'Take away the terms you do not want.'}], m: '$100 - 18$. Take away up to $r = 4$, not $r = 5$.'}],
    parts: [{kind: 'num', prompt: 'Find $\\displaystyle {q}$.', label: '', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]}
},
{id: 'ma-sec', name: 'What sec, cosec and cot are', subj: 'maths', topic: 'Reciprocal trig functions', spec: '1.5.3', tier: 2, start: 'K', replaces: ['sec x', 'cosec x', 'cot x'],
  why: 'Look at the third letter: sec goes with cos, cosec goes with sin, cot goes with tan.',
  K: {cases: [
      {q: 'State the acute angle $x$ in degrees for which $\\sec x = 2$.', a: 60, n: [{v: 30, note: 'That is $\\operatorname{cosec} x = 2$.'}], m: '$\\cos x = \\frac12$'},
      {q: 'Find the value of $\\operatorname{cosec} 30^\\circ$.', a: 2, n: [{v: 0.5, note: 'That is $\\sin 30^\\circ$. Flip it.'}, {v: 1.155, note: 'That is $\\sec 30^\\circ$.'}], m: '$1 \\div \\frac12$'},
      {q: '$\\cot x = 4$. Find the value of $\\tan x$.', a: 0.25, n: [{v: 4, note: 'Flip it.'}], m: '$1 \\div 4$'},
      {q: '$\\sec\\theta = \\frac53$ and $\\theta$ is acute. Find the value of $\\sin\\theta$.', a: 0.8, n: [{v: 0.6, note: 'That is $\\cos\\theta$.'}], m: '$\\cos\\theta = \\frac35$, so $\\sin\\theta = \\frac45$.'}],
    parts: [{kind: 'num', prompt: '{q}', label: '', answer: '{a}', tol: 0.001, near: '{n}', model: '{m}'}]}
},
{id: 'ma-arcrange', name: 'Ranges of the inverse trig functions', subj: 'maths', topic: 'Inverse trig functions', spec: '1.5.3', tier: 2, start: 'K', replaces: ['Domain and range of y = arcsin x', 'Domain and range of y = arccos x', 'Domain and range of y = arctan x'],
  why: 'It is why your calculator only gives one answer, and it tells you which one.',
  K: {cases: [
      {q: '\\arcsin(\\sin 150^\\circ)', a: 30, n: [{v: 150, note: '$150^\\circ$ is outside the range of arcsin.'}], m: '$\\sin 150^\\circ = \\frac12$, and arcsin only gives angles from $-90^\\circ$ to $90^\\circ$.'},
      {q: '\\arccos(\\cos 200^\\circ)', a: 160, n: [{v: 200, note: '$200^\\circ$ is outside the range of arccos.'}, {v: -160, note: 'Arccos never gives a negative angle.'}], m: '$\\cos 200^\\circ = \\cos 160^\\circ$, and arccos only gives angles from 0 to $180^\\circ$.'},
      {q: '\\arctan(\\tan 120^\\circ)', a: -60, n: [{v: 120, note: '$120^\\circ$ is outside the range of arctan.'}, {v: 60, note: '$\\tan 120^\\circ$ is negative.'}], m: '$\\tan 120^\\circ = \\tan(-60^\\circ)$, and arctan only gives angles between $-90^\\circ$ and $90^\\circ$.'}],
    parts: [{kind: 'num', prompt: 'State the value of ${q}$ in degrees.', label: '', unit: '°', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]}
}
);

}

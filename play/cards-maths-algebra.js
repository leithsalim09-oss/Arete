{
// ---------- Algebra and functions ----------
CARDS.push(
{id: 'ma-vertex', name: 'Greatest or least value from a completed square', subj: 'maths', topic: 'Quadratics', spec: '1.2.2', tier: 1, start: 'K', replaces: ['Turning point of y = a(x + p)^2 + q'],
  why: 'Model questions ask for the greatest height and when it happens. Both can be read off: a square is never less than 0.',
  K: {cases: [
      {q: '$\\dfrac{12}{(x - 1)^2 + 4}$', a: 3, b: 1, m: 'The fraction is greatest when the denominator is least, which is 4. $12 \\div 4 = 3$.', n: [{v: 12, note: 'The denominator is never less than 4.'}]},
      {q: '$\\dfrac{20}{x^2 + 6x + 14}$', a: 4, b: -3, m: '$x^2 + 6x + 14 = (x + 3)^2 + 5$, which is never less than 5. $20 \\div 5 = 4$.', n: [{v: 5, note: 'That is the least value of the denominator.'}]},
      {q: '$\\dfrac{30}{2(x + 4)^2 + 5}$', a: 6, b: -4, m: 'The denominator is never less than 5. $30 \\div 5 = 6$.', n: [{v: 5, note: 'That is the least value of the denominator.'}]}],
    parts: [{kind: 'num', prompt: 'Find the greatest value of {q}, and the value of $x$ where it happens.', label: 'Greatest value', answer: '{a}', tol: 0, near: '{n}'}, {kind: 'num', label: 'At $x =$', answer: '{b}', tol: 0, model: '{m}'}]}
},
{id: 'ma-flip', name: 'When the inequality sign turns round', subj: 'maths', topic: 'Inequalities', spec: '1.2.4', tier: 1, start: 'K', replaces: ['Multiplying or dividing an inequality by a negative number'],
  why: 'The log of a number below 1 is negative. This is the hidden sign change in every “smallest value of $n$” question.',
  K: {cases: [
      {q: '0.9^n < 0.2', a: 16, n: [{v: 15, note: 'You need $n > 15.28$, so round up. $0.9^{15}$ is still above 0.2.'}], m: '$n > \\dfrac{\\ln 0.2}{\\ln 0.9} = 15.28$, so $n = 16$.'},
      {q: '0.85^n < 0.1', a: 15, n: [{v: 14, note: 'You need $n > 14.17$, so round up.'}], m: '$n > \\dfrac{\\ln 0.1}{\\ln 0.85} = 14.17$, so $n = 15$.'},
      {q: '200 \\times 0.7^n < 5', a: 11, n: [{v: 10, note: 'You need $n > 10.34$, so round up.'}], m: '$0.7^n < 0.025$, so $n > \\dfrac{\\ln 0.025}{\\ln 0.7} = 10.34$ and $n = 11$.'},
      {q: '1 - 0.6^n > 0.99', a: 10, n: [{v: 9, note: 'You need $n > 9.02$, which is just past 9.'}], m: '$0.6^n < 0.01$, so $n > \\dfrac{\\ln 0.01}{\\ln 0.6} = 9.02$ and $n = 10$.'}],
    parts: [{kind: 'num', prompt: 'Find the smallest integer $n$ for which ${q}$.', label: '$n =$', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]}
},
{id: 'ma-invpoint', name: 'Using an inverse without finding it', subj: 'maths', topic: 'Composite and inverse functions', spec: '1.2.7', tier: 1, start: 'K', replaces: ['Graph of y = f^-1(x) from y = f(x)'],
  why: 'Few people knew this on Paper 1 in 2025. The inverse swaps $x$ and $y$, so you rarely need its formula.',
  K: {cases: [
      {q: '$f(x) = x^3 + x$. Find $f^{-1}(10)$.', a: 2, n: [{v: 1010, note: 'That is $f(10)$. You want the $x$ that makes $f(x) = 10$.'}], m: 'Solve $x^3 + x = 10$, which gives $x = 2$.'},
      {q: '$f(x) = 2x^3 + 5$. Find $f^{-1}(-11)$.', a: -2, n: [{v: -2657, note: 'That is $f(-11)$. You want the $x$ that makes $f(x) = -11$.'}, {v: 2, note: 'Check the sign: $2x^3 = -16$.'}], m: 'Solve $2x^3 + 5 = -11$, so $x^3 = -8$.'},
      {q: '$f(x) = \\sqrt{x + 6}$ for $x \\ge -6$. Solve $f(x) = f^{-1}(x)$.', a: 3, n: [{v: -2, note: 'Check it: $f(-2) = 2$, not $-2$.'}], m: '$f$ is increasing, so the graphs meet on $y = x$. Solve $\\sqrt{x + 6} = x$.'},
      {q: '$f(x) = x^2 - 12$ for $x \\ge 0$. Solve $f(x) = f^{-1}(x)$.', a: 4, n: [{v: -3, note: '$-3$ is not in the domain.'}], m: '$f$ is increasing, so the graphs meet on $y = x$. Solve $x^2 - 12 = x$ with $x \\ge 0$.'}],
    parts: [{kind: 'num', prompt: '{q}', label: 'Answer', answer: '{a}', tol: 0.001, near: '{n}', model: '{m}'}]}
},
{id: 'ma-oneone', name: 'When an inverse exists', subj: 'maths', topic: 'Composite and inverse functions', spec: '1.2.7', tier: 1, start: 'K', replaces: ['f has an inverse only if f is'],
  why: 'Explain why $f$ has no inverse is one mark, and only one phrase earns it.',
  K: {cases: [
      {q: '$f(x) = x^2 - 6x$ for $x \\le k$', w: 'greatest', a: 3, n: [{v: 6, note: '6 is a root. The graph turns at $x = 3$.'}, {v: 0, note: '0 is a root. The graph turns at $x = 3$.'}], m: 'The turning point is at $x = 3$. Past it, $y$ values start to repeat.'},
      {q: '$f(x) = x^2 + 5x$ for $x \\ge k$', w: 'least', a: -2.5, n: [{v: 2.5, note: 'Check the sign: $\\left(x + \\frac52\\right)^2$.'}, {v: 0, note: '0 is a root. The graph turns halfway between the roots.'}, {v: -5, note: '$-5$ is a root. The graph turns halfway between the roots.'}], m: 'The turning point is at $x = -\\frac52$.'},
      {q: '$f(x) = (x + 2)^2 + 1$ for $x \\ge k$', w: 'least', a: -2, n: [{v: 2, note: 'The bracket is 0 at $x = -2$.'}], m: 'The turning point is at $x = -2$.'}],
    parts: [{kind: 'num', prompt: '{q}. Find the {w} value of $k$ for which $f$ has an inverse.', label: '$k =$', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]}
},
{id: 'ma-scalein', name: 'Multiplying inside the bracket', subj: 'maths', topic: 'Transformations', spec: '1.2.8', tier: 1, start: 'K', replaces: ['y = f(ax)'],
  why: '$f(2x)$ halves the $x$ values. Combined changes are where the examiners see the slips.',
  K: {cases: [
      {f: 'f(2x + 4)', a: 1, b: 4, n: [{v: 5, note: 'Solve $2x + 4 = 6$. Subtract first, then halve.'}, {v: -1, note: 'Solve $2x + 4 = 6$. Subtract first, then halve.'}], m: 'Solve $2x + 4 = 6$, so $x = 1$. The $y$ value does not change.'},
      {f: '2f(x - 1)', a: 7, b: 8, n: [{v: 5, note: 'Solve $x - 1 = 6$.'}], m: 'Solve $x - 1 = 6$, so $x = 7$. Then double the $y$ value.'},
      {f: '5 - f(3x)', a: 2, b: 1, n: [{v: 18, note: 'Solve $3x = 6$.'}], m: 'Solve $3x = 6$, so $x = 2$. Then $5 - 4 = 1$.'}],
    parts: [{kind: 'num', prompt: 'The point $(6, 4)$ is on $y = f(x)$. Where does it go on $y = {f}$?', label: '$x =$', answer: '{a}', tol: 0, near: '{n}'}, {kind: 'num', label: '$y =$', answer: '{b}', tol: 0, model: '{m}'}]}
}
);
// ---------- Circles, binomial and geometric series ----------
CARDS.push(
{id: 'ma-circle', name: 'Centre and radius', subj: 'maths', topic: 'Circles', spec: '1.3.1', tier: 1, start: 'K', replaces: ['Circle with centre (a, b) and radius r'],
  why: 'Every circle question starts here. The signs flip for the centre, and the right side is the radius squared.',
  K: {cases: [
      {q: 'x^2 + y^2 - 6x + 8y = 0', a: 3, b: -4, r: 5, m: '$(x - 3)^2 + (y + 4)^2 = 9 + 16 = 25$'},
      {q: 'x^2 + y^2 + 10x - 4y + 13 = 0', a: -5, b: 2, r: 4, m: '$(x + 5)^2 + (y - 2)^2 = 25 + 4 - 13 = 16$'},
      {q: 'x^2 + y^2 - 14y + 24 = 0', a: 0, b: 7, r: 5, m: '$x^2 + (y - 7)^2 = 49 - 24 = 25$'}],
    parts: [{kind: 'num', prompt: 'A circle has equation ${q}$. State its centre and radius.', label: 'Centre, $x =$', answer: '{a}', tol: 0}, {kind: 'num', label: 'Centre, $y =$', answer: '{b}', tol: 0}, {kind: 'num', label: 'Radius', answer: '{r}', tol: 0, model: '{m}'}]}
},
{id: 'ma-semicircle', name: 'The angle in a semicircle', subj: 'maths', topic: 'Circles', spec: '1.3.1', tier: 1, start: 'K', replaces: ['The angle in a semicircle'],
  why: 'The word diameter is a hint that there is a right angle, and it works backwards too.',
  K: {cases: [
      {q: '$A(1, 2)$ and $B(7, 10)$ are the ends of a diameter. $C$ is on the circle and $AC = 6$. Find $BC$.', a: 8, n: [{v: 11.66, note: 'The right angle is at $C$, so $AB$ is the hypotenuse.'}, {v: 4, note: 'Use Pythagoras, with the right angle at $C$.'}], m: '$AB = 10$ and angle $ACB = 90^\\circ$, so $BC = \\sqrt{100 - 36} = 8$.'},
      {q: 'Angle $PQR = 90^\\circ$, with $P(0, 0)$ and $R(8, 6)$. Find the radius of the circle through $P$, $Q$ and $R$.', a: 5, n: [{v: 10, note: 'That is the diameter.'}], m: '$PR$ is a diameter with length 10, so the radius is 5.'},
      {q: '$AB$ is a diameter of length 13. $C$ is on the circle and $BC = 5$. Find the area of triangle $ABC$.', a: 30, n: [{v: 32.5, note: 'The base and height must meet at the right angle, which is at $C$.'}, {v: 60, note: 'Remember to halve.'}], m: '$AC = 12$, and the right angle is at $C$, so the area is $\\frac12 \\times 5 \\times 12 = 30$.'}],
    parts: [{kind: 'num', prompt: '{q}', label: '', answer: '{a}', tol: 0.005, near: '{n}', model: '{m}'}]}
},
{id: 'ma-chord', name: 'The centre and a chord', subj: 'maths', topic: 'Circles', spec: '1.3.1', tier: 1, start: 'K', replaces: ['The perpendicular from the centre to a chord'],
  why: 'It makes a right-angled triangle out of the radius, half the chord and the distance to the centre.',
  K: {cases: [
      {q: 'A chord is 5 from the centre of a circle of radius 13. How long is the chord?', a: 24, n: [{v: 12, note: 'That is half the chord.'}], m: '$\\sqrt{13^2 - 5^2} = 12$ is half the chord, so it is 24.'},
      {q: 'A chord of length 16 is drawn in a circle of radius 10. How far is it from the centre?', a: 6, n: [{v: 12.49, note: 'Halve the chord first.'}], m: 'Half the chord is 8, and $\\sqrt{10^2 - 8^2} = 6$.'},
      {q: 'A chord of length 8 is 3 from the centre. What is the radius?', a: 5, n: [{v: 8.54, note: 'Halve the chord first.'}], m: 'Half the chord is 4, and $\\sqrt{4^2 + 3^2} = 5$.'},
      {q: 'The centre is on the line $x = 4$. The circle cuts the $x$-axis at $x = 1$ and $x = k$. Find $k$.', a: 7, n: [{v: 4, note: 'That is the midpoint of the chord.'}], m: 'The line $x = 4$ bisects the chord, so $k$ is as far right of 4 as 1 is left of it.'}],
    parts: [{kind: 'num', prompt: '{q}', label: '', answer: '{a}', tol: 0.005, near: '{n}', model: '{m}'}]}
},
{id: 'ma-tangentrad', name: 'Tangent and radius', subj: 'maths', topic: 'Circles', spec: '1.3.1', tier: 1, start: 'K', replaces: ['A tangent and the radius at the point of contact'],
  why: 'You never need calculus for a tangent to a circle. The radius gives you the gradient in one line.',
  K: {cases: [
      {q: 'A circle has radius 5. $T$ is 13 from the centre, and a tangent from $T$ touches the circle at $P$. Find $TP$.', a: 12, n: [{v: 13.93, note: 'The right angle is at $P$, so the 13 is the hypotenuse.'}, {v: 8, note: 'That is the distance from $T$ to the nearest point of the circle.'}], m: 'The right angle is at $P$: $\\sqrt{13^2 - 5^2} = 12$.'},
      {q: 'A circle has centre $(0, 0)$ and radius 6. A tangent from $T(10, 0)$ touches it at $P$. Find $TP$.', a: 8, n: [{v: 11.66, note: 'The right angle is at $P$, so the 10 is the hypotenuse.'}, {v: 4, note: 'That is the distance from $T$ to the nearest point of the circle.'}], m: 'The right angle is at $P$: $\\sqrt{10^2 - 6^2} = 8$.'},
      {q: 'The line $3x + 4y = 50$ is a tangent to a circle with centre $(0, 0)$. The point of contact is $(6, 8)$. Find the radius.', a: 10, n: [{v: 50, note: 'The radius is the distance from the centre to the point of contact.'}], m: 'The radius goes to the point of contact: $\\sqrt{6^2 + 8^2} = 10$.'}],
    parts: [{kind: 'num', prompt: '{q}', label: '', answer: '{a}', tol: 0.005, near: '{n}', model: '{m}'}]}
},
{id: 'ma-furthest', name: 'Nearest and furthest points of a circle', subj: 'maths', topic: 'Circles', spec: '1.3.1', tier: 1, start: 'K',
  why: 'In 2022 people doubled the radius. In 2024 the two circle version was mostly blank. It is always go through the centre.',
  K: {cases: [
      {q: 'A point moves on the circle $(x - 3)^2 + (y - 4)^2 = 4$. Find its greatest distance from the origin.', a: 7, n: [{v: 9, note: 'The radius is 2, not 4.'}, {v: 5, note: 'That is the distance to the centre.'}, {v: 3, note: 'That is the least distance.'}], m: 'The centre is 5 from the origin and the radius is 2.'},
      {q: 'Two circles have radii 2 and 3, and their centres are 13 apart. Find the greatest distance between a point on one and a point on the other.', a: 18, n: [{v: 8, note: 'That is the least distance.'}, {v: 13, note: 'Add both radii.'}], m: 'Through both centres and one radius more at each end: $2 + 13 + 3$.'},
      {q: 'Two circles have radii 4 and 5, and their centres are 12 apart. Find the least distance between a point on one and a point on the other.', a: 3, n: [{v: 21, note: 'That is the greatest distance.'}], m: '$12 - 4 - 5 = 3$'}],
    parts: [{kind: 'num', prompt: '{q}', label: '', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]}
},
{id: 'ma-binfactor', name: 'Taking the number out before expanding', subj: 'maths', topic: 'Binomial expansion', spec: '1.4.6', tier: 1, start: 'K', replaces: ['(a + bx)^n written to use the (1 + x)^n expansion'],
  why: 'The booklet only gives $(1 + x)^n$. The first mark is for making the bracket start with 1, and the power goes on the number too.',
  K: {cases: [
      {q: '\\dfrac{1}{(5 - 2x)^2}', a: 0.04, t: '1/25', n: [{v: 25, note: 'The power is $-2$, so it is $5^{-2}$.'}, {v: 0.2, note: 'The power goes on the 5 as well.'}], m: '$(5 - 2x)^{-2} = 5^{-2}\\left(1 - \\frac{2x}{5}\\right)^{-2}$'},
      {q: '(16 + x)^{\\frac34}', a: 8, t: '8', n: [{v: 16, note: 'The power goes on the 16 as well.'}, {v: 12, note: '$16^{\\frac34}$ is the fourth root cubed, not $16 \\times \\frac34$.'}], m: '$16^{\\frac34} = 2^3 = 8$'},
      {q: '\\dfrac{6}{\\sqrt{9 + 4x}}', a: 2, t: '2', n: [{v: 6, note: 'There is a $9^{-\\frac12}$ to come out as well.'}, {v: 18, note: 'The power is $-\\frac12$, so divide by 3.'}], m: '$6 \\times 9^{-\\frac12} = 6 \\times \\frac13 = 2$'}],
    parts: [{kind: 'num', prompt: 'Write ${q}$ as a number times a bracket that starts with 1. What is the number?', label: '', answer: '{a}', answerText: '{t}', tol: 0.0005, near: '{n}', model: '{m}'}]}
},
{id: 'ma-binvalid', name: 'Where a binomial expansion is valid', subj: 'maths', topic: 'Binomial expansion', spec: '1.4.6', tier: 1, start: 'K', replaces: ['(a + bx)^n with n not a positive integer is valid for'],
  why: 'One mark on its own. “Very few correct” in 2021. The whole term after the 1 has to be between $-1$ and 1.',
  K: {cases: [
      {q: '\\dfrac{1}{1 + 2x} + \\dfrac{3}{1 - x}', a: 0.5, t: '1/2', n: [{v: 1, note: 'That is only valid for the second part. Both have to work.'}], m: '$|x| < \\frac12$ and $|x| < 1$ must both hold, so take the smaller.'},
      {q: '\\sqrt{\\dfrac{1 + 4x}{1 - x}}', a: 0.25, t: '1/4', n: [{v: 1, note: 'That is only valid for the denominator. Both have to work.'}, {v: 4, note: 'Upside down. $|4x| < 1$.'}], m: '$|x| < \\frac14$ and $|x| < 1$ must both hold, so take the smaller.'},
      {q: '\\dfrac{5}{2 + x} + \\dfrac{1}{3 - x}', a: 2, t: '2', n: [{v: 3, note: 'That is only valid for the second part. Both have to work.'}], m: '$|x| < 2$ and $|x| < 3$ must both hold, so take the smaller.'}],
    parts: [{kind: 'num', prompt: 'The expansion of ${q}$ is valid for $|x| < k$. State the greatest value of $k$.', label: '$k =$', answer: '{a}', answerText: '{t}', tol: 0.001, near: '{n}', model: '{m}'}]}
},
{id: 'ma-ratioeq', name: 'Three terms of a geometric sequence', subj: 'maths', topic: 'Geometric series', spec: '1.4.4', tier: 1, start: 'K', replaces: ['Common ratio from consecutive terms'],
  why: 'Three terms in $k$ is the usual opening. The ratio is the same both times, and that gives you the equation.',
  K: {cases: [
      {q: '$x$, 6 and 9', w: 'x', a: 4, n: [{v: 3, note: 'That is arithmetic. Here you divide.'}], m: '$\\frac6x = \\frac96$, so $x = 4$.'},
      {q: '3, $x$ and 12, with $x > 0$,', w: 'x', a: 6, n: [{v: 7.5, note: 'That is arithmetic. Here you divide.'}], m: '$\\frac x3 = \\frac{12}{x}$, so $x^2 = 36$.'},
      {q: '20, $-10$ and $x$', w: 'x', a: 5, n: [{v: -5, note: 'The ratio is negative, so the signs take turns.'}, {v: -40, note: 'That is arithmetic. Here you divide.'}], m: 'The ratio is $-\\frac12$, and $-10 \\times -\\frac12 = 5$.'}],
    parts: [{kind: 'num', prompt: '{q} are consecutive terms of a geometric sequence. Find $x$.', label: '$x =$', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]}
},
{id: 'ma-roundup', name: 'Turning n > 24.3 into an answer', subj: 'maths', topic: 'Geometric series', spec: '1.4.4', tier: 1, start: 'K',
  why: 'The answer has to fit the story. In 2021 the scheme wanted Year 17, not 15.3 and not 16.',
  K: {cases: [
      {q: 'The $n$th term of a sequence is $20 \\times 1.5^{n-1}$. Find the first $n$ for which the term is more than 1000.', a: 11, n: [{v: 10, note: '$n - 1 > 9.65$. Add the 1 back before you round.'}], m: '$n - 1 > \\dfrac{\\ln 50}{\\ln 1.5} = 9.65$, so $n > 10.65$ and $n = 11$.'},
      {q: 'A salary is £30 000 in Year 1 and goes up by 4% each year. In which year is it first more than £40 000?', a: 9, n: [{v: 8, note: 'Year 1 uses the power 0, so Year $n$ uses $n - 1$.'}], m: '$1.04^{n-1} > \\frac43$ gives $n - 1 > 7.33$, so $n > 8.33$ and it is Year 9.'},
      {q: 'A model is $V = 500 \\times 1.1^t$, where $t$ is the number of years after the start of 2020. In which year does $V$ pass 1000?', a: 2027, n: [{v: 2028, note: '7.27 years after the start of 2020 is still during 2027.'}], m: '$t = \\dfrac{\\ln 2}{\\ln 1.1} = 7.27$, which is during 2027.'}],
    parts: [{kind: 'num', prompt: '{q}', label: '', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]}
}
);

}

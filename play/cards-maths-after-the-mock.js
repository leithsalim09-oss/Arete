{
// ---------- Pure topics that are not on the February mock ----------
CARDS.push(
{id: 'ma-contra', name: 'The first line of a contradiction proof', subj: 'maths', topic: 'Proof', spec: '1.1.0', tier: 3, start: 'Q',
  why: 'Assume the opposite of what you want. In 2021 the wrong opposite scored 0 for the whole proof.',
  Q: {cases: [
      {q: '$\\sqrt2$ is irrational', o: ['Assume $\\sqrt2$ is rational', 'Assume $\\sqrt2$ is irrational', 'Assume $\\sqrt2$ is an integer', 'Assume $\\sqrt2$ is not real'], y: 'Not irrational means rational.'},
      {q: 'there are infinitely many prime numbers', o: ['Assume there are finitely many primes', 'Assume there are infinitely many primes', 'Assume that there are no prime numbers', 'Assume that every number is prime'], y: 'Not infinitely many means a finite list.'},
      {q: 'if $n^2$ is even then $n$ is even', o: ['Assume $n^2$ is even and $n$ is odd', 'Assume $n^2$ is odd and $n$ is even', 'Assume $n^2$ is odd and $n$ is odd', 'Assume $n^2$ is even and $n$ is even'], y: 'Keep the “if” part and flip the “then” part.'},
      {q: 'if $m^3 + 5$ is odd then $m$ is even', o: ['Assume $m^3 + 5$ is odd and $m$ is odd', 'Assume $m^3 + 5$ is even and $m$ is even', 'Assume $m^3 + 5$ is even and $m$ is odd', 'Assume $m^3 + 5$ is odd and $m$ is even'], y: 'Keep the “if” part and flip the “then” part. Assuming $m^3 + 5$ is even scored 0 in 2021.'}],
    parts: [{kind: 'pick', prompt: 'You are proving by contradiction that {q}. What is your first line?', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {q: 'for all real $x$, $x^2 + 4 > 2x$', o: ['There is a real $x$ with $x^2 + 4 \\le 2x$', 'For all real $x$, $x^2 + 4 \\le 2x$', 'There is a real $x$ with $x^2 + 4 < 2x$', 'For all real $x$, $x^2 + 4 < 2x$'], y: 'One $x$ that breaks it is enough, and the opposite of $>$ is $\\le$.'},
      {q: 'there is no greatest odd integer', o: ['There is a greatest odd integer, $n$', 'There is no greatest even integer, $n$', 'There is a least odd integer, $n$', 'Every odd integer is less than $n + 2$'], y: 'Then $n + 2$ is odd and bigger, which is the contradiction.'},
      {q: 'if $a$ is rational and $b$ is irrational, then $a + b$ is irrational', o: ['$a$ is rational, $b$ is irrational and $a + b$ is rational', '$a$ is irrational, $b$ is rational and $a + b$ is rational', '$a$ is rational, $b$ is rational and $a + b$ is rational', '$a$ is rational, $b$ is irrational and $a + b$ is irrational'], y: 'Only the last part is flipped. Then $b = (a + b) - a$ would be rational.'}],
    parts: [{kind: 'pick', prompt: 'You are proving by contradiction that {q}. What do you assume?', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-parity', name: 'Writing integers in algebra', subj: 'maths', topic: 'Proof', spec: '1.1.0', tier: 3, start: 'Q',
  why: 'In 2019 people wrote an odd number as $m + 1$, and in 2022 they used the same letter for two different numbers.',
  Q: {cases: [
      {q: 'an odd integer', o: ['$2k + 1$', '$k + 1$', '$3k$', '$2k$'], y: '$k + 1$ could be anything. $2k$ is always even, so $2k + 1$ is always odd.'},
      {q: 'two odd integers that may be different', o: ['$2m + 1$ and $2n + 1$', '$2n + 1$ and $2n + 1$', '$2n + 1$ and $2n + 3$', '$m + 1$ and $n + 1$'], y: 'The same letter would make them the same number, and $2n + 3$ would make them consecutive.'},
      {q: 'two consecutive odd integers', o: ['$2n + 1$ and $2n + 3$', '$2n + 1$ and $2n + 2$', '$2m + 1$ and $2n + 1$', '$n$ and $n + 2$'], y: 'They are 2 apart. $n$ and $n + 2$ could both be even.'},
      {q: 'an integer that is not a multiple of 3', o: ['$3k + 1$ or $3k + 2$', '$3k + 1$', '$k + 3$', '$2k + 1$'], y: 'It leaves remainder 1 or 2, and you have to prove both cases.'}],
    parts: [{kind: 'pick', prompt: 'How do you write {q}? The letters stand for integers.', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {q: '$n^2 + 2$ is never divisible by 4', o: ['$n = 2k$ and $n = 2k + 1$', '$n = 2k$ only', '$n = 1$, $2$, $3$ and $4$', '$n = k$ and $n = k + 1$'], y: 'Every integer is even or odd. Trying numbers proves nothing about the rest.'},
      {q: '$n^2$ is never 2 more than a multiple of 3', o: ['$n = 3k$, $3k + 1$ and $3k + 2$', '$n = 3k + 1$ and $3k + 2$', '$n = 3k$ only', '$n = 2k$ and $2k + 1$'], y: 'Every integer leaves remainder 0, 1 or 2 when divided by 3.'},
      {q: 'the square of an integer never ends in 7, by looking at multiples of 5', o: ['$n = 5k$, $5k \\pm 1$ and $5k \\pm 2$', '$n = 5k$ and $5k \\pm 1$', '$n = 5k$ and $5k + 5$', '$n = 5k \\pm 1$ and $5k \\pm 2$'], y: 'Those five cover every integer. Leaving out cases lost marks in 2025.'}],
    parts: [{kind: 'pick', prompt: 'You are proving that {q}. Which cases do you need?', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-root2', name: 'Finishing the proof that √2 is irrational', subj: 'maths', topic: 'Proof', spec: '1.1.0', tier: 3, start: 'Q',
  why: 'It is the one proof the specification names. The contradiction is with “no common factors”, so you have to say that at the start.',
  Q: [{kind: 'order', prompt: 'Put the proof that $\\sqrt2$ is irrational in order.', steps: ['Assume $\\sqrt2 = \\frac ab$, where $a$ and $b$ are integers with no common factors', 'So $a^2 = 2b^2$, which means $a^2$ is even, so $a$ is even', 'Write $a = 2k$, so $4k^2 = 2b^2$', 'So $b^2 = 2k^2$, which means $b$ is even', '$a$ and $b$ are both even, so they have a common factor of 2', 'This is a contradiction, so $\\sqrt2$ is irrational']}],
  K: {cases: [
      {q: 'In the proof for $\\sqrt2$ you have shown that $a$ and $b$ are both even. What is the contradiction?', o: ['$a$ and $b$ were assumed to have no common factors', '$a$ and $b$ were assumed to be odd numbers', '$\\sqrt2$ was assumed to be irrational', '$a$ and $b$ cannot both be integers'], y: 'Both even means they share a factor of 2.'},
      {q: 'In the same proof for $\\sqrt3$ you reach $a^2 = 3b^2$. What comes next?', o: ['$a^2$ is a multiple of 3, so $a$ is a multiple of 3', '$a^2$ is odd, so $a$ is an odd number', '$a^2$ is even, so $a$ is an even number', '$a = 3b$, so $a$ is a multiple of 3'], y: 'Multiples of 3 take the place of even numbers. Then write $a = 3k$.'},
      {q: 'Why must you say that $a$ and $b$ have no common factors at the start?', o: ['Without it, both being even is not a contradiction', 'Without it, $\\frac ab$ might not be a rational number', 'Without it, $a$ and $b$ might not be integers', 'Without it, $a^2 = 2b^2$ does not follow'], y: 'Every rational number can be written that way, so it is a fair thing to assume.'}],
    parts: [{kind: 'pick', prompt: '{q}', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-dewords', name: 'Turning words into a differential equation', subj: 'maths', topic: 'Differential equations', spec: '1.7.5', tier: 3, start: 'Q', replaces: ['The rate of change of N is proportional to N', 'The rate of change of N is inversely proportional to N'],
  why: 'In 2024 people left out the $k$ altogether. Decreasing needs a minus sign as well.',
  Q: {cases: [
      {q: 'The rate of increase of $N$ is proportional to $N$.', o: ['$\\dfrac{dN}{dt} = kN$', '$N = kt$', '$\\dfrac{dN}{dt} = kt$', '$\\dfrac{dN}{dt} = N$'], y: 'Proportional always brings a $k$.'},
      {q: 'Water leaks out so that the rate of decrease of $h$ is proportional to $\\sqrt h$. $k$ is positive.', o: ['$\\dfrac{dh}{dt} = -k\\sqrt h$', '$\\dfrac{dh}{dt} = k\\sqrt h$', '$\\dfrac{dh}{dt} = -\\dfrac{k}{\\sqrt h}$', '$\\dfrac{dh}{dt} = -\\sqrt{kt}$'], y: '$h$ is going down, so its rate is negative.'},
      {q: 'The rate of increase of $r$ is inversely proportional to $r^2$.', o: ['$\\dfrac{dr}{dt} = \\dfrac{k}{r^2}$', '$\\dfrac{dr}{dt} = kr^2$', '$\\dfrac{dr}{dt} = -kr^2$', '$\\dfrac{dr}{dt} = \\dfrac{1}{r^2}$'], y: 'Inversely proportional puts it on the bottom, with $k$ on top.'},
      {q: 'A drink cools at a rate proportional to the difference between its temperature $T$ and the room, which is 20 °C. $k$ is positive.', o: ['$\\dfrac{dT}{dt} = -k(T - 20)$', '$\\dfrac{dT}{dt} = k(T - 20)$', '$\\dfrac{dT}{dt} = -kT - 20$', '$\\dfrac{dT}{dt} = -20kT$'], y: '$T - 20$ is positive and $T$ is falling, so it needs the minus.'}],
    parts: [{kind: 'pick', prompt: '{q} Which equation is it?', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {q: '$\\dfrac{dN}{dt} = kN$, and $N$ is growing at 6 a day when $N = 200$', a: 0.03, n: [{v: 33.33, note: 'Upside down: $6 = 200k$.'}], m: '$6 = 200k$'},
      {q: '$\\dfrac{dh}{dt} = -k\\sqrt h$, and $h$ is falling at 1.2 cm a minute when $h = 9$', a: 0.4, n: [{v: -0.4, note: 'The rate is $-1.2$, so the two minus signs cancel.'}, {v: 0.13333, note: 'Square root the 9.'}], m: '$-1.2 = -3k$'},
      {q: '$\\dfrac{dT}{dt} = -k(T - 20)$, and $T$ is falling at 3 °C a minute when $T = 80$', a: 0.05, n: [{v: -0.05, note: 'The rate is $-3$, so the two minus signs cancel.'}, {v: 0.0375, note: 'Use $80 - 20$.'}], m: '$-3 = -60k$'}],
    parts: [{kind: 'num', prompt: '{q}. Find $k$.', label: '$k =$', answer: '{a}', tol: 0.0005, near: '{n}', model: '{m}'}]}
},
{id: 'ma-cwhen', name: 'When the constant goes in', subj: 'maths', topic: 'Differential equations', spec: '1.8.6', tier: 3, start: 'Q',
  why: 'A missing $+ c$, or one put in at the end, loses about half the marks. It was in the 2024 and 2025 reports.',
  Q: [{kind: 'pick', prompt: 'You separate the variables and integrate both sides. When do you add $+ c$?', options: ['As soon as you integrate, before you rearrange', 'At the end, once $y$ is the subject', 'On both sides, and then find each one', 'Only if you are not given a starting value'], answer: 0, why: 'If you rearrange first, the constant ends up in the wrong place. $y = \\sqrt{x^2 + c}$ is not $y = x + c$. One constant is enough.'}],
  K: {cases: [
      {q: '\\frac12y^2 = x^2 + c$, and $y = 4$ when $x = 1', a: 7, n: [{v: 3, note: 'Square the 4 and halve it: 8.'}, {v: 15, note: 'Halve the 16.'}], m: '$8 = 1 + c$'},
      {q: '-\\frac1y = 2x + c$, and $y = \\frac15$ when $x = 0', a: -5, n: [{v: 5, note: 'There is a minus sign on the left.'}, {v: -0.2, note: '$1 \\div \\frac15 = 5$.'}], m: '$-5 = 0 + c$'},
      {q: '2\\sqrt h = -0.4t + c$, and $h = 25$ when $t = 0', a: 10, n: [{v: 25, note: 'Put 25 into $2\\sqrt h$.'}, {v: 5, note: 'There is a 2 in front of the root.'}], m: '$2 \\times 5 = 0 + c$'},
      {q: '\\ln y = 3x + c$, and $y = 1$ when $x = 2', a: -6, n: [{v: 6, note: '$\\ln 1 = 0$, so $0 = 6 + c$.'}, {v: -5, note: '$\\ln 1$ is 0, not 1.'}], m: '$0 = 6 + c$'}],
    parts: [{kind: 'num', prompt: 'You have ${q}$. Find $c$.', label: '$c =$', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]}
},
{id: 'ma-lnconst', name: 'Getting rid of the log with a constant in it', subj: 'maths', topic: 'Differential equations', spec: '1.8.6', tier: 3, start: 'Q', replaces: ['Separate the variables: dy/dx = f(x)g(y)'],
  why: 'Adding inside a log becomes multiplying outside it. The constant ends up in front, never on the end.',
  Q: {cases: [
      {q: '\\ln y = 3t + c', o: ['$y = Ae^{3t}$', '$y = e^{3t} + A$', '$y = e^{3t} + c$', '$y = Ae^{3t} + c$'], y: '$e^{3t + c} = e^c \\times e^{3t}$, and $e^c$ is just a number, $A$.'},
      {q: '\\ln(T - 20) = -0.1t + c', o: ['$T = 20 + Ae^{-0.1t}$', '$T = Ae^{-0.1t} - 20$', '$T = 20 + e^{-0.1t} + A$', '$T = A(20 + e^{-0.1t})$'], y: '$T - 20 = Ae^{-0.1t}$, then add 20.'},
      {q: '\\ln y = 2\\ln x + c', o: ['$y = Ax^2$', '$y = x^2 + A$', '$y = 2x + A$', '$y = Ae^{2x}$'], y: '$\\ln y = \\ln x^2 + \\ln A = \\ln Ax^2$.'}],
    parts: [{kind: 'pick', prompt: '${q}$. Which of these follows?', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {l: ['ln y = 4t + c', 'y = e^(4t) + e^c', 'y = 3 when t = 0, so 3 = 1 + e^c', 'e^c = 2'], w: 1, f: '$e^{4t + c}$ is $e^{4t} \\times e^c$. It should be $y = Ae^{4t}$, and then $A = 3$.'},
      {l: ['−ln(6 − x) = kt + c', 'ln(6 − x) = −kt − c', '6 − x = Ae^(−kt)', 'x = Ae^(−kt) − 6'], w: 3, f: '$6 - x = Ae^{-kt}$ gives $x = 6 - Ae^{-kt}$. Both signs were turned round.'},
      {l: ['∫ 1/y dy = ∫ 2x dx', 'ln y = x² + c', 'y = 5 when x = 0, so c = 5', 'y = e^(x² + 5)'], w: 2, f: 'It should be $\\ln 5 = 0 + c$, so $c = \\ln 5$ and $y = 5e^{x^2}$.'}],
    parts: [{kind: 'spot', prompt: 'Tap the first wrong line.', lines: '{l}', wrong: '{w}', fix: '{f}'}]}
}
);

}

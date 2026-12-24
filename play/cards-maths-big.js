/* Long exam questions: find the slip in a full solution and put it right, or plan a question one decision at a time.
   `steps: true` shows one part at a time, marked as you go. Made after the six samples Leith liked on 24 Dec 2026. */
{
const q = (head, ...parts) => `${head}${parts.map(p => `<br><br>${p}`).join('')}`;
const STEPS = ['{a}', '{b}', '{c}', '{d}', '{e}'];
const pick = (prompt, options, why) => ({kind: 'pick', prompt, options, answer: 0, why});
const later = p => ({...p, after: true});
const plan = (...ps) => Object.fromEntries(ps.map((p, i) => ['abcde'[i], i ? later(p) : p]));
const SPOT = 'One line has a slip. The lines after it carry on from the slip. Tap the first wrong line.';
const FIX = 'The slip is in this line: {bad}<br><br>Now put it right.';
const named = cs => cs.map(c => ({...c, bad: c.l[c.w]}));
const spotParts = [{kind: 'spot', prompt: SPOT, lines: '{l}', wrong: '{w}', fix: '{f}'}, {kind: 'type', after: true, prompt: FIX + ' {ask}', points: '{p}', model: '{m}'}];
const subParts = [{kind: 'spot', prompt: SPOT, lines: '{l}', wrong: '{w}', fix: '{f}'}, {kind: 'num', after: true, prompt: FIX + ' The answer should be {form}.', label: '$a =$', answer: '{A}', tol: 0}, {kind: 'num', after: true, label: '$b =$', answer: '{B}', tol: 0.001, model: '{m}'}];

CARDS.push(
{id: 'ma-big-substitution', name: 'Find the slip: a full substitution question', subj: 'maths', topic: 'Integration by substitution', spec: '1.8.4', tier: 1, start: 'K', steps: true,
  why: 'Substitution took 4 of the 5 marks you lost in December. Change three things every time: the function, the $dx$ and the limits.',
  K: {cases: named([
      {q: q('Use the substitution $x = 2\\sin u$ to find the exact value of $\\displaystyle\\int_0^1 \\sqrt{4 - x^2}\\,dx$. <b>[7]</b>'),
        l: ['$\\frac{dx}{du} = 2\\cos u$', '$x = 0$ gives $u = 0$, and $x = 1$ gives $u = \\frac\\pi6$', '$\\sqrt{4 - 4\\sin^2 u} = 2\\cos u$', '$\\displaystyle\\int_0^{\\pi/6} 4\\cos^2 u\\,du$', '$= \\displaystyle\\int_0^{\\pi/6} (2 + 2\\cos 2u)\\,du$', '$= \\Big[2u + 2\\sin 2u\\Big]_0^{\\pi/6}$', '$= \\frac\\pi3 + \\sqrt3$'], w: 5,
        f: '$\\int 2\\cos 2u\\,du = \\sin 2u$. You divide by the 2 in $2u$.', form: '$\\dfrac\\pi a + \\dfrac{\\sqrt b}{2}$', A: 3, B: 3, m: '$\\Big[2u + \\sin 2u\\Big]_0^{\\pi/6} = \\frac\\pi3 + \\frac{\\sqrt3}{2}$'},
      {q: q('Use the substitution $x = 3\\sin u$ to find the exact value of $\\displaystyle\\int_0^{3/2} \\frac{x^2}{\\sqrt{9 - x^2}}\\,dx$. <b>[7]</b>'),
        l: ['$\\frac{dx}{du} = 3\\cos u$', '$x = 0$ gives $u = 0$, and $x = \\frac32$ gives $u = \\frac\\pi6$', '$\\displaystyle\\int_0^{\\pi/6} \\frac{9\\sin^2 u}{3\\cos u} \\times 3\\cos u\\,du$', '$= \\displaystyle\\int_0^{\\pi/6} 9\\sin^2 u\\,du$', '$= \\displaystyle\\int_0^{\\pi/6} 9(1 - \\cos 2u)\\,du$', '$= \\Big[9u - \\frac92\\sin 2u\\Big]_0^{\\pi/6}$', '$= \\frac{3\\pi}{2} - \\frac{9\\sqrt3}{4}$'], w: 4,
        f: '$\\sin^2 u = \\frac12(1 - \\cos 2u)$. The half has gone, so everything after it is twice too big.', form: '$\\dfrac{3\\pi}{a} - \\dfrac{9\\sqrt3}{b}$', A: 4, B: 8, m: '$\\frac92\\Big[u - \\frac12\\sin 2u\\Big]_0^{\\pi/6} = \\frac{3\\pi}{4} - \\frac{9\\sqrt3}{8}$'},
      {q: q('Use the substitution $u = 1 + \\sqrt x$ to find the exact value of $\\displaystyle\\int_1^4 \\frac{1}{1 + \\sqrt x}\\,dx$. <b>[6]</b>'),
        l: ['$x = (u - 1)^2$', '$\\frac{dx}{du} = 2(u - 1)$', '$\\displaystyle\\int_1^4 \\frac{2(u - 1)}{u}\\,du$', '$= \\displaystyle\\int_1^4 \\Big(2 - \\frac2u\\Big)du$', '$= \\Big[2u - 2\\ln u\\Big]_1^4$', '$= 6 - 2\\ln 4$'], w: 2,
        f: '1 and 4 are values of $x$. In $u$ they are $1 + \\sqrt1 = 2$ and $1 + \\sqrt4 = 3$.', form: '$a - 2\\ln b$', A: 2, B: 1.5, m: '$\\Big[2u - 2\\ln u\\Big]_2^3 = 2 - 2\\ln\\frac32$'}]),
    ctx: '{q}', parts: subParts}
},
{id: 'ma-big-modulus', name: 'Find the slip: a full modulus question', subj: 'maths', topic: 'The modulus function', spec: '1.2.6', tier: 1, start: 'K', steps: true,
  why: 'Each branch only counts on its own side of the vertex. On 22 December you found the extra root but were not sure why it failed. The 2024 report has people keeping it too.',
  K: {cases: named([
      {q: q('$f(x) = 2|x - 3| + 1$', '(a) Find the vertex of $y = f(x)$. <b>[2]</b>', '(b) Solve $f(x) = 19 - 4x$. <b>[3]</b>', '(c) The line $y = kx + 4$ meets $y = f(x)$ at two points. Find the range of $k$. <b>[3]</b>'), ask: 'Write the right answer to the part it spoils.',
        l: ['(a) The vertex is $(3, 1)$', '(b) $x \\ge 3$: $2(x - 3) + 1 = 19 - 4x$ gives $x = 4$', '$x < 3$: $-2(x - 3) + 1 = 19 - 4x$ gives $x = 6$', 'So $x = 4$ or $x = 6$', '(c) Through the vertex: $3k + 4 = 1$, so $k = -1$', 'Parallel to the right branch: $k = 2$', 'So $-1 < k < 2$'], w: 3,
        f: '$x = 6$ came from the branch for $x < 3$, and 6 is not less than 3. Check it: $f(6) = 7$, but $19 - 24 = -5$.', p: [{text: 'x = 4 only', re: ['^(?!.*\\b6\\b).*(x ?= ?4\\b|^4$|only 4|just 4|4 only)']}], m: '$x = 4$ only'},
      {q: q('$f(x) = 4 - |3x - 6|$', '(a) Find the greatest value of $f(x)$. <b>[1]</b>', '(b) Solve $f(x) = x$. <b>[3]</b>', '(c) Hence solve $f(x) > x$. <b>[2]</b>'), ask: 'Write the right answer to the part it spoils.',
        l: ['(a) The greatest value is 4, when $x = 2$', '(b) $x \\ge 2$: $4 - (3x - 6) = x$ gives $x = \\frac52$', '$x < 2$: $4 + (3x - 6) = x$ gives $x = 1$', 'Both fit their branch, so $x = 1$ or $x = \\frac52$', '(c) The modulus graph is above the line outside the roots', 'So $x < 1$ or $x > \\frac52$'], w: 4,
        f: 'The minus sign turns the V upside down, so it is above the line between the roots. Check $x = 2$: $f(2) = 4$, which is more than 2.', p: [{text: 'x is between 1 and 2.5', re: ['1 ?< ?x ?< ?(2\\.5|5/2)', '(2\\.5|5/2) ?> ?x ?> ?1', 'x ?> ?1\\b.*x ?< ?(2\\.5|5/2)', 'x ?< ?(2\\.5|5/2).*x ?> ?1\\b', 'between 1 and (2\\.5|5/2)']}], m: '1 < x < 2.5'},
      {q: q('$f(x) = 3|x - 2| - 4$', '(a) Find the vertex of $y = f(x)$. <b>[2]</b>', '(b) Solve $f(x) = 8 - x$. <b>[3]</b>', '(c) The line $y = kx - 1$ meets $y = f(x)$ at two points. Find the range of $k$. <b>[3]</b>'), ask: 'Write the right answer to the part it spoils.',
        l: ['(a) The vertex is $(2, -4)$', '(b) $x \\ge 2$: $3(x - 2) - 4 = 8 - x$ gives $x = \\frac92$', '$x < 2$: $-3(x - 2) - 4 = 8 - x$ gives $x = -3$', 'Both fit their branch, so $x = -3$ or $x = \\frac92$', '(c) Through the vertex: $2k - 1 = -4$, so $k = -\\frac32$', 'Any steeper line meets it twice, so $k > -\\frac32$'], w: 5,
        f: 'The right branch has gradient 3. A line with $k \\ge 3$ never catches it up, so it only meets the left branch. The 2024 report says few people found this upper limit.', p: [{text: 'k is between −1.5 and 3', re: ['[-−–] ?(1\\.5|3/2) ?< ?k ?< ?3', '3 ?> ?k ?> ?[-−–] ?(1\\.5|3/2)', 'k ?> ?[-−–] ?(1\\.5|3/2).*k ?< ?3', 'k ?< ?3.*k ?> ?[-−–] ?(1\\.5|3/2)', 'between [-−–] ?(1\\.5|3/2) and 3']}], m: '−1.5 < k < 3'}]),
    ctx: '{q}', parts: spotParts}
},
{id: 'ma-big-stationary', name: 'Find the slip: stationary points and what follows', subj: 'maths', topic: 'Tangents and stationary points', spec: '1.7.2', tier: 1, start: 'K', steps: true,
  why: 'The product rule with $e^x$ cost you a mark in December. In a long question the differentiating is usually fine, and the mark goes on what you do with it.',
  K: {cases: named([
      {q: q('$f(x) = x^2e^{-2x}$', '(a) Find the exact coordinates of the stationary points of $y = f(x)$. <b>[5]</b>', '(b) Show that the one furthest to the right is a maximum. <b>[3]</b>'), ask: 'Write the right answer to part (a).',
        l: ['(a) $f\'(x) = 2xe^{-2x} - 2x^2e^{-2x}$', '$f\'(x) = 0$ gives $2xe^{-2x} = 2x^2e^{-2x}$', 'Divide by $2xe^{-2x}$, so $x = 1$', 'The only stationary point is $(1, e^{-2})$', '(b) $f\'\'(x) = (2 - 8x + 4x^2)e^{-2x}$', '$f\'\'(1) = -2e^{-2} < 0$, so it is a maximum'], w: 2,
        f: 'You can divide by $e^{-2x}$, because it is never 0. $x$ can be 0, so factorise: $2xe^{-2x}(1 - x) = 0$ gives $x = 0$ as well.', p: [{text: 'The point at the origin', re: ['\\(? ?0 ?, ?0 ?\\)?', 'origin']}, {text: 'The point where x = 1, y = e⁻²', re: ['1 ?, ?(e|1 ?/ ?e|0?\\.135)']}], m: '$(0, 0)$ and $(1, e^{-2})$'},
      {q: q('$f(x) = (x^2 - 3)e^x$', '(a) Find the exact coordinates of the stationary points of $y = f(x)$. <b>[6]</b>', '(b) The equation $f(x) = k$ has three different solutions. Find the range of $k$. <b>[2]</b>'), ask: 'Write the right answer to part (b).',
        l: ['(a) $f\'(x) = 2xe^x + (x^2 - 3)e^x$', '$= e^x(x^2 + 2x - 3)$, and $e^x$ is never 0', '$(x + 3)(x - 1) = 0$, so $x = -3$ or $x = 1$', 'Maximum $(-3, 6e^{-3})$ and minimum $(1, -2e)$', '(b) The line $y = k$ must be between the two stationary points', 'So $-2e < k < 6e^{-3}$'], w: 4,
        f: 'On the far left the curve comes down towards $y = 0$ and never crosses it. So a line below 0 misses that end and only meets the curve twice.', p: [{text: '0 < k < 6e⁻³', re: ['0 ?< ?k ?< ?(6|0?\\.29|0?\\.3)', '(6.*|0?\\.29\\d*|0?\\.3) ?> ?k ?> ?0', 'k ?> ?0\\b.*k ?< ?(6|0?\\.29|0?\\.3)', 'k ?< ?(6|0?\\.29|0?\\.3).*k ?> ?0\\b', 'between 0 and (6|0?\\.29|0?\\.3)']}], m: '$0 < k < 6e^{-3}$'},
      {q: q('$f(x) = \\dfrac{\\ln x}{x^2}$, for $x > 0$', 'Find the exact set of values of $x$ for which $f$ is increasing. <b>[6]</b>'), ask: 'Write the right set of values.',
        l: ['Let $u = \\ln x$ and $v = x^2$, so $u\' = \\frac1x$ and $v\' = 2x$', '$f\'(x) = \\dfrac{2x\\ln x - x}{x^4}$', '$= \\dfrac{2\\ln x - 1}{x^3}$', '$x^3 > 0$, so $f$ increases when $2\\ln x - 1 > 0$', '$\\ln x > \\frac12$, so $x > \\sqrt e$'], w: 1,
        f: 'The quotient rule starts with $vu\'$: $\\dfrac{x^2 \\times \\frac1x - 2x\\ln x}{x^4}$. The other way round, every sign flips, and so does the answer.', p: [{text: 'x is between 0 and √e', re: ['x ?< ?(√ ?\\(?e|sqrt ?\\(?e|root e|e ?\\^|e½|1\\.6)', '(√ ?\\(?e\\)?|sqrt ?\\(?e\\)?|root e|e ?\\^.*|1\\.6\\d*) ?> ?x']}], m: '0 < x < √e'}]),
    ctx: '{q}', parts: spotParts}
},
{id: 'ma-big-trig', name: 'Plan it: an identity, then hence solve', subj: 'maths', topic: 'Solving trig equations', spec: '1.5.6', tier: 1, start: 'K', steps: true,
  why: 'Part (b) is part (a) with a different angle in it. The marks go on not seeing that, on the range for the new angle, and on dividing solutions away.',
  K: {cases: [
      {q: q('(a) Show that $3\\cos 2\\theta + 7\\sin\\theta = 0$ can be written as $6\\sin^2\\theta - 7\\sin\\theta - 3 = 0$. <b>[2]</b>', '(b) Hence solve, for $0 \\le x < 180°$, <br>$3\\cos(4x - 60°) + 7\\sin(2x - 30°) = 0$ <b>[5]</b>'),
        ...plan(
          pick('(a) What do you replace $\\cos 2\\theta$ with?', ['$1 - 2\\sin^2\\theta$', '$2\\cos^2\\theta - 1$', '$\\cos^2\\theta - \\sin^2\\theta$', '$2\\cos\\theta$'], 'The target only has $\\sin\\theta$ in it, so pick the form with only $\\sin\\theta$.'),
          pick('(b) What is $\\theta$ here?', ['$2x - 30°$', '$4x - 60°$', '$x - 30°$', '$2x$'], '$4x - 60°$ is twice $2x - 30°$, so it is $2\\theta$.'),
          pick('The quadratic gives $\\sin\\theta = \\frac32$ or $\\sin\\theta = -\\frac13$. What happens to $\\frac32$?', ['Reject it, because $\\sin\\theta$ is never more than 1', 'Reject it, because it is not a negative number', 'Keep it, because $\\theta$ is not the same as $x$', 'Keep it, and use $\\sin^{-1}\\frac23$ to find $\\theta$'], 'Say why when you reject it, because the reason is marked.'),
          pick('Which range do you need for $\\theta$?', ['$-30° \\le \\theta < 330°$', '$0 \\le \\theta < 180°$', '$0 \\le \\theta < 360°$', '$-30° \\le \\theta < 150°$'], 'Double both ends, then take away 30°.'),
          pick('$\\sin^{-1}(-\\frac13) = -19.5°$. Which values of $\\theta$ do you use?', ['$-19.5°$ and $199.5°$', '$199.5°$ and $340.5°$', '$199.5°$ only', '$-19.5°$ and $340.5°$'], '$-19.5°$ is inside the range and $340.5°$ is outside it. They give $x = 5.3°$ and $x = 114.7°$. The negative one is the one people throw away.'))},
      {q: q('(a) Prove that $\\dfrac{\\sin 2\\theta}{1 + \\cos 2\\theta} \\equiv \\tan\\theta$. <b>[3]</b>', '(b) Hence solve, for $0 < x < \\pi$, <br>$\\dfrac{\\sin 4x}{1 + \\cos 4x} = 3\\sin 2x$ <b>[5]</b>'),
        ...plan(
          pick('(a) What do you replace $\\cos 2\\theta$ with?', ['$2\\cos^2\\theta - 1$', '$1 - 2\\sin^2\\theta$', '$\\cos^2\\theta - \\sin^2\\theta$', '$1 - \\sin^2 2\\theta$'], 'The $-1$ cancels the $1$ on the bottom, which leaves $2\\cos^2\\theta$.'),
          pick('(b) What does the left-hand side become?', ['$\\tan 2x$', '$\\tan 4x$', '$\\tan x$', '$2\\tan 2x$'], '$4x$ is $2\\theta$, so $\\theta = 2x$.'),
          pick('You have $\\tan 2x = 3\\sin 2x$. What is the best next line?', ['$\\sin 2x(1 - 3\\cos 2x) = 0$', '$\\cos 2x = \\frac13$', '$\\tan 2x - 3\\sin 2x = 0$', '$2x = \\tan^{-1}(3\\sin 2x)$'], 'Going straight to $\\cos 2x = \\frac13$ means you divided by $\\sin 2x$, and that loses solutions.'),
          pick('Which range do you need for $2x$?', ['$0 < 2x < 2\\pi$', '$0 < 2x < \\pi$', '$0 < 2x < \\frac\\pi2$', '$0 < 2x < 4\\pi$'], 'Double both ends.'),
          pick('How many solutions are there in the end?', ['3', '2', '1', '5'], '$\\sin 2x = 0$ gives $2x = \\pi$, and 0 and $2\\pi$ are not in the range. $\\cos 2x = \\frac13$ gives two more.'))}],
    ctx: '{q}', parts: STEPS}
},
{id: 'ma-big-parametric', name: 'Plan it: area under a parametric curve', subj: 'maths', topic: 'Parametric integration', spec: '1.8.2', tier: 1, start: 'K', steps: true,
  why: 'In 2022 this kind of question had a mean of 1.9 out of 9. People changed it into $x$ and $y$, or left $x$ values as the limits.',
  K: {cases: [
      {q: q('A curve has equations $x = 4\\cos t$, $y = 3\\sin 2t$, for $0 \\le t \\le \\frac\\pi2$. $R$ is the region between the curve and the $x$-axis.', '(a) Show that the area of $R$ is $\\displaystyle\\int_0^{\\pi/2} 24\\sin^2 t\\cos t\\,dt$. <b>[5]</b>', '(b) Hence find the area of $R$. <b>[3]</b>', '(c) Find the gradient of the curve when $t = \\frac\\pi6$. <b>[3]</b>'),
        ...plan(
          pick('(a) What do you integrate with respect to $t$?', ['$y\\,\\dfrac{dx}{dt}$', '$y$', '$x\\,\\dfrac{dy}{dt}$', '$\\dfrac{dy}{dt} \\div \\dfrac{dx}{dt}$'], 'Area is $\\int y\\,dx$, and $dx = \\frac{dx}{dt}\\,dt$.'),
          pick('$x$ goes from 0 to 4. What are the limits for $t$, bottom then top?', ['$\\frac\\pi2$ then $0$', '$0$ then $\\frac\\pi2$', '$0$ then $4$', '$0$ then $\\pi$'], '$x = 0$ when $t = \\frac\\pi2$, and $x = 4$ when $t = 0$.'),
          pick('You have $\\displaystyle\\int_{\\pi/2}^0 -24\\sin^2 t\\cos t\\,dt$. What do you do with the minus sign?', ['Swap the limits, which changes the sign', 'Drop it, because an area is positive', 'Change $-\\sin^2 t$ into $\\cos^2 t$', 'Square root and then square it again'], 'It is a show that, so the sign has to go for a reason you can write down.'),
          pick('(b) How do you integrate $24\\sin^2 t\\cos t$?', ['Reverse chain rule, to get $8\\sin^3 t$', 'By parts, with $u = \\sin^2 t$', 'Use $\\sin^2 t = \\frac12(1 - \\cos 2t)$ first', 'Integrate each one, to get $8\\sin^3 t\\sin t$'], '$\\cos t$ is the derivative of $\\sin t$, so it is a power of $\\sin t$. The area is 8. The 2022 report says people used parts and got stuck.'),
          pick('(c) What do you work out?', ['$\\dfrac{6\\cos 2t}{-4\\sin t}$ at $t = \\frac\\pi6$', '$\\dfrac{-4\\sin t}{6\\cos 2t}$ at $t = \\frac\\pi6$', '$6\\cos 2t$ at $t = \\frac\\pi6$', '$24\\sin^2 t\\cos t$ at $t = \\frac\\pi6$'], '$\\frac{dy}{dx} = \\frac{dy}{dt} \\div \\frac{dx}{dt}$. It comes to $-\\frac32$.'))},
      {q: q('A curve has equations $x = \\ln(t + 2)$, $y = \\dfrac{1}{t + 1}$, for $t > -1$. $R$ is the region between the curve, the $x$-axis and the lines $x = \\ln 2$ and $x = \\ln 4$.', '(a) Show that the area of $R$ is $\\displaystyle\\int_0^2 \\frac{1}{(t + 1)(t + 2)}\\,dt$. <b>[4]</b>', '(b) Hence find the exact area of $R$. <b>[5]</b>', '(c) Find a Cartesian equation of the curve and state its domain. <b>[4]</b>'),
        ...plan(
          pick('(a) Where does the $(t + 2)$ on the bottom come from?', ['$\\dfrac{dx}{dt} = \\dfrac{1}{t + 2}$', '$x = \\ln(t + 2)$ goes on the bottom', '$y = \\dfrac{1}{t + 1}$ has 1 added to it', '$\\dfrac{dy}{dt} = \\dfrac{1}{t + 2}$'], 'The area is $\\int y\\,\\frac{dx}{dt}\\,dt$.'),
          pick('(a) Where do the limits 0 and 2 come from?', ['$\\ln(t + 2) = \\ln 2$ and $\\ln(t + 2) = \\ln 4$', '$\\dfrac{1}{t + 1} = \\ln 2$ and $\\dfrac{1}{t + 1} = \\ln 4$', 'Putting $\\ln 2$ and $\\ln 4$ in for $t$', 'The domain, because $t > -1$'], 'The lines give values of $x$, so solve for $t$ and show it. It is a show that.'),
          pick('(b) How do you start?', ['Split it into partial fractions', 'Use $\\ln$ of the whole bottom', 'By parts, with $u = \\frac{1}{t + 1}$', 'Multiply out and use the power rule'], '$\\frac{1}{t + 1} - \\frac{1}{t + 2}$, which gives two logs.'),
          pick('(b) You reach $(\\ln 3 - \\ln 4) - (\\ln 1 - \\ln 2)$. What is that as one log?', ['$\\ln\\frac32$', '$\\ln\\frac38$', '$\\ln\\frac34$', '$\\ln 6$'], '$\\ln\\frac34 - \\ln\\frac12$, and taking away logs divides: $\\frac34 \\div \\frac12 = \\frac32$.'),
          pick('(c) The equation is $y = \\dfrac{1}{e^x - 1}$. What is the domain?', ['$x > 0$', '$x > -1$', '$x \\ne 0$', '$\\ln 2 \\le x \\le \\ln 4$'], '$t > -1$ means $t + 2 > 1$, so $x > \\ln 1 = 0$. $x > -1$ is the condition on $t$.'))}],
    ctx: '{q}', parts: STEPS}
},
{id: 'ma-big-numerical', name: 'Plan it: a root you cannot solve for', subj: 'maths', topic: 'Iteration', spec: '1.9.1', tier: 1, start: 'K', steps: true,
  why: 'The last part is where the marks go. In 2021, 2023 and 2024 people iterated again as a proof, tested the wrong function, or left out “continuous”.',
  K: {cases: [
      {q: q('A curve has equation $y = \\dfrac{3\\ln x}{x^2 + 2}$, for $x > 0$.', '(a) Find $\\dfrac{dy}{dx}$. <b>[3]</b>', '(b) Show that the $x$-coordinate, $\\alpha$, of its maximum satisfies $x = e^{\\frac12 + \\frac{1}{x^2}}$. <b>[3]</b>', '(c) Use $x_{n+1} = e^{\\frac12 + \\frac{1}{x_n^2}}$ with $x_1 = 2$ to find $\\alpha$ to 2 decimal places. <b>[3]</b>', '(d) Prove that your value is right to 2 decimal places. <b>[3]</b>'),
        ...plan(
          pick('(b) What do you set equal to 0?', ['Only the numerator of $\\frac{dy}{dx}$', 'Only the denominator of $\\frac{dy}{dx}$', '$y$ itself', 'The numerator minus the denominator'], 'A fraction is 0 when its top is 0. The bottom, $(x^2 + 2)^2$, is never 0.'),
          pick('(b) You reach $x^2 + 2 = 2x^2\\ln x$. What do you do next?', ['Divide by $2x^2$ to get $\\ln x$ on its own', 'Divide by $\\ln x$ to get $x^2$ on its own', 'Take logs of both sides, one term at a time', 'Take $x^2$ from both sides and square root'], 'The target is $x = e^{\\dots}$, so aim for $\\ln x = \\dots$ first.'),
          pick('(c) gives 2.08. Which function do you use in (d)?', ['$h(x) = x^2 + 2 - 2x^2\\ln x$', '$h(x) = e^{\\frac12 + \\frac{1}{x^2}}$', '$h(x) = \\dfrac{3\\ln x}{x^2 + 2}$', '$h(x) = 2x^2\\ln x$'], 'It has to be 0 at $\\alpha$. The iteration formula is equal to $\\alpha$ there, so it never changes sign.'),
          pick('(d) Which values of $x$ do you put in?', ['2.075 and 2.085', '2.07 and 2.09', '2.08 and 2.09', '2.0 and 2.1'], 'Everything between 2.075 and 2.085 rounds to 2.08.'),
          pick('(d) Which ending gets the last mark?', ['Sign change and $h$ is continuous, so $\\alpha = 2.08$ to 2 d.p.', 'Sign change, so $h$ is continuous and $\\alpha = 2.08$ to 2 d.p.', 'The iterations settle down to 2.08, so $\\alpha = 2.08$ to 2 d.p.', 'The two values are both close to 0, so $\\alpha = 2.08$ to 2 d.p.'], 'A sign change does not make it continuous. You need both, and then the conclusion.'))},
      {q: q('$f(x) = 3\\ln x - x + 4$, for $x > 0$', '(a) Show that $f(x) = 0$ has a root, $\\beta$, between 11 and 12. <b>[2]</b>', '(b) Use Newton-Raphson once, with $x_1 = 11$, to find a second approximation to $\\beta$. <b>[3]</b>', '(c) Explain why $x_1 = 3$ cannot be used. <b>[1]</b>', '(d) Show that $f(x) = 0$ has exactly two roots. <b>[3]</b>'),
        ...plan(
          pick('(a) $f(11) = 0.19$ and $f(12) = -0.55$. What do you write?', ['Sign change and $f$ is continuous, so there is a root between 11 and 12', 'Sign change, so $f$ is continuous and it has a root between 11 and 12', 'One is positive and the other is negative, as was needed in the question', '$f(11)$ is nearly 0, so there must be a root that is very close to 11'], 'All of it is needed: the sign change, that $f$ is continuous, and where the root is.'),
          pick('(b) What do you work out?', ['$11 - \\dfrac{f(11)}{f\'(11)}$', '$11 - \\dfrac{f\'(11)}{f(11)}$', '$11 + \\dfrac{f(11)}{f\'(11)}$', '$\\dfrac{f(11)}{f\'(11)}$'], 'It is in the formulae booklet. Show the numbers going in, because a value on its own can lose the method marks.'),
          pick('(c) Why does $x_1 = 3$ fail?', ['$f\'(3) = 0$, so the tangent never meets the $x$-axis', '$f(3) = 0$, so 3 is already one of the roots', '$f(3)$ is undefined, so there is no tangent', '3 is too far away from 11 to reach the root'], '$f\'(x) = \\frac3x - 1$. The tangent is flat there, and the formula divides by 0.'),
          pick('(d) What is (c) for?', ['$x = 3$ is the only stationary point', '$x = 3$ is the other root', 'The roots are the same distance from 3', '$f$ is not continuous at $x = 3$'], '$f\'(x) = 0$ only at 3, so the curve goes up and then down, once.'),
          pick('(d) What finishes it?', ['The maximum is above the $x$-axis, and $f$ is negative on both sides of it', 'The maximum is above the $x$-axis, so $f$ has to cross the axis twice', 'There is a sign change, so there must be two roots of the equation', 'Newton-Raphson finds two answers if you start from two places'], 'A high maximum is not enough, because the curve could level off above the axis. Show a negative value on each side.'))}],
    ctx: '{q}', parts: STEPS}
}
);
// ---------- find the slip ----------
CARDS.push(
{id: 'ma-big-implicit', name: 'Find the slip: tangents to an implicit curve', subj: 'maths', topic: 'Implicit differentiation', spec: '1.7.4', tier: 1, start: 'K', steps: true,
  why: 'Two places lose the marks: the product rule on the $xy$ term, and then answering a different question from the one that was asked.',
  K: {cases: named([
      {q: q('A curve has equation $x^2 + xy + y^2 = 7$.', '(a) Find $\\dfrac{dy}{dx}$ at the point $(1, 2)$. <b>[4]</b>', '(b) Find an equation of the normal at $(1, 2)$. Write it as $ax + by + c = 0$ with integers $a$, $b$ and $c$. <b>[3]</b>'), ask: 'Write the right equation for (b).',
        l: ['(a) $2x + x\\frac{dy}{dx} + 2y\\frac{dy}{dx} = 0$', 'At $(1, 2)$: $2 + 5\\frac{dy}{dx} = 0$', '$\\frac{dy}{dx} = -\\frac25$', '(b) The normal has gradient $\\frac52$', '$y - 2 = \\frac52(x - 1)$', '$5x - 2y - 1 = 0$'], w: 0,
        f: '$xy$ is a product, so it gives $y + x\\frac{dy}{dx}$. The $y$ is missing. With it, $4 + 5\\frac{dy}{dx} = 0$.', p: [{text: '5x − 4y + 3 = 0', re: ['5x ?[-−–] ?4y ?\\+ ?3 ?= ?0', '4y ?[-−–] ?5x ?[-−–] ?3 ?= ?0', '[-−–] ?5x ?\\+ ?4y ?[-−–] ?3 ?= ?0']}], m: '5x − 4y + 3 = 0'},
      {q: q('A curve has equation $x^2 - 2xy + 4y^2 = 12$.', '(a) Show that $\\dfrac{dy}{dx} = \\dfrac{y - x}{4y - x}$. <b>[4]</b>', '(b) Find the points where the tangent is parallel to the $y$-axis. <b>[4]</b>'), ask: 'Write the right points for (b).',
        l: ['(a) $2x - 2y - 2x\\frac{dy}{dx} + 8y\\frac{dy}{dx} = 0$', '$\\frac{dy}{dx}(8y - 2x) = 2y - 2x$, which gives the result', '(b) Parallel to the $y$-axis, so $y - x = 0$', '$x^2 - 2x^2 + 4x^2 = 12$, so $x = \\pm2$', 'The points are $(2, 2)$ and $(-2, -2)$'], w: 2,
        f: 'That finds where the gradient is 0, which is parallel to the $x$-axis. For a vertical tangent the bottom is 0: $x = 4y$, so $12y^2 = 12$.', p: [{text: 'x = 4 when y = 1', re: ['(^|[^-−– ]) ?\\(? ?4 ?, ?1\\b']}, {text: 'x = −4 when y = −1', re: ['[-−–] ?4 ?, ?[-−–] ?1\\b']}], m: '(4, 1) and (−4, −1)'}]),
    ctx: '{q}', parts: spotParts}
},
{id: 'ma-big-binomial', name: 'Find the slip: a full binomial question', subj: 'maths', topic: 'Binomial expansion', spec: '1.4.6', tier: 1, start: 'K', steps: true,
  why: 'Square the whole bracket, and state where it is valid. Very few people got the range right in 2021.',
  K: {cases: named([
      {q: q('(a) Expand $\\sqrt{4 + 3x}$ in ascending powers of $x$, up to the term in $x^2$. <b>[4]</b>', '(b) State the range of $x$ for which it is valid. <b>[1]</b>', '(c) Use $x = \\frac1{10}$ to estimate $\\sqrt{4.3}$. <b>[2]</b>'), ask: 'What is the right coefficient of $x^2$ in (a)?',
        l: ['(a) $(4 + 3x)^{\\frac12} = 2\\left(1 + \\frac{3x}{4}\\right)^{\\frac12}$', '$= 2\\left[1 + \\frac12 \\times \\frac{3x}{4} - \\frac18 \\times \\frac{3x^2}{4}\\right]$', '$= 2 + \\frac34x - \\frac{3}{16}x^2$', '(b) $\\left|\\frac{3x}{4}\\right| < 1$, so $|x| < \\frac43$', '(c) $2 + 0.075 - 0.001875 = 2.0731$'], w: 1,
        f: 'Square all of $\\frac{3x}{4}$ to get $\\frac{9x^2}{16}$. Then $2 \\times -\\frac18 \\times \\frac{9}{16} = -\\frac{9}{64}$.', p: [{text: '−9 over 64', re: ['[-−–] ?9 ?/ ?64', '[-−–] ?0?\\.1406', '[-−–] ?0?\\.141']}], m: '−9/64'},
      {q: q('$f(x) = \\dfrac{1}{1 - 2x} + \\dfrac{3}{3 + x}$', '(a) Expand $f(x)$ in ascending powers of $x$, up to the term in $x^2$. <b>[5]</b>', '(b) State the range of $x$ for which it is valid. <b>[2]</b>'), ask: 'Write the right range.',
        l: ['(a) $(1 - 2x)^{-1} = 1 + 2x + 4x^2 + \\dots$', '$\\frac{3}{3 + x} = \\left(1 + \\frac x3\\right)^{-1} = 1 - \\frac x3 + \\frac{x^2}{9} - \\dots$', '$f(x) = 2 + \\frac53x + \\frac{37}{9}x^2 + \\dots$', '(b) The first needs $|x| < \\frac12$ and the second needs $|x| < 3$', 'So $f(x)$ is valid for $|x| < 3$'], w: 4,
        f: 'Both have to work at once, so take the smaller one. At $x = 1$ the first series is $1 + 2 + 4 + \\dots$, which has no limit.', p: [{text: 'The size of x is less than a half', re: ['x ?\\|? ?< ?(1/2|0?\\.5|½)', '(1/2|0?\\.5|½) ?> ?\\|? ?x']}], m: '−1/2 < x < 1/2'}]),
    ctx: '{q}', parts: spotParts}
},
{id: 'ma-big-model', name: 'Find the slip: an exponential model', subj: 'maths', topic: 'Exponential growth and decay', spec: '1.6.1', tier: 1, start: 'K', steps: true,
  why: 'The 2022 report says the hard step is seeing a quadratic in $e^{kt}$. A rate of change means differentiate, every time.',
  K: {cases: named([
      {q: q('A car is worth £$V$ when it is $t$ years old, where $V = 14\\,000e^{-kt} + 1500$. When $t = 2$ it is worth £9000.', '(a) Find what it was worth when new. <b>[1]</b>', '(b) Find the exact value of $k$. <b>[3]</b>', '(c) Find the rate at which its value is falling when $t = 2$. <b>[3]</b>'), ask: 'Write the right answer to (c), to 3 significant figures.',
        l: ['(a) $14\\,000 + 1500$, so £15 500', '(b) $7500 = 14\\,000e^{-2k}$, so $e^{-2k} = \\frac{15}{28}$', '$k = \\frac12\\ln\\frac{28}{15} = 0.312$', '(c) $\\frac{dV}{dt} = -kV = -0.312 \\times 9000$', 'It is falling at £2810 a year'], w: 3,
        f: '$\\frac{dV}{dt} = -14\\,000ke^{-kt}$. The 1500 goes when you differentiate, so it is $-k(V - 1500) = -0.312 \\times 7500$.', p: [{text: '£2340 a year', re: ['2[ ,]?34\\d', '2[ ,]?340']}], m: '£2340 a year'},
      {q: q('Two populations, in thousands, after $t$ years are $N = 5 + 2e^{0.1t}$ and $M = 11e^{0.05t}$.', '(a) Find each population at the start. <b>[2]</b>', '(b) Find the value of $t$ when they are equal. <b>[5]</b>'), ask: 'Write the right value of $t$, to 3 significant figures.',
        l: ['(a) $N = 7$ and $M = 11$, so 7000 and 11 000', '(b) $5 + 2e^{0.1t} = 11e^{0.05t}$', '$\\ln 5 + \\ln 2 + 0.1t = \\ln 11 + 0.05t$', '$0.05t = \\ln\\frac{11}{10}$', '$t = 1.91$'], w: 2,
        f: 'You cannot take logs term by term. Let $y = e^{0.05t}$: $2y^2 - 11y + 5 = 0$, so $y = 5$ or $y = \\frac12$. $y = \\frac12$ gives a negative $t$, so $t = 20\\ln 5$.', p: [{text: 't = 32.2', re: ['32\\.[12]', '20 ?ln ?\\(?5']}], m: 't = 32.2'}]),
    ctx: '{q}', parts: spotParts}
},
{id: 'ma-big-geometric', name: 'Find the slip: a full geometric series question', subj: 'maths', topic: 'Geometric series', spec: '1.4.4', tier: 1, start: 'K', steps: true,
  why: '$\\ln r$ is negative when $r < 1$, so dividing by it turns the inequality round.',
  K: {cases: named([
      {q: q('A geometric series has first term 200 and common ratio 0.9.', '(a) Find the sum to infinity. <b>[2]</b>', '(b) Find the smallest $n$ for which the sum of the first $n$ terms is more than 1900. <b>[4]</b>'), ask: 'Write the right value of $n$.',
        l: ['(a) $\\frac{200}{1 - 0.9} = 2000$', '(b) $2000(1 - 0.9^n) > 1900$', '$0.9^n < 0.05$', '$n\\ln 0.9 < \\ln 0.05$', '$n < 28.4$', 'So $n = 28$'], w: 4,
        f: '$\\ln 0.9$ is negative, so dividing by it gives $n > 28.4$. The smallest whole number is 29.', p: [{text: 'n = 29', re: ['\\b29\\b']}], m: 'n = 29'},
      {q: q('The first three terms of a geometric series are $k + 10$, $k$ and $2k - 21$, where $k > 0$.', '(a) Show that $k^2 - k - 210 = 0$. <b>[3]</b>', '(b) Find the common ratio. <b>[3]</b>', '(c) Find the sum to infinity. <b>[2]</b>'), ask: 'Write the right answer to (c).',
        l: ['(a) $\\frac{k}{k + 10} = \\frac{2k - 21}{k}$', '$k^2 = 2k^2 - k - 210$, so $k^2 - k - 210 = 0$', '(b) $(k - 15)(k + 14) = 0$ and $k > 0$, so $k = 15$', '$r = \\frac{2k - 21}{k} = \\frac{9}{15} = \\frac35$', '(c) $\\frac{15}{1 - \\frac35} = 37.5$'], w: 4,
        f: '15 is the second term. The first term is $k + 10 = 25$, so it is $25 \\div \\frac25$.', p: [{text: '62.5', re: ['62\\.5', '125 ?/ ?2', '62 ?½']}], m: '62.5'}]),
    ctx: '{q}', parts: spotParts}
},
{id: 'ma-big-functions', name: 'Find the slip: ranges, inverses and domains', subj: 'maths', topic: 'Composite and inverse functions', spec: '1.2.7', tier: 1, start: 'K', steps: true,
  why: 'The domain of an inverse was a lost mark in 2023 and 2024. It is the range of the function you started with.',
  K: {cases: named([
      {q: q('$f(x) = \\dfrac{3x + 2}{x - 1}$, for $x > 1$', '(a) Show that $f(x) = 3 + \\dfrac{5}{x - 1}$. <b>[2]</b>', '(b) Find the range of $f$. <b>[2]</b>', '(c) Find $f^{-1}(x)$ and state its domain. <b>[4]</b>'), ask: 'Write the right answer to the part it spoils.',
        l: ['(a) $3x + 2 = 3(x - 1) + 5$, so $f(x) = 3 + \\frac{5}{x - 1}$', '(b) $x > 1$, so $\\frac{5}{x - 1} > 0$ and $f(x) > 3$', '(c) $y(x - 1) = 3x + 2$, so $x(y - 3) = y + 2$', '$f^{-1}(x) = \\frac{x + 2}{x - 3}$', 'The bottom cannot be 0, so the domain is $x \\ne 3$'], w: 4,
        f: 'The domain of $f^{-1}$ is the range of $f$. Values below 3 never come out of $f$, so they cannot go into $f^{-1}$.', p: [{text: 'x > 3', re: ['x ?> ?3', '3 ?< ?x']}], m: 'x > 3'},
      {q: q('$f(x) = x^2 - 6x + 11$, for $0 \\le x \\le 5$', '(a) Find the range of $f$. <b>[3]</b>', '(b) Explain why $f$ has no inverse. <b>[1]</b>'), ask: 'Write the right range.',
        l: ['(a) $f(0) = 11$ and $f(5) = 6$', 'So $6 \\le f(x) \\le 11$', '(b) $f(1) = 6$ and $f(5) = 6$, so $f$ is not one-to-one', 'So $f$ has no inverse'], w: 1,
        f: 'The ends are not always the least and greatest. $f(x) = (x - 3)^2 + 2$, so the least value is 2, at $x = 3$, which is inside the domain.', p: [{text: 'From 2 up to 11', re: ['2 ?(≤|<=|=<|<) ?(f ?(\\(x\\))?|y) ?(≤|<=|=<|<) ?11', '11 ?(≥|>=|>) ?(f ?(\\(x\\))?|y) ?(≥|>=|>) ?2\\b', '(between|from) 2 (and|to) 11', '\\[ ?2 ?, ?11 ?\\]']}], m: '2 ≤ f(x) ≤ 11'}]),
    ctx: '{q}', parts: spotParts}
},
{id: 'ma-big-logs', name: 'Find the slip: solving with logs and powers', subj: 'maths', topic: 'Exponential equations', spec: '1.6.4', tier: 1, start: 'K', steps: true,
  why: 'A log has to be of something positive, but the answer to a log can be negative. People mix these up and reject good answers.',
  K: {cases: named([
      {q: q('Solve $\\log_3(x - 1) + \\log_3(x + 5) = 3$. <b>[5]</b>'), ask: 'Solve it.',
        l: ['$x > 1$, so that both logs exist', '$\\log_3\\big((x - 1) + (x + 5)\\big) = 3$', '$2x + 4 = 3^3 = 27$', '$x = 11.5$'], w: 1,
        f: 'Adding logs multiplies: $(x - 1)(x + 5) = 27$, so $x^2 + 4x - 32 = 0$ and $(x - 4)(x + 8) = 0$. $x = -8$ makes both logs undefined, so reject it.', p: [{text: 'x = 4 only', re: ['^(?!.*\\b8\\b).*(x ?= ?4\\b|^4$|only 4|just 4|4 only)', '4\\b.*(reject|not|ignore).*8', '(reject|not|ignore).*8.*4\\b', '8.*(reject|not valid|invalid|ignore).*4\\b']}], m: 'x = 4'},
      {q: q('(a) Show that $3^{2x + 1} - 10 \\times 3^x + 3 = 0$ can be written as $3y^2 - 10y + 3 = 0$, where $y = 3^x$. <b>[2]</b>', '(b) Hence solve $3^{2x + 1} - 10 \\times 3^x + 3 = 0$. <b>[3]</b>'), ask: 'Write the right answer to (b).',
        l: ['(a) $3^{2x + 1} = 3 \\times (3^x)^2 = 3y^2$, which gives the result', '(b) $(3y - 1)(y - 3) = 0$, so $y = 3$ or $y = \\frac13$', '$3^x = 3$ gives $x = 1$', '$3^x = \\frac13$ gives a negative $x$, so reject it', 'So $x = 1$'], w: 3,
        f: '$3^x$ cannot be negative, but $x$ can be. $3^{-1} = \\frac13$, so $x = -1$ is fine.', p: [{text: 'x = 1 and x = −1', re: ['(±|\\+/?[-−–]) ?1', '\\b1\\b.*[-−–] ?1\\b', '[-−–] ?1\\b.*[^-−– ] ?1\\b']}], m: 'x = 1 and x = −1'}]),
    ctx: '{q}', parts: spotParts}
},
{id: 'ma-big-circle', name: 'Find the slip: a full circle question', subj: 'maths', topic: 'Circles', spec: '1.3.1', tier: 1, start: 'K', steps: true,
  why: 'With an unknown $k$ the algebra is long, so the slip is usually a sign near the end. Test your answer with one easy value of $k$.',
  K: {cases: named([
      {q: q('A circle has equation $x^2 + y^2 - 10x + 4y + 13 = 0$.', '(a) Find its centre and radius. <b>[3]</b>', '(b) Find the exact distance from $O$ to the point on the circle furthest from $O$. <b>[2]</b>'), ask: 'Write the right radius.',
        l: ['(a) $(x - 5)^2 - 25 + (y + 2)^2 - 4 + 13 = 0$', 'The centre is $(5, -2)$', '$r^2 = 25 + 4 + 13 = 42$, so $r = \\sqrt{42}$', '(b) The centre is $\\sqrt{29}$ from $O$', 'The furthest point is $\\sqrt{29} + \\sqrt{42}$ from $O$'], w: 2,
        f: 'The 13 is on the left, so it changes sign when it moves: $r^2 = 25 + 4 - 13 = 16$. The furthest point is $\\sqrt{29} + 4$ from $O$.', p: [{text: 'r = 4', re: ['(= ?|^ ?|is )4\\b(?!\\d)']}], m: 'r = 4'},
      {q: q('The line $y = 2x + k$ meets the circle $(x - 3)^2 + (y - 1)^2 = 20$ at two points.', 'Find the range of values of $k$. <b>[7]</b>'), ask: 'Write the right range.',
        l: ['$(x - 3)^2 + (2x + k - 1)^2 = 20$', '$5x^2 + (4k - 10)x + k^2 - 2k - 10 = 0$', 'Two points: $(4k - 10)^2 - 20(k^2 - 2k - 10) > 0$', '$-4k^2 - 40k + 300 > 0$', '$k^2 + 10k - 75 > 0$', '$(k + 15)(k - 5) > 0$, so $k < -15$ or $k > 5$'], w: 4,
        f: 'Dividing by $-4$ turns the inequality round: $k^2 + 10k - 75 < 0$. Check with $k = 100$: that line is nowhere near the circle.', p: [{text: 'k is between −15 and 5', re: ['[-−–] ?15 ?< ?k ?< ?5', '5 ?> ?k ?> ?[-−–] ?15', 'k ?> ?[-−–] ?15.*k ?< ?5', 'k ?< ?5.*k ?> ?[-−–] ?15', 'between [-−–] ?15 and 5']}], m: '−15 < k < 5'}]),
    ctx: '{q}', parts: spotParts}
},
{id: 'ma-big-parts', name: 'Find the slip: a definite integral by parts', subj: 'maths', topic: 'Integration by parts', spec: '1.8.7', tier: 1, start: 'K', steps: true,
  why: 'There are two minus signs to look after: the one in the formula, and the one from the bottom limit. Put brackets round the second part.',
  K: {cases: named([
      {q: q('Find the exact value of $\\displaystyle\\int_1^e x^2\\ln x\\,dx$. <b>[5]</b>'),
        l: ['$u = \\ln x$ and $\\frac{dv}{dx} = x^2$, so $\\frac{du}{dx} = \\frac1x$ and $v = \\frac{x^3}{3}$', '$\\Big[\\frac{x^3}{3}\\ln x\\Big]_1^e - \\displaystyle\\int_1^e \\frac{x^2}{3}\\,dx$', '$= \\frac{e^3}{3} - \\Big[\\frac{x^3}{9}\\Big]_1^e$', '$= \\frac{e^3}{3} - \\frac{e^3}{9} - \\frac19$', '$= \\frac{2e^3 - 1}{9}$'], w: 3,
        f: '$-\\left(\\frac{e^3}{9} - \\frac19\\right)$ is $-\\frac{e^3}{9} + \\frac19$. The bracket was left out.', form: '$\\dfrac{ae^3 + b}{9}$', A: 2, B: 1, m: '$\\frac{e^3}{3} - \\frac{e^3}{9} + \\frac19 = \\frac{2e^3 + 1}{9}$'},
      {q: q('Find the exact value of $\\displaystyle\\int_0^{\\pi/4} x\\cos 2x\\,dx$. <b>[5]</b>'),
        l: ['$u = x$ and $\\frac{dv}{dx} = \\cos 2x$', '$\\frac{du}{dx} = 1$ and $v = \\frac12\\sin 2x$', '$\\Big[\\frac12x\\sin 2x\\Big]_0^{\\pi/4} - \\displaystyle\\int_0^{\\pi/4} \\frac12\\sin 2x\\,dx$', '$= \\Big[\\frac12x\\sin 2x - \\frac14\\cos 2x\\Big]_0^{\\pi/4}$', '$= \\frac\\pi8 + \\frac14$'], w: 3,
        f: '$\\int\\frac12\\sin 2x\\,dx = -\\frac14\\cos 2x$, and there is already a minus in front. The two make a plus.', form: '$\\dfrac\\pi a + b$', A: 8, B: -0.25, m: '$\\Big[\\frac12x\\sin 2x + \\frac14\\cos 2x\\Big]_0^{\\pi/4} = \\frac\\pi8 - \\frac14$'}]),
    ctx: '{q}', parts: subParts}
},
{id: 'ma-big-vectors', name: 'Find the slip: finding a point with vectors', subj: 'maths', topic: 'Vector problem solving', spec: '1.10.4', tier: 1, start: 'K', steps: true,
  why: 'Draw it, even badly. The order of the letters and the ratio are both much easier to see on a sketch.',
  K: {cases: named([
      {q: q('$A$ is $(1, 2, -1)$, $B$ is $(4, 0, 3)$ and $C$ is $(5, 3, 2)$. $ABCD$ is a parallelogram.', '(a) Find the exact length of $AB$. <b>[2]</b>', '(b) Find the coordinates of $D$. <b>[3]</b>'), ask: 'Write the right coordinates of $D$.',
        l: ['(a) $\\overrightarrow{AB} = 3\\mathbf i - 2\\mathbf j + 4\\mathbf k$', '$|\\overrightarrow{AB}| = \\sqrt{9 + 4 + 16} = \\sqrt{29}$', '(b) $\\overrightarrow{AD} = \\overrightarrow{CB} = -\\mathbf i - 3\\mathbf j + \\mathbf k$', '$\\overrightarrow{OD} = \\overrightarrow{OA} + \\overrightarrow{AD} = -\\mathbf j$', '$D$ is $(0, -1, 0)$'], w: 2,
        f: 'Go round $ABCD$ in order. $AD$ and $BC$ point the same way, so $\\overrightarrow{AD} = \\overrightarrow{BC} = \\mathbf i + 3\\mathbf j - \\mathbf k$.', p: [{text: '2, 5 and −2', re: ['2 ?, ?5 ?, ?[-−–] ?2\\b', '2i ?\\+ ?5j ?[-−–] ?2k']}], m: '(2, 5, −2)'},
      {q: q('$A$ is $(1, 4, 0)$ and $B$ is $(7, 1, 3)$. $P$ is on $AB$ with $AP : PB = 2 : 1$.', '(a) Find the coordinates of $P$. <b>[3]</b>', '(b) Find the exact distance $OP$. <b>[2]</b>'), ask: 'Write the right coordinates of $P$.',
        l: ['(a) $\\overrightarrow{AB} = 6\\mathbf i - 3\\mathbf j + 3\\mathbf k$', '$\\overrightarrow{AP} = \\frac12\\overrightarrow{AB} = 3\\mathbf i - 1.5\\mathbf j + 1.5\\mathbf k$', '$P$ is $(4, 2.5, 1.5)$', '(b) $OP = \\sqrt{16 + 6.25 + 2.25} = \\sqrt{24.5}$'], w: 1,
        f: '$2 : 1$ is 3 parts altogether, and $AP$ is 2 of them. So $\\overrightarrow{AP} = \\frac23\\overrightarrow{AB} = 4\\mathbf i - 2\\mathbf j + 2\\mathbf k$, and $OP = \\sqrt{33}$.', p: [{text: '5, 2 and 2', re: ['5 ?, ?2 ?, ?2\\b', '5i ?\\+ ?2j ?\\+ ?2k']}], m: '(5, 2, 2)'}]),
    ctx: '{q}', parts: spotParts}
}
);
// ---------- plan it ----------
CARDS.push(
{id: 'ma-big-harmonic', name: 'Plan it: R and alpha, then a model', subj: 'maths', topic: 'Harmonic form', spec: '1.5.5', tier: 1, start: 'K', steps: true,
  why: 'Part (a) is there so that you never touch two trig functions again. Every later part uses the single one.',
  K: {cases: [
      {q: q('(a) Write $5\\cos\\theta - 12\\sin\\theta$ as $R\\cos(\\theta + \\alpha)$, with $R > 0$ and $0 < \\alpha < 90°$. <b>[3]</b>', 'The depth of water, $H$ metres, $t$ hours after midnight is $H = 20 + 5\\cos(30t)° - 12\\sin(30t)°$, for $0 \\le t < 12$.', '(b) Find the greatest depth. <b>[1]</b>', '(c) Find the time when it happens. <b>[3]</b>'),
        ...plan(
          pick('(a) What is $\\tan\\alpha$?', ['$\\frac{12}{5}$', '$\\frac{5}{12}$', '$-\\frac{12}{5}$', '$\\frac{12}{13}$'], '$R\\cos\\alpha = 5$ and $R\\sin\\alpha = 12$. So $R = 13$ and $\\alpha = 67.4°$.'),
          pick('(b) $H = 20 + 13\\cos(30t + 67.4)°$. What is the greatest depth?', ['33 m', '13 m', '20 m', '37 m'], 'The most $\\cos$ can be is 1, so it is $20 + 13$.'),
          pick('(c) Which equation do you solve?', ['$\\cos(30t + 67.4)° = 1$', '$\\cos(30t + 67.4)° = 0$', '$20 + 13\\cos(30t + 67.4)° = 0$', '$30t + 67.4 = 33$'], 'That is what makes it the greatest. There is no need to differentiate.'),
          pick('(c) What does $30t + 67.4$ equal?', ['360', '0', '90', '180'], '0 would make $t$ negative, so it is the next one round.'),
          pick('(c) $t = 9.75$. What time is it?', ['9:45 am', '9:75 am', '9:45 pm', '10:15 am'], '0.75 of an hour is 45 minutes. The question asks for a time, so $t = 9.75$ is not finished.'))},
      {q: q('(a) Write $8\\sin x + 15\\cos x$ as $R\\sin(x + \\alpha)$, with $R > 0$ and $0 < \\alpha < \\frac\\pi2$. <b>[3]</b>', '(b) Find the greatest value of $\\dfrac{34}{20 + 8\\sin x + 15\\cos x}$. <b>[2]</b>', '(c) Solve $8\\sin 2x + 15\\cos 2x = 10$ for $0 \\le x < \\pi$. <b>[4]</b>'),
        ...plan(
          pick('(a) What is $\\tan\\alpha$?', ['$\\frac{15}{8}$', '$\\frac{8}{15}$', '$\\frac{15}{17}$', '$-\\frac{15}{8}$'], '$R\\cos\\alpha = 8$ goes with $\\sin x$, and $R\\sin\\alpha = 15$ goes with $\\cos x$. So $R = 17$ and $\\alpha = 1.08$.'),
          pick('(b) When is the fraction greatest?', ['When $\\sin(x + \\alpha) = -1$', 'When $\\sin(x + \\alpha) = 1$', 'When $\\sin(x + \\alpha) = 0$', 'When $x = 0$'], 'A fraction is greatest when its bottom is smallest.'),
          pick('(b) What is that greatest value?', ['$\\frac{34}{3}$', '$\\frac{34}{37}$', '$\\frac{34}{20}$', '$\\frac{34}{17}$'], 'The bottom is $20 - 17 = 3$.'),
          pick('(c) What does the equation turn into?', ['$17\\sin(2x + 1.08) = 10$', '$17\\sin 2(x + 1.08) = 10$', '$34\\sin(x + 1.08) = 10$', '$17\\sin(x + 1.08) = 5$'], 'Change $x$ into $2x$ and leave $\\alpha$ alone.'),
          pick('(c) Which range do you need for $2x + 1.08$?', ['$1.08$ up to $2\\pi + 1.08$', '$0$ up to $2\\pi$', '$1.08$ up to $\\pi + 1.08$', '$0$ up to $\\pi$'], 'Double both ends, then add 1.08. $\\sin^{-1}\\frac{10}{17} = 0.63$ is below the range, so use $\\pi - 0.63$ and $2\\pi + 0.63$.'))}],
    ctx: '{q}', parts: STEPS}
},
{id: 'ma-big-optimise', name: 'Plan it: the least possible value', subj: 'maths', topic: 'Tangents and stationary points', spec: '1.7.2', tier: 1, start: 'K', steps: true,
  why: 'The first part gets rid of a letter so that you can differentiate. If you cannot do it, use the printed answer and carry on.',
  K: {cases: [
      {q: q('A sector of a circle has radius $r$ cm, angle $\\theta$ radians and area 100 cm².', '(a) Show that its perimeter, $P$ cm, is $P = 2r + \\dfrac{200}{r}$. <b>[4]</b>', '(b) Find the value of $r$ that makes $P$ least. <b>[3]</b>', '(c) Prove that it is a minimum. <b>[2]</b>', '(d) Find the least perimeter. <b>[1]</b>'),
        ...plan(
          pick('(a) Which letter do you get rid of?', ['$\\theta$, using $\\frac12r^2\\theta = 100$', '$r$, using $\\frac12r^2\\theta = 100$', '$\\theta$, using $r\\theta = 100$', '$\\theta$, using $\\pi r^2 = 100$'], 'The answer only has $r$ in it. The area gives $\\theta = \\frac{200}{r^2}$.'),
          pick('(a) What is the perimeter before you substitute?', ['$2r + r\\theta$', '$r\\theta$', '$r + r\\theta$', '$2r + \\frac12r^2\\theta$'], 'Two straight edges and the arc. Leaving out the straight edges is the usual slip.'),
          pick('(b) What is $\\frac{dP}{dr}$?', ['$2 - \\frac{200}{r^2}$', '$2 + \\frac{200}{r^2}$', '$2 + 200\\ln r$', '$2 - \\frac{200}{r}$'], 'Write it as $200r^{-1}$ first. In 2022 people turned $\\frac1r$ into $\\ln r$, which is integrating. It gives $r = 10$.'),
          pick('(c) How do you prove it is a minimum?', ['Show that $\\frac{d^2P}{dr^2} = \\frac{400}{r^3}$ is positive at $r = 10$', 'Show that $\\frac{d^2P}{dr^2} = \\frac{400}{r^3}$ is equal to 0 at $r = 10$', 'Show that $\\frac{dP}{dr} = 2 - \\frac{200}{r^2}$ is 0 at $r = 10$', 'Show that $P$ is positive when you put in $r = 10$'], 'Put the number in and say that it is more than 0, so it is a minimum.'),
          pick('(d) What do you write?', ['40 cm', '10 cm', '2 radians', '20 cm'], 'Put $r = 10$ back into $P$. Stopping at $r$ answers (b) twice.'))},
      {q: q('A closed cylinder has radius $r$ cm, height $h$ cm and volume $250\\pi$ cm³.', '(a) Show that its surface area, $S$ cm², is $S = 2\\pi r^2 + \\dfrac{500\\pi}{r}$. <b>[4]</b>', '(b) Find the value of $r$ that makes $S$ least. <b>[4]</b>', '(c) Find the exact least surface area. <b>[2]</b>', '(d) The metal is bought as a rectangle. Give a reason why more than this will be needed. <b>[1]</b>'),
        ...plan(
          pick('(a) What is the surface area before you substitute?', ['$2\\pi r^2 + 2\\pi rh$', '$\\pi r^2 + 2\\pi rh$', '$2\\pi r^2 + \\pi r^2h$', '$4\\pi r^2$'], 'Closed means a top and a bottom.'),
          pick('(a) What do you put in for $h$?', ['$\\frac{250}{r^2}$', '$\\frac{250\\pi}{r^2}$', '$\\frac{250}{\\pi r^2}$', '$\\frac{250}{r}$'], '$\\pi r^2h = 250\\pi$, and the $\\pi$ cancels.'),
          pick('(b) $4\\pi r - \\frac{500\\pi}{r^2} = 0$. What next?', ['$r^3 = 125$', '$r^2 = 125$', '$r = 125$', '$r^3 = 500$'], 'Multiply by $r^2$ and divide by $4\\pi$. So $r = 5$.'),
          pick('(c) What do you write?', ['$150\\pi$ cm²', '$471$ cm²', '$50\\pi$ cm²', '$5$ cm'], '$50\\pi + 100\\pi$. Exact means leave the $\\pi$ in.'),
          pick('(d) Which reason scores?', ['Metal is wasted when the circles are cut out', 'The metal has a mass that was not included', 'The volume might not be exactly $250\\pi$ cm³', 'The value of $\\pi$ was rounded in the working'], 'It has to be about this model and this question. Joining the edges with an overlap would score as well.'))}],
    ctx: '{q}', parts: STEPS}
},
{id: 'ma-big-rates', name: 'Plan it: connected rates of change', subj: 'maths', topic: 'Connected rates of change', spec: '1.7.3', tier: 1, start: 'K', steps: true,
  why: 'Many people left this blank in 2023. Write down the rate you are given and the rate you want, and the chain rule tells you what is missing.',
  K: {cases: [
      {q: q('A spherical balloon has radius $r$ cm. Air goes in at 20 cm³ per second.', '(a) Find the rate at which the radius is increasing when $r = 5$. <b>[4]</b>', '(b) Find the rate at which the surface area is increasing at that moment. <b>[3]</b>'),
        ...plan(
          pick('What does “20 cm³ per second” tell you?', ['$\\frac{dV}{dt} = 20$', '$V = 20$', '$\\frac{dV}{dr} = 20$', '$\\frac{dr}{dt} = 20$'], 'The units give it away: volume over time.'),
          pick('(a) You want $\\frac{dr}{dt}$. Which chain is right?', ['$\\frac{dr}{dt} = \\frac{dV}{dt} \\div \\frac{dV}{dr}$', '$\\frac{dr}{dt} = \\frac{dV}{dt} \\times \\frac{dV}{dr}$', '$\\frac{dr}{dt} = \\frac{dV}{dr} \\div \\frac{dV}{dt}$', '$\\frac{dr}{dt} = \\frac{dV}{dt} \\div V$'], '$\\frac{dr}{dt} = \\frac{dr}{dV} \\times \\frac{dV}{dt}$, and $\\frac{dr}{dV}$ is 1 over $\\frac{dV}{dr}$.'),
          pick('(a) What is $\\frac{dV}{dr}$ when $r = 5$?', ['$100\\pi$', '$\\frac{500}{3}\\pi$', '$40\\pi$', '$25\\pi$'], '$V = \\frac43\\pi r^3$, so $\\frac{dV}{dr} = 4\\pi r^2$. That gives $\\frac{dr}{dt} = \\frac{1}{5\\pi}$.'),
          pick('(b) What is (a) for?', ['$\\frac{dS}{dt} = \\frac{dS}{dr} \\times \\frac{dr}{dt}$', '$\\frac{dS}{dt} = \\frac{dS}{dr} \\div \\frac{dr}{dt}$', '$\\frac{dS}{dt} = \\frac{dV}{dt} \\times \\frac{dr}{dt}$', 'Nothing, because (b) starts again'], 'You already have $\\frac{dr}{dt}$, so you only need $\\frac{dS}{dr}$.'),
          pick('(b) $S = 4\\pi r^2$. What is the answer?', ['8 cm² per second', '20 cm² per second', '$40\\pi$ cm² per second', '$\\frac{4}{\\pi}$ cm² per second'], '$8\\pi r \\times \\frac{1}{5\\pi} = 40\\pi \\times \\frac{1}{5\\pi} = 8$.'))},
      {q: q('An upside-down cone is 20 cm high, and its open top has radius 10 cm. Water is poured in at 6 cm³ per second. After $t$ seconds the depth is $h$ cm.', '(a) Show that the volume of water is $V = \\frac{1}{12}\\pi h^3$. <b>[3]</b>', '(b) Find the rate at which the depth is increasing when $h = 4$. <b>[4]</b>', '(c) Explain what happens to this rate as the cone fills up. <b>[1]</b>'),
        ...plan(
          pick('(a) $V = \\frac13\\pi r^2h$. How do you get rid of $r$?', ['Similar triangles give $r = \\frac h2$', 'Similar triangles give $r = 2h$', 'Put in $r = 10$, the radius of the top', 'Pythagoras gives $r^2 = 20^2 - h^2$'], 'The water makes a smaller cone of the same shape, and $\\frac rh = \\frac{10}{20}$.'),
          pick('(b) When do you put in $h = 4$?', ['After you differentiate', 'Before you differentiate', 'Before you find $V$', 'It makes no difference'], 'If you put it in first, $V$ is just a number and differentiates to 0.'),
          pick('(b) What is $\\frac{dV}{dh}$?', ['$\\frac14\\pi h^2$', '$\\frac{1}{12}\\pi h^2$', '$\\frac{1}{48}\\pi h^4$', '$\\frac13\\pi h^2$'], '$3 \\times \\frac{1}{12} = \\frac14$. At $h = 4$ it is $4\\pi$.'),
          pick('(b) What is $\\frac{dh}{dt}$?', ['$\\frac{6}{4\\pi}$', '$24\\pi$', '$\\frac{4\\pi}{6}$', '$\\frac{4}{6\\pi}$'], '$\\frac{dV}{dt} \\div \\frac{dV}{dh}$, which is 0.477 cm per second.'),
          pick('(c) What happens to the rate?', ['It gets smaller, because the cone gets wider', 'It gets bigger, because there is more water', 'It stays the same, because 6 is constant', 'It gets smaller, because less water goes in'], 'The same 6 cm³ is spread over a wider surface.'))}],
    ctx: '{q}', parts: STEPS}
},
{id: 'ma-big-fractions', name: 'Plan it: partial fractions, then hence', subj: 'maths', topic: 'Partial fractions', spec: '1.2.9', tier: 1, start: 'K', steps: true,
  why: 'The partial fractions are only worth 3 or 4 marks. The rest is for using them, so never go back to the original fraction.',
  K: {cases: [
      {q: q('$f(x) = \\dfrac{7 + 2x}{(1 - x)(1 + 2x)}$', '(a) Write $f(x)$ in partial fractions. <b>[3]</b>', '(b) Hence find the exact value of $\\displaystyle\\int_0^{1/2} f(x)\\,dx$. <b>[4]</b>', '(c) Hence expand $f(x)$ up to the term in $x^2$, and state when it is valid. <b>[5]</b>'),
        ...plan(
          pick('(a) $7 + 2x = A(1 + 2x) + B(1 - x)$. Which value of $x$ gives $A$ straight away?', ['$x = 1$', '$x = -\\frac12$', '$x = 0$', '$x = \\frac12$'], 'It makes the $B$ bracket 0. $9 = 3A$, so $A = 3$, and then $B = 4$.'),
          pick('(b) What is $\\displaystyle\\int \\frac{3}{1 - x}\\,dx$?', ['$-3\\ln|1 - x|$', '$3\\ln|1 - x|$', '$\\frac{3}{(1 - x)^2}$', '$-\\frac13\\ln|1 - x|$'], 'Divide by the $-1$ in front of $x$.'),
          pick('(b) What is $\\displaystyle\\int \\frac{4}{1 + 2x}\\,dx$?', ['$2\\ln|1 + 2x|$', '$4\\ln|1 + 2x|$', '$8\\ln|1 + 2x|$', '$\\ln|1 + 2x|$'], 'Divide by the 2. The integral comes to $3\\ln 2 + 2\\ln 2 = 5\\ln 2$.'),
          pick('(c) What do you expand?', ['$3(1 - x)^{-1} + 4(1 + 2x)^{-1}$', '$(7 + 2x)(1 - x)(1 + 2x)$', '$3(1 - x) + 4(1 + 2x)$', '$7(1 - x)^{-1} + 2x(1 + 2x)^{-1}$'], 'That is what “hence” is pointing at. It gives $7 - 5x + 19x^2$.'),
          pick('(c) When is it valid?', ['$|x| < \\frac12$', '$|x| < 1$', '$|x| < 2$', '$\\frac12 < |x| < 1$'], 'It needs $|x| < 1$ and $|2x| < 1$ together, so the smaller one wins.'))},
      {q: q('$g(x) = \\dfrac{2x^2 + 1}{(x + 1)(x - 2)}$, for $x > 2$', '(a) Write $g(x)$ as $A + \\dfrac{B}{x + 1} + \\dfrac{C}{x - 2}$. <b>[4]</b>', '(b) Hence find $g\'(x)$. <b>[2]</b>', '(c) Show that $g$ is decreasing. <b>[2]</b>', '(d) Find the range of $g$. <b>[2]</b>'),
        ...plan(
          pick('(a) Why is there an $A$?', ['The top and the bottom have the same power of $x$', 'There are three terms, so you need three letters', 'One of the brackets on the bottom is repeated', 'The number on the top is not a multiple of $x$'], 'It is top-heavy, so there is a whole part. $A = 2$, from the $x^2$ terms.'),
          pick('(a) $2x^2 + 1 = 2(x + 1)(x - 2) + B(x - 2) + C(x + 1)$. What are $B$ and $C$?', ['$B = -1$ and $C = 3$', '$B = 3$ and $C = -1$', '$B = 1$ and $C = 3$', '$B = -1$ and $C = 9$'], '$x = -1$ gives $3 = -3B$, and $x = 2$ gives $9 = 3C$.'),
          pick('(b) What is $g\'(x)$?', ['$\\frac{1}{(x + 1)^2} - \\frac{3}{(x - 2)^2}$', '$-\\ln|x + 1| + 3\\ln|x - 2|$', '$\\frac{-1}{(x + 1)^2} + \\frac{3}{(x - 2)^2}$', '$2 + \\frac{1}{(x + 1)^2} - \\frac{3}{(x - 2)^2}$'], 'Each one is a power of $-1$, so the sign flips. No quotient rule is needed.'),
          pick('(c) Why is $g\'(x)$ negative for $x > 2$?', ['$x + 1 > x - 2 > 0$, so the second fraction is bigger', '$x + 1$ and $x - 2$ are both positive when $x > 2$', '$g\'(3) = \\frac{1}{16} - 3$, and that is less than 0', 'Both of the fractions are negative when $x > 2$'], 'One value is not a proof. You have to compare them for every $x$.'),
          pick('(d) What is the range?', ['$g(x) > 2$', '$g(x) > 0$', '$g(x) < 2$', '$g(x) \\ge 2$'], 'It comes down from very large values towards the 2 in (a), and never reaches it.'))}],
    ctx: '{q}', parts: STEPS}
},
{id: 'ma-big-area', name: 'Plan it: an area with a line and a curve', subj: 'maths', topic: 'Definite integrals and areas', spec: '1.8.2', tier: 1, start: 'K', steps: true,
  why: 'Sketch it and shade it before you integrate. Most lost marks are for the wrong region and not for the integrating.',
  K: {cases: [
      {q: q('The curve $C$ has equation $y = 6x - x^2$. The line $l$ is the tangent to $C$ at $P(4, 8)$.', '(a) Show that $l$ has equation $y = 16 - 2x$. <b>[3]</b>', '(b) $R$ is the region between $C$, $l$ and the $x$-axis, to the right of $P$. Find the exact area of $R$. <b>[6]</b>'),
        ...plan(
          pick('(a) Where does the gradient come from?', ['$\\frac{dy}{dx} = 6 - 2x$ at $x = 4$', '$\\frac{dy}{dx} = 0$ at $P$', '$\\frac84$, from $O$ to $P$', '$-1 \\div (6 - 2x)$ at $x = 4$'], 'It is $-2$. The last one would be the normal.'),
          pick('(b) Where do $C$ and $l$ cross the $x$-axis, to the right of $P$?', ['$C$ at 6 and $l$ at 8', '$C$ at 8 and $l$ at 6', 'Both at 6', '$C$ at 0 and $l$ at 8'], 'They cross in different places, so one integral will not do it.'),
          pick('(b) What is the plan?', ['Triangle under $l$, minus the area under $C$', 'Triangle under $l$, plus the area under $C$', '$\\int_4^8 (l - C)\\,dx$ in one go', '$\\int_4^6 (l - C)\\,dx$ in one go'], 'After $x = 6$ the curve is below the axis, so line minus curve would count too much. Stopping at 6 misses a piece.'),
          pick('(b) How big is the triangle?', ['16', '32', '8', '64'], 'From 4 to 8 along the bottom, and 8 high.'),
          pick('(b) What are the limits for the area under $C$?', ['4 to 6', '0 to 6', '4 to 8', '6 to 8'], 'It gives $\\frac{28}{3}$, so $R = 16 - \\frac{28}{3} = \\frac{20}{3}$.'))},
      {q: q('The curve $C$ has equation $y = x^2 - 2x - 3$ and the line $l$ has equation $y = x + 1$.', '(a) Find the area of the region between $C$ and $l$. <b>[6]</b>', '(b) Find the total area between $C$ and the $x$-axis from $x = 0$ to $x = 5$. <b>[5]</b>'),
        ...plan(
          pick('(a) What gives you the limits?', ['$x^2 - 2x - 3 = x + 1$', '$x^2 - 2x - 3 = 0$', '$x + 1 = 0$', '$2x - 2 = 1$'], 'They meet at $x = -1$ and $x = 4$.'),
          pick('(a) What do you integrate?', ['$(x + 1) - (x^2 - 2x - 3)$', '$(x^2 - 2x - 3) - (x + 1)$', '$(x + 1) + (x^2 - 2x - 3)$', '$(x + 1)(x^2 - 2x - 3)$'], 'Top minus bottom. It does not matter that some of it is below the axis. The area is $\\frac{125}{6}$.'),
          pick('(b) What do you need before you integrate?', ['Where $C$ crosses the $x$-axis', 'Where $C$ meets $l$', 'The turning point of $C$', 'The gradient of $C$ at $x = 5$'], 'It crosses at $x = 3$, which is between 0 and 5.'),
          pick('(b) How do you split it?', ['0 to 3, and 3 to 5', '0 to 1, and 1 to 5', '0 to 4, and 4 to 5', 'You do not need to split it'], 'It is below the axis up to 3 and above it afterwards.'),
          pick('(b) The two integrals are $-9$ and $\\frac{32}{3}$. What is the total area?', ['$\\frac{59}{3}$', '$\\frac53$', '$-\\frac{59}{3}$', '$96$'], 'Add the sizes: $9 + \\frac{32}{3}$. One integral from 0 to 5 would give $\\frac53$.'))}],
    ctx: '{q}', parts: STEPS}
},
{id: 'ma-big-circles', name: 'Plan it: circles you should draw first', subj: 'maths', topic: 'Circles', spec: '1.3.1', tier: 1, start: 'K', steps: true,
  why: 'The two circles question in 2024 was often left blank or scored 0. The way that worked was a sketch and the distance between the centres, not algebra.',
  K: {cases: [
      {q: q('$C_1$ has equation $x^2 + y^2 - 2x - 4y - 20 = 0$. $C_2$ has centre $(13, 7)$ and radius $R$.', '(a) Find the centre and radius of $C_1$. <b>[3]</b>', '(b) Find the two values of $R$ for which the circles touch. <b>[4]</b>', '(c) Find the range of $R$ for which they meet at two points. <b>[2]</b>'),
        ...plan(
          pick('(a) What are the centre and radius of $C_1$?', ['$(1, 2)$ and 5', '$(-1, -2)$ and 5', '$(1, 2)$ and $\\sqrt{20}$', '$(2, 4)$ and 25'], '$(x - 1)^2 + (y - 2)^2 = 20 + 1 + 4 = 25$.'),
          pick('(b) What do you work out first?', ['The distance between the centres', 'Where the two circles cross', 'The equation of a common tangent', 'The distance from $O$ to each centre'], '$\\sqrt{12^2 + 5^2} = 13$. No simultaneous equations are needed.'),
          pick('(b) $C_2$ touches $C_1$ from the outside. What is $R$?', ['8', '13', '18', '5'], 'The two radii add up to the distance: $5 + R = 13$.'),
          pick('(b) What is the other value of $R$?', ['18', '13', '21', '26'], '$C_2$ is big enough to have $C_1$ inside it, touching: $R - 5 = 13$.'),
          pick('(c) When do they meet twice?', ['$8 < R < 18$', '$R > 8$', '$R < 8$ or $R > 18$', '$8 \\le R \\le 18$'], 'Below 8 they do not reach. Above 18, $C_1$ is right inside $C_2$. At 8 and 18 they only touch once.'))},
      {q: q('A circle has equation $x^2 + y^2 - 12x - 16y + 75 = 0$ and centre $C$. The two tangents from $O$ touch it at $A$ and $B$.', '(a) Find $C$ and the radius. <b>[3]</b>', '(b) Find the exact length of $OA$. <b>[2]</b>', '(c) Find the exact area between the two tangents and the shorter arc $AB$. <b>[5]</b>'),
        ...plan(
          pick('(b) Where is the right angle?', ['At $A$', 'At $C$', 'At $O$', 'There is none'], 'A tangent meets the radius at 90°. $C$ is $(6, 8)$ and the radius is 5.'),
          pick('(b) $OC = 10$ and $CA = 5$. What is $OA$?', ['$\\sqrt{75}$', '$\\sqrt{125}$', '$5$', '$15$'], '$OC$ is the hypotenuse, so subtract: $100 - 25$.'),
          pick('(c) What is the plan?', ['Kite $OACB$, minus sector $ACB$', 'Triangle $OAB$, minus sector $ACB$', 'Kite $OACB$, minus triangle $ACB$', 'Circle, minus kite $OACB$'], 'The region is what is left of the kite when the slice of circle is taken out.'),
          pick('(c) What is angle $ACB$?', ['$\\frac{2\\pi}{3}$', '$\\frac\\pi3$', '$\\frac\\pi6$', '$\\frac{4\\pi}{3}$'], '$\\cos ACO = \\frac{5}{10}$, so angle $ACO = \\frac\\pi3$. $ACB$ is twice that.'),
          pick('(c) What is the area?', ['$25\\sqrt3 - \\frac{25\\pi}{3}$', '$25\\sqrt3 - \\frac{25\\pi}{6}$', '$\\frac{25\\sqrt3}{2} - \\frac{25\\pi}{3}$', '$25\\sqrt3 - 25\\pi$'], 'The kite is two triangles of $\\frac12 \\times 5 \\times 5\\sqrt3$. The sector is $\\frac12 \\times 25 \\times \\frac{2\\pi}{3}$.'))}],
    ctx: '{q}', parts: STEPS}
},
{id: 'ma-big-trapezium', name: 'Plan it: using a trapezium rule answer again', subj: 'maths', topic: 'The trapezium rule', spec: '1.9.3', tier: 1, start: 'K', steps: true,
  why: '“Use your answer to (a)” means no new table. The 2025 report has people doing the whole rule again for 1 or 2 marks.',
  K: {cases: [
      {q: q('(a) Use the trapezium rule with 6 strips to estimate $\\displaystyle\\int_1^4 \\log_2 x\\,dx$. <b>[4]</b>', '(b) Use your answer to (a) to estimate', '(i) $\\displaystyle\\int_1^4 \\log_2 x^3\\,dx$ <b>[1]</b>', '(ii) $\\displaystyle\\int_1^4 \\log_2 8x\\,dx$ <b>[2]</b>', '(c) Is your answer to (a) too big or too small? Give a reason. <b>[1]</b>'),
        ...plan(
          pick('(a) How many $y$ values are there, and what is $h$?', ['7 values and $h = 0.5$', '6 values and $h = 0.5$', '7 values and $h = \\frac37$', '6 values and $h = 0.6$'], '6 strips have 7 edges, and $h$ is the width divided by the number of strips.'),
          pick('Call the answer to (a) $T$. What is (b)(i)?', ['$3T$', '$T^3$', '$T + 3$', '$T + \\log_2 3$'], '$\\log_2 x^3 = 3\\log_2 x$.'),
          pick('(b)(ii) What is $\\log_2 8x$?', ['$3 + \\log_2 x$', '$8\\log_2 x$', '$3\\log_2 x$', '$\\log_2 8 \\times \\log_2 x$'], 'A product inside splits into a sum, and $\\log_2 8 = 3$.'),
          pick('(b)(ii) So what is the integral?', ['$9 + T$', '$3 + T$', '$3T$', '$12 + T$'], '$\\int_1^4 3\\,dx$ is a rectangle 3 wide and 3 high. Adding only 3 is the usual slip.'),
          pick('(c) What do you write?', ['Too small, because the curve bends below its tangents', 'Too big, because the curve is increasing all the way', 'Too small, because only 6 strips have been used', 'Too big, because the curve bends below its tangents'], 'The curve is concave, so the tops of the trapezia are under it.'))},
      {q: q('(a) Use the trapezium rule with 4 strips to estimate $\\displaystyle\\int_0^1 e^{x^2}\\,dx$. <b>[4]</b>', '(b) Use your answer to (a) to estimate', '(i) $\\displaystyle\\int_0^1 (5 + e^{x^2})\\,dx$ <b>[1]</b>', '(ii) $\\displaystyle\\int_0^1 e^{x^2 + 2}\\,dx$ <b>[1]</b>', '(iii) $\\displaystyle\\int_{-1}^1 e^{x^2}\\,dx$ <b>[1]</b>', '(c) Say how to get a better estimate in (a). <b>[1]</b>'),
        ...plan(
          pick('(a) Which $x$ values do you use?', ['0, 0.25, 0.5, 0.75, 1', '0.25, 0.5, 0.75, 1', '0, 0.2, 0.4, 0.6, 0.8, 1', '0, 0.25, 0.5, 0.75'], '4 strips have 5 edges, and both ends count.'),
          pick('Call the answer to (a) $T$. What is (b)(i)?', ['$5 + T$', '$5T$', '$5e + T$', '$25 + T$'], 'The 5 adds a rectangle 1 wide and 5 high.'),
          pick('(b)(ii) What is the integral?', ['$e^2T$', '$T + 2$', '$T + e^2$', '$2T$'], '$e^{x^2 + 2} = e^2 \\times e^{x^2}$, and $e^2$ is just a number.'),
          pick('(b)(iii) What is the integral?', ['$2T$', '$0$', '$T$', '$T^2$'], '$(-x)^2 = x^2$, so the curve is the same on both sides of the $y$-axis. It would only be 0 for an odd function.'),
          pick('(c) What do you write?', ['Use more strips', 'Use more decimal places', 'Use wider strips', 'Use radians'], 'Narrower strips fit the curve better. The rounding is not what makes it wrong.'))}],
    ctx: '{q}', parts: STEPS}
},
{id: 'ma-big-loggraph', name: 'Plan it: a model from a log graph', subj: 'maths', topic: 'Log graphs', spec: '1.6.5', tier: 1, start: 'K', steps: true,
  why: 'Take logs of the model first and line it up with $y = mx + c$. In 2023 and 2024 people used base $e$ for base 10, or never wrote the finished model.',
  K: {cases: [
      {q: q('The number of users, $P$, of a website after $t$ years is modelled by $P = ab^t$. The graph of $\\log_{10}P$ against $t$ is a straight line with gradient 0.05 through $(0, 3.2)$.', '(a) Write an equation for the line. <b>[2]</b>', '(b) Find $a$ and $b$, and write the model. <b>[4]</b>', '(c) Interpret the value of $b$. <b>[1]</b>', '(d) Comment on using the model for $t = 60$. <b>[1]</b>'),
        ...plan(
          pick('Take logs of $P = ab^t$. What do you get?', ['$\\log_{10}P = \\log_{10}a + t\\log_{10}b$', '$\\log_{10}P = \\log_{10}a \\times t\\log_{10}b$', '$\\log_{10}P = t\\log_{10}ab$', '$\\log_{10}P = a + bt$'], 'Only $b$ has the power, so split the product first.'),
          pick('(b) How do you find $a$?', ['$10^{3.2}$', '$e^{3.2}$', '$\\log_{10}3.2$', '$3.2$'], '$\\log_{10}a = 3.2$, so $a = 1580$ to 3 significant figures.'),
          pick('(b) How do you find $b$?', ['$10^{0.05}$', '$0.05$', '$\\frac{0.05}{3.2}$', '$10^{0.05} \\times 1580$'], 'The gradient is $\\log_{10}b$, so $b = 1.12$.'),
          pick('(c) $b = 1.12$. What does it mean?', ['The number of users goes up by about 12% a year', 'The number of users goes up by about 1.12 a year', 'The number of users goes up by about 112% a year', 'There were about 1.12 users when it started'], 'Each year the number is multiplied by 1.12.'),
          pick('(d) Which comment scores?', ['It predicts over a million, and growth may not last that long', 'It is not reliable, because the model is only a prediction', 'It is reliable, because the graph is a straight line', 'It is not reliable, because $a$ and $b$ were rounded'], 'Say something about this model and what it predicts. $1580 \\times 10^{3}$ is about 1.6 million users.'))},
      {q: q('The time, $T$ seconds, for a job with $n$ items is modelled by $T = an^k$. The graph of $\\log_{10}T$ against $\\log_{10}n$ is a straight line through $(0, 0.6)$ and $(2, 3.6)$.', '(a) Find $a$ and $k$. <b>[4]</b>', '(b) Write the model, and estimate $T$ when $n = 25$. <b>[3]</b>', '(c) Interpret the value of $a$. <b>[1]</b>'),
        ...plan(
          pick('Take logs of $T = an^k$. What do you get?', ['$\\log_{10}T = \\log_{10}a + k\\log_{10}n$', '$\\log_{10}T = k\\log_{10}an$', '$\\log_{10}T = \\log_{10}a + n\\log_{10}k$', '$\\log_{10}T = a + k\\log_{10}n$'], 'The axes are $\\log_{10}T$ and $\\log_{10}n$, so this is a straight line.'),
          pick('(a) What is $k$?', ['$1.5$', '$10^{1.5}$', '$\\frac{3.6}{2}$', '$\\frac23$'], '$k$ is the gradient itself: $\\frac{3.6 - 0.6}{2}$. In $P = ab^t$ you would need $10$ to the power of it.'),
          pick('(a) What is $a$?', ['$10^{0.6}$', '$0.6$', '$10^{3.6}$', '$\\log_{10}0.6$'], 'The intercept is $\\log_{10}a$, so $a = 3.98$.'),
          pick('(b) What do you work out?', ['$3.98 \\times 25^{1.5}$', '$(3.98 \\times 25)^{1.5}$', '$3.98 \\times 1.5^{25}$', '$0.6 + 1.5 \\times 25$'], 'It comes to about 500 seconds. Write the model first, as $T = 3.98n^{1.5}$.'),
          pick('(c) What does $a$ tell you?', ['The time for a job with 1 item', 'The time for a job with 0 items', 'The extra time for each item', 'The most time a job can take'], '$1^k = 1$, so $T = a$ when $n = 1$. That is also where $\\log_{10}n = 0$.'))}],
    ctx: '{q}', parts: STEPS}
},
{id: 'ma-big-series', name: 'Plan it: a long series question', subj: 'maths', topic: 'Arithmetic series', spec: '1.4.3', tier: 1, start: 'K', steps: true,
  why: 'Decide what kind of sequence it is before you write a formula. The last mark is for choosing between two answers with a reason.',
  K: {cases: [
      {q: q('A loan is paid back monthly. The first payment is £600, and each payment is £20 less than the one before. The payments add up to £6900 after $n$ months.', '(a) Show that $n^2 - 61n + 690 = 0$. <b>[3]</b>', '(b) Solve this equation. <b>[1]</b>', '(c) State, with a reason, which answer is right. <b>[1]</b>', '(d) Find the last payment. <b>[2]</b>'),
        ...plan(
          pick('What kind of series is it?', ['Arithmetic, with $d = -20$', 'Arithmetic, with $d = 20$', 'Geometric, with $r = \\frac{580}{600}$', 'Geometric, with $r = -20$'], 'The same amount comes off each time.'),
          pick('(a) Which equation do you start with?', ['$\\frac n2\\big(1200 - 20(n - 1)\\big) = 6900$', '$600 - 20(n - 1) = 6900$', '$\\frac n2\\big(600 - 20(n - 1)\\big) = 6900$', '$\\frac n2(1200 - 20n) = 6900$'], '“Add up to” means the sum, not the $n$th term.'),
          pick('(b) $n = 15$ or $n = 46$. What is wrong with 46?', ['The 46th payment would be negative', 'It is too long for somebody to pay a loan', 'It is an even number of months', '15 comes first, so you always choose it'], '$600 - 20 \\times 45 = -300$. Give the number, because a vague reason does not score.'),
          pick('(d) Which formula gives the last payment?', ['$600 - 20 \\times 14$', '$600 - 20 \\times 15$', '$600 - 20 \\times 16$', '$6900 \\div 15$'], 'It is the 15th term, so 20 has come off 14 times.'),
          pick('(d) What do you write?', ['£320', '320', '£300', '£460'], 'Money, so it needs the £.'))},
      {q: q('A sequence has $u_1 = 3$ and $u_{n+1} = \\dfrac{1}{1 - u_n}$.', '(a) Show that the sequence is periodic, and state its order. <b>[3]</b>', '(b) Find $u_{50}$. <b>[1]</b>', '(c) Find $\\displaystyle\\sum_{n=1}^{100} u_n$. <b>[3]</b>'),
        ...plan(
          pick('(a) The terms start $3, -\\frac12, \\frac23$. What do you need to show?', ['$u_4 = 3$, so it repeats every 3 terms', '$u_3 = \\frac23$, so it repeats every 3 terms', '$u_4 = 3$, so it repeats every 4 terms', 'The first 100 terms, to see a pattern'], 'You have to work out $u_4$. The order is how many terms there are before it repeats.'),
          pick('(b) $50 = 3 \\times 16 + 2$. What is $u_{50}$?', ['$-\\frac12$', '$\\frac23$', '$3$', '$16$'], 'The remainder is 2, so it is the same as $u_2$.'),
          pick('(c) Which method works?', ['Add up one cycle and multiply', 'Use $\\frac n2(2a + (n - 1)d)$', 'Use $\\frac{a(1 - r^n)}{1 - r}$', 'Use $\\frac{a}{1 - r}$'], 'It is not arithmetic or geometric. In 2023 people used the arithmetic formula here. One cycle adds up to $\\frac{19}{6}$.'),
          pick('(c) How does 100 split into cycles?', ['33 cycles and 1 more term', '33 cycles and 3 more terms', '34 cycles', '25 cycles'], '$100 = 3 \\times 33 + 1$.'),
          pick('(c) So what is the sum?', ['$33 \\times \\frac{19}{6} + 3$', '$33 \\times \\frac{19}{6} + \\frac23$', '$33 \\times \\frac{19}{6} + 1$', '$\\frac{100}{3} \\times \\frac{19}{6}$'], 'The one left over is the start of a cycle, so it is 3. The total is 107.5.'))}],
    ctx: '{q}', parts: STEPS}
}
);
}

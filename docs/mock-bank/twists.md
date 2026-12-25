# Maths mock bank: twists (25 Dec 2026)

Leith asked for questions Edexcel may ask, or familiar ones with a twist. These are 31 kinds (155 questions) that the bank
did not have, on 21 February mock topics, built by `tools/bankgen/t_twist.py` into `packs-maths-mock.js`.

They are NOT twins of a real question. Each joins two familiar methods, hides a constant, or ends with a deduction, using
only 9MA0 content and Edexcel wording and marks. `source` names the spec points. Every answer is computed with SymPy and
checked a second way (numerically or by substitution).

| Topic | Shapes | Rank |
|---|---|---|
| 1.8.4 | Substitution u = e^x + c with e^(2x) on top; sin 2x over a + cos x (double angle first) | A |
| 1.8.7 | Substitution, then parts, for x^3 e^(x^2); area under y = ax sec^2 bx; find the limit k from the value of the integral | A, A* |
| 1.2.6 | Area of the triangle a line cuts off a modulus graph; line that touches y = k/x | B |
| 1.7.3 | Product, quotient and chain rules with only f(p) and f'(p) known; bx^m - a ln x with its minimum on the x-axis | A |
| 1.8.2 | Properties of integrals from one given value; line that cuts a parabola's area in a given ratio | B, A* |
| 1.2.10 | Tunnel arch: will the lorry fit, and what fits on one side | B |
| 1.7.2 | Rectangle under a parabola; cubic with no stationary points (discriminant) | A |
| 1.7.4 | Prove an implicit curve has no stationary points; two tangents to a parametric curve from one point | A |
| 1.5.6 | Trig quadratic, then count solutions for a multiple angle; tan 2x tan x = k | B, A |
| 1.2.7 | Self-inverse function: find k, then ff(x) and fff(p) with no work | A |
| 1.4.4 | Three terms of an arithmetic sequence that make a geometric series | A |
| 1.3.1 | Circle that stays in one quadrant (two conditions on k); shortest distance from a line to a circle | A |
| 1.6.1 | Second dose of a drug, exact time as a ln(b + b/e) | A |
| 1.6.3 | Simultaneous log and index equations, one root rejected | A |
| 1.4.3 | Sum of the integers that are not multiples of d | B |
| 1.5.0 | Circle that fits inside a sector | A |
| 1.4.6 | Find a and n from the first three terms | A |
| 1.10.4 | Shortest distance from O to a line, by completing the square in λ | A* |
| 1.5.5 | Greatest value of a fraction with R cos(θ - α) underneath | A |
| 1.2.5 | Cubic that touches the x-axis: repeated factor | A |
| 1.3.2 | Range of k for a line to meet a parametric curve twice, including the end point | A* |

Status: LIVE, 155 questions.

## Statistics and Mechanics (25 Dec 2026)

75 longer questions in 15 kinds, built by `t_twist_stats.py` and `t_twist_mech.py` into `packs-maths-stats.js` and
`packs-maths-mech.js`. No real 9MA0 Paper 3 is held, so these follow the specification and Paper 1 and 2 wording habits, and
`source` says "9MA0 Paper 3 style". They have not been compared with a real Paper 3.

| Topic | Shapes |
|---|---|
| 2.4.1 | Normal, then binomial, then a test on the sample mean; quartiles and the chance of an outlier |
| 2.3.0 | Independent events with an unknown overlap (quadratic) |
| 2.5.1 | Binomial test, critical region, then the smallest sample that could reject H0 |
| 2.4.2 | Binomial inside a binomial, then a normal approximation |
| 2.2.2, 2.2.1 | Adding two values without changing the mean; coded exponential regression with a correlation test |
| 3.7.4 | Projectile that just clears a point, U unknown |
| 3.8.3, 3.8.5 | Table and pulley after the string goes slack; up and back down a rough plane |
| 3.9.0 | How far a person can climb a ladder; mass and centre of mass from two tilting facts |
| 3.7.1, 3.7.2, 3.7.3 | Train journey with unknown T; two balls meeting; vector velocity, force and distance |

Status: LIVE, 75 questions.

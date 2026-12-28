# Maths mock bank: spec coverage map (22 Dec 2026)

Leith's rule (22 Dec 2026): "twins" does not mean a copy of every question Edexcel has ever set. The bank must cover the
WHOLE 9MA0 spec in true 1:1 Edexcel style. Past questions show the style; the spec says what can be asked. A spec point
that has never been examined still gets questions, written in the shape of the nearest real question.

This map takes every bullet of the 9MA0 spec (issue 4, `docs/maths-spec.md`) for each Pure Paper 1 topic, in mock
importance order (`mocks.js`), and lists what the mock bank (`packs-maths-mock.js`) has on it. Counts are mock questions
(B 1550 to 1699, A 1700 to 1899, A* 1900+). "Spec fill" families are in `tools/bankgen/t_mockspec.py` (17 Dec) and
`t_mockspec2.py` (22 Dec, `docs/mock-bank/spec-fill.md`). 1.1.0, 1.7.5, 1.8.0 and 1.8.6 were not on the first list for Leith's February mock (1.1.0 and 1.8.0 are now, 25 Dec 2026; see `mocks.js`); they were rebuilt on 23 Dec 2026 (table at the end).

## Live topics (rebuilt from real questions)

| Topic | Qs (B/A/A*) | Spec bullet | Covered by | Gap found, what was added |
|---|---|---|---|---|
| 1.8.4 Substitution | 93 (47/11/35) | 8.5 substitution, given or found | 9 real shapes + 3 B families | none |
| | | 8.5 recognise f'(x)/f(x) = ln\|f(x)\| | only inside bigger questions | 10 spec fill: polynomial, exponential and trig f'/f, exact p ln q |
| | | 8.5 inverse of the chain rule (by inspection) | never asked alone | 8 spec fill: x(ax^2 + b)^n, integer and fractional n |
| 1.8.7 Parts | 39 (20/10/9) | 8.5 parts, more than once; ∫ ln x dx | 4 real shapes + 2 B families (incl. twice, (ln x)^2) | none |
| 1.2.6 Graphs | 76 (40/30/6) | 2.7 cubic and quartic sketches | 3 real shapes | none |
| | | 2.7 modulus of a linear function, using its graph | 6 real shapes | none |
| | | 2.7 y = a/x and a/x^2 with asymptotes | y = a/(x + b) + c (17 Dec) | 8 spec fill: y = a/x^2 (+ c), meets a line, number of roots from the sketch |
| | | 2.7 intersections to solve equations | modulus and quartic shapes | covered by the a/x^2 fill |
| | | 2.7 proportional relationships | inverse proportion models (1.2.10) | none needed |
| 1.7.3 Chain, product, quotient | 80 (18/56/6) | 7.4 product, quotient, chain | 12 real shapes | none |
| | | 7.4 derivatives of sec, cosec, cot | used inside quotient shapes only | 8 spec fill: prove the derivative, then a tangent with exact m and c |
| | | 7.4 x = f(y), dy/dx = 1/(dx/dy) | 2019 P1 Q14 twins (in 1.7.4) | none |
| | | 7.4 connected rates of change | 5 spec (17 Dec) | 8 spec fill: inverted cones and triangular troughs |
| 1.8.2 Areas | 71 (25/36/10) | 8.3 definite integrals, under a curve | 4 real shapes + B family | none |
| | | 8.3 curve and a line | 3 real shapes + B family | none |
| | | 8.3 between two curves | 5 spec (17 Dec) | 6 spec fill: cubic and quadratic crossing three times, areas on both sides |
| | | 8.3 parametric curves | 2022 P1 Q16 twins | none |
| 1.2.10 Modelling | 59 (44/15/0) | 2.11 trig, exponential, reciprocal models, limitations | 9 real shapes + 5 spec; trig and exponential models live in 1.5.8 and 1.6.1 | none |
| 1.7.2 Applications | 64 (35/29/0) | 7.3 stationary points, nature, inflection, increasing and decreasing, max/min in context | 8 real shapes | none |
| | | 7.3 tangents and normals at a point | only inside 1.8.2 area questions | 16 spec fill: normal and the triangle it makes with the axes; cubic tangent meeting the curve again |
| 1.7.4 Implicit, parametric | 84 (26/42/16) | 7.5 first derivatives, tangents and normals | all 11 real shapes + 2 B families | none (second derivatives are off-spec) |
| 1.5.6 Trig equations | 95 (32/57/6) | 5.7 intervals, quadratics in sin/cos/tan, multiple angles, degrees and radians | all 14 real shapes + 2 B families | none |
| 1.2.5 Polynomials | 55 (45/10/0) | 2.6 expand, factorise, factor theorem | 9 real shapes | none |
| | | 2.6 algebraic division (linear divisor) | only inside other topics | 4 spec fill: Ax^2 + Bx + C + D/(x - k), then integrate |
| | | 2.6 simplify rational expressions | never asked alone | 6 spec fill: factorise and cancel (sums and differences of cubes) |
| 1.3.1 Circles | 63 (22/37/4) | 3.2 centre and radius, tangent, chord, lines meeting circles | 10 real shapes | none |
| | | 3.2 angle in a semicircle, circumcircle of a triangle | never asked | 8 spec fill: show a right angle, circle on the diameter, tangent |
| | | 3.2 perpendicular from the centre bisects a chord | never asked alone | 5 spec fill: perpendicular bisector meets a given line at the centre |
| 1.4.4 Geometric series | 60 (21/34/5) | 4.5 nth term, S_n, S∞ with \|r\| < 1, contexts | 8 real shapes + B family | none |
| | | 4.5 proof of the sum formula; logs to find n | proof never asked on the papers held | 8 spec fill: prove S_n, then the least n with logs |
| 1.5.0 Sine rule, radians | 43 (17/26/0) | 5.1 arcs, sectors, sine and cosine rules, (1/2)ab sin C | 7 real shapes, all with figures | none |
| | | 5.1 ambiguous case of the sine rule | never asked | 8 spec fill: both angles, the obtuse triangle's area, the two lengths |
| 1.2.7 Functions | 45 (29/16/0) | 2.8 composite, inverse, domain and range, reflection in y = x | 9 real shapes | none |
| 1.6.1 Exponential models | 55 (28/27/0) | 6.2 gradient of e^(kx), rate proportional to y | 11 real shapes | none |
| 1.4.6 Binomial, rational n | 35 (20/15/0) | 4.1 rational n, validity, approximation, with partial fractions | 7 real shapes | none |
| 1.5.8 Trig in context | 40 (20/20/0) | 5.9 waves, wheels, tides, sunlight | 6 real shapes + B family (Ferris wheel lives in 1.2.6) | none |
| 1.10.4 Vector problems | 61 (39/17/5) | 10.5 vectors in geometry: parallel, collinear, ratios, shapes, angles | 9 real shapes (22 Dec) | none |
| | | 10.5 fourth corner of a parallelogram (the spec's own example) | never asked | 8 spec fill: D, diagonal, angle ABC |
| | | 10.5 vectors for forces | Paper 3 only | 8 spec fill: resultant parallel to a vector, magnitude, angle |
| 1.7.0 First principles, f'' | 45 (30/15/0) | 7.1 first principles for small powers, sin x and cos x | 5 real shapes (22 Dec) | none |
| | | 7.1 second derivative, max/min test, concave and convex, inflection | real shapes in 1.7.2 and 1.7.4 | none |
| | | 7.1 gradient of the tangent as a limit | only as first principles | 6 spec fill: chord PQ to the tangent |
| | | 7.1 sketch y = f'(x) from y = f(x) | never asked | 8 spec fill: figure of a cubic, sketch f', inflection, concave range |
| | | 7.1 f''(x) = 0 at a stationary point (max, min or inflection) | never asked | 9 spec fill: x^4, x^5, (x - a)^4 types |
| 1.3.2 Parametric equations | 47 (28/14/5) | 3.3 parametric to Cartesian, gradient at a point | 3 real shapes (22 Dec); the other real 1.3.2 shapes live in 1.3.1, 1.8.2 and 1.7.4 | none |
| | | 3.3 the domain of the parameter (the spec's circle example) | 2018 P1 Q14(b) only | 8 spec fill: reciprocal branch, half circles |
| | | 3.3 trig parameters other than sin and cos | never asked on its own | 6 spec fill: x = p tan t, y = q sec^2 t |
| | | 3.3 rational parameters, asymptotes | never asked | 6 spec fill: x = (pt + r)/(t - 1), t > 1 |
| | | 3.3 a parametric curve meeting a line | inside 1.7.4 normal questions | 8 spec fill: x = at^2, y = 2at meets a line, length AB |
| 1.5.5 Addition, double angle, R form | 50 (33/17/0) | 5.5 sin, cos, tan of A ± B; double angles | 1 new real shape (2023 P2 Q8); the other 13 real 1.5.5 shapes live in 1.5.6, 1.5.8, 1.7.0, 1.7.3, 1.8.2, 1.8.4 | none |
| | | 5.5 exact compound angles from given ratios | never asked on its own | 8 spec fill: sin A, cos B with quadrants |
| | | 5.5 compound-angle equation to tan θ | inside 1.5.6 shapes | 6 spec fill: sin(θ + a°) = k cos(θ - b°) |
| | | 5.5 exact double and half angles | never asked on its own | 8 spec fill: sin 2x, tan 2x, cos(x/2) |
| | | 5.6 R form, max and min of a reciprocal | inside 1.5.8 models | 11 spec fill: R sin / R cos, solve, max of k/(c + R form) |
| | | 5.5 identity proofs with compound and double angles | 1.5.6 / 1.5.7 shapes | 8 spec fill: sin 3x, cos 3x and others, hence solve |
| 1.5.1 Small angles | 50 (42/8/0) | 5.1 sin θ ≈ θ, cos θ ≈ 1 - θ²/2, tan θ ≈ θ | 6 real shapes (22 Dec); 2019 P1 Q14 lives in 1.7.4 | none |
| | | 5.1 radians only; size of the error | never asked | 10 spec fill: estimate at an angle in degrees, percentage error |
| 1.2.8 Transformations | 52 (52/0/0) | 2.8 y = af(x), f(x) + a, f(x + a), f(ax) on a point | 3 real shapes (22 Dec); 2019 P1 Q5, 2025 P1 Q1 in 1.2.7, 2021 Nov P2 Q11, 2025 P1 Q7 in 1.2.6 | none |
| | | 2.8 sketching associated graphs | only inside 1.2.6 sketches | 8 spec fill: cubic with turning points, sketch f(x - a), kf(x) |
| | | 2.8 combinations of transformations | point questions only | 16 spec fill: one map two ways, a sin bx + d, quadratics |
| 1.9.1 Iteration | 49 (42/7/0) | 9.1 x_(n + 1) = g(x_n), cobweb and staircase diagrams | 1 new real shape (2018 P1 Q4); 6 more live in 1.7.3 and 1.7.4 | none |
| | | 9.1 rearranging f(x) = 0 to x = g(x), iterating to a root | inside calculus questions only | 24 spec fill: polynomial and exp/ln rearrangements |
| | | 9.1 when iteration fails | 2018 P1 Q4 (from a figure) | 7 spec fill: diverging rearrangement, explained by g'(α) |
| | | 9.1 limit of an iteration | never asked on its own | 9 spec fill: exact limit from L = g(L) |
| 1.2.9 Partial fractions | 51 (32/19/0) | 2.10 partial fractions, linear and repeated factors, improper | 2 new real shapes (22 Dec); 4 more live in 1.2.7, 1.4.6, 1.7.2, 1.8.2; 2 DE ones left for 1.8.6 | none |
| | | 2.10 three linear factors | never asked | 10 spec fill: factor theorem then three fractions |
| | | 2.10 repeated linear factor on its own | only inside 2021 Nov P1 Q9 | 10 spec fill: A, B, C with (x + b)^2 |
| | | 2.10 two linear factors on their own | only inside other questions | 12 spec fill |
| 1.10.3 Position vectors | 52 (52/0/0) | 10.3 position vectors, distance between points | 1 new real shape (2018 P2 Q2); 2 more live in 1.10.4 | none |
| | | 10.3 point dividing a line, distances as surds | inside 1.10.4 shapes | 10 spec fill: vec(AB), \|vec(AB)\|, ratio point |
| | | 10.1 unit vectors, direction angles | never asked | 10 spec fill: unit vector, angle with i, j or k |
| | | 10.3 equal distances, parallel vectors with unknowns | never asked on their own | 20 spec fill |
| 1.6.3 Laws of logs | 57 (50/7/0) | 6.3 laws of logs, solving log equations | 6 new real shapes (22 Dec); 2 more live in 1.8.2 and 1.4.4 | none |
| | | 6.3 change of base | never asked on its own | 8 spec fill: log_b x + log_(b^m) x = n |
| 1.6.5 Log graphs | 36 (36/0/0) | 6.6 log graphs for y = ax^n and y = kb^x, estimating parameters | 1 new real shape (2026 P2 Q9); 4 more live in 1.6.1 | none |
| 1.4.1 Sequences | 61 (51/10/0) | 4.4 sequences by nth term and recurrence, increasing, decreasing, periodic | all 6 real shapes twinned (53) | 4.4 increasing/decreasing with a limit (8) |
| 1.6.6 Growth and decay | 60 (34/26/0) | 6.7 exponential growth and decay in modelling, limitations and refinements | 2 new real shapes (20); 3 more live in 1.6.1 and 1.7.3 | cooling, half-life, continuous interest, drug doses, improved model (40) |
| 1.9.2 Newton-Raphson | 49 (40/9/0) | 9.3 Newton-Raphson, its geometry and failure where the gradient is small | all 3 real shapes twinned (30) | failure near a stationary point, N-R then sign-change accuracy check (19) |
| 1.8.1 Standard integrals | 58 (48/10/0) | 8.1 fundamental theorem, 8.2 x^n, e^(kx), 1/x, sin kx, cos kx, trig identities | 2 new real shapes (20); 3 more live in 1.8.2, 1.5.1, 1.7.2 | curve from f'(x), standard functions, identities, exact definite (38) |
| 1.2.2 Quadratics | 48 (30/18/0) | 2.3 discriminant, completing the square, quadratics in a function of the unknown | 3 new real shapes (28); 17 more live in other topics | discriminant with k, hidden quadratics (20) |
| 1.8.5 Partial fractions in integration | 49 (20/29/0) | 8.6 partial fractions linear in the denominator, other rational integrals | all 5 real shapes live in 1.8.2, 1.8.4, 1.2.9, 1.8.6 | distinct, repeated, improper, area, other rational (49) |
| 1.9.3 Trapezium rule | 39 (29/10/0) | 9.4 numerical integration, trapezium rule, over or underestimates | 2 new real shapes (20); 2 more live in 1.8.4 and 1.6.3 | sketch over/under, exact value and error (19) |
| 1.4.3 Arithmetic series | 52 (52/0/0) | 4.4 arithmetic sequences and series, nth term and sum to n, proof of the sum formula | 4 new real shapes (36); 2 more live in 1.4.4 and 1.5.5 | least n, sums of multiples (16) |
| 1.6.4 Exponential equations | 43 (43/0/0) | 6.5 solving a^x = b with logs, including linear powers | 4 new real shapes (33) | two-base equations with exact log answers (10) |
| 1.9.0 Locating roots | 77 (71/6/0) | 9.1 sign change to locate roots; how sign-change methods fail (even roots, asymptotes) | none new; all 7 live in 1.5.6, 1.7.3, 1.7.4, 1.9.1, 1.9.2 | intervals, accuracy, intersections, claims, both failures (77) |
| 1.5.7 Trig proofs | 67 (23/44/0) | 5.8 proofs involving trig functions and identities | none new; all 4 live in 1.5.6 | 23 identities proved, 44 prove-then-hence in multiple and shifted angles |
| 1.4.5 Sequences in modelling | 58 (35/23/0) | 4.6 sequences and series in modelling: saving schemes, percentage growth, series from a formula or relation | none new; all 3 live in 1.4.4 | savings, salaries, loans, doses, bounces, formula outputs (58) |
| 1.8.3 Limit of a sum | 55 (55/0/0) | 8.4 integration as the limit of a sum | 2 new real shapes (23); 2022 P1 Q4 lives in 1.6.3 | other functions, unknown limit, independent of a (32) |
| 1.4.2 Sigma notation | 60 (60/0/0) | 4.3 sigma notation for sums of series, Σ 1 = n | none new; all 6 live in 1.4.1, 1.4.4, 1.6.3 and spec fill | AP, GP, mixed, writing, unknown n, sum to infinity (60) |
| 1.2.4 Inequalities | 44 (31/13/0) | 2.5 linear and quadratic inequalities, graphical meaning, brackets and fractions, set notation | none new; all 9 live in other topics | combined, curve below line, brackets, fractions, rational (44) |
| 1.7.1 Standard functions | 60 (53/7/0) | 7.2 x^n (rational n), e^(kx), a^(kx), sin kx, cos kx, tan kx, ln x | none new; all 6 live in other topics | powers, a^(kx), trig/exp/ln mixes, tangents and normals, a^x - kx (60) |
| 1.3.3 Parametric modelling | 42 (37/5/0) | 3.4 parametric equations in modelling, the spec's constant velocity example | none new; 2024 P2 Q10 lives in 1.3.2 and 1.7.4 | velocity, ball paths, hills, lake edges, big wheels (42) |
| 1.2.3 Simultaneous equations | 62 (59/3/0) | 2.4 elimination and substitution, one linear and one quadratic, the spec's two examples | none (never examined alone) | line and curve with AB, linear and second-degree pair, line and circle, tangency, contexts |
| 1.10.1 Magnitude and direction | 74 (70/4/0) | 10.2 magnitude and direction, component and magnitude/direction forms, unit vectors | none new; 2018 P2 Q2, 2021 Nov P1 Q6, 2022 P1 Q9, 2023 P1 Q3 live in 1.10.3/1.10.4/1.5.0 | to components, to direction, bearings, unit and parallel vectors, unknowns, a + λb |
| 1.5.2 Trig graphs and exact values | 76 (74/2/0) | 5.3 sin, cos, tan graphs, symmetries, periodicity, exact values for multiples of π/6, π/4 | none new; 2021 Nov P2 Q9, 2025 P2 Q13 live in 1.4.4/1.5.6 | shifted graphs, tan asymptotes, exact values, symmetries, constants, transformations |
| 1.6.0 Exponential functions | 58 (58/0/0) | 6.1 a^x and e^x graphs (e^(ax + b) + c), 6.2 gradient of e^(kx), 6.3 e^(ax + b) = p, ln(ax + b) = q | none new; 2022 P2 Q2 lives in 1.6.4 | graphs, ab^x, gradients, proportional rates, exact equations, quadratics in e^x |
| 1.3.0 Straight lines | 112 (112/0/0) | 3.1 y - y1 = m(x - x1), ax + by + c = 0, parallel and perpendicular conditions, straight line models | none new; six reals live in 1.3.1, 1.2.2, 1.7.4, 1.5.1, 1.2.10 | two points, bisectors, two-line triangles, rectangles, models; reasons for parallel or perpendicular, a given distance, shortest distance, unknown constants, trapezium, two models compared, a model tested (112) |
| 1.5.4 Identities | 56 (51/5/0) | 5.5 tan = sin/cos, sin² + cos² = 1, sec² = 1 + tan², cosec² = 1 + cot², used to solve and prove | none (never examined alone) | exact ratios, sec²/cosec² quadratics, sin² with cos, show-then-solve |
| 1.2.0 Indices | 58 (58/0/0) | 2.1 laws of indices for all rational exponents, a^(m/n) as a root | none (never examined alone) | ax^p + bx^q, substitution y = a^x, same base, simultaneous, show-then-solve |
| 1.2.1 Surds | 60 (60/0/0) | 2.2 manipulating surds, rationalising, (√x + √y)(√x - √y) = x - y | none (never examined alone) | rationalising, surd equations, rectangles and triangles, squares of a + b√c |
| 1.6.2 Logarithms | 52 (52/0/0) | 6.3 log_a x as the inverse of a^x, ln x and its graph, ln x as the inverse of e^x | none (never examined alone) | exact values, index form, ln graphs, inverses |
| 1.5.3 Reciprocal and inverse trig | 55 (52/3/0) | 5.4 sec, cosec, cot, arcsin, arccos, arctan: definitions, graphs, ranges and domains | none (never examined alone) | exact values, ranges, equations, graphs, compositions, arctan angles |
| 1.4.0 Binomial expansion | 50 (42/8/0) | 4.1 (a + bx)^n for positive integer n, n! and nCr, Pascal's triangle | none (rational n lives in 1.4.6) | four terms and estimates, unknowns, products, independent terms, n and p |
| 1.10.0 Vectors in 2D and 3D | 44 (all B) | spec 10.1 / 10.3 fill: 3D combinations and magnitudes, pa + qb, parallel with unknowns, zero component, 2D parallel of given magnitude (PR 192) |
| 1.10.2 Vector operations | 49 (41/8/0) | spec 10.3 / 10.5 fill: |a + λb|, ratio points, C on AB, non-parallel a and b, lines meeting at X |
| 1.9.4 Numerical methods in context | 47 (23/24/0) | spec 9.4 / 9.5 fill: Newton-Raphson and iteration in context, trapezium distance, profit maximum |
| 1.1.0 Methods of proof | 113 (51/59/3) | 1.1 deduction, exhaustion, counter example, contradiction (√p, primes, logs) | 9 new real shapes (2019 P1 Q10, 2020 Nov P1 Q16, 2021 Nov P1 Q15, 2022 P1 Q7, 2022 P2 Q11, 2023 P1 Q14, 2023 P2 Q15, 2025 P1 Q8, 2026 P1 Q15); 5 more live in 1.2.2, 1.2.5, 1.2.6, 1.4.3, 1.7.4 | counter examples, deductions, student's-start contradictions (23 Dec) |
| 1.7.5 Constructing differential equations | 77 (26/44/7) | 7.6 construct DEs in pure maths and in context (kinematics, population, price and demand) | 6 real shapes (2018 P2 Q10, 2020 Nov P1 Q14, 2021 Nov P2 Q14, 2023 P2 Q11, 2024 P1 Q14, 2025 P2 Q10) | cooling, fish population, demand, boat, curve with gradient ∝ xy (26) |
| 1.8.6 Differential equations | 78 (30/25/23) | 8.8 separable first order DEs, general and particular solutions, common factor; 8.9 interpret in context | 5 real shapes (2018 P1 Q10, 2019 P2 Q14, 2022 P2 Q14, 2024 P2 Q12, 2026 P1 Q14); 2024 P1 Q7 lives in 1.6.1 | particular solutions (27), Newton's cooling solved and interpreted (8) |
| 1.8.0 Fundamental theorem | 61 (40/21/0) | 8.1 integration as the reverse of differentiation (curve from f'(x) lives in 1.8.1) | none (never examined alone) | differentiate then hence integrate: chain, product, trig, ln (capped at A) |
| | | 6.6 deriving the log form, two points on a line of best fit, ln y against x | inside 1.6.1 shapes | 26 spec fill |

## Topics not rebuilt yet (next, in mock order)

These still run on the older generated templates (`t_alg.py`, `t_fn.py`, `t_trig.py` ...), which follow no real
question. Each will be rebuilt the same way: every real question shape (`docs/pure-guide-evidence.md`) twinned, then
every spec bullet with no real question gets a spec-fill family, B, A and A* only, SymPy-checked.

The never-examined ones (1.10.0, 1.10.2, 1.9.4) are now done too, so every Pure Paper topic in the mock order is rebuilt.
On 23 Dec 2026 the four topics left off the February mock (1.1.0, 1.7.5, 1.8.0, 1.8.6) were rebuilt as well, so all of
Pure is now 1:1 rebuilt. What is on the February mock is in `mocks.js`.

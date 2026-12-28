# Easy Pure drills (28 Dec 2026)

Leith, 28 Dec 2026: every Pure question was exam style and none was rated under 1560, so there was nothing easy to start
a topic on. A drill is one method and nothing else.

- **Questions:** 2,498 in 309 kinds, on all 63 Pure topics, in their own pack, `packs-maths-drills.js` (pack `maths-drills`).
- **Where they are written:** `tools/bankgen/t_drill1.py` (the first four topics), then `t_drill2.py` (algebra, functions, coordinate
  geometry), `t_drill3.py` (sequences, trig, exponentials and logs) and `t_drill4.py` (calculus, numerical methods, vectors). The last
  three are tables of numbers on `drillkit.py`.
- **Shape:** 1 to 3 marks, no parts, `style: "skill"`, no `source`, rated 1100 to 1499, so always under B. Every `tpl`
  starts `dr_`. At least 4 kinds on a topic and 8 questions of each kind.
- **Where they show up:** easier rounds, and rounds made of skill questions. Papers, claim laps and the grade bars take exam
  style only, so a drill never reaches them. `A.qualiFits` (`quali2.js`) keeps this pack out of Qualifying too, or Q1 and Q2
  would become 1 to 3-mark drills on a weak topic.
- **Checks:** `node tools/checks/maths-drills.cjs` reads each printed question alone and works it out by numbers: roots by searching,
  areas by adding strips, derivatives by small steps, integrals by differentiating the answer, differential equations by following the
  slope, sectors and triangles by drawing them. It shares no code with the generator. Its reader of printed maths is
  `tools/checks/maths-drills/read.cjs`, and a kind with no check fails. A few kinds are words, not sums, so only their wording is
  checked: the start of a proof by contradiction, and the sentence part of "show that" answers.
- **Status:** every Pure topic has drills. Leith was shown the first four topics and said yes to the rest on 28 Dec 2026.

| Topic | Kinds | Questions |
|---|---|---|
| 1.3.0 Straight lines | 14: where two lines meet, the midpoint and gradient of a perpendicular bisector, its equation, gradient, crossing the axes, triangle with the axes, midpoint, other end from the midpoint, length, perpendicular gradient, equation, parallel line, perpendicular line, reading a model | 125 |
| 1.2.2 Quadratics | 9: factorising, formula, completing the square (two kinds), turning point, discriminant, equal roots, a hidden quadratic, a time from a height | 78 |
| 1.2.10 Functions in modelling | 11: a limitation (linear and quadratic), when it reaches 0, a and b from two points, inverse proportion, starting value, greatest value, finding k, an arch, percentage error, an area formula | 89 |
| 1.7.2 Applications | 10: gradient, tangent, normal, turning point, stationary points of a cubic, maximum or minimum, increasing at a point, increasing over a range, greatest value, least value | 80 |
| 1.1.0 Methods of proof | 5 | 40 |
| 1.2.0 Indices | 4 | 32 |
| 1.2.1 Surds | 4 | 32 |
| 1.2.3 Simultaneous equations | 4 | 32 |
| 1.2.4 Inequalities | 4 | 32 |
| 1.2.5 Polynomials | 5 | 40 |
| 1.2.6 Graphs of functions | 5 | 40 |
| 1.2.7 Composite and inverse functions | 4 | 32 |
| 1.2.8 Transformations | 4 | 32 |
| 1.2.9 Partial fractions | 4 | 32 |
| 1.3.1 Circles | 5 | 40 |
| 1.3.2 Parametric equations | 4 | 32 |
| 1.3.3 Parametric modelling | 5 | 40 |
| 1.4.0 Binomial expansion | 4 | 32 |
| 1.4.1 Sequences | 5 | 40 |
| 1.4.2 Sigma notation | 4 | 32 |
| 1.4.3 Arithmetic series | 5 | 40 |
| 1.4.4 Geometric series | 5 | 40 |
| 1.4.5 Sequences in modelling | 4 | 32 |
| 1.4.6 Binomial expansion, rational n | 5 | 40 |
| 1.5.0 Sine and cosine rules, radians | 7 | 56 |
| 1.5.1 Small-angle approximations | 4 | 32 |
| 1.5.2 Trig graphs and exact values | 4 | 32 |
| 1.5.3 Reciprocal and inverse trig | 4 | 32 |
| 1.5.4 Identities | 4 | 32 |
| 1.5.5 Addition, double angle, harmonic form | 5 | 40 |
| 1.5.6 Solving trig equations | 5 | 40 |
| 1.5.7 Trig proofs | 4 | 32 |
| 1.5.8 Trig in context | 5 | 40 |
| 1.6.0 Exponential functions | 4 | 32 |
| 1.6.1 Exponential model | 4 | 32 |
| 1.6.2 Logarithms | 4 | 32 |
| 1.6.3 Laws of logs | 4 | 32 |
| 1.6.4 Exponential equations | 4 | 32 |
| 1.6.5 Log graphs | 4 | 32 |
| 1.6.6 Growth and decay | 4 | 32 |
| 1.7.0 First principles, second derivative | 5 | 40 |
| 1.7.1 Standard functions | 5 | 40 |
| 1.7.3 Chain, product, quotient | 5 | 40 |
| 1.7.4 Implicit and parametric | 4 | 32 |
| 1.7.5 Constructing differential equations | 4 | 32 |
| 1.8.0 Fundamental theorem | 4 | 32 |
| 1.8.1 Standard integrals | 4 | 32 |
| 1.8.2 Definite integrals and areas | 7 | 62 |
| 1.8.3 Limit of a sum | 4 | 32 |
| 1.8.4 Integration by substitution | 5 | 40 |
| 1.8.5 Partial fractions in integration | 4 | 32 |
| 1.8.6 Differential equations | 4 | 32 |
| 1.8.7 Integration by parts | 4 | 32 |
| 1.9.0 Locating roots | 4 | 32 |
| 1.9.1 Iteration | 5 | 40 |
| 1.9.2 Newton-Raphson | 4 | 32 |
| 1.9.3 Trapezium rule | 5 | 40 |
| 1.9.4 Numerical methods in context | 4 | 32 |
| 1.10.0 Vectors in 2D and 3D | 4 | 32 |
| 1.10.1 Magnitude and direction | 5 | 40 |
| 1.10.2 Vector operations | 4 | 32 |
| 1.10.3 Position vectors | 5 | 40 |
| 1.10.4 Vector problem solving | 7 | 56 |

The kinds on each topic are the second name in each `K(...)` line of its module.

`t_drill5.py` holds the steps Leith missed on the evening of 28 December 2026: the perpendicular bisector, where two lines meet, total area
when the crossing point is not given, and naming a limitation. A skill question of 5 marks or more is not dealt as a drill (`SHORT` in `climb.js`).

New drills go in a new module at the end of the `maths-drills` list in `gen.py`, so these keep their ids. Give every kind a new `tpl`
name, and add its check to `tools/checks/maths-drills/`.

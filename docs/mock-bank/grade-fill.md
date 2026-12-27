# Maths mock bank: grade fill (26 Dec 2026)

Leith asked why topics that should have harder questions lacked them, then: "theres not some sort of limit on the question
bank it should have plenty". A count by grade on every Pure topic (`packs-maths-mock.js`) found 11 topics with no A
questions and 7 that can reach A* with none. This fill writes new **kinds** (not number swaps) for every grade a topic
really reaches, February mock topics first.

- Modules: `tools/bankgen/t_fill1.py` onwards, with shared helpers in `fillkit.py`. Template names start `fa_`.
- `source` names the real question whose shape is followed, or the spec points when no real question has that shape.
- Every answer is computed, then checked a second way (numerical roots, Simpson's rule, a differentiated check).
- Grades: the kind sets the grade. B 1550 to 1699, A 1700 to 1899, A* 1900 up. The random nudge no longer carries a
  question over a line (`ratings.py`), and six twins whose main part was A* in the real paper are now rated A*:
  2024 P1 Q12, 2023 P1 Q10, Nov 2021 P1 Q10, 2018 P2 Q12, 2018 P1 Q9 and 2018 P1 Q14.
- Top grades were checked against the 17 real papers at the same time (`docs/topic-grades.md`).
- The 17 "prove, then hence solve" identities in 1.5.7 are now 17 families, so a paper can use more than two.

## What was added

| Batch | Topics | Kinds |
|---|---|---|
| 1 | 1.7.2, 1.5.5, 1.5.7, 1.5.8, 1.3.1 | Cylinder and cone in a sphere; normal that never meets the curve again; range of k for three roots; a cos² + b sin cos + c sin² to a range; cubic solved by x = cos θ; powers of 4 to cos 4θ; lost roots; product hence equations; trig proof by contradiction; sec 2θ + tan 2θ; no real solutions; triple angle ratios; two tides compared; damped swing; wheel rates; tangent kite area; two circles with k; locus circle |
| 2 | 1.6.6, 1.7.0, 1.8.5, 1.4.4, 1.7.3, 1.1.0, 1.2.6 (`t_fill2.py`, `fb_`) | Logistic model and its fastest growth; repeated drug doses; two cooling bowls; proving points of inflection; first principles of sin kx; cubic from its inflection; concave with ln x; partial fractions after u = e^x and u = sin x; an integral independent of k; geometric series in θ; squared geometric series; an inequality deduced from a maximum; range of a quotient; harder proofs; modulus against a quadratic |
| 2 | 1.4.2, 1.4.3, 1.6.4, 1.6.5 (`t_fill3.py`, `fc_`) | Telescoping logs; alternating sums; S_n to u_n; two blocks of a geometric series; arithmetic terms in geometric sequence; a series of logs; savings that reach a limit; S_(kn) = k²S_n; two populations; number of solutions of a hidden quadratic; two bases collected; equal powers; stopping distance decision; growth from a log graph; choosing between two models; rate from a log graph |

1.2.6 is no longer capped at A: it now has three A* kinds, and real papers have had A* parts there (2019 P1 Q12(c)).

## Batch 3: more A kinds on the thin February topics

197 questions, 40 kinds, two more ways to be asked an A question on each of 19 topics that had two or fewer.

| Module | Topics | Kinds |
|---|---|---|
| `t_fill4.py`, `fd_` | 1.2.2, 1.2.3, 1.2.4, 1.2.8, 1.2.9, 1.4.0, 1.4.1, 1.6.3, 1.9.3 | Real roots for all k; greatest value of a reciprocal; range of k for a line and curve; a cubic pair; always positive; a pen; one curve two transformations; range and roots after a transformation; order of transformations; decreasing from partial fractions; repeated factor integral; missing x² term; ratio of coefficients; prove increasing; order 2 sequence; log equation with k; two bases; percentage error; deduced trapezium estimates |
| `t_fill5.py`, `fe_` | 1.3.3, 1.5.1 to 1.5.4, 1.7.1, 1.8.1, 1.10.1 to 1.10.3 | Clearing a wall; two ships; big wheel; small-angle limits and equations; symmetry of trig graphs; exact values by quadrant; sec + tan; arccos and arcsin; two-fraction identities; sec², cosec² quadratics; tangent through the origin; a, b from stationary points; squared trig integrals; integrating twice; least magnitude; unknown direction; collinear ratio; vector proofs; rectangles in 3D; a point on a line |

Vectors named a, b, c now print in bold in vector geometry, as on the real paper (`exam-math.js`).

## Batch 4: the topics after February, and the last thin A* topics

143 questions, 29 kinds, in `t_fill6.py` (`fg_`).

| Topics | Kinds |
|---|---|
| 1.9.0, 1.9.2, 1.9.4 | Exactly one root; a sign change at an asymptote; why Newton-Raphson overestimates a square root; starting values that fail; an area equation; two plants; a flight that lands; a tin with a fixed surface area |
| 1.9.1 | Twins of 2023 P1 Q15 and 2019 P2 Q11; proving that an iteration converges; two formulas for one root; a segment of a circle; a speed model |
| 1.1.0 | No rational roots; a sum of two surds; irrational logs |
| 1.7.5, 1.8.6 | A leaking cone; a chemical reaction with partial fractions |
| 1.3.2, 1.8.0, 1.10.3, 1.10.4 | A rectangle in an ellipse; a normal that meets the curve again; differentiate, hence integrate; a locus circle; a point equidistant from two others; three lines through one point |
| 1.5.5, 1.5.7, 1.6.6, 1.7.0 | Exact values from a cubic; identities for the angles of a triangle; cooling with an unknown room temperature; convex for all x |

"part (a)" now prints upright, as on the real paper (`exam-math.js`).

## Batch 5: a fourth A* kind, and a third B kind

92 questions, 19 kinds, in `t_fill7.py` (`fh_`).

| Grade | Topics and kinds |
|---|---|
| A* | 1.3.1 circle touching both axes and a line; 1.3.2 sec and tan parameters with a range of k; 1.5.5 sum of cubes; 1.5.6 number of solutions as k changes; 1.5.7 one identity used three times; 1.5.8 rectangle in a sector; 1.6.6 dating a rock; 1.7.0 harder first principles; 1.7.2 triangle made by a tangent; 1.8.2 a line that splits an area; 1.8.5 unknown upper limit; 1.8.7 parts back to the first integral; 1.10.4 areas in a parallelogram |
| B | 1.5.7 identity then an exact value; 1.7.4 point with a given gradient; 1.7.5 one connected rate; 1.8.5 divide, then integrate; 1.8.7 powers times ln x; 1.9.4 a model reaching a target |

## Batch 6: more kinds for back-to-back papers (27 Dec 2026)

`node tools/checks/paper-supply.cjs 40 maths` found the topics that could not fill three 40 mark papers in a row at a grade.
124 questions, 25 kinds:

| Module | Topics and kinds |
|---|---|
| `t_fill8.py` (`fi_`, B) | 1.2.2 height model, range of k with no real roots, hidden quadratics; 1.4.4 bouncing ball, two given terms; 1.4.6 negative powers, unknown constant, times a linear bracket; 1.5.7 addition formulae then solve, double angles then solve, find the mistake; 1.8.7 linear times exponential, ln x alone |
| `t_p3s4.py` (`pt_`) | B: 2.4.2 normal then binomial, name each model, is a normal model suitable; 2.5.0 write the hypotheses, critical region, two-tailed correlation, the words of a test. A*: 2.3.1 a screening test used more than once |
| `t_p3m4.py` (`mt_`, B) | 3.6.0 a tank of liquid, speeds compared, the newton in base units, find the mistakes |

Every topic now gives at least three such papers at B and at A. `exam-math.js` now prints "in m²", "kg, m and s" and "N m" upright.

## Batch 7: more A* kinds, so a second S paper is not the first one again (27 Dec 2026)

Most Pure topics had three or four A* kinds, so S papers after the first asked the same things with new numbers. 242 questions, 49 kinds, at least two more kinds for each of these topics except 1.5.8 (one more):

| Module | Topics and kinds |
|---|---|
| `t_top1.py` (`tp_`) | 1.1.0 a chain of inequalities, divisibility, no integers, proof from a root; 1.2.6 modulus of a quadratic, a line and a reciprocal curve, a hidden square; 1.3.1 circles touching an axis, the range of y/x, chord lengths; 1.4.4 odd terms, zigzag, exponential ratio; 1.5.7 half angles, a triple identity; 1.7.0 tangent at an inflection, convex trig, xⁿ ln x; 1.9.1 the limit of an iteration, an equation from an area; 1.10.4 area of a triangle, angle bisector, midpoints |
| `t_top2.py` (`tp_`) | 1.3.2 two tangents, least distance; 1.5.5 cos to the fourth, viewing angle; 1.5.6 divide by cos squared, tan 2x = k tan x; 1.5.8 clock hands; 1.6.6 two exponentials, heating then cooling; 1.7.2 tangent through the origin, increasing for every x; 1.7.3 a damped wave, arctan; 1.7.4 folium, astroid; 1.7.5 shrinking sphere, mixing tank, growing patch; 1.8.2 two trig curves, tangent and root; 1.8.5 repeated factor, sec and cosec, a root removed; 1.8.7 bounded area, substitution then parts, x times a squared trig |

## Batch 8: more B kinds, once papers stopped going above the grade (27 Dec 2026)

When papers stopped using questions above the grade being worked towards, 25 Maths topics could not fill three 40 mark B papers in a row.
311 questions, 52 kinds, all at B, five or six questions each:

| Module | Topics and kinds |
|---|---|
| `t_fill9.py` (`fj_`) | 1.1.0 contradiction with integers, odd and even, always positive; 1.2.4 discriminant, region, reciprocal; 1.2.9 improper, then a gradient, x² below; 1.3.1 ends of a diameter, a chord; 1.5.0 two angles, area from three sides, segment; 1.5.4 two proofs, sin θ + cos θ; 1.5.6 lost solution, shifted angle, R form; 1.5.8 daylight, R form in a model; 1.6.4 quadratic in eˣ, two curves; 1.7.0 two-term first principles, inflection; 1.7.3 product with eˣ, chain rule tangent; 1.7.4 algebraic tangent, implicit normal; 1.7.5 cube, tank; 1.8.0 curve from a gradient, product then integral; 1.8.5 indefinite; 1.8.6 y² with trig, growth; 1.9.0 stationary point, sketch; 1.9.1 which formula works; 1.9.3 rule then deduce; 1.9.4 one Newton-Raphson step |
| `t_p3s6.py` (`ps_`) | 2.1.0 quota, random numbers; 2.2.1 power model, line used backwards, two values of r; 2.3.0 two-way table, exclusive or independent; 2.4.0 conditions; 2.5.1 two-tailed; 2.5.2 two-tailed, find the mistakes |

`node tools/checks/paper-supply.cjs 40 maths` after any change.

# Maths mock bank: spec fill for the live topics (22 Dec 2026)

Built by `tools/bankgen/t_mockspec2.py` into `packs-maths-mock.js`. The coverage map (`docs/maths-spec-coverage.md`)
found spec bullets on the live mock topics that the real-question twins did not reach. These 103 questions cover them.
They are not twins of one real question: `source` reads "Spec x.y (...)", and the explanation names the nearest real
question whose wording, part structure and mark split they follow. Every answer is computed with SymPy, and the
integrals and tangent lines were re-checked numerically from the question text (26 of 26 agreed).

| Topic | Spec | Family (tpl) | Qs | Rank | Shape |
|---|---|---|---|---|---|
| 1.2.6 | 2.7 | mks2_recip_sq | 8 | B | Sketch y = a/x^2 (+ c) with asymptotes, add a line, show the cubic, state its number of roots from the sketch (as 2018 P2 Q4) |
| 1.7.3 | 7.4 | mks2_sec_deriv | 8 | A | Show d/dx of sec, cosec or cot, then the exact tangent to y = A sec kx (etc.) (as 2018 P1 Q5) |
| 1.7.3 | 7.4 | mks2_cone | 8 | A | Connected rates: inverted cone or triangular trough, show V in terms of h, then dh/dt to 3 s.f. |
| 1.8.4 | 8.5 | mks2_fdashf, mks2_fdashf_tr | 10 | B, A | f'/f: find the integral, then the exact value as p ln q (as 2026 P1 Q6); polynomial, e^(2x) and trig denominators |
| 1.8.4 | 8.5 | mks2_revchain, mks2_revchain_f | 8 | B | Reverse chain rule: ∫ x(ax^2 + b)^n dx, then an exact definite value; integer and fractional n |
| 1.7.2 | 7.3 | mks2_normal | 8 | B | Normal at a point in ax + by + c = 0, then the triangle it cuts off with the axes |
| 1.7.2 | 7.3 | mks2_tangent_again | 8 | A | Tangent to a cubic at P, then where it meets the curve again ((x - p)^2 is a factor) |
| 1.2.5 | 2.6 | mks2_divform | 4 | B | Ax^2 + Bx + C + D/(x - k) by division, then integrate |
| 1.2.5 | 2.6 | mks2_simplify | 6 | B | Simplify a rational expression by factorising (sums and differences of cubes) |
| 1.3.1 | 3.2 | mks2_circum | 8 | A | Show angle ABC = 90°, so AC is a diameter; the circle; the tangent at B |
| 1.3.1 | 3.2 | mks2_bisector | 5 | A | Perpendicular bisector of a chord meets a given line at the centre; the circle |
| 1.4.4 | 4.5 | mks2_gp_proof | 8 | A | Prove S_n = a(1 - r^n)/(1 - r), then the least n with S_n > X using logs (as 2018 P1 Q12(c)) |
| 1.5.0 | 5.1 | mks2_ambiguous | 8 | A | Ambiguous sine rule: both angles, area of the obtuse triangle, difference of the two lengths |
| 1.8.2 | 8.3 | mks2_two_curves | 6 | A | Cubic and quadratic crossing at x = 0, a, b, with a figure; the two areas taken separately |

Status: LIVE, 103 questions (mock pack 954 to 1057).

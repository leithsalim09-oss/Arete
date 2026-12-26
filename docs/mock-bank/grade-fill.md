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

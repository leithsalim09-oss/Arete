# Maths mock bank: B rank twins (live, 21 Dec 2026)

The twin rebuild (17 Dec) rated every question by the real question it copies. Six topics came out with almost nothing
at B, so a B paper on them was made of A questions and the same few B questions came back every time. Leith (21 Dec):
"there should still be b ranks in arete". This file adds **141 B questions** (ratings 1561 to 1687), built by
`tools/bankgen/t_mockB.py` into `packs-maths-mock.js`. Every answer is checked with SymPy (and the trig answers
numerically against the original equation).

How a twin is made B (the guide's own rule, `docs/pure-guide.md` section 3: "a signposted method is B"): keep the real
question's shape, parts and wording, then give the method or substitution, ask for the hardest step as its own part, or
use friendlier numbers. `source` names the real question; the explanation says what was made easier.

| Topic | B before | B now | Family (tpl) | Source | What makes it B |
|---|---|---|---|---|---|
| 1.8.4 | 0 | 50 | mkB184_sum_parts (10) | 2026 P1 Q8 | Real B: limit of a sum as an integral, then one parts, x e^(kx) |
| | | | mkB184_parts_trig (10) | 2022 P1 Q12 | One parts with u = x and a trig dv, exact aπ + b |
| | | | mkB184_rational_given (10) | 2025 P1 Q13 | Same x/(px + q)^n show-that, substitution given |
| | | | mkB184_root_two_step (10) | 2021 Nov P2 Q12 | dx in terms of du first, then 1/(c + √x) splits with no division |
| | | | mkB184_root_given (10) | 2018 P1 Q13 | u = px + q given, both limits square, rational answer |
| 1.7.4 | 2 | 26 | mkB174_implicit_tangent (12) | 2023 P2 Q7 | Quadratic curve (no x³), tangent or normal as ax + by + c = 0 |
| | | | mkB174_param_tangent (12) | 2021 Nov P2 Q13 | Trig parametric dy/dx, the parameter at P is given |
| 1.5.6 | 7 | 32 | mkB156_quadratic (12) | 2026 P1 Q9 | Pythagorean identity to a quadratic in cos, sin or tan, 1 dp, a root rejected |
| | | | mkB156_exact_radians (13) | 2018 P2 Q7 | Real B part (i) shape: sin x = k sec x and relatives, exact radians, lost-root trap |
| 1.4.4 | 9 | 21 | mkB144_infinity_n (12) | 2023 P1 Q9 | Ratio from two given terms, S∞, smallest n by logs |
| 1.5.8 | 10 | 20 | mkB158_coaster (10) | 2023 P1 Q13 | Real B: quadratic ride model then a cos/sin model of the same ride |
| 1.8.2 | 5 | 25 | mkB182_line_area (10) | 2024 P1 Q10 | Line given; meet points, then area between line and curve (figure) |
| | | | mkB182_cubic_region (10) | 2019 P1 Q8 | One region under a factorised cubic (figure) |

Counts above are B questions in the whole mock pack for that topic (old B items included).

Checks: every integral is evaluated by SymPy and again through the substitution or parts steps shown in the scheme;
implicit curves are checked not to be a pair of lines and the point is on the curve; trig solutions are substituted
back into the original equation; the log answer for n is checked against S_(n-1) and S_n; ride models are checked at
t = 0 and the peak.

Topics with 17 or more B already (1.2.10, 1.2.5, 1.2.6, 1.2.7, 1.3.1, 1.4.6, 1.5.0, 1.6.1, 1.7.2, 1.7.3) were left as
they are. Paper rotation (PR 137) makes sure the B questions that do exist are not repeated paper after paper.

# Difficulty calibration check (17 Dec 2026)

Leith asked (17 Dec 2026) for the difficulty scale to be checked and made good, using the new resources: five more
Edexcel papers (2018 P2, 2019 P1, Nov 2020 P1, 2022 P2, 2024 P1), six MadasMaths topic books with per-question stars,
and six Pearson examiner reports. This file records what was checked, what looks off, and the fixes. **The section 2
fixes were applied on 17 Dec 2026 after Leith's go**: `tools/bankgen/ratings.py` changed and the packs were
regenerated (only ratings moved, no question text changed).

## 1. The scale itself

- Grade floors (`data.js` A.GRADES, `grades.js`): E 1100, D 1250, C 1400, B 1550, A 1700, A* 1900, S 2050.
- Twin rules (`docs/edexcel-replication.md` section 5): twin of a real B question 1550 to 1690, of an A question 1700
  to 1890, of an A* question 1900 to 2040; S is for harder than any real 9MA0 question.
- Verdict: the bands are sound. Ten real papers now agree on the shape (about 40 marks B, 45 A, 10 to 15 A*), and the
  examiner reports confirm the hardest parts are the ones we already call A* (parametric areas, connected rates,
  unstructured substitutions, trig series, last-part iteration).
- Madas stars: "4 star = A* and S" holds for the integration and trigonometry books only. Per-book mapping is in
  `docs/papers/madas-topic-books.md` section 2.

## 2. Template ratings that look off

Evidence is the real question of the same shape (rank from `docs/papers/`) and what the examiner reports say about
it. "Now" is the value in `tools/bankgen/ratings.py`.

### Rated too high

| Template | Was | Now (applied) | Evidence |
| --- | --- | --- | --- |
| fp_trig:exam (first principles, sin or cos) | 1950 | 1720 | 2018 P2 Q9 (5 marks, slot 9), 2023 P1 Q12 ("much greater confidence", most scored 3+), 2025 P2 mod Q11 ("very well answered"). Real rank A, low end. |
| de_logistic:exam (structured logistic DE) | 2050 | 1900 | Every step is given (partial fraction form, the result to show). 2018 P2 Q14 logistic is A with an A* part. Not beyond 9MA0, so not S. |
| br_pf:exam (partial fractions then binomial) | 1950 | 1750 | Madas ★★★ (B/A). No real 9MA0 binomial question goes above A (2018 P1 Q11 is the top). |
| pf_series:exam (two linear factors then expand) | 1850 | 1700 | Madas ★★+. Same shape, simpler than br_pf. |
| br_approx:exam (approximate a surd) | 1800 | 1650 | 2019 P1 Q4, Nov 2020 P1 Q1, 2022 P2 Q7, 2024 P1 Q2 are all B; 2025 P2 mod Q6 "a good source of marks". |
| laws_change:exam (log_b x + k log_x b = c) | 1950 | 1720 | A hidden quadratic in a log: Madas ★★★+, Edexcel A at most. |
| vgeo:exam (parallelogram, OP = μ OM) | 2000 | 1850 | Structured two-parameter vector geometry; no real 9MA0 vector question has been A*, though the 2022 P1 Q9 rhombus was hard (mean 1.9/6). |
| proof_sq3 n⁵ − n case (exam) | 1950 | 1850 | Real proofs are 4 to 5 marks and examiners say proof is weak (2022 P1 Q7 mean 1.6/5), so A high, not A*. |
| tproof_contra:exam (trig proof by contradiction) | 2050 | 1950 | 2023 P2 Q15 is a real 3-mark A* (only the best got the last mark). Real, so A*, not S. |

### Rated too low

| Template | Was | Now (applied) | Evidence |
| --- | --- | --- | --- |
| fp_poly:standard (first principles, polynomial) | 1450 | 1550 | 2022 P2 Q4 and 2024 P1 Q4 are real 3-mark B questions. |
| transf:easy / transf_fn:standard (one point, several maps) | 1250 / 1350 | 1450 / 1550 | 2022 P1 Q1 (3/4 mean, order of maps mixed up) and 2025 P1 Q1 ("more challenging than intended", inverse point rarely right). Three maps including a modulus or an inverse is B. |
| nr:standard (one Newton-Raphson step) | 1500 | 1550 | 2018 P2 Q5, 2022 P2 Q6, 2024 P1 Q3: real B. |
| mod_eq:hard vs 2022 P2 Q1 | 1650 | keep | Real Q1 at B top end; 1650 is fine for a version with a rejected root. |

### Looks right (spot checks)

small (1550 to 1850), circ_k (1700), subst_show (1950: 2018 P1 Q13, Nov 2020 P1 Q10, 2024 P1 Q13 are A*),
implicit_stat (1950: Nov 2020 P1 Q15), de_model (1900), par_area (1850), harm_ctx (1900: 2024 P1 Q12), trap (1450 to
1550: trapezium rule is well answered), opt_box (1550 to 1750: sector optimisation 25% full marks).

## 3. Gaps the check found (not ratings, coverage)

- **Real A* and S shapes are thin in the bank** for integration (two techniques chained, trig substitution areas) and
  trig (identity then hence with excluded values, trig series). These are the ★★★★ and ★★★★+ Madas shapes.
- **Examiner-flagged hard skills with few or no templates:** connected rates with inverse proportion (2023 P2 Q11),
  parametric area integrals (2022 P1 Q16), quartic from a sketch with a scaling constant (2025 P1 Q7), rhombus or
  triangle vector proofs with a conclusion (2022 P1 Q9, 2025 P1 Q10), proof by exhaustion with a partly written proof
  (2025 P1 Q8, 2024 P1 Q15).
- Twin sources: the five new papers add real twins for trapezium (2022 P2 Q5), modulus (2022 P2 Q1, 2024 P1 Q6),
  logistic (2018 P2 Q14), first principles (2018 P2 Q9, 2022 P2 Q4, 2024 P1 Q4) and binomial approximations.

## 4. Top grade per topic (applied 17 Dec 2026)

Leith asked for A* and S to be removed on topics that don't need them. Rule used: a Maths pure topic keeps A* and S
only if a real 9MA0 question mainly on that topic has been A* (from the ten papers in `docs/papers/` and the examiner
reports). The list is in `grades.js` (`A.TOPIC_CAP`) and `docs/topic-grades.md`. Statistics and Mechanics were
capped on 26 Dec 2026 from the real Paper 3s: see `docs/paper3-guide.md`.

## 5. How the rating fixes were applied (17 Dec 2026)

Done after Leith's go. Pack questions changed (count, mean rating before and after): nr 34 (1494 to 1544),
transf 14 (1265 to 1465), transf_fn 12 (1353 to 1553), fp_poly 14 (1443 to 1543), fp_trig 6 (1935 to 1705),
de_logistic 8 (2058 to 1908), br_pf 10 (1965 to 1765), pf_series 8 (1851 to 1701), br_approx 10 (1804 to 1654),
laws_change 10 (1948 to 1718), vgeo 1, proof_sq3 1, tproof_contra 1. A pack question Leith has already played keeps
its own saved rating (`st.packState`); new ones start at the fixed value. To repeat this kind of change:

1. Edit the values above in `tools/bankgen/ratings.py`.
2. Run `python3 tools/bankgen/gen.py` from the repo root (needs sympy and scipy; under a minute).
3. Bump `sw.js` VERSION and note the change in `docs/topic-grades.md`.

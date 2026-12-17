# Maths mock bank: spec-gap questions (17 Dec 2026)

The 9MA0 specification (issue 4) was mapped against every real Pure question held (`docs/maths-spec.md`). For the
live mock topics, four spec points have never been examined on those papers. Edexcel can still set them, so each gets
5 Edexcel-style questions, built by `tools/bankgen/t_mockspec.py` into `packs-maths-mock.js`.

These are NOT twins of a real question. Their `source` reads "Spec x.y (...)" and the explanation names the nearest
real question whose wording and mark split they follow. Every answer is checked with SymPy.

| Topic | Spec point | Shape | Rank |
|---|---|---|---|
| 1.2.6 Graphs of functions | 2.7 | Sketch y = a/(x + b) + c: asymptotes and axis intercepts, then where it meets a line, by algebra | B (1620) |
| 1.7.3 Chain, product, quotient | 7.4 | Connected rates of change: growing sphere, melting snowball, cube, spreading oil slick, ice cube | A (1700) |
| 1.8.2 Definite integrals and areas | 8.3 | Area between two quadratic curves, with a figure: intersections, then the exact area of R | B (1650) |
| 1.2.10 Functions in modelling | 2.11 | Inverse proportion models (gas, light 1/d^2, workers, sound): find k, predict, comment on the model | B (1600) |

Connected rates of change does appear on real papers, but only inside differential equation questions (Nov 2020 P1
Q14(a), 2024 P1 Q14), which belong to the DE topic.

Status: LIVE, 20 questions.

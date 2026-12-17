# Maths mock bank: twins of new June 2026 shapes (live, 17 Dec 2026)

After the June 2026 papers were broken down (`docs/papers/2026-p1.md`, `2026-p2.md`), four of their new shapes that
sit on topics already live in the mock bank got 5 twins each. They are built by `tools/bankgen/t_mock2026.py` into
`packs-maths-mock.js`. No 2026 mark scheme is held, so the splits follow the printed part marks and the nearest real
scheme. Every answer is checked with SymPy.

| Source | Topic | Shape | Rank |
|---|---|---|---|
| 2026 P2 Q11 | 1.8.4 | u = √(ax − b) turns ∫ 1/(c + √(ax − b)) dx into k∫ u/(c + u) du; then A + B ln 2 or ln 3 | A (1800) |
| 2026 P1 Q12 | 1.2.6 | Sketch y = \|px − q\|; y = k/x meets it at 3 points, range of k (2 in letters, 3 numeric) | A* (1920) |
| 2026 P1 Q10 | 1.8.2 | Normal to y = ax/√(bx² + c), its y-intercept, exact area between C, the normal and the y-axis, with figure | A (1800) |
| 2026 P2 Q13 | 1.7.4 | Implicit conic with an xy term; normal gradient at a point with surd coordinates as a + b√2 | A (1780) |

Checks: the substitution value matches the x-integral numerically; the 3-point condition is tested by counting
intersections at k inside and outside the range; the normal is checked to lie above C on the whole interval; the
surd point is checked to lie on C exactly.

Not twinned yet: 2026 P2 Q12 (parametric loop, normal meets C again; 1.7.4) and 2026 P1 Q11 (harmonic form demand
model; 1.5.5, not live yet).

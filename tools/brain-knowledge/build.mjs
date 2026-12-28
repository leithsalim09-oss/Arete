// Builds brain-knowledge.json: the repo's exam knowledge (replication guides, paper breakdowns, sources)
// as Brain notes, plus one hub note per subject. brain.js adds or refreshes these notes once per version,
// so every Claude or ChatGPT chat that reads the Brain sees the same knowledge as the repo.
// Run from the repo root after changing any file listed below: node tools/brain-knowledge/build.mjs
import { readFileSync, writeFileSync, readdirSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { runInNewContext } from 'node:vm';

const MATHS = '#reference #edexcel', CS = '#reference #cs #eduqas', ECON = '#reference #econ #aqa', APP = '#reference #arete';
const P = 'docs/papers/';
// [repo file, Brain title, tag line, one-line summary for the hub]
const FILES = {
  maths: [
    ['docs/pure-guide.md', 'Edexcel Pure golden guide (start here)', MATHS, 'THE definitive 1:1 guide for writing Edexcel Pure questions (17 Dec 2026): rules, difficulty anchors, every topic, mark schemes, traps, checklist. Overrides older guides. Read before any Pure question.'],
    ['docs/pure-guide-evidence.md', 'Edexcel Pure golden guide: evidence by topic', MATHS, 'All 225 real Pure questions from 15 papers, listed by topic with marks and rank.'],
    ['docs/pure-pilot-1-8-4.md', 'Pure pilot: substitution and parts (1.8.4)', MATHS, 'Six pilot twins written to the golden guide v2, with schemes, for review before the bank rebuild.'],
    ['docs/mock-bank/1.8.4.md', 'Maths mock bank: 1.8.4 substitution and parts', MATHS, 'Live: 59 exam twins of 12 real Edexcel questions, B to A*, SymPy-checked; old 1.8.4 questions retired.'],
    ['docs/mock-bank/1.2.6.md', 'Maths mock bank: 1.2.6 graphs of functions', MATHS, 'Live: 58 exam twins of 12 real Edexcel questions (modulus, sketches, models), B to A; old 1.2.6 questions retired.'],
    ['docs/mock-bank/1.7.3.md', 'Maths mock bank: 1.7.3 chain, product, quotient', MATHS, 'Live: 59 exam twins of 12 real Edexcel questions (quotients, logistic, speed models, iterations), B to A*; old 1.7.3 questions retired.'],
    ['docs/mock-bank/1.8.2.md', 'Maths mock bank: 1.8.2 definite integrals and areas', MATHS, 'Live: 35 exam twins of 7 real Edexcel area questions (parameter integrals, signed cubic areas, tangents, parametric and partial fraction areas), A to A*; old 1.8.2 questions retired.'],
    ['docs/mock-bank/1.2.10.md', 'Maths mock bank: 1.2.10 functions in modelling', MATHS, 'Live: 54 exam twins of 9 real Edexcel modelling questions (trajectories, cost and profit, tank optimisation, given-form models), B to A; old 1.2.10 questions retired.'],
    ['docs/mock-bank/1.7.2.md', 'Maths mock bank: 1.7.2 applications of differentiation', MATHS, 'Live: 48 exam twins of 8 real Edexcel questions (stationary points, inflection, concavity, decreasing proofs, sector optimisation), B to A; old 1.7.2 questions retired.'],
    ['docs/mock-bank/1.7.4.md', 'Maths mock bank: 1.7.4 implicit and parametric', MATHS, 'Live: 55 exam twins of all 11 real Edexcel implicit/parametric questions, A to A*; old 1.7.4 questions retired.'],
    ['docs/mock-bank/1.2.5.md', 'Maths mock bank: 1.2.5 polynomials', MATHS, 'Live: 45 exam twins of 9 real Edexcel polynomial questions, B to A; old 1.2.5 questions retired.'],
    ['docs/mock-bank/1.3.1.md', 'Maths mock bank: 1.3.1 circles', MATHS, 'Live: 50 exam twins of 10 real Edexcel circle questions, B to A*; old 1.3.1 questions retired.'],
    ['docs/mock-bank/1.4.4.md', 'Maths mock bank: 1.4.4 geometric series', MATHS, 'Live: 40 exam twins of 8 real Edexcel geometric series questions, B to A*; old 1.4.4 questions retired.'],
    ['docs/mock-bank/1.5.0.md', 'Maths mock bank: 1.5.0 sectors, sine and cosine rules', MATHS, 'Live: 35 exam twins of 7 real Edexcel sector and triangle questions, all with figures, B to A; old 1.5.0 questions retired.'],
    ['docs/mock-bank/1.2.7.md', 'Maths mock bank: 1.2.7 composite and inverse functions', MATHS, 'Live: 45 exam twins of 9 real Edexcel function questions, B to A; old 1.2.7 questions retired.'],
    ['docs/mock-bank/1.6.1.md', 'Maths mock bank: 1.6.1 exponential models', MATHS, 'Live: 55 exam twins of 11 real Edexcel exponential model questions, B to A; old 1.6.1 questions retired.'],
    ['docs/mock-bank/1.4.6.md', 'Maths mock bank: 1.4.6 binomial expansion, rational n', MATHS, 'Live: 35 exam twins of 7 real Edexcel binomial questions, B to A; old 1.4.6 questions retired.'],
    ['docs/mock-bank/1.5.8.md', 'Maths mock bank: 1.5.8 trig in context', MATHS, 'Live: 30 exam twins of 6 real Edexcel trig modelling questions, B to A; old 1.5.8 questions retired.'],
    ['docs/mock-bank/1.5.6.md', 'Maths mock bank: 1.5.6 solving trig equations', MATHS, 'Live: 70 exam twins of all 14 real Edexcel trig equation questions, A to A*; old 1.5.6 questions retired.'],
    ['docs/mock-bank/2026-twins.md', 'Maths mock bank: June 2026 twins', MATHS, 'Live: 20 twins of four new June 2026 shapes on live mock topics (1.8.4, 1.2.6, 1.8.2, 1.7.4).'],
    ['docs/mock-bank/twists.md', 'Maths mock bank: twists', MATHS, 'Live: 155 questions (25 Dec) in 31 new kinds on 21 February mock topics: familiar methods joined or with a constant to find.'],
    ['docs/mock-bank/b-twins.md', 'Maths mock bank: B rank twins', MATHS, 'Live: 141 B rank twins (21 Dec) for the six topics the rebuild left short of B: 1.8.4, 1.7.4, 1.5.6, 1.4.4, 1.5.8, 1.8.2.'],
    ['docs/mock-bank/spec-gaps.md', 'Maths mock bank: spec-gap questions', MATHS, 'Live: 20 Edexcel-style questions for 4 spec points never examined on the papers held (reciprocal graphs, connected rates, area between curves, inverse proportion).'],
    ['docs/maths-forecast-2026.md', 'Edexcel Maths June 2026 forecast (locked 25 Dec 2026)', MATHS, 'Blind predictions for June 2026 Papers 1 and 2, with the back-test. Never edit it, and do not use it to drop topics.'],
    ['docs/maths-forecast-2026-score.md', 'Edexcel Maths June 2026 forecast: the score', MATHS, 'Totals only, no spoilers: Paper 1 beat guessing, Paper 2 did not. Do not tell Leith what was on the papers.'],
    ['docs/maths-spec-coverage.md', 'Maths mock bank: spec coverage map', MATHS, 'Every 9MA0 spec bullet for each Pure Paper 1 topic against the mock bank (22 Dec 2026): what covers it, gaps found, what was added, topics still to rebuild. The bank covers the WHOLE spec, not just past questions.'],
    ['docs/mock-bank/1.10.4.md', 'Maths mock bank: 1.10.4 vector problem solving', MATHS, 'Live: 45 exam twins of 9 real Edexcel vector questions plus 16 spec 10.5 questions (parallelogram corner, forces), B to A*; old 1.10.4 questions retired.'],
    ['docs/mock-bank/1.7.0.md', 'Maths mock bank: 1.7.0 first principles, second derivative', MATHS, 'Live: 22 twins of the 5 real first principles questions plus 23 spec 7.1 questions (chord gradients, sketching f\'(x), f\'\'(x) = 0 cases), B to A; old 1.7.0 questions retired.'],
    ['docs/mock-bank/1.3.2.md', 'Maths mock bank: 1.3.2 parametric equations', MATHS, 'Live: 19 twins of 3 real parametric questions plus 28 spec 3.3 questions (parameter domain, tan/sec^2, rational parameters, curve meets a line), B to A*; old 1.3.2 questions retired.'],
    ['docs/mock-bank/1.5.5.md', 'Maths mock bank: 1.5.5 addition, double angle, harmonic form', MATHS, 'Live: 9 twins of 2023 P2 Q8 plus 41 spec 5.5/5.6 questions (exact compound and double angles, tan from a compound equation, R form max of a reciprocal, identity proofs), B to A; old 1.5.5 questions retired.'],
    ['docs/mock-bank/1.5.1.md', 'Maths mock bank: 1.5.1 small-angle approximations', MATHS, 'Live: 40 twins of 6 real small-angle questions plus 10 spec 5.1 questions (angles in degrees, percentage error), B to A; old 1.5.1 questions retired.'],
    ['docs/mock-bank/1.2.8.md', 'Maths mock bank: 1.2.8 transformations', MATHS, 'Live: 20 twins of 3 real one-point questions plus 32 spec 2.8 questions (sketch from turning points, one map two ways, trig and quadratic transformations), all B; old 1.2.8 questions retired.'],
    ['docs/mock-bank/1.9.1.md', 'Maths mock bank: 1.9.1 iteration', MATHS, 'Live: 9 twins of 2018 P1 Q4 plus 40 spec 9.1 questions (rearrange and iterate, a failing rearrangement, exact limits), B to A; old 1.9.1 questions retired.'],
    ['docs/mock-bank/1.2.9.md', 'Maths mock bank: 1.2.9 partial fractions', MATHS, 'Live: 19 twins of 2025 P2 Q7 and 2023 P2 Q10 plus 32 spec 2.10 questions (two and three linear factors, repeated factor), B to A; old 1.2.9 questions retired.'],
    ['docs/mock-bank/1.10.3.md', 'Maths mock bank: 1.10.3 position vectors', MATHS, 'Live: 12 twins of 2018 P2 Q2 plus 40 spec 10.1/10.3 questions (dividing points, unit vectors and direction angles, equal distances, parallel vectors), all B; old 1.10.3 questions retired.'],
    ['docs/mock-bank/1.6.3.md', 'Maths mock bank: 1.6.3 laws of logs', MATHS, 'Live: 49 twins of 6 real log-law questions plus 8 change-of-base questions, B to A; value tables now render as real tables; old 1.6.3 questions retired.'],
    ['docs/mock-bank/1.6.5.md', 'Maths mock bank: 1.6.5 log graphs', MATHS, 'Live: 10 twins of 2026 P2 Q9 plus 26 spec 6.6 questions (log form, two points on a line of best fit, ln y against x), all B; old 1.6.5 questions retired.'],
    ['docs/mock-bank/1.4.1.md', 'Maths mock bank: 1.4.1 sequences', MATHS, 'Live: 61 questions, twins of all six real sequence questions (periodic, recurrence with k, sigma sums) plus spec 4.4 increasing/decreasing; 51 B, 10 A; old 1.4.1 questions retired.'],
    ['docs/mock-bank/1.6.6.md', 'Maths mock bank: 1.6.6 growth and decay', MATHS, 'Live: 60 questions, twins of 2021 Nov P1 Q8 and 2023 P2 Q4 plus spec 6.7 cooling, half-life, continuous interest, drug doses, improved models; 34 B, 26 A; old 1.6.6 questions retired.'],
    ['docs/mock-bank/1.9.2.md', 'Maths mock bank: 1.9.2 Newton-Raphson', MATHS, 'Live: 49 questions, twins of all three real N-R questions (formula for a cubic, trig curve figure with a later maximum, tan half-angle) plus spec 9.3 failure near stationary points and accuracy checks; 40 B, 9 A; old 1.9.2 questions retired.'],
    ['docs/mock-bank/1.8.1.md', 'Maths mock bank: 1.8.1 standard integrals', MATHS, 'Live: 58 questions, twins of 2023 P1 Q1 and 2025 P2 Q2 plus spec 8.1/8.2 curve from f prime, e^(kx), 1/x, trig, trig identities, exact definite integrals; 48 B, 10 A; old 1.8.1 questions retired.'],
    ['docs/mock-bank/1.2.2.md', 'Maths mock bank: 1.2.2 quadratics', MATHS, 'Live: 48 questions, twins of 2020 Nov P1 Q7 (region by inequalities), 2021 Nov P1 Q2 and 2024 P1 Q15 plus spec 2.3 discriminant with k and hidden quadratics; 30 B, 18 A; old 1.2.2 questions retired.'],
    ['docs/mock-bank/1.8.5.md', 'Maths mock bank: 1.8.5 partial fractions in integration', MATHS, 'Live: 49 spec 8.6 questions (distinct, repeated, improper, area with figure, other rational integrals); real questions live in 1.8.2, 1.8.4, 1.2.9 and 1.8.6; 20 B, 29 A; old 1.8.5 questions retired.'],
    ['docs/mock-bank/1.9.3.md', 'Maths mock bank: 1.9.3 trapezium rule', MATHS, 'Live: 39 questions, twins of 2019 P2 Q2 (context, over/under) and 2023 P1 Q5 (backwards) plus spec 9.4 sketch and exact-value comparisons; 29 B, 10 A; the 168 trapezium connector questions stay live.'],
    ['docs/mock-bank/1.4.3.md', 'Maths mock bank: 1.4.3 arithmetic series', MATHS, 'Live: 52 questions, all B: twins of 2021 Nov P2 Q1, 2022 P1 Q13 (proof + savings), 2024 P2 Q2 (loan), 2025 P1 Q3 plus spec 4.4 least n and multiples; old 1.4.3 questions retired.'],
    ['docs/mock-bank/1.6.4.md', 'Maths mock bank: 1.6.4 exponential equations', MATHS, 'Live: 43 questions, all B: twins of 2020 Nov P1 Q2 (big power), 2022 P2 Q2 (sketch + solve), 2025 P2 Q3 (x/y), 2025 P2 Q9 (sales model) plus spec 6.5 two-base equations with exact log answers; old 1.6.4 questions retired.'],
    ['docs/mock-bank/1.9.0.md', 'Maths mock bank: 1.9.0 locating roots', MATHS, 'Live: 77 questions (71 B, 6 A), all spec 9.1 fill: root in an interval then to 2/3 dp, intersections, checking a claimed root, failure by an even number of roots and by an asymptote; reals already twinned elsewhere; old 1.9.0 questions retired.'],
    ['docs/mock-bank/1.5.7.md', 'Maths mock bank: 1.5.7 trig proofs', MATHS, 'Live: 67 questions (23 B proofs, 44 A prove-then-hence), all spec 5.8 fill from a bank of 23 checked identities; the 4 reals are twinned in 1.5.6; old 1.5.7 questions retired.'],
    ['docs/mock-bank/1.4.5.md', 'Maths mock bank: 1.4.5 sequences in modelling', MATHS, 'Live: 58 questions (35 B, 23 A), all spec 4.6 fill: saving schemes, arithmetic vs geometric salaries, loan recurrences, dose limits, bouncing balls, A + Br^(n-1) outputs; the 3 reals are twinned in 1.4.4; old 1.4.5 questions retired.'],
    ['docs/mock-bank/1.8.3.md', 'Maths mock bank: 1.8.3 limit of a sum', MATHS, 'Live: 55 questions, all B: twins of 2019 P2 Q5 (k√x with a rectangle figure) and 2025 P1 Q5 (k/√x between squares) plus spec 8.4 fill (other functions, unknown limit, independent of a); 2022 P1 Q4 lives in 1.6.3; old 1.8.3 questions retired.'],
    ['docs/mock-bank/1.4.2.md', 'Maths mock bank: 1.4.2 sigma notation', MATHS, 'Live: 60 questions, all B, all spec 4.3 fill (AP and GP sums in sigma form, later start values, mixed sums with Σ 1 = n, writing in sigma notation, unknown upper limit, sum to infinity); the 6 reals are twinned elsewhere; old 1.4.2 questions retired.'],
    ['docs/mock-bank/1.2.4.md', 'Maths mock bank: 1.2.4 inequalities', MATHS, 'Live: 44 questions (31 B, 13 A), all spec 2.5 fill: linear + quadratic + both in set notation, curve below a line with surds, brackets and fractions, a/x < bx + c and (x + p)/(x + q) > r by multiplying by a square; the 9 reals are twinned elsewhere; old 1.2.4 questions retired.'],
    ['docs/mock-bank/1.7.1.md', 'Maths mock bank: 1.7.1 standard functions', MATHS, 'Live: 60 questions (53 B, 7 A), all spec 7.2 fill: rational powers (the spec forms), a^(kx) with ln a, sin/cos/tan kx, e^(kx), ln x, tangents and normals, stationary point of a^x - kx; the 6 reals are twinned elsewhere; old 1.7.1 questions retired.'],
    ['docs/mock-bank/1.3.3.md', 'Maths mock bank: 1.3.3 parametric modelling', MATHS, 'Live: 42 questions (37 B, 5 A), all spec 3.4 fill: constant velocity (spec example), ball paths, hill profiles, lake edges, big wheels; 2024 P2 Q10 is twinned in 1.3.2/1.7.4; old 1.3.3 questions retired.'],
    ['docs/mock-bank/1.2.3.md', 'Maths mock bank: 1.2.3 simultaneous equations', MATHS, 'Live: 62 questions (59 B, 3 A), all spec 2.4 fill: line and quadratic with AB as a surd, the spec\'s linear and second-degree pair, line and circle, tangency by the discriminant, perimeter and area contexts; no real question to twin; old 1.2.3 questions retired.'],
    ['docs/mock-bank/1.10.1.md', 'Maths mock bank: 1.10.1 magnitude and direction', MATHS, 'Live: 74 questions (70 B, 4 A), all spec 10.2 fill: magnitude/direction to components and back, bearings, unit vectors and parallel vectors of a given magnitude, unknowns from a magnitude, |a + λb|; the four reals live in 1.10.3, 1.10.4 and 1.5.0; old 1.10.1 questions retired.'],
    ['docs/mock-bank/1.5.2.md', 'Maths mock bank: 1.5.2 trig graphs and exact values', MATHS, 'Live: 76 questions (74 B, 2 A), all spec 5.3 fill: shifted sin and cos graphs, tan asymptotes and period, exact values in multiples of π/6 and π/4, symmetries in terms of p, constants from turning points, transformations; the two reals live in 1.4.4 and 1.5.6; old 1.5.2 questions retired.'],
    ['docs/mock-bank/1.6.0.md', 'Maths mock bank: 1.6.0 exponential functions', MATHS, 'Live: 58 questions, all B, spec 6.1-6.3 fill: Ae^(kx+b)+c graphs (intercepts, asymptote, range), y = ab^x through two points, gradient of e^(kx), rate proportional to N, e^(ax+b) = p and ln(ax+b) = q, quadratics in e^x; 2022 P2 Q2 lives in 1.6.4; old 1.6.0 questions retired.'],
    ['docs/mock-bank/1.3.0.md', 'Maths mock bank: 1.3.0 straight lines', MATHS, 'Live: 50 questions, all B, spec 3.1 fill: line through two points as ax + by + c = 0, perpendiculars, perpendicular bisectors, two-line triangles, right angles and rectangles, straight line models (Celsius-Fahrenheit etc.); the six reals live in 1.3.1, 1.2.2, 1.7.4, 1.5.1, 1.2.10; old 1.3.0 questions retired.'],
    ['docs/mock-bank/1.5.4.md', 'Maths mock bank: 1.5.4 identities', MATHS, 'Live: 56 questions (51 B, 5 A), all spec 5.5 fill (never examined alone): exact ratios from one ratio and the quadrant, sec²/cosec² quadratics, sin² with cos (a root rejected), show-that then solve; old 1.5.4 questions retired.'],
    ['docs/mock-bank/1.2.0.md', 'Maths mock bank: 1.2.0 indices', MATHS, 'Live: 58 questions, all B, spec 2.1 fill (never examined alone): ax^p + bx^q then a gradient, y = a^x substitutions to a quadratic, same-base equations, simultaneous index equations, show p^(px + q) then solve; old 1.2.0 questions retired.'],
    ['docs/mock-bank/1.2.1.md', 'Maths mock bank: 1.2.1 surds', MATHS, 'Live: 60 questions, all B, spec 2.2 fill (never examined alone): rationalising to p + q√c, surd-coefficient equations, rectangles and triangles with surd sides, (a + b√c)^2 = given, x = p + √q; old 1.2.1 questions retired.'],
    ['docs/mock-bank/1.6.2.md', 'Maths mock bank: 1.6.2 logarithms', MATHS, 'Live: 52 questions, all B, spec 6.3 fill (never examined alone): exact log values, index-form equations, ln(ax + b) + c graphs, inverses of e^(ax) + b and ln(ax + b); old 1.6.2 questions retired.'],
    ['docs/mock-bank/1.5.3.md', 'Maths mock bank: 1.5.3 reciprocal and inverse trig', MATHS, 'Live: 55 questions (52 B, 3 A), spec 5.4 fill (never examined alone): exact sec/cosec/cot and arc values, ranges, reciprocal equations, sec/cosec graphs, arc equations, tan(arcsin x)-type compositions, θ = arctan(p/q); old 1.5.3 questions retired.'],
    ['docs/mock-bank/1.4.0.md', 'Maths mock bank: 1.4.0 binomial expansion', MATHS, 'Live: 50 questions (42 B, 8 A), spec 4.1 fill for positive integer n: four terms and an estimate, unknown from a coefficient, (p + qx)(a + bx)^n, term independent of x, n and p from two coefficients; old 1.4.0 questions retired.'],
    ['docs/mock-bank/1.10.0.md', 'Maths mock bank: 1.10.0 vectors in 2D and 3D', MATHS, 'Live: 44 questions, all B, spec 10.1/10.3 fill: 3D combinations and magnitudes, pa + qb = given vector, parallel vectors with unknown components, a + λb with a zero component, 2D resultant and parallel vectors of given magnitude; old 1.10.0 questions retired.'],
    ['docs/mock-bank/1.10.2.md', 'Maths mock bank: 1.10.2 vector operations', MATHS, 'Live: 49 questions (41 B, 8 A), spec 10.3/10.5 fill: |a + λb| = √N, ratio points in triangle OAB, show C lies on AB, non-parallel a and b (parallel combinations, equating coefficients), lines meeting at X; old 1.10.2 questions retired.'],
    ['docs/mock-bank/1.9.4.md', 'Maths mock bank: 1.9.4 numerical methods in context', MATHS, 'Live: 47 questions (23 B, 24 A), spec 9.4/9.5 fill: drug model with Newton-Raphson, two populations by iteration, trapezium distance from a velocity table, profit maximum by iteration; old 1.9.4 questions retired.'],
    ['docs/mock-bank/1.1.0.md', 'Maths mock bank: 1.1.0 methods of proof', MATHS, 'Live (23 Dec): 113 questions (51 B, 59 A, 3 A*), 9 real shapes twinned incl. 2026 P1 Q15 student start, plus counter examples and deductions; old 1.1.0 questions retired. Not on the Feb mock.'],
    ['docs/mock-bank/1.7.5.md', 'Maths mock bank: 1.7.5 constructing differential equations', MATHS, 'Live (23 Dec): 77 questions (26 B, 44 A, 7 A*), 6 forming-led reals twinned whole (mint, balloons, tanks) plus spec 7.6 forming; old 1.7.5 questions retired. Not on the Feb mock.'],
    ['docs/mock-bank/1.8.6.md', 'Maths mock bank: 1.8.6 differential equations', MATHS, 'Live (23 Dec): 78 questions (30 B, 25 A, 23 A*), 5 solving-led reals twinned (coaster, tree, delay, logistic, lake) plus separable particular solutions and cooling; old 1.8.6 questions retired. Not on the Feb mock.'],
    ['docs/mock-bank/1.8.0.md', 'Maths mock bank: 1.8.0 fundamental theorem', MATHS, 'Live (23 Dec): 61 questions (40 B, 21 A, capped at A), differentiate then hence integrate (chain, product, trig, ln); old 1.8.0 questions retired.'],
    ['docs/mock-bank/spec-fill.md', 'Maths mock bank: spec fill for live topics', MATHS, 'Live: 103 Edexcel-style questions (22 Dec) for spec bullets the twins missed: a/x^2 graphs, sec/cosec/cot derivatives, cones, f\'/f, reverse chain, normals, division, circumcircles, GP proof, ambiguous sine rule, two-curve areas.'],
    ['docs/maths-spec.md', 'Edexcel 9MA0 Pure specification map', MATHS, 'Every Pure spec point (1.1 to 10.5) mapped to its Arete topic, off-spec list, and the spec check of the live mock topics.'],
    ['docs/pure-pilot-diff-trig.md', 'Pure pilot 2: differentiation and trig', MATHS, 'Eleven pilot twins (6 differentiation, 5 trig) written to the golden guide v2, figures only where the real question has one.'],
    ['docs/edexcel-replication.md', 'Edexcel replication guide', MATHS, 'Master guide: paper structure, command words, mark scheme conventions, AO table, rank bands, checklist. Read first.'],
    ['docs/exam-style.md', 'Edexcel exam style for Maths questions', MATHS, 'How a real 9MA0 question is worded and laid out.'],
    ['docs/exam-style-papers.md', 'Edexcel pure papers: style notes', MATHS, 'Style notes taken from the real pure papers.'],
    ['docs/mark-schemes.md', 'Maths mark scheme standard', MATHS, 'How every M1, dM1, A1 and B1 row must be written.'],
    ['docs/maths-examiner-reports.md', 'Edexcel Maths examiner reports: where marks are lost', MATHS, 'From 10 Pearson examiner reports (P1 2019 with mean marks, Nov 2021, 2022, 2023, 2024, 2025; P2 2023, 2024, 2025 modified; Stats 2023): lessons that repeat, hardest topics, lost marks question by question. Read before teaching or marking.'],
    ['docs/difficulty-calibration.md', 'Maths difficulty calibration check (17 Dec 2026)', MATHS, 'Rank scale check against 10 real papers, Madas stars and examiner reports; templates rated too high or too low.'],
    ['docs/maths-grade-boundaries.md', 'Edexcel Maths grade boundaries (2018 to 2026)', MATHS, '9MA0 A* to E boundaries for every series, and what they mean for B, A and A* marks.'],
    [P + '2018-p1.md', 'Edexcel 2018 Paper 1', MATHS, 'June 2018 Paper 1, question by question, with the real mark scheme.'],
    [P + '2018-p2.md', 'Edexcel 2018 Paper 2', MATHS, 'June 2018 Paper 2, question by question, with the real mark scheme.'],
    [P + '2019-p1.md', 'Edexcel 2019 Paper 1', MATHS, 'June 2019 Paper 1, question by question, with the real mark scheme.'],
    [P + '2019-p2.md', 'Edexcel 2019 Paper 2', MATHS, 'June 2019 Paper 2, question by question.'],
    [P + '2020-nov-p1.md', 'Edexcel November 2020 Paper 1', MATHS, 'November 2020 Paper 1 (another school\'s mid-year mock), question by question.'],
    [P + '2021-nov-p1.md', 'Edexcel November 2021 Paper 1', MATHS, 'November 2021 Paper 1, with the real mark scheme and examiner report.'],
    [P + '2021-nov-p2.md', 'Edexcel November 2021 Paper 2', MATHS, 'November 2021 Paper 2, rebuilt from its real mark scheme.'],
    [P + '2022-p1.md', 'Edexcel 2022 Paper 1', MATHS, 'June 2022 Paper 1, question by question.'],
    [P + '2022-p2.md', 'Edexcel 2022 Paper 2', MATHS, 'June 2022 Paper 2, question by question.'],
    [P + '2023-p1.md', 'Edexcel 2023 Paper 1', MATHS, 'June 2023 Paper 1, with the real mark scheme.'],
    [P + '2023-p2.md', 'Edexcel 2023 Paper 2', MATHS, 'June 2023 Paper 2, with the real mark scheme.'],
    [P + '2024-p1.md', 'Edexcel 2024 Paper 1', MATHS, 'June 2024 Paper 1, question by question.'],
    [P + '2024-p2.md', 'Edexcel 2024 Paper 2', MATHS, 'June 2024 Paper 2, with the real mark scheme.'],
    [P + '2025-p1.md', 'Edexcel 2025 Paper 1', MATHS, 'June 2025 Paper 1, question by question.'],
    [P + '2025-p2.md', 'Edexcel 2025 Paper 2', MATHS, 'June 2025 Paper 2, with the real mark scheme.'],
    [P + '2026-p1.md', 'Edexcel 2026 Paper 1', MATHS, 'June 2026 Paper 1: every question described with answers (from the question paper, no mark scheme).'],
    [P + '2026-p2.md', 'Edexcel 2026 Paper 2', MATHS, 'June 2026 Paper 2 Q2 to Q15: every question described with answers (from the question paper, no mark scheme).'],
    ['docs/paper3-guide.md', 'Edexcel Paper 3 guide: Statistics and Mechanics', MATHS, 'What Paper 3 looks like, how often each topic comes up, how high each goes, wording, mark scheme rules and where students lose marks. From every real Paper 3, 2018 to 2025. Read before any question on a 2.x or 3.x topic.'],
    [P + 'paper3-statistics.md', 'Edexcel Paper 3 Statistics, 2018 to 2025', MATHS, 'Every real 9MA0/31 question: marks, topic, shape and rank.'],
    [P + 'paper3-mechanics.md', 'Edexcel Paper 3 Mechanics, 2018 to 2025', MATHS, 'Every real 9MA0/32 question: marks, topic, shape and rank.'],
    ['docs/mock-bank/grade-fill.md', 'Maths mock bank: grade fill', MATHS, 'Live: 694 Pure questions in 139 kinds (26 Dec 2026) so every topic has questions at each grade it reaches, and which topics stop at B or A.'],
    ['docs/mock-bank/paper3-fill.md', 'Paper 3 questions written for the bank', MATHS, 'Every kind of Statistics and Mechanics question written from the real Paper 3s, by topic and grade.'],
    [P + 'madasmaths-mp1.md', 'MadasMaths MP1 practice papers', MATHS, 'IYGB MP1 papers A, B, E, H, J and R.'],
    [P + 'madas-topic-books.md', 'MadasMaths topic books: stars to ranks', MATHS, 'Six Madas topic books (integration, trig, exp and logs, transformations, binomial, differentiation): question shapes by star and what each star means on the B/A/A*/S scale.'],
    ['docs/maths-stretch.md', 'Maths stretch set: harder than A*', MATHS, 'The separate set of Pure questions above A*: where it lives, why it never touches ratings or papers, the level, how each answer is checked, how to add one.'],
    ['docs/brampton-mocks.md', 'Brampton Manor A2 Pure mocks 2021 to 2025 (stretch, not calibration)', MATHS + ' #brampton', 'Leith\'s school\'s own Feb/Mar Pure mocks, question by question: where each paper comes from (Pearson shadow papers, IAL, school-written), marks by rank per paper (2024 and 2025 are well above real level), what makes them harder, and the guess that each mock follows the previous June\'s papers. Never use for Edexcel calibration.'],
    [P + 'school-oct-2026.md', 'School Maths test October 2026', MATHS, 'Leith\'s school Year 2 test, October 2026.'],
    [P + 'school-nov-2026.md', 'School Maths test November 2026', MATHS, 'Leith\'s school Year 2 test, November 2026.'],
    ['docs/dec-assessment-2026.md', 'School Maths assessment 10 December 2026', MATHS, 'The 10 Dec 2026 school assessment: question shapes.'],
    ['docs/maths-cards.md', 'Maths flashcards: formulas to memorise', MATHS, 'The 51 Maths formula decks (199 cards, 23 Dec 2026): what is carded, what the formulae booklet gives so is left out, and how to change a card.'],
  ],
  cs: [
    ['docs/cs-replication.md', 'Eduqas CS Component 1 replication guide', CS, 'Master guide for Component 1 (programming and system development). Read first.'],
    ['docs/cs-c2-replication.md', 'Eduqas CS Component 2 replication guide', CS, 'Master guide for Component 2 (the February 2027 mock paper). Read first.'],
    ['docs/cs-bank.md', 'Comp Sci question bank: how it is made', CS, 'The built-in Eduqas-style CS pack (packs-cs.js): what twin means (whole spec covered, not every past question), the 5 papers kept unseen for timed practice, how SQL and binary answers are machine checked, and what each topic holds.'],
    ['docs/cs-card-coverage.md', 'Comp Sci cards: which card covers each spec line', CS, 'Every line of the Eduqas spec and the cards that cover it. Keep it in step with the cards.'],
    ['docs/cs-c2-cards.md', 'Comp Sci Component 2 flashcards format', CS, 'How the Component 2 flashcards are written (exam cards, method cards, essay plans) and which decks exist.'],
    ...['2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025'].map((y) => [P + 'cs/' + y + '.md', 'Eduqas CS ' + (y === '2020' || y === '2021' ? 'October ' : 'June ') + y + ' Component 1', CS, 'Component 1 paper, question by question, with the real mark scheme.']),
    ...['2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025'].map((y) => [P + 'cs/c2-' + y + '.md', 'Eduqas CS ' + (y === '2020' || y === '2021' ? 'October ' : 'June ') + y + ' Component 2', CS, 'Component 2 paper with the real mark scheme.']),
    ['docs/cs-examiner-reports.md', 'Eduqas CS examiner reports: how to teach and mark', CS, 'From 8 Eduqas examiner reports (2017 to 2026): where marks are lost in each component, facility figures, what earns full marks, and the June 2026 question list. Read before teaching or marking.'],
    ['docs/cs-grade-boundaries.md', 'Eduqas CS grade boundaries (2017 to 2026)', CS, 'Whole-qualification total boundaries A* to E for every June series, and what they mean per paper (assumed out of 500).'],
    [P + 'cs/sam-c1.md', 'Eduqas CS specimen Component 1', CS, 'The specimen (SAM) Component 1 paper with its scheme: tree as 2D array, codes of conduct, IDE tools, matrix Big O.'],
    [P + 'cs/sam-c2.md', 'Eduqas CS specimen Component 2', CS, 'The specimen (SAM) Component 2 paper with its scheme: sign and magnitude, XOR trace, 8 part SQL, mid-square hash.'],
    [P + 'cs/school-2a-homework.md', 'School CS 2A homework weeks 7 and 11', CS, 'Leith\'s school CS homework: parallel processing, storage, internet, safety-critical systems, with worked answers.'],
  ],
  econ: [
    ['docs/econ-replication.md', 'AQA Economics replication guide', ECON, 'Master guide: paper formats, command words, level grids, topic frequency, MCQ design. Read first.'],
    ['docs/econ-bank.md', 'Economics question bank: standard, ranks and review log', ECON, 'The built-in AQA pack (packs-econ.js): the writing standard, how each rank is earned, what every topic holds, the 9, 15 and 25-markers at every rank, and what reviews found. Read before writing or changing any Economics question.'],
    ['docs/econ-spec.md', 'AQA Economics specification mapped to Areté topics', ECON, 'Every 7136 spec point paraphrased, mapped to the Areté topic and the real questions that tested it, what is never required, AO weightings, and the spec points no paper has tested yet. Read second, before writing any Economics question.'],
    ['docs/econ-cards.md', 'Economics flashcards: format and decks', ECON, 'The 19 Economics decks (354 cards, 23 Dec 2026): the card rule, card types, twin tags, essay plans, diagrams, pace (about 10 new a day, mock decks first) and how to change a card.'],
    ['docs/econ-mock-sample.md', 'Economics mock sample: the minimum standard', ECON, 'The approved revision 2 sample (micro context + macro essay pair): Leith set its level as the MINIMUM for every Economics question.'],
    ['docs/econ-forecast-2026.md', 'AQA Economics June 2026 forecast (locked 25 Dec 2026)', ECON, 'Blind predictions for June 2026 Papers 1 and 2, the back-test, and how to score them when the real papers arrive. Never edit it, and do not use it to drop topics.'],
    ['docs/econ-examiner-reports.md', 'AQA Economics examiner reports: how to teach and mark', ECON, 'From 14 AQA examiner reports: habits that move answers up a level, Level 4 and 5 evaluation, misconceptions by topic, diagram rules, what each question type rewards. Read before teaching any topic.'],
    ...[['p1-2020-nov', 'November 2020 Paper 1'], ['p1-2022', 'June 2022 Paper 1'], ['p1-2023', 'June 2023 Paper 1'], ['p1-2024', 'June 2024 Paper 1'], ['p1-2025', 'June 2025 Paper 1'],
      ['p2-2020-nov', 'November 2020 Paper 2'], ['p2-2022', 'June 2022 Paper 2'], ['p2-2023', 'June 2023 Paper 2'], ['p2-2024', 'June 2024 Paper 2'], ['p2-2025', 'June 2025 Paper 2'],
      ['p3-2020-nov', 'November 2020 Paper 3'], ['p3-2022', 'June 2022 Paper 3'], ['p3-2023', 'June 2023 Paper 3'], ['p3-2025', 'June 2025 Paper 3']]
      .map(([f, t]) => [P + 'econ/report-' + f + '.md', 'AQA Economics examiner report ' + t, ECON, 'What candidates got wrong and what top answers did, question by question.']),
    ...[['p1-2018', 'June 2018 Paper 1'], ['p1-2019', 'June 2019 Paper 1'], ['p1-2021-nov', 'November 2021 Paper 1'], ['p1-2022', 'June 2022 Paper 1'], ['p1-2023', 'June 2023 Paper 1'], ['p1-2024', 'June 2024 Paper 1'],
      ['p2-2019', 'June 2019 Paper 2'], ['p2-2021-nov', 'November 2021 Paper 2'], ['p2-2022', 'June 2022 Paper 2'], ['p2-2023', 'June 2023 Paper 2'], ['p2-2024', 'June 2024 Paper 2'], ['p2-2025', 'June 2025 Paper 2'],
      ['p3-2021-nov', 'November 2021 Paper 3'], ['p3-2022', 'June 2022 Paper 3'], ['p3-2023', 'June 2023 Paper 3'], ['p3-2025', 'June 2025 Paper 3']]
      .map(([f, t]) => [P + 'econ/' + f + '.md', 'AQA Economics ' + t, ECON, t.replace(/.*Paper 1/, 'Markets and market failure').replace(/.*Paper 2/, 'National and international economy').replace(/.*Paper 3/, 'Economic principles and issues') + ', question by question.']),
  ],
  app: [
    ['docs/exam-sheet.md', 'Exam sheet: how Maths and Economics papers are laid out', APP, 'How papers look in Areté: the Edexcel sheet for Maths and the AQA sheet for Economics (numbering, marks, extracts, multiple choice, cover, print).'],
    ['docs/claude-identity.md', 'Claude identity chip (read this first)', '#core #claude #identity', 'WHO YOU ARE: any Claude on any account reads this first. Role, who Leith is, every standing rule, how to work through the connector.'],
    ['docs/claude-claims.md', 'Claim board: how Claudes share the bank', '#core #claude #claim', 'How several Claude accounts split the bank without overlapping: Claim and Done notes, standing claims, open areas.'],
    ['docs/v4.md', 'Areté V4 look: pages, today bar and daily grade', APP, 'The live app since 23 Dec 2026: every page and what it replaced, the today bar, how each day is graded, writing on papers.'],
    ['docs/lessons.md', 'How to send a lesson to Areté', APP, 'Read this before turning a teacher\'s PDF or OneNote lesson into an Areté lesson: the rules, the JSON format and how to send it.'],
    ['docs/topic-papers.md', 'Areté topic papers and S papers', APP, 'How topic papers are built for each grade, including S papers made of A* questions.'],
    ['docs/card-fixes.md', 'How to fix a card in Areté', '#core ' + APP, 'Read this when Leith says "fix my cards": where the list is, how to fix a flashcard and how to send it back.'],
    ['docs/play-card-format.md', 'Card format: cards you play', APP, 'Every kind of question a flashcard can be, with its fields and how it is marked.'],
    ['docs/play-cards.md', 'Cards you play: how they work and how to change them', APP, 'The live flashcards in all three subjects: levels, how progress is kept, where the cards are and how to build them.'],
    ['docs/card-ratings.md', 'How cards count towards ratings', APP, 'How playing cards moves a topic and subject rating, and its limits.'],
    ['docs/unseen-papers.md', 'Unseen papers: how they work (no spoilers)', APP, 'How whole unseen papers are kept, sat, marked and added. Never show or describe one to Leith.'],
    ['docs/question-format.md', 'Question format: writing maths in questions', APP, 'How to write maths as plain text in questions and mark schemes (powers, fractions, integrals, roots), so the app draws it.'],
    ['docs/revise.md', 'Areté: how Revise and Today decide each day', APP, 'What is picked each day and why, up to the last exam on 16 June 2027, and the check to run after changing it (26 Dec 2026).'],
    ['docs/flashcards.md', 'Areté flashcards: decks, format and add_cards', APP, 'How the Cards page works, card types, and how to send cards through the connector.'],
    ['docs/sources.md', 'Sources: every resource and what is missing', APP, 'Every paper and resource Leith has sent, where its breakdown lives, and what is still missing.'],
    ['docs/topic-grades.md', 'Areté topic grades and ranks', APP, 'How topic grades B, A, A* and S are won, kept and lost.'],
    ['docs/question-styles.md', 'Areté skill and exam style questions', APP, 'Skill drills versus exam style questions and the rating-based mix.'],
    ['docs/test-area.md', 'Areté Test area and mocks', APP, 'The Test area, the February 2027 mocks and their topics.'],
  ],
};

const HUBS = {
  maths: ['Maths exam knowledge (start here)', '#core #maths', 'Maths: Edexcel A level 9MA0. Target A*. February mock Wed 10 Feb 2027 (Pure, Paper 1 style, 100 marks). Real exams from May 2027.'],
  cs: ['Computer Science exam knowledge (start here)', '#core #cs', 'Computer Science: Eduqas A level (A500U10-1 Component 1, A500U20-1 Component 2). Target A*. February mock Thu 11 Feb 2027 is Component 2.'],
  econ: ['Economics exam knowledge (start here)', '#core #econ', 'Economics: AQA A level 7136 (Papers 1, 2 and 3). Target A*. February mock: Tue 9 Feb 2027 in the app, but likely Thu 11 Feb (not confirmed). When teaching Economics, read [[AQA Economics examiner reports: how to teach and mark]] first: it lists the mistakes real candidates make on each topic and what earns Level 4 and 5.'],
};
const APP_HUB = 'Claude knowledge index';
const LEDGER = 'Areté bank ledger: built-in questions by topic';

const notes = [];
const read = (f) => readFileSync(f, 'utf8').replace(/\r\n/g, '\n').trim();
for (const [subject, list] of Object.entries(FILES)) {
  for (const [file, title, tags] of list) {
    const hub = subject === 'app' ? APP_HUB : HUBS[subject][0];
    notes.push({ title, body: tags + '\n\nFrom `' + file + '` in the Areté repo. Areté refreshes this note when the repo changes, so add corrections to the repo file or a new note, not here. Back to [[' + hub + ']].\n\n' + read(file) + '\n' });
  }
}
const listOf = (list) => list.map(([, title, , what]) => '- [[' + title + ']]: ' + what).join('\n');
const howTo = 'Any Claude, on any account: read [[Claude identity chip (read this first)]] before anything else. Every note below is in the Brain. With the Areté connector, call read_notes with the exact title. Read the guide before writing or marking questions, and the paper notes for the real questions you are twinning. Name the real question in "source" (for example "2022 P1 Q8", "2023 C2 Q8" or "AQA 2023 P1 Q07"). Leith wants a 99% replica of the real board style. If a resource is missing, ask him for it instead of guessing.';
for (const [subject, [title, tags, intro]] of Object.entries(HUBS)) {
  notes.push({ title, body: tags + '\n\n# ' + title + '\n\n' + intro + '\n\n' + howTo + '\n\n## Notes\n' + listOf(FILES[subject]) + '\n\nMore: [[' + APP_HUB + ']].\n' });
}
notes.push({ title: APP_HUB, body: APP + '\n\n# ' + APP_HUB + '\n\nEverything Claude has gathered about Leith\'s three exams, built from the Areté repo. Any Claude, on any account: read [[Claude identity chip (read this first)]] first, then [[Claim board: how Claudes share the bank]] and [[' + LEDGER + ']]. Then the subject hub.\n\n- [[' + HUBS.maths[0] + ']]\n- [[' + HUBS.cs[0] + ']]\n- [[' + HUBS.econ[0] + ']]\n\n## Areté and resources\n' + listOf(FILES.app) + '\n' });

// Ledger of the built-in packs. The connector can't see packs, so other Claudes need this to know what exists.
{
  const packs = {};
  for (const f of readdirSync('.').filter((x) => /^packs-.*\.js$/.test(x)).sort()) {
    const src = read(f), m = src.match(/A\.SEEDS\.packs\["([^"]+)"\] = (\[[\s\S]*\]);/);
    if (m) packs[m[1]] = JSON.parse(m[2]);
  }
  const KIND = { 'maths-mock': '1:1 Edexcel rebuild', 'maths-drills': 'easy skill drills', cs: '1:1 Eduqas', econ: 'AQA topic bank', 'econ-mock': 'February mock options', 'maths-pure': 'old generated', 'maths-stats': '1:1 Paper 3 and older drills', 'maths-mech': '1:1 Paper 3 and older drills' };
  const rank = (r) => (r < 1550 ? 'below B' : r < 1700 ? 'B' : r < 1900 ? 'A' : 'A*');
  const rows = {};
  for (const [name, list] of Object.entries(packs)) for (const q of list) {
    const key = q.subject + '|' + q.topic + '|' + name, o = rows[key] = rows[key] || { subject: q.subject, topic: q.topic, kind: KIND[name] || name, n: 0, 'below B': 0, B: 0, A: 0, 'A*': 0 };
    o.n++; o[rank(Number(q.difficulty) || 1500)]++;
  }
  const order = (t) => t.replace(/^(\d+)\.(\d+)\.(\d+)/, (_, a, b, c) => [a, b, c].map((x) => x.padStart(3, '0')).join('.'));
  const table = (subject) => '| Topic | Pack | Total | Below B | B | A | A* |\n| --- | --- | --- | --- | --- | --- | --- |\n' +
    Object.values(rows).filter((o) => o.subject === subject).sort((a, b) => order(a.topic) < order(b.topic) ? -1 : order(a.topic) > order(b.topic) ? 1 : a.kind < b.kind ? -1 : 1)
      .map((o) => '| ' + o.topic + ' | ' + o.kind + ' | ' + o.n + ' | ' + o['below B'] + ' | ' + o.B + ' | ' + o.A + ' | ' + o['A*'] + ' |').join('\n');
  const sandbox = { window: {} };
  runInNewContext(read('maths-stretch.js'), sandbox);
  const stretchQs = sandbox.window.ARETE_STRETCH.topics.flatMap((t) => t.questions);
  const stretch = { count: stretchQs.length, marks: stretchQs.reduce((a, q) => a + q.marks, 0) };
  const total = (k) => (packs[k] || []).length;
  notes.push({ title: LEDGER, body: '#core #claude #claim\n\n# ' + LEDGER + '\n\nBuilt from the packs in the Areté repo, so it is up to date with every release. **The connector can\'t see these questions:** arete_overview, bank_summary and read_questions count only questions saved through the connector, so a topic showing 0 there may already be full. Check this table before claiming a topic, and see [[Claim board: how Claudes share the bank]]. Back to [[Claude identity chip (read this first)]].\n\n' +
    'Totals: Maths Pure 1:1 rebuild ' + total('maths-mock') + ', Comp Sci ' + total('cs') + ', Economics ' + total('econ') + ' plus ' + total('econ-mock') + ' February mock options, easy Pure drills ' + total('maths-drills') + ' (1 to 3 marks, all below B, never in papers or Qualifying), older generated Maths packs ' + (total('maths-pure') + total('maths-stats') + total('maths-mech')) + ' (Pure ' + total('maths-pure') + ', Statistics ' + total('maths-stats') + ', Mechanics ' + total('maths-mech') + '). "Old generated" questions are template drills from early December 2026, mostly below B and not 1:1 Edexcel. All of Pure has been rebuilt. In Statistics and Mechanics, everything at B or above written since 26 Dec 2026 is 1:1 from the real Paper 3s; the older ones are drills, mostly below B. Ranks: B 1550 to 1699, A 1700 to 1899, A* 1900 and up.\n\n' +
    '## Maths\n' + table('maths') + '\n\n## Computer Science\n' + table('cs') + '\n\n## Economics\nThe February mock options are whole 40-mark contexts and essay pairs. See [[Economics question bank: standard, ranks and review log]].\n\n' + table('econ') + '\n\n## Maths stretch set (not in the totals)\n' + stretch.count + ' Pure questions, ' + stretch.marks + ' marks, all S (harder than A*), kept out of ratings and normal papers. See [[Maths stretch set: harder than A*]].\n' });
}

const v = createHash('sha256').update(JSON.stringify(notes)).digest('hex').slice(0, 12);
writeFileSync('brain-knowledge.json', JSON.stringify({ v, notes }) + '\n');
console.log('brain-knowledge.json: ' + notes.length + ' notes, version ' + v + ', ' + Math.round(JSON.stringify(notes).length / 1024) + ' KB');

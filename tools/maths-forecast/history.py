"""Which topics each past Edexcel 9MA0 Pure paper set, question by question. Nothing here comes from June 2026.

Counted from docs/papers/*.md by Claude on 25 December 2026. A topic counts when at least one part of a
question mainly tests it. Listing several topics for one question means different parts, or one part that
needs both. November 2020 Paper 2 is not held.
"""
TOPICS = {
    'proof': 'Proof (contradiction, exhaustion, deduction, counter-example)',
    'indices': 'Index laws or surds as the main skill',
    'quadratics': 'Completing the square or the discriminant',
    'inequalities': 'Inequalities or set notation as a main skill (including regions)',
    'polynomials': 'Factor theorem, factorising or solving a cubic',
    'partial-fractions': 'Partial fractions, including integrating them',
    'modulus': 'Modulus graphs, equations or inequalities',
    'curve-sketching': 'Sketching a curve, or its equation from a sketch (not modulus)',
    'functions': 'Composite and inverse functions, domain and range',
    'transformations': 'Transformations of graphs or points',
    'algebraic-model': 'Modelling with a linear, quadratic or power formula',
    'simultaneous': 'Simultaneous equations or straight lines as the main topic',
    'circles': 'Circles in coordinates',
    'parametric': 'Parametric equations (converting, gradient, area)',
    'binomial': 'Binomial expansion',
    'recurrence': 'Recurrence relations, periodic sequences or sigma sums',
    'arithmetic': 'Arithmetic sequences and series',
    'geometric': 'Geometric sequences and series',
    'sectors': 'Sectors, radians, sine and cosine rules',
    'small-angles': 'Small angle approximations',
    'trig-identity': 'Proving or showing a trig identity or rearrangement',
    'trig-equation': 'Solving a trig equation',
    'harmonic': 'Harmonic form, R cos or R sin',
    'trig-model': 'A sine or cosine model in context',
    'exp-model': 'An exponential model in context',
    'logs': 'Laws of logs, or solving with logs, with no context',
    'log-graphs': 'Straight-line log graphs (y = ab^x or y = ax^n)',
    'first-principles': 'Differentiation from first principles',
    'curve-calculus': 'Tangents, normals, stationary points, concavity, increasing or decreasing',
    'optimisation': 'Maximum or minimum of a shape in context',
    'diff-rules': 'Chain, product or quotient rule',
    'implicit': 'Implicit differentiation, or dy/dx from x = f(y)',
    'diff-equations': 'Differential equations or connected rates',
    'standard-integrals': 'Integrating standard functions, not an area',
    'area': 'Area by integration',
    'by-parts': 'Integration by parts',
    'substitution': 'Integration by substitution',
    'limit-of-sum': 'Integration as the limit of a sum',
    'trapezium': 'Trapezium rule',
    'roots': 'Change of sign or iteration x_(n+1) = g(x_n)',
    'newton-raphson': 'Newton-Raphson',
    'vectors': 'Vectors',
}
# One string per paper, one entry per question, in order.
_RAW = {
    ('P1', 2018): 'small-angles|curve-calculus|sectors|roots|diff-rules|circles|standard-integrals|trig-model|implicit|diff-equations|binomial|exp-model|substitution|parametric quadratics',
    ('P1', 2019): 'polynomials|small-angles roots|diff-rules|binomial|quadratics transformations functions|trig-equation|exp-model|area|logs|proof modulus|geometric|diff-rules modulus|curve-sketching partial-fractions area|implicit small-angles',
    ('P1', 2020): 'binomial|logs|vectors|functions|arithmetic geometric|harmonic trig-model|inequalities quadratics|exp-model|diff-rules curve-calculus functions|substitution partial-fractions|circles sectors|trig-identity trig-equation|recurrence|diff-equations|implicit curve-calculus|proof',
    ('P1', 2021): 'polynomials|quadratics|recurrence|diff-rules roots|geometric|vectors|circles quadratics|exp-model|partial-fractions binomial|trig-identity trig-equation|trapezium by-parts|algebraic-model|parametric|diff-rules|proof',
    ('P1', 2022): 'transformations|polynomials|circles|limit-of-sum|algebraic-model|curve-sketching inequalities|proof|diff-rules roots|vectors|exp-model|polynomials|by-parts|arithmetic|trig-identity trig-equation|optimisation sectors|parametric area',
    ('P1', 2023): 'standard-integrals|polynomials|vectors|small-angles|trapezium|logs|functions|sectors|geometric|circles quadratics|log-graphs|first-principles|algebraic-model trig-model|proof|diff-rules roots',
    ('P1', 2024): 'polynomials|binomial|roots newton-raphson|first-principles|diff-rules curve-calculus inequalities|modulus|diff-equations|functions|geometric indices|curve-calculus area|sectors|harmonic trig-model|substitution|diff-equations|proof quadratics',
    ('P1', 2025): 'transformations|circles|arithmetic|polynomials quadratics|limit-of-sum|algebraic-model|curve-sketching inequalities|proof|diff-rules roots|vectors|exp-model|polynomials|substitution|trig-identity trig-equation|optimisation sectors|substitution area',
    ('P2', 2018): 'functions|vectors|proof modulus|recurrence arithmetic geometric|newton-raphson|polynomials|trig-equation harmonic|algebraic-model|first-principles|diff-equations|partial-fractions curve-calculus|trig-identity trig-equation|by-parts area curve-calculus|exp-model diff-rules',
    ('P2', 2019): 'indices|trapezium|sectors|parametric|limit-of-sum|functions|algebraic-model|geometric logs recurrence|log-graphs|vectors|implicit roots|trig-identity trig-equation|optimisation|substitution diff-equations',
    ('P2', 2021): 'arithmetic|functions|logs|small-angles|curve-calculus|sectors|curve-calculus area|implicit|geometric|log-graphs|modulus inequalities transformations|substitution|parametric|diff-equations|harmonic trig-model',
    ('P2', 2022): 'modulus|curve-sketching logs|recurrence|first-principles|trapezium logs|curve-calculus roots newton-raphson|binomial|area|trig-model|functions|proof|diff-rules quadratics|vectors|partial-fractions diff-equations|geometric trig-equation|parametric quadratics',
    ('P2', 2023): 'curve-calculus|recurrence|logs|exp-model|curve-calculus standard-integrals|vectors|implicit|harmonic arithmetic|parametric|partial-fractions|diff-equations|modulus inequalities|binomial substitution|trig-identity trig-equation|proof',
    ('P2', 2024): 'curve-calculus|arithmetic|transformations|recurrence|small-angles|diff-rules roots|vectors|trig-identity trig-equation|algebraic-model|parametric|by-parts area|partial-fractions diff-equations|log-graphs|circles|implicit proof',
    ('P2', 2025): 'polynomials|standard-integrals|logs|sectors|parametric|small-angles|partial-fractions|curve-calculus inequalities|exp-model|diff-equations|algebraic-model|modulus functions|trig-equation|vectors|diff-rules substitution area',
}
QUESTIONS = {k: [q.split() for q in v.split('|')] for k, v in _RAW.items()}
SET = {k: {t for q in v for t in q} for k, v in QUESTIONS.items()}
assert all(t in TOPICS for s in SET.values() for t in s)

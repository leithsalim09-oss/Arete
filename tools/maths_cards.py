"""Maths formula decks for Areté (23 Dec 2026).

Only what Edexcel 9MA0 students must recall: the spec's Appendix 1 "formulae students are expected to know",
plus standard results the papers assume but the formulae booklet does not print. Anything printed in the booklet
(Mathematical Formulae and Statistical Tables, Issue 1, July 2017, section 2) is left out. Maths is written in the
plain question format (docs/question-format.md), which A.mathHtml draws on the card.

Run: python3 tools/maths_cards.py  -> cards/maths/*.csv and cards/maths/add-cards-payload.json
"""
import csv, json, os, re

D = {}
def deck(topic, *cards):
    D[topic] = list(cards)

# ---------- 1.2 Algebra and functions ----------
deck('1.2.0 Indices',
  ('a^m x a^n', 'a^(m+n)'),
  ('a^m ÷ a^n', 'a^(m-n)'),
  ('(a^m)^n', 'a^(mn)'),
  ('a^0', '1'),
  ('a^-n', '1/a^n'),
  ('a^(1/n)', 'the nth root of a'),
  ('a^(m/n)', 'the nth root of a, raised to the power m'),
)
deck('1.2.1 Surds',
  ('sqrt(ab)', 'sqrt(a) sqrt(b)'),
  ('sqrt(a/b)', 'sqrt(a)/sqrt(b)'),
  ('To rationalise 1/sqrt(a), multiply top and bottom by', 'sqrt(a)'),
  ('To rationalise 1/(a + sqrt(b)), multiply top and bottom by', 'a - sqrt(b)'),
)
deck('1.2.2 Quadratics',
  ('Roots of ax^2 + bx + c = 0', 'x = (-b +/- sqrt(b^2 - 4ac))/(2a)'),
  ('The discriminant of ax^2 + bx + c', 'b^2 - 4ac'),
  ('Two distinct real roots', 'b^2 - 4ac > 0'),
  ('One repeated root', 'b^2 - 4ac = 0'),
  ('No real roots', 'b^2 - 4ac < 0'),
  ('Real roots', 'b^2 - 4ac >= 0'),
  ('Complete the square: x^2 + bx + c', '(x + b/2)^2 - b^2/4 + c'),
  ('Turning point of y = a(x + p)^2 + q', '(-p, q)'),
)
deck('1.2.3 Simultaneous equations',
  ('A line is a tangent to a curve when the quadratic from substituting has', 'b^2 - 4ac = 0'),
  ('A line meets a curve at two points when the quadratic from substituting has', 'b^2 - 4ac > 0'),
  ('A line does not meet a curve when the quadratic from substituting has', 'b^2 - 4ac < 0'),
)
deck('1.2.4 Inequalities',
  ('(x - a)(x - b) < 0 with a < b', 'a < x < b'),
  ('(x - a)(x - b) > 0 with a < b', 'x < a or x > b'),
  ('x < a or x > b in set notation', '{x : x < a} ∪ {x : x > b}'),
  ('a < x < b in set notation', '{x : x > a} ∩ {x : x < b}'),
  ('Multiplying or dividing an inequality by a negative number', 'Reverse the inequality sign'),
  ('Boundary line of a region for < or >', 'Dotted line'),
  ('Boundary line of a region for <= or >=', 'Solid line'),
)
deck('1.2.5 Polynomials',
  ('Factor theorem: f(a) = 0', '(x - a) is a factor of f(x)'),
  ('Factor theorem: f(-b/a) = 0', '(ax + b) is a factor of f(x)'),
)
deck('1.2.6 Graphs of functions',
  ('Asymptotes of y = k/x', 'x = 0 and y = 0'),
  ('Asymptotes of y = k/x^2', 'x = 0 and y = 0'),
  ('Asymptotes of y = k/(x + a) + b', 'x = -a and y = b'),
  ('y is proportional to x', 'y = kx'),
  ('y is inversely proportional to x', 'y = k/x'),
  ('Graph of y = |f(x)| from y = f(x)', 'Reflect the parts below the x-axis in the x-axis'),
  ('Graph of y = f(|x|) from y = f(x)', 'Keep the part where x >= 0 and reflect it in the y-axis'),
  ('Solve |f(x)| = g(x)', 'Solve f(x) = g(x) and -f(x) = g(x), then reject any solution where g(x) < 0'),
)
deck('1.2.7 Composite and inverse functions',
  ('fg(x)', 'f(g(x)): apply g first'),
  ('Domain of f^-1', 'The range of f'),
  ('Range of f^-1', 'The domain of f'),
  ('Graph of y = f^-1(x) from y = f(x)', 'Reflection in the line y = x'),
  ('f has an inverse only if f is', 'One-to-one'),
)
deck('1.2.8 Transformations',
  ('y = f(x) + a', 'Translation by the vector (0, a)'),
  ('y = f(x + a)', 'Translation by the vector (-a, 0)'),
  ('y = af(x)', 'Vertical stretch, scale factor a'),
  ('y = f(ax)', 'Horizontal stretch, scale factor 1/a'),
  ('y = -f(x)', 'Reflection in the x-axis'),
  ('y = f(-x)', 'Reflection in the y-axis'),
)
deck('1.2.9 Partial fractions',
  ('Form of (px + q)/((ax + b)(cx + d))', 'A/(ax + b) + B/(cx + d)'),
  ('Form of (px^2 + qx + r)/((ax + b)(cx + d)^2)', 'A/(ax + b) + B/(cx + d) + C/(cx + d)^2'),
  ('Before partial fractions, when the degree of the numerator is at least the degree of the denominator', 'Divide first'),
)

# ---------- 1.3 Coordinate geometry ----------
deck('1.3.0 Straight lines',
  ('Line with gradient m through (x_1, y_1)', 'y - y_1 = m(x - x_1)'),
  ('Gradient through (x_1, y_1) and (x_2, y_2)', '(y_2 - y_1)/(x_2 - x_1)'),
  ('Lines with gradients m_1 and m_2 are perpendicular when', 'm_1 m_2 = -1'),
  ('Parallel lines have', 'Equal gradients'),
  ('Midpoint of (x_1, y_1) and (x_2, y_2)', '((x_1 + x_2)/2, (y_1 + y_2)/2)'),
  ('Distance between (x_1, y_1) and (x_2, y_2)', 'sqrt((x_2 - x_1)^2 + (y_2 - y_1)^2)'),
)
deck('1.3.1 Circles',
  ('Circle with centre (a, b) and radius r', '(x - a)^2 + (y - b)^2 = r^2'),
  ('The angle in a semicircle', 'A right angle'),
  ('The perpendicular from the centre to a chord', 'Bisects the chord'),
  ('A tangent and the radius at the point of contact', 'Are perpendicular'),
)

# ---------- 1.4 Sequences and series ----------
deck('1.4.1 Sequences',
  ('Increasing sequence', 'u_(n+1) > u_n for all n'),
  ('Decreasing sequence', 'u_(n+1) < u_n for all n'),
  ('Periodic sequence of order k', 'u_(n+k) = u_n for all n'),
)
deck('1.4.2 Sigma notation',
  ('Number of terms in the sum from r = a to b', 'b - a + 1'),
)
deck('1.4.3 Arithmetic series',
  ('nth term of an arithmetic sequence', 'u_n = a + (n - 1)d'),
  ('u_n from the sums S_n and S_(n-1)', 'u_n = S_n - S_(n-1)'),
)
deck('1.4.4 Geometric series',
  ('nth term of a geometric sequence', 'u_n = ar^(n-1)'),
  ('Common ratio from consecutive terms', 'r = u_(n+1)/u_n'),
)
deck('1.4.6 Binomial expansion, rational n',
  ('(a + bx)^n written to use the (1 + x)^n expansion', 'a^n(1 + bx/a)^n'),
  ('(a + bx)^n with n not a positive integer is valid for', '|x| < |a/b|'),
)

# ---------- 1.5 Trigonometry ----------
deck('1.5.0 Sine and cosine rules, radians',
  ('Sine rule', 'a/sin A = b/sin B = c/sin C'),
  ('Cosine rule for a', 'a^2 = b^2 + c^2 - 2bc cos A'),
  ('Cosine rule for angle A', 'cos A = (b^2 + c^2 - a^2)/(2bc)'),
  ('Area of a triangle with sides a, b and included angle C', '1/2 ab sin C'),
  ('Sine rule second angle: if sin B = k gives B = θ, the obtuse solution is', '180° - θ'),
  ('π radians', '180°'),
  ('Arc length, radius r, angle θ radians', 's = rθ'),
  ('Sector area, radius r, angle θ radians', 'A = 1/2 r^2 θ'),
  ('Segment area, radius r, angle θ radians', '1/2 r^2(θ - sin θ)'),
)
deck('1.5.2 Trig graphs and exact values',
  ('sin, cos and tan of π/6', 'sin = 1/2\ncos = sqrt(3)/2\ntan = 1/sqrt(3)'),
  ('sin, cos and tan of π/4', 'sin = sqrt(2)/2\ncos = sqrt(2)/2\ntan = 1'),
  ('sin, cos and tan of π/3', 'sin = sqrt(3)/2\ncos = 1/2\ntan = sqrt(3)'),
  ('sin, cos and tan of π/2', 'sin = 1\ncos = 0\ntan is undefined'),
  ('sin, cos and tan of 0', 'sin = 0\ncos = 1\ntan = 0'),
  ('Period of sin x and cos x', '2π'),
  ('Period of tan x', 'π'),
  ('Asymptotes of y = tan x', 'x = π/2 + nπ'),
)
deck('1.5.3 Reciprocal and inverse trig',
  ('sec x', '1/cos x'),
  ('cosec x', '1/sin x'),
  ('cot x', 'cos x/sin x'),
  ('Domain and range of y = arcsin x', 'Domain: -1 <= x <= 1\nRange: -π/2 <= y <= π/2'),
  ('Domain and range of y = arccos x', 'Domain: -1 <= x <= 1\nRange: 0 <= y <= π'),
  ('Domain and range of y = arctan x', 'Domain: all real x\nRange: -π/2 < y < π/2'),
)
deck('1.5.4 Identities',
  ('tan x', 'sin x/cos x'),
  ('cos^2 A + sin^2 A', '1'),
  ('sec^2 A', '1 + tan^2 A'),
  ('cosec^2 A', '1 + cot^2 A'),
)
deck('1.5.5 Addition, double angle, harmonic form',
  ('sin 2A', '2 sin A cos A'),
  ('cos 2A in sin and cos', 'cos^2 A - sin^2 A'),
  ('cos 2A in cos only', '2cos^2 A - 1'),
  ('cos 2A in sin only', '1 - 2sin^2 A'),
  ('tan 2A', '(2tan A)/(1 - tan^2 A)'),
  ('cos^2 A in terms of cos 2A', '(1 + cos 2A)/2'),
  ('sin^2 A in terms of cos 2A', '(1 - cos 2A)/2'),
  ('a cos θ + b sin θ = R cos(θ - α): R and tan α', 'R = sqrt(a^2 + b^2)\ntan α = b/a'),
  ('a sin θ + b cos θ = R sin(θ + α): R and tan α', 'R = sqrt(a^2 + b^2)\ntan α = b/a'),
  ('Maximum and minimum of R cos(θ - α)', 'Maximum R, minimum -R'),
)
deck('1.5.6 Solving trig equations',
  ('sin x = k with principal value α: the second solution in 0 <= x < 2π', 'π - α'),
  ('cos x = k with principal value α: the second solution in 0 <= x < 2π', '2π - α'),
  ('tan x = k with principal value α: the next solution', 'α + π'),
  ('To solve sin 2x = k for 0 <= x < 2π, first solve for 2x in', '0 <= 2x < 4π'),
)

# ---------- 1.6 Exponentials and logarithms ----------
deck('1.6.0 Exponential functions',
  ('y = a^x with a > 0: y-intercept and asymptote', '(0, 1) and y = 0'),
)
deck('1.6.1 Exponential model',
  ('d/dx e^(kx)', 'ke^(kx)'),
  ('A quantity whose rate of change is proportional to its size', 'Grows or decays exponentially'),
)
deck('1.6.2 Logarithms',
  ('x = a^n', 'n = log_a x'),
  ('ln x is the log to base', 'e'),
  ('e^(ln x)', 'x'),
  ('ln(e^x)', 'x'),
  ('log_a a', '1'),
  ('log_a 1', '0'),
  ('y = ln x: x-intercept and asymptote', '(1, 0) and x = 0'),
)
deck('1.6.3 Laws of logs',
  ('log_a x + log_a y', 'log_a(xy)'),
  ('log_a x - log_a y', 'log_a(x/y)'),
  ('k log_a x', 'log_a(x^k)'),
  ('log_a(1/x)', '-log_a x'),
)
deck('1.6.4 Exponential equations',
  ('Solve a^x = b', 'x = ln b/ln a'),
)
deck('1.6.5 Log graphs',
  ('y = ax^n as a straight line', 'log y = n log x + log a'),
  ('y = ax^n: plot log y against log x. Gradient and intercept', 'Gradient n\nIntercept log a'),
  ('y = kb^x as a straight line', 'log y = x log b + log k'),
  ('y = kb^x: plot log y against x. Gradient and intercept', 'Gradient log b\nIntercept log k'),
)

# ---------- 1.7 Differentiation ----------
deck('1.7.0 First principles, second derivative',
  ('f is convex when', "f''(x) > 0"),
  ('f is concave when', "f''(x) < 0"),
  ('A point of inflection is where', "f''(x) changes sign"),
)
deck('1.7.1 Standard functions',
  ('d/dx x^n', 'nx^(n-1)'),
  ('d/dx sin kx', 'k cos kx'),
  ('d/dx cos kx', '-k sin kx'),
  ('d/dx ln x', '1/x'),
  ('d/dx a^x', 'a^x ln a'),
  ('d/dx a^(kx)', 'ka^(kx) ln a'),
)
deck('1.7.2 Applications',
  ('Stationary point', 'dy/dx = 0'),
  ('d^2y/dx^2 > 0 at a stationary point', 'Minimum'),
  ('d^2y/dx^2 < 0 at a stationary point', 'Maximum'),
  ('f is increasing when', "f'(x) >= 0"),
  ('f is decreasing when', "f'(x) <= 0"),
  ('Gradient of the normal when the tangent has gradient m', '-1/m'),
)
deck('1.7.3 Chain, product, quotient',
  ('d/dx f(g(x))', "f'(g(x))g'(x)"),
  ('d/dx f(x)g(x)', "f'(x)g(x) + f(x)g'(x)"),
  ('dy/dx from dx/dy', '1/(dx/dy)'),
  ('Connected rates: dV/dt from dV/dr and dr/dt', 'dV/dt = dV/dr x dr/dt'),
)
deck('1.7.4 Implicit and parametric',
  ('d/dx y^n', 'ny^(n-1) dy/dx'),
  ('d/dx xy', 'y + x dy/dx'),
  ('dy/dx for x = f(t), y = g(t)', '(dy/dt)/(dx/dt)'),
)
deck('1.7.5 Constructing differential equations',
  ('The rate of change of N is proportional to N', 'dN/dt = kN'),
  ('The rate of change of N is inversely proportional to N', 'dN/dt = k/N'),
)

# ---------- 1.8 Integration ----------
deck('1.8.0 Fundamental theorem',
  ("int_a^b f'(x) dx", 'f(b) - f(a)'),
)
deck('1.8.1 Standard integrals',
  ('∫ x^n dx', 'x^(n+1)/(n+1) + c'),
  ('∫ cos kx dx', '1/k sin kx + c'),
  ('∫ sin kx dx', '-1/k cos kx + c'),
  ('∫ e^(kx) dx', '1/k e^(kx) + c'),
  ('∫ 1/x dx', 'ln|x| + c'),
  ('∫ 1/(ax + b) dx', '1/a ln|ax + b| + c'),
  ('∫ (ax + b)^n dx', '(ax + b)^(n+1)/(a(n + 1)) + c'),
  ('∫ cos^2 x dx', 'x/2 + sin 2x/4 + c'),
  ('∫ sin^2 x dx', 'x/2 - sin 2x/4 + c'),
  ('∫ tan^2 x dx', 'tan x - x + c'),
)
deck('1.8.2 Definite integrals and areas',
  ('Area under a curve from x = a to x = b, y >= 0', 'int_a^b y dx'),
  ('Area between curves, y_1 above y_2, from x = a to x = b', 'int_a^b (y_1 - y_2) dx'),
  ('A region below the x-axis gives an integral that is', 'Negative: take its modulus for the area'),
  ('Area under a parametric curve', '∫ y dx/dt dt with t limits'),
)
deck('1.8.3 Limit of a sum',
  ('The limit as δx -> 0 of the sum of y δx from x = a to x = b', 'int_a^b y dx'),
)
deck('1.8.4 Integration by substitution',
  ("∫ (f'(x))/(f(x)) dx", 'ln|f(x)| + c'),
  ("∫ f'(x)(f(x))^n dx", '(f(x))^(n+1)/(n+1) + c'),
  ('Definite integral by substitution: what changes with u', 'Replace dx using du/dx and change the limits to u values'),
)
deck('1.8.7 Integration by parts',
  ('∫ ln x dx', 'x ln x - x + c'),
  ('∫ x^n e^(kx) dx by parts: u =', 'x^n'),
  ('∫ x^n ln x dx by parts: u =', 'ln x'),
)
deck('1.8.5 Partial fractions in integration',
  ('A ln|p| - B ln|q| as one log', 'ln|p^A/q^B|'),
  ('∫ 1/(b - ax) dx', '-1/a ln|b - ax| + c'),
)
deck('1.8.6 Differential equations',
  ('Separate the variables: dy/dx = f(x)g(y)', '∫ 1/g(y) dy = ∫ f(x) dx'),
)

# ---------- 1.9 Numerical methods ----------
deck('1.9.0 Locating roots',
  ('f is continuous on [a, b] and f(a), f(b) have opposite signs', 'There is a root between a and b'),
  ('A sign change does not prove a root when', 'f is not continuous between the values'),
  ('No sign change but roots between the values when', 'There is an even number of roots between them'),
)
deck('1.9.1 Iteration',
  ('Iteration formula from f(x) = 0', 'Rearrange to x = g(x), then x_(n+1) = g(x_n)'),
)
deck('1.9.2 Newton-Raphson',
  ('Newton-Raphson fails when', "f'(x_n) = 0"),
)
deck('1.9.3 Trapezium rule',
  ('Trapezium rule on a convex curve', 'Overestimate'),
  ('Trapezium rule on a concave curve', 'Underestimate'),
  ('Make the trapezium rule more accurate', 'Use more strips'),
)

# ---------- 1.10 Vectors ----------
deck('1.10.1 Magnitude and direction',
  ('|xi + yj + zk|', 'sqrt(x^2 + y^2 + z^2)'),
  ('Unit vector in the direction of a', 'a/|a|'),
  ('Angle θ between xi + yj and i', 'tan θ = y/x'),
)
deck('1.10.2 Vector operations',
  ('a is parallel to b', 'a = λb'),
  ('A, B and C are collinear', 'vec(AB) = λ vec(BC) with B a shared point'),
)
deck('1.10.3 Position vectors',
  ('vec(AB) from the position vectors a and b', 'b - a'),
  ('Distance between A and B', '|b - a|'),
)
deck('1.10.4 Vector problem solving',
  ('Position vector of the midpoint of AB', '(a + b)/2'),
  ('Position vector of P on AB with AP : PB = m : n', 'a + m(b - a)/(m + n)'),
)

FEB_SKIP = {'1.7.5 Constructing differential equations', '1.8.6 Differential equations'}

def slug(t):
    return re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')

if __name__ == '__main__':
    out = os.path.join(os.path.dirname(__file__), '..', 'cards', 'maths')
    os.makedirs(out, exist_ok=True)
    payload, n = {}, 0
    for topic, cards in D.items():
        tag = 'feb-mock' if topic not in FEB_SKIP else 'later'
        rows = []
        for front, back in cards:
            rows.append({'deck': 'Maths::' + topic, 'subject': 'maths', 'topic': topic, 'type': 'basic',
                         'front': front, 'back': back, 'tags': ['maths', 'formula', tag]})
        payload[topic] = rows
        n += len(rows)
        with open(os.path.join(out, slug(topic) + '.csv'), 'w', newline='') as f:
            f.write('#separator:comma\n')
            w = csv.writer(f)
            w.writerow(['Front', 'Back', 'Type', 'Tags'])
            for r in rows:
                w.writerow([r['front'], r['back'], 'Basic', ' '.join(r['tags'])])
    with open(os.path.join(out, 'add-cards-payload.json'), 'w') as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
    print(len(payload), 'decks,', n, 'cards')

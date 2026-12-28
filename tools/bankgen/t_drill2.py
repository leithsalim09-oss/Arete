"""Easy Pure drills: proof, algebra, functions and coordinate geometry, 1.1.0 to 1.3.3 (docs/mock-bank/drills.md, drillkit.py)."""
from drillkit import Drills, Fr, fs, poly, mul, off, brk, sq, P, surd
D = Drills(); RATE, register, K, T = D.RATE, D.register, D.add, D.topic

T('1.1.0 Methods of proof')
K('Disproof by counter example', 'proof_prime', 1200, 'Use a counter example to show that the statement\n“{0} is a prime number for all n ∈ ℕ”\nis false.',
  ['M1 when n = {1}, {0} = {2}', 'A1 {2} = {3}, which is not prime, so the statement is false'], 'One value of n that breaks the statement is enough.',
  [('n^2 + n + 11', 10, 121, '11 × 11'), ('n^2 + n + 17', 16, 289, '17 × 17'), ('n^2 - n + 5', 5, 25, '5 × 5'), ('2n^2 + 3', 3, 21, '3 × 7'), ('6n + 1', 4, 25, '5 × 5'), ('n^3 + 2', 2, 10, '2 × 5'), ('3n + 2', 2, 8, '2 × 4'), ('n^2 + 4', 4, 20, '4 × 5')])
K('Disproof by counter example', 'proof_real', 1190, 'Use a counter example to show that the statement\n“{0} > {1} for all real values of x”\nis false.',
  ['M1 when x = {2}, the left side is {3} and the right side is {4}', 'A1 {3} is not greater than {4}, so the statement is false'], 'Try 0, 1, a fraction and a negative number.',
  [('x^2', 'x', '1/2', '1/4', '1/2'), ('x^3', 'x', '-2', '-8', '-2'), ('3x', '2x', '-1', '-3', '-2'), ('x^2 + 1', '2x', '1', '2', '2'), ('2^x', 'x^2', '3', '8', '9'), ('(x + 1)^2', 'x^2', '-1', '0', '1'), ('x^4', 'x^2', '1/2', '1/16', '1/4'), ('x + 5', '3x', '4', '9', '12')])
K('Proof by contradiction', 'proof_assume', 1230, 'A student wants to use proof by contradiction to prove that\n{0}.\nWrite down the assumption that starts the proof.',
  ['B1 assume that {1}'], 'Assume the opposite of what you want to prove, then look for something impossible.',
  [('there is no greatest odd number', 'there is a greatest odd number'), ('√2 is irrational', '√2 is rational, so √2 = a/b, where a and b are integers with no common factor'), ('√7 is irrational', '√7 is rational, so √7 = a/b, where a and b are integers with no common factor'),
   ('for any integer n, if n^2 is even then n is even', 'there is an integer n for which n^2 is even and n is odd'), ('for any integer n, if n^3 is odd then n is odd', 'there is an integer n for which n^3 is odd and n is even'), ('there are infinitely many prime numbers', 'there are only finitely many prime numbers'),
   ('there are no integers a and b for which 4a + 2b = 1', 'there are integers a and b for which 4a + 2b = 1'), ('if x is irrational then x + 1 is irrational', 'there is an irrational number x for which x + 1 is rational')])
K('Proof by deduction', 'proof_multiple', 1300, 'Given that n is an integer, prove that\n{0}\nis a multiple of {1}',
  ['M1 {0} = {2}', 'A1 {2} = {3}, which is a multiple of {1} because n is an integer'], 'Expand, simplify, then take {1} out as a factor.',
  [('(n + 3)^2 - n^2', 3, '6n + 9', '3(2n + 3)'), ('(n + 2)^2 - n^2', 4, '4n + 4', '4(n + 1)'), ('(2n + 1)^2 - 1', 4, '4n^2 + 4n', '4(n^2 + n)'), ('(3n + 1)^2 - 1', 3, '9n^2 + 6n', '3(3n^2 + 2n)'), ('(2n + 3)^2 - (2n + 1)^2', 8, '8n + 8', '8(n + 1)'), ('(2n + 5)^2 - (2n + 1)^2', 8, '16n + 24', '8(2n + 3)'), ('(n + 4)^2 - (n + 2)^2', 4, '4n + 12', '4(n + 3)'), ('(n + 5)^2 - n^2', 5, '10n + 25', '5(2n + 5)')])
K('Proof by exhaustion', 'proof_cases', 1220, 'Prove by exhaustion that\n{0}\nis a prime number for n = 1, 2, 3 and 4',
  ['M1 works out at least two of {1}', 'A1 all four values {1} are prime, so the statement is true'], 'Exhaustion means checking every case, then saying so.',
  [('n^2 + n + 11', '13, 17, 23, 31'), ('n^2 + n + 17', '19, 23, 29, 37'), ('n^2 - n + 11', '11, 13, 17, 23'), ('2n^2 + 5', '7, 13, 23, 37'), ('2n^2 + 11', '13, 19, 29, 43'), ('n^2 + n + 41', '43, 47, 53, 61'), ('6n - 1', '5, 11, 17, 23'), ('n^2 - n + 17', '17, 19, 23, 29')])

T('1.2.0 Indices')
K('Fractional and negative indices', 'index_value', 1130, 'Without using a calculator, find the value of\n{0}', ['M1 {1}', 'A1 {2}'], 'The bottom of the fraction is the root. A minus sign means 1 over.',
  [('27^(2/3)', '3^2', '9'), ('16^(3/4)', '2^3', '8'), ('25^(-1/2)', '1/√25', '1/5'), ('8^(-2/3)', '1/2^2', '1/4'), ('81^(3/4)', '3^3', '27'), ('32^(2/5)', '2^2', '4'), ('4^(-3/2)', '1/2^3', '1/8'), ('125^(2/3)', '5^2', '25')])
K('Laws of indices', 'index_simplify', 1150, 'Simplify fully\n{0}', ['B1 the number is {1}', 'B1 {2}'], 'Deal with the numbers and the powers of x separately.',
  [('(3x^2)^3', 27, '27x^6'), ('(12x^5)/(4x^2)', 3, '3x^3'), ('2x^3 × 5x^4', 10, '10x^7'), ('(2x^3)^4', 16, '16x^12'), ('(16x^6)^(1/2)', 4, '4x^3'), ('(8x^9)^(1/3)', 2, '2x^3'), ('6x^2 × 2x^(-5)', 12, '12x^(-3)'), ('(15x^3)/(5x^7)', 3, '3x^(-4)')])
K('Fractional and negative indices', 'index_form', 1220, 'Write\n{0}\nin the form ax^n, where a and n are constants.', ['M1 {1}', 'A1 {2}'], 'You need this form before you can differentiate or integrate.',
  [('5√x', '√x = x^(1/2)', '5x^(1/2)'), ('3/x^2', '1/x^2 = x^(-2)', '3x^(-2)'), ('4/√x', '1/√x = x^(-1/2)', '4x^(-1/2)'), ('1/(2x^3)', '1/x^3 = x^(-3)', '(1/2)x^(-3)'), ('7x√x', 'x√x = x^(1 + 1/2)', '7x^(3/2)'), ('6/(x√x)', 'x√x = x^(3/2)', '6x^(-3/2)'), ('(2x^2)/√x', 'x^2/√x = x^(2 - 1/2)', '2x^(3/2)'), ('√x/(5x)', '√x/x = x^(1/2 - 1)', '(1/5)x^(-1/2)')])
K('Index equations', 'index_solve', 1260, 'Solve\n{0}', ['M1 {1}', 'A1 x = {2}'], 'Write both sides as powers of the same number, then the powers are equal.',
  [('2^(x + 1) = 32', '32 = 2^5, so x + 1 = 5', '4'), ('3^(2x) = 81', '81 = 3^4, so 2x = 4', '2'), ('5^(x - 2) = 1/5', '1/5 = 5^(-1), so x - 2 = -1', '1'), ('4^x = 8', '2^(2x) = 2^3, so 2x = 3', '3/2'), ('9^x = 27', '3^(2x) = 3^3, so 2x = 3', '3/2'), ('2^(3x - 1) = 16', '16 = 2^4, so 3x - 1 = 4', '5/3'), ('8^x = 1/4', '2^(3x) = 2^(-2), so 3x = -2', '-2/3'), ('25^(x + 1) = 125', '5^(2x + 2) = 5^3, so 2x + 2 = 3', '1/2')])

T('1.2.1 Surds')
K('Simplifying surds', 'surd_add', 1130, 'Write\n{0}\nin the form a√b, where a and b are integers.', ['M1 {1}', 'A1 {2}'], 'Take out the biggest square factor from each one first.',
  [('√75 + √12', '5√3 + 2√3', '7√3'), ('√50 - √8', '5√2 - 2√2', '3√2'), ('√80 + √45', '4√5 + 3√5', '7√5'), ('√98 - √18', '7√2 - 3√2', '4√2'), ('√108 + √27', '6√3 + 3√3', '9√3'), ('√112 - √28', '4√7 - 2√7', '2√7'), ('√200 - √72', '10√2 - 6√2', '4√2'), ('√24 + √54', '2√6 + 3√6', '5√6')])
K('Simplifying surds', 'surd_expand', 1200, 'Expand and simplify\n{0}', ['M1 {1}', 'A1 {2}'], 'Four terms first. A surd times itself is a whole number.',
  [('(3 + √5)(2 - √5)', '6 - 3√5 + 2√5 - 5', '1 - √5'), ('(4 + √3)^2', '16 + 4√3 + 4√3 + 3', '19 + 8√3'), ('(5 - √2)(5 + √2)', '25 + 5√2 - 5√2 - 2', '23'), ('(1 + √7)(3 + √7)', '3 + √7 + 3√7 + 7', '10 + 4√7'), ('(2√3 + 1)^2', '12 + 2√3 + 2√3 + 1', '13 + 4√3'), ('(√5 - 2)^2', '5 - 2√5 - 2√5 + 4', '9 - 4√5'), ('(3 + √2)(1 + √2)', '3 + 3√2 + √2 + 2', '5 + 4√2'), ('(6 - √3)(2 + √3)', '12 + 6√3 - 2√3 - 3', '9 + 4√3')])
K('Rationalising the denominator', 'surd_rational', 1250, 'Rationalise the denominator of\n{0}\ngiving your answer in its simplest form.', ['M1 multiplies top and bottom by {1}', 'A1 {2}'], 'With two terms on the bottom, change the sign in the middle. The surds on the bottom then cancel.',
  [('6/√3', '√3', '2√3'), ('10/√5', '√5', '2√5'), ('4/(3 - √5)', '3 + √5', '3 + √5'), ('2/(√3 + 1)', '√3 - 1', '√3 - 1'), ('6/(3 + √3)', '3 - √3', '3 - √3'), ('14/(4 - √2)', '4 + √2', '4 + √2'), ('1/(2 - √3)', '2 + √3', '2 + √3'), ('22/(5 + √3)', '5 - √3', '5 - √3')])
K('Surd equations', 'surd_solve', 1290, 'Solve\n{0}\ngiving your answer in the form a√b, where a and b are integers.', ['M1 x = {1}', 'A1 x = {2}'], 'Get x on its own, then rationalise.',
  [('x√3 = 12', '12/√3', '4√3'), ('x√2 = 10', '10/√2', '5√2'), ('x√5 = 15', '15/√5', '3√5'), ('x√2 + 4 = 10', '6/√2', '3√2'), ('x√6 = 18', '18/√6', '3√6'), ('x√3 - 1 = 8', '9/√3', '3√3'), ('x√7 = 14', '14/√7', '2√7'), ('x√2 - 6 = 2', '8/√2', '4√2')])

T('1.2.3 Simultaneous equations')
K('Linear and quadratic', 'sim_linear', 1150, 'Solve the simultaneous equations\n{0}\n{1}', ['M1 {2}', 'A1 x = {3}', 'A1 y = {4}'], 'Make one letter match, then add or subtract to lose it.',
  [('2x + y = 7', '3x - y = 8', 'adds to get 5x = 15', 3, 1), ('x + 2y = 8', '3x - 2y = 0', 'adds to get 4x = 8', 2, 3), ('4x + y = 5', '2x - 3y = 13', 'multiplies the first by 3 and adds to get 14x = 28', 2, -3), ('3x + 4y = 10', 'x - y = 1', 'multiplies the second by 4 and adds to get 7x = 14', 2, 1),
   ('2x + 3y = 1', '5x - y = 11', 'multiplies the second by 3 and adds to get 17x = 34', 2, -1), ('x + y = 1', '4x + 3y = 1', 'multiplies the first by 3 and subtracts to get x = -2', -2, 3), ('5x - 2y = 4', '3x + 2y = 12', 'adds to get 8x = 16', 2, 3), ('x + 5y = 3', '2x - 5y = -9', 'adds to get 3x = -6', -2, 1)])
K('Linear and quadratic', 'sim_quad', 1310, 'Solve the simultaneous equations\ny = {0}\ny = {1}', ['M1 {2} = 0', 'A1 x = {3} and x = {4}', 'A1 y = {5} and y = {6}'], 'Put the two expressions for y equal, solve for x, then go back for y.',
  [('x + 2', 'x^2', 'x^2 - x - 2', -1, 2, 1, 4), ('2x + 3', 'x^2', 'x^2 - 2x - 3', -1, 3, 1, 9), ('x + 1', 'x^2 - 1', 'x^2 - x - 2', -1, 2, 0, 3), ('5 - x', 'x^2 - 1', 'x^2 + x - 6', -3, 2, 8, 3), ('3x', 'x^2 + 2', 'x^2 - 3x + 2', 1, 2, 3, 6), ('4x - 3', 'x^2', 'x^2 - 4x + 3', 1, 3, 1, 9), ('6 - x', 'x^2', 'x^2 + x - 6', -3, 2, 9, 4), ('2x', 'x^2 - 8', 'x^2 - 2x - 8', -2, 4, -4, 8)])
K('Line and circle', 'sim_circle', 1360, 'The line with equation y = {0} meets the circle with equation x^2 + y^2 = {1} at two points.\nFind the x coordinates of the two points.', ['M1 {2} = {1}', 'A1 {3} = 0', 'A1 x = {4} and x = {5}'], 'Put the line into the circle, then tidy up and factorise.',
  [('x + 1', 25, 'x^2 + (x + 1)^2', 'x^2 + x - 12', -4, 3), ('x - 1', 25, 'x^2 + (x - 1)^2', 'x^2 - x - 12', -3, 4), ('x + 2', 10, 'x^2 + (x + 2)^2', 'x^2 + 2x - 3', -3, 1), ('x + 1', 13, 'x^2 + (x + 1)^2', 'x^2 + x - 6', -3, 2), ('x + 3', 17, 'x^2 + (x + 3)^2', 'x^2 + 3x - 4', -4, 1), ('2x', 20, 'x^2 + (2x)^2', 'x^2 - 4', -2, 2), ('x - 2', 20, 'x^2 + (x - 2)^2', 'x^2 - 2x - 8', -2, 4), ('x + 7', 25, 'x^2 + (x + 7)^2', 'x^2 + 7x + 12', -4, -3)])
K('Tangency', 'sim_tangent', 1390, 'The line with equation y = {0} + k, where k is a constant, is a tangent to the curve with equation y = {1}\nFind the value of k.', ['M1 {2} - k = 0 has equal roots', 'M1 {3}^2 - 4({4} - k) = 0', 'A1 k = {5}'], 'A tangent meets the curve once, so b^2 - 4ac = 0.',
  [(poly(m, 0), poly(1, b, c), poly(1, b - m, c), brk(b - m), c, fs(c - Fr((b - m) ** 2, 4))) for m, b, c in [(2, 4, 3), (1, 3, 5), (3, -1, 6), (4, 2, 7), (-2, 4, 10), (5, 1, 3), (1, -5, 8), (6, 0, 1)]])

T('1.2.4 Inequalities')
K('Combined inequalities', 'ineq_linear', 1120, 'Find the set of values of x for which\n{0}', ['M1 {1}', 'A1 {2}'], 'Treat it like an equation, but turn the sign round if you multiply or divide by a negative.',
  [('5x - 3 > 2x + 9', '3x > 12', 'x > 4'), ('7 - 2x < 15', '-2x < 8', 'x > -4'), ('3(x - 2) ≤ x + 4', '2x ≤ 10', 'x ≤ 5'), ('4 - 3x ≥ 10', '-3x ≥ 6', 'x ≤ -2'), ('6x + 1 < 2x - 7', '4x < -8', 'x < -2'), ('2(3 - x) > 8', '-2x > 2', 'x < -1'), ('5 - x ≤ 2x - 4', '9 ≤ 3x', 'x ≥ 3'), ('9x - 4 > 5x + 2', '4x > 6', 'x > 3/2')])
K('Quadratic inequalities', 'ineq_quad', 1290, 'Find the set of values of x for which\n{0}', ['M1 critical values {1} and {2}', 'A1 {3}'], 'Find the roots, then sketch the curve to see which side you want.',
  [('x^2 - 5x + 6 < 0', 2, 3, '2 < x < 3'), ('x^2 - x - 12 > 0', -3, 4, 'x < -3 or x > 4'), ('x^2 - 9 ≤ 0', -3, 3, '-3 ≤ x ≤ 3'), ('x^2 + 2x - 8 > 0', -4, 2, 'x < -4 or x > 2'), ('x^2 - 7x + 10 ≤ 0', 2, 5, '2 ≤ x ≤ 5'), ('x^2 + 6x + 5 < 0', -5, -1, '-5 < x < -1'), ('x^2 - 4x ≥ 0', 0, 4, 'x ≤ 0 or x ≥ 4'), ('2x^2 - 5x - 3 < 0', '-1/2', 3, '-1/2 < x < 3')])
K('Combined inequalities', 'ineq_both', 1350, 'Find the set of values of x for which both\n{0}\n{1}', ['B1 {2}', 'M1 {3}', 'A1 {4}'], 'Solve each one, then draw both on a number line and take the overlap.',
  [('2x - 1 > 5', 'x^2 - 7x + 10 < 0', 'x > 3', '2 < x < 5', '3 < x < 5'), ('3x + 1 > 7', 'x^2 - 5x + 4 < 0', 'x > 2', '1 < x < 4', '2 < x < 4'), ('2x + 3 < 9', 'x^2 - 6x + 5 < 0', 'x < 3', '1 < x < 5', '1 < x < 3'), ('5 - x > 1', 'x^2 - 8x + 12 < 0', 'x < 4', '2 < x < 6', '2 < x < 4'), ('x + 1 > 0', 'x^2 - 4 < 0', 'x > -1', '-2 < x < 2', '-1 < x < 2'), ('4x - 2 > 10', 'x^2 - 6x + 8 < 0', 'x > 3', '2 < x < 4', '3 < x < 4'), ('3 - x > 2', 'x^2 + x - 6 < 0', 'x < 1', '-3 < x < 2', '-3 < x < 1'), ('2x + 1 > -3', 'x^2 + 2x - 15 < 0', 'x > -2', '-5 < x < 3', '-2 < x < 3')])
K('Rational inequalities', 'ineq_rational', 1410, 'Find the set of values of x for which\n{0}   x ≠ 0', ['M1 multiplies by x^2 to get {1}', 'A1 critical values 0 and {2}', 'A1 {3}'], 'Multiply by x^2, not x, because x could be negative.',
  [('6/x < 3', '6x < 3x^2', '2', 'x < 0 or x > 2'), ('4/x > 1', '4x > x^2', '4', '0 < x < 4'), ('10/x < 5', '10x < 5x^2', '2', 'x < 0 or x > 2'), ('3/x > 6', '3x > 6x^2', '1/2', '0 < x < 1/2'), ('12/x < 4', '12x < 4x^2', '3', 'x < 0 or x > 3'), ('6/x > 2', '6x > 2x^2', '3', '0 < x < 3'), ('1/x < 5', 'x < 5x^2', '1/5', 'x < 0 or x > 1/5'), ('2/x > 3', '2x > 3x^2', '2/3', '0 < x < 2/3')])

T('1.2.5 Polynomials')
def at(c, a):
    """each term of a polynomial at x = a, as text"""
    n = len(c) - 1; t = [k * a ** (n - i) for i, k in enumerate(c) if k]
    return fs(t[0]) + ''.join(' - %s' % fs(-v) if v < 0 else ' + %s' % fs(v) for v in t[1:])
CUB = [(2, (1, -2, -3)), (1, (1, 4, -5)), (-1, (1, -6, 8)), (3, (2, 1, -4)), (-2, (1, 1, -7)), (4, (1, 0, -3)), (-3, (2, -1, 5)), (1, (3, 5, -2))]
K('Factor theorem', 'poly_show', 1180, 'f(x) = {0}\nUse the factor theorem to show that ({1}) is a factor of f(x).', ['M1 f({2}) = {3}', 'A1 f({2}) = 0, so ({1}) is a factor of f(x)'], 'Put in the value that makes the bracket 0. You have to say what the 0 tells you.',
  [(poly(*mul((1, -a), q)), off(a), a, at(mul((1, -a), q), a)) for a, q in CUB])
def with_k(c, i):
    n = len(c) - 1; s = ''
    for j, a in enumerate(c):
        b = '' if n == j else 'x' if n - j == 1 else 'x^%d' % (n - j)
        if j == i: s += ' + k' + b
        elif a: s += (' - ' if a < 0 else ' + ' if s else '') + ('' if abs(a) == 1 and b else str(abs(a))) + b
    return s
def k_row(a, c, i):
    n = len(c) - 1; m = a ** (n - i); rest = -c[i] * m
    return (with_k(c, i), off(a), a, '%s = 0' % poly(m, rest, v='k'), c[i])
K('Factor theorem', 'poly_k', 1270, 'f(x) = {0}, where k is a constant.\nGiven that ({1}) is a factor of f(x), find the value of k.', ['M1 f({2}) = 0', 'A1 {3}', 'A1 k = {4}'], 'A factor makes f(x) equal to 0, which gives an equation for k.',
  [k_row(a, mul((1, -a), q), i) for (a, q), i in zip([(2, (1, 5, -3)), (1, (1, 2, 6)), (-1, (2, -3, 4)), (3, (1, -1, -2)), (-2, (1, 3, 1)), (2, (2, 1, -5)), (-3, (1, -4, 2)), (4, (1, -3, 2))], [1, 2, 1, 2, 2, 1, 1, 2])])
K('Algebraic division', 'poly_divide', 1340, 'Given that ({1}) is a factor of\nf(x) = {0}\nwrite f(x) as a product of ({1}) and a quadratic factor.', ['M1 divides, or compares terms, to get {2}...', 'A1 f(x) = ({1})({3})'], 'The first and last terms of the quadratic come straight from the first and last terms of f(x).',
  [(poly(*mul((1, -a), q)), off(a), poly(q[0], 0, 0), poly(*q)) for a, q in [(2, (1, 3, 5)), (-1, (1, -4, 6)), (3, (1, 2, 4)), (1, (2, 5, 4)), (-2, (1, -3, 7)), (4, (1, 1, 3)), (-3, (2, -1, 2)), (5, (1, 0, 2))]])
K('Factorising and solving cubics', 'poly_factorise', 1300, 'Factorise completely\n{0}', ['M1 {1}({2})', 'A1 {1}({3})({4})'], 'Take out the common factor first, then factorise the quadratic.',
  [(poly(*mul((k, 0), mul((1, -a), (1, -b)))), poly(k, 0), poly(*mul((1, -a), (1, -b))), off(a), off(b)) for k, a, b in [(1, 1, 3), (2, -2, 4), (1, 5, -5), (3, 1, 2), (1, -3, -4), (2, 6, -1), (4, 1, -1), (5, 2, -3)]])
K('Simplifying rational expressions', 'poly_rational', 1250, 'Simplify fully\n{0}', ['M1 {1}', 'A1 {2}'], 'Factorise the top and the bottom, then cancel whole brackets, never single terms.',
  [('(%s)/(%s)' % (poly(*mul((1, -a), (1, -b))), poly(*mul((1, -a), (1, -c)))), '(({0})({1}))/(({0})({2}))'.format(off(a), off(b), off(c)), '(%s)/(%s)' % (off(b), off(c))) for a, b, c in [(-3, 3, -2), (2, -5, 4), (1, -1, -6), (-4, 1, 5), (5, -5, 2), (-1, 7, -3), (3, -2, 6), (-2, 2, -7)]])

T('1.2.6 Graphs of functions')
K('Modulus', 'graph_mod_solve', 1240, 'Solve\n|{0}| = {1}', ['M1 {0} = {1} or {0} = -{1}', 'A1 x = {2}', 'A1 x = {3}'], 'What is inside can be {1} or -{1}, so there are two answers.',
  [(poly(a, b), c, fs(Fr(c - b, a)), fs(Fr(-c - b, a))) for a, b, c in [(2, -3, 7), (1, 4, 6), (3, 1, 10), (2, 5, 3), (1, -8, 2), (4, -1, 5), (5, 2, 8), (2, -9, 1)]])
K('Reciprocal graphs', 'graph_asymptote', 1180, 'The curve C has equation\ny = {0}   x ≠ {1}\nWrite down the equations of the asymptotes of C.', ['B1 x = {1}', 'B1 y = {2}'], 'One is where the bottom would be 0. The other is the value y gets close to when x is very large.',
  [('3/(x - 2) + 4', 2, 4), ('5/(x + 1) - 2', -1, -2), ('4/(x - 5) - 3', 5, -3), ('1/(x + 6) + 2', -6, 2), ('2/(x - 3)', 3, 0), ('7/x + 5', 0, 5), ('6 - 2/(x - 4)', 4, 6), ('1 - 3/(x + 2)', -2, 1)])
K('Modulus graphs', 'graph_vertex', 1200, 'The graph with equation\ny = {0}\nhas a single vertex. Write down its coordinates.', ['B1 x = {1}', 'B1 ({1}, {2})'], 'The vertex is where the inside of the modulus is 0.',
  [('|x - 3| + 2', 3, 2), ('2|x + 1| - 5', -1, -5), ('|2x - 8| + 1', 4, 1), ('6 - |x - 2|', 2, 6), ('3|x + 4| + 7', -4, 7), ('|3x - 6| - 4', 2, -4), ('10 - 2|x + 5|', -5, 10), ('4|x - 1| - 9', 1, -9)])
K('Curve sketching', 'graph_axes', 1220, 'The curve C has equation\ny = {0}\nFind the coordinates of all the points where C meets the coordinate axes.', ['B1 {1}', 'B1 (0, {2})'], 'Each bracket gives a point on the x-axis. Put x = 0 for the point on the y-axis.',
  [('(x - 1)(x + 2)(x - 4)', '(1, 0), (-2, 0) and (4, 0)', 8), ('(x + 1)(x - 3)(x + 5)', '(-1, 0), (3, 0) and (-5, 0)', -15), ('(x - 2)^2(x + 3)', '(2, 0) and (-3, 0)', 12), ('(x + 4)(x - 1)^2', '(-4, 0) and (1, 0)', 4), ('(2 - x)(x + 1)(x - 5)', '(2, 0), (-1, 0) and (5, 0)', -10), ('(x + 2)(x + 3)(x - 1)', '(-2, 0), (-3, 0) and (1, 0)', -6), ('(x - 6)(x + 1)^2', '(6, 0) and (-1, 0)', -6), ('(3 - x)(x - 2)(x + 2)', '(3, 0), (2, 0) and (-2, 0)', -12)])
K('Modulus', 'graph_mod_ineq', 1370, 'Find the set of values of x for which\n{0}', ['M1 critical values {1} and {2}', 'A1 {3}'], 'Find where the two sides are equal, then decide between them or outside them.',
  [('|x - 4| < 3', 1, 7, '1 < x < 7'), ('|2x + 1| ≤ 5', -3, 2, '-3 ≤ x ≤ 2'), ('|x + 2| > 6', -8, 4, 'x < -8 or x > 4'), ('|x - 5| ≥ 2', 3, 7, 'x ≤ 3 or x ≥ 7'), ('|3x - 3| < 9', -2, 4, '-2 < x < 4'), ('|2x - 5| > 1', 2, 3, 'x < 2 or x > 3'), ('|x + 1| ≤ 4', -5, 3, '-5 ≤ x ≤ 3'), ('|4x - 2| < 10', -2, 3, '-2 < x < 3')])

T('1.2.7 Composite and inverse functions')
FG = [('2x + 1', 'x^2 - 3', 2, 1, 3), ('x^2 + 1', '3x - 4', 3, 5, 26), ('5 - x', 'x^2', -3, 9, -4), ('4x - 3', '6/x', 2, 3, 9), ('√x', '2x + 7', 1, 9, 3), ('x^2 - x', 'x + 2', 1, 3, 6), ('10/x', '3x - 1', 2, 5, 2), ('3 - 2x', 'x^3', -1, -1, 5)]
K('Composite functions', 'fn_value', 1130, 'f(x) = {0}\ng(x) = {1}\nFind fg({2})', ['M1 g({2}) = {3}', 'A1 fg({2}) = {4}'], 'Do the function nearest the bracket first, so g and then f.', FG)
K('Composite functions', 'fn_composite', 1240, 'f(x) = {0}\ng(x) = {1}\nFind fg(x), giving your answer in its simplest form.', ['M1 fg(x) = {2}', 'A1 fg(x) = {3}'], 'Put the whole of g(x) in place of x in f(x).',
  [('2x + 1', 'x^2 - 3', '2(x^2 - 3) + 1', '2x^2 - 5'), ('x^2 - 3', '2x + 1', '(2x + 1)^2 - 3', '4x^2 + 4x - 2'), ('3x - 2', '4x + 5', '3(4x + 5) - 2', '12x + 13'), ('x^2 + 4', 'x - 1', '(x - 1)^2 + 4', 'x^2 - 2x + 5'), ('5 - 2x', '3x + 1', '5 - 2(3x + 1)', '3 - 6x'), ('x^2 - x', 'x + 2', '(x + 2)^2 - (x + 2)', 'x^2 + 3x + 2'), ('6x + 7', '2 - x', '6(2 - x) + 7', '19 - 6x'), ('x^2 + 2x', 'x - 3', '(x - 3)^2 + 2(x - 3)', 'x^2 - 4x + 3')])
K('Inverse functions', 'fn_inverse', 1250, 'f(x) = {0}   {1}\nFind f^(-1)(x)', ['M1 {2}', 'A1 f^(-1)(x) = {3}'], 'Write y = f(x), make x the subject, then swap the letters.',
  [('3x - 5', 'x ∈ ℝ', 'y = 3x - 5, so 3x = y + 5', '(x + 5)/3'), ('(x + 2)/4', 'x ∈ ℝ', 'y = (x + 2)/4, so x + 2 = 4y', '4x - 2'), ('7 - 2x', 'x ∈ ℝ', 'y = 7 - 2x, so 2x = 7 - y', '(7 - x)/2'), ('2/(x - 3)', 'x > 3', 'y = 2/(x - 3), so x - 3 = 2/y', '2/x + 3'), ('e^x + 2', 'x ∈ ℝ', 'y = e^x + 2, so e^x = y - 2', 'ln(x - 2)'), ('ln(x + 4)', 'x > -4', 'y = ln(x + 4), so x + 4 = e^y', 'e^x - 4'), ('(2x - 1)/5', 'x ∈ ℝ', 'y = (2x - 1)/5, so 2x = 5y + 1', '(5x + 1)/2'), ('√x - 6', 'x ≥ 0', 'y = √x - 6, so √x = y + 6', '(x + 6)^2')])
K('Inverse functions', 'fn_range', 1290, 'The function f is defined by\nf(x) = {0}   {1}\nState the range of f.', ['B1 f(x) {2}'], 'Find the lowest or highest value, then decide if f(x) can reach it.',
  [('x^2 + 3', 'x ≥ 2', '≥ 7'), ('(x - 1)^2 + 4', 'x ∈ ℝ', '≥ 4'), ('5 - x^2', 'x ∈ ℝ', '≤ 5'), ('2x + 1', 'x > 3', '> 7'), ('e^x + 2', 'x ∈ ℝ', '> 2'), ('√x - 3', 'x ≥ 0', '≥ -3'), ('x^2 - 6', 'x ≥ 4', '≥ 10'), ('10 - 3x', 'x ≥ 2', '≤ 4')])

T('1.2.8 Transformations')
K('Transformations of graphs', 'trans_point', 1150, 'The point P{0} lies on the curve with equation y = f(x)\nWrite down the coordinates of the point that P moves to on the curve with equation y = {1}', ['B1 {2}'], 'Changes inside the bracket act on x and do the opposite. Changes outside act on y.',
  [('(4, -3)', 'f(x - 3)', '(7, -3)'), ('(4, -3)', 'f(x) + 5', '(4, 2)'), ('(6, 2)', 'f(2x)', '(3, 2)'), ('(-2, 5)', '3f(x)', '(-2, 15)'), ('(-1, 4)', '-f(x)', '(-1, -4)'), ('(5, 7)', 'f(-x)', '(-5, 7)'), ('(3, 8)', 'f(x + 4)', '(-1, 8)'), ('(2, -6)', 'f((1/2)x)', '(4, -6)')])
K('Transformations of graphs', 'trans_describe', 1210, 'Describe fully the single transformation that maps the curve with equation y = f(x) onto the curve with equation y = {0}', ['B1 a {1}', 'B1 {2}'], 'Name the transformation, then give its vector, scale factor or mirror line.',
  [('f(x) + 5', 'translation', 'by the vector (0, 5)'), ('f(x - 2)', 'translation', 'by the vector (2, 0)'), ('f(x + 7)', 'translation', 'by the vector (-7, 0)'), ('3f(x)', 'stretch parallel to the y-axis', 'scale factor 3'), ('f(2x)', 'stretch parallel to the x-axis', 'scale factor 1/2'), ('-f(x)', 'reflection', 'in the x-axis'), ('f(-x)', 'reflection', 'in the y-axis'), ('f((1/3)x)', 'stretch parallel to the x-axis', 'scale factor 3')])
K('Transformations of graphs', 'trans_equation', 1260, 'The curve with equation y = {0} is translated by the vector {1}\nFind the equation of the new curve, giving your answer in the form y = x^2 + bx + c', ['M1 y = {2}', 'A1 y = {3}'], 'Swap x for x minus the first number everywhere, then add the second number.',
  [('x^2', '(3, -4)', '(x - 3)^2 - 4', 'x^2 - 6x + 5'), ('x^2', '(-2, 1)', '(x + 2)^2 + 1', 'x^2 + 4x + 5'), ('x^2 + 3x', '(0, 4)', 'x^2 + 3x + 4', 'x^2 + 3x + 4'), ('x^2 + 2x', '(1, 0)', '(x - 1)^2 + 2(x - 1)', 'x^2 - 1'), ('x^2 - 4x', '(-1, 0)', '(x + 1)^2 - 4(x + 1)', 'x^2 - 2x - 3'), ('x^2 + 5', '(4, -2)', '(x - 4)^2 + 5 - 2', 'x^2 - 8x + 19'), ('x^2 - x', '(2, 3)', '(x - 2)^2 - (x - 2) + 3', 'x^2 - 5x + 9'), ('x^2 + 6x', '(-3, 0)', '(x + 3)^2 + 6(x + 3)', 'x^2 + 12x + 27')])
K('Combined transformations', 'trans_two', 1340, 'The point P{0} lies on the curve with equation y = f(x)\nFind the coordinates of the point that P moves to on the curve with equation y = {1}', ['B1 the x coordinate is {2}', 'B1 ({2}, {3})'], 'Do the x change from inside the bracket and the y change from outside it separately.',
  [('(4, -3)', '2f(x + 1)', 3, -6), ('(6, 2)', 'f(3x) - 5', 2, -3), ('(-2, 5)', '-f(x - 4)', 2, -5), ('(3, 8)', '(1/2)f(x) + 1', 3, 5), ('(-1, 4)', 'f(-x) + 6', 1, 10), ('(8, 3)', '4f(2x)', 4, 12), ('(5, 7)', '10 - f(x)', 5, 3), ('(2, -6)', 'f(x + 5) - 1', -3, -7)])

T('1.2.9 Partial fractions')
def pf(A, a, B, b):
    """A/(x - a) + B/(x - b): the numerator, the identity and the two fractions as text"""
    return (poly(A + B, -A * b - B * a), off(a), off(b), poly(*mul((1, -a), (1, -b))), A, B, '%s/(%s) %s %s/(%s)' % (A, off(a), '-' if B < 0 else '+', abs(B), off(b)), fs(a), fs(b))
PF1 = [(2, 1, 3, -2), (4, 3, -1, -1), (5, -2, 2, 4), (3, 2, 1, -5), (1, -4, 6, 1), (7, 5, -2, 2), (2, -1, 5, -3), (3, 0, 4, 2)]
K('Linear factors', 'pf_constants', 1260, 'Given that\n({0})/(({1})({2})) ≡ A/({1}) + B/({2})\nfind the value of A and the value of B.', ['M1 {0} ≡ A({2}) + B({1})', 'A1 A = {4}', 'A1 B = {5}'], 'Put in x = {7} to lose B, then x = {8} to lose A.', [pf(*r) for r in PF1[:7]] + [pf(3, -6, 4, 2)])
K('Linear factors', 'pf_factorise', 1360, 'Express\n({0})/({3})\nin partial fractions.', ['B1 {3} = ({1})({2})', 'M1 {0} ≡ A({2}) + B({1})', 'A1 {6}'], 'Factorise the bottom first, then carry on as usual.',
  [pf(*r) for r in [(3, 1, 2, -4), (5, 2, -3, -2), (2, -3, 1, 5), (4, -1, 3, -6), (6, 4, -1, 1), (1, -5, 7, 2), (2, 3, 2, -3), (5, -2, 4, -4)]])
K('Repeated factors', 'pf_repeated', 1420, 'Given that\n({0})/{1} ≡ A/({2}) + B/{1}\nfind the value of A and the value of B.', ['M1 {0} ≡ A({2}) + B', 'A1 A = {3}', 'A1 B = {4}'], 'Put in the value that makes the bracket 0 for B, then compare the x terms for A.',
  [(poly(A, B - A * a), sq(a), off(a), A, B) for A, a, B in [(3, 2, 7), (2, -1, 5), (5, 3, -4), (1, -4, 6), (4, 1, 9), (2, 5, 3), (6, -2, -5), (3, -3, 2)]])
K('Improper fractions', 'pf_improper', 1330, 'Write\n({0})/({1})\nin the form A + B/({1}), where A and B are integers.', ['M1 {0} = {2}({1}) {3}', 'A1 {2} {3}/({1})'], 'See how many times the bottom goes into the top, then what is left over.',
  [(poly(A, B - A * a), off(a), A, '- %d' % -B if B < 0 else '+ %d' % B) for A, a, B in [(2, -1, 3), (3, 2, 7), (4, -3, -5), (5, 1, 6), (2, 4, 9), (6, -2, -7), (3, 5, 11), (7, -1, -4)]])

T('1.3.1 Circles')
CIR = [(3, -2, 5), (-1, 4, 3), (2, 6, 7), (-5, -3, 4), (4, 1, 6), (-2, 5, 8), (1, -7, 2), (6, -4, 9)]
eq = lambda a, b, n: '%s + %s = %s' % (sq(a), sq(b, 'y'), n)
K('Equation of a circle', 'circle_read', 1120, 'The circle C has equation\n{0}\nWrite down the coordinates of the centre of C and the radius of C.', ['B1 centre {1}', 'B1 radius {2}'], 'Change the signs in the brackets, and square root the number on the right.', [(eq(a, b, r * r), P(a, b), r) for a, b, r in CIR])
K('Equation of a circle', 'circle_write', 1170, 'The circle C has centre {0} and radius {1}\nWrite down an equation for C.', ['M1 {2}', 'A1 {2} = {3}'], 'The right side is the radius squared.', [(P(a, b), r, '%s + %s' % (sq(a), sq(b, 'y')), r * r) for a, b, r in [(2, -1, 4), (-3, 5, 6), (0, 4, 3), (7, 2, 5), (-6, -2, 10), (1, 8, 9), (5, 0, 7), (-4, 3, 11)]])
def gen_c(a, b, r2):
    c = a * a + b * b - r2
    s = 'x^2 + y^2' + ''.join(' %s %s' % ('-' if v < 0 else '+', ('' if abs(v) == 1 and l else str(abs(v))) + l) for v, l in [(-2 * a, 'x'), (-2 * b, 'y'), (c, '')] if v)
    return s + ' = 0'
K('Equation of a circle', 'circle_complete', 1310, 'The circle C has equation\n{0}\nFind the coordinates of the centre of C and the radius of C.', ['M1 {1}', 'A1 centre {2}', 'A1 radius {3}'], 'Complete the square for x and for y. What you take off moves to the right.', [(gen_c(a, b, r * r), eq(a, b, r * r), P(a, b), r) for a, b, r in [(3, -2, 5), (1, 4, 3), (-2, 5, 6), (6, -1, 4), (-4, -3, 7), (2, 2, 3), (5, -6, 8), (-1, 3, 2)]])
K('Equation of a circle', 'circle_diameter', 1300, 'The points A{0} and B{1} are the ends of a diameter of the circle C.\nFind an equation for C.', ['B1 centre {2}', 'M1 r^2 = {3}', 'A1 {4}'], 'The centre is the midpoint of AB. The radius goes from there to A.',
  [(P(a - p, b - q), P(a + p, b + q), P(a, b), '%d^2 + %d^2 = %d' % (abs(p), abs(q), p * p + q * q), eq(a, b, p * p + q * q)) for a, b, p, q in [(3, 1, 2, 4), (2, 5, 3, 1), (-1, 2, 4, 3), (4, -3, 1, 2), (0, 6, 5, 2), (-2, -1, 3, 5), (5, 3, 6, 1), (1, -4, 2, 3)]])
K('Tangents and chords', 'circle_tangent', 1390, 'The circle C has centre {0}\nThe point P{1} lies on C.\nFind the gradient of the tangent to C at P.', ['M1 the gradient of the radius is {2}', 'A1 the gradient of the tangent is {3}'], 'The tangent is perpendicular to the radius at P.',
  [(P(a, b), P(a + p, b + q), fs(Fr(q, p)), fs(-Fr(p, q))) for a, b, p, q in [(2, 1, 3, 4), (-1, 3, 2, 5), (4, -2, 1, 3), (0, 5, 4, -3), (3, 3, -2, 1), (-4, 0, 5, 2), (1, -6, -3, 7), (6, 2, 2, -4)]])

T('1.3.2 Parametric equations')
K('Parametric curves', 'para_point', 1130, 'The curve C has parametric equations\nx = {0}   y = {1}\nFind the coordinates of the point on C where t = {2}', ['B1 x = {3}', 'B1 ({3}, {4})'], 'Put the value of t into each equation.',
  [('t^2 + 1', '2t - 3', 2, 5, 1), ('3t', 't^3 - 1', -1, -3, -2), ('5 - t', 't^2 + 2t', 3, 2, 15), ('2t^2', '4t + 1', -2, 8, -7), ('t + 6', '12/t', 4, 10, 3), ('t^3', 't^2 - 5', 2, 8, -1), ('4t - 1', '6 - t^2', 3, 11, -3), ('t^2 - t', '3t + 2', -3, 12, -7)])
K('Lines and parametric curves', 'para_axis', 1240, 'The curve C has parametric equations\nx = {0}   y = {1}\nFind the coordinates of the point where C crosses the {2}-axis.', ['M1 {3}, so t = {4}', 'A1 {5}'], 'On the x-axis y = 0, and on the y-axis x = 0. Find t first.',
  [('t + 3', '2t - 8', 'x', 'y = 0', 4, '(7, 0)'), ('t - 2', 't^2 + 1', 'y', 'x = 0', 2, '(0, 5)'), ('t^2 - 1', '3t + 6', 'x', 'y = 0', -2, '(3, 0)'), ('2t + 10', '4 - t', 'y', 'x = 0', -5, '(0, 9)'), ('t^3 + 1', '5 - 5t', 'x', 'y = 0', 1, '(2, 0)'), ('3t - 9', 't^2 - 2t', 'y', 'x = 0', 3, '(0, 3)'), ('6 - t', 't + 4', 'x', 'y = 0', -4, '(10, 0)'), ('4 - 2t', '7t - 1', 'y', 'x = 0', 2, '(0, 13)')])
K('Converting to Cartesian form', 'para_cartesian', 1270, 'The curve C has parametric equations\nx = {0}   y = {1}\nFind a Cartesian equation of C in the form y = f(x)', ['M1 t = {2}', 'A1 y = {3}'], 'Make t the subject of the easier equation, then put it into the other one.',
  [('t + 2', 't^2', 'x - 2', '(x - 2)^2'), ('2t', 't^2 + 1', 'x/2', 'x^2/4 + 1'), ('t - 5', '3t + 1', 'x + 5', '3x + 16'), ('t + 1', '4/t', 'x - 1', '4/(x - 1)'), ('3t', '9t^2 - 6t', 'x/3', 'x^2 - 2x'), ('1 - t', 't^2 + 3', '1 - x', '(1 - x)^2 + 3'), ('t + 4', 't^3 - 2', 'x - 4', '(x - 4)^3 - 2'), ('2t - 1', '6t + 5', '(x + 1)/2', '3x + 8')])
K('Converting to Cartesian form', 'para_circle', 1370, 'The curve C has parametric equations\nx = {0}   y = {1}   0 ≤ t < 2π\nFind a Cartesian equation of C.', ['M1 uses cos^2 t + sin^2 t = 1 with cos t = {2} and sin t = {3}', 'A1 {4}'], 'Get cos t and sin t on their own, then square and add them.',
  [('3 cos t', '3 sin t', 'x/3', 'y/3', 'x^2 + y^2 = 9'), ('5 cos t', '2 sin t', 'x/5', 'y/2', 'x^2/25 + y^2/4 = 1'), ('2 + cos t', 'sin t', 'x - 2', 'y', '(x - 2)^2 + y^2 = 1'), ('4 cos t', '4 sin t - 1', 'x/4', '(y + 1)/4', 'x^2 + (y + 1)^2 = 16'), ('3 cos t', '4 sin t', 'x/3', 'y/4', 'x^2/9 + y^2/16 = 1'), ('1 + 5 cos t', '3 + 5 sin t', '(x - 1)/5', '(y - 3)/5', '(x - 1)^2 + (y - 3)^2 = 25'), ('6 cos t', 'sin t', 'x/6', 'y', 'x^2/36 + y^2 = 1'), ('2 cos t - 4', '2 sin t + 7', '(x + 4)/2', '(y - 7)/2', '(x + 4)^2 + (y - 7)^2 = 4')])

T('1.3.3 Parametric modelling')
WHO = ['boat', 'drone', 'robot', 'cyclist', 'ship', 'toy car', 'swimmer', 'plane']
ST = [(3, 2, 4, -1, 'km', 'hours'), (6, 1, 8, 5, 'm', 'seconds'), (5, 0, 12, 3, 'cm', 'seconds'), (8, -4, 6, 10, 'km', 'hours'), (9, 7, 12, 2, 'km', 'hours'), (15, 6, 8, 0, 'cm', 'seconds'), (4, 5, 3, 9, 'm', 'minutes'), (20, 30, 21, 10, 'km', 'minutes')]
K('Straight-line motion', 'pm_position', 1130, 'The position of a {0} after t {1} is modelled by\nx = {2}   y = {3}\nwhere x and y are distances in {4}.\nFind the coordinates of the {0} when t = {5}', ['M1 x = {6} or y = {7}', 'A1 ({6}, {7})'], 'Put the time into both equations.',
  [(w, u, poly(a, b, v='t'), poly(c, d, v='t'), l, t, a * t + b, c * t + d) for w, (a, b, c, d, l, u), t in zip(WHO, ST, [3, 4, 2, 5, 2, 3, 6, 2])])
K('Straight-line motion', 'pm_speed', 1290, 'A {0} moves in a straight line. Its position after t {1} is modelled by\nx = {2}   y = {3}\nwhere x and y are distances in {4}.\nFind the speed of the {0}.', ['M1 √({5}^2 + {6}^2)', 'A1 {7} {4} per {8}'], 'It moves {5} across and {6} up in each unit of time. Use Pythagoras.',
  [(w, u, poly(a, b, v='t'), poly(c, d, v='t'), l, a, c, int((a * a + c * c) ** 0.5), u[:-1]) for w, (a, b, c, d, l, u) in zip(WHO, ST)])
PR = [(12, 20, 4), (15, 10, 2), (8, 30, 6), (20, 15, 3), (6, 25, 5), (18, 5, 1), (14, 40, 8), (25, 35, 7)]
K('Projectile paths', 'pm_land', 1290, 'A ball is kicked from the origin. After t seconds its position is modelled by\nx = {0}t   y = {1}t - 5t^2\nwhere x and y are in metres and the ground is y = 0\nFind the horizontal distance the ball travels before it lands.', ['M1 {1}t - 5t^2 = 0', 'A1 t = {2}', 'A1 {3} metres'], 'It lands when the height is 0 again. Then put that time into x.', [(u, v, t, u * t) for u, v, t in PR])
K('Projectile paths', 'pm_highest', 1360, 'After t seconds the position of a stone is modelled by\nx = {0}t   y = {1} + {2}t - 5t^2\nwhere x and y are in metres.\nFind the greatest height reached by the stone.', ['M1 dy/dt = {2} - 10t = 0', 'A1 t = {3}', 'A1 {4} metres'], 'The height is greatest when dy/dt = 0. You could complete the square instead.', [(u, h, 10 * t, t, h + 5 * t * t) for u, h, t in [(7, 2, 1), (9, 3, 2), (5, 10, 3), (12, 1, 4), (4, 25, 1), (11, 6, 2), (8, 15, 5), (10, 4, 3)]])
K('Paths and tracks', 'pm_path', 1330, 'The path of a {0} is modelled by\nx = {1}   y = {2}   t ≥ 0\nFind an equation for the path in the form y = mx + c', ['M1 t = {3}', 'A1 y = {4}'], 'Make t the subject of the x equation, then put it into the y equation.',
  [('boat', '2t', '6t + 5', 'x/2', '3x + 5'), ('drone', 't + 1', '4t - 3', 'x - 1', '4x - 7'), ('robot', '5t', '10 - t', 'x/5', '10 - x/5'), ('cyclist', 't - 3', '2t + 1', 'x + 3', '2x + 7'), ('ship', '4t', '8t - 9', 'x/4', '2x - 9'), ('toy car', '3t + 6', 't', '(x - 6)/3', '(x - 6)/3'), ('swimmer', '2t - 1', '4t + 7', '(x + 1)/2', '2x + 9'), ('plane', 't + 8', '20 - 3t', 'x - 8', '44 - 3x')])

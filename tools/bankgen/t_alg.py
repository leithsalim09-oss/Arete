from core import *
R = lambda rng, a, b, ex=(): rng.choice([v for v in range(a, b + 1) if v not in ex])

def lin(a, b):  # a x + b as text
    return fmt(a * x + b)

# ---------------- 1.1.0 Methods of proof ----------------
T = '1.1.0 Methods of proof'
def proof_consec(rng):
    m = rng.choice([2, 3, 4, 6, 8])
    # sum of m consecutive? use: product forms
    kind = rng.choice(['odd', 'mult'])
    a = R(rng, 1, 5); b = R(rng, 1, 7)
    if kind == 'odd':
        e = expand((n + a) ** 2 - (n + a - 1) ** 2) if False else None
        c = rng.choice([2, 4, 6])
        expr = (n + c) ** 2 - n ** 2  # 2cn + c^2 , c even -> multiple of 4
        ex = expand(expr)
        return Q(T, 'Proof by deduction', 'standard', 'Prove that, for all integers n,\n' + fmt(expr) + '\nis a multiple of 4',
                 scheme=[['M1', 'expands: ' + fmt(ex)], ['M1', 'factorises: 4(' + fmt(ex / 4) + ')'], ['A1', 'states that ' + fmt(ex / 4) + ' is an integer, so the expression is a multiple of 4']],
                 expl='Expand, then take out the factor 4.')
    else:
        return Q(T, 'Proof by deduction', 'hard', 'Prove that the product of any three consecutive integers is a multiple of 6',
                 scheme=[['B1', 'writes n(n + 1)(n + 2)'], ['M1', 'at least one of two consecutive integers is even, so the product is a multiple of 2'], ['M1', 'one of any three consecutive integers is a multiple of 3'], ['A1', '2 and 3 are coprime, so the product is a multiple of 6']],
                 expl='Argue divisibility by 2 and by 3 separately.') if rng.random() < 0.15 else None

def proof_exhaust(rng):
    lo = R(rng, 2, 4); hi = lo + R(rng, 3, 4)
    c = R(rng, 1, 9)
    vals = [i * i + c for i in range(lo, hi + 1)]
    if any(isprime(v) for v in vals): return None
    return Q(T, 'Proof by exhaustion', 'easy', 'Prove by exhaustion that n^2 + %d is not prime for any integer n with %d <= n <= %d' % (c, lo, hi),
             scheme=[['M1', 'evaluates n^2 + %d for every n from %d to %d' % (c, lo, hi)], ['A1', ', '.join(str(v) for v in vals) + ' each shown to have a factor other than 1 and itself, with a conclusion']],
             expl='List every case and give a factor of each value.')

def proof_counter(rng):
    stmts = [
        ('"If n is prime, then 2n + 1 is prime"', 'n = 7: 2(7) + 1 = 15 = 3 x 5, not prime'),
        ('"For all real x, x^2 > x"', 'x = 1/2: 1/4 < 1/2 (or x = 1: 1 = 1)'),
        ('"The sum of two irrational numbers is always irrational"', 'sqrt(2) + (-sqrt(2)) = 0, which is rational'),
        ('"n^2 - n + 11 is prime for all positive integers n"', 'n = 11: 121 - 11 + 11 = 121 = 11^2'),
        ('"If a > b then a^2 > b^2"', 'a = 1, b = -2: 1 < 4'),
        ('"2^n + 1 is prime for all positive integers n"', 'n = 3: 9 = 3 x 3'),
        ('"For all real x, (x + 1)^2 > x^2"', 'x = -1: 0 < 1 (any x <= -1/2 works)'),
        ('"The product of two irrational numbers is irrational"', 'sqrt(2) x sqrt(2) = 2'),
    ]
    s, c = rng.choice(stmts)
    return Q(T, 'Disproof by counterexample', 'easy', 'Use a counterexample to show that the statement\n' + s + '\nis false',
             scheme=[['M1', 'a counterexample tried and checked, e.g. ' + c.split(':')[0]], ['A1', c + ', so the statement is false']], style='skill', expl='One counterexample is enough to disprove a statement.')

def proof_contra(rng):
    opts = [
        ('Prove by contradiction that sqrt(2) is irrational', [['B1', 'assume sqrt(2) = a/b with a and b integers with no common factor'], ['M1', 'a^2 = 2b^2 so a^2 is even, so a is even, a = 2c'], ['M1', '4c^2 = 2b^2 so b^2 = 2c^2, so b is even'], ['A1', 'a and b share the factor 2, a contradiction, so sqrt(2) is irrational']], 'exam'),
        ('Prove by contradiction that there are infinitely many prime numbers', [['B1', 'assume there is a finite list of primes p_1, p_2, ..., p_n'], ['M1', 'considers N = p_1 p_2 ... p_n + 1'], ['M1', 'N leaves remainder 1 when divided by every p_i'], ['A1', 'so N is prime or has a prime factor not in the list, a contradiction']], 'exam'),
        ('Prove by contradiction that if n^2 is even, then n is even', [['B1', 'assume n^2 is even and n is odd, n = 2k + 1'], ['M1', 'n^2 = 4k^2 + 4k + 1 = 2(2k^2 + 2k) + 1'], ['A1', 'n^2 is odd, a contradiction, so n is even']], 'standard'),
        ('Prove by contradiction that there is no greatest even number', [['B1', 'assume N is the greatest even number'], ['M1', 'N + 2 is even and greater than N'], ['A1', 'contradiction, so there is no greatest even number']], 'easy'),
        ('Prove by contradiction that there are no integers a and b for which 6a + 3b = 1', [['B1', 'assume integers a and b exist with 6a + 3b = 1'], ['M1', '3(2a + b) = 1 so 2a + b = 1/3'], ['A1', '2a + b is an integer, contradiction']], 'standard'),
        ('Prove by contradiction that sqrt(3) is irrational', [['B1', 'assume sqrt(3) = a/b in lowest terms'], ['M1', 'a^2 = 3b^2 so 3 divides a, a = 3c'], ['M1', '9c^2 = 3b^2 so b^2 = 3c^2 and 3 divides b'], ['A1', 'common factor 3, contradiction']], 'exam'),
        ('Prove by contradiction that, for all real x, if x^3 is irrational then x is irrational', [['B1', 'assume x^3 is irrational and x = p/q is rational'], ['M1', 'x^3 = p^3/q^3, a ratio of integers'], ['A1', 'so x^3 is rational, a contradiction']], 'standard'),
    ]
    q, s, d = rng.choice(opts)
    return Q(T, 'Proof by contradiction', d, q, scheme=s, expl='Assume the opposite, reach something impossible, then conclude.')

def proof_ineq(rng):
    a = R(rng, 2, 6); b = R(rng, 1, 9)
    e = x ** 2 - 2 * a * x + a * a + b
    return Q(T, 'Proof by deduction', 'standard', 'Prove that, for all real values of x,\n' + fmt(e) + ' > 0',
             scheme=[['M1', 'completes the square: (x - %d)^2 + %d' % (a, b)], ['A1', '(x - %d)^2 >= 0 so the expression is at least %d > 0' % (a, b)]], expl='Complete the square.')

def proof_odd(rng):
    c = rng.choice([1, 3, 5, 7])
    return Q(T, 'Proof by exhaustion', 'hard', 'Prove that, for all integers n, n^2 + n + %d is odd' % c,
             scheme=[['M1', 'considers n even, n = 2k: 4k^2 + 2k + %d = 2(2k^2 + k) + %d' % (c, c)], ['M1', 'n odd, n = 2k + 1: 4k^2 + 6k + %d = 2(2k^2 + 3k + %d) + 1' % (c + 2, (c + 1) // 2)], ['A1', '2(...) + %d and 2(...) + 1 are both odd, so n^2 + n + %d is odd for all integers n' % (c, c)]],
             expl='n^2 + n = n(n + 1) is always even, so adding an odd number gives an odd number.')

def proof_sq3(rng):
    m = rng.choice([3, 4, 5])
    if m == 3:
        return Q(T, 'Proof by exhaustion', 'hard', 'Prove that the square of any integer is either a multiple of 3 or one more than a multiple of 3',
                 scheme=[['M1', 'cases n = 3k, 3k + 1, 3k + 2'], ['M1', '(3k)^2 = 3(3k^2), (3k + 1)^2 = 3(3k^2 + 2k) + 1, (3k + 2)^2 = 3(3k^2 + 4k + 1) + 1'], ['A1', 'every integer is one of these, so n^2 is a multiple of 3 or one more than a multiple of 3']])
    if m == 4:
        return Q(T, 'Proof by exhaustion', 'hard', 'Prove that the square of any odd integer is one more than a multiple of 8',
                 scheme=[['B1', 'odd n = 2k + 1'], ['M1', 'n^2 = 4k(k + 1) + 1'], ['M1', 'k(k + 1) is even'], ['A1', 'so 4k(k + 1) is a multiple of 8, conclusion']], expl='The product of consecutive integers is even.')
    return Q(T, 'Proof by exhaustion', 'exam', 'Prove that n^5 - n is a multiple of 5 for all integers n',
             scheme=[['M1', 'considers n = 5k, 5k + 1, 5k + 2, 5k + 3, 5k + 4, or factorises n(n - 1)(n + 1)(n^2 + 1)'], ['M1', 'n = 5k, 5k + 1, 5k + 4: n, n - 1 or n + 1 is a multiple of 5'], ['M1', 'n = 5k + 2: n^2 + 1 = 25k^2 + 20k + 5; n = 5k + 3: n^2 + 1 = 25k^2 + 30k + 10'], ['A1', 'a factor is a multiple of 5 in every case, so n^5 - n is a multiple of 5']])

def register(B):
    for f, c in [(proof_consec, 4), (proof_exhaust, 8), (proof_counter, 8), (proof_contra, 7), (proof_ineq, 6), (proof_odd, 4), (proof_sq3, 3)]:
        B.run(f, c)

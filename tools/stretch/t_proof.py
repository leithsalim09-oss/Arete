"""Stretch set: Proof (1.1.0). Not on the February mock, but it is in the real exam."""
from lib import *

T = Topic('proof', 'Proof', on_mock=False)
S = T.S
sqrt, m = mp.sqrt, mp.mpf


def primes(n): return [p for p in range(2, n) if all(p % d for d in range(2, int(p ** .5) + 1))]


def c():
    x = sqrt(2) + sqrt(3); eq(x + 1 / x, 2 * sqrt(3)); assert abs(x ** 4 - 10 * x * x + 1) < 1e-20
    y = sqrt(3) - sqrt(2); assert abs(y ** 4 - 10 * y * y + 1) < 1e-20
    assert all((n * n % 3 == 0) == (n % 3 == 0) for n in range(500))
S(['1.1.0', '1.2.1', '1.2.5'], 'A sum of two surds', '', [
 ('Prove that, if n is an integer and n^2 is a multiple of 3, then n is a multiple of 3', '''
M1 supposes that n is not a multiple of 3, so n = 3k + 1 or n = 3k + 2 for some integer k
A1 n^2 = 3(3k^2 + 2k) + 1 or n^2 = 3(3k^2 + 4k + 1) + 1
A1 neither is a multiple of 3, which contradicts the given fact, so n is a multiple of 3'''),
 ('Hence prove by contradiction that sqrt(3) is irrational.', '''
B1 assumes that sqrt(3) = p/q, where p and q are integers with no common factor
M1 p^2 = 3q^2, so p^2 is a multiple of 3 and, by part (a), p = 3r
A1 9r^2 = 3q^2, so q^2 = 3r^2 and q is a multiple of 3 as well
A1 p and q have the common factor 3, which is a contradiction, so sqrt(3) is irrational'''),
 ('''x = sqrt(2) + sqrt(3)
Find 1/x in its simplest surd form, and hence prove that x is irrational.''', '''
B1 1/x = (sqrt(3) - sqrt(2))/(3 - 2) = sqrt(3) - sqrt(2)
M1 assumes that x is rational. Then 1/x is rational, and so x + 1/x is rational
A1 x + 1/x = 2sqrt(3), which would make sqrt(3) rational. This contradicts part (b), so x is irrational'''),
 ('Show that x is a root of an equation of the form x^4 + ax^2 + b = 0, where a and b are integers to be found, and write down the other three roots.', '''
M1 x^2 = 5 + 2sqrt(6), so (x^2 - 5)^2 = 24
A1 x^4 - 10x^2 + 1 = 0
B1 the other roots are -sqrt(2) - sqrt(3), sqrt(3) - sqrt(2) and sqrt(2) - sqrt(3)''')],
 'The main idea in part (c), adding the reciprocal, avoids any new divisibility argument but has to be spotted.', c)


def c():
    P = primes(3000)
    assert all((p * p - 1) % 24 == 0 for p in P if p >= 5) and all((p * p + 2) % 3 == 0 for p in P if p >= 5)
    s = set(P); assert [p for p in P if p + 2 in s and p + 4 in s] == [3]
    assert [p for p in P if p < 140 and all((p * p + 2) % d for d in range(2, p + 1))] == [3]
    import itertools
    for q in itertools.combinations([3, 7, 11, 19, 23], 3):
        N = 4 * q[0] * q[1] * q[2] - 1; assert N % 4 == 3 and all(N % z for z in q)
S(['1.1.0', '1.4.3'], 'Facts about primes', '', [
 ('Prove that if p is a prime number greater than 3 then p^2 - 1 is a multiple of 24', '''
M1 p^2 - 1 = (p - 1)(p + 1), and p is odd, so p - 1 and p + 1 are consecutive even numbers
A1 one of them is a multiple of 4, so the product is a multiple of 8
M1 of the three consecutive integers p - 1, p, p + 1 one is a multiple of 3, and it is not p
A1 so (p - 1)(p + 1) is a multiple of both 3 and 8, which have no common factor, and therefore of 24'''),
 ('Prove that 3 is the only prime number p for which p^2 + 2 is also prime.', '''
M1 if p > 3, part (a) gives p^2 + 2 = 24k + 3 = 3(8k + 1), a multiple of 3 that is greater than 3, so it is not prime
A1 p = 2 gives 6, which is not prime, and p = 3 gives 11, which is prime, so p = 3 is the only one'''),
 ('''Every odd number is of the form 4k + 1 or 4k + 3, where k is an integer.
Show that the product of any two numbers of the form 4k + 1 is also of the form 4k + 1''', '''
M1 (4a + 1)(4b + 1) = 16ab + 4a + 4b + 1
A1* = 4(4ab + a + b) + 1, which is of the form 4k + 1 as 4ab + a + b is an integer, cso'''),
 ('''Use proof by contradiction to show that there are infinitely many prime numbers of the form 4k + 3
You may wish to consider N = 4 p_1 p_2 p_3 ... p_n - 1''', '''
B1 assumes that there are only finitely many, p_1, p_2, ..., p_n, and lets N = 4 p_1 p_2 ... p_n - 1
M1 N = 4(p_1 p_2 ... p_n - 1) + 3 is odd and of the form 4k + 3
M1 if every prime factor of N were of the form 4k + 1 then, by part (c), N would be too. So N has a prime factor of the form 4k + 3
A1 that factor must be one of p_1, p_2, ..., p_n, so it divides both N and N + 1, and therefore divides 1. This is a contradiction, so there are infinitely many''')],
 'It goes one step past the proof on the specification that there are infinitely many primes.', c)


def c():
    import random; random.seed(3)
    for _ in range(3000):
        a, b, d = (m(random.random()) + m('.001') for _ in range(3))
        assert (a + b) * (b + d) * (d + a) >= 8 * a * b * d and a * a + b * b + d * d >= a * b + b * d + d * a
        s = a + b + d; assert s / a + s / b + s / d >= 9
    a, b, d = -1, -1, 3; assert a + b + d == 1 and m(1) / a + m(1) / b + m(1) / d < 9
S(['1.1.0', '1.2.2', '1.2.4'], 'A chain of inequalities', '', [
 ('Prove that, for all real numbers a and b, a^2 + b^2 >= 2ab, and state when the two sides are equal.', '''
M1 a^2 + b^2 - 2ab = (a - b)^2
A1 a square is never negative, so a^2 + b^2 >= 2ab, with equality only when a = b'''),
 ('Hence prove that, for all real numbers a, b and c, a^2 + b^2 + c^2 >= ab + bc + ca', '''
M1 uses part (a) three times: a^2 + b^2 >= 2ab, b^2 + c^2 >= 2bc, c^2 + a^2 >= 2ca
A1 the total is 2(a^2 + b^2 + c^2) >= 2(ab + bc + ca), and dividing by 2 gives the result'''),
 ('Prove that, for all positive real numbers a, b and c, (a + b)(b + c)(c + a) >= 8abc', '''
M1 part (a) with sqrt(a) and sqrt(b) in place of a and b gives a + b >= 2sqrt(ab)
M1 multiplies three such inequalities, which is allowed as every side is positive
A1 (a + b)(b + c)(c + a) >= 8sqrt(a^2 b^2 c^2) = 8abc'''),
 ('Given that a, b and c are positive real numbers with a + b + c = 1, prove that 1/a + 1/b + 1/c >= 9', '''
M1 writes 1/a = (a + b + c)/a = 1 + b/a + c/a, and the same for 1/b and 1/c
A1 the total is 3 + (a/b + b/a) + (b/c + c/b) + (c/a + a/c)
M1 a/b + b/a = (a^2 + b^2)/(ab) >= 2, by part (a), and the same for the other two brackets
A1 the total is at least 3 + 2 + 2 + 2 = 9'''),
 ('Use a counter example to show that the result in part (d) is not always true if a, b and c are real numbers that are not all positive.', '''
M1 chooses non-zero values with sum 1 that are not all positive, for example a = -1, b = -1, c = 3
A1 1/a + 1/b + 1/c = -1 - 1 + 1/3 = -5/3, which is less than 9''')],
 'Each part is short, but each one needs the earlier inequality to be applied to something new.', c)


def c():
    assert {n * n % 4 for n in range(50)} == {0, 1}
    r = [int('1' * k) for k in range(2, 30)]; assert all(x % 4 == 3 and int(x ** .5 + .5) ** 2 != x for x in r[:12])
    for a in range(1, 90):
        for b in range(a, 90):
            n = a * a + b * b
            if n % 4 == 0 and int((n // 4) ** .5 + .5) ** 2 == n // 4: assert a % 2 == b % 2 == 0
            if int(n ** .5 + .5) ** 2 == n: assert a % 3 == 0 or b % 3 == 0
            assert n % 3 or int((n // 3) ** .5 + .5) ** 2 != n // 3
S(['1.1.0', '1.4.3'], 'Remainders and squares', '', [
 ('Prove that when a square number is divided by 4 the remainder is 0 or 1', '''
M1 n = 2k gives n^2 = 4k^2, and n = 2k + 1 gives n^2 = 4k^2 + 4k + 1
A1 these are 4(k^2), with remainder 0, and 4(k^2 + k) + 1, with remainder 1, and every integer is one of the two types'''),
 ('Hence prove that none of the numbers 11, 111, 1111, 11111, ... is a square number.', '''
M1 each number is 100N + 11 for some integer N >= 0
A1 = 4(25N + 2) + 3, so it has remainder 3 when divided by 4 and, by part (a), it is not a square'''),
 ('''The integers a, b and c satisfy a^2 + b^2 = 4c^2
Prove that a and b are both even.''', '''
M1 assumes that a and b are not both even, so one or both of them is odd
A1 if exactly one is odd then, by part (a), a^2 + b^2 has remainder 1 when divided by 4, and if both are odd it has remainder 2
A1 4c^2 has remainder 0, which is a contradiction in both cases, so a and b are both even'''),
 ('''Prove that if a^2 + b^2 = d^2, where a, b and d are positive integers, then at least one of a and b is a multiple of 3''', '''
M1 if n = 3k + 1 or n = 3k + 2, then n^2 has remainder 1 when divided by 3, and if n = 3k the remainder is 0
M1 assumes that a and b are both not multiples of 3, so a^2 + b^2 has remainder 2 when divided by 3
A1 no square has remainder 2 when divided by 3, which is a contradiction, so the result is true'''),
 ('Hence prove by contradiction that there are no positive integers a, b and c, with no common factor greater than 1, for which a^2 + b^2 = 3c^2', '''
M1 assumes that such integers exist. The right-hand side is a multiple of 3, and from part (d) this needs a^2 and b^2 both to have remainder 0, so a and b are both multiples of 3
M1 a = 3r and b = 3s give 9r^2 + 9s^2 = 3c^2, so c^2 = 3(r^2 + s^2)
A1 c^2 is a multiple of 3, so c is as well and 3 divides all of a, b and c. This is a contradiction, so there are none''')],
 'Remainders are used five times, and the student has to choose what to divide by.', c)

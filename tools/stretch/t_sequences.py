"""Stretch set: Sequences and series (1.4.0 to 1.4.6)."""
from lib import *

T = Topic('sequences', 'Sequences and series')
S = T.S
pi, sqrt, ln, e, m = mp.pi, mp.sqrt, mp.log, mp.e, mp.mpf


def c():
    u = m(1)
    for n in range(1, 12):
        eq(u, 2 * (3 * m(5) ** (n - 1) - 1) / (3 * m(5) ** (n - 1) + 1))
        assert (2 - u < m('1e-6')) == (n >= 10)
        u = (3 * u + 4) / (u + 3)
S(['1.4.1', '1.4.4', '1.6.4', '1.2.5'], 'A hidden geometric sequence', SHOW + '''A sequence is defined by
u_1 = 1 and u_(n+1) = (3u_n + 4)/(u_n + 3)''', [
 ('Find the two values of the constant L for which u_n = L would give a constant sequence.', '''
M1 L(L + 3) = 3L + 4, so L^2 = 4
A1 L = 2 and L = -2'''),
 ('''v_n = (u_n - 2)/(u_n + 2)
Show that v_1, v_2, v_3, ... is a geometric sequence, stating its first term and common ratio.''', '''
M1 u_(n+1) - 2 = (3u_n + 4 - 2u_n - 6)/(u_n + 3) = (u_n - 2)/(u_n + 3)
A1 u_(n+1) + 2 = (5u_n + 10)/(u_n + 3)
A1 v_(n+1) = (u_n - 2)/(5(u_n + 2)) = (1/5)v_n
B1 first term (1 - 2)/(1 + 2) = -1/3 and common ratio 1/5'''),
 ('Hence show that u_n = 2(3 x 5^(n-1) - 1)/(3 x 5^(n-1) + 1)', '''
M1 u_n - 2 = v_n (u_n + 2), so u_n = 2(1 + v_n)/(1 - v_n)
A1* v_n = -1/(3 x 5^(n-1)), and multiplying top and bottom by 3 x 5^(n-1) gives the result, cso'''),
 ('Find the least value of n for which u_n differs from 2 by less than 10^(-6)', '''
M1 2 - u_n = 4/(3 x 5^(n-1) + 1) < 10^(-6)
M1 5^(n-1) > (4 x 10^6 - 1)/3, so n - 1 > ln(1333333)/ln 5 = 8.76...
A1 n = 10''')],
 'The recurrence is neither arithmetic nor geometric until it is rewritten around its two fixed values.', c)


def c():
    x = m('.4')
    for n in (1, 5, 9): eq(sum(r * x ** (r - 1) for r in range(1, n + 1)), (1 - (n + 1) * x ** n + n * x ** (n + 1)) / (1 - x) ** 2)
    eq(sum(m(r) / 3 ** r for r in range(1, 90)), .75); eq(sum(m(2 * r - 1) / 3 ** r for r in range(1, 90)), 1)
    a, d = m(5), m(2); eq(sum((a + (r - 1) * d) * x ** (r - 1) for r in range(1, 200)), a / (1 - x) + d * x / (1 - x) ** 2)
S(['1.4.4', '1.4.2', '1.4.6', '1.4.3'], 'Arithmetic times geometric', SHOW + '''S_n = 1 + 2x + 3x^2 + ... + n x^(n-1), where 0 < x < 1''', [
 ('By considering S_n - x S_n, show that S_n = (1 - x^n)/((1 - x)^2) - (n x^n)/(1 - x)', '''
M1 x S_n = x + 2x^2 + ... + (n - 1)x^(n-1) + n x^n
A1 S_n - x S_n = 1 + x + x^2 + ... + x^(n-1) - n x^n
M1 (1 - x)S_n = (1 - x^n)/(1 - x) - n x^n
A1* dividing by 1 - x gives the result, cso'''),
 ('Given that n x^n -> 0 as n -> infinity, find the sum to infinity of the series 1 + 2x + 3x^2 + ..., and explain how the binomial expansion confirms your answer.', '''
B1 1/((1 - x)^2)
B1 (1 - x)^(-2) = 1 + (-2)(-x) + ((-2)(-3)/(2!))(-x)^2 + ... = 1 + 2x + 3x^2 + ..., valid for |x| < 1'''),
 ('Hence find the exact value of the sum to infinity 1/3 + 3/9 + 5/27 + 7/81 + ...', '''
M1 the terms are (2r - 1)/3^r, so the sum is twice the sum of r/3^r, less the sum of 1/3^r
M1 the sum of r/3^r is (1/3) x 1/((1 - 1/3)^2) = 3/4
A1 2 x 3/4 - 1/2 = 1'''),
 ('''An arithmetic sequence has first term a and common difference d. Each term is multiplied by the corresponding term of the geometric sequence 1, x, x^2, x^3, ... with 0 < x < 1
Show that the sum to infinity of the products is a/(1 - x) + (dx)/((1 - x)^2)''', '''
M1 the products are (a + (r - 1)d)x^(r-1), giving a(1 + x + x^2 + ...) + d(x + 2x^2 + 3x^3 + ...)
M1 the second bracket is x(1 + 2x + 3x^2 + ...)
A1* a/(1 - x) + (dx)/((1 - x)^2), cso''')],
 'The proof of the geometric sum has to be adapted to a series that is not geometric.', c)


def c():
    ways = [(a, k) for k in range(2, 106) for a in range(1, 106) if k * (2 * a + k - 1) == 210]
    assert sorted(ways) == sorted([(52, 2), (34, 3), (19, 5), (15, 6), (12, 7), (6, 10), (1, 14)])
    for N in (2, 4, 8, 16, 64, 256): assert not [1 for k in range(2, N) for a in range(1, N) if k * (2 * a + k - 1) == 2 * N]
S(['1.4.3', '1.1.0', '1.2.3'], 'Runs of consecutive integers', '''The sum of k consecutive positive integers, the first of which is a, is N. Here k >= 2''', [
 ('Show that k(2a + k - 1) = 2N', '''
M1 N = (k/2)(2a + (k - 1) x 1)
A1* multiplying by 2 gives k(2a + k - 1) = 2N'''),
 ('Prove that one of k and 2a + k - 1 is odd and the other is even, and that 2a + k - 1 > k', '''
M1 their difference is 2a - 1
A1 2a - 1 is odd, so one of them is odd and one is even
A1 a >= 1, so 2a - 1 >= 1 > 0 and 2a + k - 1 is the larger'''),
 ('Hence find all the ways of writing 105 as the sum of two or more consecutive positive integers.', '''
M1 k(2a + k - 1) = 210, with k the smaller factor and k >= 2
A1 k = 2, 3, 5, 6, 7, 10, 14, with 2a + k - 1 = 105, 70, 42, 35, 30, 21, 15
M1 a = (210/k - k + 1)/2 for each
A1 starting at a = 52 (2 terms), 34 (3 terms), 19 (5 terms), 15 (6 terms), 12 (7 terms), 6 (10 terms) and 1 (14 terms): seven ways'''),
 ('Prove that no power of 2 can be written as the sum of two or more consecutive positive integers.', '''
M1 if N = 2^m then k(2a + k - 1) = 2^(m+1)
A1 one of the two factors is odd, and the only odd factor of 2^(m+1) is 1
A1 but k >= 2 and 2a + k - 1 > k, so neither factor is 1, which is a contradiction. So no power of 2 can be written this way''')],
 'The sum formula is used on whole numbers, so factors and odd or even decide everything.', c)


def c():
    a = m(7); d = 2 * a; ap = lambda n: a + (n - 1) * d
    eq(ap(5) ** 2, ap(2) * ap(14)); eq(ap(5) / ap(2), 3); eq(ap(41), 81 * a)
    for k in range(1, 7):
        n = (3 ** k + 1) // 2; eq(ap(n), a * 3 ** k); eq(sum(ap(i) for i in range(1, n + 1)), a * n * n)
    assert [k for k in range(1, 12) if ((3 ** k + 1) // 2) ** 2 > 10 ** 6][0] == 7
S(['1.4.4', '1.4.3', '1.6.4', '1.1.0'], 'A geometric sequence inside an arithmetic one', SHOW + '''An arithmetic sequence has first term a and common difference d, where a > 0 and d != 0
Its 2nd, 5th and 14th terms, in that order, are the first three terms of a geometric sequence.''', [
 ('Show that d = 2a, and find the common ratio of the geometric sequence.', '''
M1 (a + 4d)^2 = (a + d)(a + 13d)
A1 8ad + 16d^2 = 14ad + 13d^2, so 3d^2 = 6ad
A1* d != 0, so d = 2a, cso
B1 common ratio 9a/(3a) = 3'''),
 ('Prove that every term of the geometric sequence is a term of the arithmetic sequence.', '''
M1 the nth term of the arithmetic sequence is a + 2a(n - 1) = (2n - 1)a, which gives every positive odd multiple of a
A1 the kth term of the geometric sequence is 3a x 3^(k-1) = 3^k a
A1 3^k is a product of odd numbers, so it is odd, and 3^k = 2n - 1 with n = (3^k + 1)/2, a positive integer'''),
 ('''The kth term of the geometric sequence is the term in position N of the arithmetic sequence.
Show that the sum of the first N terms of the arithmetic sequence is (a/4)(3^k + 1)^2''', '''
M1 S_N = (N/2)(2a + (N - 1)2a) = aN^2
A1* N = (3^k + 1)/2 gives (a/4)(3^k + 1)^2, cso'''),
 ('Given that a = 1, find the smallest value of k for which this sum is greater than one million.', '''
M1 (3^k + 1)^2 > 4 x 10^6, so 3^k > 1999
A1 k > ln 1999/ln 3 = 6.92, so k = 7''')],
 'The link between the two sequences has to be proved for every term, not just the three that are given.', c)


def c():
    for r in range(0, 9):
        co = m(1)
        for j in range(r): co *= (m(-1) / 2 - j) * (-4) / (j + 1)
        eq(co, mp.binomial(2 * r, r))
    ap = 1 + m('.04') + m('.0024') + m('.00016'); eq(ap, m('1.04256')); eq(m('4.6') * ap, m('4.795776'))
    err = sqrt(23) - m('4.795776'); assert 0 < err < m('4.6') * m('.08') ** 4 / m('.92') < m('.00021')
S(['1.4.6', '1.4.4', '1.4.0', '1.1.0'], 'How good is the approximation?', SHOW + '''f(x) = (1 - 4x)^(-1/2), |x| < 1/4''', [
 ('Find the first four terms, in ascending powers of x, of the binomial expansion of f(x).', '''
M1 1 + (-1/2)(-4x) + ((-1/2)(-3/2)/(2!))(-4x)^2 + ((-1/2)(-3/2)(-5/2)/(3!))(-4x)^3
A1 1 + 2x + 6x^2
A1 + 20x^3'''),
 ('Show that the coefficient of x^r in the expansion is ((2r)!)/((r!)^2)', '''
M1 the coefficient is (-1/2)(-3/2)(-5/2)...(-(2r - 1)/2) x ((-4)^r)/(r!)
A1 the r minus signs cancel and 4^r/2^r = 2^r, leaving 2^r (1 × 3 × 5 × ... × (2r - 1))/(r!)
M1 multiplies top and bottom by r!, and uses 2^r x r! = 2 × 4 × 6 × ... × 2r
A1* (1 × 2 × 3 × ... × 2r)/((r!)^2) = ((2r)!)/((r!)^2), cso'''),
 ('Use your expansion in part (a) with x = 1/50 to show that sqrt(23) is approximately 4.795776', '''
M1 f(1/50) = (23/25)^(-1/2) = 5/sqrt(23), and the expansion gives 1 + 0.04 + 0.0024 + 0.00016 = 1.04256
A1* sqrt(23) = 23/sqrt(23) = (23/5) x 1.04256 = 4.795776, cso'''),
 ('''You may assume that ((2r)!)/((r!)^2) < 4^r for r >= 1
By comparing the terms that were left out with a geometric series, prove that sqrt(23) = 4.796 correct to 3 decimal places.''', '''
M1 the terms left out are positive, and the term in x^r is less than (4x)^r = 0.08^r
M1 their total is less than 0.08^4 + 0.08^5 + ... = 0.08^4/(1 - 0.08) = 0.0000445...
A1 so 4.795776 < sqrt(23) < 4.795776 + (23/5) x 0.0000446 < 4.79599
A1 both ends round to 4.796, so sqrt(23) = 4.796 to 3 decimal places''')],
 'It asks for a general term and then a proof of accuracy, where a normal question stops at the estimate.', c)


def c():
    from math import comb
    a = lambda n: [comb(n, r) * 3 ** (n - r) * 2 ** r for r in range(n + 1)]
    A = a(15); assert A.index(max(A)) == 6 and A.count(max(A)) == 1
    for n in range(2, 40): B = a(n); assert (B.count(max(B)) == 2) == (n % 5 == 4), n
    assert sum(A[1::2]) == (5 ** 15 - 1) // 2
    assert [n for n in range(2, 40) if a(n)[2] == 2 * a(n)[1] * 1] == [7]
S(['1.4.0', '1.2.4', '1.1.0'], 'The largest coefficient', '''The binomial expansion of (3 + 2x)^n, where n is a positive integer, is
a_0 + a_1 x + a_2 x^2 + ... + a_n x^n''', [
 ('Show that (a_(r+1))/(a_r) = 2(n - r)/(3(r + 1)) for r = 0, 1, 2, ..., n - 1', '''
M1 a_r = ((n!)/(r!(n - r)!)) 3^(n-r) 2^r
M1 (a_(r+1))/(a_r) = (r!(n - r)!)/((r + 1)!(n - r - 1)!) x (2/3)
A1* = (n - r)/(r + 1) x (2/3) = 2(n - r)/(3(r + 1)), cso'''),
 ('Given that n = 15, find the value of r for which a_r is greatest.', '''
M1 a_(r+1) > a_r when 2(15 - r) > 3(r + 1)
A1 5r < 27, so the coefficients increase up to a_6, from r = 5, and decrease after that
A1 r = 6'''),
 ('Find the condition on n for the two greatest coefficients in the expansion of (3 + 2x)^n to be equal.', '''
M1 a_(r+1) = a_r when 2(n - r) = 3(r + 1), so 2n = 5r + 3
A1 5r + 3 must be even, so r is odd: r = 2s + 1 gives n = 5s + 4
A1 n is 4 more than a multiple of 5, that is n = 4, 9, 14, ... (s = 0, 1, 2, ...)'''),
 ('Given that n = 15, use two suitable values of x to find the exact value of a_1 + a_3 + a_5 + ... + a_15, giving your answer in the form (p^q - 1)/2', '''
M1 x = 1 gives a_0 + a_1 + a_2 + ... = 5^15, and x = -1 gives a_0 - a_1 + a_2 - ... = 1^15 = 1
M1 subtracts, so the even terms cancel: 2(a_1 + a_3 + ... + a_15) = 5^15 - 1
A1 (5^15 - 1)/2''')],
 'No coefficient is ever calculated. The ratio of neighbours does all the work.', c)


def c():
    B = m(200000); P = m(1000); n = 0
    L = lambda n: 200000 * m('1.005') ** n - P * (m('1.005') ** n - m('1.002') ** n) / m('.003')
    while B > 0:
        eq(B, L(n), 1e-9); B = B * m('1.005') - P * m('1.002') ** n; n += 1
    assert n == 307, n
    for Q, ok in ((590, False), (610, True)):
        b = m(200000)
        for i in range(6000):
            b = b * m('1.005') - Q * m('1.002') ** i
            if b <= 0: break
        assert (b <= 0) == ok
S(['1.4.5', '1.4.4', '1.6.4', '1.2.10'], 'A loan with growing repayments', SHOW + '''A loan of £200 000 is repaid monthly. At the end of each month 0.5% interest is added to the amount owed, and then a repayment is made.
The first repayment is £P, and each repayment after that is 0.2% more than the one before.
The amount owed immediately after the nth repayment is £B_n''', [
 ('Show that B_3 = 200000(1.005)^3 - P(1.005^2 + 1.005 x 1.002 + 1.002^2)', '''
M1 B_1 = 200000(1.005) - P and B_2 = 1.005B_1 - 1.002P
A1* B_3 = 1.005B_2 - 1.002^2 P, which gives the result'''),
 ('Show that B_n = 200000(1.005)^n - (1000P/3)(1.005^n - 1.002^n)', '''
M1 the bracket for n repayments is 1.005^(n-1) + 1.005^(n-2) x 1.002 + ... + 1.002^(n-1)
A1 a geometric series of n terms with first term 1.005^(n-1) and common ratio 1.002/1.005
M1 the sum is (1.005^(n-1) (1 - (1.002/1.005)^n))/(1 - 1.002/1.005) = (1.005^n - 1.002^n)/(1.005 - 1.002)
A1* 1/0.003 = 1000/3, giving the result, cso'''),
 ('Given that P = 1000, find the number of repayments needed to clear the loan.', '''
M1 B_n <= 0: 200000(1.005)^n <= (1000000/3)(1.005^n - 1.002^n)
M1 collects terms: (1.005/1.002)^n >= 2.5
A1 n >= (ln 2.5)/(ln(1.005/1.002)) = 306.5..., so 307 repayments'''),
 ('Find the set of values of P for which, according to the model, the loan is never paid off.', '''
M1 B_n = 1.005^n (200000 - 1000P/3) + (1000P/3)(1.002)^n, which stays positive for every n if the first bracket is not negative
A1 1000P/3 <= 200000, so 0 < P <= 600 (if P > 600 the first term is negative and grows faster in size, so the loan is paid off)''')],
 'The repayments change every month, so the usual geometric series has a ratio made of two growth rates.', c)


def c():
    co = [1, 0, -1, 0]; s = lambda N: sum(r * r * co[r % 4] for r in range(1, N + 1))
    for n in (1, 2, 9): assert s(4 * n) == 8 * n * n + 4 * n
    assert s(102) == -5304 and [n for n in range(1, 99) if s(4 * n) > 10000][0] == 36
    for n in (1, 3): assert 5 * sum(2 ** r * co[r % 4] for r in range(1, 4 * n + 1)) == 4 * (16 ** n - 1)
S(['1.4.2', '1.4.1', '1.4.3', '1.4.4', '1.5.2'], 'A sum with a rhythm', SHOW + '''u_r = r^2 cos((r pi)/2), where r is a positive integer.''', [
 ('Write down the values of u_1, u_2, u_3 and u_4, and explain why cos((r pi)/2) is a periodic sequence of order 4', '''
B1 0, -4, 0, 16
B1 cos(((r + 4)pi)/2) = cos((r pi)/2 + 2pi) = cos((r pi)/2), and the values 0, -1, 0, 1 do not repeat sooner'''),
 ('Show that sum_(r=1)^(4n) u_r = 4n(2n + 1)', '''
M1 groups the terms in fours: the kth group has sum (4k)^2 - (4k - 2)^2
A1 = 2(8k - 2) = 16k - 4
M1 the sum from k = 1 to n is an arithmetic series: (n/2)(12 + 16n - 4)
A1* = n(8n + 4) = 4n(2n + 1), cso'''),
 ('Find the exact value of sum_(r=1)^102 u_r', '''
M1 102 = 4 x 25 + 2: the first 100 terms have sum 100 x 51 = 5100
A1 u_101 = 0 and u_102 = -102^2 = -10404, so the sum is -5304'''),
 ('Find, in terms of n, the sum sum_(r=1)^(4n) 2^r cos((r pi)/2)', '''
M1 only even values of r count: -2^2 + 2^4 - 2^6 + ... + 2^(4n)
A1 a geometric series with first term -4, common ratio -4 and 2n terms
M1 -4(1 - (-4)^(2n))/(1 + 4)
A1 (4/5)(16^n - 1)''')],
 'Neither sum is a standard series until the terms are grouped by the period.', c)

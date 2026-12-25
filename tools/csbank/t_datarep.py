"""Data representation: the number block every Component 2 paper has (10 to 22 marks; 2019 Q2, Oct 2020 Q7, Oct 2021
Q10, 2023 Q8, SAM Q1 and Q7). Every bit pattern, value and error is computed here, never typed. Formats follow the
papers: mantissa and exponent both in two's complement, binary point straight after the leftmost mantissa bit."""
import random
from fractions import Fraction as F
from core import base, pts

TOPIC = 'Data representation'
NB, FP, TC, TH = 'Binary and hexadecimal arithmetic', 'Floating point', "Two's complement and shifts", 'Representation theory'

def tc(n, bits=8):
    assert -(1 << (bits - 1)) <= n < (1 << (bits - 1)), (n, bits)
    return format(n & ((1 << bits) - 1), '0%db' % bits)

def ub(n, bits=8):
    assert 0 <= n < (1 << bits)
    return format(n, '0%db' % bits)

def sval(b):
    v = int(b, 2)
    return v - (1 << len(b)) if b[0] == '1' else v

def binstr(v):
    """exact binary of a positive Fraction with a short fractional part: 45.75 -> 101101.11"""
    v = F(v)
    ip, fp = int(v), v - int(v)
    s = format(ip, 'b') if ip else '0'
    if fp:
        s += '.'
        while fp:
            fp *= 2
            s += '1' if fp >= 1 else '0'
            if fp >= 1: fp -= 1
            assert len(s) < 40
    return s

def dec(v):
    v = F(v)
    if v.denominator == 1: return str(v.numerator)
    k = next((k for k in range(1, 13) if (v * 10 ** k).denominator == 1), 6)  # exact: 0.193359375, not 0.193359
    s = '%.*f' % (k, float(v))
    return s.rstrip('0')

def fp_encode(v, m, e):
    """positive v -> (mantissa bits, exponent bits, E); None if it cannot be stored exactly"""
    v = F(v)
    E = 0
    while v / F(2) ** E >= 1: E += 1
    while v / F(2) ** E < F(1, 2): E -= 1
    M = v / F(2) ** E * (1 << (m - 1))
    if M.denominator != 1 or not (-(1 << (e - 1)) <= E < (1 << (e - 1))): return None
    return tc(int(M), m), tc(E, e), E

def fp_value(mb, eb):
    return F(sval(mb)) / (1 << (len(mb) - 1)) * F(2) ** sval(eb)

def fp_nearest(v, m, e):
    v = F(v)
    E = 0
    while v / F(2) ** E >= 1: E += 1
    M = round(v / F(2) ** E * (1 << (m - 1)))
    if M >= (1 << (m - 1)): return None
    return tc(M, m), tc(E, e), E

FMT = {(12, 4): 'Mantissa: 12 bits in two\'s complement form. The binary point in the mantissa is immediately after the left bit.\nExponent: 4 bits in two\'s complement form.',
       (10, 6): 'Mantissa: 10 bits in two\'s complement form. The binary point in the mantissa is immediately after the left bit.\nExponent: 6 bits in two\'s complement form.',
       (12, 8): 'Mantissa: 12 bits in two\'s complement form. The binary point in the mantissa is immediately after the left bit.\nExponent: 8 bits in two\'s complement form.',
       (16, 4): 'Mantissa: 16 bits in two\'s complement form. The binary point in the mantissa is immediately after the left bit.\nExponent: 4 bits in two\'s complement form.',
       (10, 4): 'Mantissa: 10 bits in two\'s complement form. The binary point in the mantissa is immediately after the left bit.\nExponent: 4 bits in two\'s complement form.',
       (8, 4): 'Mantissa: 8 bits in two\'s complement form. The binary point in the mantissa is immediately after the left bit.\nExponent: 4 bits in two\'s complement form.'}

def fp_stem(m, e, intro='In a certain computer system, real numbers are stored in floating point form using %d bits as shown.'):
    return (intro % (m + e)) + '\n' + FMT[(m, e)]

# values used on real papers (2017 to 2023 and the SAM): never reused, so a bank question is never a copy
REAL = {F(x) for x in ('65.75', '37.625', '231.625', '139.6', '45.75', '26.25', '26.75', '22.75', '18.5', '21.25', '-152', '61.875')}

# ---------- generators: each returns (part text, scheme rows, worked note) ----------
def g_hexadd(rng):
    while True:
        a, b = rng.randint(5, 0x6F), rng.randint(5, 0x6F)
        if a + b < 128 and (a & b) and a != b and (a > 15 or b > 15 or rng.random() < 0.4): break
    ha, hb = format(a, 'X'), format(b, 'X')
    q = 'Convert the hexadecimal numbers %s and %s into two 8 bit binary numbers. Using binary addition, calculate the sum of these two numbers. You must show all of your working.' % (base(ha, 16), base(hb, 16))
    rows = [['1', '%s = %s' % (base(ha, 16), ub(a))], ['1', '%s = %s' % (base(hb, 16), ub(b))], ['1', 'binary addition set out in columns with the carries shown'], ['1', 'sum = %s (= %d₁₀, %s₁₆)' % (ub(a + b), a + b, format(a + b, 'X'))]]
    return q, rows, 'Each hex digit is 4 bits: %s = %s, %s = %s.' % (ha, ' '.join(format(int(c, 16), '04b') for c in ha.zfill(2)), hb, ' '.join(format(int(c, 16), '04b') for c in hb.zfill(2)))

def g_tchexadd(rng):
    while True:
        a, b = rng.randint(0x11, 0x5F), rng.randint(0x11, 0x5F)
        if a != b and abs(b - a) > 2: break
    q = 'Convert -%s and %s into 8-bit two\'s complement binary numbers, then add them together. You must show all of your working.' % (base(format(a, 'X'), 16), base(format(b, 'X'), 16))
    rows = [['1', '-%s = -%d₁₀ = %s' % (format(a, 'X'), a, tc(-a))], ['1', '%s = %d₁₀ = %s' % (format(b, 'X'), b, tc(b))], ['1', 'binary addition shown with carries; any carry out of the 8th bit is ignored'], ['1', 'result %s (= %d₁₀)' % (tc(b - a), b - a)]]
    return q, rows, 'To make -%d: write %d in binary (%s), flip every bit and add 1.' % (a, a, ub(a))

def g_tcdemo(rng):
    while True:
        a, b = rng.randint(9, 60), rng.randint(20, 90)
        if b - a > 3: break
    q = 'Using 8-bit two\'s complement binary numbers, demonstrate that %s is the result of the binary addition of -%s and %s. Give your result in binary format in 8 bits.' % (base(b - a, 10), base(a, 10), base(b, 10))
    rows = [['1', '%d = %s' % (b, tc(b))], ['1', '-%d = %s' % (a, tc(-a))], ['1', 'sum %s = %d, carry out of the 8th bit ignored' % (tc(b - a), b - a)]]
    return q, rows, ''

def g_shiftr(rng):
    n = -rng.choice([x for x in range(12, 100) if x % 4 == 0 or rng.random() < 0.3])
    r1, r2 = n >> 1, n >> 2
    q = 'Copy the table below into your answer booklet. Complete the table to show the effect of an arithmetic shift right of two places of the 8-bit binary representation in two\'s complement of %s.\n| Original value | After 1 shift | After 2 shifts |' % base(n, 10)
    rows = [['1', 'original value %s' % tc(n)], ['1', 'after 1 shift %s (the sign bit 1 is copied in)' % tc(r1)], ['1', 'after 2 shifts %s' % tc(r2)]]
    return q, rows, 'An arithmetic shift right copies the sign bit into the left, so the number stays negative. Each place halves the value (rounding down): %d, %d, %d.' % (n, r1, r2)

def g_shiftl(rng):
    n = rng.randint(3, 31)
    k = rng.choice([1, 2] if n > 15 else [1, 2, 3])
    q = 'The 8-bit binary number %s represents %s. Show how a binary shift can be used to multiply this number by %d, giving your answer in 8 bits.' % (ub(n), base(n, 10), 1 << k)
    rows = [['1', 'shift left %d place%s: %s (= %d)' % (k, '' if k == 1 else 's', ub(n << k), n << k)]]
    return q, rows, ''

def g_overflow(rng):
    n = rng.choice([x for x in range(65, 127) if (x << 2) & 0x100 or (x << 2) & 0x80])
    q = 'An arithmetic shift left of two places is applied to the 8-bit two\'s complement number %s. Explain what happens and what could be done about it.' % ub(n)
    res = ub((n << 2) & 0xFF)
    r = n * 4 & 0xFF
    r -= 256 if r > 127 else 0
    rows = [['1', 'the result is %s, which is %d instead of %d: the left-hand 1 has been shifted out of the 8 bits, so overflow has occurred' % (res, r, n * 4)], ['1', 'more bits are needed to store the result, or the overflow flag must be checked and an error reported']]
    return q, rows, '%s x 4 = %d, which is bigger than 127, the largest 8-bit two\'s complement value.' % (n, n * 4)

def g_fpto(rng, m, e):
    while True:
        ip = rng.randint(9, 200 if e > 4 or m > 12 else 120)
        fr = rng.choice([F(1, 4), F(3, 4), F(1, 2), F(5, 8), F(3, 8), F(7, 8), F(1, 8)])
        v = ip + fr
        enc = fp_encode(v, m, e)
        if enc and enc[2] >= 3 and v not in REAL: break
    mb, eb, E = enc
    q = 'Clearly showing your working, convert %s into this format.' % base(dec(v), 10)
    if m + e >= 20:
        rows = [['1', '%s = %s₂' % (dec(v), binstr(v))], ['1', 'normalised: 0.%s x 2^%d' % (binstr(v).replace('.', ''), E)], ['1', 'mantissa %s' % mb], ['1', 'exponent %s (= %d)' % (eb, E)]]
    else:
        rows = [['1', '%s = %s₂' % (dec(v), binstr(v))], ['1', 'point moved %d places, so exponent %s' % (E, eb)], ['1', 'mantissa %s, giving %s %s' % (mb, mb, eb)]]
    return q, rows, 'The mantissa starts 01, so it is normalised and positive. The exponent is how many places the point moved left.', v

def g_fpfrom(rng, neg=False):
    while True:
        mb = '01' + ''.join(rng.choice('01') for _ in range(6))
        E = rng.randint(-3, -1) if neg else rng.randint(2, 7)
        v = fp_value(mb, tc(E, 4))
        if v in REAL: continue
        if mb[-1] == '1' or rng.random() < 0.3: break
    eb = tc(E, 4)
    q = 'In a different computer system, real numbers are stored using an 8-bit signed mantissa and a 4-bit signed exponent, both in two\'s complement, with the binary point straight after the left bit of the mantissa. Clearly showing your working, calculate the decimal value of 0.%s %s₂' % (mb[1:], eb)
    rows = [['1', 'exponent %s = %+d' % (eb, E)], ['1', 'point moved %d place%s %s: %s' % (abs(E), '' if abs(E) == 1 else 's', 'right' if E > 0 else 'left', binstr(v))], ['1', 'value %s' % dec(v)]]
    return q, rows, 'A negative exponent moves the point to the left, so the number is less than one half.' if neg else 'A positive exponent moves the point to the right.'

def g_inexact(rng):
    m, e = rng.choice([(10, 6), (10, 4), (12, 8), (8, 4)])
    while True:
        ip = rng.randint(70, 250) if m == 10 else rng.randint(300, 1000) if m == 12 else rng.randint(9, 30)
        fr = rng.choice([F(1, 10), F(3, 10), F(6, 10), F(7, 10), F(2, 10), F(9, 10)])
        v = ip + fr
        enc = fp_nearest(v, m, e)
        if v in REAL or not enc or fp_encode(v, m, e): continue
        mb, eb, E = enc
        if E >= (1 << (e - 1)): continue
        st = fp_value(mb, eb)
        if abs(st - v) > 0 and st != v: break
    ab = abs(v - st)
    step = F(2) ** (E - m + 1)  # the gap between neighbouring stored values
    lo = st if st < v else st - step
    assert lo < v < lo + step and ab <= step / 2
    rel = ab / v * 100
    head = fp_stem(m, e, 'In a computer system, real numbers are stored in floating point form using %d bits.')
    a = ('i', 'It is not possible to store %s with complete accuracy. Find the most accurate representation possible using this format.' % base(dec(v), 10),
         [['1', 'integer part %d = %s, with %d bit%s left for the fraction' % (ip, format(ip, 'b'), m - 1 - E, '' if m - 1 - E == 1 else 's')], ['1', 'mantissa %s' % mb], ['1', 'exponent %s (= %d)' % (eb, E)],
          ['', 'The two nearest values that can be stored are %s and %s; %s is closer to %s.' % (dec(lo), dec(lo + step), dec(st), dec(v))]])
    b = ('ii', 'Calculate the absolute and relative errors in denary.',
         [['1', 'stored value %s' % dec(st)], ['1', 'absolute error %s' % dec(ab)], ['1', 'relative error %s / %s x 100 = %.2f%%' % (dec(ab), dec(v), float(rel))]])
    return head, [a, b], 'The mantissa has only %d bits after the point, so the stored value is %s, not %s. Absolute error = the difference between the original and stored values; relative error = absolute error / original, as a percentage to 2 decimal places.' % (m - 1, dec(st), dec(v))

def g_signmag(rng):
    n = rng.randint(3, 120) * rng.choice([-1, 1])
    bits = rng.choice([8, 16])
    b = ('1' if n < 0 else '0') + format(abs(n), '0%db' % (bits - 1))
    q = 'The following %d-bit binary number is stored in sign and magnitude form. State its value in denary.\n%s' % (bits, b)
    return q, [['1', str(n)]], 'The left bit is the sign (1 = negative); the other %d bits are the size of the number.' % (bits - 1)

def g_normalise(rng):
    while True:
        mb = '000' + ''.join(rng.choice('01') for _ in range(5))
        k = 0
        while mb[k + 1] == '0': k += 1
        if k >= 1 and '1' in mb: break
    E = rng.randint(1, 5)
    nm = mb[0] + mb[1 + k:] + '0' * k
    nm = mb[k:] + '0' * k
    assert nm[0] == '0' and nm[1] == '1'
    q = 'A floating point number has an 8-bit two\'s complement mantissa %s and a 4-bit two\'s complement exponent %s. The binary point is after the left bit of the mantissa. Normalise this number, showing the new mantissa and exponent.' % (mb, tc(E, 4))
    assert fp_value(nm, tc(E - k, 4)) == fp_value(mb, tc(E, 4))
    return q, [['1', 'mantissa shifted left %d place%s: %s' % (k, '' if k == 1 else 's', nm)], ['1', 'exponent reduced by %d: %s (= %d)' % (k, tc(E - k, 4), E - k)]], 'A normalised positive mantissa starts 01. Shifting the mantissa left multiplies it by 2 each place, so the exponent goes down by the same amount.'

def g_conv(rng):
    kind = rng.choice(['h2d', 'd2h', 'b2h', 'd2b'])
    n = rng.randint(30, 255)
    if kind == 'h2d': return 'Convert %s into denary, showing your working.' % base(format(n, 'X'), 16), [['1', '%s x 16 + %s' % (n // 16, n % 16)], ['1', str(n)]]
    if kind == 'd2h': return 'Convert %s into hexadecimal, showing your working.' % base(n, 10), [['1', '%d = %s₂ or %d = %d x 16 + %d' % (n, ub(n), n, n // 16, n % 16)], ['1', format(n, 'X')]]
    if kind == 'b2h': return 'Convert the binary number %s into hexadecimal.' % ub(n), [['1', 'split into nibbles %s %s' % (ub(n)[:4], ub(n)[4:])], ['1', format(n, 'X')]]
    return 'Convert %s into an 8-bit binary number, showing your working.' % base(n, 10), [['1', 'place values used: %s' % ' + '.join(str(1 << i) for i in range(7, -1, -1) if n >> i & 1)], ['1', ub(n)]]

THEORY = [
    ('Explain why hexadecimal is often used to represent binary numbers. Give an example.', [['1', 'it is easier for people to read, remember and copy than long binary strings, with fewer mistakes'], ['1', 'example: each hex digit stands for 4 bits, so 2C = 0010 1100']], 'SAM C2 Q7', 1560),
    ('Describe the advantages and disadvantages of storing a number in floating point form rather than as an integer.', [['1', 'a much bigger range of numbers can be held in the same number of bits, including fractions'], ['1', 'but most values are not stored exactly, processing is slower and there is no exact zero']], 'SAM C2 Q1', 1640),
    ('A floating point format uses 16 bits. Explain the effect of using more of the 16 bits for the mantissa and fewer for the exponent.', [['1', 'more mantissa bits give greater accuracy (precision)'], ['1', 'fewer exponent bits give a smaller range of numbers']], '2020 C2 Q7', 1660),
    ('Explain why some denary numbers cannot be stored exactly in binary floating point form. Use an example in your answer.', [['1', 'integers can be stored exactly as long as they are within range'], ['1', 'fractions can only be stored exactly if they are sums of powers of 2 (1/2, 1/4, 1/8 ...); others such as 0.1 recur in binary'], ['1', 'example: 0.75 = 0.11₂ is exact, but 0.3 must be truncated or rounded']], '2021 C2 Q10', 1700),
    ('Explain the terms overflow and underflow in the context of floating point numbers.', [['1', 'overflow: a result is too large to be represented'], ['1', 'because the exponent needed is bigger than the largest exponent available'], ['1', 'underflow: a result is too close to zero to be represented'], ['1', 'because the exponent needed is more negative than the smallest exponent available, so it may be stored as zero']], '2021 C2 Q1', 1700),
    ('Describe the difference between truncation and rounding when a value cannot be stored exactly.', [['1', 'truncation cuts off the bits that do not fit, so the stored value is always less than or equal to the true value'], ['1', 'rounding chooses the nearest value that can be stored, so the error is never more than half of the last place']], '2021 C2 Q1', 1660),
    ('Explain why Unicode was developed when ASCII already existed.', [['1', 'ASCII uses 7 (or 8) bits, so it can only represent 128 (or 256) characters'], ['1', 'that is not enough for languages such as Chinese or Arabic, accented letters or emoji'], ['1', 'Unicode uses up to 32 bits per character, so it can represent over a million characters'], ['1', 'the first 128 Unicode codes match ASCII, so it is backwards compatible']], '2021 C2 Q1', 1620),
    ('Explain the terms bit, byte and word.', [['1', 'bit: a single binary digit, 0 or 1'], ['1', 'byte: a group of 8 bits'], ['1', 'word: the number of bits the processor handles as one unit, for example 64 bits']], '2021 C2 Q1', 1540),
    ('Describe how the two\'s complement form of a negative number is found. Use an example in your answer.', [['1', 'write the positive number in binary, then flip every bit and add 1 (or copy from the right up to and including the first 1 and flip the rest)'], ['1', 'example: 8 = 00001000 so -8 = 11111000']], 'SAM C2 Q1', 1580),
    ('A program stores a pupil\'s name, age in years, whether they are a boarder, and their average test mark. State a suitable data type for each, with the number of bytes it would typically use.', pts(['name: string, 1 byte per character (2 for Unicode)', 'age: integer, 1 to 4 bytes', 'boarder: Boolean, 1 byte (1 bit is needed)', 'average mark: real or floating point, 4 or 8 bytes']), '2021 C2 Q1', 1600),
    ('Explain why an arithmetic shift right is used instead of a logical shift right on a two\'s complement number.', [['1', 'a logical shift puts a 0 into the left bit, which would make a negative number positive'], ['1', 'an arithmetic shift copies the sign bit, so a negative number stays negative and the value is halved']], '2023 C2 Q8', 1680),
    ('Explain what is meant by a normalised floating point number and why numbers are normalised.', [['1', 'the mantissa starts 01 for a positive number or 10 for a negative number'], ['1', 'so no bits of the mantissa are wasted on leading 0s (or 1s), giving the greatest accuracy'], ['ALT 1', 'and each number has only one representation']], '2023 C2 Q8', 1660),
]

def register(B):
    rng = random.Random(2027)
    # skill drills, one method each
    for i in range(10):
        q, rows, ex = g_hexadd(rng); B.add(TOPIC, NB, q, scheme=rows, style='skill', rating=1580, tpl='dr_hexadd', explanation=ex)
    for i in range(10):
        q, rows, ex = g_tchexadd(rng); B.add(TOPIC, TC, q, scheme=rows, style='skill', rating=1700, tpl='dr_tchex', explanation=ex)
    for i in range(10):
        q, rows, ex = g_tcdemo(rng); B.add(TOPIC, TC, q, scheme=rows, style='skill', rating=1660, tpl='dr_tcdemo', explanation='Make the negative number by writing the positive one in binary, flipping every bit and adding 1, then add in columns and ignore the carry out of the 8th bit.')
    for i in range(8):
        q, rows, ex = g_shiftr(rng); B.add(TOPIC, TC, q, scheme=rows, style='skill', rating=1700, tpl='dr_shiftr', explanation=ex)
    for i in range(6):
        q, rows, ex = g_shiftl(rng); B.add(TOPIC, TC, q, scheme=rows, style='skill', rating=1560, tpl='dr_shiftl', explanation='Each place left doubles the value.')
    for i in range(4):
        q, rows, ex = g_overflow(rng); B.add(TOPIC, TC, q, scheme=rows, style='skill', rating=1740, tpl='dr_overflow', explanation=ex)
    for (m, e), n, r in (((12, 4), 10, 1740), ((10, 6), 5, 1760), ((12, 8), 5, 1780), ((16, 4), 4, 1720)):
        for i in range(n):
            q, rows, ex, v = g_fpto(rng, m, e)
            B.add(TOPIC, FP, fp_stem(m, e) + '\n' + q, scheme=rows, style='skill', rating=r, tpl='dr_fpto_%d_%d' % (m, e), explanation=ex)
    for i in range(12):
        q, rows, ex = g_fpfrom(rng, neg=i >= 8); B.add(TOPIC, FP, q, scheme=rows, style='skill', rating=1760 if i >= 8 else 1700, tpl='dr_fpfrom', explanation=ex)
    for i in range(6):
        q, rows, ex = g_signmag(rng); B.add(TOPIC, TC, q, scheme=rows, style='skill', rating=1540, tpl='dr_signmag', explanation=ex)
    for i in range(6):
        q, rows, ex = g_normalise(rng); B.add(TOPIC, FP, q, scheme=rows, style='skill', rating=1740, tpl='dr_norm', explanation=ex)
    for i in range(12):
        q, rows = g_conv(rng); B.add(TOPIC, NB, q, scheme=rows, style='skill', rating=1480, tpl='dr_conv', explanation='Hex digit = 4 bits; place values 128 64 32 16 8 4 2 1.')
    for i, (q, rows, src, r) in enumerate(THEORY):
        B.add(TOPIC, TH, q, scheme=rows, source=src, style='exam', rating=r, tpl='dr_th%d' % i)
    # exam style: the inexact value + errors (2019 Q2(a)), then whole number blocks like 2023 Q8 and Oct 2021 Q10
    for i in range(8):
        head, parts, ex = g_inexact(rng)
        B.add(TOPIC, FP, head, parts=parts, source='2019 C2 Q2', style='exam', rating=1920, tpl='dr_inexact', explanation=ex)
    for i in range(16):
        if i % 2 == 0:
            q1, r1, _ = g_hexadd(rng); q2, r2, _ = g_shiftr(rng); q3, r3, _, v = g_fpto(rng, 12, 4); q4, r4, _ = g_fpfrom(rng)
            stem = 'This question is about number representation.'
            parts = [('a', q1, r1), ('b', q2, r2), ('c', fp_stem(12, 4) + '\n' + q3, r3), ('d', q4, r4)]
            src, rt = '2023 C2 Q8', 1800
        else:
            q1, r1, _ = g_tchexadd(rng); q2, r2, _ = g_fpfrom(rng); q3, r3, _, v = g_fpto(rng, 12, 4)
            th = THEORY[3]
            stem = 'This question is about number representation.'
            parts = [('a(i)', q1, r1), ('a(ii)', q2, r2), ('a(iii)', 'A floating point system uses a 12-bit mantissa and a 4-bit exponent, both in two\'s complement, with the binary point after the left bit of the mantissa. ' + q3, r3), ('b', th[0], th[1])]
            src, rt = '2021 C2 Q10', 1800
        B.add(TOPIC, 'Number representation blocks', stem, parts=parts, source=src, style='exam', rating=rt, tpl='dr_block_%s' % src[:4],
              explanation='Every number block mark is one stage of working: write each conversion, the carries, the moved point and the final bits separately, so a slip loses one mark, not four.')
    # Oct 2020 Q7 shape: 12/8 conversion worth 4 then the bit split
    for i in range(4):
        q, rows, ex, v = g_fpto(rng, 12, 8)
        B.add(TOPIC, FP, fp_stem(12, 8), parts=[('a', q, rows), ('b', THEORY[2][0].replace('16 bits', '20 bits'), THEORY[2][1])], source='2020 C2 Q7', style='exam', rating=1780, tpl='dr_2020q7', explanation=ex)
    # 2019 Q2(b): demonstrate, then multiply by a shift
    for i in range(6):
        q1, r1, _ = g_tcdemo(rng); q2, r2, _ = g_shiftl(rng)
        B.add(TOPIC, TC, 'This question is about 8-bit two\'s complement binary numbers.', parts=[('i', q1, r1), ('ii', q2, r2)], source='2019 C2 Q2', style='exam', rating=1700, tpl='dr_2019q2b')
    # SAM Q1 shape: sign and magnitude, deriving two's complement, a 16/4 conversion, FP vs integer
    for i in range(4):
        q1, r1, _ = g_signmag(rng); q3, r3, _, v = g_fpto(rng, 16, 4)
        B.add(TOPIC, 'Number representation blocks', 'This question is about the representation of numbers.', parts=[('a', q1, r1), ('b', THEORY[8][0], THEORY[8][1]), ('c', fp_stem(16, 4, 'A computer stores real numbers in floating point form using %d bits.') + '\n' + q3, r3[2:] if len(r3) == 4 else r3[1:]), ('d', THEORY[1][0], THEORY[1][1])],
              source='SAM C2 Q1', style='exam', rating=1700, tpl='dr_sam_q1')

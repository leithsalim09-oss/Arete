"""Data representation, second set: the parts of the number work the first set left out. Negative numbers in floating
point both ways, normalising a negative mantissa, adding in hexadecimal with a carry (June 2026 Q2), signed overflow,
multiplying with shifts and adds, the three kinds of shift, comparing formats for range and accuracy, and twists where
the method has to be run backwards or a program goes wrong because of how numbers are stored. Every bit pattern and value
is worked out here."""
import random
from fractions import Fraction as F
from core import base
from more import S, Set
from t_datarep import NB, FP, TC, TH, tc, ub, sval, binstr, dec, fp_encode, fp_value, fp_stem, FMT, REAL

# numbers printed in papers that are kept unseen: a question here never uses one of them
KEEP_OUT = {F(x) for x in ('-19', '-47', '28', '52.375', '-72', '-6.625', '12.3', '12.25', '-152')} | REAL

def fp_neg(v, m, e):
    """negative v -> (positive mantissa bits, two's complement mantissa, exponent bits, E), normalised and exact"""
    pm, _, E = fp_encode(-v, m, e)
    nm = tc(-int(pm, 2), m)
    assert nm.startswith('10') and fp_value(nm, tc(E, e)) == v, (v, nm)
    return pm, nm, tc(E, e), E

def pt(b): return b[0] + '.' + b[1:]

def negto(v, m, e):
    v = F(v)
    assert v not in KEEP_OUT
    pm, nm, eb, E = fp_neg(v, m, e)
    pos = binstr(-v)
    move = 'the point moves %d place%s to the %s' % (abs(E), '' if abs(E) == 1 else 's', 'left' if E > 0 else 'right') if E else 'the point does not move'
    return ([['1', '%s = %s₂' % (dec(-v), pos)], ['1', '%s, giving %s and an exponent of %d = %s' % (move, pt(pm), E, eb)],
             ['1', 'two\'s complement of the mantissa taken to make it negative'], ['1', 'mantissa %s, giving %s %s' % (nm, nm, eb)],
             ['', 'Accept working that finds the negative number first and then moves the point.']],
            'Convert the positive number, normalise it, then take the two\'s complement of the mantissa only. A normalised negative mantissa starts 10. The exponent is not changed by the sign of the number.')

def negfrom(mb, eb):
    v = fp_value(mb, eb); E = sval(eb)
    assert v not in KEEP_OUT and mb.startswith('10')
    mag = tc(-sval(mb), len(mb)) if mb[1:].strip('0') else None
    assert mag
    return v, [['1', 'exponent %s = %d' % (eb, E)], ['1', 'the mantissa is negative; its two\'s complement is %s, so the mantissa is -%s' % (pt(mag), pt(mag).rstrip('0'))],
               ['1', 'point moved %d place%s to the %s: -%s = %s' % (abs(E), '' if abs(E) == 1 else 's', 'right' if E > 0 else 'left', binstr(-v), dec(v))]]

def register(B):
    A = Set(B, 'Data representation', 'dr2').add
    skill = lambda sub, q, rows, r, tpl, ex='': B.add('Data representation', sub, q, scheme=rows, style='skill', rating=r, tpl=tpl, explanation=ex)
    CLEAR = 'Clearly showing your working, convert %s into this format. Your final answer should be normalised.'

    # ---------------- negative numbers in floating point ----------------
    for (m, e), vs in (((12, 4), ('-43.5', '-21.875', '-90.25')), ((10, 6), ('-13.25', '-50.5', '-0.15625')), ((12, 8), ('-300.5', '-0.34375')), ((16, 4), ('-101.6875',))):
        for v in vs:
            rows, ex = negto(v, m, e)
            skill(FP, fp_stem(m, e) + '\n' + CLEAR % base(v, 10), rows, 1800, 'dr2_negto', ex)
    for mb, eb in (('10110010', '0101'), ('10011000', '0110'), ('10101010', '0100'), ('10001100', '0011'), ('10100000', '1111'), ('10111000', '1110')):
        v, rows = negfrom(mb, eb)
        skill(FP, 'In a certain computer system, real numbers are stored using an 8 bit mantissa and a 4 bit exponent, both in two\'s complement form, with the binary point immediately after the left bit of the mantissa.\nClearly showing your working, calculate the denary value of %s %s₂' % (pt(mb), eb), rows, 1800, 'dr2_negfrom',
              'The left bit of the mantissa is 1, so the number is negative. You can also use place values: the left bit is worth -1, and the others 1/2, 1/4, 1/8 and so on.')
    for mb, eb in (('11101100', '0011'), ('11110100', '0101'), ('11011000', '0010'), ('11111010', '0100')):
        k = 0
        while mb[k + 1] == '1': k += 1
        nm, ne = mb[k:] + '0' * k, tc(sval(eb) - k, 4)
        v = fp_value(mb, eb)
        assert fp_value(nm, ne) == v and nm.startswith('10')
        skill(FP, 'A floating point number has an 8 bit two\'s complement mantissa %s and a 4 bit two\'s complement exponent %s. The binary point is after the left bit of the mantissa.\nNormalise this number, showing the new mantissa and the new exponent.' % (mb, eb),
              [['1', 'the mantissa is shifted left %d place%s, until it starts 10: %s' % (k, '' if k == 1 else 's', nm)], ['1', 'the exponent is reduced by %d: %s (= %d)' % (k, ne, sval(ne))]], 1800, 'dr2_negnorm',
              'A negative normalised mantissa starts 10, because the leading 1s of 111... carry no information. Check: both forms are worth %s.' % dec(v))
    rows1, _ = negto('-37.25', 12, 4)
    v2, rows2 = negfrom('1011001000', '000110')
    A(FP, 1860, '2021 C2 Q10', 'both conversions of the Oct 2021 block with negative numbers, where the sign of the mantissa and of the exponent are easily confused',
      'Real numbers are stored in floating point form in two different computer systems.',
      ('a', 'System 1 uses 16 bits.\n' + FMT[(12, 4)] + '\n' + CLEAR % base('-37.25', 10), rows1),
      ('b', 'System 2 uses 16 bits.\n' + FMT[(10, 6)] + '\nClearly showing your working, calculate the denary value of %s 000110₂ in system 2.' % pt('1011001000'), rows2),
      ('c', 'State how you can tell from the first two bits of a mantissa that a number is normalised.', S(1, 'the first two bits are different: 01 for a positive number and 10 for a negative number')))
    a, b = fp_value('01100000', '1101'), fp_value('10100000', '0011')
    A(FP, 1880, '2023 C2 Q8', 'separates the sign of the mantissa from the sign of the exponent, the usual confusion in the floating point part of the block',
      'Two real numbers, P and Q, are stored with an 8 bit mantissa and a 4 bit exponent, both in two\'s complement form. The binary point is immediately after the left bit of the mantissa.\nP is 0.1100000 1101₂\nQ is 1.0100000 0011₂',
      ('a', 'Without calculating their values, explain which of P and Q is negative and which of them is between -1 and 1.', S(3, 'Q is negative, because the left bit of its mantissa is 1', 'P has a negative exponent, so its point moves to the left', 'so P is between -1 and 1 (it is a small positive number)', '!Do not accept "P is negative because its exponent is negative".')),
      ('b', 'Calculate the denary values of P and Q.', S(4, 'P: exponent 1101 = -3', 'P = 0.11₂ x 2^-3 = 0.00011₂ = %s' % dec(a), 'Q: exponent 0011 = 3 and mantissa -0.11₂', 'Q = -0.11₂ x 2^3 = -110₂ = %s' % dec(b))))

    # ---------------- formats: range, accuracy and what goes wrong ----------------
    big = fp_value('0' + '1' * 11, '0111'); sm12, sm10 = fp_value('01' + '0' * 10, '1000'), F(1, 2) * F(1, 2) ** 32
    assert big == F('127.9375') and sm12 == F(1, 512) and fp_encode(F('100.0625'), 12, 4) and not fp_encode(F('100.0625'), 10, 6)
    A(FP, 1960, '2020 C2 Q7', 'the Oct 2020 bit split turned into a decision: each format has to be tested against real data instead of quoting range and accuracy',
      'Two formats are being considered for storing real numbers in 16 bits. In both, the mantissa and the exponent are in two\'s complement form and the binary point is immediately after the left bit of the mantissa.\nFormat 1: 12 bit mantissa and 4 bit exponent\nFormat 2: 10 bit mantissa and 6 bit exponent',
      ('a', 'A weather station must store pressures such as 100.0625 kPa exactly. Show which of the two formats can do this.', S(3, '100.0625 = 1100100.0001₂, which has 11 significant bits', 'format 1 has 11 bits after the point in its mantissa and the exponent needed is 7 (0111), so the number can be stored exactly', 'format 2 has only 9 bits after the point, so the last two bits are lost')),
      ('b', 'An astronomer must store numbers as large as 3 000 000. Show which of the two formats can do this.', S(3, 'the exponent needed is 22, because 2^21 is less than 3 000 000 and 2^22 is more', 'the largest exponent in format 1 is 7 (0111), so it cannot store the number', 'the largest exponent in format 2 is 31 (011111), so it can, although not with complete accuracy')),
      ('c', 'Calculate, as a power of 2, the smallest positive normalised number that format 1 can store.', S(2, 'mantissa 0.1₂ = 2^-1 with the most negative exponent, 1000 = -8', '2^-1 x 2^-8 = 2^-9')),
      expl='Bits in the mantissa decide how many significant figures can be kept. Bits in the exponent decide how large or small the number can be.')
    assert F(2) ** (10 - 9) == 2
    A(FP, 2000, '2019 C2 Q2', 'the accuracy idea of 2019 Q2 seen through a program that stops counting; the learner has to work out the gap between stored values',
      'A games programmer stores a score as a real number with a 10 bit mantissa and a 6 bit exponent, both in two\'s complement form. The binary point is immediately after the left bit of the mantissa. Values that cannot be stored exactly are truncated.\nThe score starts at 0 and 1 is added for each coin collected. When the score reaches 512 it never increases again, however many coins are collected.',
      ('a', 'Show how 512 is stored in this format.', S(2, '512 = 0.1₂ x 2^10', 'mantissa 0100000000 and exponent 001010')),
      ('b', 'Explain why adding 1 to 512 does not change the stored score.', S(3, '513 = 1000000001₂, which needs 10 significant bits', 'the mantissa has only 9 bits after the point, so with an exponent of 10 the last bit is worth 2', 'the 1 at the end is truncated, so 512 is stored again')),
      ('c', 'State a more suitable data type for the score and explain why it does not have this problem.', S(2, 'integer', 'every whole number in its range is stored exactly, so adding 1 always changes the value')),
      expl='The gap between neighbouring stored values doubles each time the exponent goes up by 1. Here it is 1 for scores from 256 to 511 and 2 from 512 to 1023.')
    A(FP, 1940, '2021 C2 Q10', 'the "why can it not be stored exactly" part of Oct 2021 applied to code, where the consequence has to be worked out',
      'A programmer writes the following code. The variable total is a real number stored in floating point form. The programmer expects the loop to run 10 times, but it never ends.',
      ('a', 'Explain why the loop never ends.', S(4, '0.1 is a recurring fraction in binary', 'so it is truncated or rounded when it is stored', 'the small error is added again on each pass of the loop', 'so total is very close to 1 but is never exactly equal to it, and the condition is never met')),
      ('b', 'Give two different ways of correcting the program.', S(2, 'stop when total is greater than or equal to a value just below 1, such as 0.95, or when the difference from 1 is very small', 'use an integer to count the 10 passes of the loop', 'work in whole numbers, for example add 1 until the total is 10 and divide by 10 when the value is needed')),
      ('c', 'The programmer changes the program so that 0.25 is added each time. Explain why the loop now ends.', S(2, '0.25 is a power of 2 (0.01₂), so it is stored exactly', 'and 0.25, 0.5, 0.75 and 1 are all stored exactly, so total becomes equal to 1')),
      code=['total = 0', 'REPEAT', '    total = total + 0.1', '    output total', 'UNTIL total = 1'])
    e1, e2 = F('0.4') / 1250 * 100, F('0.02') / F('0.5') * 100
    A(FP, 1780, '2019 C2 Q2', 'the two kinds of error from 2019 Q2 compared, so the learner has to say what relative error is for',
      'A computer stores the length of a bridge, 1250.4 m, as 1250 m and the width of a bolt hole, 0.52 cm, as 0.5 cm.',
      ('a', 'Calculate the absolute error and the relative error of each stored value. Give the relative errors as percentages to two decimal places.',
        S(4, 'bridge: absolute error 0.4 m', 'bridge: relative error 0.4 / 1250.4 x 100 = %.2f%%' % float(F('0.4') / F('1250.4') * 100), 'bolt hole: absolute error 0.02 cm', 'bolt hole: relative error 0.02 / 0.52 x 100 = %.2f%%' % float(F('0.02') / F('0.52') * 100))),
      ('b', 'State which value has been stored more accurately and give a reason.', S(2, 'the length of the bridge', 'its relative error is much smaller: the error is a tiny part of the value, even though its absolute error is larger')),
      expl='Relative error = absolute error divided by the original value. It is the fair way to compare accuracy when the values are of very different sizes.')
    x = fp_value('01000000', '0110')
    assert x == 32 and x * x == 1024 == F(1, 2) * 2 ** 11
    A(FP, 1900, '2021 C2 Q1', 'overflow as a calculation in a given format; most answers only recite "too large"',
      'A computer stores real numbers with an 8 bit mantissa and a 4 bit exponent, both in two\'s complement form. The binary point is immediately after the left bit of the mantissa. The variable x holds 0.1000000 0110₂.\nThe program calculates x multiplied by x.',
      ('a', 'Calculate the denary value of x.', S(2, 'exponent 0110 = 6', '0.1₂ x 2^6 = 32')),
      ('b', 'Explain, using the exponent, why the result cannot be stored.', S(3, '32 x 32 = 1024 = 0.1₂ x 2^11', 'the largest exponent that 4 bits can hold in two\'s complement is 7 (0111)', 'so an exponent of 11 cannot be stored: this is overflow')),
      ('c', 'Changing the format to a 6 bit mantissa and a 6 bit exponent would allow the result to be stored. State one disadvantage of this change.', S(1, 'the mantissa has fewer bits, so numbers are stored less accurately (fewer significant figures)')))

    # ---------------- adding in hexadecimal and binary ----------------
    H = '0123456789ABCDEF'
    for a, b in ((0x6E, 0x5D), (0x38, 0x4B), (0x9A, 0x7C), (0xC7, 0x5E), (0x2F, 0xA6), (0xB9, 0x88)):
        lo = (a & 15) + (b & 15); c = lo >> 4; hi = (a >> 4) + (b >> 4) + c
        assert c
        rows = [['1', '%s + %s = %s%d = 16 + %d, so write %s and carry 1' % (H[a & 15], H[b & 15], '%d + %d = ' % (a & 15, b & 15) if max(a & 15, b & 15) > 9 else '', lo, lo - 16, H[lo & 15])],
                ['1', '%s + %s + 1 = %d%s' % (H[a >> 4], H[b >> 4], hi, ' = 16 + %d, so write %s and carry 1' % (hi - 16, H[hi & 15]) if hi > 15 else ', which is %s' % H[hi] if hi > 9 else '')],
                ['', 'Answer %s (= %d₁₀). Accept a correct method through binary or denary.' % (base(format(a + b, 'X'), 16), a + b)]]
        skill(NB, 'Calculate %s + %s, giving your answer in hexadecimal. You must show all of your working.' % (base('%02X' % a, 16), base('%02X' % b, 16)), rows, 1720, 'dr2_hexsum', 'Add in columns as in denary, but carry when a column reaches 16.')
    for a, b in ((90, 60), (-70, -75)):
        r = (a + b) & 255; rv = r - 256 if r > 127 else r
        A(TC, 1760, '2026 C2 Q2', 'the 2026 binary addition continued to the point where 8 bits are not enough, and asks how a processor can notice',
          'Two 8 bit two\'s complement numbers are added:\n%s\n%s' % (tc(a), tc(b)),
          ('a', 'Convert both numbers into denary.', S(2, '%s = %d' % (tc(a), a), '%s = %d' % (tc(b), b))),
          ('b', 'Carry out the binary addition, giving the 8 bit result, and state the denary value that the result represents.', S(2, 'binary addition with carries, giving %s%s' % (ub(r), '' if a > 0 else ' (the carry out of the left column is ignored)'), '%s represents %d' % (ub(r), rv))),
          ('c', 'Explain why this result is wrong.', S(2, 'the true answer is %d' % (a + b), 'which is outside the range of 8 bit two\'s complement numbers, -128 to 127, so overflow has occurred')),
          ('d', 'Describe how the processor could detect this error from the left-hand bits alone.', S(2, 'the two numbers have the same sign bit', 'but the sign bit of the result is different, so there must have been overflow')),
          expl='A positive number plus a negative number can never overflow. Only two numbers with the same sign can.')
    A(TC, 1820, 'SAM C2 Q1', 'the two SAM representations of the same bits set side by side, with the ranges and the two zeros',
      'The 8 bit pattern 10010110 is stored in the memory of a computer.',
      ('a', 'State the denary value of this pattern if it is (i) an unsigned binary number, (ii) a sign and magnitude number and (iii) a two\'s complement number.', S(3, 'unsigned: 128 + 16 + 4 + 2 = %d' % 0b10010110, 'sign and magnitude: -22', 'two\'s complement: -128 + 16 + 4 + 2 = %d' % sval('10010110'))),
      ('b', 'State the range of whole numbers that can be stored in 8 bits using (i) sign and magnitude and (ii) two\'s complement.', S(2, 'sign and magnitude: -127 to 127', 'two\'s complement: -128 to 127')),
      ('c', 'Explain two advantages of two\'s complement over sign and magnitude.', S(4, 'there is only one pattern for zero', 'whereas sign and magnitude has both 00000000 and 10000000, which makes testing for zero harder', 'subtraction can be done by adding the negative number', 'so the processor can use the same adding circuit for both', '#One mark for each advantage and one for its explanation, up to a maximum of 4 marks.')))
    A(TC, 1760, 'SAM C2 Q1', 'finding and correcting a mistake: the wrong answer is the sign and magnitude form, which many candidates give',
      'A student is asked to write -36 as an 8 bit two\'s complement number. The student writes 10100100.',
      ('a', 'Explain the mistake that the student has made.', S(2, 'the student has written 36 in binary and changed the left bit to 1', 'which is sign and magnitude form, not two\'s complement')),
      ('b', 'State the denary number that 10100100 represents in two\'s complement form.', S(1, '%d' % sval('10100100'))),
      ('c', 'Write -36 as an 8 bit two\'s complement number, showing your method.', S(2, '36 = 00100100, with every bit flipped: 11011011', 'add 1: %s' % tc(-36))))

    # ---------------- shifts ----------------
    for n, bits in ((-75, None), (-102, None), (-43, None)):
        b = tc(n); lsr, asr, ror = '00' + b[:-2], b[0] * 2 + b[:-2], b[-2:] + b[:-2]
        assert len({lsr, asr, ror}) == 3 and sval(asr) == n // 4
        A(TC, 1760, '2023 C2 Q8', 'the 2023 arithmetic shift beside the two other shifts, so the learner has to know what happens to both end bits',
          'A register holds the 8 bit two\'s complement number %s.' % b,
          ('a', 'Show the contents of the register after each of the following is applied to the original number: (i) a logical shift right of two places, (ii) an arithmetic shift right of two places, (iii) a circular shift right of two places.', S(3, 'logical: %s' % lsr, 'arithmetic: %s' % asr, 'circular: %s' % ror)),
          ('b', 'State the denary value of the original number and of the result of the arithmetic shift.', S(2, 'original: %d' % n, 'after the arithmetic shift: %d' % sval(asr))),
          ('c', 'Explain why the logical shift could not be used to divide this number by 4.', S(1, 'it puts a 0 in the sign bit, so the negative number becomes positive (%d)' % int(lsr, 2))),
          expl='Logical: 0s come in and the bits pushed out are lost. Arithmetic right: the sign bit is copied in each time. Circular: the bits pushed out come back in at the other end.')
    for k, s1, s2, n, thing in ((10, 3, 1, 13, 'the number of 10p coins into pence'), (12, 3, 2, 9, 'a number of years into months'), (24, 4, 3, 7, 'a number of days into hours')):
        assert (1 << s1) + (1 << s2) == k and n * k < 256
        A(TC, 1840, '2019 C2 Q2', 'the 2019 "multiply by a shift" with a multiplier that is not a power of 2, so two shifts have to be combined',
          'The processor in a small device has no multiply instruction. It can copy a register, shift a register and add two registers. The device needs to change %s, which means multiplying a whole number by %d.' % (thing, k),
          ('a', 'Explain why one shift cannot multiply a number by %d.' % k, S(1, 'each place shifted left multiplies by 2, so one shift can only multiply by a power of 2, and %d is not a power of 2' % k)),
          ('b', 'Describe how the device can multiply a number by %d using shifts and one addition.' % k, S(3, 'copy the number', 'shift one copy left %d places (x %d) and the other left %d place%s (x %d)' % (s1, 1 << s1, s2, '' if s2 == 1 else 's', 1 << s2), 'add the two results, because %d + %d = %d' % (1 << s1, 1 << s2, k))),
          ('c', 'Show your method working for the number %d, using 8 bit binary numbers.' % n, S(3, '%d = %s' % (n, ub(n)), 'shifted copies: %s and %s' % (ub(n << s1), ub(n << s2)), 'sum: %s = %d' % (ub(n * k), n * k))))
    r = '11110101'; poss = [x for x in range(-128, 128) if x >> 2 == sval(r)]
    assert poss == [-44, -43, -42, -41]
    A(TC, 1980, '2023 C2 Q8', 'the 2023 shift question run backwards: the bits that were lost have to be reasoned about',
      'An 8 bit two\'s complement number is stored in a register. After an arithmetic shift right of two places the register holds %s.' % r,
      ('a', 'State the denary value of %s.' % r, S(1, '%d' % sval(r))),
      ('b', 'Find every number that the register could have held before the shift. Give your answers in denary.', S(3, 'the first six bits were 110101, because the two copies of the sign bit came in on the left', 'the last two bits were lost, so they could have been 00, 01, 10 or 11', 'the number was -44, -43, -42 or -41')),
      ('c', 'Only one of these numbers is divided by 4 exactly by the shift. State which one, and explain what the shift does to the others.', S(2, '-44, because -44 / 4 = -11', 'the others are rounded down, away from zero, to -11')))
    d, mth, y = 19, 11, 26
    w = d << 11 | mth << 7 | y; W = format(w, '016b'); g = lambda b: b[:5] + ' ' + b[5:9] + ' ' + b[9:]
    msk = format(0b1111 << 7, '016b'); got = format(w & (0b1111 << 7), '016b')
    A(TC, 1980, '2021 C2 Q10', 'shifts used inside an algorithm, which the spec names but no question in the bank did; mask and shift have to be combined in the right order',
      'To save space, a file stores each date in one 16 bit word: 5 bits for the day, then 4 bits for the month, then 7 bits for the last two digits of the year. One of the words in the file is:\n%s' % g(W),
      ('a', 'State the date that is stored.', S(2, 'day 10011 = 19 and month 1011 = 11', 'year 0011010 = 26, so 19 November 2026')),
      ('b', 'Describe how a mask and a logical shift can be used to find the month as a number.', S(4, 'use AND with a mask that has 1s in the four month bits and 0s everywhere else', 'mask %s, giving %s' % (g(msk), g(got)), 'logical shift right of 7 places, to move the month to the right-hand end', 'result 0000000000001011 = 11')),
      ('c', 'Explain why a logical shift rather than an arithmetic shift should be used to find the day.', S(2, 'the day is at the left-hand end, so its first bit is in the position of a sign bit', 'an arithmetic shift would copy that 1 into the left of the word and give a wrong (negative) number')),
      ('d', 'Calculate the space saved, as a percentage, compared with storing the date as the eight characters 19/11/26 in ASCII, with one byte for each character.', S(2, 'eight bytes against two bytes', '6 / 8 = 75%')))
    assert format(w, '016b')[:5] == '10011'

    # ---------------- characters and data types ----------------
    code = [ord(c) for c in 'Leek']
    A(TH, 1740, '2021 C2 Q1', 'character codes used rather than defined: hexadecimal, the case bit and a mask in one question',
      'In ASCII the character A is stored as 65 and the character a is stored as 97. The other letters follow in order.',
      ('a', 'The hexadecimal codes 4C 65 65 6B are the four characters of a word. State the word, showing your working.', S(2, '4C = 76 and 76 - 65 = 11, so L; 65 (hex) = 101 and 101 - 97 = 4, so e', '6B = 107 and 107 - 97 = 10, so k: the word is Leek')),
      ('b', 'Write the 8 bit binary codes of E and e, and state how they differ.', S(2, 'E = %s and e = %s' % (ub(ord('E')), ub(ord('e'))), 'only one bit is different, the bit worth 32')),
      ('c', 'Describe a logical operation that changes any lower case letter into the matching capital letter.', S(2, 'AND with the mask 11011111', 'which clears the bit worth 32 and leaves the other bits as they are')))
    assert bytes(code).hex().upper() == '4C65656B'
    n, per = 45000, 6 + 40 + 2 + 4 + 1
    A(TH, 1740, '2021 C2 Q1', 'storage requirements of data types applied to a whole file, a spec point the bank only had as definitions',
      'A bus company stores a record for each of its 45 000 season tickets. The fields are:\nTicketNo: 6 characters\nHolderName: 40 characters\nAge: integer, 2 bytes\nPricePaid: real, 4 bytes\nStudent: Boolean, 1 byte\nEach character uses 1 byte.',
      ('a', 'Calculate the size of the file in megabytes. Assume 1 MB = 1 000 000 bytes.', S(3, 'one record: 6 + 40 + 2 + 4 + 1 = %d bytes' % per, '%d x 45 000 = %s bytes' % (per, format(n * per, ',').replace(',', ' ')), '= %s MB (accept 2.4 MB)' % dec(F(n * per, 10 ** 6)))),
      ('b', 'A Boolean value needs only 1 bit. Suggest why a whole byte is used.', S(1, 'memory is addressed in bytes, so a single bit cannot be read or written on its own')),
      ('c', 'The company decides to store names in Unicode using 2 bytes for each character. Explain one benefit of this and calculate the new size of the file.', S(3, 'names with accents or in other alphabets can be stored correctly', 'one record is now %d bytes' % (per + 40), 'so the file is %s MB (accept 4.2 MB)' % dec(F(n * (per + 40), 10 ** 6)))))

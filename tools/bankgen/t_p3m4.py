"""Paper 3 Mechanics 4 (27 Dec 2026): more B kinds for 3.6.0 SI units, which ran out first when the paper picker was asked for
several papers in a row. See docs/paper3-guide.md."""
from fillkit import Fill, near
from core import half_up
from p3kit import g_, n3

F = Fill(); RATE = F.RATE; register = F.register
SIU, UC, BD = '3.6.0 SI units', 'Units and conversions', 'Base and derived units'
G = 9.8
dc = lambda v: g_(round(float(v), 6)) if abs(float(v)) < 1e5 else '%d' % round(float(v))
ans = lambda v: dc(v) if abs(float(v) * 100 - round(float(v) * 100)) < 1e-6 and abs(float(v)) < 1e4 else '%s (or 2 significant figures)' % n3(v)

m1 = F.kind(SIU, UC, 'mt_si_tank', 1600, 'Spec 6.1 with 8.2 (volume, density and weight in one calculation)')
@F.fam
def f_m1():
    out = []
    for th, a, b, c, liq, rho, em in [('A fish tank', 60, 30, 40, 'water', 1, 8), ('A can', 20, 15, 25, 'oil', .92, 1.2), ('A box', 50, 40, 20, 'sand', 1.6, 3), ('A paddling pool', 200, 150, 30, 'water', 1, 12), ('A crate', 80, 50, 50, 'grain', .75, 15)]:
        V = a * b * c / 1e6; m = V * rho * 1000; W = (m + em) * G
        q = '%s is a cuboid that measures %d cm by %d cm by %d cm inside. Its mass when it is empty is %s kg.\nIt is filled with %s, which has a density of %s g cm^-3' % (th, a, b, c, g_(em), liq, g_(rho))
        nm = th.split(' ', 1)[1]
        parts = [('Find the volume of the %s in m^3' % liq, [['M1', '%s × %s × %s' % (dc(a / 100), dc(b / 100), dc(c / 100))], ['A1', '%s m^3' % dc(V)]]), ('Write the density of the %s in kg m^-3' % liq, [['B1', '%s kg m^-3' % dc(rho * 1000)]]),
                 ('Hence find the total weight of the %s and the %s, in newtons.' % (nm, liq), [['M1', 'mass = %s × %s + %s = %s kg' % (dc(V), dc(rho * 1000), g_(em), dc(m + em))], ['M1', '%s × 9.8' % dc(m + em)], ['A1', '%s N' % (n3(W) if W < 1000 else '%d (or 2 or 3 significant figures)' % round(W))]])]
        out.append(m1(q, parts, 'Change every length to metres before you multiply. A density in g cm^-3 becomes 1000 times as large in kg m^-3.'))
    return out

m2 = F.kind(SIU, UC, 'mt_si_compare_speeds', 1580, 'Spec 6.1 (speeds in different units put in order)')
@F.fam
def f_m2():
    out = []
    for A, B, C in [(('A cyclist travels at 27 km per hour.', 27 / 3.6), ('A runner covers 400 m in 50 seconds.', 8.0), ('A horse covers 1.5 km in 2 minutes.', 12.5)), (('A car travels at 54 km per hour.', 15.0), ('A dog covers 180 m in 15 seconds.', 12.0), ('A bus covers 4.8 km in 5 minutes.', 16.0)),
                    (('A boat travels at 18 km per hour.', 5.0), ('A swimmer covers 100 m in 50 seconds.', 2.0), ('A jogger covers 2.4 km in 10 minutes.', 4.0)), (('A train travels at 126 km per hour.', 35.0), ('A plane on a runway covers 900 m in 20 seconds.', 45.0), ('A racing car covers 7.2 km in 3 minutes.', 40.0)),
                    (('A lorry travels at 81 km per hour.', 22.5), ('A bird covers 250 m in 10 seconds.', 25.0), ('A motorbike covers 5.4 km in 4.5 minutes.', 20.0))]:
        T_ = [('first', A), ('second', B), ('third', C)]; o = sorted([A, B, C], key=lambda z: z[1]); nm = lambda s: s.split(' ')[1] if s.split(' ')[1] not in ('racing',) else 'racing car'
        d = o[2][1] * 60 - o[0][1] * 60
        parts = [('Write each speed in m s^-1', [['B1', '%s m s^-1' % dc(A[1])], ['B1', '%s m s^-1' % dc(B[1])], ['B1', '%s m s^-1' % dc(C[1])]]), ('State which is the fastest.', [['B1ft', 'the ' + nm(o[2][0])]]),
                 ('The fastest and the slowest keep these speeds for one minute. Find how much further the fastest one travels in this time.', [['M1', '(%s - %s) × 60' % (dc(o[2][1]), dc(o[0][1]))], ['A1', '%s m' % dc(d)]])]
        out.append(m2('%s\n%s\n%s' % (A[0], B[0], C[0]), parts, 'To change km per hour to m s^-1, multiply by 1000 and divide by 3600. Speeds can be compared only when they are in the same units.'))
    return out

m3 = F.kind(SIU, BD, 'mt_si_newton_base', 1620, 'Spec 6.1 (derived units written in kg, m and s)')
@F.fam
def f_m3():
    out = []
    for nm, un, rows, eq, c, x, val in [('The moment of a force', 'N m', ['1 N = 1 kg m s^-2', 'kg m^2 s^-2'], 'M = Fd', 'F = 25 N and d = 40 cm', '25 × 0.4', '10 N m'), ('The pressure on a surface', 'N m^-2', ['1 N = 1 kg m s^-2', 'kg m^-1 s^-2'], 'P = F/A', 'F = 60 N and A = 200 cm^2', '60 ÷ 0.02', '3000 N m^-2'),
                                      ('The stiffness of a spring', 'N m^-1', ['1 N = 1 kg m s^-2', 'kg s^-2'], 'k = F/x', 'F = 12 N and x = 8 cm', '12 ÷ 0.08', '150 N m^-1'), ('The gravitational field strength', 'N kg^-1', ['1 N = 1 kg m s^-2', 'm s^-2'], 'g = W/m', 'W = 4.9 N and m = 500 g', '4.9 ÷ 0.5', '9.8 N kg^-1'),
                                      ('The resistance per unit speed', 'N s m^-1', ['1 N = 1 kg m s^-2', 'kg s^-1'], 'k = R/v', 'R = 90 N and v = 54 km per hour', '90 ÷ 15', '6 N s m^-1')]:
        v = eval(x.replace('×', '*').replace('÷', '/')); near(v, float(val.split(' ')[0]))
        parts = [('Use F = ma to write the newton in terms of kg, m and s.', [['M1', 'the units of m are kg and the units of a are m s^-2'], ['A1', rows[0]]]), ('Hence write %s in terms of kg, m and s.' % un, [['B1', rows[1]]]),
                 ('It is calculated from the equation %s\nFind its value when %s' % (eq, c), [['M1', 'changes to SI units: %s' % x], ['A1', val]])]
        out.append(m3('%s is measured in %s' % (nm, un), parts, 'Treat units like algebra: replace N by kg m s^-2 and then collect the powers of each letter.'))
    return out

m4 = F.kind(SIU, UC, 'mt_si_find_mistakes', 1650, 'Spec 6.1 (mistakes with units found and corrected)')
@F.fam
def f_m4():
    out = []
    for ob, m, F_, v, w1 in [('trolley', 400, 2, 36, '400 × a = 2, so a = 0.005 m s^-2'), ('toy car', 250, 1.5, 18, '250 × a = 1.5, so a = 0.006 m s^-2'), ('parcel', 800, 4, 54, '800 × a = 4, so a = 0.005 m s^-2'), ('ball', 600, 9, 72, '600 × a = 9, so a = 0.015 m s^-2'), ('drone', 500, 3, 27, '500 × a = 3, so a = 0.006 m s^-2')]:
        a = F_ / (m / 1000); near(float(w1.split('a = ')[-1].split(' ')[0]), F_ / m); sp_ = v / 3.6; t = sp_ / a
        q = 'A resultant force of %s N acts on a %s of mass %d grams, which starts from rest.\nA student finds the time that it takes to reach a speed of %d km per hour. The student writes\n%s\n%d = 0 + %st, so t = %d seconds' % (g_(F_), ob, m, v, w1, v, g_(F_ / m), round(v / (F_ / m)))
        near(round(v / (F_ / m)), v / (F_ / m))
        parts = [('Explain the two mistakes that the student has made.', [['B1', 'the mass should be in kg: %s kg' % dc(m / 1000)], ['B1', 'the speed should be in m s^-1: %s m s^-1' % dc(sp_)]]),
                 ('Find the correct time.', [['M1', 'a = %s ÷ %s = %s m s^-2' % (g_(F_), dc(m / 1000), dc(a))], ['M1', '%s = 0 + %st' % (dc(sp_), dc(a))], ['A1', 't = %s seconds' % (dc(t) if abs(t * 100 - round(t * 100)) < 1e-6 else n3(t))]])]
        out.append(m4(q, parts, 'An answer that is thousands of seconds long is a warning sign. F = ma and v = u + at work only with kg, m and s.'))
    return out

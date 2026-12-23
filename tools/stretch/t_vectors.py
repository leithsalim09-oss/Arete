"""Stretch set: Vectors (1.10.0 to 1.10.4). No scalar product and no vector equation of a line: neither is on 9MA0."""
from lib import *

T = Topic('vectors', 'Vectors')
S = T.S
pi, sqrt, m = mp.pi, mp.sqrt, mp.mpf
def norm(v): return sqrt(sum(m(x) ** 2 for x in v))


def c():
    def area(P, Q, R): return abs((Q[0] - P[0]) * (R[1] - P[1]) - (R[0] - P[0]) * (Q[1] - P[1])) / 2
    def meet(P, Q, R, U):
        a, b, c_, d = Q[0] - P[0], R[0] - U[0], Q[1] - P[1], R[1] - U[1]; D = a * d - b * c_
        t = ((R[0] - P[0]) * d - b * (R[1] - P[1])) / D; return (P[0] + t * a, P[1] + t * c_), t
    O, A, B = (m(0), m(0)), (m(7), m(1)), (m(2), m(5)); mix = lambda P, Q, t: (P[0] + t * (Q[0] - P[0]), P[1] + t * (Q[1] - P[1]))
    P, Q, R = mix(O, A, m(1) / 3), mix(A, B, m(1) / 3), mix(B, O, m(1) / 3)
    X, s = meet(O, Q, B, P); Y, t = meet(O, Q, A, R); Z, u = meet(A, R, B, P); eq(s, m(3) / 7); eq(t, m(6) / 7)
    eq(area(X, Y, Z) / area(O, A, B), m(1) / 7)
S(['1.10.4', '1.10.2', '1.2.3'], 'One seventh of a triangle', '''In triangle OAB, the position vectors of A and B relative to O are a and b.
P lies on OA with OP : PA = 1 : 2
Q lies on AB with AQ : QB = 1 : 2
R lies on BO with BR : RO = 1 : 2
The line OQ meets BP at X and meets AR at Y. The lines AR and BP meet at Z.''', [
 ('Find, in terms of a and b, vec(OQ), vec(BP) and vec(AR).', '''
B1 vec(OQ) = a + (1/3)(b - a) = (2/3)a + (1/3)b
B1 vec(BP) = (1/3)a - b
B1 vec(AR) = (2/3)b - a'''),
 ('Show that OX : XY : YQ = 3 : 3 : 1', '''
M1 vec(OX) = p((2/3)a + (1/3)b) = b + q((1/3)a - b)
M1 a and b are not parallel, so (2/3)p = (1/3)q and (1/3)p = 1 - q
A1 q = 2p, so p = 3/7
M1 vec(OY) = s((2/3)a + (1/3)b) = a + r((2/3)b - a), so (2/3)s = 1 - r and (1/3)s = (2/3)r
A1 s = 2r, so s = 6/7
A1* vec(OX) = (3/7)vec(OQ) and vec(OY) = (6/7)vec(OQ), so OX : XY : YQ = 3 : 3 : 1, cso'''),
 ('Hence prove that the area of triangle XYZ is exactly one seventh of the area of triangle OAB.', '''
M1 area OAQ = (1/3) area OAB, as AQ = (1/3)AB, and area OAY = (6/7) area OAQ
A1 area OAY = (2/7) area OAB
M1 the same argument from the other two corners gives area ABZ = area BOX = (2/7) area OAB
A1 these three triangles and XYZ fill OAB without overlapping, so area XYZ = 1 - 3(2/7) = 1/7 of area OAB''')],
 'Two separate comparisons of coefficients, then an area argument that uses the symmetry of the construction.', c, bold='ab')


def c():
    A, B, F = (-3, 5, 1), (3, 2, 7), (-1, 4, 3); P = lambda t: tuple(a + t * d for a, d in zip(A, (2, -1, 2)))
    t = min((m(i) / 1000 for i in range(-3000, 5000)), key=lambda t: norm(P(t))); eq(t, 1); eq(norm(P(1)), sqrt(26)); assert P(1) == F and P(3) == B
    eq(norm(P(3)), sqrt(62)); eq(norm(P(-1)), sqrt(62)); assert P(-1) == (-5, 6, -1)
    a, b, c_ = norm(A), norm(B), m(9); s = (a + b + c_) / 2; eq(sqrt(s * (s - a) * (s - b) * (s - c_)), m(9) / 2 * sqrt(26))
S(['1.10.3', '1.10.1', '1.10.4', '1.2.2'], 'The nearest point on a line in three dimensions', SHOW + '''Relative to a fixed origin O, the point A has position vector -3i + 5j + k and the point B has position vector 3i + 2j + 7k
The point P lies on the straight line through A and B, with vec(AP) = t(2i - j + 2k), where t is a real number.''', [
 ('Show that every such point P is on the line AB, and state the value of t when P is at B.', '''
M1 vec(AB) = 6i - 3j + 6k = 3(2i - j + 2k), so AP is parallel to AB and shares the point A
A1 t = 3'''),
 ('Show that OP^2 = 9(t - 1)^2 + 26, and hence find the position vector of the point F on the line that is closest to O.', '''
M1 vec(OP) = (2t - 3)i + (5 - t)j + (1 + 2t)k
A1 OP^2 = 9t^2 - 18t + 35
A1* = 9(t - 1)^2 + 26, cso
A1 least when t = 1: vec(OF) = -i + 4j + 3k'''),
 ('Find the exact area of triangle OAB.', '''
M1 OF is the shortest distance from O to the line, so OF is perpendicular to AB
M1 (1/2) x 9 x sqrt(26)
A1 (9/2) sqrt(26)'''),
 ('The point O is reflected in the line AB to give the point E. Find the position vector of E.', '''
M1 F is the midpoint of OE, so vec(OE) = 2vec(OF)
A1 -2i + 8j + 6k'''),
 ('C is the point on the line AB, other than B, for which OC = OB. Find the position vector of C and state the name given to the quadrilateral OBEC.', '''
M1 OP^2 = 62 gives (t - 1)^2 = 4, so t = -1
A1 vec(OC) = -5i + 6j - k
B1 a rhombus, as F is the midpoint of both diagonals and they are perpendicular''')],
 'The shortest distance in 3D is done by completing the square, since the scalar product is not on the specification.', c)


def c():
    p = 3 * sqrt(2); A, B, C = (p, p, 0), (p, 0, p), (0, p, p); G = tuple(sum(v) / 4 for v in zip(A, B, C))
    for u in (A, B, C): eq(norm(u), 6)
    eq(norm([x - y for x, y in zip(A, B)]), 6); eq(norm(G), 3 * sqrt(6) / 2); eq(norm([x - y for x, y in zip(A, G)]), 3 * sqrt(6) / 2)
    r2 = norm(G) ** 2; eq((2 * r2 - 36) / (2 * r2), -m(1) / 3)
S(['1.10.4', '1.10.2', '1.10.1', '1.5.0'], 'Seven lines through one point', SHOW + '''OABC is a tetrahedron. The position vectors of A, B and C relative to O are a, b and c.
The point D has position vector (1/3)(a + b + c) and the point G has position vector (1/4)(a + b + c).''', [
 ('Show that G lies on the line OD and on the line that joins the midpoint of OA to the midpoint of BC.', '''
B1 vec(OG) = (3/4)vec(OD), so G is on OD
M1 the midpoints are M = (1/2)a and N = (1/2)(b + c), and vec(MN) = (1/2)(b + c - a)
A1 vec(MG) = (1/4)(b + c - a) = (1/2)vec(MN), so G is the midpoint of MN'''),
 ('E is the point with position vector (1/3)(b + c). Show that G lies on AE, and find the ratio AG : GE.', '''
M1 vec(AE) = (1/3)(b + c) - a and vec(AG) = (1/4)(b + c) - (3/4)a
A1 vec(AG) = (3/4)vec(AE), so G is on AE and AG : GE = 3 : 1'''),
 ('''In a particular tetrahedron
a = 3sqrt(2)(i + j), b = 3sqrt(2)(i + k), c = 3sqrt(2)(j + k)
Show that every edge has length 6, and that G is the same distance from O and from A.''', '''
M1 OA = 3sqrt(2) x sqrt(2) = 6, and the same for OB and OC
A1 vec(AB) = 3sqrt(2)(-j + k) has length 6, and the same for BC and CA
M1 vec(OG) = (1/4)(6sqrt(2))(i + j + k) = ((3sqrt(2))/2)(i + j + k), with length ((3sqrt(2))/2) x sqrt(3)
A1 vec(AG) = ((3sqrt(2))/2)(-i - j + k), which has the same length, (3sqrt(6))/2'''),
 ('Hence find the exact value of cos(OGA), and the size of angle OGA to the nearest 0.1 degrees.', '''
M1 cosine rule in triangle OGA: (27/2 + 27/2 - 36)/(2 x 27/2)
A1 -1/3
A1 109.5 degrees''')],
 'A general proof in three vectors, then an angle in 3D that has to come from the cosine rule.', c, bold='abc')


def c():
    R = lambda l: (3 * l + 10, 4 * l - 5); l = min((m(i) / 1000 for i in range(-3000, 3000)), key=lambda l: norm(R(l))); eq(l, -.4); eq(norm(R(m(-.4))), 11)
    eq(5 * sqrt(5), norm((10, -5))); a = R(sqrt(5)); P = (3 * sqrt(5), 4 * sqrt(5)); Q = (10, -5)
    cs = lambda u, v: (u[0] * v[0] + u[1] * v[1]) / norm(u) / norm(v); eq(cs(a, P), cs(a, Q))
    r = [x for x in (m(2), m(-14) / 5)]; [eq(norm(R(x)), sqrt(265)) for x in r]
S(['1.10.4', '1.10.1', '1.2.2', '1.3.0'], 'A force you can adjust', SHOW + '''Two forces act on a particle:
P = c(3i + 4j) newtons and Q = (10i - 5j) newtons
where c is a real constant that can be positive or negative. The resultant of P and Q is R newtons.''', [
 ('Show that the square of the magnitude of R is 25c^2 + 20c + 125', '''
M1 R = (3c + 10)i + (4c - 5)j
A1* (3c + 10)^2 + (4c - 5)^2 = 25c^2 + 20c + 125, cso'''),
 ('Find the value of c for which the magnitude of R is least, and show that R is then perpendicular to P.', '''
M1 25(c + 2/5)^2 + 121
A1 c = -2/5, with least magnitude 11
M1 R = (44/5)i - (33/5)j, which has gradient -3/4, and P has gradient 4/3
A1 (-3/4) x (4/3) = -1, so R is perpendicular to P'''),
 ('Find the values of c for which the magnitude of R is sqrt(265)', '''
M1 25c^2 + 20c - 140 = 0, so 5c^2 + 4c - 28 = 0
A1 c = 2 or c = -14/5'''),
 ('Find the exact positive value of c for which R bisects the angle between P and Q, explaining your reasoning.', '''
M1 P, Q and R are two sides and a diagonal of a parallelogram. The diagonal bisects the angle exactly when the parallelogram is a rhombus, so P and Q must have equal magnitudes
M1 5c = sqrt(10^2 + 5^2)
A1 c = sqrt(5)''')],
 'The last part is one line of working once a rhombus is spotted, and very long if it is not.', c, bold='PQR')


def c():
    A, B, C, D = (0, 0), (6, 2), (8, 6), (0, 10); M = lambda P, Q: ((m(P[0]) + Q[0]) / 2, (m(P[1]) + Q[1]) / 2)
    q = [M(A, B), M(B, C), M(C, D), M(D, A)]; sd = [norm((q[(i + 1) % 4][0] - q[i][0], q[(i + 1) % 4][1] - q[i][1])) for i in range(4)]
    for x in sd: eq(x, 5)
    eq(norm((q[2][0] - q[0][0], q[2][1] - q[0][1])), 5 * sqrt(2))
    v = [A, B, C, D]; eq(abs(sum(v[i][0] * v[(i + 1) % 4][1] - v[(i + 1) % 4][0] * v[i][1] for i in range(4))) / m(2), 50)
    cr = [(v[(i + 1) % 4][0] - v[i][0]) * (v[(i + 2) % 4][1] - v[(i + 1) % 4][1]) - (v[(i + 1) % 4][1] - v[i][1]) * (v[(i + 2) % 4][0] - v[(i + 1) % 4][0]) for i in range(4)]; assert all(x > 0 for x in cr)
S(['1.10.4', '1.10.0', '1.10.3', '1.1.0'], 'Joining the midpoints', SHOW + '''ABCD is a quadrilateral. The position vectors of A, B, C and D are a, b, c and d.
K, L, M and N are the midpoints of AB, BC, CD and DA.''', [
 ('Prove that KLMN is always a parallelogram.', '''
M1 vec(KL) = (1/2)(b + c) - (1/2)(a + b) = (1/2)(c - a)
A1 vec(NM) = (1/2)(c + d) - (1/2)(d + a) = (1/2)(c - a)
A1 vec(KL) = vec(NM), so one pair of opposite sides is equal and parallel, and KLMN is a parallelogram'''),
 ('Prove that KLMN is a rhombus if and only if the diagonals of ABCD have equal length.', '''
M1 KL has length (1/2)AC, and in the same way vec(LM) = (1/2)(d - b) has length (1/2)BD
A1 a parallelogram is a rhombus exactly when two adjacent sides are equal: KL = LM if and only if AC = BD'''),
 ('''In one case A is the origin, B has position vector 6i + 2j and C has position vector 8i + 6j
Given that KLMN is a square and that ABCD is convex, find the position vector of D.''', '''
M1 BD must have the same length as AC, which is 10, and be perpendicular to AC
A1 vec(BD) = -6i + 8j or vec(BD) = 6i - 8j
M1 D is 0i + 10j or 12i - 6j. In a convex quadrilateral B and D are on opposite sides of AC, whose equation is y = (3/4)x
A1 B is below this line, so D must be above it: D has position vector 0i + 10j'''),
 ('Find the area of ABCD.', '''
M1 the diagonals are perpendicular, so the area is (1/2) × AC × BD
A1 50''')],
 'Two general proofs, then a square that has to be translated into a condition on the diagonals.', c, bold='abcd')

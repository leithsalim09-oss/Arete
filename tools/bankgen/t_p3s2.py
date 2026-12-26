"""Paper 3 Statistics 2 (26 Dec 2026): conditional probability, events, discrete distributions.
Each kind twins a real 9MA0/31 question (docs/papers/paper3-statistics.md), named in `source`. See docs/paper3-guide.md."""
import math
from sympy import Rational as R_, symbols, solve, expand
from fillkit import Fill, fr, near
from core import half_up
from p3kit import *
from p3kit import _svg

F = Fill(); RATE = F.RATE; register = F.register
EVT, CON, DIS = '2.3.0 Mutually exclusive and independent', '2.3.1 Conditional probability', '2.3.2 Modelling with probability'
dc = lambda v: g_(round(float(v), 6))
Q_ = lambda s: R_(str(s))
aw = lambda v: fr(v) if R_(v).q < 10 else '%s (or awrt %s)' % (fr(v), n3(v))


def venn2(names, r):
    """two overlapping sets. r: first only, both, second only, outside"""
    b = ['<rect x="8" y="8" width="314" height="174" fill="none" stroke="#000" stroke-width="1.4"/>', C(125, 98, 66), C(205, 98, 66), T(72, 40, names[0], True), T(258, 40, names[1], True)]
    for (x, y), s in zip([(95, 103), (165, 103), (235, 103), (296, 172)], r): b.append(T(x, y, s, str(s)[:1].isalpha()))
    return _svg(330, 190, b)


# ================================================================ 2.3.1 Conditional probability
TREE, TWT, VEN = 'Tree diagrams', 'Two-way tables', 'Conditional probability with Venn diagrams'
c1 = F.kind(CON, TREE, 'ps_cond_bags', 1610, 'June 2019 Paper 31 Q1')
@F.fam
def f_c1():
    out = []
    for th, x, y, (a, b), (p, q), (s, t), who in [('counters', 'red', 'blue', (3, 5), (4, 3), (2, 7), 'Amir'), ('beads', 'gold', 'silver', (4, 6), (5, 2), (3, 5), 'Freya'), ('marbles', 'green', 'white', (5, 4), (2, 6), (6, 1), 'Josh'),
                                                  ('discs', 'black', 'white', (2, 9), (7, 3), (4, 8), 'Nina'), ('balls', 'yellow', 'purple', (7, 2), (3, 8), (5, 4), 'Tom')]:
        A, X, Y = R_(a, a + b), R_(p, p + q), R_(s, s + t); one = A * (1 - X) + (1 - A) * Y; tot = A * (1 - X) + (1 - A) * (1 - Y); back = A * (1 - X) / tot
        Q = 'Bag P contains %d %s and %d %s %s.\nBag Q contains %d %s and %d %s %s.\nBag R contains %d %s and %d %s %s.\n%s takes one of the %s at random from bag P.\nIf it is %s, %s then takes one at random from bag Q. If it is %s, %s takes one at random from bag R.' % (a, x, b, y, th, p, x, q, y, th, s, x, t, y, th, who, th, x, who, y, who)
        parts = [('Draw a tree diagram to represent this information.', [['B1', 'first branches %s and %s' % (fr(A), fr(1 - A))], ['B1', 'second branches %s and %s after %s, then %s and %s after %s' % (fr(X), fr(1 - X), x, fr(Y), fr(1 - Y), y)]]),
                 ('Find the probability that both of the %s taken are %s.' % (th, x), [['B1', '%s × %s = %s' % (fr(A), fr(X), fr(A * X))]]),
                 ('Find the probability that exactly one of the %s taken is %s.' % (th, x), [['M1', '%s × %s + %s × %s' % (fr(A), fr(1 - X), fr(1 - A), fr(Y))], ['A1', aw(one)]]),
                 ('Given that the second one taken is %s, find the probability that the first one taken was %s.' % (y, x), [['M1', 'P(second %s) = %s × %s + %s × %s = %s' % (y, fr(A), fr(1 - X), fr(1 - A), fr(1 - Y), fr(tot))], ['M1', '%s ÷ %s' % (fr(A * (1 - X)), fr(tot))], ['A1', aw(back)]])]
        out.append(c1(Q, parts, 'Part (d) goes backwards through the tree. The bottom of the fraction is every route that ends in %s, and the top is just the one route that starts with %s.' % (y, x)))
    return out

c2 = F.kind(CON, TREE, 'ps_cond_work_back', 1650, 'June 2025 Paper 31 Q1')
@F.fam
def f_c2():
    out = []
    for q, p, x, tot, two, cond, bk in [
            ('Each day Leila either cycles or walks to work.\nThe probability that she cycles is %s\nWhen she cycles, the probability that she is late is %s\nWhen she walks, the probability that she is late is r\nThe probability that she is late on any day is %s', '0.7', '0.1', '0.145', 'Two days are chosen at random. Find the probability that she is late on at least one of them.', 'she is not late one day', 'she cycled that day'),
            ('A company buys all of its screens from two suppliers, X and Y.\nThe probability that a screen is from X is %s\nThe probability that a screen from X is faulty is %s\nThe probability that a screen from Y is faulty is r\nThe probability that a screen is faulty is %s', '0.6', '0.03', '0.05', 'Two screens are chosen at random. Find the probability that at least one of them is faulty.', 'a screen is not faulty', 'it is from X'),
            ('The probability that a tennis player\'s first serve is in is %s\nWhen it is in, the probability that she wins the point is %s\nWhen it is not in, the probability that she wins the point is r\nThe probability that she wins a point is %s', '0.65', '0.8', '0.695', 'Two points are chosen at random. Find the probability that she wins at least one of them.', 'she loses a point', 'her first serve was in'),
            ('The probability that it rains on any day is %s\nWhen it rains, the probability that a shop sells out of umbrellas is %s\nWhen it does not rain, the probability that it sells out is r\nThe probability that it sells out on any day is %s', '0.35', '0.6', '0.34', 'Two days are chosen at random. Find the probability that it sells out on at least one of them.', 'it does not sell out one day', 'it rained that day'),
            ('Sam knows some of the answers in a quiz and guesses the others.\nThe probability that Sam knows an answer is %s\nWhen Sam knows it, the probability of being right is %s\nWhen Sam guesses, the probability of being right is r\nThe probability that Sam is right is %s', '0.75', '0.96', '0.77', 'Two of the questions are chosen at random. Find the probability that Sam is right on at least one of them.', 'Sam is wrong on a question', 'Sam knew the answer')]:
        P_, X, T_ = map(Q_, (p, x, tot)); r = (T_ - P_ * X) / (1 - P_); assert 0 < r < 1; back = P_ * (1 - X) / (1 - T_)
        parts = [('Find the value of r.', [['M1', '%s × %s + %s × r = %s' % (p, x, dc(1 - P_), tot)], ['A1', 'r = %s' % dc(r)]]),
                 ('Draw a tree diagram to show all of the probabilities.', [['B1', 'first branches %s and %s' % (p, dc(1 - P_))], ['B1ft', 'second branches %s and %s, then %s and %s' % (x, dc(1 - X), dc(r), dc(1 - r))]]),
                 (two, [['M1', '1 - (1 - %s)^2' % tot], ['A1', 'awrt %s' % n3(1 - (1 - T_) ** 2)]]),
                 ('Given that %s, find the probability that %s.' % (cond, bk), [['M1', '(%s × %s) ÷ (1 - %s)' % (p, dc(1 - X), tot)], ['A1', 'awrt %s' % n3(back)]])]
        out.append(c2(q % (p, x, tot), parts, 'The total probability is the sum of the two routes, which gives an equation in r. In the last part the condition is the "not" event, so 1 - %s goes on the bottom.' % tot))
    return out

c3 = F.kind(CON, VEN, 'ps_cond_venn_two', 1620, 'June 2023 Paper 31 Q1')
@F.fam
def f_c3():
    out = []
    for pa, pb, nm in [('0.4', '0.35', ('A', 'B')), ('0.6', '0.45', ('A', 'B')), ('0.3', '0.8', ('C', 'D')), ('0.75', '0.4', ('R', 'S')), ('0.64', '0.25', ('F', 'G')), ('0.2', '0.65', ('A', 'B'))]:
        A, B = Q_(pa), Q_(pb); x = A * B; a, b, o = A - x, B - x, 1 - A - B + x; s, t = nm
        parts = [('Given that P(%s) = %s, find the value of p.' % (s, pa), [['B1', 'p = %s - %s = %s' % (pa, dc(a), dc(x))]]),
                 ('Given also that %s and %s are independent, find the value of q and the value of r.' % nm, [['M1', '%s × P(%s) = %s' % (pa, t, dc(x))], ['A1', 'P(%s) = %s, so q = %s' % (t, pb, dc(b))], ['A1', 'r = 1 - %s - %s - %s = %s' % (dc(a), dc(x), dc(b), dc(o))]]),
                 ('Find P(%s ∪ %s\').' % nm, [['B1', '1 - %s = %s' % (dc(b), dc(1 - b))]]),
                 ('Write down P(%s | %s\'), giving a reason for your answer.' % nm, [['B1', '%s, because %s and %s are independent, so knowing about %s does not change P(%s) (or %s ÷ %s)' % (pa, s, t, t, s, dc(a), dc(1 - B))]])]
        out.append(c3('The Venn diagram shows the probabilities associated with two events, %s and %s, where p, q and r are probabilities.' % nm, parts, 'Independent means P(%s) × P(%s) = P(%s ∩ %s). It also means that a probability "given %s" or "given %s\'" is the same as P(%s), so part (d) needs no working.' % (s, t, s, t, t, t, s), diagram=venn2(nm, (dc(a), 'p', 'q', 'r'))))
    return out

c4 = F.kind(CON, VEN, 'ps_cond_venn_chain', 1750, 'Oct 2020 Paper 31 Q1')
@F.fam
def f_c4():
    out = []
    for nm, pa, ab, bo, bc_, pc_ in [(('A', 'B', 'C'), '0.4', '0.14', '0.11', '0.1', '0.25'), (('R', 'S', 'T'), '0.5', '0.2', '0.12', '0.08', '0.32'), (('F', 'G', 'H'), '0.2', '0.09', '0.15', '0.21', '0.3'), (('X', 'Y', 'Z'), '0.25', '0.15', '0.25', '0.2', '0.35'), (('A', 'B', 'C'), '0.3', '0.12', '0.18', '0.1', '0.16')]:
        A, X, Bo, Z, C_ = map(Q_, (pa, ab, bo, bc_, pc_)); B = X + Bo + Z; assert A * B == X; co = C_ - Z; o = 1 - A - Bo - C_; assert o > 0; a, b, c = nm; un = A + Bo + Z
        parts = [('Write down two of these events that are mutually exclusive.', [['B1', '%s and %s' % (a, c)]]),
                 ('Given that %s and %s are independent, find the value of p.' % (a, b), [['M1', 'P(%s) = %s + %s + %s = %s' % (b, ab, bo, bc_, dc(B))], ['M1', '(p + %s) × %s = %s' % (ab, dc(B), ab)], ['A1', 'p = %s' % dc(A - X)]]),
                 ('Given that P(%s) = %s, find the value of q and the value of r.' % (c, pc_), [['B1', 'q = %s - %s = %s' % (pc_, bc_, dc(co))], ['B1ft', 'r = %s' % dc(o)]]),
                 ('Find P(%s\' | %s).' % (b, c), [['M1', '%s ÷ %s' % (dc(co), pc_)], ['A1', fr(co / C_)]]),
                 ('Find the probability that both %s and %s happen, given that at least one of %s and %s happens.' % (a, b, a, b), [['M1', '%s ÷ %s' % (ab, dc(un))], ['A1', aw(X / un)]])]
        out.append(c4('The Venn diagram shows the probabilities associated with three events, %s, %s and %s, where p, q and r are probabilities.' % nm, parts, 'Mutually exclusive events do not overlap in the diagram. For independence, add up everything inside the circle for %s first, including the part it shares with %s.' % (b, c), diagram=venn_chain(nm, ('p', ab, bo, bc_, 'q', 'r'))))
    return out

c5 = F.kind(CON, TWT, 'ps_cond_two_way', 1740, 'June 2022 Paper 31 Q5')
@F.fam
def f_c5():
    out = []
    for who, r1, r2, cs, t1, t2, pcs, ev, L_, k in [('workers at a company', 'Full time', 'Part time', ('Office', 'Factory', 'Sales'), (60, 85, 35), (20, 15, 35), (45, 20, 30), 'has a parking permit', 'S', 12), ('members of a sports club', 'Adult', 'Junior', ('Tennis', 'Squash', 'Golf'), (48, 30, 72), (52, 20, 28), (25, 40, 60), 'has a locker', 'L', 24),
            ('students at a college', 'Year 12', 'Year 13', ('Science', 'Arts', 'Languages'), (90, 65, 25), (70, 55, 15), (35, 20, 45), 'has a part-time job', 'J', 56), ('patients at a clinic', 'New', 'Returning', ('Morning', 'Afternoon', 'Evening'), (22, 40, 18), (58, 60, 22), (15, 30, 25), 'is over 60', 'V', 38), ('customers of a garage', 'Private', 'Business', ('Car', 'Van', 'Motorbike'), (105, 20, 25), (15, 80, 5), (40, 25, 20), 'pays by phone', 'M', 26)]:
        tot = [a + b for a, b in zip(t1, t2)]; N = sum(tot); ne = [R_(t * p, 100) for t, p in zip(tot, pcs)]; assert all(v.q == 1 for v in ne), ne; E_ = sum(ne); P2 = sum(t2)
        Q = 'The two-way table shows the numbers of %s in different groups.\nGroup | %s | Total\n%s | %s | %d\n%s | %s | %d\nThe percentage of the people in each column for whom it is true that the person %s is\nGroup | %s\nPercentage | %s\nOne person is chosen at random.\nT is the event that the person is in the row "%s" and %s is the event that the person %s.' % (
            who, ' | '.join(cs), r1, ' | '.join(map(str, t1)), sum(t1), r2, ' | '.join(map(str, t2)), P2, ev, ' | '.join(cs), ' | '.join('%d%%' % p for p in pcs), r2, L_, ev)
        parts = [('Find P(T).', [['B1', '%d/%d = %s' % (P2, N, fr(R_(P2, N)))]]),
                 ('Given T, find the probability that the person is in the column "%s".' % cs[0], [['B1', '%d/%d = %s' % (t2[0], P2, fr(R_(t2[0], P2)))]]),
                 ('Show that P(%s) = %s' % (L_, fr(E_ / N)), [['M1', 'numbers: %s' % ', '.join(map(str, ne))], ['A1*', 'total %d, and %d/%d = %s' % (E_, E_, N, fr(E_ / N))]]),
                 ('Of the people for whom %s is true, %d are in the row "%s".\nDraw a Venn diagram to represent the events T and %s, showing the number of people in each region.' % (L_, k, r2, L_), [['B1', 'both T and %s: %d' % (L_, k)], ['B1', 'T only: %d, %s only: %d' % (P2 - k, L_, E_ - k)], ['B1', 'outside both: %d' % (N - P2 - E_ + k)]]),
                 ('Find P(%s | T\').' % L_, [['M1', '%d ÷ %d' % (E_ - k, N - P2)], ['A1', aw(R_(E_ - k, N - P2))]])]
        out.append(c5(Q, parts, 'Turn every percentage into a number of people first, because percentages of different groups cannot be added together. For "given T\'", only the %d people outside T count.' % (N - P2)))
    return out

c6 = F.kind(CON, TWT, 'ps_cond_table_basic', 1590, 'June 2022 Paper 31 Q5')
@F.fam
def f_c6():
    out = []
    for who, r1, r2, k1, k2, (a, b, c, d), n1_, n2_ in [('150 people at a cinema', 'Adult', 'Child', 'Popcorn', 'Without popcorn', (32, 58, 41, 19), 'an adult', 'popcorn'), ('200 flights', 'Morning', 'Evening', 'Punctual', 'Late', (96, 24, 52, 28), 'a morning flight', 'on time'), ('120 homes', 'Garden', 'Without garden', 'Pet', 'Without pet', (45, 27, 18, 30), 'a garden', 'a pet'),
            ('180 cars', 'Petrol', 'Electric', 'White', 'Not white', (30, 84, 24, 42), 'petrol', 'white'), ('250 orders', 'Online', 'In a shop', 'Returned', 'Kept', (54, 96, 16, 84), 'online', 'returned')]:
        N = a + b + c + d; assert who.startswith(str(N)); assert R_(a + b, N) * R_(a + c, N) != R_(a, N); one = who.split(' ')[1].replace('people', 'person').rstrip('s')
        Q = 'The table shows information about %s.\nGroup | %s | %s | Total\n%s | %d | %d | %d\n%s | %d | %d | %d\nTotal | %d | %d | %d\nOne %s is chosen at random.\nA is the event "%s" and B is the event "%s".' % (who, k1, k2, r1, a, b, a + b, r2, c, d, c + d, a + c, b + d, N, one, r1.lower(), k1.lower())
        parts = [('Find P(A ∩ B).', [['B1', '%d/%d = %s' % (a, N, fr(R_(a, N)))]]),
                 ('Find P(A\' | B).', [['M1', 'uses %d as the total' % (a + c)], ['A1', '%d/%d = %s' % (c, a + c, fr(R_(c, a + c)))]]),
                 ('Determine whether A and B are statistically independent.', [['M1', 'P(A) × P(B) = %s × %s = %s' % (fr(R_(a + b, N)), fr(R_(a + c, N)), n3(R_((a + b) * (a + c), N * N)))], ['A1', 'this is not equal to P(A ∩ B) = %s, so they are not independent' % n3(R_(a, N))]]),
                 ('Two different ones are chosen at random. Find the probability that A and B are true for both of them.', [['M1', '%d/%d × %d/%d' % (a, N, a - 1, N - 1)], ['A1', 'awrt %s' % n3(R_(a * (a - 1), N * (N - 1)))]])]
        out.append(c6(Q, parts, '"Given B" tells you which total goes on the bottom. For independence, compare P(A) × P(B) with P(A ∩ B), and show both numbers.'))
    return out

c7 = F.kind(CON, VEN, 'ps_cond_from_conditionals', 1790, 'Spec 3.2 with 3.1 (events from two conditional probabilities; wording of June 2024 Paper 31 Q6)')
@F.fam
def f_c7():
    out = []; cx = lambda v: '%sx' % fr(v) if R_(v).q == 1 else '(%s)x' % fr(v)
    for v, w, t in [('2/5', '1/3', '1/10'), ('1/4', '1/2', '3/20'), ('3/5', '3/8', '3/20'), ('1/5', '2/3', '1/10'), ('3/10', '1/4', '3/40')]:
        V, W, T_ = map(Q_, (v, w, t)); A, B = T_ / V, T_ / W; U = A + B - T_; assert U < 1; ind = A * B == T_
        Q = 'The events A and B are such that\nP(B | A) = %s     P(A | B) = %s     P(A ∪ B) = %s\nLet P(A ∩ B) = x' % (v, w, fr(U))
        parts = [('Write down P(A) and P(B) in terms of x.', [['B1', 'P(A) = %s' % cx(1 / V)], ['B1', 'P(B) = %s' % cx(1 / W)]]),
                 ('Hence find the value of x.', [['M1', '%s + %s - x = %s' % (cx(1 / V), cx(1 / W), fr(U))], ['A1', 'x = %s' % t]]),
                 ('Determine whether A and B are independent.', [['M1', 'P(A) × P(B) = %s × %s = %s' % (fr(A), fr(B), fr(A * B))], ['A1', 'this %s P(A ∩ B) = %s, so they %s independent' % ('is equal to' if ind else 'is not equal to', t, 'are' if ind else 'are not')]]),
                 ('Find P(B | A\').', [['M1', '(%s - %s) ÷ (1 - %s)' % (fr(B), t, fr(A))], ['A1', fr((B - T_) / (1 - A))]])]
        out.append(c7(Q, parts, 'Turn each conditional probability round: P(B | A) = x ÷ P(A), so P(A) = x ÷ P(B | A). Then the addition rule has only x in it.'))
    return out

c8 = F.kind(CON, VEN, 'ps_cond_greatest', 1950, 'June 2024 Paper 31 Q6')
@F.fam
def f_c8():
    out = []
    for nm, a0, x, c0, v in [(('A', 'B', 'C'), '0.3', '0.2', '0.35', '0.4'), (('A', 'B', 'C'), '0.35', '0.15', '0.4', '0.3'), (('R', 'S', 'T'), '0.12', '0.28', '0.45', '0.7'), (('F', 'G', 'H'), '0.24', '0.36', '0.3', '0.6'), (('X', 'Y', 'Z'), '0.2', '0.05', '0.7', '0.2')]:
        a, b, c = nm; A0, X, C_, V = map(Q_, (a0, x, c0, v)); A = A0 + X; B = X / A; Qm = B - X; R0 = 1 - A - Qm; assert R0 > 0 and Qm > 0
        qx = min(Qm, C_); qn = C_ - R0; assert qn > 0 and Qm < C_, (nm, Qm, C_, qn); qv = B - V * (1 - C_); assert qn < qv < qx, (nm, qn, qv, qx)
        parts = [('Write down two of these events that are mutually exclusive.', [['B1', '%s and %s' % (a, c)]]),
                 ('Given that %s and %s are independent, find the value of p + q.' % (a, b), [['M1', '%s × P(%s) = %s, so P(%s) = %s' % (dc(A), b, x, b, dc(B))], ['A1', 'p + q = %s' % dc(Qm)]]),
                 ('Given also that P(%s) = %s, find\n(i) the greatest possible value of P(%s | %s)\n(ii) the least possible value of P(%s | %s)' % (c, c0, b, c, b, c), [['M1', 'P(%s | %s) = q ÷ %s, and q ≤ %s because p ≥ 0' % (b, c, c0, dc(Qm))], ['A1', '(i) %s' % fr(qx / C_)], ['M1', 'r + s = %s and s ≥ 0, so r ≤ %s and q ≥ %s - %s' % (dc(R0), dc(R0), c0, dc(R0))], ['A1', '(ii) %s' % fr(qn / C_)]]),
                 ('Given also that P(%s | %s\') = %s, find the value of q.' % (b, c, v), [['M1', '(%s - q) ÷ (1 - %s) = %s' % (dc(B), c0, v)], ['A1', 'q = %s' % dc(qv)]])]
        out.append(c8('The Venn diagram shows the probabilities associated with three events, %s, %s and %s, where p, q, r and s are probabilities.' % nm, parts, 'Every region has to be at least 0, and that is what limits q. Making q bigger empties p, and making q smaller pushes probability into r until s runs out.', diagram=venn_chain(nm, (a0, x, 'p', 'q', 'r', 's'))))
    return out

c9 = F.kind(CON, TREE, 'ps_cond_spinner', 1930, 'June 2023 Paper 31 Q5')
@F.fam
def f_c9():
    out = []
    for vals, k, who, act, unit in [((20, 30, 50), '12', 'Ava', 'throws a hoop over a post', 'cm'), ((2, 5, 8), '1.5', 'Liam', 'throws a ball into a net', 'metres'), ((10, 15, 25), '8', 'Zoe', 'hits a target with an arrow', 'metres'), ((3, 4, 9), '2.4', 'Ravi', 'knocks over a can', 'metres'), ((40, 60, 100), '25', 'Ellie', 'lands a coin in a cup', 'cm')]:
        K = Q_(k); S_ = sum(vals); ps = [R_(v, S_) for v in vals]; tot = 3 * K / S_; assert tot == sum(p * K / v for p, v in zip(ps, vals)); bk = ps[2] * (1 - K / vals[2]) / (1 - tot)
        Q = 'A spinner can land on one of the three numbers %d, %d and %d\nThe random variable X represents the number that the spinner lands on.\nWhen the spinner lands on x, %s stands x %s away and has one try. S is the event that %s %s.\nIt is given that P(S | X = x) = k/x, where k is a constant, and that\nP(S ∩ X = %d) = P(S ∩ X = %d) = P(S ∩ X = %d)' % (*vals, who, unit, who, act, *vals)
        parts = [('Find the probability distribution of X.', [['M1', 'P(S ∩ X = x) = P(X = x) × k/x'], ['M1', 'this is equal for all three, so P(X = x) = cx for a constant c'], ['M1', 'c(%d + %d + %d) = 1' % vals], ['A1', 'c = 1/%d' % S_], ['A1', 'P(X = %d) = %s, P(X = %d) = %s, P(X = %d) = %s' % (vals[0], fr(ps[0]), vals[1], fr(ps[1]), vals[2], fr(ps[2]))]]),
                 ('Given that k = %s, find\n(i) P(S)\n(ii) P(X = %d | S\')' % (k, vals[2]), [['B1', '(i) 3 × %s/%d = %s' % (k, S_, fr(tot))], ['M1', '(ii) %s × (1 - %s) ÷ (1 - %s)' % (fr(ps[2]), fr(K / vals[2]), fr(tot))], ['A1', aw(bk)]]),
                 ('Explain why the model P(S | X = x) = k/x could not be used for all positive values of x.', [['B1', 'when x < k the value of k/x is more than 1, which is not possible for a probability']])]
        out.append(c9(Q, parts, 'Write the equal joint probabilities as P(X = x) × k/x. The k cancels when you compare them, so P(X = x) has to be proportional to x.'))
    return out

c10 = F.kind(CON, TREE, 'ps_cond_test_range', 1920, 'Spec 3.2 and 3.3 (a test with a proportion to find; layout of June 2025 Paper 31 Q1)')
@F.fam
def f_c10():
    out = []
    for ctx, it_, D, s, f, t in [('A test is used to find out whether a cow has a disease.', 'cow', 'has the disease', '0.95', '0.05', '0.5'), ('A scanner is used to find out whether a bag contains liquid.', 'bag', 'contains liquid', '0.9', '0.1', '0.75'), ('A machine is used to find out whether a coin is a fake.', 'coin', 'is a fake', '0.98', '0.02', '0.7'), ('A program is used to find out whether an email is spam.', 'message', 'is spam', '0.96', '0.06', '0.8'), ('A sensor is used to find out whether a pipe has a leak.', 'pipe', 'has a leak', '0.84', '0.04', '0.7')]:
        S_, F_, T_ = map(Q_, (s, f, t)); d = S_ - F_; g0 = math.gcd(math.gcd(int(S_ * 100), int(d * 100)), int(F_ * 100)); a, b, c = int(S_ * 100) // g0, int(d * 100) // g0, int(F_ * 100) // g0; ex = lambda z: a * z / (b * z + c)
        root = T_ * c / (a - T_ * b); near(ex(root), T_); P1 = R_(1, 10); neg = (1 - S_) * P1 / ((1 - S_) * P1 + (1 - F_) * (1 - P1)); co = lambda v: '' if v == 1 else str(v)
        ctx = ctx.replace('an email', 'a message')
        Q = '%s\nThe probability that a %s %s is p.\nWhen a %s %s, the probability that the result is positive is %s\nOtherwise, the probability that the result is positive is %s' % (ctx, it_, D, it_, D, s, f)
        parts = [('Show that the probability that a %s with a positive result %s is %sp/(%sp + %s)' % (it_, D, co(a), co(b), c), [['M1', 'P(positive) = %sp + %s(1 - p)' % (s, f)], ['M1', '%sp ÷ (%sp + %s(1 - p))' % (s, s, f)], ['A1*', 'multiplies out the bottom, %sp + %s, and simplifies' % (dc(d), f)]]),
                 ('Find the set of values of p for which this probability is more than %s' % t, [['M1', '%sp > %s(%sp + %s)' % (co(a), t, co(b), c)], ['M1', '%sp > %s' % (dc(a - T_ * b), dc(T_ * c))], ['A1', 'p > %s (and p ≤ 1)' % fr(root)]]),
                 ('In fact p = 0.1\nFind the probability that a %s with a negative result %s.' % (it_, D), [['M1', '(0.1 × %s) ÷ (0.1 × %s + 0.9 × %s)' % (dc(1 - S_), dc(1 - S_), dc(1 - F_))], ['A1', 'awrt %s' % n3(neg)]]),
                 ('Use your answers to comment on how useful each result is when p = 0.1', [['B1', 'a negative result is very reliable, but only %s of the positive results are correct' % n3(ex(P1))]])]
        out.append(c10(Q, parts, 'Draw the tree with p and 1 - p on the first branches. The bottom of the fraction is both routes to a positive result. It is safe to multiply by it, because it is always positive.'))
    return out

# ================================================================ 2.3.0 Events
IND, MEX = 'Independent events', 'Mutually exclusive events'
e1 = F.kind(EVT, IND, 'ps_event_indep', 1600, 'Oct 2021 Paper 31 Q4')
@F.fam
def f_e1():
    out = []
    for pa, pb, nb, ctx in [('0.4', '0.3', '0.28', 'a person likes tea and B is the event that the person likes coffee'), ('0.55', '0.6', '0.22', 'a car is electric and B is the event that it is new'), ('0.35', '0.5', '0.21', 'a student has a dog and B is the event that the student has a cat'), ('0.6', '0.25', '0.45', 'a flight is full and B is the event that it is late'), ('0.5', '0.4', '0.32', 'a book is a novel and B is the event that it is a paperback')]:
        A, B, N_ = map(Q_, (pa, pb, nb)); X = A - N_; o = 1 - A - B + X; ok = A * B == X; assert 0 < o < 1 and X <= B
        Q = 'A is the event that %s.\nP(A) = %s     P(B) = %s     P(A ∩ B\') = %s' % (ctx, pa, pb, nb)
        parts = [('Find P(A ∩ B).', [['B1', '%s - %s = %s' % (pa, nb, dc(X))]]),
                 ('Determine whether or not A and B are independent.', [['M1', 'P(A) × P(B) = %s × %s = %s' % (pa, pb, dc(A * B))], ['A1', 'this is %sequal to P(A ∩ B) = %s, so A and B are %sindependent' % ('' if ok else 'not ', dc(X), '' if ok else 'not ')]]),
                 ('Find the probability that neither A nor B happens.', [['M1', '1 - (%s + %s - %s)' % (pa, pb, dc(X))], ['A1', dc(o)]]),
                 ('Find the probability that exactly one of A and B happens.', [['B1', '%s + %s = %s' % (nb, dc(B - X), dc(N_ + B - X))]])]
        out.append(e1(Q, parts, 'A ∩ B\' means A without B, so take it away from P(A) to get the overlap. Independence is a calculation: multiply, then compare with the overlap.'))
    return out

e2 = F.kind(EVT, MEX, 'ps_event_exclusive', 1590, 'June 2024 Paper 31 Q6')
@F.fam
def f_e2():
    out = []
    for a, b, c, x in [('0.35', '0.5', '0.4', '0.2'), ('0.4', '0.3', '0.25', '0.12'), ('0.25', '0.6', '0.3', '0.15'), ('0.45', '0.4', '0.2', '0.18'), ('0.3', '0.55', '0.45', '0.1')]:
        A, B, C_, X = map(Q_, (a, b, c, x)); U = A + B - X; assert U < 1 and A + C_ < 1
        Q = 'The events A, B and C are such that\nP(A) = %s     P(B) = %s     P(C) = %s\nP(A ∩ B) = %s\nThe events A and C are mutually exclusive.' % (a, b, c, x)
        parts = [('Find P(A ∪ B).', [['B1', '%s + %s - %s = %s' % (a, b, x, dc(U))]]), ('Find P(A ∪ C).', [['B1', '%s + %s = %s' % (a, c, dc(A + C_))]]),
                 ('Explain why A and B are not mutually exclusive.', [['B1', 'P(A ∩ B) = %s, which is not 0, so they can both happen' % x]]),
                 ('State, giving a reason, whether A and C are independent.', [['B1', 'no: P(A ∩ C) = 0, but P(A) × P(C) = %s' % dc(A * C_)]]),
                 ('Find P(A\' ∩ C\').', [['M1', '1 - %s' % dc(A + C_)], ['A1', dc(1 - A - C_)]])]
        out.append(e2(Q, parts, 'Mutually exclusive means the overlap is 0, so you just add. It is not the same as independent: if one of two mutually exclusive events happens, you know that the other did not.'))
    return out

e3 = F.kind(EVT, IND, 'ps_event_solve', 1760, 'June 2023 Paper 31 Q1 with an equation to solve')
@F.fam
def f_e3():
    out = []
    for d, a in [('0.2', '0.3'), ('0.1', '0.4'), ('0.3', '0.25'), ('0.25', '0.5'), ('0.4', '0.2')]:
        D, r = Q_(d), Q_(a); B = r + D; X = r * B; U = r + B - X; oth = 2 - D - r; near(oth * oth - (2 - D) * oth + U - D, 0); assert oth > 1
        Q = 'A and B are independent events.\nP(A) = x     P(B) = x + %s     P(A ∪ B) = %s' % (d, dc(U))
        parts = [('Show that x^2 - %sx + %s = 0' % (dc(2 - D), dc(U - D)), [['M1', 'P(A ∩ B) = x(x + %s), because A and B are independent' % d], ['M1', 'x + x + %s - x(x + %s) = %s' % (d, d, dc(U))], ['A1*', 'expands and collects to the printed equation']]),
                 ('Find the value of x, explaining why there is only one possible value.', [['M1', 'x = %s or x = %s' % (dc(r), dc(oth))], ['A1', 'x = %s, because a probability cannot be more than 1' % dc(r)]]),
                 ('Find P(A ∩ B\').', [['M1', '%s × (1 - %s)' % (dc(r), dc(B))], ['A1', dc(r * (1 - B))]]),
                 ('Given that at least one of A and B happens, find the probability that only one of them happens.', [['M1', '(%s - %s) ÷ %s' % (dc(U), dc(X), dc(U))], ['A1', aw((U - X) / U)]])]
        out.append(e3(Q, parts, 'Independence is what lets you write P(A ∩ B) as x(x + %s). When A and B are independent, so are A and B\', which makes part (c) one multiplication.' % d))
    return out

e4 = F.kind(EVT, MEX, 'ps_event_three', 1740, 'Oct 2020 Paper 31 Q1')
@F.fam
def f_e4():
    out = []
    for a, b, c, z in [('0.3', '0.4', '0.25', '0.1'), ('0.2', '0.5', '0.35', '0.15'), ('0.4', '0.35', '0.3', '0.06'), ('0.25', '0.6', '0.2', '0.14'), ('0.5', '0.3', '0.28', '0.12')]:
        A, B, C_, Z = map(Q_, (a, b, c, z)); X = A * B; ind = B * C_ == Z; b0 = B - X - Z; o = 1 - A - b0 - C_; assert b0 > 0 and o > 0
        Q = 'Three events A, B and C are such that\n- A and C are mutually exclusive\n- A and B are independent\n- P(A) = %s, P(B) = %s and P(C) = %s\n- P(B ∩ C) = %s' % (a, b, c, z); w = (A - X + C_ - Z) / (1 - B)
        parts = [('Draw a Venn diagram to represent the events A, B and C, showing the probability of each region.', [['B1', 'A and C do not overlap, and B overlaps both'], ['M1', 'P(A ∩ B) = %s × %s = %s' % (a, b, dc(X))], ['A1', 'A only %s, B only %s, C only %s' % (dc(A - X), dc(b0), dc(C_ - Z))], ['A1', 'outside all three: %s' % dc(o)]]),
                 ('Determine whether or not B and C are independent.', [['M1', '%s × %s = %s' % (b, c, dc(B * C_))], ['A1', 'this is %sequal to %s, so they are %sindependent' % ('' if ind else 'not ', z, '' if ind else 'not ')]]),
                 ('Find P(A ∪ C | B\').', [['M1', '(%s + %s) ÷ (1 - %s)' % (dc(A - X), dc(C_ - Z), b)], ['A1', aw(w)]])]
        out.append(e4(Q, parts, 'Fill in the overlaps first, then take them away from the totals. Finish with the outside region and check that everything adds up to 1.'))
    return out

e5 = F.kind(EVT, MEX, 'ps_event_limits', 1780, 'June 2024 Paper 31 Q6')
@F.fam
def f_e5():
    out = []
    for a, b, ctx in [('0.7', '0.6', ('likes football', 'likes cricket')), ('0.8', '0.45', ('has a bank card', 'has a credit card')), ('0.65', '0.75', ('drinks tea', 'drinks coffee')), ('0.9', '0.35', ('uses email', 'uses video calls')), ('0.55', '0.85', ('can drive', 'can swim'))]:
        A, B = Q_(a), Q_(b); lo, hi = A + B - 1, min(A, B); assert lo > 0; big, sm = ('A', 'B') if A > B else ('B', 'A'); cnd = 'B' if A < B else 'A'; oth = 'A' if cnd == 'B' else 'B'; bigp = max(A, B)
        Q = 'One adult is chosen at random from a town.\nA is the event that the adult %s and B is the event that the adult %s.\nP(A) = %s     P(B) = %s' % (*ctx, a, b)
        parts = [('Explain why A and B cannot be mutually exclusive.', [['B1', 'P(A) + P(B) = %s, which would have to be P(A ∪ B), but it is more than 1' % dc(A + B)]]),
                 ('Find the least possible value and the greatest possible value of P(A ∩ B).', [['M1', 'P(A ∪ B) ≤ 1, so P(A ∩ B) ≥ %s + %s - 1' % (a, b)], ['A1', 'least %s' % dc(lo)], ['B1', 'greatest %s, when %s is completely inside %s' % (dc(hi), sm, big)]]),
                 ('Hence find the greatest possible value of P(%s | %s).' % (sm, big), [['M1', '%s ÷ %s' % (dc(hi), dc(bigp))], ['A1', fr(hi / bigp)]]),
                 ('Given instead that A and B are independent, find P(A\' ∪ B).', [['M1', '1 - P(A ∩ B\') = 1 - %s × %s' % (a, dc(1 - B))], ['A1', dc(1 - A * (1 - B))]])]
        out.append(e5(Q, parts, 'Picture sliding the circle for %s across the circle for %s. The overlap is smallest when the two together fill the whole box and largest when one is inside the other.' % (sm, big)))
    return out

# ================================================================ 2.3.2 Discrete distributions
DD, ASM = 'Discrete distributions', 'Assumptions in models'
d1 = F.kind(DIS, DD, 'ps_disc_linear', 1590, 'June 2025 Paper 31 Q6 (first part)')
@F.fam
def f_d1():
    out = []
    for vals, txt, f, m, s in [((1, 2, 3, 4), 'kx', lambda x: x, 3, 5), ((0, 1, 2, 3), 'k(x + 1)', lambda x: x + 1, 2, 3), ((1, 2, 3, 4, 5), 'k(6 - x)', lambda x: 6 - x, 3, 6), ((1, 2, 3, 4), 'kx^2', lambda x: x * x, 3, 6), ((0, 1, 2, 3, 4), 'k(5 - x)', lambda x: 5 - x, 2, 3), ((2, 4, 6, 8), 'kx', lambda x: x, 6, 10)]:
        tot = sum(map(f, vals)); P = {v: R_(f(v), tot) for v in vals}; up = sum(p for v, p in P.items() if v >= m); prs = [(a, b) for a in vals for b in vals if a + b == s]; ss = sum(P[a] * P[b] for a, b in prs)
        Q = 'The discrete random variable X has probability function\nP(X = x) = %s     x = %s\nwhere k is a constant.' % (txt, ', '.join(map(str, vals)))
        parts = [('Show that k = 1/%d' % tot, [['M1', 'the probabilities add up to 1: %s = 1' % ' + '.join('%sk' % ('' if f(v) == 1 else f(v)) for v in vals)], ['A1*', '%dk = 1, so k = 1/%d' % (tot, tot)]]),
                 ('Find P(X ≥ %d).' % m, [['B1', fr(up)]]),
                 ('Two independent observations of X are made. Find the probability that their sum is %d' % s, [['M1', 'lists the pairs: %s' % ', '.join('%d and %d' % p for p in prs)], ['M1', ' + '.join('%s × %s' % (fr(P[a]), fr(P[b])) for a, b in prs)], ['A1', aw(ss)]])]
        out.append(d1(Q, parts, 'Put each value of x into the formula and make the total 1. In part (c) the order matters, so a pair such as %d and %d is counted both ways round.' % prs[0]))
    return out

d2 = F.kind(DIS, ASM, 'ps_disc_uniform_model', 1580, 'June 2018 Paper 3 Q1')
@F.fam
def f_d2():
    out = []
    for ctx, n0, n1_, ev, k, data, v, ref in [('the cloud cover at midday at a weather station, measured in whole numbers of oktas from 0 to 8,', 0, 8, 'the cloud cover is less than 5 oktas', 5, .31, 'cloud cover in oktas', 'give high values of cloud cover a greater probability, as the data does'), ('the number of penalties in a hockey match, from 0 to 5,', 0, 5, 'there are fewer than 2 penalties', 2, .61, 'number of penalties', 'give small values a greater probability'),
            ('the last digit of the price in pence of an item in a shop, from 0 to 9,', 0, 9, 'the digit is less than 5', 5, .12, 'last digit', 'give 9 a much greater probability than the other digits'), ('the month in which a customer buys a coat, with January as 1 and December as 12,', 1, 12, 'the month is before April', 4, .42, 'number of the month', 'give the winter months a greater probability than the summer months'), ('the number of stars, from 1 to 5, given in an online review', 1, 5, 'fewer than 3 stars are given', 3, .11, 'number of stars', 'give 4 and 5 stars a greater probability')]:
        N = n1_ - n0 + 1; c = k - n0; p = R_(c, N); assert abs(data - p) > .1
        Q = 'A student models %s by a discrete uniform distribution.\nThe random variable X represents the %s.' % (ctx, v)
        parts = [('Write down the probability distribution of X.', [['B1', 'P(X = x) = 1/%d' % N], ['B1', 'for x = %d, %d, ..., %d' % (n0, n0 + 1, n1_)]]),
                 ('Using this model, find the probability that %s.' % ev, [['B1', '%d/%d%s' % (c, N, '' if math.gcd(c, N) == 1 else ' = ' + fr(p))]]),
                 ('In a large random sample, the proportion of times that %s was %s\nComment on the suitability of the student\'s model in the light of this information.' % (ev, g_(data)), [['B1', '%s is much %s than %s, so the model may not be suitable' % (g_(data), 'greater' if data > p else 'less', n3(p))]]),
                 ('Suggest an appropriate refinement to the model.', [['B1', 'use a distribution that is not uniform: for example, ' + ref]])]
        out.append(d2(Q, parts, 'Uniform means every value has the same probability, so count the values, %d to %d, which makes %d of them. When you comment, compare the two numbers.' % (n0, n1_, N)))
    return out

d3 = F.kind(DIS, DD, 'ps_disc_reciprocal', 1810, 'Oct 2020 Paper 31 Q4')
@F.fam
def f_d3():
    out = []
    for vals, s in [((10, 15, 30, 45), 45), ((2, 3, 6, 12), 8), ((5, 10, 20, 25), 30), ((4, 6, 8, 12), 14), ((1, 2, 4, 5), 6)]:
        k = 1 / sum(R_(1, v) for v in vals); P = {v: k / v for v in vals}; un = [(a, b) for a in vals for b in vals if a + b == s and a <= b]; assert un
        ss = sum(P[a] * P[b] * (1 if a == b else 2) for a, b in un); mx = vals[-1]; al = 1 - (1 - P[mx]) ** 3
        Q = 'The discrete random variable D has probability distribution\nP(D = d) = k/d for d = %s, and 0 otherwise,\nwhere k is a constant.' % ', '.join(map(str, vals))
        parts = [('Show that the value of k is %s' % fr(k), [['M1', '%s = 1' % ' + '.join('k/%d' % v if v > 1 else 'k' for v in vals)], ['A1*', '(%s)k = 1, so k = %s' % (fr(1 / k), fr(k))]]),
                 ('The random variables D_1 and D_2 are independent and each have the same distribution as D.\nFind P(D_1 + D_2 = %d).\nGive your answer to 3 significant figures.' % s, [['M1', 'possible pairs: %s' % ', '.join('%d and %d' % p for p in un)], ['M1', ' + '.join(('2 × ' if a != b else '') + '%s × %s' % (fr(P[a]), fr(P[b])) for a, b in un)], ['A1', 'awrt %s' % n3(ss)]]),
                 ('Three independent observations of D are made.\nFind the probability that at least one of them is %d' % mx, [['M1', '1 - (1 - %s)^3' % fr(P[mx])], ['A1', 'awrt %s' % n3(al)]]),
                 ('Find P(D = %d | D > %d).' % (mx, vals[0]), [['M1', '%s ÷ (1 - %s)' % (fr(P[mx]), fr(P[vals[0]]))], ['A1', fr(P[mx] / (1 - P[vals[0]]))]])]
        out.append(d3(Q, parts, 'Add the fractions over a common denominator to find k. A pair of different values can come in either order, so it counts twice, but a double counts once.'))
    return out

d4_ = F.kind(DIS, DD, 'ps_disc_two_unknowns', 1750, 'Spec 4.1 (discrete distribution with two unknowns; layout of June 2023 Paper 31 Q5)')
@F.fam
def f_d4():
    out = []
    for vals, kn, r in [((0, 1, 2, 3), '0.36', '2'), ((1, 2, 3, 4), '0.28', '4'), ((-1, 0, 1, 2), '0.4', '3'), ((2, 4, 6, 8), '0.12', '2'), ((1, 3, 5, 7), '0.46', '4')]:
        K, r_ = Q_(kn), Q_(r); p = (1 - K) / (2 + r_); q_ = r_ * p; P = dict(zip(vals, (p, K, q_, p))); eq = sum(v * v for v in P.values()); gt = sum(P[a] * P[b] for a in vals for b in vals if a > b); near(eq + 2 * gt, 1)
        Q = 'The table shows the probability distribution of the discrete random variable X.\nx | %s\nP(X = x) | p | %s | q | p\nIt is given that P(X = %d) = %s × P(X = %d).' % (' | '.join(map(str, vals)), kn, vals[2], r, vals[0])
        parts = [('Find the value of p and the value of q.', [['M1', '2p + q = %s' % dc(1 - K)], ['M1', 'q = %sp, so %sp = %s' % (r, dc(2 + r_), dc(1 - K))], ['A1', 'p = %s and q = %s' % (dc(p), dc(q_))]]),
                 ('Two independent observations X_1 and X_2 are made. Find P(X_1 = X_2).', [['M1', ' + '.join('%s^2' % dc(v) for v in P.values())], ['A1', dc(eq)]]),
                 ('Hence, or otherwise, find P(X_1 > X_2).', [['M1', '(1 - %s) ÷ 2' % dc(eq)], ['A1', dc(gt)]])]
        out.append(d4_(Q, parts, 'Part (c) is quick by symmetry: if they are not equal, X_1 is just as likely to be the bigger one as X_2 is.'))
    return out

d5 = F.kind(DIS, ASM, 'ps_disc_alarm_model', 1730, 'June 2019 Paper 31 Q4 (model against data)')
@F.fam
def f_d5():
    out = []
    for ctx, fa, fb, n, both, wh, why in [('A building has two fire alarms, P and Q, which are tested every week.', '0.04', '0.05', 500, 9, 'tests', 'a power cut would stop both alarms'), ('A ship has two pumps, P and Q, which are used on every trip.', '0.08', '0.1', 400, 14, 'trips', 'the same sea water damages both pumps'), ('A shop has two card machines, P and Q, which are used every day.', '0.06', '0.05', 300, 12, 'days', 'both machines use the same internet connection'), ('A plane has two speed sensors, P and Q, which are used on every flight.', '0.03', '0.02', 1000, 8, 'flights', 'ice would affect both sensors at once'), ('A farm has two tractors, P and Q, which are used every week.', '0.12', '0.15', 250, 15, 'weeks', 'both tractors are the same age, or very cold weather affects both')]:
        A, B = Q_(fa), Q_(fb); m = A * B; rel = R_(both, n); assert rel < min(A, B) and rel > 1.8 * m; cond = rel / A
        Q = '%s\nThe probability that P fails is %s and the probability that Q fails is %s\nA manager models the two failures as independent.' % (ctx, fa, fb)
        parts = [('Using this model, find the probability that\n(i) both fail,\n(ii) exactly one of them fails.', [['B1', '(i) %s × %s = %s' % (fa, fb, dc(m))], ['M1', '(ii) %s + %s - 2 × %s' % (fa, fb, dc(m))], ['A1', dc(A + B - 2 * m)]]),
                 ('Records show that both failed on %d out of %d %s.\nComment on the manager\'s model in the light of this information.' % (both, n, wh), [['M1', '%d/%d = %s (or the expected number is %d × %s = %s)' % (both, n, dc(rel), n, dc(m), dc(n * m))], ['A1', 'this is much more than the model predicts, so the failures do not seem to be independent']]),
                 ('Suggest a reason, in context, for your answer to part (b).', [['B1', 'for example, ' + why]]),
                 ('In a refined model, P and Q still fail with the same probabilities, but the probability that both fail is %s\nUsing this model, find the probability that Q fails given that P fails.' % dc(rel), [['M1', '%s ÷ %s' % (dc(rel), fa)], ['A1', dc(cond) if len(dc(cond)) < 6 else 'awrt ' + n3(cond)]])]
        out.append(d5(Q, parts, 'An independent model just multiplies. When the data shows both failing far more often than that, one thing is probably causing both.'))
    return out

d6 = F.kind(DIS, DD, 'ps_disc_logs', 1940, 'Oct 2021 Paper 31 Q6')
@F.fam
def f_d6():
    out = []
    for N in (24, 30, 42, 40, 70):
        tr = [(a, b, N // a // b) for a in range(2, N) for b in range(a + 1, N) if N % (a * b) == 0 and N // a // b > b]; assert len(tr) == 1, (N, tr)
        a, b, c = tr[0]; lg = lambda v: math.log(v) / math.log(N); eq = lg(a) ** 2 + lg(b) ** 2 + lg(c) ** 2; al = 1 - (1 - lg(c)) ** 2; L_ = 'log_%d' % N
        Q = 'The discrete random variable X has the probability distribution\nP(X = x) = %s (x) for x = a, b, c, and 0 otherwise,\nwhere a, b and c are distinct integers with a < b < c, and all of these probabilities are greater than 0' % L_
        parts = [('Find\n(i) the value of a\n(ii) the value of b\n(iii) the value of c\nShow your working clearly.', [['M1', 'the probabilities add up to 1: %s (a) + %s (b) + %s (c) = 1' % (L_, L_, L_)], ['M1', '%s (abc) = 1' % L_], ['A1', 'abc = %d' % N], ['M1', 'all three are integers greater than 1, because %s (1) = 0' % L_], ['A1', 'a = %d, b = %d, c = %d' % (a, b, c)]]),
                 ('The independent random variables X_1 and X_2 each have the same distribution as X.\nFind P(X_1 = X_2).', [['M1', 'squares and adds the three probabilities: %s^2 + %s^2 + %s^2' % (d4(lg(a)), d4(lg(b)), d4(lg(c)))], ['A1', 'awrt %s' % n3(eq)]]),
                 ('Find the probability that at least one of X_1 and X_2 is equal to %d' % c, [['M1', '1 - (1 - %s)^2' % d4(lg(c))], ['A1', 'awrt %s' % n3(al)]])]
        out.append(d6(Q, parts, 'Adding logs multiplies what is inside, so the three integers multiply to %d. None of them can be 1, because that would have probability 0.' % N))
    return out

d7 = F.kind(DIS, DD, 'ps_disc_series_n', 1950, 'June 2025 Paper 31 Q6')
@F.fam
def f_d7():
    out = []
    for st, ks, last, top, N, c in [((1, 2), 'n^2', '2n - 1', '4n - 4', 8, 20), ((3, 3), '3n(n + 1)/2', '3n', '6n - 3', 7, 30), ((4, 4), '2n(n + 1)', '4n', '8n - 4', 9, 90), ((1, 1), 'n(n + 1)/2', 'n', '2n - 1', 12, 14), ((5, 5), '5n(n + 1)/2', '5n', '10n - 5', 9, 150)]:
        val = lambda i: st[0] + st[1] * (i - 1); K = sum(val(i) for i in range(1, N + 1)); l2 = R_(val(N) + val(N - 1), K); near(eval(top.replace('n', '*N')), val(N) + val(N - 1)); near(eval(ks.replace('^', '**').replace('n(n', 'n*(n').replace('2n', '2*n').replace('3n', '3*n').replace('5n', '5*n'), {'n': N}), K)
        good = [val(i) for i in range(1, N + 1) if val(i) ** 2 >= 4 * c]; pr = R_(sum(good), K); assert 1 < len(good) < N and all(val(i) ** 2 != 4 * c for i in range(1, N + 1))
        seq = '%d, %d, %d, ..., %s' % (val(1), val(2), val(3), last)
        Q = 'The discrete random variable R has probability distribution\nP(R = r) = r/k for r = %s, and 0 otherwise,\nwhere k is a constant and n is an integer greater than 2' % seq
        parts = [('Show that k = %s' % ks, [['M1', 'the probabilities add up to 1, so k = %s' % seq.replace(', ', ' + ')], ['M1', 'arithmetic series: k = (n/2)(%d + %s)' % (val(1), last)], ['A1*', 'k = %s' % ks]]),
                 ('Given that the probability that R takes one of its two largest values is %s, find the value of n.' % fr(l2), [['M1', '(%s) ÷ (%s) = %s' % (top, ks, fr(l2))], ['M1', 'forms and solves a quadratic in n'], ['A1', 'n = %d' % N]]),
                 ('For this value of n, find the probability that the equation x^2 + Rx + %d = 0 has real roots.' % c, [['M1', 'needs R^2 - 4 × %d ≥ 0' % c], ['A1', 'R ≥ %s, so R is at least %d' % (half_up(math.sqrt(4 * c), 2), good[0])], ['M1', 'adds the probabilities: %s over %d' % (' + '.join(map(str, good)) if len(good) < 6 else '%d + %d + ... + %d' % (good[0], good[1], good[-1]), K)], ['A1', aw(pr)]])]
        out.append(d7(Q, parts, 'The values form an arithmetic sequence, so their total comes from the series formula in terms of n. In part (c), turn the roots condition into a condition on R and then count which values pass.'))
    return out

d8 = F.kind(DIS, DD, 'ps_disc_first_success', 1910, 'June 2018 Paper 3 Q3 (first success) with 1.4.4 geometric series')
@F.fam
def f_d8():
    out = []
    for A, B_, act, p in [('Ali', 'Bea', 'scores a basket', '1/5'), ('Cal', 'Dina', 'rolls a six on a fair die', '1/6'), ('Eddie', 'Fay', 'hits the target', '1/4'), ('Gus', 'Hope', 'picks the right key', '1/10'), ('Ivy', 'Jon', 'hooks a prize', '1/8')]:
        P_ = Q_(p); w = 1 - P_; fst = P_ / (1 - w * w); near(fst, sum(float(P_ * w ** (2 * i)) for i in range(400))); a3 = w ** 2 * P_; lg = math.log(.1) / math.log(w); nn = math.floor(lg) + 1; assert w ** nn < R_(1, 10) < w ** (nn - 1)
        Q = '%s and %s take turns in a game, and %s goes first. The first person who %s wins, and the game ends.\nOn every turn, the probability that the player %s is %s, independently of all the other turns.\nThe random variable N represents the number of turns in the game.' % (A, B_, A, act, act, p)
        parts = [('Find P(N = 3).', [['B1', '(%s)^2 × %s = %s' % (fr(w), p, fr(a3))]]),
                 ('Show that the probability that %s wins is %s' % (A, fr(fst)), [['M1', '%s wins on turn 1, 3, 5 and so on: %s + (%s)^2 × %s + (%s)^4 × %s + ...' % (A, p, fr(w), p, fr(w), p)], ['M1', 'infinite geometric series with a = %s and r = (%s)^2 = %s' % (p, fr(w), fr(w * w))], ['A1*', '%s ÷ (1 - %s) = %s' % (p, fr(w * w), fr(fst))]]),
                 ('Given that %s wins, find the probability that the game took more than 3 turns.' % A, [['M1', '1 - (%s + %s) ÷ %s' % (p, fr(a3), fr(fst))], ['A1', aw(1 - (P_ + a3) / fst)]]),
                 ('Find the smallest value of n for which P(N > n) < 0.1', [['M1', '(%s)^n < 0.1' % fr(w)], ['M1', 'n > (ln 0.1)/(ln %s) = %s' % (g_(float(w)) if w.q in (4, 5, 8, 10) else '0.8333', half_up(lg, 3))], ['A1', 'n = %d' % nn]])]
        out.append(d8(Q, parts, '%s only gets turns 1, 3, 5 and so on, with two failures between each of them. That is why the common ratio is the failure probability squared.' % A))
    return out

d9 = F.kind(DIS, DD, 'ps_disc_fair_game', 1640, 'June 2022 Paper 31 Q2 (expected profit, with a discrete distribution)')
@F.fam
def f_d9():
    out = []
    for ctx, cost, pz, ps, N in [('A game at a fair costs £2 to play. A player wins a prize of £X.', 2, (0, 1, 5, 20), ('0.6', '0.25', '0.12', '0.03'), 400), ('A game at a school fete costs 50p to play. A player wins £X.', .5, (0, 1, 2, 5), ('0.7', '0.2', '0.08', '0.02'), 300), ('A scratch card costs £3. The owner of the card wins £X.', 3, (0, 2, 10, 50), ('0.64', '0.25', '0.1', '0.01'), 1000), ('It costs £1 to spin a wheel. A player wins £X.', 1, (0, 1, 3, 10), ('0.55', '0.35', '0.08', '0.02'), 500), ('It costs £4 to enter a race draw. The runner wins £X.', 4, (0, 5, 20, 100), ('0.72', '0.2', '0.07', '0.01'), 200)]:
        P = list(map(Q_, ps)); assert sum(P) == 1; e = sum(a * b for a, b in zip(pz, P)); pr = N * (Q_(cost) - e); assert pr > 0; two = 1 - (1 - P[3]) ** 10
        Q = '%s\nThe table shows part of the probability distribution of X.\nx | %s\nP(X = x) | p | %s' % (ctx, ' | '.join(map(str, pz)), ' | '.join(ps[1:]))
        parts = [('Find the value of p.', [['B1', 'p = 1 - (%s) = %s' % (' + '.join(ps[1:]), ps[0])]]),
                 ('Calculate the total prize money that should be expected from %d plays.' % N, [['M1', '%d × (%s)' % (N, ' + '.join('%d × %s' % z for z in zip(pz[1:], ps[1:])))], ['A1', '£%s' % dc(N * e)]]),
                 ('Hence find the expected profit for the people who run it from %d plays.' % N, [['B1ft', '%d × £%s - £%s = £%s' % (N, '%.2f' % cost if cost < 1 else cost, dc(N * e), dc(pr))]]),
                 ('Find the probability that, in 10 plays, the biggest prize is won at least once.', [['M1', '1 - (1 - %s)^10' % ps[3]], ['A1', 'awrt %s' % n3(two)]])]
        out.append(d9(Q, parts, 'Expected number of each prize = number of plays × probability. Multiply each by its value and add.'))
    return out

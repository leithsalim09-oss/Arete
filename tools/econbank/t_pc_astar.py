"""Production, costs and revenue: A* multiple choice written after the re-rank (Leith, 23 Dec 2026).

After rating every question on its own, six sub-topics had nothing at A* standard. Each question here rests on a
pattern the AQA reports show only the strongest candidates get past:
- dividing growth factors instead of adding or subtracting percentages (2022 P3 MCQ 10, 19%; 2024 P1 Q01 real
  terms, under 10% full marks): output per hour, and returns to scale against falling input prices;
- comparing opportunity costs, not outputs (2023 P3 MCQ 22, 31%): specialisation between two workers;
- leaving out a cost or a loss that is not on the surface (2025 P3 MCQ 08, about 30%, over 60% chose the accounting
  profit): working back from averages to totals, and the revenue lost on earlier units when the price is cut;
- the picture that looks right but is not (2025 P3 MCQ 12 and 25): SRAC touching LRAC is not SRAC's lowest point.
Every number is computed here."""
from fractions import Fraction as F
from core import fmt, money, svg_plot, variants_num, variants_text, natural

T = 'Production, costs and revenue'
pc = lambda x: ('a rise of %s%%' if x >= 0 else 'a fall of %s%%') % fmt(abs(x), 1)

def register(B):
    # ---------- output per hour worked ----------
    dq, dw, dh = F(12), F(4), F(-10)
    hours = (1 + dw / 100) * (1 + dh / 100)
    v = ((1 + dq / 100) / hours - 1) * 100
    per_worker = ((1 + dq / 100) / (1 + dw / 100) - 1) * 100
    pool = [per_worker, dq - dw - dh, ((1 + dq / 100) * (1 + dh / 100) / (1 + dw / 100) - 1) * 100, dq, ((1 + dq / 100) / (1 + dh / 100) - 1) * 100]
    V = variants_num(v, pool, pc)
    q = ('Over a year, a factory\'s output rises by %s%%. The number of workers it employs rises by %s%%, and the average number of hours each worker works '
         'falls by %s%%.\n\nWhat is the percentage change in labour productivity, measured as output per hour worked?' % (fmt(dq, 0), fmt(dw, 0), fmt(-dh, 0)))
    expl = ('Total hours = workers × hours each, so they change by %s × %s − 1 = %s%%. Output per hour changes by %s ÷ %s − 1 = %s%%. '
            'The trap answers: output per worker (%s), which ignores the shorter hours, and adding and subtracting the percentages (%s), an approximation '
            'that is not accurate enough when the changes are this large.'
            % (fmt(1 + dw / 100, 2), fmt(1 + dh / 100, 2), fmt((hours - 1) * 100, 1, True), fmt(1 + dq / 100, 2), fmt(hours, 3), fmt(v, 2, True), pc(per_worker), pc(dq - dw - dh)))
    B.mcqv(T, 'Productivity', q, V, source='AQA 2024 P1 Q01 (MCQ shape)', rating=1920, explanation=expl, tpl='pc_astar_hour')

    # ---------- specialisation by opportunity cost (twin of the 2023 P3 MCQ 22 trap) ----------
    xt, xc, yt, yc = 6, 12, 2, 8                     # a day's output making only tables or only chairs
    ocx, ocy = F(xc, xt), F(yc, yt)                  # chairs given up per table
    assert xt > yt and xc > yc and ocx < ocy         # X is better at both, but has the comparative advantage in tables only
    now = (F(5) + 1, F(2) + 4)                       # X: 5/6 of the day on tables (5 t, 2 c); Y: half and half (1 t, 4 c)
    assert (F(5, 6) * xt, F(1, 6) * xc) == (5, 2) and (F(1, 2) * yt, F(1, 2) * yc) == (1, 4)
    spec = (F(xt), F(yc))
    assert spec[0] >= now[0] and spec[1] > now[1] and (F(yt) < now[0])   # the other way round gives fewer tables
    corr = 'Worker X should make only tables and worker Y only chairs, because X gives up fewer chairs for each table'
    wrong = ['Worker X should make only chairs and worker Y only tables, because X makes more chairs than Y',
             'Worker X should make both goods and worker Y should make neither, because X is better at making both',
             'Worker X should make only chairs and worker Y only tables, because Y gives up more chairs for each table',
             'Each worker should keep making both goods, because each can make both']
    q = ('In one day, worker X can make either %d tables or %d chairs, and worker Y can make either %d tables or %d chairs. At present X makes 5 tables and 2 chairs '
         'a day, and Y makes 1 table and 4 chairs.\n\nWhich one of the following would let them make more furniture without making less of either good?' % (xt, xc, yt, yc))
    expl = ('Compare opportunity costs, not outputs. For X a table costs %s chairs; for Y it costs %s. X has the comparative advantage in tables and Y in chairs, '
            'although X is better at making both (absolute advantage). Specialised, they make %d tables and %d chairs instead of %d and %d. '
            'Comparing outputs instead of opportunity costs was the mistake made by most candidates on 2023 P3 MCQ 22 (31%% right).'
            % (fmt(ocx, 0), fmt(ocy, 0), spec[0], spec[1], now[0], now[1]))
    B.mcqv(T, 'Specialisation and the division of labour', q, variants_text(corr, wrong), source='AQA 2023 P3 MCQ 22 (shape)', rating=1900, explanation=expl, tpl='pc_astar_spec')

    # ---------- returns to scale against economies of scale ----------
    k, m, cut = F(2), F(9, 5), F(15)
    cost = k * (1 - cut / 100)
    ch = (cost / m - 1) * 100
    say = lambda x, why: 'It %s by %s%%, %s' % ('falls' if x < 0 else 'rises', fmt(abs(x), 1), why)
    corr = say(ch, 'because the lower input prices outweigh the decreasing returns to scale')
    wrong = [say((k / m - 1) * 100, 'because the firm has decreasing returns to scale'),
             say(-cut, 'because every input is 15% cheaper'),
             say((cost - 1) * 100 - (m - 1) * 100, 'because output rises by more than the cost of the inputs'),
             say(-(k / m - 1) * 100, 'because the firm has increasing returns to scale')]
    assert ch < 0 and k / m > 1
    q = ('A firm doubles every one of its inputs, and its output rises by %s%%. Because it now buys in bulk, the price it pays for each unit of every input '
         'falls by %s%%.\n\nWhat happens to the firm\'s long-run average cost?' % (fmt((m - 1) * 100, 0), fmt(cut, 0)))
    expl = ('Total cost is multiplied by %s (twice the inputs) × %s (cheaper inputs) = %s; output is multiplied by %s. Average cost is multiplied by %s ÷ %s = %s, a fall of %s%%. '
            'Output rises less than in proportion to the inputs, so the firm has decreasing returns to scale, which on its own would raise average cost by %s%%. '
            'But returns to scale are about physical inputs and output; economies of scale are about costs, and the purchasing economy here outweighs it.'
            % (fmt(k, 0), fmt(1 - cut / 100, 2), fmt(cost, 2), fmt(m, 2), fmt(cost, 2), fmt(m, 2), fmt(cost / m, 4), fmt(-ch, 1), fmt((k / m - 1) * 100, 1)))
    B.mcqv(T, 'Returns to scale', q, variants_text(corr, wrong, key=natural), source='AQA 2025 P3 MCQ 07 (shape)', rating=1910, explanation=expl, tpl='pc_astar_rts')

    # ---------- marginal cost from averages ----------
    fc, atc4, avc5 = 120, 55, 22
    tc4, tc5 = 4 * atc4, fc + 5 * avc5
    mc5 = tc5 - tc4
    assert mc5 == 10 and F(tc4 - fc, 4) > avc5 > mc5          # MC below AVC, and AVC falling: consistent
    pool = [avc5, F(tc4 - fc, 4), atc4 - avc5, F(tc5, 5), 5 * avc5]
    V = variants_num(mc5, pool, lambda x: money(x, 0) if F(x).denominator == 1 else money(x, 2))
    q = ('A firm\'s fixed costs are £%d a day. When it makes 4 units a day, its average total cost is £%d. When it makes 5 units a day, its average variable cost is £%d.\n\n'
         'What is the marginal cost of the 5th unit?' % (fc, atc4, avc5))
    expl = ('Work back to totals. TC of 4 units = 4 × £%d = £%d. TC of 5 units = fixed cost + 5 × AVC = £%d + £%d = £%d. MC of the 5th unit = £%d − £%d = £%d. '
            'Wrong options are figures met on the way: the AVC of 5 units (£%d), the AVC of 4 units ((£%d − £%d) ÷ 4 = £%d), the difference between the two averages given (£%d − £%d = £%d), the ATC of 5 units (£%d ÷ 5 = £%s) and the variable cost of 5 units (£%d).'
            % (atc4, tc4, fc, 5 * avc5, tc5, tc5, tc4, mc5, avc5, tc4, fc, (tc4 - fc) // 4, atc4, avc5, atc4 - avc5, tc5, fmt(F(tc5, 5), 0), 5 * avc5))
    B.mcqv(T, 'Costs', q, V, source='AQA 2023 P3 MCQ 13 (shape)', rating=1900, explanation=expl, tpl='pc_astar_avg')

    # ---------- SRAC touching LRAC on its falling part (the envelope) ----------
    lrac = lambda x: 20 + F((x - 60) ** 2, 100)
    srac = lambda x: F(254, 10) + F((x - 42) ** 2, 40)
    q1 = 30
    assert lrac(q1) == srac(q1) == 29 and all(srac(x) >= lrac(x) for x in range(0, 121))
    assert min(range(0, 121), key=srac) == 42 and lrac(42) < srac(42)
    curve = lambda f, a, b: [(x, float(f(x))) for x in range(a, b + 1, 2)]
    diag = svg_plot(xmax=120, ymax=50, xticks=[0, q1], yticks=[0], xtick_fmt=lambda v: 'Q1' if v == q1 else str(v),
                    lines=[(curve(lrac, 14, 106), 'LRAC', (4, -2), False), (curve(srac, 14, 70), 'SRAC1', (4, -2), False)],
                    guides=[(q1, 29)], xlabel='Output', ylabel='Average cost (£)',
                    alt='A U-shaped long-run average cost curve and a short-run average cost curve SRAC1 that touches it at output Q1, on the falling part of LRAC')
    corr = 'With its current factory, the firm could lower its average cost by producing more than Q1'
    wrong = ['At Q1 the firm is producing at the lowest point of SRAC1, because SRAC1 touches LRAC there',
             'At Q1 the firm is producing at its minimum efficient scale',
             'At Q1 the firm has diseconomies of scale',
             'At Q1 short-run average cost is above long-run average cost',
             'A larger factory could not lower the firm\'s average cost at any output']
    q = ('Figure 1 shows a firm\'s long-run average cost curve (LRAC) and the short-run average cost curve (SRAC1) of its current factory. '
         'The firm produces output Q1, where SRAC1 touches LRAC.\n\nWhich one of the following is correct?')
    expl = ('LRAC is made of the lowest points available from every possible factory size, so each SRAC touches it once. Where LRAC is falling (economies of scale), '
            'the touching point is on the falling part of SRAC1 too, to the left of SRAC1\'s lowest point. So with this factory average cost would still fall if output rose '
            'beyond Q1, although a larger factory would do even better at those outputs. The trap is to think the touching point must be SRAC1\'s minimum: that is only true '
            'at the bottom of LRAC.')
    B.mcqv(T, 'Economies of scale', q, variants_text(corr, wrong), source='AQA 2019 P1 Q07 (MCQ shape)', rating=1920, explanation=expl, tpl='pc_astar_env', diagram=diag)

    # ---------- marginal revenue when the price is cut on every unit ----------
    n, p0, p1 = 400, F(25), F(2495, 100)
    mr = (n + 1) * p1 - n * p0
    assert mr == F(495, 100)
    pool = [p1, p0 - p1, p0, n * (p0 - p1), mr + F(5, 100)]
    V = variants_num(mr, pool, lambda x: money(x, 2))
    q = ('A firm sells %d units a week at %s each. To sell %d units a week it must cut its price to %s on every unit.\n\n'
         'What is the marginal revenue from the %dst unit?' % (n, money(p0, 2), n + 1, money(p1, 2), n + 1))
    expl = ('TR at %d units = %d × %s = %s; at %d units = %d × %s = %s. MR = %s. The extra unit brings in %s, but the %s price cut on the %d units that sold before '
            'costs %s. The trap answer is the price (%s): MR is below AR whenever the price must be cut to sell more.'
            % (n, n, money(p0, 2), money(n * p0, 2), n + 1, n + 1, money(p1, 2), money((n + 1) * p1, 2), money(mr, 2), money(p1, 2), money(p0 - p1, 2), n,
               money(n * (p0 - p1), 2), money(p1, 2)))
    B.mcqv(T, 'Revenue', q, V, source='AQA 2023 P3 MCQ 14 (shape)', rating=1900, explanation=expl, tpl='pc_astar_mr')

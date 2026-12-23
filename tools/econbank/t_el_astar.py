"""Elasticity: A* multiple choice written after the re-rank (Leith, 23 Dec 2026).

After rating every question on its own against the reports, four sub-topics had no question at A* standard. Each
question here is built on a trap that the AQA reports show defeats almost everyone, so only the strongest get it:
- index points read as percentage changes, and subtracting growth rates instead of dividing (2022 P3 MCQ 10, 19%,
  over 55% picked the subtraction distractor);
- nominal instead of real terms (2024 P1 Q01, under 10% full marks);
- an absolute difference read as a relative one, percentage points as per cent (2025 P3 MCQ 12, just over 20%);
- who keeps the money when a tax or tariff is added (2025 P3 MCQ 25, just over 5%).
Every number is computed here, and the trap answer is always one of the options, as on the real paper."""
from fractions import Fraction as F
from core import fmt, money, num, svg_plot, variants_num

T = 'Elasticity'
el = lambda dp: (lambda x: fmt(x, dp, True))

def register(B):
    # ---------- PED from index numbers (twin of the 2022 P3 MCQ 10 trap) ----------
    p0, p1, q0, q1 = 125, 140, 96, 90
    v = (F(q1 - q0, q0)) / (F(p1 - p0, p0))
    pts = F(q1 - q0) / (p1 - p0)                         # index points read as % changes
    V = variants_num(v, [pts, 1 / v, -v, F(q1 - q0, q0) * 100 / (p1 - p0), 1 / pts], el(2))
    q = ('Between 2023 and 2024 the index of bus fares in a city (2020 = 100) rose from %d to %d, and the index of the number of bus journeys made '
         '(2020 = 100) fell from %d to %d. Nothing else that affects the demand for bus journeys changed.\n\n'
         'What was the price elasticity of demand for bus journeys over this period?' % (p0, p1, q0, q1))
    expl = ('An index change has to be turned into a percentage change of the index itself: fares rose (%d − %d) ÷ %d × 100 = %s%% and journeys fell '
            '(%d − %d) ÷ %d × 100 = %s%%. PED = %s ÷ %s = %s. The tempting answer, %s, divides the changes in index points (%d ÷ %d), which treats '
            'points as if they were per cent: that only works when the starting index is 100.'
            % (p1, p0, p0, fmt(F(p1 - p0, p0) * 100, 1), q1, q0, q0, fmt(F(q1 - q0, q0) * 100, 2, True), fmt(F(q1 - q0, q0) * 100, 2, True),
               fmt(F(p1 - p0, p0) * 100, 1), fmt(v, 4, True), fmt(pts, 2, True), q1 - q0, p1 - p0))
    B.mcqv(T, 'Price elasticity of demand', q, V, source='AQA 2022 P3 MCQ 10 (shape)', rating=1910, explanation=expl, tpl='el_astar_index')

    # ---------- PED from a change in total revenue (dividing growth factors, as in a real-terms calculation) ----------
    dp, dtr = F(10), F(-4)
    dq = ((1 + dtr / 100) / (1 + dp / 100) - 1) * 100
    v = dq / dp
    approx = (dtr - dp) / dp                              # subtracting the percentages
    V = variants_num(v, [approx, dtr / dp, 1 / v, -v, (dtr + dp) / dp], el(2))
    q = ('A cinema raises the price of its tickets by %s%%. Its total revenue from tickets falls by %s%%. Nothing else that affects the demand for its tickets changes.\n\n'
         'What is the price elasticity of demand for its tickets?' % (fmt(dp, 0), fmt(-dtr, 1)))
    expl = ('Total revenue = price × quantity, so 1 + %%ΔTR = (1 + %%ΔP)(1 + %%ΔQ). Here %s = %s × (1 + %%ΔQ), so quantity changes by %s ÷ %s − 1 = %s%%. '
            'PED = %s ÷ %s = %s: demand is price elastic, which is why revenue fell when the price rose. The trap answers are %s (subtracting the percentages, '
            'a quick approximation that is not accurate enough here) and %s (dividing the revenue change by the price change).'
            % (fmt(1 + dtr / 100, 2), fmt(1 + dp / 100, 2), fmt(1 + dtr / 100, 2), fmt(1 + dp / 100, 2), fmt(dq, 2, True), fmt(dq, 2, True), fmt(dp, 0), fmt(v, 4, True),
               fmt(approx, 2, True), fmt(dtr / dp, 2, True)))
    assert abs(approx - v) > F(1, 20)
    B.mcqv(T, 'PED and total revenue', q, V, source='AQA 2022 P3 MCQ 10 (shape)', rating=1930, explanation=expl, tpl='el_astar_tr')

    # ---------- YED with real income (twin of the 2024 P1 Q01 real-terms trap) ----------
    ny, inf, dq = F(6), F(4), F(3)
    real = ((1 + ny / 100) / (1 + inf / 100) - 1) * 100
    v = dq / real
    kind = lambda x: 'an inferior good' if x < 0 else ('a normal good and a necessity' if x < 1 else 'a normal good and a luxury')
    lab = lambda x: fmt(x, 2, True) + ' and ' + kind(x)
    cands = [v, dq / ny, dq / (ny - inf), 1 / v, ny / dq, dq / inf]
    vals = {lab(c): float(c) for c in cands}
    from core import variants_text
    V = variants_text(lab(v), [lab(c) for c in cands[1:]], key=lambda t: vals[t])
    q = ('Over a year, average nominal household income in a region rises by %s%% and the general price level rises by %s%%. '
         'The quantity of restaurant meals bought in the region rises by %s%%. Nothing else that affects the demand for restaurant meals changes.\n\n'
         'Which one of the following gives the income elasticity of demand for restaurant meals and correctly describes them?' % (fmt(ny, 1), fmt(inf, 1), fmt(dq, 1)))
    expl = ('YED uses the change in real income: (1 + %s) ÷ (1 + %s) − 1 = %s%%. YED = %s ÷ %s = %s, above +1, so restaurant meals are a normal good and a luxury. '
            'Using nominal income gives %s, a necessity: the same mistake that left under 10%% of candidates with full marks on 2024 P1 Q01. '
            'Subtracting inflation from income growth (6 − 4 = 2) gives %s, close but not accurate.'
            % (fmt(ny / 100, 2), fmt(inf / 100, 2), fmt(real, 3, True), fmt(dq, 1), fmt(real, 3), fmt(v, 2, True), lab(dq / ny), fmt(dq / (ny - inf), 2, True)))
    assert v == F(156, 100)
    B.mcqv(T, 'Income elasticity of demand', q, V, source='AQA 2024 P1 Q01 (MCQ shape)', rating=1950, explanation=expl, tpl='el_astar_real')

    # ---------- XED from market shares (twin of the 2025 P3 MCQ 12 absolute vs relative trap) ----------
    total, s0, s1, px0, px1 = 50000, F(40), F(36), F(150), F(138)
    qy0, qy1 = total * s0 / 100, total * s1 / 100
    dpx = (px1 - px0) / px0 * 100
    v = ((qy1 - qy0) / qy0 * 100) / dpx
    ppt = (s1 - s0) / dpx                                   # percentage points read as per cent
    V = variants_num(v, [ppt, -v, 1 / v, -ppt, ((qy1 - qy0) / qy1 * 100) / dpx], el(2))
    q = ('A town has two bakeries, X and Y. Total sales of bread in the town stay at %s loaves a week. When bakery X cuts the price of a loaf from %s to %s, '
         'bakery Y\'s share of the town\'s bread sales falls from %s%% to %s%%.\n\n'
         'What is the cross elasticity of demand for bakery Y\'s bread with respect to the price of bakery X\'s bread?'
         % (num(total), money(px0 / 100, 2), money(px1 / 100, 2), fmt(s0, 0), fmt(s1, 0)))
    expl = ('Y sells %s%% of %s = %s loaves before and %s after: a change of %s%%. X\'s price changes by %s%%. XED = %s ÷ %s = %s: positive, so the bakeries are substitutes. '
            'The trap is the fall in market share: 4 percentage points is a %s%% fall in Y\'s sales, not 4%%. Using the points gives %s.'
            % (fmt(s0, 0), num(total), num(qy0), num(qy1), fmt((qy1 - qy0) / qy0 * 100, 0, True), fmt(dpx, 0, True), fmt((qy1 - qy0) / qy0 * 100, 0, True),
               fmt(dpx, 0, True), fmt(v, 2, True), fmt(-(qy1 - qy0) / qy0 * 100, 0), fmt(ppt, 2, True)))
    B.mcqv(T, 'Cross elasticity of demand', q, V, source='AQA 2025 P3 MCQ 12 (shape)', rating=1900, explanation=expl, tpl='el_astar_share')

    # ---------- producers' revenue after a specific tax (twin of the 2025 P3 MCQ 25 trap) ----------
    # D: P = 20 - Q/100, S: P = 5 + Q/200 (Q in units a day); tax £3 a unit
    Dp = lambda Q: 20 - F(Q, 100)
    Sp = lambda Q: 5 + F(Q, 200)
    q0 = 1000; t = 3
    q1 = 800
    assert Dp(q0) == Sp(q0) == 10 and Dp(q1) == Sp(q1) + t == 12
    p0, pc, pp_ = Dp(q0), Dp(q1), Sp(q1)
    fall = p0 * q0 - pp_ * q1
    pool = [p0 * q0 - pc * q1, t * q1, (p0 - pp_) * q1, t * q0, p0 * (q0 - q1)]
    V = variants_num(fall, pool, lambda x: money(x, 0))
    diag = svg_plot(xmax=2000, ymax=20, xticks=[0, 800, 1000, 2000], yticks=[0, 9, 10, 12], xtick_fmt=lambda v: num(v),
                    lines=[([(0, 20), (2000, 0)], 'D', (6, -4), False), ([(0, 5), (2000, 15)], 'S', (6, 4), False),
                           ([(0, 8), (2000, 18)], 'S + tax', (-58, -10), False)],
                    guides=[(1000, 10), (800, 12), (800, 9)], xlabel='Quantity (units a day)', ylabel='Price (£)',
                    alt='Demand D, supply S and supply after a £3 specific tax; equilibrium moves from 1 000 units at £10 to 800 units at £12, with producers receiving £9')
    q = ('Figure 1 shows the market for a good before and after the government introduces a specific tax of %s per unit.\n\n'
         'By how much does the total revenue that producers keep from selling the good fall?' % money(t, 2))
    expl = ('Before the tax producers sell %s units at %s: %s. After it consumers pay %s, but %s of each unit goes to the government, so producers keep %s on %s units: %s. '
            'The fall is %s. The trap answer, %s, uses the price consumers pay as if producers kept the tax: the same mistake as on 2025 P3 MCQ 25, '
            'where only just over 5%% saw that tariff revenue goes to the government. Tax revenue is %s.'
            % (num(q0), money(p0, 0), money(p0 * q0, 0), money(pc, 0), money(t, 0), money(pp_, 0), num(q1), money(pp_ * q1, 0), money(fall, 0),
               money(p0 * q0 - pc * q1, 0), money(t * q1, 0)))
    B.mcqv(T, 'Elasticity in use', q, V, source='AQA 2025 P3 MCQ 25 (shape)', rating=1950, explanation=expl, tpl='el_astar_tax', diagram=diag)

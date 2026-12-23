"""Production, costs and revenue: Paper 3 Section A multiple choice twins (1 mark each). Spec 4.1.4.1 to 4.1.4.8.

Real shapes: marginal products and diminishing returns from a table (AQA 2023 P3 MCQ 13), TR at its maximum so MR = 0
(2023 P3 MCQ 14), returns to scale from input and output multiples (2025 P3 MCQ 7), profit after an opportunity cost
(2025 P3 MCQ 8), AR after a price change (Nov 2021 P3 MCQ 16), process innovation (Nov 2021 P3 MCQ 23). Spec points no
paper has tested borrow those shapes: cost calculations from a table (AFC, AVC, ATC, MC), labour productivity,
specialisation, the division of labour and money (docs/econ-spec.md section 4). Every number is computed here; each
question carries a pool of wrong-method options so Bank.finalise can spread the keys over A to D."""
from fractions import Fraction as F
from core import fmt, money, num, svg_plot, variants_num, variants_text

T = 'Production, costs and revenue'
ORD = lambda n: '%d%s' % (n, 'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th'))

def tbl(*rows):
    """a value table laid out across the page, AQA style: each row is (label, values). The app draws it as a real
    table only when the label is at most 14 characters and there are at least three columns (diagrams.js TROW)."""
    w = [max(len(str(c)) for c in col) for col in zip(*[[l] + list(v) for l, v in rows])]
    out = [' | '.join(str(c).rjust(w[i]) if i else str(c).ljust(w[i]) for i, c in enumerate([l] + list(v))) for l, v in rows]
    assert all(len(l) <= 14 for l, _ in rows) and all(len(v) >= 2 for _, v in rows)
    return '\n'.join(out)

def register(B):
    # ---------- diminishing marginal returns from a table (twin AQA 2023 P3 MCQ 13) ----------
    tps = [('a car wash', 'cars washed per day', [12, 28, 48, 63, 72, 76, 74]),
           ('a bakery', 'loaves baked per hour', [30, 70, 120, 158, 185, 195, 195]),
           ('a fruit farm', 'kilograms of fruit picked per day', [80, 190, 310, 380, 430, 450, 440]),
           ('a call centre', 'calls answered per hour', [20, 45, 75, 98, 115, 120, 118])]
    for i, (firm, unit, tp) in enumerate(tps):
        mp = [tp[0]] + [b - a for a, b in zip(tp, tp[1:])]
        dim = next(k for k in range(1, len(mp)) if mp[k] < mp[k - 1]) + 1           # worker whose MP is first lower
        assert all(mp[k] > mp[k - 1] for k in range(1, dim - 1)) and all(mp[k] <= mp[k - 1] for k in range(dim - 1, len(mp)))
        tpmax = tp.index(max(tp)) + 1
        neg = next((k + 1 for k in range(len(mp)) if mp[k] <= 0), None)
        ap = [F(t, k + 1) for k, t in enumerate(tp)]
        apmax = ap.index(max(ap)) + 1
        assert ap.count(max(ap)) == 1
        pool = [dim - 1, tpmax, apmax, neg, dim + 1, 1]
        V = variants_num(dim, [x for x in pool if x], lambda n: 'The ' + ORD(int(n)) + ' worker')
        q = ('The table shows how the total output of %s (%s) changes as more workers are employed, with all other inputs fixed.\n\n%s\n\n'
             'Diminishing marginal returns to labour first occur when which worker is employed?'
             % (firm, unit, tbl(('Workers', [k + 1 for k in range(len(tp))]), ('Total output', [num(t) for t in tp]))))
        expl = ('Marginal product (extra output from each extra worker) = %s. It rises up to the %s worker and is first lower for the %s worker (%d after %d), '
                'so diminishing marginal returns start there. Wrong options come from where total output is largest (%s worker), where average product is largest (%s), '
                'where marginal product turns negative, or the worker before.'
                % (', '.join(str(m) for m in mp), ORD(dim - 1), ORD(dim), mp[dim - 1], mp[dim - 2], ORD(tpmax), ORD(apmax)))
        B.mcqv(T, 'Diminishing marginal returns', q, V, source='AQA 2023 P3 MCQ 13', rating=1590 + 20 * i, explanation=expl, tpl='pc_dmr')

    # ---------- cost calculations from a table (spec 4.1.4.4, never asked: shape of 2023 P3 MCQ 13) ----------
    costs = [('a firm making garden chairs', 'chairs per day', 60, [100, 130, 150, 184, 236, 300]),
             ('a small brewery', 'hundred litres per week', 400, [520, 600, 660, 770, 900, 1100]),
             ('a print shop', 'thousand leaflets per day', 90, [130, 160, 180, 214, 260, 330]),
             ('a bike repair workshop', 'repairs per day', 120, [150, 172, 190, 216, 260, 330])]
    asks = ['mc', 'atc', 'avc', 'minatc', 'mc', 'afc', 'atc', 'minatc']
    for i, (firm, unit, fc, tcs) in enumerate(costs):
        tc = [fc] + tcs
        for j in range(2):
            ask = asks[2 * i + j]
            n = 4 if j == 0 else 5
            mc = lambda k: tc[k] - tc[k - 1]
            atc = lambda k: F(tc[k], k)
            avc = lambda k: F(tc[k] - fc, k)
            afc = lambda k: F(fc, k)
            show = lambda v: money(v, 2 if F(v).denominator != 1 else 0)
            if ask == 'minatc':
                best = min(range(1, 7), key=atc)
                assert sum(1 for k in range(1, 7) if atc(k) == atc(best)) == 1
                mcmin = min(range(1, 7), key=mc); avcmin = min(range(1, 7), key=avc)
                pool = [k for k in [mcmin, avcmin, best + 1, best - 1, 6, 1] if k != best]
                V = variants_num(best, pool, lambda k: '%d %s' % (k, unit))
                qtxt = 'At which level of output is average total cost lowest?'
                expl = ('ATC = TC ÷ output: %s. It is lowest at %d %s (%s). Wrong options: where marginal cost is lowest (%d), where average variable cost is lowest (%d), or a neighbouring output.'
                        % (', '.join(show(atc(k)) for k in range(1, 7)), best, unit, show(atc(best)), mcmin, avcmin))
            else:
                val = {'mc': mc, 'atc': atc, 'avc': avc, 'afc': afc}[ask](n)
                assert len({mc(n), atc(n), avc(n), afc(n)}) == 4, (firm, n)   # no wrong method lands on the answer
                pool = [mc(n), atc(n), avc(n), afc(n), tc[n], tc[n] - fc, mc(n + 1) if n < 6 else None, mc(n - 1), F(tc[n - 1], n)]
                V = variants_num(val, [p for p in pool if p is not None and p != val], show)
                name = {'mc': 'the marginal cost of the %s unit' % ORD(n), 'atc': 'the average total cost when %d %s are produced' % (n, unit),
                        'avc': 'the average variable cost when %d %s are produced' % (n, unit), 'afc': 'the average fixed cost when %d %s are produced' % (n, unit)}[ask]
                qtxt = 'What is %s?' % name
                expl = ('Fixed cost = total cost at zero output = %s. At %d: TC = %s, MC = TC(%d) − TC(%d) = %s, ATC = TC ÷ %d = %s, AVC = (TC − FC) ÷ %d = %s, AFC = FC ÷ %d = %s. '
                        'Wrong options are the other cost measures at the same output, or the marginal cost of a neighbouring unit.'
                        % (show(fc), n, show(tc[n]), n, n - 1, show(mc(n)), n, show(atc(n)), n, show(avc(n)), n, show(afc(n))))
            q = ('The table shows the total cost of %s at different levels of output (%s).\n\n%s\n\n%s'
                 % (firm, unit, tbl(('Output', list(range(len(tc)))), ('Total cost (£)', [num(c) for c in tc])), qtxt))
            B.mcqv(T, 'Costs from a table', q, V, source='AQA 2023 P3 MCQ 13 (shape, spec 4.1.4.4)', rating=1600 + 15 * (2 * i + j), explanation=expl, tpl='pc_cost')

    # ---------- labour productivity (spec 4.1.4.1 in a micro setting, never asked) ----------
    prods = [('A furniture factory', 12000, 13800, 40, 42, 'chairs a month'),
             ('A software firm', 180, 216, 24, 27, 'apps updated a year'),
             ('A dairy farm', 960, 1050, 8, 7, 'thousand litres of milk a month')]
    for i, (firm, o0, o1, w0, w1, unit) in enumerate(prods):
        p0, p1 = F(o0, w0), F(o1, w1)
        ch = (p1 - p0) * 100 / p0
        dq, dw = F(o1 - o0, o0) * 100, F(w1 - w0, w0) * 100
        pool = [dq, dw, dq - dw, -ch, (F(w1, o1) - F(w0, o0)) / F(w0, o0) * 100, dq + dw]
        pool = [x for x in pool if abs(x - ch) > F(1, 2)]
        show = lambda x: ('a rise of %s%%' if x >= 0 else 'a fall of %s%%') % fmt(abs(x), 1)
        V = variants_num(ch, pool, show)
        q = ('%s increases its output from %s to %s %s. Over the same period the number of workers changes from %d to %d.\n\n'
             'What is the percentage change in labour productivity (output per worker)?' % (firm, num(o0), num(o1), unit, w0, w1))
        expl = ('Output per worker goes from %s ÷ %d = %s to %s ÷ %d = %s, a change of %s%%. Wrong options: the change in output only, the change in workers only, '
                'subtracting the two percentage changes (an approximation, not the answer to one decimal place), or workers per unit of output.'
                % (num(o0), w0, fmt(p0, 2), num(o1), w1, fmt(p1, 2), fmt(ch, 1, True)))
        B.mcqv(T, 'Productivity', q, V, source='AQA 2025 P3 MCQ 07 (shape, spec 4.1.4.1)', rating=1640 + 25 * i, explanation=expl, tpl='pc_prod')

    # ---------- returns to scale (twin AQA 2025 P3 MCQ 07) ----------
    rts = [('A chemical plant', F(3, 2), F(9, 5)), ('A dairy', 2, 2), ('A consultancy firm', F(5, 4), F(11, 10)), ('A semiconductor maker', F(7, 5), F(8, 5))]
    for i, (firm, k, m) in enumerate(rts):
        corr = 'increasing returns to scale' if m > k else 'constant returns to scale' if m == k else 'decreasing returns to scale'
        wrong = [x for x in ['increasing returns to scale', 'constant returns to scale', 'decreasing returns to scale',
                             'diminishing marginal returns to labour', 'increasing marginal returns to labour'] if x != corr]
        q = ('%s increases every one of its inputs, including its capital, by %s%%. As a result its output rises by %s%%.\n\nThis is an example of'
             % (firm, fmt((k - 1) * 100, 0), fmt((m - 1) * 100, 0)))
        expl = ('All inputs rose by %s%% and output by %s%%. %s the firm has %s. Diminishing or increasing marginal returns '
                'are short-run ideas, when only one input changes and at least one is fixed.'
                % (fmt((k - 1) * 100, 0), fmt((m - 1) * 100, 0), 'When output rises by a larger proportion than inputs' if m > k else 'When output rises by a smaller proportion than inputs' if m < k else 'When output rises in the same proportion as inputs', corr))
        B.mcqv(T, 'Returns to scale', q, variants_text(corr, wrong), source='AQA 2025 P3 MCQ 07', rating=1610 + 20 * i, explanation=expl, tpl='pc_rts')

    # ---------- revenue from a demand schedule (twin 2023 P3 MCQ 14; spec 4.1.4.6 calculations) ----------
    sched = [('a private tutor', 'hours of tuition a week', 'hours', 40, 4), ('a wedding photographer', 'weddings a month', 'weddings', 24, 2),
             ('a boat-tour operator', 'tours a day', 'tours', 30, 3)]
    for i, (firm, unit, short, a, b) in enumerate(sched):
        Q = list(range(1, 9))
        P = [a - b * q for q in Q]
        TR = [p * q for p, q in zip(P, Q)]
        MR = [TR[0]] + [y - x for x, y in zip(TR, TR[1:])]
        t = tbl(('Price (£)', [num(p) for p in P]), ('Quantity', Q))
        assert P[-1] > 0
        # (a) MR of the nth unit
        n = 4
        pool = [P[n - 1], TR[n - 1], MR[n - 2], MR[n], TR[n - 1] - TR[n - 3] if n > 2 else 1, P[n - 2] - P[n - 1]]
        V = variants_num(MR[n - 1], [x for x in pool if x != MR[n - 1]], lambda v: money(v, 0))
        q = 'The table shows the demand schedule for %s (quantity in %s).\n\n%s\n\nWhat is the marginal revenue from increasing sales from %d to %d %s?' % (firm, unit, t, n - 1, n, short)
        expl = ('Total revenue = price × quantity: %s. Marginal revenue = TR(%d) − TR(%d) = %s − %s = %s. Wrong options: the price (average revenue), total revenue, '
                'or the marginal revenue of a neighbouring unit. MR is below price because the price must be cut on every unit to sell one more.'
                % (', '.join(money(x, 0) for x in TR), n, n - 1, money(TR[n - 1], 0), money(TR[n - 2], 0), money(MR[n - 1], 0)))
        B.mcqv(T, 'Revenue', q, V, source='AQA 2023 P3 MCQ 14 (shape)', rating=1620 + 20 * i, explanation=expl, tpl='pc_mr')
        # (b) output where TR is largest (MR = 0)
        best = TR.index(max(TR)) + 1
        assert TR.count(max(TR)) == 1
        pool = [8, best - 1, best + 1, best + 2]
        V = variants_num(best, [x for x in dict.fromkeys(pool) if x != best], lambda k: '%d %s' % (k, short))
        q = 'The table shows the demand schedule for %s (quantity in %s).\n\n%s\n\nAt which quantity is total revenue maximised?' % (firm, unit, t)
        expl = ('TR = %s, largest at %d (%s). There marginal revenue is zero, the point where the next unit adds nothing: MR = %s. Price elasticity of demand is −1 '
                'at the midpoint of a straight-line demand curve, which is where TR is at its maximum.' % (', '.join(money(x, 0) for x in TR), best, money(max(TR), 0), ', '.join(money(x, 0) for x in MR)))
        B.mcqv(T, 'Revenue', q, V, source='AQA 2023 P3 MCQ 14', rating=1660 + 20 * i, explanation=expl, tpl='pc_trmax')

    # ---------- AR for a price taker (twin Nov 2021 P3 MCQ 16) ----------
    pt = [('A farm', 'wheat', F(18000), F(21600), 'tonne'), ('A mining company', 'copper', F(800000), F(760000), 'tonne')]
    for i, (seller, good, a_, b_, u) in enumerate(pt):
        ch = (b_ - a_) * 100 / a_
        show = lambda x: ('Average revenue and marginal revenue both %s by %s%%' % ('rise' if x > 0 else 'fall', fmt(abs(x), 0)))
        corr = show(ch)
        wrong = ['Average revenue %s by %s%% and marginal revenue is unchanged' % ('rises' if ch > 0 else 'falls', fmt(abs(ch), 0)),
                 'Average revenue is unchanged and marginal revenue %s by %s%%' % ('rises' if ch > 0 else 'falls', fmt(abs(ch), 0)),
                 show(-ch), show((b_ - a_) * 100 / b_),
                 'Average revenue %s by %s%% and marginal revenue %s by more' % ('rises' if ch > 0 else 'falls', fmt(abs(ch), 0), 'rises' if ch > 0 else 'falls')]
        wrong = [w for w in dict.fromkeys(wrong) if w != corr]
        q = ('%s sells %s in a perfectly competitive market. The market price changes from %s to %s per %s.\n\nWhich one of the following describes the effect on the firm?'
             % (seller, good, money(a_ / 100, 0), money(b_ / 100, 0), u))
        expl = ('A price taker sells every unit at the market price, so its demand curve is horizontal and AR = MR = price. Both change by (%s − %s) ÷ %s × 100 = %s%%.'
                % (money(b_ / 100, 0), money(a_ / 100, 0), money(a_ / 100, 0), fmt(ch, 0, True)))
        B.mcqv(T, 'Revenue', q, variants_text(corr, wrong), source='AQA Nov 2021 P3 MCQ 16', rating=1700 + 20 * i, explanation=expl, tpl='pc_ar')

    # ---------- profit after an opportunity cost (twin AQA 2025 P3 MCQ 08) ----------
    prof = [('runs a café', 240000, 175000, 120000, F(5, 100), 'The owner has put savings of %s into the business; left in a savings account, the money would have earned %s%% a year'),
            ('runs a plumbing business', 96000, 41000, 50000, F(4, 100), 'The owner uses a van and tools worth %s in the business; renting them out instead would earn %s%% of their value a year'),
            ('owns a small hotel', 610000, 430000, 900000, F(6, 100), 'The owner\'s capital tied up in the hotel building is %s; selling the building and investing the money would earn %s%% a year')]
    for i, (who, rev, cost, cap, r_, what) in enumerate(prof):
        oc = cap * r_
        acc = rev - cost
        eco = acc - oc
        pool = [acc, oc, acc + oc, rev - oc, eco - oc, -eco]
        V = variants_num(eco, [x for x in pool if x != eco], lambda v: money(v, 0))
        q = ('A sole trader %s. Last year the business earned revenue of %s and paid costs of %s. %s.\n\nWhat was the economic profit (or loss) of the business last year?'
             % (who, money(rev, 0), money(cost, 0), what % (money(cap, 0), fmt(r_ * 100, 0))))
        expl = ('Accounting profit = %s − %s = %s. Opportunity cost of the capital = %s%% × %s = %s. Economic profit = %s − %s = %s. %s'
                % (money(rev, 0), money(cost, 0), money(acc, 0), fmt(r_ * 100, 0), money(cap, 0), money(oc, 0), money(acc, 0), money(oc, 0), money(eco, 0),
                   'A positive figure is supernormal profit; normal profit is already counted in the opportunity cost.' if eco > 0 else 'A negative figure means the business is not even making normal profit: the owner would do better elsewhere.'))
        B.mcqv(T, 'Profit', q, V, source='AQA 2025 P3 MCQ 08', rating=1720 + 40 * i, explanation=expl, tpl='pc_ecoprof')

    # ---------- profit maximisation from a table (MC = MR) ----------
    pm = [('a toy maker', 'thousand toys', 17, [20, 32, 42, 50, 60, 74, 90, 112]), ('a jam maker', 'thousand jars', 6, [8, 11, 13, 15, 18, 22, 27, 35])]
    for i, (firm, unit, price, tc) in enumerate(pm):
        Q = range(0, len(tc)); top = len(tc) - 1
        prof_ = [price * q - tc[q] for q in Q]
        best = max(Q, key=lambda q: prof_[q]); assert prof_.count(prof_[best]) == 1
        atcmin = min(range(1, top + 1), key=lambda q: F(tc[q], q))
        assert [F(tc[q], q) for q in range(1, top + 1)].count(F(tc[atcmin], atcmin)) == 1 and atcmin != best
        mcs = [tc[q] - tc[q - 1] for q in range(1, top + 1)]
        assert mcs[best - 1] <= price < mcs[best]          # MC = MR rule agrees with the profit table
        pool = [atcmin, top, best - 1, best + 1, 1 + mcs.index(min(mcs))]
        V = variants_num(best, [x for x in dict.fromkeys(pool) if x != best and 0 < x <= top], lambda q: '%d %s' % (q, unit))
        q = ('%s can sell all it makes at a price of %s per unit. The table shows its total costs, with output in %s.\n\n%s\n\nAt which output is the firm\'s profit largest?'
             % (firm[0].upper() + firm[1:], money(price, 0), unit, tbl(('Output', list(Q)), ('TC (£000)', tc))))
        expl = ('Total revenue = %s × output, so profit = TR − TC = %s (£ thousand) for outputs 0 to %d, largest at %d. Marginal cost (%s) is at or below the price of %s up to that unit '
                'and above it for the next, so the last unit worth making is the one where MC first exceeds price. Wrong options: the output with the lowest average total cost (%d), the most it can make, or a neighbouring output.'
                % (money(price, 0), ', '.join(fmt(p, 0) for p in prof_), top, best, ', '.join(str(m) for m in mcs), money(price, 0), atcmin))
        B.mcqv(T, 'Profit', q, V, source='AQA 2025 P3 MCQ 08 (shape)', rating=1760 + 30 * i, explanation=expl, tpl='pc_maxprof')

    # ---------- figures ----------
    # (1) LRAC with economies, constant returns and diseconomies
    for i, (q1, q2, good) in enumerate([(40, 70, 'a cement works'), (25, 60, 'a car plant')]):
        pts = [(5, 70), (q1 * 0.5, 46), (q1, 30), (q2, 30), ((q2 + 100) / 2, 36), (100, 56)]
        # smooth enough: straight pieces, flat between q1 and q2
        diag = svg_plot(xmax=110, ymax=80, xticks=[0, q1, q2, 100], yticks=[0, 30], lines=[(pts, 'LRAC', (4, 0), False)], guides=[(q1, 30), (q2, 30)],
                        xlabel='Output (thousand units per week)', ylabel='Average cost (£)', alt='A long-run average cost curve for %s falling to output %d, flat until %d, then rising' % (good, q1, q2))
        corr = 'The minimum efficient scale of production is %d thousand units a week' % q1
        wrong = ['The minimum efficient scale of production is %d thousand units a week' % q2,
                 'Diseconomies of scale begin at %d thousand units a week' % q1,
                 'Economies of scale continue up to %d thousand units a week' % q2,
                 'Diminishing marginal returns begin at %d thousand units a week' % q1,
                 'The firm is productively efficient only at %d thousand units a week' % q2]
        q = 'Figure 1 shows the long-run average cost curve (LRAC) of %s.\n\nWhich one of the following is correct?' % good
        expl = ('Minimum efficient scale is the lowest output at which long-run average cost is at its minimum: %d thousand. Between %d and %d thousand LRAC is flat (constant returns, '
                'no further economies of scale); above %d thousand diseconomies of scale push it up. Diminishing marginal returns are a short-run idea.' % (q1, q1, q2, q2))
        B.mcqv(T, 'Economies of scale', q, variants_text(corr, wrong), source='AQA 2019 P1 Q07 (MCQ shape)', rating=1650 + 30 * i, explanation=expl, tpl='pc_lrac', diagram=diag)

    # (2) short-run cost curves and the shut-down decision: TC = FC + 30q - 4q^2 + q^3/4
    FC = 160
    avc = lambda q: 30 - 4 * q + F(1, 4) * q * q
    mcf = lambda q: 30 - 8 * q + F(3, 4) * q * q
    atc = lambda q: avc(q) + F(FC, q)
    qs = [F(k, 2) for k in range(4, 29)]
    atcmin_q = min(qs, key=atc); avcmin = avc(8)
    assert avc(8) == mcf(8) == 14
    pts = lambda f: [(float(q), float(f(q))) for q in qs if f(q) <= 60]
    for i, P in enumerate([F(20), F(8), F(40)]):
        assert abs(P - avcmin) >= 4 and abs(P - atc(atcmin_q)) >= 4     # the reading off the figure is never borderline
        if P < avcmin: corr = 'Shut down at once, because price is below average variable cost'
        elif P < atc(atcmin_q): corr = 'Keep producing for now, because price covers average variable cost and part of fixed cost'
        else: corr = 'Keep producing and make supernormal profit, because price is above average total cost'
        allopts = ['Shut down at once, because price is below average variable cost',
                   'Keep producing for now, because price covers average variable cost and part of fixed cost',
                   'Keep producing and make supernormal profit, because price is above average total cost',
                   'Shut down at once, because price is below average total cost',
                   'Keep producing, because price is above marginal cost at every output']
        q = ('Figure 1 shows the short-run cost curves of a firm in a perfectly competitive market. The market price is £%s.\n\n'
             'Which one of the following should the profit-maximising firm do in the short run?' % P)
        diag = svg_plot(xmax=16, ymax=60, xticks=[0, 4, 8, 12, 16], yticks=sorted({0, int(P), 14}),
                        lines=[(pts(mcf), 'MC', (4, 4), False), (pts(atc), 'ATC', (4, 10), False), (pts(avc), 'AVC', (4, 4), False), ([(0, float(P)), (16, float(P))], 'P = AR = MR', (-80, 16 if P < 30 else -6), True)],
                        xlabel='Output (thousand units)', ylabel='Cost and revenue (£)', alt='Short-run MC, ATC and AVC curves with a horizontal price line at £%s' % P)
        expl = ('Minimum AVC is £14 (at 8 thousand units) and minimum ATC is about £%s. At £%s the firm %s. In the short run a firm keeps producing as long as price covers average variable cost, '
                'because fixed costs must be paid either way; it shuts down only if price is below minimum AVC.'
                % (fmt(atc(atcmin_q), 0), P, 'cannot cover even its variable costs' if P < avcmin else 'covers AVC but not ATC, so it makes a loss but a smaller one than if it shut down' if P < atc(atcmin_q) else 'covers ATC and makes supernormal profit'))
        B.mcqv(T, 'Short run and long run', q, variants_text(corr, [o for o in allopts if o != corr]), source='AQA 2019 P1 Q11 (MCQ shape)', rating=[1760, 1840, 1700][i],
               explanation=expl, tpl='pc_shut', diagram=diag)

    # (3) TR curve: MR = 0 where TR is highest
    for i, (a, b) in enumerate([(40, 2), (24, 1)]):
        top = F(a, 2 * b)
        tr = lambda q: a * q - b * q * q
        xs = [F(k, 2) for k in range(0, 2 * int(a / b) + 1)]
        diag = svg_plot(xmax=a / b + 2, ymax=float(tr(top)) * 1.15, xticks=[0, int(top / 2), int(top), int(3 * top / 2), int(2 * top)], yticks=[0, int(tr(top))],
                        lines=[([(float(x), float(tr(x))) for x in xs], 'TR', (4, -4), False)], guides=[(top, tr(top))],
                        xlabel='Output (thousand units)', ylabel='Total revenue (£ thousand)', alt='A total revenue curve rising to a peak and then falling')
        pool = [2 * top, top / 2, 3 * top / 2]
        V = variants_num(top, pool, lambda v: '%s thousand units' % fmt(v, 0))
        q = 'Figure 1 shows a firm\'s total revenue curve.\n\nAt which output is marginal revenue equal to zero?'
        expl = ('Marginal revenue is the slope of the TR curve. TR rises (MR positive) up to %s thousand units, peaks there (MR = 0) and then falls (MR negative). At %s thousand, '
                'TR is zero because price has fallen to zero, not MR.' % (fmt(top, 0), fmt(2 * top, 0)))
        B.mcqv(T, 'Revenue', q, V, source='AQA 2023 P3 MCQ 14', rating=1640 + 30 * i, explanation=expl, tpl='pc_trfig', diagram=diag)

    # ---------- concept items (each with spare wrong options so the keys can be balanced) ----------
    C = [
        ('Specialisation and the division of labour',
         'Which one of the following is the best example of the division of labour?',
         'Workers on a car assembly line each fit one type of component',
         ['A country exports cars and imports food', 'A firm buys its components from the cheapest supplier', 'A self-employed builder does every job on a house alone',
          'Two car makers merge to share their research costs'],
         'The division of labour splits production into separate tasks, each done by a different worker, raising productivity through practice, less time switching tasks and the use of specialist equipment. Exporting cars and importing food is specialisation between countries, not the division of labour within production.',
         'AQA 2023 P3 MCQ 02 (shape, spec 4.1.4.2)', 1560),
        ('Specialisation and the division of labour',
         'Why does specialisation make money necessary in an economy?',
         'Specialists must exchange their output, and money removes the need for a double coincidence of wants',
         ['Money allows workers to be paid more for doing one task', 'Specialisation lowers costs, so goods can be sold at lower prices',
          'Specialists cannot store their own output, so they need money to save', 'Banks will lend only to firms that specialise'],
         'Once people specialise, each must trade most of what they make for the other goods they want. Barter needs each side to want what the other has; money as a medium of exchange removes that need, so specialisation and money go together.',
         'AQA 2023 P3 MCQ 02 (shape, spec 4.1.4.2)', 1640),
        ('Specialisation and the division of labour',
         'Which one of the following is a disadvantage of the division of labour for workers?',
         'Repetitive tasks can lower motivation and leave workers with narrow skills',
         ['Each worker becomes more productive at their task', 'Firms can use more specialist machinery', 'Output per worker rises',
          'Workers spend less time moving between tasks'],
         'The other three options are benefits of the division of labour, mainly to the firm. The main costs for workers are boredom and low motivation from repetition, and narrow skills that make them more vulnerable to structural unemployment.',
         'AQA 2023 P3 MCQ 02 (shape, spec 4.1.4.2)', 1570),
        ('Short run and long run',
         'In economics, the short run is best defined as the period in which',
         'at least one factor of production is fixed',
         ['all factors of production are fixed', 'all factors of production are variable', 'firms can enter and leave the industry freely', 'the firm makes only normal profit'],
         'The short run is defined by fixed inputs (usually capital), not by calendar time. In the long run all inputs are variable, which is also when firms can enter or leave an industry.',
         'AQA 2023 P3 MCQ 13 (shape)', 1550),
        ('Costs',
         'Which one of the following is most likely to be a fixed cost for a firm that makes furniture?',
         'The rent on its factory',
         ['Overtime pay for its workers', 'The cost of the wood it uses', 'The electricity used by its machines', 'The packaging for each item it sells'],
         'A fixed cost does not change with output in the short run: the factory rent is paid whatever is produced. The others rise with every extra item made, so they are variable costs.',
         'AQA 2023 P3 MCQ 13 (shape, spec 4.1.4.4)', 1550),
        ('Costs',
         'Which one of the following explains why a firm\'s short-run marginal cost curve eventually rises?',
         'Diminishing marginal returns to the variable factor',
         ['Diseconomies of scale', 'Falling average fixed cost', 'Increasing returns to scale', 'Rising demand for the product'],
         'In the short run at least one input is fixed. As more of the variable input is added, each extra worker adds less output, so each extra unit costs more to make: MC rises. Diseconomies and returns to scale are long-run ideas.',
         'AQA 2023 P3 MCQ 13 (shape)', 1650),
        ('Costs',
         'The wages of a firm\'s workers rise sharply while the price of the machines it uses stays the same. In the long run, the firm is most likely to',
         'use more machines and fewer workers to produce its output',
         ['employ more workers to raise its output', 'keep the same mix of workers and machines, because the machines are fixed', 'move its output to the bottom of its short-run average cost curve',
          'raise its prices by the full rise in wages'],
         'Factor prices affect the choice of inputs: when labour becomes dearer relative to capital, the cheapest way to make a given output uses more capital and less labour. In the long run all inputs can change, so the firm can make that switch.',
         'AQA 2023 P3 MCQ 13 (shape, spec 4.1.4.4)', 1720),
        ('Economies of scale',
         'Which one of the following is an example of an external economy of scale?',
         'Firms in an area recruit from a pool of workers trained by a local college in skills the industry needs',
         ['A firm buys its raw materials more cheaply because it orders in bulk', 'A firm borrows at a lower interest rate because it is large', 'A firm spreads the cost of its research over a larger output',
          'A firm uses larger and more efficient machines as it grows'],
         'External economies come from the growth of the industry or area, not of the firm itself: every firm in the area benefits. The other three are internal economies (purchasing, financial, research, technical).',
         'AQA Nov 2021 P1 Q13 (MCQ shape)', 1600),
        ('Economies of scale',
         'Which one of the following is most likely to cause diseconomies of scale in a very large firm?',
         'Communication and coordination become harder as layers of management grow',
         ['The firm can negotiate lower prices from suppliers', 'The firm employs more workers in the short run with its capital fixed', 'The firm\'s marginal revenue falls as it sells more',
          'The firm can afford more specialised managers'],
         'Diseconomies of scale are rises in long-run average cost as a firm grows, usually from management problems: slow decisions, poor communication, low motivation. Adding workers with fixed capital is diminishing returns, a short-run idea.',
         'AQA 2024 P1 Q13 (MCQ shape)', 1620),
        ('Economies of scale',
         'In an industry, the minimum efficient scale of production is large compared with the size of the market. The industry is most likely to',
         'be made up of a few large firms, because small firms would have much higher average costs',
         ['be made up of many small firms, because each can reach the lowest average cost', 'have no barriers to entry, because costs are low', 'have firms that all make losses in the long run',
          'make only normal profit, because average costs are constant'],
         'If the lowest-cost scale needs a large share of the market, only a few firms can operate at that scale; a new, smaller entrant would face higher costs. A high MES relative to the market is a barrier to entry and leads to oligopoly or, at the extreme, natural monopoly.',
         'AQA 2019 P1 Q07 (MCQ shape)', 1700),
        ('Technological change',
         'Which one of the following is the best example of innovation rather than invention?',
         'A supermarket chain introduces self-service checkouts in all its stores',
         ['A laboratory discovers a new material that conducts electricity better', 'A scientist patents a new design for a battery', 'An engineer builds the first working model of a new engine',
          'A university publishes research on a new crop variety'],
         'Invention is creating a new idea or product; innovation is putting it to commercial use. Rolling out self-service checkouts changes how a firm operates, so it is innovation. The others are discoveries or prototypes not yet in commercial use.',
         'AQA Nov 2021 P3 MCQ 23 (shape)', 1600),
        ('Technological change',
         'A firm introduces robots that cut the time needed to make each unit of its product. This is best described as',
         'process innovation, which lowers the firm\'s unit costs',
         ['an external economy of scale, which lowers the costs of every firm in the industry', 'invention, which creates a new product for the firm', 'product innovation, which raises demand for the firm\'s product',
          'the division of labour, which raises the number of tasks each worker does'],
         'Process innovation is a new way of making an existing product; its main effect is lower average costs, shifting cost curves down. Product innovation is a new or improved good.',
         'AQA Nov 2021 P3 MCQ 23', 1580),
        ('Technological change',
         'Streaming services caused sales of DVDs to collapse and many DVD makers to close, while creating new firms and jobs. This is an example of',
         'creative destruction',
         ['diminishing marginal returns', 'diseconomies of scale', 'external economies of scale', 'the divorce of ownership from control'],
         'Creative destruction (Schumpeter) is new technology creating new products and firms while destroying old ones. It changes market structures and moves resources to new uses.',
         'AQA 2023 P3 MCQ 09 (shape)', 1560),
        ('Profit',
         'Normal profit is best defined as',
         'the minimum profit needed to keep a firm in its current industry in the long run',
         ['any profit above the firm\'s total costs', 'the profit a firm makes when marginal revenue equals marginal cost', 'the profit made by a monopoly in the long run',
          'the profit a firm makes when average revenue is above average total cost'],
         'Normal profit is the reward needed to keep resources in their current use: it equals the opportunity cost of the owner\'s capital and enterprise, and economists count it as a cost. Profit above it is supernormal.',
         'AQA 2025 P3 MCQ 08 (shape)', 1580),
        ('Profit',
         'Firms in an industry are making large supernormal profits and there are no barriers to entry. Which one of the following is most likely to happen?',
         'New firms enter, supply increases and price falls until only normal profit is made',
         ['Existing firms leave, so supply falls and price rises', 'Firms raise their prices further, because demand must be inelastic', 'The government must set a maximum price to remove the profits',
          'Supernormal profits continue in the long run, because firms have lower costs'],
         'Profit signals where resources are wanted and gives an incentive to move them there. With free entry, new firms are attracted, market supply rises and price falls until supernormal profit is competed away.',
         'AQA 2018 P1 Q13 (MCQ shape)', 1620),
        ('Revenue',
         'A firm sells more of its product only by lowering its price on every unit. Which one of the following is correct?',
         'Marginal revenue is less than average revenue at every output',
         ['Average revenue is less than marginal revenue at every output', 'Average revenue and marginal revenue are equal at every output', 'Marginal revenue is constant, so total revenue rises in a straight line',
          'Total revenue is largest where average revenue is zero'],
         'With a downward-sloping demand (AR) curve, the extra unit brings its price but the price cut on all the earlier units is lost, so MR is below AR. For a straight-line AR curve, MR falls twice as fast.',
         'AQA 2023 P3 MCQ 14 (shape)', 1650),
    ]
    for sub, q, corr, wrong, expl, src, rating in C:
        B.mcqv(T, sub, q, variants_text(corr, wrong), source=src, rating=rating, explanation=expl, tpl='pc_concept')

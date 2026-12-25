"""AQA Economics 2026 forecast: what past papers set, the back-test, and the scorer.

  python3 forecast.py                      back-test on past sittings, and the 2026 table
  python3 forecast.py score P1 a b c ...   score 2026: list the topic keys the real paper DID set

A topic counts as set when it is the main focus of at least one 9, 15 or 25-mark question.
Written 25 December 2026, before anyone on the project had seen the June 2026 papers. Do not edit the
predictions after that date: docs/econ-forecast-2026.md explains the scoring.
"""
import sys

# key: (what counts, sittings that set it, our chance for June 2026)
P1 = {
    'externality': ('Externalities, pollution or environmental damage, or policies to correct them', [2018, 2020, 2023], .58),
    'inequality': ('Income or wealth inequality, or poverty', [2018, 2020, 2022, 2023], .55),
    'competition-policy': ('Competition policy, or how government should deal with market power or mergers', [2018, 2020, 2023], .48),
    'wages': ('Demand for or supply of labour, and how wages are set', [2018, 2021, 2023, 2024, 2025], .47),
    'merit-info': ('Merit or demerit goods, or information failure', [2020, 2022, 2024], .44),
    'monopoly': ('Monopoly: its effects, or its costs and benefits', [2020, 2021], .41),
    'pc-moncomp': ('Perfect or monopolistic competition', [2021, 2023], .40),
    'contestability': ('Contestable markets or barriers to entry', [2018, 2023], .38),
    'monopsony': ('Monopsony in a labour market', [2020, 2023], .37),
    'price-mechanism': ('How the price mechanism allocates resources, or markets versus government', [2019, 2022], .36),
    'behavioural': ('Behavioural economics, rationality or utility', [2019, 2021, 2024], .35),
    'supply-demand': ('A 9-marker on supply and demand shifts in a goods market', [2019, 2024, 2025], .34),
    'elasticity': ('Elasticity as a named focus (PED, PES, XED or YED)', [2019, 2021, 2024, 2025], .33),
    'profit': ('The role of profit, or shut-down decisions', [2018, 2019], .32),
    'technology': ('Technological change', [2018, 2021, 2025], .30),
    'oligopoly': ('Oligopoly, collusion or interdependence', [2021, 2022, 2025], .29),
    'discrimination': ('Wage discrimination or pay gaps', [2021], .25),
    'government-failure': ('Government failure as the subject of the question', [2022], .24),
    'public-ownership': ('Privatisation or public ownership', [2019, 2023, 2024, 2025], .23),
    'price-controls': ('Maximum or minimum prices for a good or service', [2019, 2024, 2025], .22),
    'scale': ('Economies of scale or minimum efficient scale', [2019, 2021, 2024, 2025], .21),
    'objectives': ('Objectives of firms, or ownership and control', [2018, 2019, 2021, 2025], .20),
    'price-discrimination': ('Price discrimination', [2020, 2024], .19),
    'surplus': ('Consumer and producer surplus', [2020, 2024], .18),
    'minimum-wage': ('The minimum wage', [2019, 2025], .18),
    'public-goods': ('Public, quasi-public or common goods, or complete market failure', [2022, 2025], .17),
    'unions': ('Trade unions', [2022, 2023, 2024], .15),
}
P2 = {
    'deficit-debt': ('Budget deficit or surplus, or national debt', [2019, 2020, 2021, 2023, 2024, 2025], .68),
    'interest-rates': ('Interest rates, QE or the monetary policy transmission mechanism', [2019, 2023], .53),
    'protectionism': ('Tariffs or other protectionism', [2020, 2022], .54),
    'inflation-causes': ('What causes inflation or brings it down', [2019, 2022, 2023, 2024, 2025], .58),
    'supply-side': ('Supply-side policies or productivity', [2020, 2021, 2022, 2024, 2025], .57),
    'unemployment': ('Unemployment or employment', [2020, 2021, 2023, 2024, 2025], .55),
    'exchange-rate': ('Exchange rates', [2019, 2020, 2021, 2022, 2024, 2025], .52),
    'current-account': ('Balance of payments, exports or a trade imbalance', [2020, 2021, 2022], .51),
    'living-standards': ('Growth, GDP or productivity and living standards', [2019, 2023, 2024, 2025], .48),
    'banks': ('Commercial banks, bank lending, or financial regulation', [2019, 2021, 2023], .45),
    'cycle': ('Recession, output gaps or the economic cycle', [2021, 2022, 2024], .41),
    'inflation-effects': ('Effects of inflation or deflation, or inflation as a target', [2019, 2022, 2025], .40),
    'conflicts': ('Conflicts between macro objectives', [2020, 2023], .39),
    'tax': ('Taxation: income, corporation, direct or indirect', [2019, 2023, 2024, 2025], .38),
    'consumption-saving': ('Causes or effects of consumption, saving or investment', [2021], .35),
    'development': ('Development of poorer economies', [2020, 2022, 2025], .34),
    'trade': ('Comparative advantage, gains from trade or trading blocs', [2022], .33),
    'growth-causes': ('Causes of economic growth', [2023, 2024], .30),
    'globalisation': ('Globalisation, or the rise of emerging economies', [2023, 2024, 2025], .29),
    'fdi': ('Foreign direct investment', [2022, 2025], .20),
    'multiplier': ('The multiplier or accelerator', [2019, 2024], .19),
    'currency-union': ('Joining or leaving a currency union', [2020], .15),
    'money-supply': ('Money supply or the quantity theory', [2024], .12),
}
SITTINGS = {'P1': [2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025], 'P2': [2019, 2020, 2021, 2022, 2023, 2024, 2025]}
PAPERS = {'P1': P1, 'P2': P2}
TOP = 10


def frequency(paper, before):
    """Simple guess: whatever has come up most often, latest first when tied."""
    seen = {k: [y for y in v[1] if y < before] for k, v in PAPERS[paper].items()}
    return sorted(seen, key=lambda k: (-len(seen[k]), -max(seen[k], default=0), k))


def rested(paper, before):
    """Topics set before but absent from the last two sittings, most often set first; then the rest."""
    last = [y for y in SITTINGS[paper] if y < before][-2:]
    seen = {k: [y for y in v[1] if y < before] for k, v in PAPERS[paper].items()}
    fresh = lambda k: bool(seen[k]) and not set(seen[k]) & set(last)
    return sorted(seen, key=lambda k: (not fresh(k), -len(seen[k]), -max(seen[k], default=0), k))


def base(paper, key):
    n = len(SITTINGS[paper])
    return (len(PAPERS[paper][key][1]) + .5) / (n + 1)


def ours(paper):
    return sorted(PAPERS[paper], key=lambda k: -PAPERS[paper][k][2])


def backtest(paper):
    topics, years = PAPERS[paper], SITTINGS[paper]
    print(f'\n{paper}: {len(topics)} topics, {sum(len(v[1]) for v in topics.values()) / len(years):.1f} set per paper')
    total = [0, 0, 0]
    for y in years[3:]:
        hit = {k for k, v in topics.items() if y in v[1]}
        row = [len(hit & set(f(paper, y)[:TOP])) for f in (frequency, rested)] + [TOP * len(hit) / len(topics)]
        total = [a + b for a, b in zip(total, row)]
        print(f'  {y}: most frequent {row[0]}, rested {row[1]}, random {row[2]:.1f}  (out of {TOP})')
    print('  mean: most frequent {:.1f}, rested {:.1f}, random {:.1f}'.format(*[t / len(years[3:]) for t in total]))
    a = [0, 0, 0, 0]
    for i, y in enumerate(years[3:], 3):
        for v in topics.values():
            if any(z < y for z in v[1]):
                j = 0 if set(v[1]) & set(years[i - 2:i]) else 2
                a[j] += y in v[1]; a[j + 1] += 1
    print(f'  came back: {a[0]}/{a[1]} if set in the last two sittings, {a[2]}/{a[3]} if rested for two')


def score(paper, hits):
    topics = PAPERS[paper]
    bad = [h for h in hits if h not in topics]
    if bad:
        sys.exit('Unknown topic keys: ' + ', '.join(bad))
    hits = set(hits)
    for name, order in (('Our top 10', ours(paper)), ('Most frequent', frequency(paper, 2026)), ('Rested rule', rested(paper, 2026))):
        print(f'{name}: {len(hits & set(order[:TOP]))}/{TOP}')
    print(f'Random: {TOP * len(hits) / len(topics):.1f}/{TOP}')
    brier = lambda p: sum((p(k) - (k in hits)) ** 2 for k in topics) / len(topics)
    print(f'Brier score (lower is better): ours {brier(lambda k: topics[k][2]):.3f}, past rate {brier(lambda k: base(paper, k)):.3f}')


if __name__ == '__main__':
    if sys.argv[1:2] == ['score']:
        score(sys.argv[2], sys.argv[3:])
    else:
        for p in PAPERS:
            backtest(p)
        for p in PAPERS:
            print(f'\n{p} 2026: expected topics set {sum(v[2] for v in PAPERS[p].values()):.1f}')
            for i, k in enumerate(ours(p), 1):
                v = PAPERS[p][k]
                print(f'| {i} | {v[0]} | `{k}` | {v[2]:.0%} | {len(v[1])}/{len(SITTINGS[p])} | {max(v[1])} |')
            print('frequency top 10:', frequency(p, 2026)[:TOP])
            print('rested top 10:', rested(p, 2026)[:TOP])

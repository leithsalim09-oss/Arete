"""Edexcel 9MA0 Papers 1 and 2, June 2026: the topic chances, the back-test and the scorer.

  python3 tools/maths-forecast/forecast.py                       tables and back-test
  python3 tools/maths-forecast/forecast.py score P1 KEY KEY ...  score P1, P2 or EITHER; list every topic key the
                                                                 real paper set. Add --drop KEY,KEY to leave topics out.

Written 25 December 2026. Every chance comes from the fixed rule in chance(), using papers up to June 2025.
Do not change this file or history.py afterwards.
"""
import sys
from history import SET, TOPICS

KEYS, TOP = list(TOPICS), 15
OTHER, PULL = .75, 4   # weight of the other paper, and pull towards 50%


def chance(paper, key, before=2026):
    """Past share of sittings that set the topic. The other paper counts three quarters as much."""
    if paper == 'EITHER':
        years = [y for p, y in SET if p == 'P2' and y < before]
        return (sum(key in SET['P1', y] | SET['P2', y] for y in years) + 1.5) / (len(years) + 2)
    hits = sittings = 0
    for (p, y), topics in SET.items():
        if y < before:
            weight = 1 if p == paper else OTHER
            sittings += weight
            hits += weight * (key in topics)
    return (hits + PULL * .5) / (sittings + PULL)


def order(paper, before=2026, keys=KEYS):
    return sorted(keys, key=lambda k: -chance(paper, k, before))


def brier(p, hits, keys):
    return sum((p(k) - (k in hits)) ** 2 for k in keys) / len(keys)


def share(before, paper):
    """Baseline with no topic knowledge: every topic gets the average share of topics a paper sets."""
    if paper == 'EITHER':
        sizes = [len(SET['P1', y] | SET['P2', y]) for p, y in SET if p == 'P2' and y < before]
    else:
        sizes = [len(s) for (p, y), s in SET.items() if y < before]
    return sum(sizes) / len(sizes) / len(KEYS)


def last_year(paper, before):
    return SET[paper, max(y for p, y in SET if p == paper and y < before)]


def report(paper, hits, before=2026, keys=KEYS):
    ours = len(hits & set(order(paper, before, keys)[:TOP]))
    return ours, TOP * len(hits & set(keys)) / len(keys), brier(lambda k: chance(paper, k, before), hits, keys), \
        brier(lambda k: share(before, paper), hits, keys)


if __name__ == '__main__':
    args = sys.argv[1:]
    drop = args.pop(args.index('--drop') + 1).split(',') if '--drop' in args else []
    args = [a for a in args if a != '--drop']
    if args[:1] == ['score']:
        paper, hits = args[1], set(args[2:])
        bad = (hits | set(drop)) - set(KEYS)
        if bad:
            sys.exit('Unknown topic keys: ' + ', '.join(sorted(bad)))
        keys = [k for k in KEYS if k not in drop]
        hits -= set(drop)
        ours, random, b, flat = report(paper, hits, keys=keys)
        print(f'{paper}: {len(hits)} of {len(keys)} topics set. Our top {TOP}: {ours}. Random: {random:.1f}.')
        print(f'Brier (lower is better): ours {b:.3f}, same chance for every topic {flat:.3f}')
        if paper != 'EITHER':
            old = last_year(paper, 2026) - set(drop)
            print(f'Repeating the 2025 paper: {len(hits & old)} of its {len(old)} topics set again')
    else:
        for paper in ('P1', 'P2'):
            print(f'\nBack-test {paper}')
            rows = [report(paper, SET[paper, y], y) for y in range(2021, 2026)]
            for y, r in zip(range(2021, 2026), rows):
                print(f'  {y}: ours {r[0]}/{TOP}, random {r[1]:.1f}; Brier {r[2]:.3f} against {r[3]:.3f}')
            print('  mean: {:.1f}, {:.1f}; {:.3f} against {:.3f}'.format(*[sum(c) / 5 for c in zip(*rows)]))
        marks = lambda p, k: sum(k in s for (q, y), s in SET.items() if q == p)
        for paper in ('P1', 'P2', 'EITHER'):
            print(f'\n{paper}: expect about {sum(chance(paper, k) for k in KEYS):.0f} topics')
            for i, k in enumerate(order(paper), 1):
                past = f"{marks('P1', k)} of 8 | {marks('P2', k)} of 7"
                print(f'| {i} | {TOPICS[k]} | `{k}` | {chance(paper, k):.0%} | {past} |')

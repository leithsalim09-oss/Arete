"""Build the Economics flashcard decks: python3 tools/econcards/build.py

Writes cards/econ/<slug>.json (the add_cards items for each deck) and prints a lint report and the counts.
Rules from docs/econ-cards.md: no brackets except the marks, no "or" alternatives, no "e.g." asides.
"""
import importlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', '..', 'cards', 'econ')
sys.path.insert(0, HERE)

# Spec order. February mock topics first in each half.
DECKS = ['d_price', 'd_elasticity', 'd_labour', 'd_failure', 'd_intervention',
         'd_measures', 'd_adas', 'd_growth', 'd_objectives', 'd_monetary', 'd_fiscal', 'd_supply', 'd_international']
DECKS += [m for m in ['d_method', 'd_individual', 'd_costs', 'd_pcmono', 'd_structures', 'd_income'] if os.path.exists(os.path.join(HERE, m + '.py'))]


# "or" that is part of a definition, not an alternative to choose between
OK_OR = ['good or factor', 'gender or ethnicity', 'cost or benefit', 'partly non-rival or partly', 'merit or demerit good a value',
         'wrong quantity or charges', 'firm or industry', 'skills or location', 'income or wealth', 'cyclical or structural',
         'units of cloth or', 'shares or bonds', 'quantity or charges']


def lint(c):
    texts = [c['front'], c.get('back', '')] + c.get('points', [])
    bad = []
    for t in texts:
        plain = re.sub(r'\[\d+ marks?\]', '', t)
        plain = re.sub(r'\{\{c\d+::', '', plain).replace('}}', '')
        if re.search(r'[()\[\]]', re.sub(r'\([^()]*[−+÷×=][^()]*\)', '', plain)):
            bad.append('bracket: ' + t)
        if re.search(r'\be\.g\.|\bi\.e\.|\betc\b', plain):
            bad.append('aside: ' + t)
        if re.search(r'\bor\b', plain) and not any(w in plain for w in OK_OR):
            bad.append('or: ' + t)
    return bad


def main():
    os.makedirs(OUT, exist_ok=True)
    total, fronts, problems = 0, set(), []
    for name in DECKS:
        m = importlib.import_module(name)
        items = []
        for c in m.CARDS:
            it = dict(c)
            it['subject'] = 'econ'
            it['topic'] = m.TOPIC
            it['deck'] = 'Economics::' + m.TOPIC
            key = re.sub(r'\s+', ' ', it['front']).strip().lower()
            if key in fronts:
                problems.append('duplicate front: ' + it['front'])
            fronts.add(key)
            problems += [m.TOPIC + ': ' + b for b in lint(it)]
            items.append(it)
        cards = sum(len(re.findall(r'\{\{c(\d+)::', i['front'])) and len(set(re.findall(r'\{\{c(\d+)::', i['front']))) or (2 if i['type'] == 'reversed' else 1) for i in items)
        total += cards
        with open(os.path.join(OUT, m.SLUG + '.json'), 'w') as f:
            json.dump(items, f, ensure_ascii=False, indent=1)
        print(f'{m.TOPIC:45s} {len(items):3d} notes {cards:3d} cards')
    print('total cards', total)
    for p in problems:
        print('!!', p)


if __name__ == '__main__':
    main()

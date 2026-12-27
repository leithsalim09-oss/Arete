"""Which past AQA multiple choice questions have a twin in the bank: python3 tools/econbank/coverage.py (from the repo root).
A twin names the real question in `source` with nothing after the number; "(shape)" marks a looser match and is listed apart."""
import collections, json, re
s = open('packs-econ.js').read()
items = [i for i in json.loads(s[s.index('= [') + 2:s.rindex(']') + 1]) if i['type'] == 'mcq']
PAPERS = [('2017 P3', 30), ('2018 P3', 30), ('2019 P3', 30), ('Nov 2020 P3', 30), ('Nov 2021 P3', 30), ('2022 P3', 30), ('2023 P3', 30), ('2024 P3', 30), ('2025 P3', 30), ('Specimen P3', 30),
          ('AS 2022 P1', 20), ('AS 2023 P1', 20), ('AS 2018 P2', 20), ('AS 2022 P2', 20), ('AS 2023 P2', 20)]
exact, loose = collections.defaultdict(set), collections.defaultdict(set)
for i in items:
    m = re.match(r'(?:AQA )?((?:AS |Nov |June )?(?:\d{4}|Specimen) P\d) (?:MCQ |Q)(\d+)(.*)$', i['source'])
    if m: (loose if m[3].strip() else exact)[m[1].replace('June ', '')].add(int(m[2]))
for p, n in PAPERS:
    none = [k for k in range(1, n + 1) if k not in exact[p] | loose[p]]
    print('%-12s twins %2d of %d   only a looser match %s   none %s' % (p, len(exact[p]), n, sorted(loose[p] - exact[p]), none))

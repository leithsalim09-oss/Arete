"""Newer wording for older multiple choice questions, kept in reword.json (docs/econ-bank.md, "Rewording").
A question keeps its id, and with it Leith's history, although its text changes: each entry holds the question as the topic file
writes it ("was") and the wording that goes into the pack. gen.py pins the old wording first and swaps the new one in last."""
import json, os
PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'reword.json')
FIELDS = ('q', 'options', 'answer', 'explanation')

def load():
    return json.load(open(PATH)) if os.path.exists(PATH) else {}

def was(entries):
    """the reworded questions as the topic files still write them, in the shape of pack items"""
    return [dict(e['was'], id=i, topic=e['topic'], type='mcq') for i, e in entries.items()]

def apply(items, entries):
    left = dict(entries)
    for it in items:
        e = left.pop(it['id'], None)
        if not e: continue
        assert it['q'] == e['was']['q'] and it['options'] == e['was']['options'], ('reword.json is out of date for', it['id'], it['q'][:80])
        assert len(e['options']) == 4 == len(set(e['options'])) and 0 <= e['answer'] < 4, it['id']
        for f in FIELDS: it[f] = e[f]
    assert not left, ('reword.json names questions that are gone', list(left)[:5])
    seen = {}
    for it in items:
        if it['type'] != 'mcq': continue
        k = (it['q'], json.dumps(it['options']))
        assert k not in seen, ('two questions the same after rewording', it['id'], seen[k], it['q'][:80])
        seen[k] = it['id']

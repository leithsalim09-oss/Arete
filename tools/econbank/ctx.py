"""Full Paper 1 Section A contexts (40 marks) for any topic: Extracts A, B and C, then 01 (2), 02 (4), 03 (9) and 25 (04).

Standard: docs/econ-mock-sample.md (the reviewed revision 2) and docs/econ-replication.md section 2 (Leith, 23 Dec 2026).
- Extract A is data only: two figures, drawn as real charts with only some values labelled, under the heading "Extract A".
  The app draws a question's figure after its text, so Extract A sits under Extracts B and C, just above 01 and 02,
  which use it. The text never points at it ("Figure 1 is shown below" is not AQA wording).
- Extracts B and C are news-style text of 15 to 22 numbered lines each (line numbers every 5th line, as on the paper).
  Line references in 03 and 04 are worked out from the text, so they cannot drift.
- 01 is point-marked; 02, 03 and 04 get one row worth full marks ("award ONE exact mark"), then 0-mark descriptor and
  indicative content rows."""
from core import lib, _wrap, F

note = lib.note
WIDTH = 84          # characters per printed line, close to the AQA page

def lines(paras):
    out = []
    for p in paras: out += _wrap(p, WIDTH)
    assert 15 <= len(out) <= 22, ('an AQA extract is 15 to 22 lines', len(out))
    return out

def where(ls, phrase):
    return lib.lines_of(ls, phrase)

def context(B, topic, sub, *, title, extract_a, extracts, p01, p02, p03, p04, source, rating, tpl, real):
    """extracts: [(heading, lines, source line)] for B and C. pNN: (question, rows)."""
    body = ['Context 1: ' + title, '', 'Study Extracts A, B and C and then answer all parts of Context 1 which follow.']
    for head, ls, src in extracts:
        body += ['', head, '', lib.numbered(ls), '', src]
    q = '\n'.join(body)
    assert 'shown below' not in q and len(source) <= 40
    assert 'Extract A' in p01[0] and 'Extract A' in p02[0] and extract_a['svg'].count('>Figure ') >= 2
    parts = [('01', p01[0], p01[1]), ('02', p02[0], lib.L4() + [note(x) for x in p02[1]]),
             ('03', p03[0], lib.L9() + [note(x) for x in p03[1]]), ('04', p04[0], lib.L25() + [note(x) for x in p04[1]])]
    assert [sum(int(r[0]) for r in rows if r[0]) for _, _, rows in parts] == [2, 4, 9, 25]
    B.exam(topic, sub, q, parts=parts, source=source, rating=rating, tpl=tpl, detail='Section A · context (01 to 04)', diagram=extract_a,
           explanation=lib.CTX_EXPL + 'Extract A is the drawn figure under Extracts B and C. ' + real)

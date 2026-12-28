"""Shared helpers for the Economics mock bank (AQA 7136, February 2027 mock).

Standard: docs/econ-replication.md and Codex's review (Brain note "Economics pilot review · 265fedc").
Every level-marked part has ONE full-marks row ("award one exact mark") then 0-mark rows for the level
descriptors and the indicative content. Line references in stems are computed from the extract text, so
they can't drift. Run build.py from the repo root.
"""
import re

def note(s):
    return ["", s]

def numbered(lines):
    out = []
    for i, l in enumerate(lines, 1):
        tag = str(i) if i % 5 == 0 or i == 1 else ''
        out.append(f"{tag:>2}  {l}")
    return "\n".join(out)

def _norm(s):
    return re.sub(r"\s+", " ", s).strip()

def lines_of(extract_lines, phrase):
    """Return 'line n' or 'lines a–b' for where phrase sits in the numbered extract (phrase may wrap lines)."""
    joined, starts, pos = "", [], 0
    for l in extract_lines:
        starts.append(len(joined)); joined += l + " "
    p = _norm(phrase)
    j = _norm(joined)
    # map normalised index back: rebuild with single spaces per line
    acc, idx_starts = "", []
    for l in extract_lines:
        idx_starts.append(len(acc)); acc += _norm(l) + " "
    k = acc.find(p)
    assert k >= 0, f"phrase not found: {phrase[:60]}"
    end = k + len(p) - 1
    a = max(i for i, s in enumerate(idx_starts) if s <= k) + 1
    b = max(i for i, s in enumerate(idx_starts) if s <= end) + 1
    return f"line {a}" if a == b else f"lines {a}–{b}"

def exact(n):
    return [str(n), f"Levels of response: award ONE exact mark from 0 to {n} using the level descriptors below (no adding up of rows)"]

def L4():
    return [["4", "Award ONE exact mark from 0 to 4 using the descriptors below (no adding up of rows)"],
            note("4 marks: evidence that shows the claim (endpoints, changes and comparisons quoted) AND a clear explanation of how the data is evidence of it"),
            note("3 marks: evidence that shows the claim AND an explanation of how"),
            note("2 marks: some relevant evidence AND a limited explanation"),
            note("1 mark: evidence that does not clearly show the claim, OR evidence with no explanation")]

def L9():
    return [exact(9),
            note("Level 3 (7–9 marks): well organised; develops one or more key issues; sound knowledge with few errors; good application to the context; clear chain of reasoning; a relevant, accurate diagram that is used (needed for the top of the level)"),
            note("Level 2 (4–6 marks): reasonable but may be confused in places; some relevant knowledge and application; analysis not fully developed; may include a relevant diagram"),
            note("Level 1 (1–3 marks): brief or superficial; very limited knowledge and application; little or no chain of reasoning; diagram missing, inaccurate or not used")]

def L10():
    """The first question of the Paper 3 investigation: a judgement on data"""
    return [exact(10),
            note("Level 3 (8–10 marks): well organised; develops at least three well-chosen issues; sound knowledge with few errors; effective use of the data in the named extract; recognises some of the limits of the data; ends with a supported judgement on the question"),
            note("Level 2 (4–7 marks): some issues developed, but the answer may be one-sided or confused in places; some relevant use of the data; the judgement is weak or only partly supported"),
            note("Level 1 (1–3 marks): brief or superficial; data copied without explaining what it shows; no real judgement")]

def L15():
    return [exact(15),
            note("Level 3 (11–15 marks): well organised; develops a selection of key issues; sound knowledge with few errors; good application; well-focused analysis with clear chains of reasoning; diagrams, where used, accurate and referred to"),
            note("Level 2 (6–10 marks): relevant answer with some weaknesses; reasonable knowledge; analysis not fully developed or partly confused"),
            note("Level 1 (1–5 marks): one or more relevant issues identified; very limited knowledge and analysis; little or no application")]

def L25(data=True):
    use = "good use of the data in the extracts" if data else "good use of relevant examples"
    return [exact(25),
            note(f"Level 5 (21–25 marks): sound, focused analysis and well-supported evaluation throughout and in a final conclusion that answers the exact question; {use}"),
            note("Level 4 (16–20 marks): sound, focused analysis with some supported evaluation; good use of data or examples"),
            note("Level 3 (11–15 marks): some reasonable analysis, but evaluation generally unsupported; judgements not well supported"),
            note("Level 2 (6–10 marks): fairly weak; limited knowledge and analysis; evaluation weak and unsupported"),
            note("Level 1 (1–5 marks): very weak; little relevant knowledge; no real analysis or evaluation")]

def calc2(answer, method, one_mark):
    return [["2", f"Correct answer to the accuracy asked, with units where needed: {answer}. Working: {method}"],
            note(f"Award 1 mark only for: {one_mark}")]

ILLUS_X = "Source: Areté illustrative extract, modelled on news reports"
CTX_EXPL = ("Leith writes the answer by hand; Claude or Codex marks it. The 2-mark calculation is point-marked; the 4, 9 and 25 "
            "each get one exact mark from the level descriptors (no ticking or adding rows). The 0-mark rows are AQA-style indicative content. ")
ESS_EXPL = ("Answer both parts (15 then 25). Leith writes by hand; Claude or Codex marks with one exact mark per part from the level "
            "descriptors. The 0-mark rows are indicative content. ")

def context(id, side, topic, subtopic, source, title, extract_a, extracts, parts, real_note, rating=1720):
    """extracts: list of (heading, lines, source_line)."""
    body = [f"{title}", "", f"Study Extracts A, B and C and then answer all parts of this context which follow.", "", "Extract A", "", extract_a]
    for head, ls, src in extracts:
        body += ["", head, "", numbered(ls), "", src]
    return {"id": id, "type": "exam", "style": "exam", "subject": "econ", "topic": topic, "subtopic": subtopic,
            "detail": f"Section A context · {side}", "difficulty": rating, "source": source,
            "q": "\n".join(body), "parts": parts, "explanation": CTX_EXPL + real_note}

def essay(id, side, topic, subtopic, source, stimulus, p15, p25, real_note, rating=1720, labels=("09", "10")):
    return {"id": id, "type": "exam", "style": "exam", "subject": "econ", "topic": topic, "subtopic": subtopic,
            "detail": f"Section B essay pair · {side}", "difficulty": rating, "source": source, "q": stimulus,
            "parts": [{"label": labels[0], "q": p15[0], "scheme": L15() + [note(x) for x in p15[1]]},
                      {"label": labels[1], "q": p25[0], "scheme": L25(data=False) + [note(x) for x in p25[1]]}],
            "explanation": ESS_EXPL + real_note}

def total(item):
    return sum(sum(int(c) for c in r[0].split()) for p in item["parts"] for r in p["scheme"] if r[0])

def check(items):
    ids = set()
    for it in items:
        assert it["id"] not in ids, it["id"]; ids.add(it["id"])
        marks = [sum(int(r[0]) for r in p["scheme"] if r[0]) for p in it["parts"]]
        want = [2, 4, 9, 25] if it["detail"].startswith("Section A") else [15, 25]
        assert marks == want, (it["id"], marks)
        assert it["source"] and "AQA" in it["source"], it["id"]
    return True

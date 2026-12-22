# Comp Sci question bank (Eduqas Component 2 first)

Built-in pack `packs-cs.js`, made by `python3 tools/csbank/gen.py` (standard library only, about a minute). Started
22 Dec 2026 when Leith asked for dedicated CS exam questions like the Maths bank. Component 2 comes first because his
mock on 11 Feb 2027 is Component 2; Component 1 follows.

## What "twin" means here (Leith, 22 Dec 2026)

Twins are **not** about having a copy of every question ever set. The aim is that **the whole spec is covered**,
written in the Eduqas style 1:1: the same command words, structure, part marks and mark scheme style as the real
papers. Real papers change slightly from year to year, so each question copies a real *shape* with a new context and
new numbers, and spec points never examined borrow the nearest real shape. `source` names the shape copied.

## Papers kept unseen

The revision plan agreed on 22 Dec has Leith sit these Component 2 papers cold: **2017** (9 Jan), **2018** (16 Jan),
**2022** (23 Jan), **2024** (30 Jan) and **June 2025** (6 Feb). The bank never copies their questions or data. Twins
name the other papers (2019, Oct 2020, Oct 2021, 2023, SAM) where the same shape exists, and every numeric value used on
any real paper is excluded from the generators (`REAL` in `t_datarep.py`).

## How answers are checked

- **SQL**: every scenario's two tables are loaded into SQLite, every model answer is run on them, and the rows it
  returns are written into the explanation ("On the sample data this outputs ..."). CREATE TABLE and INSERT answers
  are run too. A sub query's JOIN alternative must return the same rows. An ambiguous column found this way
  (`VolunteerID` in a join) was fixed in the scenario.
- **Number representation**: every bit pattern, exponent, value and error is computed with exact fractions;
  floating point answers are decoded back and compared.
- **Hashing**: totals, MOD results and squares are computed; MOD questions are searched until the two keys collide,
  as on 2023 Q6.
- **Describe and explain items** are written by hand from the real schemes' wording.

## Mark schemes

One `"1"` row per mark point, like Eduqas. Where the real scheme says "award one mark for each of the following, up
to a maximum of N", a 0 mark note row says so, the first N points are `"1"` and the rest are `"ALT 1"`. The app shows
`ALT 1` rows as 1 mark rows but leaves them out of the total, and caps each part at its own total (`A.earned` in
`quali2.js`), so any N ticks give full marks. Model answers, accepted alternatives and "do not accept" notes are 0
mark rows. Sub-part labels like `b(i)` are stored as `b) (i` so the app prints "(b) (i)".

## Display

Comp Sci text is shown as plain text (`A.questionMath` in `question-math.js` skips maths typesetting for `cs`), so
`SELECT *` keeps its star and `12-bit` its hyphen. Tables (SQL data, character codes) are black-on-white SVG
figures made by `core.svg_tables`.

## What is in it (22 Dec 2026)

| Topic | Questions | Exam style | Skill | What |
| --- | --- | --- | --- | --- |
| Databases and SQL | 318 | 77 | 241 | 16 two-table SQL scenarios: 24 ten-mark SQL blocks (shapes of Oct 2021 Q4, Oct 2020 Q4, 2023 Q7, 2019 Q9, SAM Q3) and 192 one-clause drills; 16 ER + 3NF scenarios (Oct 2021 Q2, 2019 Q10, 2023 Q3, SAM Q10 shapes) and 4 flat tables to normalise (Oct 2020 Q2); database concepts, Big Data and analytics, record locking and double booking, and file organisation (fixed/variable records, master and transaction files, sequential update, sequential vs indexed sequential, random access, multi-level index, reorganisation, backups, generations, logs, archiving) |
| Data representation | 157 | 49 | 108 | 16 thirteen-mark number blocks (2023 Q8, Oct 2021 Q10), the inexact value with absolute and relative errors (2019 Q2), 12/8 conversions (Oct 2020 Q7), SAM Q1 blocks; drills for hex addition, two's complement, arithmetic shifts, overflow, floating point both ways (12/4, 10/6, 12/8, 16/4, 8/4 incl. negative exponents), normalising, sign and magnitude, conversions; theory (hex, FP vs integer, bit split, exactness, overflow and underflow, truncation vs rounding, ASCII and Unicode, data types) |
| Hash tables | 42 | 30 | 12 | MOD of character code totals with a collision (2023 Q6), a MOD 1000 hash that ignores the varying digits (Oct 2020 Q10), mid-square vs last two digits (SAM Q4), collisions, good hash functions, password and file hashes |

Ratings use the Component 2 scale in `docs/cs-c2-replication.md` section 5 (B 1550 to 1690, A 1700 to 1890, A* 1900+).

## Still to do (order agreed in "Make CS Paper 2 flashcards")

Networks, Operating systems, Cyber security (incl. cryptography and the banded essay), Computer architecture (incl.
the 6 mark assembly program, fetch-execute, Amdahl), applications (no app topic yet, see the replication guide
section 6), then Component 1. Pack questions are not counted by the connector's `bank_summary` or `arete_overview`.

## Adding more

Write a `t_<area>.py` module with a `register(B)` function, add it to `MODULES` in `gen.py`, run it, bump `VERSION`
in `sw.js`, and add the module to the table above. Keep ids stable: `gen.py` keeps the id an older pack gave the same
question text.

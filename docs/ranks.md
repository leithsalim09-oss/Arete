# Ranks (B, A, A* and the rest)

Areté rates every question and every topic with a number (Glicko style, a new topic starts at 1200). It reads those
numbers as **ranks**, on the same letters as A level grades. This is what the app means by a B, A or A* question,
a B paper, or a topic at grade A.

| Rank | Rating range | Notes |
|------|--------------|-------|
| U    | below 1100   | only shown on paper results |
| E    | 1100 to 1249 | the lowest topic grade |
| D    | 1250 to 1399 | |
| C    | 1400 to 1549 | |
| B    | 1550 to 1699 | |
| A    | 1700 to 1899 | |
| A*   | 1900 to 2049 | |
| S    | 2050 and up  | the "topic completed" tier above A*. A topic only gets S by passing an S paper |

Where it lives in the code: `A.GRADES` in data.js (floors E to A*), `A.gradeFor` in elo.js, `A.GRADE_FLOOR` and
`A.ratingGrade` in grades.js (adds S), `GRADE_R` in papers.js (the rating a paper of each rank is built around) and
`RATE` in test.js (the Test area's rank picker: B about 1550, A 1700, A* 1900, S above). The connector copies the
same floors in `supabase/functions/arete-mcp/index.ts` (`RANK_FLOORS`). Change them together.

## Questions
A question's rank is the rank its rating `r` falls in. Ratings drift as questions are answered, so a rank can change.
A topic paper or a Test area drill at rank B picks questions rated around 1550 (the core of a paper is about 40 below
to 90 above the rank's rating, see `slotsFor` in papers.js).

## Topics
A topic's grade is earned (see docs/topic-grades.md): it moves up by passing the next rank's paper, drops after two
fails, and slips when idle. Before a topic has an earned grade it reads as the rank of its rating, never S.

## Difficulty words and setting a rank
When a question is imported, "difficulty" sets its starting rating. It can be:
- a band word: easy 1200 (E), standard 1500 (C), hard 1800 (A), exam 2000 (A*), stretch 2300 (S, beyond the spec).
  These are only shortcuts for a starting number, not the ranks themselves.
- a rating number, for example 1620 for a B question or 1780 for an A question.
- a rank letter, "E", "D", "C", "B", "A", "A*" or "S", which is stored as the middle of that rank:
  E 1175, D 1325, C 1475, B 1625, A 1800, A* 1975, S 2125.

## The connector
`arete_overview` shows each topic's rating and rank and how many questions it has at each rank, `bank_summary` counts
questions by rank and band, and `read_questions` gives each question's rating and `rank`. `add_questions` accepts a
rank letter or number in "difficulty". All of them explain this scale, so any chat using the connector knows ranks exist.

# The maths exam sheet

Maths papers, drills, mocks and single maths questions (Qualifying, Ranked, the mark scheme page) are drawn as a page of an Edexcel 9MA0 question paper. The goal is a 1:1 look with the real booklet (`resources/maths` papers in the project files). Code: `exam-math.js` (the type), `papers.js` (`mathsQuestion`, `mathsSheet`, `examCover`), `sheet.css` (`.ed-*`, loaded on every page).

## Rules taken from the real papers

- Text is Times. Letters that stand for numbers are italic (`x`, `k`, `f(x)`, `AB`, `bt`). Words, digits and functions (`sin`, `ln`) are upright.
- Units are upright with a thin space: `40 m`, `H m`, `A m²`, `v m s⁻¹`, `r cm`. A single letter counts as a unit (m, s, g, N, J, W, h) only after a number or after a quantity's letter, as in "the height, H m,".
- "a" and "A" are the article when a word follows ("a positive constant", "A particle"), otherwise a letter ("where a is", "a and b").
- An equation on a line of its own is centred. Its domain follows after a wide gap with no comma: `f(x) = x² − 4x + 5      x ∈ ℝ`. In running text the comma stays (`y = f(x), x ∈ ℝ`), as on the 2024 and 2025 papers. Two or more spaces in such a line are the same gap.
- Lines starting `- ` are the paper's bullet points.
- In vector questions `i`, `j`, `k` and named vectors (`a = i − 3j + 4k`) are bold. "the vector AB" gets an arrow.
- Marks in bold brackets at the right of each part, then "(Total for Question n is x marks)" with a rule, and "TOTAL FOR PAPER IS x MARKS" after a double rule.
- Figures are drawn black on white (all bank diagrams are) and never inverted. The caption is bold, under the figure. A diagram that writes its own "Figure n" gets no second caption.

## Cover and answer space

- The front cover is only for actual mocks: papers started from the Test area with shape `mock` or `mock:<exam id>`. Drills, Race Simulator papers and sprints start at question 1.
- Working lines are off by default (drills don't need writing space). The "Working lines" switch adds ruled lines under each question.

## Printing

Print / Save PDF prints only the paper on A4: the cover on its own page, then the question pages with the rounded border, the hatched "DO NOT WRITE IN THIS AREA" strip and the page number. The type is plain HTML (no KaTeX), so it prints the same however far the page was scrolled.

## Checking a change

Run every maths paper question through `A.examText` in the browser and list italic words and upright single letters (the audit used for PR "Edexcel exam sheet"): 8,243 texts, no errors. Then look at a broad sample next to a real paper page.

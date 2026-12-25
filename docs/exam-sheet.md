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

# The Economics exam sheet (AQA 7136)

Economics papers, drills, mocks and single Economics questions (Ranked, the stewards, the mark scheme page) are drawn as a page of an AQA 7136 question paper. Built 23 Dec 2026 after Leith asked for Economics papers "as close to AQA format as possible". Code: `aqa-sheet.js` (`A.aqa`), called from `papers.js` (`qBlock`, the sit page) and `v4/race.js`; styles `.aq-*` in `sheet.css`, desk overrides in `v4/v4.css`. Taken from the real June 2024 Paper 1 and June 2025 Paper 3 (`resources/econ` in the project files).

## Rules taken from the real papers

- Arial. Every part has its own question number in two boxes ("0 1", "0 2", ... "1 0"), counted on through the whole paper, as on the real papers (Paper 3 runs 01 to 33). A context worth parts 01 and 02 followed by another worth one part gives 01, 02, 03.
- Marks are bold in square brackets on their own line at the right: **[2 marks]**, **[1 mark]**. No "(Total for Question n is x marks)" and no "TOTAL FOR PAPER" line; the paper ends with END OF QUESTIONS.
- A data context opens with "Context n" and, at the right, "Total for this context: x marks"; an essay pair opens with "Essay n". The context's title is bold, then the "Study Extract ..." line.
- Extracts, figures and tables are lettered and numbered on through the paper, as on the real ones (Context 1 uses Extracts A to C, Context 2 Extracts D to F; Paper 3 has Figures 1 to 8). The question text, chart titles and the mark scheme rows are renamed to match.
- Extract text keeps the generator's line breaks, so "(lines 3–4)" stays right, with the line numbers at the right margin. "Source: ..." is small and right-aligned. Tables are ruled, headings bold, numbers right-aligned.
- In a question, the extract, figure or table it names and the accuracy asked for are bold: "Using the data in **Extract A** (**Table 1**) ... to **two** decimal places".
- A figure sits where it is named: under "Figure 1 shows ..." in a multiple choice question, at the end of the extract in a context. "Figure 1 is shown below." is never printed. Charts are redrawn in Arial; a chart that does not print its own "Figure n" title gets "Figure n" in bold above it.
- Multiple choice (one mark, A to D) has a box with a circle beside each option. Tap to fill it in while sitting the paper; tap again to take it back. The paper marks it when you finish (`pFinish`); one left blank is ticked by hand on the mark scheme, whose row is the key ("Answer: C. ...").

## How a paper is put together

- Economics papers take multiple choice as well as written questions (`A.paperPool`). Multiple choice is at most 37.5% of the marks (`A.MCQ_SHARE`, Paper 3's 30 of 80) while written questions are left; past that it fills the paper rather than leave it short. S papers have no cap, as they must cover every sub-topic.
- Order, as AQA prints it: multiple choice first, then data contexts, then essays (`A.aqa.order`, applied in `A.startPaper`). With multiple choice and written questions, the multiple choice is **Section A** (with "Only one answer per question is allowed ...") and the rest **Section B**; with no multiple choice, contexts are Section A and essays Section B.
- The pace strip and the mark scheme headings use the paper's numbers ("Question 05–06").

## Cover and answer space

- The cover is only for actual mocks (Test area shape `mock` or `mock:<exam id>`), like Maths. It follows the Paper 3 cover: "Please write clearly in block capitals", centre and candidate number boxes, surname, forename(s), signature, A-level ECONOMICS, the mock's name, the date of the exam if the Test area has one, time allowed, Materials, Instructions, Information, and the For Examiner's Use table (sections, or questions). It says "AQA-style" and "Not an AQA publication"; there is no AQA logo or real paper code.
- Answer lines follow each written part (4 lines for 2 marks up to 44 for 25), off by default and on for mocks ("Answer space"). On the desk (V4) each written question gets one writing pad instead; multiple choice gets none.
- Print / Save PDF: the cover fills page 1; each question page has the ruled box and "Do not write outside the box" at the top right; Section B starts on a new page.

## Checking a change

Render every Economics question through `A.aqa.question`, in one paper (`A.aqa.plan`) and on its own, in the browser: no errors, no "is shown below", no question totals, every extract a part names is headed in its stem, and the [n marks] add up to the question's marks (151 questions on 23 Dec 2026, no problems). Then sit a paper, fill in some circles, finish, and check the ticks; and print a mock to PDF.

# The Computer Science exam sheet (Eduqas A500U)

`eduqas-sheet.js`, used by the unseen papers (docs/unseen-papers.md). From the real 2019 and 2021 Component 2 papers: Arial, bold question numbers with a full stop, italic part letters in brackets, marks as `[3]` at the end of the last line, "Answer all questions." in italics at the top, no border, no margin strip, no question totals, "END OF PAPER". The bank questions keep the plain layout.

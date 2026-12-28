# Logging a real past paper

`#/past`, from "Log a past paper" in each Mocks book or from Search. Pick the paper by its front cover, put your marks in the margin,
then see where Areté is too easy or too hard. `past-papers.js` holds the papers and works out the comparison; `v4/past.js` and
`v4/past.css` draw it. The look was approved by Leith on 28 December 2026 and is meant to be the paper itself, not a form.

- **No spoilers.** Only marks and topics are kept, never a question's wording. Topics stay hidden until the paper is compared. Some of
  these papers may still be unseen, so never say in chat, a commit or a pull request what one is about.
- **Which papers.** The 50 whose topics are written up in `docs/papers/`: Pure Papers 1 and 2 for 2018 to 2025, both Comp Sci components for
  2017 to 2025, and 16 Economics papers. No Statistics and Mechanics. Not there yet, as we have no write-up: Economics 2017 and 2020, Papers 2
  and 3 from 2018, Paper 3 from 2019 and 2024, and Paper 1 from 2025.
- **Adding one.** Add a line to `M`, `C` or `E` in `past-papers.js`, in the form explained above it, and check the marks against the paper itself.
- **Where it is kept.** `A.state.past`, one record for each paper, saved as you mark. It never changes a rating, a grade or a day's work.
- **The rule.** Your share of the marks on a topic, against your share on exam style questions on it in Areté in the 8 weeks up to the day you sat
  the paper (drills left out). A gap of 15 points or more counts. Under 5 marks on the paper or 10 in Areté is too few to say. One paper is a hint,
  two that agree make it firm. A part on no Areté topic of its own is not compared.
- **Copy what to fix** copies the list, to paste into Claude, and writes it to the Brain note "Past papers against Areté", the same one each time, which Claude reads through the connector.
- **Real covers.** Each paper's own cover and serial numbers are private files, `past/…` (`docs/private-files.md`). A cover is an SVG where `"@12"`
  stands for shape 12 in its subject's `past/<subject>.json`. Until they are in Supabase, Areté's drawing of the cover shows.
- **Check.** `node tools/checks/past-papers.cjs`

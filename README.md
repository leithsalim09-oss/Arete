# Areté

Rate your revision like a chess player and race your past self.

You answer questions, your rating moves (a chess-style rating that also tracks how sure it is), and you climb from Beginner to Magnus. Topics you stop revising go rusty.

## What is in this version

- **The look (V4)**: Home is a wall of photo tiles; Season, Cards, Mocks, Race sim, Qualifying, Topics, Drivers and Every today are full pages with today's work in the top row. How it is built and which older pages are still there: `docs/v4.md`
- **Home**: overall rating, rank, projected grade, subject ratings, focus time, next best move
- **Sessions**: pure focus time. Book a ticket, start the clock, and a car runs laps with purple, green and yellow sector colours. Pit stop pauses it. Sessions never change your rating
- **Qualifying**: Ranked weekends only, in every subject, as many a day as the scheduler thinks is right. Three knockout segments (Q1, Q2, Q3) of one question each, on one topic against 21 simulated rivals and your ghost. Your topic rating moves. Normal laps were removed in December 2026; Topic papers are the exam-like practice. Card sprints are on the Cards page
- **Topic papers**: pick one topic and sit an exam-style paper (25 to 100 marks) built from your Exam style bank questions, with marks per question, a time allowance at the real exam's pace, the mark scheme at the end, and a score that moves your topic rating. How questions are picked and what happens when a topic has too few: `docs/topic-papers.md`.
- **Question bank**: add questions by pasting Claude's reply (see below), or one at a time. Four types: multiple choice, number, short text, and written answers you mark against mark points
- **Bounty** tracks lifetime progress by subject and topic. Earn ฿1M for each paper mark or correct answer in other scored sessions. Switch between 7, 30 and 90 days to see recent gains. The Focus timer remains in More tools and Search.
- **Driver standings**: you against past versions of you (last week, last month, day one, Peak You and a Pace Car for your target grade)
- **Cards**: Anki-style flashcards: decks, new/learning/review queues with daily limits, Again/Hard/Good/Easy on Anki's SM-2 scheduler, cloze, reversed and mark-scheme cards, images, and CSV or Anki text import. Format and limits: `docs/flashcards.md`.
- **ChatGPT briefing**: a paste-in explainer of what Areté is and every format it accepts: `docs/chatgpt-readme.md`.
- **Qualifying picks**: which questions a lap serves, and how long a question you got wrong rests before it comes back: `docs/qualifying.md`.
- **Questions**: how to write maths (powers, minus signs, binomials, times) in questions and mark schemes: `docs/question-format.md`.
- **Exam sheet**: how maths papers, drills and mocks are laid out like a real Edexcel 9MA0 paper (italic letters, upright units, centred equations, cover for mocks only, printing): `docs/exam-sheet.md`.
- **Skill or Exam style**: every question is a Skill drill (like a class test) or Exam style (like a real paper). Ranked weekends lean towards one or the other by the topic rating, more Exam style as you improve, and Topic papers use only Exam style: `docs/question-styles.md`.
- **Exam style**: how real Edexcel 9MA0 pure questions are worded, split into parts and marked, taken from five real papers, so questions Claude writes read like the exam: `docs/exam-style.md`, with question by question notes in `docs/exam-style-papers.md`.
- **Test area**: one page per exam that has topics (mid-year mocks, school tests): a card per topic with its grade and drills, and a Mock tab that sits the whole paper: `docs/test-area.md`.
- **Topics**: every topic with its grade (E to S, the Papers ladder) in a confidence ring, progress to the next grade, and sub-topic bars. Pass the next grade's paper to move up; topics left alone for 4 weeks slip a grade. Home shows the weakest topics with a "Fix these" paper and a countdown for the next test with a readiness percent per topic: `docs/topic-grades.md`
- **Theme**: pick an accent colour and surface tone (bottom right on a laptop, in Settings on a phone)

## Getting questions into the app

The site cannot invent questions by itself without paid API access. The free way, with Claude Pro:

1. Open **Qualifying, then Question bank**.
2. Pick a topic and press **Make prompt**, then **Copy prompt**.
3. Paste it into a Claude chat. Claude replies with a list of questions in a fixed format.
4. Copy the whole reply and paste it into **Step 2** in the app.

Check any answers you are unsure of. Question difficulty ratings also adjust themselves as you answer: beat a question and its rating drops a little, lose and it rises.

## Run it on your computer

Double-click `index.html`. That is all. It works offline.

Or, if you have Python: `python -m http.server 8000` in this folder, then open http://localhost:8000.

## Put it online (free) so every device can use it

Easiest: **GitHub Pages**.

1. Create a GitHub account and a new repository called `arete`.
2. Upload all the files in this folder to it.
3. In the repository go to Settings, then Pages, set the source to the main branch, and save.
4. After a minute your site is at `https://YOUR-NAME.github.io/arete/`.

On an iPhone: open the link in Safari, tap Share, then Add to Home Screen. It then opens like an app.

Netlify Drop (drag the folder onto app.netlify.com/drop) also works and takes about a minute.

## Cloud sync (Supabase)

Your data is always saved on the device first, so the app works offline. If you sign in, it is also copied to your own Supabase database a couple of seconds after every change, and other devices pick it up automatically.

**One-time setup**

1. In Supabase open **SQL Editor**, make a new query, paste in everything from `schema.sql`, and press Run. This creates one private row per user.
2. Open **Authentication, then Users, then Add user**. Enter your email and a password, and tick **Auto confirm user**.
3. Open **Authentication, then Sign In / Providers** and switch off **Allow new users to sign up**, so nobody else can make an account.
4. In the app go to **Settings, Cloud sync** and sign in. Do the same on each device.

A small light next to the streak shows the state: green is synced, yellow is waiting to upload, grey is offline.

**Good to know**

- The Supabase URL and publishable key in `sync.js` are meant to be public. Row level security (set up by the SQL) is what stops anyone else reading your data. Never put your `service_role` or secret key in this app.
- If two devices changed the same data, you are asked which copy to keep.
- Erasing data or loading sample data while signed in also changes the cloud copy.
- Still export a backup now and then (Settings, Export backup) as a safety net.

## How the rating works

- Every question has a difficulty rating: Easy 1200, Standard 1500, Hard 1800, Exam 2000, Stretch 2300. Use the same bands when you log results from revision you did elsewhere.
- Your topic rating moves by how you did compared with what your rating predicted. Getting 7 of 10 on Hard questions moves you more than on Easy ones.
- The rating system is Glicko, a chess-style system that also tracks uncertainty. Idle topics get more uncertain, and after 14 days they slowly lose rating (up to 100 points).
- One session can move a rating by at most about 225 points on a brand-new topic and about 55 on an established one.
- Subject rating is the average of the topics you have started. Overall rating is the average of your subjects.
- Ranks: Beginner, Club Player (1000), Candidate Master (1400), Master (1800), International Master (2100), Grandmaster (2400), Magnus (2700).

## About the name

The app is called Areté, the Greek word for excellence. Behind the scenes a few technical names still say "ascent" (the browser storage keys and the Supabase table `ascent_data`). That is on purpose, so your existing data and your Supabase setup keep working. You never see them.

## About the topic lists

The topic lists are a starting point. Maths follows the Edexcel 9MA0 topic numbers. The Computer Science and Economics lists are approximate. Check them against your own specifications and use **Topics, Add a topic** to add or fix things. How topic ids work, and how saved data is upgraded when a default topic changes: `docs/data-format.md`.

## Files

Everything sits in one flat folder, so you can upload the files straight into a GitHub repo with no sub-folders.

- `index.html`, `styles.css`: the page and its look
- `elo.js`: the rating engine
- `store.js`: all data and the maths behind standings, projections and cards
- `sync.js`: cloud sync with Supabase. `schema.sql` sets up the database
- `views-main.js`, `views-more.js`, `views-session.js`, `questions.js`: the screens and the question bank
- `demo.js`: sample data
- `sw.js`, `manifest.webmanifest`: let it open offline and install on a phone. If you change any file, change `VERSION` in `sw.js` so devices update.

## Next steps

1. Let Claude read and write your ratings, so normal Claude chats can log a revision session for you.
2. Qualifying recall runs checked by Claude, and generating cards from notes or mark schemes.

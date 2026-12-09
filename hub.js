/* Pages that grow with the Claude connector: Claude (the hub), the Lyceum and the Paddock.
   Until the connector exists they say so plainly and give you things that work today. */
(function () {
  const A = window.A;
  const esc = A.esc;

  const PROMPTS = {
    paper: 'I am sending you a maths paper (PDF or photos). Split it into one Markdown block per question, in exactly this layout, and nothing else:\n\n## Q1\n- **Source:** <exam board, year, paper, question number>\n- **Topic ID:** <Edexcel 9MA0 topic ID, for example 1.7.3>\n- **Marks:** <number>\n- **Question:** <the full wording, with maths written clearly>\n- **Mark scheme:** <M1, A1, B1 and the notes, exactly as printed>\n\nCheck every mark total against the paper. If a page is unclear, say which question instead of guessing.',
    write: 'Write me a practice paper using my Brain notes as the guide. Topics: <topic IDs>. Marks: <number>. Difficulty: <1 to 4>. Follow my Paper-writing guide note, work out every answer independently before giving the mark scheme, and aim at the slips in my Mistakes log. Give the paper first, then the mark scheme separately.',
    style: 'Read all the files I have given you for <subject> (<exam board>). Then write me a one page style guide for writing practice questions for it, so any future question you write matches my real exams. Cover: the command words used and what each one asks for, the types of question (multiple choice, short answer, extended answer) with typical marks, how the mark scheme is written and how marks are awarded, how hard a question should be at each grade, what is and is not on the spec, and what any diagrams or code in questions usually look like. Keep it plain and under 600 words, and base every point on my files, not on general knowledge.',
    brief: 'You are connected to my Areté revision app through the Areté connector. First read these notes with read_notes: "How Areté works", "How qualifying works", "Question format", "Paper-writing guide" and "December assessment". Then call arete_overview and bank_summary.\n\nFrom now on, whenever I ask for questions:\n- Aim at the weakest and emptiest topics, and use the topic names exactly as arete_overview gives them.\n- I need A* in Maths and Economics. Make most questions hard or exam difficulty, with only a few standard, and keep the spread described in "How qualifying works" so Q1, Q2 and Q3 all have material.\n- Send them with add_questions, 10 to 15 at a time. Give exam mark schemes as rows like [["M1","method"],["A1","answer"]], or use "parts" with a scheme for each part.\n- Work out every answer independently before sending. Never send an answer you have not checked.\n- After each batch, say what you added, call bank_summary, and tell me what is left. If Areté reports questions as skipped, fix them and resend.\n- Do not use school or exam board material word for word. Write original questions in the same style.',
    prefs: 'At the start of every conversation, check my Areté data (ratings, rusty topics, exam dates and my Brain notes) before answering, and save what we cover to my Areté Brain.'
  };
  const promptBox = (key, label, hint) => `<div class="hubbox"><div style="display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap"><span class="label">${label}</span><button class="btn ghost sm" data-act="copyPrompt" data-k="${key}">Copy</button></div><p class="note" style="margin:0">${hint}</p><pre class="hubpre">${esc(PROMPTS[key])}</pre></div>`;

  A.acts.copyPrompt = (el) => {
    const text = PROMPTS[el.dataset.k] || '';
    const done = () => { A.toast('Copied'); };
    const fallback = () => { const ta = document.createElement('textarea'); ta.value = text; ta.style.position = 'fixed'; ta.style.opacity = '0'; document.body.appendChild(ta); ta.select(); try { document.execCommand('copy'); done(); } catch (e) { A.toast('Select the text and copy it'); } ta.remove(); };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(done, fallback); else fallback();
  };

  A.routes.claude = {
    render() {
      const notes = A.state.notes || [], refs = notes.filter((n) => A.brain.tagsOf(n).indexOf('reference') >= 0).length;
      return `<section style="display:flex;flex-direction:column;gap:6px"><div class="label">Claude</div><h1 class="h1">Ask <em>anything.</em></h1>
        <p class="soft" style="font-size:17px;line-height:1.6;max-width:640px;margin-top:10px">Your chats with Claude happen in claude.ai, on your own Claude account. Areté is where Claude reads your ratings and notes from, and where it saves the questions, notes and plans it makes for you.</p></section>
        <section class="row" style="align-items:stretch">
          <div class="panel col" style="flex:1 1 320px"><div style="display:flex;justify-content:space-between;align-items:center;gap:10px"><h2 class="label">Connection</h2><span class="tag2">Set up in Claude</span></div>
            <p class="note">The connector lets Claude in claude.ai read your ratings and Brain, and leave questions and notes that arrive here by themselves. Setting it up takes a few minutes in Supabase and Claude. The steps are in <b style="color:var(--text);font-weight:500">supabase/README.md</b> in the project, and I can walk you through them.</p>
            <div style="display:flex;gap:10px;flex-wrap:wrap"><a class="btn" href="https://claude.ai/new" target="_blank" rel="noopener noreferrer">Open Claude</a><a class="btn ghost" href="#/brain">Open the Brain</a><a class="btn ghost" href="#/questions">Add questions by hand</a></div>
            <div style="display:flex;gap:10px;flex-wrap:wrap;align-items:center"><button class="btn sm" data-act="inboxCheck">Check for items from Claude</button><span class="note" id="inboxMsg" style="margin:0"></span></div></div>
          <div class="panel col" style="flex:1 1 320px"><h2 class="label">Ready for Claude</h2>
            <div class="line"><span style="flex:1">Notes in your Brain</span><span class="num">${notes.length}</span></div>
            <div class="line"><span style="flex:1">Reference papers</span><span class="num">${refs}</span></div>
            <div class="line"><span style="flex:1">Topics rated</span><span class="num">${A.state.subjects.reduce((a, s) => a + s.topics.filter((t) => A.tstate(t.id).n > 0).length, 0)}</span></div>
            <p class="note">${notes.length ? 'Claude can use these once the connector is live.' : 'Add the starter notes in the Brain so Claude has a guide to work from.'}</p></div>
        </section>
        <section class="panel"><h2 class="label">Use today</h2>
          <p class="note" style="margin:0">Paste these into Claude. Do each in a fresh chat, which keeps it quick and uses less of your allowance.</p>
          ${promptBox('brief', 'Brief your Claude on Areté', 'Paste this at the start of a Claude chat that has the Areté connector switched on. It tells Claude what Areté is, which notes to read and how to send A* level questions.')}
          ${promptBox('paper', 'Turn a paper into Brain notes', 'Upload a past paper or school paper with it. Paste the answer into a new Brain note, tagged #reference.')}
          ${promptBox('write', 'Write a practice paper', 'Fill in the topic IDs, marks and difficulty. The Paper-writing guide in your Brain tells Claude how.')}
          ${promptBox('style', 'Make a style guide for a subject', 'Run this once per subject in the chat that already has that subject\'s files, filling in the subject and exam board. Paste the answer into a Brain note called Paper-writing guide, then name that note when you ask for questions.')}
          ${promptBox('prefs', 'Your Claude preferences', 'For when the connector is live. Paste this into Claude under Settings, Profile, so every new chat checks Areté first.')}</section>
        <section class="panel"><h2 class="label">Claude left in Areté</h2>${(A.state.inboxLog || []).length ? (A.state.inboxLog || []).slice(0, 12).map((z) => `<div class="line"><span style="flex:1">${z.kind === 'note' ? 'Note: ' + esc(z.title || '') : z.kind === 'cards' ? z.added + ' flashcards added' + (z.updated ? ', ' + z.updated + ' updated' : '') : z.added + ' ' + (z.added === 1 ? 'question' : 'questions') + ' added' + (z.updated ? ', ' + z.updated + ' mark ' + (z.updated === 1 ? 'scheme' : 'schemes') + ' updated' : '')}${z.skipped && z.skipped.length ? '<br><span class="note down">' + z.skipped.map(esc).join('<br>') + '</span>' : ''}</span><span class="mono muted" style="font-size:12px">${esc(new Date(z.ts).toLocaleDateString('en-GB', { day: 'numeric', month: 'short' }))}</span></div>`).join('') : '<p class="note" style="margin:0">Nothing yet. When Claude adds questions, flashcards or notes through the connector, they are listed here.</p>'}
        </section>`;
    }
  };

  const TRACKS = ['Numeracy', 'Logic and argument', 'Writing', 'Mental models', 'Money and markets', 'History of ideas'];
  A.routes.lyceum = {
    render() {
      return `<section style="display:flex;flex-direction:column;gap:6px"><div class="label">The Lyceum</div><h1 class="h1">Get <em>smarter.</em></h1>
        <p class="soft" style="font-size:17px;line-height:1.6;max-width:640px;margin-top:10px">One real topic a week, taught by Claude with questions instead of lectures, and a Mind rating for how well you think. Your exams stay on the Exams track. This is everything else.</p></section>
        <section class="row" style="align-items:stretch">
          <div class="panel col" style="flex:2 1 420px"><h2 class="label">Mind tracks</h2>${TRACKS.map((t) => `<div class="line"><span style="flex:1">${t}</span><span class="num muted">--</span><span class="tag2">not started</span></div>`).join('')}</div>
          <div class="panel col" style="flex:1 1 300px"><h2 class="label">This week</h2><p class="note" style="margin:0">No plan yet. The weekly plan is written by Claude through the connector: a lesson, a reading, a practice, a piece of writing, a rating check and a debrief.</p>
            <a class="btn ghost" href="#/claude" style="align-self:flex-start">See how Claude connects</a></div>
        </section>`;
    }
  };

  A.routes.paddock = {
    render() {
      return `<section style="display:flex;flex-direction:column;gap:6px"><div class="label">The Paddock</div><h1 class="h1">The day, <em>briefed.</em></h1>
        <p class="soft" style="font-size:17px;line-height:1.6;max-width:640px;margin-top:10px">A calm front page for your subjects: what changed in the world of your syllabus, what is due, and the one thing worth twenty minutes tonight.</p></section>
        <section class="panel"><h2 class="label">Today</h2><p class="note" style="margin:0">The briefing is written by Claude through the connector, so it starts when that is live. Until then, your next move is on the Home page.</p>
          <a class="btn ghost" href="#/" style="align-self:flex-start">Back to Home</a></section>`;
    }
  };
})();

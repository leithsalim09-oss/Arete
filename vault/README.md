# Brain workspace

The app loads the committed bundle only when Brain opens. To rebuild, run “npm ci” and “npm run build” in this folder with Node 22 or newer. Keep the generated legal notices and the dependency licences. The cortical geometry derives from FreeSurfer fsaverage5 via Nilearn, credited in src/cortex.js. Styles and the illustration load directly. The workspace shares the local KaTeX fonts with Maths.

The original editor remains available at #/brain?classic=1 and is the fallback if the bundle fails. Both editors use the same note IDs, titles, Markdown bodies and timestamps. Folders are optional. Bookmarks, tabs, folder names and restorable trash live under brainWorkspace. No example vault is imported.

On a disposable save, check editing and reloading a note, following and renaming a wiki link, moving a note to trash and restoring it. Open #/brain to see Neural. My notes opens the editor. Older graph links also open Neural. The coloured anatomy is a visual layout of folders and links. It does not measure memory or brain activity.

## Tutor memory

In Brain, open **Tutor memory**. Use **Add memory** for a lesson or learner note. These are ordinary, editable Brain notes and share the same storage, sync, backups, deletion and connector access. A first line consisting of `#learner` identifies a general learner observation, preference or goal. Use `#lesson #econ`, `#lesson #cs` or `#lesson #maths` for a lesson. A tutor with the existing Areté connector can use `add_note` with that first line in the **body**. Include the topic and date in the title for discovery with `read_notes`. Sync the app before expecting an inbox item to appear on another device or in a fresh connector read.

A quick brief includes up to six matching lessons and three learner notes, shortened to 1,200 characters each. Put the recap and next question first. **Full history** includes complete matching records and every topic in scope. Clear the keyword filter and choose All subjects for the complete learning record. Unmarked notes, raw chat transcripts and question banks are excluded. The preview shows the actual text copied or downloaded. Review it before sharing. These filters only affect the export. They cannot restrict an already connected tutor's own read access or recall previously shared copies.

The app calculates results locally on opening the dialogue. Tutor observations never change a rating. Chats without Areté access need a copy of the brief and their lesson summaries must be brought back to Brain. There is no background chat access.

Run `node tools/checks/memory.mjs` from the repository root. For a manual check, use a disposable save, paste a tagged lesson, reload Brain, verify subject and keyword filters and compare the downloaded file with the preview.

# Brain workspace

The app loads the committed bundle only when Brain opens. To rebuild, run “npm ci” and “npm run build” in this folder with Node 22 or newer. Keep the generated legal notices and the dependency licences. The cortical geometry derives from FreeSurfer fsaverage5 via Nilearn, credited in src/cortex.js. Styles and the illustration load directly. The workspace shares the local KaTeX fonts with Maths.

The original editor remains available at #/brain?classic=1 and is the fallback if the bundle fails. Both editors use the same note IDs, titles, Markdown bodies and timestamps. Folders are optional. Bookmarks, tabs, folder names and restorable trash live under brainWorkspace. No example vault is imported.

On a disposable save, check editing and reloading a note, following and renaming a wiki link, moving a note to trash and restoring it. Open #/brain to see Neural. My notes opens the editor. Older graph links also open Neural. The coloured anatomy is a visual layout of folders and links. It does not measure memory or brain activity.

## Tutor memory

Open Brain → Tutor memory. Each tutor chooses its own teaching method. Keep the record factual, particularly about what was done independently, what needed help, what was skipped and what to check next. Add the date, topic and tutor name. Keep any later retest separate from first exposure. Lesson notes do not award rating points.

Use **Add memory** or put a tag line at the start of a Markdown note.

| First line | Purpose |
| --- | --- |
| `#core` | Shared essentials, such as your long-term goals |
| `#core #econ` | An essential for Economics, such as the current syllabus or exam plan |
| `#learner` or `#learner #cs` | General or subject-specific observations |
| `#lesson #maths` | A lesson, ideally with a short recap before the detailed worked reasoning |

The same subject tags work across note types. **Organise existing notes** lets you classify older notes without editing the text. An explicit choice overrides the first line. “Use note tags” clears the override. Possible copies are suggestions based on titles. Review both versions before marking an older one superseded. This removes it from future briefs while keeping it in My notes. Originals remain accessible to authorised connectors.

**Quick brief** selects topics and up to two shared essentials, two essentials per subject, three learner notes and six lessons. Long entries are shortened. **Full history** keeps the full text and all topics in scope. Clear the lesson keyword filter and select all subjects for a complete record of included notes. Review the preview before copying or downloading. Plain, unclassified notes stay out of the export.

### Connected tutors

Choose one subject, open **Connected tutors**, preview and enable its brief. Shared essentials and learner observations are optional. The connector brief is independent of temporary search and export settings. It includes up to two shared and two subject essentials, two learner observations, four recent lessons and selected current results. The short recap recognises single-line fields labelled Tutor, Topic, Independent, With help, Mistakes, Untested, Response, Next check and Retest. A tutor can retrieve the full source by note title.

After a successful upload, ask a connected tutor to use `read_notes` with the exact title `Brain - Economics`, `Brain - Maths` or `Brain - Computer Science`. Use **Set up a new tutor** to copy a subject-specific instruction without any personal history. If an original note has the reserved title the app preserves it and skips generating that view. Rename the original to resolve the conflict. Areté adds a generated view to the existing private sync payload on upload and strips it on download. The local vault and backups keep source notes and preferences. Disabling removes the view on the next upload. Existing copies in other chats are unaffected. Update all devices before using this feature.

The connector's `add_note` queues a lesson in the inbox. The app must sync, import the lesson, then upload it before another tutor sees it. Without connector access use the Markdown export and paste new lessons into Add memory. Areté cannot automatically read chats. The authorisation of a connector is independent of the filters here.

Run `node tools/checks/memory.mjs` from the root on Node 24 to test with a disposable sync row and the repository's connector handler. With a disposable browser save, verify a long lesson, superseded copy, exclusion of another subject, opt-out, reload, clipboard and download.

## Exam knowledge from the repo

`brain-knowledge.json` carries the replication guides, every paper breakdown in docs/papers, docs/sources.md and a few Areté docs as Brain notes, plus a hub note per subject (`Maths exam knowledge (start here)` and so on, tagged `#core #maths`, `#core #cs`, `#core #econ`) and a `Claude knowledge index`. After changing any of those docs, run `node tools/brain-knowledge/build.mjs` from the root and bump the service worker. Each device adds new notes after its first sync of the session (or when Brain opens without sync) and refreshes notes it wrote earlier. A note edited in Brain is never overwritten.

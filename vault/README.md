# Brain workspace

The app loads the committed bundle only when Brain opens. To rebuild, run “npm ci” and “npm run build” in this folder with Node 22 or newer. Keep the generated legal notices and the dependency licences. The cortical geometry derives from FreeSurfer fsaverage5 via Nilearn, credited in src/cortex.js. Styles and the illustration load directly. The workspace shares the local KaTeX fonts with Maths.

The original editor remains available at #/brain?classic=1 and is the fallback if the bundle fails. Both editors use the same note IDs, titles, Markdown bodies and timestamps. Folders are optional. Bookmarks, tabs, folder names and restorable trash live under brainWorkspace. No example vault is imported.

On a disposable save, check editing and reloading a note, following and renaming a wiki link, moving a note to trash and restoring it. Open #/brain to see Neural. My notes opens the editor. Older graph links also open Neural. The coloured anatomy is a visual layout of folders and links. It does not measure memory or brain activity.

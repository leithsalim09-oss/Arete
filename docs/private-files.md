# Files only the owner may see

The repository is private, but GitHub Pages serves every file on `main` to anyone with the link, `mockups/`, `docs/` and `supabase/`
included. So real exam board material (logos, serial numbers, barcodes, scans) never goes on `main`, not even inside a `.js` file.
It is kept in the Supabase table `private_files` and comes down after signing in.

- **Drawing.** `A.signedFile('covers/edexcel-9ma0-01.svg')` gives the file's text, or `null` when signed out or before it has arrived.
  Draw Areté's own version for `null`. The page is drawn again when files arrive, unless something is being answered or typed.
- **On the device.** Files are kept in IndexedDB `arete-private`, so they work offline. Signing out removes them.
- **Adding files.** Put them in a folder outside the repository, one sub-folder per kind (`covers/`, `pages/`, `past/`), run
  `node tools/private-files.mjs <folder> <out.sql>`, then paste the script into Supabase (SQL Editor, New query, Run). It makes the
  table if it isn't there. Running it again only changes files that differ, and it never deletes one.
- **Check.** `node tools/checks/signed-files.cjs`

The same check covers `sw.js`: when the site answers with an error page, the app opens from the copy on the device, and that copy is not replaced.

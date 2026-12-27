// Builds the one script that puts files only you may see into Supabase (signed-files.js, supabase/private-files.sql).
// node tools/private-files.mjs <folder> <out.sql>   Every .svg and .json in the folder's sub-folders goes in, as "covers/name.svg".
// Keep the folder and the script it makes out of this repository: the website serves everything in it.
import fs from 'node:fs'
import path from 'node:path'
import zlib from 'node:zlib'
import { fileURLToPath } from 'node:url'
const [, , from, to] = process.argv, root = path.join(path.dirname(fileURLToPath(import.meta.url)), '..')
if (!from || !to) { console.error('node tools/private-files.mjs <folder> <out.sql>'); process.exit(1) }
if (!path.relative(root, path.resolve(to)).startsWith('..')) { console.error('Write it somewhere outside the repository.'); process.exit(1) }
const names = fs.readdirSync(from, { withFileTypes: true }).filter((d) => d.isDirectory()).flatMap((d) => fs.readdirSync(path.join(from, d.name)).filter((f) => /\.(svg|json)$/.test(f)).map((f) => d.name + '/' + f)).sort()
if (!names.length) { console.error('No files found.'); process.exit(1) }
const text = (s) => "'" + s.replace(/'/g, "''") + "'"
const rows = names.map((n) => `(${text(n)}, 'gz:${zlib.gzipSync(fs.readFileSync(path.join(from, n)), { level: 9 }).toString('base64')}')`)
const table = fs.readFileSync(path.join(root, 'supabase/private-files.sql'), 'utf8').split('notify pgrst')[0]
fs.writeFileSync(to, `${table}-- the files go to the account that syncs Areté
insert into public.private_files (user_id, name, data)
select a.user_id, f.name, f.data from public.ascent_data a cross join (values
${rows.join(',\n')}
) as f (name, data)
on conflict (user_id, name) do update set data = excluded.data, updated_at = now() where private_files.data <> excluded.data;

notify pgrst, 'reload schema';
select count(*) || ' private files are ready' as done from public.private_files;
`)
console.log(names.join('\n') + `\n${names.length} files, ${Math.round(fs.statSync(to).size / 1024)} KB`)

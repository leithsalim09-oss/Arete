-- Files only you may see (signed-files.js). Run this once in Supabase: SQL Editor, New query, paste, Run. Running it again does no harm.
-- The files themselves are added by a separate script that is never kept in this repository, because the website serves everything in it.
-- The app can only read its owner's files. Adding or changing one is done here, in the SQL Editor.

create table if not exists public.private_files (
  user_id    uuid not null references auth.users (id) on delete cascade,
  name       text not null check (char_length(name) between 1 and 160),
  data       text not null,
  updated_at timestamptz not null default now(),
  primary key (user_id, name)
);
alter table public.private_files enable row level security;
revoke all on public.private_files from anon, authenticated;
grant select on public.private_files to authenticated;
drop policy if exists "own files read" on public.private_files;
create policy "own files read" on public.private_files for select to authenticated using ((select auth.uid()) = user_id);

notify pgrst, 'reload schema';
select 'Private files are ready' as done;

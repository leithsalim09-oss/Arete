-- Run this once in Supabase: SQL Editor, New query, paste, Run.
-- The Claude connector drops questions and notes here. The app picks them up and clears them.
-- The connector uses the service key on the server, so it needs no policy. You, signed in, can read and clear your own rows.

create table if not exists public.ascent_inbox (
  id         bigint generated always as identity primary key,
  user_id    uuid not null references auth.users (id) on delete cascade,
  kind       text not null check (kind in ('questions', 'note')),
  payload    jsonb not null,
  created_at timestamptz not null default now()
);

alter table public.ascent_inbox enable row level security;

drop policy if exists "own inbox select" on public.ascent_inbox;
drop policy if exists "own inbox delete" on public.ascent_inbox;

create policy "own inbox select" on public.ascent_inbox for select to authenticated using (auth.uid() = user_id);
create policy "own inbox delete" on public.ascent_inbox for delete to authenticated using (auth.uid() = user_id);

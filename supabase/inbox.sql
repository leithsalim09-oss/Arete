-- Run this once in Supabase: SQL Editor, New query, paste, Run.
-- The Claude connector drops questions, flashcards and notes here. The app picks them up and clears them.
-- The connector uses the service key on the server, so it needs no policy. You, signed in, can read and clear your own rows.

create table if not exists public.ascent_inbox (
  id         bigint generated always as identity primary key,
  user_id    uuid not null references auth.users (id) on delete cascade,
  kind       text not null check (kind in ('questions', 'cards', 'note')),
  payload    jsonb not null,
  created_at timestamptz not null default now()
);

-- Tables made before add_cards only allowed 'questions' and 'note'. This lets flashcards in (safe to run again).
alter table public.ascent_inbox drop constraint if exists ascent_inbox_kind_check;
alter table public.ascent_inbox add constraint ascent_inbox_kind_check check (kind in ('questions', 'cards', 'note'));

alter table public.ascent_inbox enable row level security;

drop policy if exists "own inbox select" on public.ascent_inbox;
drop policy if exists "own inbox delete" on public.ascent_inbox;

create policy "own inbox select" on public.ascent_inbox for select to authenticated using (auth.uid() = user_id);
create policy "own inbox delete" on public.ascent_inbox for delete to authenticated using (auth.uid() = user_id);

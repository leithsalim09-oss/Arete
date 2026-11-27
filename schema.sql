-- Run this once in Supabase: SQL Editor, New query, paste, Run.
-- It creates one private row per user that holds the whole app's data.

create table if not exists public.ascent_data (
  user_id    uuid primary key references auth.users (id) on delete cascade,
  data       jsonb not null,
  updated_at timestamptz not null default now()
);

alter table public.ascent_data enable row level security;

-- each signed-in user can only touch their own row
drop policy if exists "own row select" on public.ascent_data;
drop policy if exists "own row insert" on public.ascent_data;
drop policy if exists "own row update" on public.ascent_data;
drop policy if exists "own row delete" on public.ascent_data;

create policy "own row select" on public.ascent_data for select to authenticated using (auth.uid() = user_id);
create policy "own row insert" on public.ascent_data for insert to authenticated with check (auth.uid() = user_id);
create policy "own row update" on public.ascent_data for update to authenticated using (auth.uid() = user_id) with check (auth.uid() = user_id);
create policy "own row delete" on public.ascent_data for delete to authenticated using (auth.uid() = user_id);

-- the server stamps the time on every change, so devices never depend on their own clocks
create or replace function public.ascent_touch() returns trigger
language plpgsql as $$
begin
  new.updated_at = now();
  return new;
end;
$$;

drop trigger if exists ascent_touch on public.ascent_data;
create trigger ascent_touch before insert or update on public.ascent_data
  for each row execute function public.ascent_touch();

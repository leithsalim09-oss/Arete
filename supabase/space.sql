-- Space sync. Run this once in Supabase: SQL Editor, New query, paste, Run. Running it again does no harm.
-- One row for each page (or finished paper) in Space. Only the signed-in owner can read or change theirs.
-- The app never deletes a row: a page you delete is emptied and marked "gone", so your other devices learn about it.

create table if not exists public.space_pages (
  user_id    uuid not null default auth.uid() references auth.users (id) on delete cascade,
  id         text not null check (char_length(id) between 1 and 160),
  rev        bigint not null default 0,
  gone       boolean not null default false,
  data       text not null default '',
  updated_at timestamptz not null default now(),
  primary key (user_id, id)
);
create index if not exists space_pages_rev on public.space_pages (user_id, rev);

alter table public.space_pages enable row level security;
revoke all on public.space_pages from anon;
grant select, insert, update on public.space_pages to authenticated;

do $$
begin
  if not exists (select 1 from pg_policies where schemaname = 'public' and tablename = 'space_pages' and policyname = 'own pages read') then
    create policy "own pages read" on public.space_pages for select to authenticated using ((select auth.uid()) = user_id);
  end if;
  if not exists (select 1 from pg_policies where schemaname = 'public' and tablename = 'space_pages' and policyname = 'own pages add') then
    create policy "own pages add" on public.space_pages for insert to authenticated with check ((select auth.uid()) = user_id);
  end if;
  if not exists (select 1 from pg_policies where schemaname = 'public' and tablename = 'space_pages' and policyname = 'own pages change') then
    create policy "own pages change" on public.space_pages for update to authenticated using ((select auth.uid()) = user_id) with check ((select auth.uid()) = user_id);
  end if;
end
$$;

-- every change gets the next number, so a device can ask for "everything after the last one I saw"
create sequence if not exists public.space_pages_seq;
revoke all on sequence public.space_pages_seq from anon, authenticated;
create or replace function public.space_pages_touch() returns trigger
language plpgsql security definer set search_path = '' as $$
begin
  new.rev = nextval('public.space_pages_seq');
  new.updated_at = now();
  return new;
end
$$;
revoke all on function public.space_pages_touch() from public, anon, authenticated;
create or replace trigger space_pages_touch before insert or update on public.space_pages
  for each row execute function public.space_pages_touch();

notify pgrst, 'reload schema';
select 'Space sync is ready' as done;

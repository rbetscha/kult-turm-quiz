-- Kult-Turm Quiz: Online-Speicher für ganze Abende (und ältere Fragensets)
-- Im Supabase-Dashboard unter «SQL Editor» einfügen und mit «Run» ausführen.
-- Zugriff nur für angemeldete Benutzer (das gemeinsame Host-Login).

-- 1) Tabelle für die gespeicherten Abende (kind 'abend') und älteren Fragensets (kind 'fragen')
create table if not exists public.question_sets (
  id          uuid primary key default gen_random_uuid(),
  kind        text not null default 'fragen',
  title       text not null,
  data        jsonb not null,
  rounds      int,
  questions   int,
  teams       int,
  media_count int,
  updated_at  timestamptz not null default now(),
  updated_by  text
);

alter table public.question_sets add column if not exists kind text not null default 'fragen';
alter table public.question_sets add column if not exists teams int;

alter table public.question_sets enable row level security;

drop policy if exists "hosts lesen"     on public.question_sets;
drop policy if exists "hosts erstellen" on public.question_sets;
drop policy if exists "hosts ändern"    on public.question_sets;
drop policy if exists "hosts löschen"   on public.question_sets;
create policy "hosts lesen"     on public.question_sets for select to authenticated using (true);
create policy "hosts erstellen" on public.question_sets for insert to authenticated with check (true);
create policy "hosts ändern"    on public.question_sets for update to authenticated using (true) with check (true);
create policy "hosts löschen"   on public.question_sets for delete to authenticated using (true);

-- 2) Privater Speicher für Bilder und Musik
insert into storage.buckets (id, name, public)
values ('quiz-media', 'quiz-media', false)
on conflict (id) do nothing;

drop policy if exists "hosts medien lesen"     on storage.objects;
drop policy if exists "hosts medien hochladen" on storage.objects;
drop policy if exists "hosts medien ändern"    on storage.objects;
drop policy if exists "hosts medien löschen"   on storage.objects;
create policy "hosts medien lesen"     on storage.objects for select to authenticated using (bucket_id = 'quiz-media');
create policy "hosts medien hochladen" on storage.objects for insert to authenticated with check (bucket_id = 'quiz-media');
create policy "hosts medien ändern"    on storage.objects for update to authenticated using (bucket_id = 'quiz-media');
create policy "hosts medien löschen"   on storage.objects for delete to authenticated using (bucket_id = 'quiz-media');

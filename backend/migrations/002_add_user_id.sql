-- 002_add_user_id.sql
-- Scopes each scan to the Supabase Auth user who created it.
-- Safe to re-run.

alter table public.scans
  add column if not exists user_id uuid
  references auth.users (id) on delete cascade;

create index if not exists scans_user_id_idx
  on public.scans (user_id);

-- RLS stays enabled with NO policies on purpose:
-- the browser (anon/authenticated roles) can never read this table directly.
-- Only the backend (secret key) can, and it filters every query by user_id.
alter table public.scans enable row level security;

-- Optional: remove old test scans that belong to nobody.
-- delete from public.scans where user_id is null;
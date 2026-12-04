-- Bags funded outside the donation page (for example a grant paid straight into the charity bank account).
-- The public bag counter adds these to the paid one-off gifts. Only the service role can read or write this table.
create table if not exists public.appeal_adjustments (
  id uuid primary key default gen_random_uuid(),
  created_at timestamptz not null default now(),
  appeal text not null default 'winter-2026',
  bags integer not null check (bags > 0),
  note text not null
);
alter table public.appeal_adjustments enable row level security;

// Every statement is idempotent, so the list can run again whenever
// SCHEMA_VERSION goes up. Add new statements at the end.
export const SCHEMA_VERSION = 6;

export const SCHEMA = [
  `create table if not exists venova_meta (k text primary key, v text)`,
  `create table if not exists users (
    id text primary key,
    role text not null check (role in ('founder', 'investor', 'hub')),
    email text not null unique,
    name text not null,
    password_hash text not null,
    session_version int not null default 1,
    is_demo boolean not null default false,
    created_at timestamptz not null default now()
  )`,
  `create table if not exists login_attempts (
    email text not null,
    at timestamptz not null default now()
  )`,
  `create index if not exists login_attempts_email on login_attempts (email, at)`,
  `create table if not exists hubs (
    id text primary key,
    owner_id text not null references users(id) on delete cascade,
    name text not null,
    kind text not null default 'E-Cell',
    institution text not null default '',
    inst_type text not null default 'College',
    city text not null default '',
    website text not null default '',
    about text not null default '',
    contact_email text not null default '',
    public boolean not null default true,
    is_demo boolean not null default false,
    created_at timestamptz not null default now()
  )`,
  `create table if not exists hub_members (
    hub_id text not null references hubs(id) on delete cascade,
    user_id text not null references users(id) on delete cascade,
    role text not null default 'Member',
    primary key (hub_id, user_id)
  )`,
  `create table if not exists hub_team_invites (
    hub_id text not null references hubs(id) on delete cascade,
    email text not null,
    created_at timestamptz not null default now(),
    primary key (hub_id, email)
  )`,
  `create table if not exists startups (
    id text primary key,
    owner_id text not null unique references users(id) on delete cascade,
    name text not null,
    pitch text not null default '',
    sector text not null default '',
    stage text not null default '',
    city text not null default '',
    raise_lakh int,
    team text not null default '',
    traction text not null default '',
    deck_url text not null default '',
    deck_private boolean not null default true,
    registered boolean not null default false,
    founder_role text not null default 'Founder',
    linkedin text not null default '',
    bio text not null default '',
    hub_id text references hubs(id) on delete set null,
    verify_status text not null default 'none' check (verify_status in ('none', 'waiting', 'asked', 'verified', 'declined')),
    verify_note text not null default '',
    verified_at timestamptz,
    is_demo boolean not null default false,
    created_at timestamptz not null default now()
  )`,
  `create table if not exists investors (
    user_id text primary key references users(id) on delete cascade,
    headline text not null default 'Angel investor',
    city text not null default '',
    background text not null default '',
    linkedin text not null default '',
    thesis jsonb not null default '{"sec": [], "stg": [], "chq": [], "geo": ["Anywhere in India"]}',
    capacity int not null default 4,
    visible boolean not null default true,
    is_demo boolean not null default false
  )`,
  `create table if not exists portfolio (
    id text primary key,
    investor_id text not null references users(id) on delete cascade,
    name text not null,
    detail text not null default '',
    year text not null default '',
    created_at timestamptz not null default now()
  )`,
  `create table if not exists requests (
    id text primary key,
    startup_id text not null references startups(id) on delete cascade,
    investor_id text not null references users(id) on delete cascade,
    note text not null default '',
    status text not null default 'sent' check (status in ('sent', 'opened', 'accepted', 'passed')),
    pass_reason text not null default '',
    created_at timestamptz not null default now(),
    decided_at timestamptz,
    unique (startup_id, investor_id)
  )`,
  `create table if not exists messages (
    id text primary key,
    request_id text not null references requests(id) on delete cascade,
    sender_id text references users(id) on delete set null,
    body text not null,
    created_at timestamptz not null default now()
  )`,
  `create index if not exists messages_request on messages (request_id, created_at)`,
  `create table if not exists pipeline (
    investor_id text not null references users(id) on delete cascade,
    startup_id text not null references startups(id) on delete cascade,
    stage text not null check (stage in ('Saved', 'Talking', 'Diligence', 'Invested', 'Passed')),
    note text not null default '',
    updated_at timestamptz not null default now(),
    primary key (investor_id, startup_id)
  )`,
  `create table if not exists saved_investors (
    startup_id text not null references startups(id) on delete cascade,
    investor_id text not null references users(id) on delete cascade,
    primary key (startup_id, investor_id)
  )`,
  `create table if not exists invites (
    investor_id text not null references users(id) on delete cascade,
    startup_id text not null references startups(id) on delete cascade,
    created_at timestamptz not null default now(),
    primary key (investor_id, startup_id)
  )`,
  `create table if not exists follows (
    investor_id text not null references users(id) on delete cascade,
    hub_id text not null references hubs(id) on delete cascade,
    created_at timestamptz not null default now(),
    primary key (investor_id, hub_id)
  )`,
  `create table if not exists hub_invites (
    hub_id text not null references hubs(id) on delete cascade,
    email text not null,
    created_at timestamptz not null default now(),
    primary key (hub_id, email)
  )`,
  `create table if not exists demo_days (
    id text primary key,
    hub_id text not null references hubs(id) on delete cascade,
    title text not null,
    starts_at timestamptz not null,
    venue text not null default '',
    shared boolean not null default false,
    created_at timestamptz not null default now()
  )`,
  `create table if not exists lineup (
    demo_day_id text not null references demo_days(id) on delete cascade,
    startup_id text not null references startups(id) on delete cascade,
    position int not null default 0,
    primary key (demo_day_id, startup_id)
  )`,
  `create table if not exists rsvps (
    demo_day_id text not null references demo_days(id) on delete cascade,
    investor_id text not null references users(id) on delete cascade,
    status text not null check (status in ('Going', 'Maybe', 'Can''t go')),
    primary key (demo_day_id, investor_id)
  )`,
  `create table if not exists meetings (
    id text primary key,
    request_id text not null references requests(id) on delete cascade,
    starts_at timestamptz not null,
    title text not null default 'Call',
    status text not null default 'scheduled' check (status in ('scheduled', 'move_asked', 'cancelled')),
    created_at timestamptz not null default now()
  )`,
  `create table if not exists notices (
    id text primary key,
    user_id text not null references users(id) on delete cascade,
    body text not null,
    page text not null default '',
    created_at timestamptz not null default now(),
    read boolean not null default false
  )`,
  `create index if not exists notices_user on notices (user_id, created_at)`,
  // v2: E-Cell join codes, extra sectors, the founder's note with a join request
  `alter table hubs add column if not exists join_code text`,
  `create unique index if not exists hubs_join_code on hubs (join_code)`,
  `alter table startups add column if not exists sectors_extra jsonb not null default '[]'`,
  `alter table startups add column if not exists join_note text not null default ''`,
  `alter table startups add column if not exists join_at timestamptz`,
  // v3: E-Cell introductions, investor contact rules, checks and reports, requests that always end
  `alter table requests add column if not exists via_hub text references hubs(id) on delete set null`,
  `alter table requests add column if not exists endorsement text not null default ''`,
  `alter table requests add column if not exists intro_at timestamptz`,
  `alter table requests drop constraint if exists requests_status_check`,
  `alter table requests add constraint requests_status_check check (status in ('sent', 'opened', 'accepted', 'passed', 'expired', 'closed'))`,
  `create table if not exists intro_asks (
    id text primary key,
    startup_id text not null references startups(id) on delete cascade,
    investor_id text not null references users(id) on delete cascade,
    hub_id text not null references hubs(id) on delete cascade,
    note text not null default '',
    status text not null default 'waiting' check (status in ('waiting', 'declined', 'done')),
    reply text not null default '',
    created_at timestamptz not null default now(),
    decided_at timestamptz,
    unique (startup_id, investor_id)
  )`,
  `alter table investors add column if not exists contact_pref text not null default 'open'`,
  `alter table investors add column if not exists weekly_cap int not null default 10`,
  `alter table investors add column if not exists work_email text not null default ''`,
  `alter table investors add column if not exists work_email_at timestamptz`,
  `alter table startups add column if not exists dpiit text not null default ''`,
  `alter table startups add column if not exists dpiit_ok_at timestamptz`,
  `alter table startups add column if not exists dpiit_ok_by text references hubs(id) on delete set null`,
  `alter table hubs add column if not exists inst_email text not null default ''`,
  `alter table hubs add column if not exists inst_email_at timestamptz`,
  `create table if not exists email_codes (
    user_id text primary key references users(id) on delete cascade,
    email text not null,
    code_hash text not null,
    expires_at timestamptz not null,
    tries int not null default 0,
    sent_at timestamptz not null default now()
  )`,
  `create table if not exists reports (
    id text primary key,
    reporter_id text references users(id) on delete set null,
    reported_id text references users(id) on delete set null,
    request_id text references requests(id) on delete set null,
    reason text not null,
    created_at timestamptz not null default now()
  )`,
  // v4: rate limits for log-in, sign-up, actions and outgoing email
  `create table if not exists rate_hits (key text not null, at timestamptz not null default now())`,
  `create index if not exists rate_hits_key on rate_hits (key, at)`,
  // v5: finer matching detail, and investors' websites
  `alter table startups add column if not exists focus jsonb not null default '[]'`,
  `alter table startups add column if not exists customers jsonb not null default '[]'`,
  `alter table startups add column if not exists model text not null default ''`,
  `alter table startups add column if not exists traction_stage text not null default ''`,
  `alter table startups add column if not exists help jsonb not null default '[]'`,
  `alter table investors add column if not exists website text not null default ''`,
  `alter table investors add column if not exists fund_name text not null default ''`,
  `alter table investors add column if not exists site_read_at timestamptz`,
  // v6: sessions that can be ended, secret team links, and slots that hold under parallel requests
  `create table if not exists sessions (
    id text primary key,
    user_id text not null references users(id) on delete cascade,
    created_at timestamptz not null default now(),
    revoked_at timestamptz
  )`,
  `create index if not exists sessions_user on sessions (user_id)`,
  `alter table hubs add column if not exists team_token text`,
  `create unique index if not exists hubs_team_token on hubs (team_token)`,
  `create table if not exists locks (key text primary key, at timestamptz not null default now())`
];

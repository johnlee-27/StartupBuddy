# Venova

**Live:** https://venova-kappa.vercel.app · Formerly StartupBuddy and RADIENCE (Hackatopia 2K26).

Venova matches early-stage founders with investors who fit them, and lets E-Cells and incubators verify the founders they know. One website, three kinds of account (founder, investor, E-Cell or incubator), all reading and writing the same database, so a request a founder sends shows up for the investor and the founder's E-Cell straight away.

## Run it on your computer

You need Node.js 22 or newer.

```bash
npm install
npm run dev
```

Open http://localhost:3000. With no `DATABASE_URL`, the site uses a built-in Postgres (PGlite) that keeps its data in `./.pglite`. Delete that folder to start empty.

To try the production build locally:

```bash
npm run build
INSECURE_COOKIES=1 npm start
```

`INSECURE_COOKIES=1` lets the login cookie work over plain `http://localhost`. Never set it on a real server.

## Settings

| Variable | What it is |
|---|---|
| `DATABASE_URL` | Postgres connection string. On Vercel the Neon integration sets it. |
| `AUTH_SECRET` | A long random string that signs login sessions. Required on Vercel. Make one with `node -e "console.log(require('crypto').randomBytes(48).toString('base64url'))"`. Changing it signs everyone out. |
| `SMTP_USER`, `SMTP_PASS` | Optional. The email address and password Venova sends mail from (for Gmail, an app password). Without them, work-email and institute-email checks stay off and reports are not emailed. `SMTP_HOST` and `SMTP_PORT` default to Gmail (`smtp.gmail.com`, 465). |

The database tables are created automatically the first time the site connects.

## Deploy on Vercel

1. Import the project into Vercel (framework: Next.js).
2. Add the Neon Postgres integration from the Vercel Marketplace (free plan) and connect it to the project. It adds `DATABASE_URL`.
3. Add `AUTH_SECRET` for Production and Preview.
4. Deploy.

## How founders join their E-Cell or incubator

Every E-Cell or incubator gets a join code (six characters, or one they choose, like `ECELLVIT`). They find it on their **Join requests** page, with buttons to copy the code or a sign-up link that already contains it.

1. A founder enters the code on **Your E-Cell** (or in the last step of setup, or when signing up), with an optional note such as their course and roll number.
2. The E-Cell sees the request with that note and can **Accept and verify**, **Ask a question** (the founder replies from Your E-Cell), or **Decline**.
3. Accepting verifies the startup: investors see "Verified by …" on its profile, and it gets +15 readiness.

Codes starting with `DEMO` are kept for the demo accounts. Ten wrong codes in 15 minutes pause code lookups for that founder.

## How matching works

Every founder–investor pair gets a score out of 100:

| Part | Points | What counts |
|---|---|---|
| Sector and focus | 30 | Main sector 18 (another sector 12); focus areas overlap 12 |
| Stage and traction | 20 | Stage 12 (next-door stage 5); traction at or past the investor's least 8 |
| Cheque | 20 | The ask sits in the investor's cheque range (close by: 8) |
| Model and customers | 10 | Who pays and how the startup makes money |
| Help and place | 10 | Help the founder wants that the investor offers; city |
| Trust | 10 | Readiness, E-Cell verified, DPIIT checked |

65 and above is a match (80+ a strong fit), 50–64 a near-miss with the reason. Investors can mark parts of their thesis as **dealbreakers**, which hide startups outside them. Venova also **learns from passes**: an investor who keeps passing "too early" or "outside my sectors" sees fewer of those. Founders add their detail with taps only. Investors can **fill their thesis from their website** (or pasted text): Venova reads the public pages with AI through Vercel AI Gateway, falls back to keyword reading, never fetches private or internal addresses, and the investor checks everything before it counts.

## Introductions, trust and answers

- **E-Cell introductions.** A verified founder can ask their E-Cell to introduce them to an investor (up to 3 asks waiting at once). The E-Cell introduces with a note of its own, or says "not now" with a reason. E-Cells can also introduce a verified startup on their own from **Introductions**, where each startup's best-fitting investors are listed. An E-Cell makes up to 10 intros a week. Intros reach the top of the investor's requests and do not use the founder's weekly requests.
- **How founders reach an investor.** Investors choose "Direct requests and intros" with a weekly number (1–30, default 10), or "E-Cell intros only". Founders see this, and the investor's reply rate, on every card.
- **Checks.** Founders add their DPIIT number; their E-Cell checks it on Startup India's certificate page and marks it, and investors see a DPIIT badge. Investors verify a work email and E-Cells an institute email with a 6-digit code (personal addresses like Gmail are refused); others see the verified domain.
- **Scam guards.** Every chat says that investors on Venova never charge founders. Messages that ask for a fee, deposit, UPI ID or bank details carry a warning. **Report** closes the conversation for both sides and emails the grievance officer.
- **Every request ends.** Investors accept, or pass with a reason, within 14 days. Silent requests close by themselves, both sides are told, and the closure counts against the investor's reply rate. An E-Cell intro can reopen a closed request.

## Security

- Passwords are stored only as bcrypt hashes. Each log-in is a row in the `sessions` table and a signed, HTTP-only, secure cookie that expires after 30 days. Logging out ends the session on the server, so a copied cookie stops working; changing a password logs out every other device.
- Every change goes through `/api/action`, which checks the logged-in user owns what they touch. Database queries are parameterised, and editable fields come from fixed lists.
- Requests that change data must be JSON from this site's own pages, so other sites cannot submit them for a logged-in user.
- Limits: 10 failed log-ins per email and 30 per network in 15 minutes; 20 sign-ups per network an hour; 120 actions per user a minute (per visitor on demo accounts); 60 dashboard reads per user a minute; 8 email codes per user a day. Request bodies over 64 KB (16 KB for log-in and sign-up) are refused.
- Limited actions (weekly requests, investor caps, intro asks, E-Cell intros) take a short lock in the `locks` table, so requests sent at the same moment cannot all pass one check.
- E-Cell team links carry a secret token, not the E-Cell's id, and only work for emails the admin invited.
- The website reader only fetches public addresses, checks the address again at the moment it connects (so DNS tricks cannot point it inside the network), reads at most 400 KB of a page in one pass, and gives up on a site after 20 seconds.
- `tools/attack.mjs` is the attack suite: run it against a local copy (`node tools/attack.mjs http://localhost:3000`), never against the live site. In December 2026 it ran 44 attacks and none got through.
- Browser rules (Content-Security-Policy, HSTS, no framing) stop other sites' scripts from running here or embedding the site.
- Secrets (`DATABASE_URL`, `AUTH_SECRET`, `SMTP_*`) live only in Vercel's environment settings, never in the code. The repository can be public.

## Demo accounts

The log-in and sign-up screens offer a founder, investor and E-Cell demo. Demo accounts are shared by every visitor, reset at most once an hour, and live in their own sandbox: demo users never see or contact real users, and real users never see demo data.

## How the code is laid out

- `app/` pages and API routes. `app/api/action` handles every change a signed-in user makes; `app/api/state` returns everything one user's dashboard needs.
- `lib/` server code: database (`db.js`, `schema.js`), sessions and passwords (`auth.js`), matching and readiness rules (`logic.js`), every action with its permission checks (`actions.js`), dashboard data per role (`state.js`), sign-up (`signup.js`) and the demo sandbox (`demo.js`).
- `components/AppFrame.js` loads a dashboard, refreshes it every 10 seconds and when the tab comes back into view, and sends actions.
- `components/compiled/` the landing page and the three dashboards. **These files are generated. Do not edit them by hand.**

## Changing the design

House style for small text: no caps label above a headline and no label stacked over a number. `design/vx.py` has the pieces to use instead: `say()` (a greeting written as one short note, date included), `ledger()` (name, dotted leader, figure), `runin()` (the label opens its sentence) and `opener()` (a section heading that finishes its own thought). Use commas, not middle dots, between details, and no arrows on buttons.

The pages are written as design files and compiled to React:

- `design/app_founder.py`, `design/app_investor.py`, `design/app_ecell.py` generate the dashboards into `design/out/`. Shared pieces (sidebar, phone menu, settings cards, styles) are in `design/vx.py`.
- `design/landing_patch.py` turns the landing design in `design/landing/src/` into the live landing page. It runs `design/landing_mobile.py`, which builds the phone version of the shell journey: on phones and portrait tablets the camera turns a quarter so each chamber stands upright, every chamber has a phone layout with the same content and controls, and sign-up opens in a full-screen sheet.
- `tools/dc2react.mjs` compiles each design file into a component.

After changing any of them, rebuild everything with:

```bash
npm run compile:designs
```

(It needs Python 3.)

## Things to know

- Venova sends no emails. Forgotten passwords are reset by writing to venova.org@gmail.com; E-Cell invites for investors and teammates work through links.
- Founders can send 3 requests a week (the week starts Monday, India time). Investors choose how many new conversations they take a month.
- The Terms of Use and Privacy Policy are at `/terms` and `/privacy`. Have a lawyer read them before a public launch.

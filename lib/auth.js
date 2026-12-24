import { SignJWT, jwtVerify } from 'jose';
import bcrypt from 'bcryptjs';
import { cookies } from 'next/headers';
import { randomBytes } from 'node:crypto';
import { one, q } from './db';

const COOKIE = 'venova_session';
const DAYS = 30;

function secret() {
  const s = process.env.AUTH_SECRET;
  if (!s || s.length < 32) {
    if (process.env.VERCEL || process.env.REQUIRE_AUTH_SECRET) throw new Error('AUTH_SECRET must be set (32+ characters)');
    return new TextEncoder().encode('local-development-secret-do-not-use-in-production!!');
  }
  return new TextEncoder().encode(s);
}

export async function hashPassword(pw) {
  return bcrypt.hash(pw, 10);
}

export async function checkPassword(pw, hash) {
  return bcrypt.compare(pw, hash);
}

// Spends the same time as a real check, so a log-in does not reveal whether an email has an account.
let dummyHash = null;
export async function fakePasswordCheck(pw) {
  if (!dummyHash) dummyHash = await bcrypt.hash('venova-timing-guard', 10);
  await bcrypt.compare(String(pw || ''), dummyHash);
}

// Passwords that are guessed first in any attack.
const COMMON = new Set(['password', 'password1', 'password123', '12345678', '123456789', '1234567890', 'qwerty123', 'qwertyuiop',
  'iloveyou', 'abcd1234', 'admin123', 'welcome1', 'india123', 'letmein1', '11111111', '00000000', 'venova123', 'startup123']);
export function weakPassword(pw) {
  const p = String(pw || '');
  if (p.length < 8) return 'Use at least 8 characters for your password.';
  if (p.length > 200) return 'That password is too long.';
  if (COMMON.has(p.toLowerCase()) || /^(.)\1+$/.test(p)) return 'That password is too easy to guess. Try a short phrase instead.';
  return '';
}

// The visitor's address as Vercel reports it, used only to count attempts.
export function clientIp(req) {
  // Vercel sets these itself and overwrites anything a visitor sends, so they cannot be faked
  const ip = req.headers.get('x-vercel-forwarded-for') || req.headers.get('x-real-ip') || String(req.headers.get('x-forwarded-for') || '').split(',')[0];
  return (ip || 'local').trim().slice(0, 64);
}

// Simple counters in the database, so limits hold across every server instance.
// Reads a JSON request body, refusing anything over `max` bytes before it is all in memory.
// Returns null when too big, {} when it is not a JSON object.
export async function readJson(req, max = 64 * 1024) {
  if (Number(req.headers.get('content-length') || 0) > max) return null;
  if (!req.body) return {};
  const reader = req.body.getReader();
  const parts = []; let size = 0;
  while (true) {
    const { done, value } = await reader.read();
    if (done) break;
    size += value.length;
    if (size > max) { try { await reader.cancel(); } catch (e) {} return null; }
    parts.push(Buffer.from(value));
  }
  try {
    const v = JSON.parse(Buffer.concat(parts).toString('utf8'));
    return v && typeof v === 'object' && !Array.isArray(v) ? v : {};
  } catch (e) { return {}; }
}

// A cheap in-memory counter for frequent reads (no database write per request). It is per server
// instance, which is enough to stop one client hammering the site.
const MEM = new Map();
export function memLimit(key, max, ms) {
  const now = Date.now();
  let e = MEM.get(key);
  if (!e || now - e.t > ms) { e = { t: now, n: 0 }; MEM.set(key, e); }
  e.n += 1;
  if (MEM.size > 5000) { for (const [k, v] of MEM) if (now - v.t > ms) MEM.delete(k); if (MEM.size > 20000) MEM.clear(); }
  return e.n > max;
}

export async function hitCount(key, seconds) {
  const r = await one('select count(*)::int as n from rate_hits where key = $1 and at > $2', [key, new Date(Date.now() - seconds * 1000)]);
  return r ? r.n : 0;
}
export async function addHit(key) {
  await q('insert into rate_hits (key) values ($1)', [key]);
  if (Math.random() < 0.02) await q("delete from rate_hits where at < now() - interval '2 days'");
}
export async function overLimit(key, max, seconds) {
  if ((await hitCount(key, seconds)) >= max) return true;
  await addHit(key);
  return false;
}

export async function createSession(user) {
  // Each log-in is a row in sessions, so logging out (or a password change) really ends it on the server,
  // and a copied cookie stops working too.
  const sid = randomBytes(18).toString('base64url');
  await q('insert into sessions (id, user_id) values ($1, $2)', [sid, user.id]);
  if (Math.random() < 0.05) await q("delete from sessions where created_at < now() - interval '" + (DAYS + 1) + " days' or revoked_at < now() - interval '1 day'");
  const token = await new SignJWT({ sub: user.id, role: user.role, sv: user.session_version || 1, sid })
    .setProtectedHeader({ alg: 'HS256' })
    .setIssuedAt()
    .setExpirationTime(DAYS + 'd')
    .sign(secret());
  const jar = await cookies();
  jar.set(COOKIE, token, {
    httpOnly: true,
    sameSite: 'lax',
    secure: process.env.NODE_ENV === 'production' && !process.env.INSECURE_COOKIES,
    path: '/',
    maxAge: 60 * 60 * 24 * DAYS
  });
}

export async function clearSession() {
  const jar = await cookies();
  const c = jar.get(COOKIE);
  if (c) {
    try {
      const { payload } = await jwtVerify(c.value, secret(), { algorithms: ['HS256'] });
      if (payload.sid) await q('update sessions set revoked_at = now() where id = $1 and user_id = $2', [String(payload.sid), String(payload.sub)]);
    } catch (e) { /* already invalid */ }
  }
  jar.delete(COOKIE);
}

export async function sessionUser() {
  const jar = await cookies();
  const c = jar.get(COOKIE);
  if (!c) return null;
  try {
    const { payload } = await jwtVerify(c.value, secret(), { algorithms: ['HS256'] });
    if (typeof payload.sid !== 'string' || typeof payload.sub !== 'string') return null;
    const u = await one(`select u.id, u.role, u.email, u.name, u.is_demo, u.session_version from sessions s join users u on u.id = s.user_id
      where s.id = $1 and s.user_id = $2 and s.revoked_at is null`, [payload.sid, payload.sub]);
    if (!u || u.session_version !== payload.sv) return null;
    return u;
  } catch (e) {
    return null;
  }
}

// Requests that change data must come from this site's own pages: JSON only (a plain HTML form on another
// site cannot send it), not marked cross-site by the browser, and from our own origin when one is given.
export function sameOrigin(req) {
  if (req.method === 'POST' && !String(req.headers.get('content-type') || '').toLowerCase().startsWith('application/json')) return false;
  const site = req.headers.get('sec-fetch-site');
  if (site && site !== 'same-origin' && site !== 'none') return false;
  const origin = req.headers.get('origin');
  if (!origin) return true;
  try {
    const host = req.headers.get('x-forwarded-host') || req.headers.get('host');
    return new URL(origin).host === host;
  } catch (e) {
    return false;
  }
}

// At most 10 failed log-ins per email in 15 minutes.
export async function tooManyAttempts(email) {
  const r = await one("select count(*)::int as n from login_attempts where email = $1 and at > now() - interval '15 minutes'", [email]);
  return (r ? r.n : 0) >= 10;
}

export async function noteFailedAttempt(email) {
  await q('insert into login_attempts (email) values ($1)', [email]);
  await q("delete from login_attempts where at < now() - interval '1 day'");
}

export function json(data, status = 200) {
  return Response.json(data, { status, headers: { 'Cache-Control': 'no-store' } });
}

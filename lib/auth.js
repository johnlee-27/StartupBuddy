import { SignJWT, jwtVerify } from 'jose';
import bcrypt from 'bcryptjs';
import { cookies } from 'next/headers';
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

export async function createSession(user) {
  const token = await new SignJWT({ sub: user.id, role: user.role, sv: user.session_version || 1 })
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
  jar.delete(COOKIE);
}

export async function sessionUser() {
  const jar = await cookies();
  const c = jar.get(COOKIE);
  if (!c) return null;
  try {
    const { payload } = await jwtVerify(c.value, secret());
    const u = await one('select id, role, email, name, is_demo, session_version from users where id = $1', [payload.sub]);
    if (!u || u.session_version !== payload.sv) return null;
    return u;
  } catch (e) {
    return null;
  }
}

// Requests that change data must come from this site.
export function sameOrigin(req) {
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

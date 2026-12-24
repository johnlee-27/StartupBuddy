import { one } from '@/lib/db';
import { createSession, checkPassword, fakePasswordCheck, sameOrigin, json, tooManyAttempts, noteFailedAttempt, clientIp, hitCount, addHit } from '@/lib/auth';
import { readJson } from '@/lib/auth';
import { cleanEmail } from '@/lib/logic';

const LABEL = { founder: 'a founder', investor: 'an investor', hub: 'an E-Cell or incubator' };

export async function POST(req) {
  if (!sameOrigin(req)) return json({ error: 'Not allowed.' }, 403);
  const body = await readJson(req, 16 * 1024);
  if (!body) return json({ error: 'That request is too large.' }, 413);
  const email = cleanEmail(body.email);
  const role = body.role === 'institution' ? 'hub' : body.role;
  if (!email || !body.password) return json({ error: 'Add your email and password.' }, 400);
  const ipKey = 'login-ip:' + clientIp(req);
  if (await tooManyAttempts(email) || (await hitCount(ipKey, 900)) >= 30) return json({ error: 'Too many tries. Wait 15 minutes and try again.' }, 429);
  const u = await one('select id, role, email, name, is_demo, session_version, password_hash from users where email = $1 and is_demo = false', [email]);
  if (!u) await fakePasswordCheck(body.password);
  if (!u || !(await checkPassword(String(body.password).slice(0, 200), u.password_hash))) {
    await noteFailedAttempt(email);
    await addHit(ipKey);
    return json({ error: 'That email and password do not match.' }, 401);
  }
  if (role && u.role !== role) {
    return json({ error: 'This email is registered as ' + LABEL[u.role] + '. Switch to that tab to log in.', role: u.role }, 400);
  }
  await createSession(u);
  return json({ ok: true, role: u.role, to: '/' + (u.role === 'hub' ? 'hub' : u.role) });
}

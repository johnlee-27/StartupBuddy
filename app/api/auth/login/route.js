import { one } from '@/lib/db';
import { createSession, checkPassword, sameOrigin, json, tooManyAttempts, noteFailedAttempt } from '@/lib/auth';
import { cleanEmail } from '@/lib/logic';

const LABEL = { founder: 'a founder', investor: 'an investor', hub: 'an E-Cell or incubator' };

export async function POST(req) {
  if (!sameOrigin(req)) return json({ error: 'Not allowed.' }, 403);
  const body = await req.json().catch(() => ({}));
  const email = cleanEmail(body.email);
  const role = body.role === 'institution' ? 'hub' : body.role;
  if (!email || !body.password) return json({ error: 'Add your email and password.' }, 400);
  if (await tooManyAttempts(email)) return json({ error: 'Too many tries. Wait 15 minutes and try again.' }, 429);
  const u = await one('select id, role, email, name, is_demo, session_version, password_hash from users where email = $1 and is_demo = false', [email]);
  if (!u || !(await checkPassword(String(body.password), u.password_hash))) {
    await noteFailedAttempt(email);
    return json({ error: 'That email and password do not match.' }, 401);
  }
  if (role && u.role !== role) {
    return json({ error: 'This email is registered as ' + LABEL[u.role] + '. Switch to that tab to log in.', role: u.role }, 400);
  }
  await createSession(u);
  return json({ ok: true, role: u.role, to: '/' + (u.role === 'hub' ? 'hub' : u.role) });
}

import { signUp } from '@/lib/signup';
import { createSession, sameOrigin, json, overLimit, clientIp } from '@/lib/auth';
import { readJson } from '@/lib/auth';

export async function POST(req) {
  if (!sameOrigin(req)) return json({ error: 'Not allowed.' }, 403);
  const body = await readJson(req, 16 * 1024);
  if (!body) return json({ error: 'That request is too large.' }, 413);
  if (await overLimit('signup-ip:' + clientIp(req), 20, 3600)) return json({ error: 'Too many new accounts from this network. Try again in an hour.' }, 429);
  const u = await signUp(body);
  if (u.error) return json({ error: u.error }, 400);
  await createSession(u);
  return json({ ok: true, role: u.role, to: '/' + (u.role === 'hub' ? 'hub' : u.role) });
}

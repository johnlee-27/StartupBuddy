import { readJson, createSession, sameOrigin, json, overLimit, clientIp } from '@/lib/auth';
import { demoUser } from '@/lib/demo';

export async function POST(req) {
  if (!sameOrigin(req)) return json({ error: 'Not allowed.' }, 403);
  const body = await readJson(req, 16 * 1024);
  if (!body) return json({ error: 'That request is too large.' }, 413);
  const role = body.role === 'institution' ? 'hub' : body.role;
  if (!['founder', 'investor', 'hub'].includes(role)) return json({ error: 'Unknown demo.' }, 400);
  if (await overLimit('demo-ip:' + clientIp(req), 60, 3600)) return json({ error: 'Too many demo log-ins from this network. Try again later.' }, 429);
  const u = await demoUser(role);
  await createSession(u);
  return json({ ok: true, role: u.role, to: '/' + (u.role === 'hub' ? 'hub' : u.role) });
}

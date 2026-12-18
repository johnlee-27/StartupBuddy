import { createSession, sameOrigin, json } from '@/lib/auth';
import { demoUser } from '@/lib/demo';

export async function POST(req) {
  if (!sameOrigin(req)) return json({ error: 'Not allowed.' }, 403);
  const body = await req.json().catch(() => ({}));
  const role = body.role === 'institution' ? 'hub' : body.role;
  if (!['founder', 'investor', 'hub'].includes(role)) return json({ error: 'Unknown demo.' }, 400);
  const u = await demoUser(role);
  await createSession(u);
  return json({ ok: true, role: u.role, to: '/' + (u.role === 'hub' ? 'hub' : u.role) });
}

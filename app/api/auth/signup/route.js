import { signUp } from '@/lib/signup';
import { createSession, sameOrigin, json } from '@/lib/auth';

export async function POST(req) {
  if (!sameOrigin(req)) return json({ error: 'Not allowed.' }, 403);
  const body = await req.json().catch(() => ({}));
  const u = await signUp(body);
  if (u.error) return json({ error: u.error }, 400);
  await createSession(u);
  return json({ ok: true, role: u.role, to: '/' + (u.role === 'hub' ? 'hub' : u.role) });
}

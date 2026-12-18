import { clearSession, sameOrigin, json } from '@/lib/auth';

export async function POST(req) {
  if (!sameOrigin(req)) return json({ error: 'Not allowed.' }, 403);
  await clearSession();
  return json({ ok: true });
}

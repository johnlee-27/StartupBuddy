import { sessionUser, sameOrigin, json, overLimit } from '@/lib/auth';
import { runAction } from '@/lib/actions';
import { stateFor } from '@/lib/state';
import { one } from '@/lib/db';

export async function POST(req) {
  if (!sameOrigin(req)) return json({ error: 'Not allowed.' }, 403);
  const u = await sessionUser();
  if (!u) return json({ error: 'Your session ended. Please log in again.' }, 401);
  if (await overLimit('act:' + u.id, 120, 60)) return json({ error: 'That was a lot at once. Wait a minute and try again.' }, 429);
  const body = await req.json().catch(() => ({}));
  const r = await runAction(u, body);
  if (r.deleted) return json({ ok: true, deleted: true });
  const fresh = await one('select id, role, email, name, is_demo, session_version from users where id = $1', [u.id]);
  return json(Object.assign(r, { state: fresh ? await stateFor(fresh) : null }), r.ok ? 200 : 400);
}

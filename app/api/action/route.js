import { sessionUser, sameOrigin, json, overLimit, clientIp, readJson } from '@/lib/auth';
import { runAction, lockKeys } from '@/lib/actions';
import { stateFor } from '@/lib/state';
import { one, withLocks } from '@/lib/db';

export async function POST(req) {
  if (!sameOrigin(req)) return json({ error: 'Not allowed.' }, 403);
  const u = await sessionUser();
  if (!u) return json({ error: 'Your session ended. Please log in again.' }, 401);
  // demo accounts are shared, so each visitor gets their own allowance
  const who = u.is_demo ? u.id + ':' + clientIp(req) : u.id;
  if (await overLimit('act:' + who, 120, 60)) return json({ error: 'That was a lot at once. Wait a minute and try again.' }, 429);
  const body = await readJson(req, 64 * 1024);
  if (!body) return json({ error: 'That request is too large.' }, 413);
  const run = await withLocks(await lockKeys(u, body), () => runAction(u, body));
  if (run.busy) return json({ error: 'Still working on your last step. Try again in a moment.' }, 429);
  const r = run.value;
  if (r.deleted) return json({ ok: true, deleted: true });
  const fresh = await one('select id, role, email, name, is_demo, session_version from users where id = $1', [u.id]);
  return json(Object.assign(r, { state: fresh ? await stateFor(fresh) : null }), r.ok ? 200 : 400);
}

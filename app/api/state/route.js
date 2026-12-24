import { sessionUser, json, memLimit, clientIp } from '@/lib/auth';
import { stateFor } from '@/lib/state';

export async function GET(req) {
  const u = await sessionUser();
  if (!u) return json({ error: 'Not signed in.' }, 401);
  // the app reads every 10 seconds; 60 a minute leaves room for several tabs
  if (memLimit('state:' + u.id + (u.is_demo ? ':' + clientIp(req) : ''), 60, 60000)) return json({ error: 'Too many reads. Wait a minute.' }, 429);
  return json(await stateFor(u));
}

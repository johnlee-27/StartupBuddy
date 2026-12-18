import { sessionUser, json } from '@/lib/auth';
import { stateFor } from '@/lib/state';

export async function GET() {
  const u = await sessionUser();
  if (!u) return json({ error: 'Not signed in.' }, 401);
  return json(await stateFor(u));
}

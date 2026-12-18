import { sessionUser, json } from '@/lib/auth';

export async function GET() {
  const u = await sessionUser();
  if (!u) return json({ user: null });
  return json({ user: { name: u.name, role: u.role, demo: u.is_demo, to: '/' + (u.role === 'hub' ? 'hub' : u.role) } });
}

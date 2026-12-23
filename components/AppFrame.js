'use client';
import { useCallback, useEffect, useRef, useState } from 'react';
import dynamic from 'next/dynamic';

const APPS = {
  founder: dynamic(() => import('./compiled/FounderApp'), { ssr: false }),
  investor: dynamic(() => import('./compiled/InvestorApp'), { ssr: false }),
  hub: dynamic(() => import('./compiled/HubApp'), { ssr: false })
};

const home = (role) => '/' + role;

function Loading() {
  return (
    <div style={{ minHeight: '100vh', display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 12, background: 'var(--vx-boot, #FBF6EC)', color: '#6B5A43', fontSize: 15 }}>
      <span aria-hidden="true" style={{ width: 22, height: 22, borderRadius: '50%', background: 'radial-gradient(circle at 36% 34%, #FFF3C4 0%, #F6C453 45%, #E9800E 100%)' }} />
      Opening Venova…
    </div>
  );
}

// Loads one person's data, keeps it fresh, and hands the app an act() for changes.
export default function AppFrame({ role }) {
  const [data, setData] = useState(null);
  const [theme, setTheme] = useState(null);
  const busy = useRef(false);

  const load = useCallback(async () => {
    if (busy.current) return;
    try {
      const r = await fetch('/api/state', { cache: 'no-store' });
      if (r.status === 401) { window.location.replace('/login?next=' + encodeURIComponent(home(role))); return; }
      const j = await r.json();
      if (j.role && j.role !== role) { window.location.replace(home(j.role)); return; }
      setData(j);
    } catch (e) { /* offline: keep what we have */ }
  }, [role]);

  useEffect(() => {
    let t = 'light';
    try {
      t = localStorage.getItem('venova-theme') || (window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light');
    } catch (e) {}
    setTheme(t);
    load();
    const tick = setInterval(() => { if (document.visibilityState === 'visible') load(); }, 10000);
    const onVis = () => { if (document.visibilityState === 'visible') load(); };
    document.addEventListener('visibilitychange', onVis);
    return () => { clearInterval(tick); document.removeEventListener('visibilitychange', onVis); };
  }, [load]);

  const act = useCallback(async (payload) => {
    busy.current = true;
    try {
      const r = await fetch('/api/action', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload) });
      const j = await r.json().catch(() => ({}));
      if (r.status === 401) { window.location.replace('/login'); return { ok: false, error: j.error }; }
      if (j.state) setData(j.state);
      return j;
    } catch (e) {
      return { ok: false, error: 'Could not reach Venova. Check your connection and try again.' };
    } finally {
      busy.current = false;
    }
  }, []);

  const logout = useCallback(async () => {
    try { await fetch('/api/auth/logout', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: '{}' }); } catch (e) {}
    window.location.replace('/');
  }, []);

  const App = APPS[role];
  if (!data || !theme) return <Loading />;
  return <App data={data} act={act} logout={logout} initialTheme={theme} />;
}

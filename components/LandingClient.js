'use client';
import { useEffect, useState } from 'react';
import dynamic from 'next/dynamic';

const Landing = dynamic(() => import('./compiled/Landing'), { ssr: false, loading: () => <div style={{ minHeight: '100vh', background: '#FFFDF8' }} /> });

export default function LandingClient() {
  const [session, setSession] = useState(null);
  useEffect(() => {
    fetch('/api/me', { cache: 'no-store' }).then((r) => r.json()).then((j) => setSession(j.user || null)).catch(() => {});
  }, []);
  return <Landing session={session} />;
}

'use client';
import { useEffect, useState } from 'react';

const ROLES = [
  { id: 'founder', label: 'Founder', field: 'Startup name', ph: 'What your startup is called', need: true },
  { id: 'investor', label: 'Investor', field: 'LinkedIn profile (optional)', ph: 'linkedin.com/in/your-name', need: false },
  { id: 'hub', label: 'E-Cell or incubator', field: 'E-Cell or incubator name', ph: 'For example, the E-Cell at your college', need: true }
];
const C = { ink: '#2E2315', sub: '#6B5A43', line: '#D9C7A8', panel: '#FFFDF8', soft: '#F6EFE3', acc: '#F2A33A', accInk: '#B35A00' };
const serif = { fontFamily: 'Fraunces, Georgia, serif', fontWeight: 600, fontVariationSettings: "'SOFT' 100" };
const input = { minHeight: 46, padding: '0 14px', border: `1.5px solid #9C8A6B`, borderRadius: 12, background: C.panel, color: C.ink, font: 'inherit', fontSize: 15 };
const pill = (on) => ({ minHeight: 42, padding: '0 14px', borderRadius: 999, border: `1.5px solid ${on ? C.accInk : C.line}`, background: on ? C.acc : C.panel, color: C.ink, font: 'inherit', fontWeight: 600, fontSize: 14, cursor: 'pointer' });

export default function AuthCard({ mode: initialMode }) {
  const [mode, setMode] = useState(initialMode);
  const [role, setRole] = useState('founder');
  const [params, setParams] = useState({});
  const [note, setNote] = useState(null);
  const [busy, setBusy] = useState(false);

  useEffect(() => {
    const p = new URLSearchParams(window.location.search);
    const r = p.get('role');
    if (r && ROLES.some((x) => x.id === r)) setRole(r);
    setParams({ hub: p.get('hub') || '', team: p.get('team') || '', next: p.get('next') || '', code: (p.get('code') || '').toUpperCase().replace(/[^A-Z0-9]/g, '').slice(0, 12) });
    if (p.get('code')) setRole('founder');
    fetch('/api/me', { cache: 'no-store' }).then((x) => x.json()).then((j) => { if (j.user && !p.get('team') && !p.get('hub') && !p.get('code')) window.location.replace(j.user.to); }).catch(() => {});
  }, []);

  const cur = ROLES.find((r) => r.id === role);
  const post = (url, body) => fetch(url, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) }).then((r) => r.json().catch(() => ({})));
  const go = (to) => { const n = params.next; window.location.href = n && n.startsWith('/') && !n.startsWith('//') && n.slice(1).split('/')[0] === to.slice(1) ? n : to; };

  async function submit(e) {
    e.preventDefault();
    if (busy) return;
    const fd = new FormData(e.currentTarget);
    const body = { role, email: fd.get('email'), password: fd.get('password') };
    if (mode === 'signup') Object.assign(body, { name: fd.get('name'), org: fd.get('org'), agree: !!fd.get('agree'), hub: params.hub, team: params.team, code: role === 'founder' ? (fd.get('code') || '') : '' });
    setBusy(true);
    setNote({ text: mode === 'signup' ? 'Creating your account…' : 'Logging you in…' });
    try {
      const j = await post(mode === 'signup' ? '/api/auth/signup' : '/api/auth/login', body);
      if (j.ok) { setNote({ text: 'Opening your dashboard…' }); go(j.to); return; }
      if (j.role) setRole(j.role);
      setNote({ text: j.error || 'Something went wrong. Please try again.', bad: true });
    } catch (err) {
      setNote({ text: 'Could not reach Venova. Check your connection and try again.', bad: true });
    }
    setBusy(false);
  }

  async function demo(r) {
    setNote({ text: 'Opening the demo…' });
    const j = await post('/api/auth/demo', { role: r }).catch(() => ({}));
    if (j.ok) window.location.href = j.to; else setNote({ text: j.error || 'The demo is not available right now.', bad: true });
  }

  const label = { display: 'flex', flexDirection: 'column', gap: 6, fontSize: 14, fontWeight: 600 };
  const joining = params.team ? 'You are joining a team on Venova. Use the email your admin added.' : params.code ? 'Your E-Cell or incubator shared their code. Sign up and your request to join them is sent.' : params.hub ? 'Your E-Cell or incubator invited you. Sign up and you are linked to them.' : '';

  return (
    <main style={{ minHeight: '100vh', background: `radial-gradient(ellipse at 70% 10%, rgba(246,196,83,.28), rgba(246,196,83,0) 55%), ${C.panel}`, color: C.ink, padding: '28px 18px 60px', fontFamily: "'Plus Jakarta Sans', system-ui, sans-serif" }}>
      <a href="/" style={{ display: 'inline-flex', alignItems: 'center', gap: 10, color: C.ink, textDecoration: 'none', maxWidth: 1100, width: '100%' }}>
        <span aria-hidden="true" style={{ width: 26, height: 26, borderRadius: '50%', background: 'radial-gradient(circle at 36% 34%, #FFF3C4 0%, #F6C453 45%, #E9800E 100%)' }} />
        <span style={{ ...serif, fontSize: 22 }}>Venova</span>
      </a>
      <div style={{ maxWidth: 480, margin: '36px auto 0' }}>
        <h1 style={{ ...serif, fontSize: 'clamp(30px, 7vw, 40px)', lineHeight: 1.08, letterSpacing: '-0.02em', margin: '0 0 10px' }}>{mode === 'signup' ? 'Start your profile.' : 'Welcome back.'}</h1>
        <p style={{ margin: '0 0 24px', fontSize: 16, lineHeight: 1.6, color: C.sub }}>{joining || (mode === 'signup' ? 'Free for founders and investors. E-Cells and incubators verify the founders they know.' : 'Log in to your founder, investor or E-Cell account.')}</p>
        <div style={{ background: C.panel, border: '1px solid #EFE6B8', borderRadius: 24, padding: 'clamp(20px, 5vw, 32px)', boxShadow: '0 30px 60px -36px rgba(46,35,21,0.3)' }}>
          <div style={{ display: 'flex', background: C.soft, borderRadius: 999, padding: 4, gap: 4, marginBottom: 22 }}>
            {['signup', 'login'].map((m) => (
              <button key={m} type="button" aria-pressed={mode === m} onClick={() => { setMode(m); setNote(null); }} style={{ flex: 1, minHeight: 44, border: 0, borderRadius: 999, background: mode === m ? C.panel : 'transparent', color: C.ink, font: 'inherit', fontWeight: 600, fontSize: 15, cursor: 'pointer' }}>{m === 'signup' ? 'Sign up' : 'Log in'}</button>
            ))}
          </div>
          <form onSubmit={submit} style={{ display: 'flex', flexDirection: 'column', gap: 16 }}>
            {!params.team && (
              <div role="group" aria-label={mode === 'signup' ? 'I am joining as' : 'I am logging in as'}>
                <p style={{ margin: '0 0 8px', fontSize: 14, fontWeight: 600 }}>{mode === 'signup' ? "I'm joining as" : "I'm logging in as"}</p>
                <div style={{ display: 'flex', flexWrap: 'wrap', gap: 8 }}>
                  {ROLES.map((r) => <button key={r.id} type="button" aria-pressed={r.id === role} onClick={() => { setRole(r.id); setNote(null); }} style={pill(r.id === role)}>{r.label}</button>)}
                </div>
              </div>
            )}
            {mode === 'signup' && <label style={label}>Full name<input name="name" type="text" autoComplete="name" required maxLength={80} style={input} /></label>}
            <label style={label}>Email<input name="email" type="email" autoComplete="email" required maxLength={200} style={input} /></label>
            <label style={label}>Password<input name="password" type="password" autoComplete={mode === 'signup' ? 'new-password' : 'current-password'} required minLength={mode === 'signup' ? 8 : undefined} style={input} /></label>
            {mode === 'signup' && !params.team && <label style={label}>{cur.field}<input name="org" type="text" required={cur.need} maxLength={100} placeholder={cur.ph} style={input} /></label>}
            {mode === 'signup' && role === 'founder' && !params.hub && <label style={label}><span>E-Cell or incubator code <span style={{ fontWeight: 500, color: C.sub }}>(optional)</span></span><input name="code" type="text" maxLength={12} defaultValue={params.code} key={params.code || 'nocode'} autoComplete="off" spellCheck={false} placeholder="From your E-Cell, if you have it" style={{ ...input, textTransform: 'uppercase', letterSpacing: '0.18em', fontWeight: 700 }} /></label>}
            {mode === 'signup' && (
              <label style={{ display: 'flex', alignItems: 'flex-start', gap: 10, fontSize: 14, lineHeight: 1.5, color: C.sub }}>
                <input name="agree" type="checkbox" required style={{ width: 20, height: 20, margin: 0, accentColor: C.accInk, flexShrink: 0 }} />
                <span>I am 18 or older, and I agree to the <a href="/terms" target="_blank" style={{ color: C.ink }}>Terms of Use</a> and <a href="/privacy" target="_blank" style={{ color: C.ink }}>Privacy Policy</a>, and to Venova using my profile to make matches.</span>
              </label>
            )}
            {mode === 'login' && <button type="button" onClick={() => setNote({ text: 'Write to venova.org@gmail.com from the email on your account, and we will help you reset your password.' })} style={{ alignSelf: 'flex-end', border: 0, background: 'transparent', color: C.ink, font: 'inherit', fontSize: 14, fontWeight: 600, textDecoration: 'underline', cursor: 'pointer', padding: '6px 0' }}>Forgot password?</button>}
            <button type="submit" disabled={busy} style={{ minHeight: 48, borderRadius: 999, border: 0, background: C.ink, color: C.panel, font: 'inherit', fontWeight: 600, fontSize: 15, cursor: busy ? 'default' : 'pointer', opacity: busy ? 0.7 : 1 }}>{mode === 'signup' ? 'Create account' : 'Log in'}</button>
          </form>
          {note && <p role="status" style={{ margin: '16px 0 0', padding: '12px 16px', borderRadius: 12, background: note.bad ? '#F6D3C2' : '#F3DC85', fontSize: 14, lineHeight: 1.5 }}>{note.text}</p>}
          {!params.team && !params.hub && (
            <>
              <div style={{ display: 'flex', alignItems: 'center', gap: 12, margin: '22px 0 14px', fontSize: 13, color: C.sub }}><span style={{ flex: 1, height: 1, background: '#E6D9BF' }} />or try a demo account<span style={{ flex: 1, height: 1, background: '#E6D9BF' }} /></div>
              <div style={{ display: 'flex', flexWrap: 'wrap', gap: 8 }}>
                {[['founder', 'Founder demo'], ['investor', 'Investor demo'], ['hub', 'E-Cell demo']].map(([r, t]) => <button key={r} type="button" onClick={() => demo(r)} style={{ ...pill(false), flex: '1 1 120px' }}>{t}</button>)}
              </div>
              <p style={{ margin: '12px 0 0', fontSize: 12.5, lineHeight: 1.5, color: C.sub }}>Demo accounts are shared and reset every hour. They never see real users.</p>
            </>
          )}
        </div>
        <p style={{ margin: '20px 0 0', fontSize: 13, color: C.sub, textAlign: 'center' }}><a href="/terms" style={{ color: C.sub }}>Terms of Use</a>&emsp;<a href="/privacy" style={{ color: C.sub }}>Privacy Policy</a>&emsp;<a href="mailto:venova.org@gmail.com" style={{ color: C.sub }}>venova.org@gmail.com</a></p>
      </div>
    </main>
  );
}

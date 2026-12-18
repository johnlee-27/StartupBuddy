// Shared layout for the Terms of Use and Privacy Policy pages.
export const SITE = {
  name: 'Venova',
  email: 'venova.org@gmail.com',
  grievanceOfficer: 'Swarit Khanang',
  city: 'Mumbai, Maharashtra, India',
  updated: '18 December 2026'
};

const C = { ink: '#2E2315', sub: '#6B5A43', line: '#EADCC2', panel: '#FFFDF8', soft: '#F6EFE3', accInk: '#B35A00' };
const serif = { fontFamily: 'Fraunces, Georgia, serif', fontWeight: 600, fontVariationSettings: "'SOFT' 100" };

export function LegalPage({ title, intro, sections, other }) {
  return (
    <main className="legal" style={{ minHeight: '100vh', background: C.panel, color: C.ink, fontFamily: "'Plus Jakarta Sans', system-ui, sans-serif" }}>
      <style>{`.legal a{color:${C.accInk};text-underline-offset:3px}.legal header a,.legal aside a{color:${C.ink}}.legal a:hover{color:${C.ink}}`}</style>
      <header style={{ borderBottom: `1px solid ${C.line}`, background: C.soft }}>
        <div style={{ maxWidth: 1040, margin: '0 auto', padding: '18px 20px', display: 'flex', alignItems: 'center', justifyContent: 'space-between', gap: 12, flexWrap: 'wrap' }}>
          <a href="/" style={{ display: 'inline-flex', alignItems: 'center', gap: 10, color: C.ink, textDecoration: 'none' }}>
            <span aria-hidden="true" style={{ width: 24, height: 24, borderRadius: '50%', background: 'radial-gradient(circle at 36% 34%, #FFF3C4 0%, #F6C453 45%, #E9800E 100%)' }} />
            <span style={{ ...serif, fontSize: 21 }}>Venova</span>
          </a>
          <nav aria-label="Legal" style={{ display: 'flex', gap: 18, fontSize: 14, fontWeight: 600 }}>
            <a href="/terms" style={{ color: C.ink }}>Terms of Use</a>
            <a href="/privacy" style={{ color: C.ink }}>Privacy Policy</a>
          </nav>
        </div>
      </header>
      <div style={{ maxWidth: 1040, margin: '0 auto', padding: '44px 20px 80px', display: 'flex', flexWrap: 'wrap', gap: '28px 56px', alignItems: 'flex-start' }}>
        <aside style={{ flex: '1 1 220px', maxWidth: 280, position: 'sticky', top: 24 }}>
          <p style={{ margin: '0 0 10px', fontSize: 12, fontWeight: 700, letterSpacing: '0.12em', textTransform: 'uppercase', color: C.sub }}>On this page</p>
          <ol style={{ margin: 0, padding: '0 0 0 18px', fontSize: 14, lineHeight: 1.9, color: C.sub }}>
            {sections.map((s) => <li key={s.id}><a href={'#' + s.id} style={{ color: C.ink, textDecoration: 'none' }}>{s.title}</a></li>)}
          </ol>
        </aside>
        <article style={{ flex: '999 1 520px', minWidth: 0, fontSize: 16, lineHeight: 1.7 }}>
          <h1 style={{ ...serif, fontSize: 'clamp(34px, 6vw, 46px)', lineHeight: 1.08, letterSpacing: '-0.02em', margin: '0 0 8px' }}>{title}</h1>
          <p style={{ margin: '0 0 28px', fontSize: 14, color: C.sub }}>Last updated {SITE.updated}</p>
          <div style={{ padding: '18px 20px', borderRadius: 16, background: C.soft, margin: '0 0 32px' }}>{intro}</div>
          {sections.map((s, i) => (
            <section key={s.id} id={s.id} style={{ scrollMarginTop: 24, margin: '0 0 30px' }}>
              <h2 style={{ ...serif, fontSize: 24, margin: '0 0 10px' }}>{i + 1}. {s.title}</h2>
              {s.body}
            </section>
          ))}
          <p style={{ margin: '40px 0 0', paddingTop: 20, borderTop: `1px solid ${C.line}`, fontSize: 14, color: C.sub }}>
            See also our {other}. Questions: <a href={'mailto:' + SITE.email} style={{ color: C.ink }}>{SITE.email}</a>.
          </p>
        </article>
      </div>
    </main>
  );
}

export const P = ({ children }) => <p style={{ margin: '0 0 12px' }}>{children}</p>;
export const UL = ({ items }) => (
  <ul style={{ margin: '0 0 12px', paddingLeft: 22 }}>
    {items.map((x, i) => <li key={i} style={{ margin: '0 0 6px' }}>{x}</li>)}
  </ul>
);

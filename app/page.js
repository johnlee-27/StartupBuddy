import LandingClient from '@/components/LandingClient';

export default function Home() {
  return (
    <>
      <noscript>
        <main style={{ maxWidth: 720, margin: '0 auto', padding: '48px 20px', lineHeight: 1.6 }}>
          <h1>Venova: where new ventures find the investors who fit</h1>
          <p>Venova matches early-stage founders with investors by sector, stage and cheque size, and E-Cells and incubators verify the founders they know.</p>
          <p><a href="/signup">Sign up</a> · <a href="/login">Log in</a> · <a href="/terms">Terms of Use</a> · <a href="/privacy">Privacy Policy</a> · <a href="mailto:venova.org@gmail.com">venova.org@gmail.com</a></p>
        </main>
      </noscript>
      <LandingClient />
    </>
  );
}

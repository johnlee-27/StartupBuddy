import './globals.css';

export const metadata = {
  metadataBase: new URL(process.env.SITE_URL || 'https://venova.vercel.app'),
  title: { default: 'Venova · Where startups meet the right investors', template: '%s · Venova' },
  description: 'Venova matches early-stage founders with investors who back their sector, stage and cheque size, with E-Cells and incubators vouching for the founders they know.',
  openGraph: {
    title: 'Venova',
    description: 'Founders meet the investors who fit them. E-Cells and incubators vouch for the founders they know.',
    type: 'website'
  },
  icons: { icon: '/icon.svg' }
};

export const viewport = { width: 'device-width', initialScale: 1, themeColor: '#FFFDF8' };

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}

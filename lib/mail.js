// Outgoing email. It switches on once SMTP_USER and SMTP_PASS are set in the
// environment (for Gmail: the address and an app password). Until then every
// send reports that mail is off, and the app says so instead of failing.
export const GRIEVANCE_EMAIL = 'venova.org@gmail.com';

export function mailReady() {
  return !!(process.env.SMTP_USER && process.env.SMTP_PASS);
}

let transport = null;
async function getTransport() {
  if (transport) return transport;
  const nodemailer = (await import('nodemailer')).default;
  const port = Number(process.env.SMTP_PORT || 465);
  transport = nodemailer.createTransport({
    host: process.env.SMTP_HOST || 'smtp.gmail.com',
    port,
    secure: port === 465,
    auth: { user: process.env.SMTP_USER, pass: process.env.SMTP_PASS }
  });
  return transport;
}

export async function sendMail(to, subject, text) {
  if (!mailReady()) return false;
  const t = await getTransport();
  await t.sendMail({ from: `Venova <${process.env.SMTP_USER}>`, to, subject, text });
  return true;
}

// Rules shared by every login: readiness, the match score, limits.

// Sectors. The key is what is stored and matched; the hint helps founders pick.
export const SECTOR_INFO = [
  { k: 'Fintech', hint: 'Payments, lending, insurance, wealth' },
  { k: 'Healthtech', hint: 'Care, diagnostics, medtech, wellness' },
  { k: 'Edtech', hint: 'Learning, skilling, test prep' },
  { k: 'Agritech', hint: 'Farming, farm inputs, rural supply' },
  { k: 'Climate', hint: 'Clean energy, waste, water, carbon' },
  { k: 'Mobility', hint: 'EVs, transport, last-mile travel' },
  { k: 'Consumer', hint: 'Apps and services for everyday life' },
  { k: 'D2C', hint: 'Brands selling straight to buyers' },
  { k: 'SaaS', hint: 'Software that businesses pay for' },
  { k: 'Deeptech', hint: 'AI, robotics, chips, new science' },
  { k: 'Logistics', hint: 'Shipping, warehousing, supply chain' },
  { k: 'Hardware', hint: 'Devices, IoT, manufacturing' },
  { k: 'Biotech', hint: 'Life sciences, pharma, lab research' },
  { k: 'Food', hint: 'Food and drink brands, kitchens' },
  { k: 'Media', hint: 'Content, creators, entertainment' },
  { k: 'Gaming', hint: 'Games and esports' },
  { k: 'Proptech', hint: 'Real estate, construction, housing' },
  { k: 'Travel', hint: 'Travel, hospitality, events' },
  { k: 'Spacetech', hint: 'Satellites, drones, defence' },
  { k: 'Social impact', hint: 'Livelihoods, access, inclusion' }
];
export const SECTORS = SECTOR_INFO.map((x) => x.k);
export const MAX_EXTRA_SECTORS = 2;
export const STAGES = ['Idea', 'Pre-seed', 'Seed', 'Series A'];
export const STAGE_INFO = [
  { k: 'Idea', hint: 'Working on the idea. Nothing launched yet.' },
  { k: 'Pre-seed', hint: 'A prototype or first users, little or no revenue.' },
  { k: 'Seed', hint: 'Product is live, with early revenue or growth.' },
  { k: 'Series A', hint: 'Revenue repeats and you are ready to scale.' }
];
export const CHEQUES = [
  { k: 'a', label: '₹10L–25L', min: 10, max: 25 },
  { k: 'b', label: '₹25L–75L', min: 25, max: 75 },
  { k: 'c', label: '₹75L–2Cr', min: 75, max: 200 },
  { k: 'd', label: 'Above ₹2Cr', min: 200, max: 1e9 }
];
export const GEO = ['Anywhere in India', 'Mumbai', 'Pune', 'Bengaluru', 'Delhi NCR', 'Hyderabad', 'Chennai'];
export const HUB_KINDS = ['E-Cell', 'Incubator', 'Innovation cell', 'Startup club'];
export const INST_TYPES = ['College', 'School', 'University', 'Institute'];
export const REQUESTS_PER_WEEK = 3;

export const READINESS_ITEMS = [
  { k: 'deck', t: 'Pitch deck', pts: 20, d: 'A link to a deck of ten to fifteen slides.', field: 'deck_url' },
  { k: 'traction', t: 'Traction', pts: 20, d: 'Users, customers or revenue, with dates.', field: 'traction' },
  { k: 'team', t: 'Team', pts: 15, d: 'Who the founders are and what each does.', field: 'team' },
  { k: 'ask', t: 'Funding ask', pts: 15, d: 'How much you are raising, in lakh.', field: 'raise_lakh' },
  { k: 'reg', t: 'Registered company', pts: 15, d: 'Turn this on once your company is incorporated.', field: 'registered' },
  { k: 'verified', t: 'Verified by your E-Cell or incubator', pts: 15, d: 'They vouch that you are who you say.', field: 'hub' }
];

export function readinessParts(s) {
  const has = {
    deck: !!(s.deck_url && s.deck_url.trim()),
    traction: !!(s.traction && s.traction.trim()),
    team: !!(s.team && s.team.trim()),
    ask: s.raise_lakh != null && Number(s.raise_lakh) > 0,
    reg: !!s.registered,
    verified: s.verify_status === 'verified'
  };
  let score = 0;
  READINESS_ITEMS.forEach((it) => { if (has[it.k]) score += it.pts; });
  return { has, score };
}

export function readinessWord(score) {
  return score >= 85 ? 'Set' : score >= 65 ? 'Jammy' : score >= 40 ? 'Setting' : 'Raw';
}

export function money(lakh) {
  if (lakh == null || lakh === '') return '';
  const n = Number(lakh);
  if (n >= 100) return '₹' + (Math.round(n / 10) / 10) + 'Cr';
  return '₹' + n + 'L';
}

function chequeFits(thesis, raise) {
  if (raise == null || !(Number(raise) > 0)) return false;
  return (thesis.chq || []).some((k) => {
    const c = CHEQUES.find((x) => x.k === k);
    return c && raise >= c.min && raise <= c.max;
  });
}

export function chequeLabel(thesis) {
  const ks = (thesis.chq || []).map((k) => CHEQUES.find((x) => x.k === k)).filter(Boolean).sort((a, b) => a.min - b.min);
  if (!ks.length) return 'Cheque size not set';
  const lo = ks[0], hi = ks[ks.length - 1];
  if (ks.length === 1) return lo.label;
  return money(lo.min) + '–' + (hi.max > 1e6 ? '2Cr+' : money(hi.max).slice(1));
}

// A startup's extra sectors (up to two), stored as a JSON array.
export function extraSectors(s) {
  let x = s.sectors_extra;
  if (typeof x === 'string') { try { x = JSON.parse(x); } catch (e) { x = []; } }
  return Array.isArray(x) ? x.filter((k) => SECTORS.includes(k) && k !== s.sector).slice(0, MAX_EXTRA_SECTORS) : [];
}

// E-Cell join codes: six characters without look-alikes (no 0/O, 1/I/L).
const CODE_CHARS = 'ABCDEFGHJKMNPQRSTUVWXYZ23456789';
export function newJoinCode() {
  const b = new Uint8Array(6);
  globalThis.crypto.getRandomValues(b);
  return Array.from(b, (x) => CODE_CHARS[x % CODE_CHARS.length]).join('');
}
export function cleanCode(c) {
  return String(c || '').toUpperCase().replace(/[^A-Z0-9]/g, '').slice(0, 12);
}

// The match score: sector 35 (25 for a second sector), stage 25, cheque 25, geography 5, readiness 10.
export function matchScore(startup, inv) {
  const t = inv.thesis || {};
  const secs = t.sec || [];
  const primary = secs.includes(startup.sector);
  const also = !primary && extraSectors(startup).some((x) => secs.includes(x));
  const sec = primary || also;
  const stg = (t.stg || []).includes(startup.stage);
  const chq = chequeFits(t, startup.raise_lakh);
  const geo = (t.geo || []).includes('Anywhere in India') || (t.geo || []).includes(startup.city);
  const ready = readinessParts(startup).score;
  const score = (primary ? 35 : also ? 25 : 0) + (stg ? 25 : 0) + (chq ? 25 : 0) + (geo ? 5 : 0) + Math.round(ready / 10);
  return { score, sec, secAlso: also, stg, chq, geo, ready };
}

export function weekStart(now = new Date()) {
  // Monday 00:00 in India (UTC+05:30)
  const ist = new Date(now.getTime() + 330 * 60000);
  const day = (ist.getUTCDay() + 6) % 7;
  const m = Date.UTC(ist.getUTCFullYear(), ist.getUTCMonth(), ist.getUTCDate() - day);
  return new Date(m - 330 * 60000);
}

export function monthStart(now = new Date()) {
  const ist = new Date(now.getTime() + 330 * 60000);
  return new Date(Date.UTC(ist.getUTCFullYear(), ist.getUTCMonth(), 1) - 330 * 60000);
}

const IST = 'Asia/Kolkata';
export function fmtDate(d, opts) {
  return new Intl.DateTimeFormat('en-IN', Object.assign({ timeZone: IST }, opts)).format(new Date(d));
}

export function ago(d) {
  const s = Math.max(0, (Date.now() - new Date(d).getTime()) / 1000);
  if (s < 90) return 'just now';
  if (s < 3600) return Math.round(s / 60) + ' minutes ago';
  if (s < 86400) return Math.round(s / 3600) + (Math.round(s / 3600) === 1 ? ' hour ago' : ' hours ago');
  if (s < 2 * 86400) return 'yesterday';
  if (s < 7 * 86400) return fmtDate(d, { weekday: 'long' });
  return fmtDate(d, { day: 'numeric', month: 'short' });
}

export function initials(name) {
  return String(name || '?').split(/\s+/).filter(Boolean).map((w) => w[0]).join('').slice(0, 2).toUpperCase();
}

export function cleanEmail(e) {
  return String(e || '').trim().toLowerCase();
}

export function validEmail(e) {
  return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(e) && e.length <= 200;
}

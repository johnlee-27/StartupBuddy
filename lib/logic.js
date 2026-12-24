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
// A request closes by itself after this many days without an answer.
export const REQUEST_DAYS = 14;
// Founders can have this many intro asks waiting with their E-Cell at once.
export const INTRO_ASKS_OPEN = 3;
// An E-Cell can introduce this many startups a week, so an intro stays worth something.
export const HUB_INTROS_PER_WEEK = 10;
// How an investor takes first contact: direct requests and intros, or intros only.
export const CONTACT_PREFS = ['open', 'intros'];
export const WEEKLY_CAP_MAX = 30;

// Free email services cannot prove where someone works or studies.
const FREE_MAIL = /@(gmail|googlemail|yahoo|ymail|rediffmail|hotmail|outlook|live|msn|icloud|me|mac|aol|proton|protonmail|pm|zoho|yandex|mail|gmx|tutanota|hey)\./i;
export const freeMail = (email) => FREE_MAIL.test(String(email || ''));
export const emailDomain = (email) => String(email || '').split('@')[1] || '';

// DPIIT recognition numbers look like DIPP12345. We keep the digits.
export function cleanDpiit(v) {
  const d = String(v || '').toUpperCase().replace(/^\s*D[IP]{1,3}T?\s*/, '').replace(/[^0-9]/g, '');
  return d.slice(0, 9);
}
export const dpiitLabel = (d) => (d ? 'DIPP' + d : '');
export const dpiitLink = (d) => (d ? 'https://www.startupindia.gov.in/content/sih/en/block-chain-recognised-certificate.html?DIPP=DIPP' + d : '');

// How reliably an investor answers: answered = accepted or passed; missed = closed after 14 days.
export function replyStats(rows) {
  const answered = rows.filter((r) => (r.status === 'accepted' || r.status === 'passed') && r.decided_at);
  const missed = rows.filter((r) => r.status === 'expired').length;
  const total = answered.length + missed;
  if (total < 3) return { known: false, text: 'New on Venova', rate: null, days: null };
  const rate = Math.round(answered.length / total * 100);
  const days = answered.map((r) => (new Date(r.decided_at) - new Date(r.created_at)) / 86400000).sort((a, b) => a - b);
  const med = days.length ? days[Math.floor(days.length / 2)] : null;
  const dw = med == null ? '' : med < 1 ? ' · usually within a day' : ' · usually in ' + Math.round(med) + (Math.round(med) === 1 ? ' day' : ' days');
  return { known: true, rate, days: med, text: 'Answers ' + rate + '%' + dw };
}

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
// ---------------------------------------------------------------- matching v2
// Finer detail founders add with a few taps, and investors set on their thesis (or fill from their website).
export const FOCUS = {
  Fintech: ['Payments', 'Lending', 'Insurance', 'Wealth', 'Banking infra', 'Crypto'],
  Healthtech: ['Diagnostics', 'Clinics and care', 'Medical devices', 'Pharmacy', 'Mental health', 'Health records'],
  Edtech: ['School (K-12)', 'Higher education', 'Skills and jobs', 'Test prep', 'Languages', 'Teacher tools'],
  Agritech: ['Farm inputs', 'Precision farming', 'Agri supply chain', 'Agri finance', 'Dairy and livestock'],
  Climate: ['Clean energy', 'Carbon', 'Waste and recycling', 'Water', 'Green materials'],
  Mobility: ['Electric vehicles', 'Rides and rentals', 'Fleet', 'Charging', 'Auto parts'],
  Consumer: ['Social', 'Commerce', 'Beauty and personal care', 'Food and drink', 'Fashion'],
  D2C: ['Beauty', 'Packaged food', 'Apparel', 'Home', 'Wellness'],
  SaaS: ['Sales and marketing', 'HR and payroll', 'Finance tools', 'Developer tools', 'Industry software', 'AI tools'],
  Deeptech: ['AI and ML', 'Robotics', 'Semiconductors', 'Quantum', 'New materials'],
  Logistics: ['Last mile', 'Freight', 'Warehousing', 'Cold chain'],
  Hardware: ['IoT', 'Consumer electronics', 'Industrial machines', 'Drones'],
  Biotech: ['Drug discovery', 'Genomics', 'Agri biotech', 'Lab diagnostics'],
  Food: ['Cloud kitchens', 'Packaged foods', 'Alternative protein', 'Restaurant tech'],
  Media: ['Creators', 'Content', 'Ad tech', 'Regional language'],
  Gaming: ['Casual games', 'Esports', 'Game studios', 'Gaming tools'],
  Proptech: ['Rentals', 'Construction tech', 'Home services', 'Co-living'],
  Travel: ['Booking', 'Experiences', 'Hospitality tech'],
  Spacetech: ['Launch', 'Satellites', 'Earth data'],
  'Social impact': ['Rural access', 'Women-led', 'Livelihoods', 'Accessibility']
};
export const CUSTOMERS = ['Consumers', 'Small businesses', 'Large companies', 'Government'];
export const MODELS = ['Subscription', 'Marketplace', 'Product sales', 'Transaction fees', 'Services', 'Ads'];
export const TRACTION_INFO = [
  { k: 'Idea', hint: 'Still shaping it' },
  { k: 'Building', hint: 'Making the first version' },
  { k: 'Pilot users', hint: 'People use it, no revenue yet' },
  { k: 'Early revenue', hint: 'First paying customers' },
  { k: 'Growing revenue', hint: 'Revenue rising month on month' }
];
export const TRACTION = TRACTION_INFO.map((x) => x.k);
export const HELP = ['Mentoring', 'Network and intros', 'Hiring', 'Sales and marketing', 'Product and tech', 'Follow-on funding'];
export const STRICT_KEYS = ['sec', 'stg', 'chq', 'geo', 'trac'];
export const MATCH_AT = 65;
export const NEAR_AT = 50;
export const MAX_FOCUS = 3;

export const asList = (v) => {
  if (Array.isArray(v)) return v;
  if (typeof v === 'string' && v.startsWith('[')) { try { const x = JSON.parse(v); return Array.isArray(x) ? x : []; } catch (e) { return []; } }
  return [];
};
const overlap = (a, b) => a.filter((x) => b.includes(x)).length;
export const tagsFor = (sectors) => Array.from(new Set(sectors.flatMap((x) => FOCUS[x] || [])));

// What an investor's past passes teach us: repeated "too early" or "outside my sectors" lower similar startups.
export function learnFrom(rows) {
  const out = { early: 0, sectors: {} };
  for (const r of rows) {
    if (r.status !== 'passed') continue;
    if (/early/i.test(r.pass_reason || '')) out.early++;
    if (/sector/i.test(r.pass_reason || '') && r.sector) out.sectors[r.sector] = (out.sectors[r.sector] || 0) + 1;
  }
  return out;
}

function chequeNear(thesis, raise) {
  if (!(Number(raise) > 0)) return false;
  return (thesis.chq || []).some((k) => { const c = CHEQUES.find((x) => x.k === k); return c && raise >= c.min * 0.6 && raise <= c.max * 1.5; });
}

// Score out of 100: sector and focus 30, stage and traction 20, cheque 20, customers and model 10,
// help 5, place 5, trust 10. Dealbreakers the investor marks as strict cap the score below a near-miss.
export function matchScore(startup, inv, learn) {
  const t = inv.thesis || {};
  const secs = t.sec || [], stgs = t.stg || [], strict = t.strict || {};
  const extra = extraSectors(startup);
  const primary = secs.includes(startup.sector);
  const also = !primary && extra.some((x) => secs.includes(x));
  const sec = primary || also;
  const si = STAGES.indexOf(startup.stage);
  const stg = stgs.includes(startup.stage);
  const stgNear = !stg && si >= 0 && stgs.some((x) => Math.abs(STAGES.indexOf(x) - si) === 1);
  const chq = chequeFits(t, startup.raise_lakh);
  const chqNear = !chq && chequeNear(t, startup.raise_lakh);
  const geo = (t.geo || []).includes('Anywhere in India') || (t.geo || []).includes(startup.city);
  const ready = readinessParts(startup).score;

  const fTags = asList(startup.focus);
  const iTags = (t.tags || []).filter((x) => tagsFor([startup.sector, ...extra]).includes(x));
  const tagHit = fTags.length && iTags.length ? overlap(fTags, iTags) > 0 : null;
  const ft = TRACTION.indexOf(startup.traction_stage || ''), min = TRACTION.indexOf(t.trac || '');
  const tracOk = min < 0 || ft >= min;
  const fc = asList(startup.customers), ic = t.cust || [];
  const custHit = fc.length && ic.length ? overlap(fc, ic) > 0 : null;
  const im = t.model || [];
  const modelHit = startup.model && im.length ? im.includes(startup.model) : null;
  const fh = asList(startup.help), ih = t.help || [];
  const helpN = fh.length && ih.length ? overlap(fh, ih) : null;

  let score = 0;
  score += primary ? 18 : also ? 12 : 0;
  score += !sec ? 0 : tagHit === true ? 12 : tagHit === false ? 2 : 6;
  score += stg ? 12 : stgNear ? 5 : 0;
  score += min < 0 ? (ft >= 0 ? 8 : 6) : ft < 0 ? 3 : ft >= min ? 8 : ft === min - 1 ? 3 : 0;
  score += chq ? 20 : chqNear ? 8 : 0;
  score += custHit === true ? 5 : custHit === false ? 0 : 3;
  score += modelHit === true ? 5 : modelHit === false ? 1 : 3;
  score += helpN == null ? 2 : helpN >= 2 ? 5 : helpN === 1 ? 3 : 1;
  score += geo ? 5 : 0;
  score += Math.round(ready / 20) + (startup.verify_status === 'verified' ? 3 : 0) + (startup.dpiit_ok_at ? 2 : 0);

  let learned = '';
  if (learn) {
    if (learn.early >= 2 && ft >= 0 && ft <= 1) { score -= 8; learned = 'They often pass on very early startups.'; }
    if ((learn.sectors[startup.sector] || 0) >= 2) { score -= 10; learned = 'They have passed on ' + startup.sector + ' startups before.'; }
  }
  const blocked = strict.sec && !sec ? 'They only back ' + secs.slice(0, 3).join(', ') + (secs.length > 3 ? ' and more' : '') + '.'
    : strict.stg && !stg ? 'They only back ' + stgs.join(', ') + ' startups.'
    : strict.chq && !chq ? 'They only write ' + chequeLabel(t) + ' cheques.'
    : strict.geo && !geo ? 'They only invest in ' + (t.geo || []).join(', ') + '.'
    : strict.trac && !tracOk ? 'They only back startups at ' + t.trac + ' or further.' : '';
  score = Math.max(0, Math.min(100, Math.round(score)));
  if (blocked) score = Math.min(score, NEAR_AT - 5);

  const factors = [{ t: 'Sector', ok: sec }];
  if (tagHit != null) factors.push({ t: 'Focus', ok: tagHit });
  factors.push({ t: 'Stage', ok: stg });
  if (min >= 0) factors.push({ t: 'Traction', ok: tracOk });
  factors.push({ t: 'Cheque', ok: chq });
  if (custHit != null || modelHit != null) factors.push({ t: 'Model', ok: custHit !== false && modelHit !== false });
  const tier = blocked ? '' : score >= 80 ? 'Strong fit' : score >= MATCH_AT ? 'Good fit' : score >= NEAR_AT ? 'Stretch' : '';
  return { score, sec, secAlso: also, stg, stgNear, chq, chqNear, geo, ready, tagHit, tracOk, custHit, modelHit, helpN, blocked, learned, factors, tier };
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

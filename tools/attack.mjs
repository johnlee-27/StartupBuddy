// Run only against a local copy with its own empty database, never the live site: it creates many accounts.
// Venova attack suite: tries what an attacker would, against a local copy. Each line: SAFE or BREACH.
import { createHmac } from 'node:crypto';
const B = process.argv[2] || 'http://localhost:3123';
const results = [];
const check = (name, safe, detail = '') => { results.push({ name, safe }); console.log((safe ? 'SAFE  ' : 'BREACH') + '  ' + name + (detail ? '  — ' + detail : '')); };
const T = Date.now();
function client(extraHeaders = {}) {
  let cookie = '';
  const raw = async (p, { body, headers = {}, method } = {}) => {
    const r = await fetch(B + p, { method: method || (body !== undefined ? 'POST' : 'GET'), headers: { 'content-type': 'application/json', origin: B, cookie, ...extraHeaders, ...headers }, body: typeof body === 'string' ? body : body !== undefined ? JSON.stringify(body) : undefined });
    const sc = r.headers.get('set-cookie'); if (sc && !headers.cookie) { const v = sc.split(';')[0]; if (v.split('=')[1]) cookie = v; }
    let j = {}; try { j = await r.json(); } catch (e) {}
    return { status: r.status, j, headers: r.headers };
  };
  return { raw, get cookie() { return cookie; }, set cookie(v) { cookie = v; },
    act: async (a) => (await raw('/api/action', { body: a })).j, state: async () => { const r = await raw('/api/state'); return r.status === 200 ? (r.j.state || r.j) : null; } };
}
const pw = 'Str0ng-pass-' + T;
async function signup(role, name, org, extra = {}) {
  const c = client({ 'x-real-ip': '10.9.' + (results.length % 250) + '.' + Math.floor(Math.random() * 250) });
  const r = await c.raw('/api/auth/signup', { body: { role, name, email: name.toLowerCase().replace(/\W/g, '') + T + '@test.in', password: pw, org, agree: true, ...extra } });
  if (!r.j.ok) console.log('signup failed', name, r.j.error);
  return c;
}
const b64 = (o) => Buffer.from(JSON.stringify(o)).toString('base64url');
const jwt = (payload, secret) => { const h = b64({ alg: 'HS256', typ: 'JWT' }), p = b64(payload); return h + '.' + p + '.' + createHmac('sha256', secret).update(h + '.' + p).digest('base64url'); };

// ---- set up the cast
const H1 = await signup('hub', 'Hub One', 'Test E-Cell One'), H2 = await signup('hub', 'Hub Two', 'Test E-Cell Two');
const h1 = await H1.state(); const code1 = h1.hub.code; const h1id = h1.hub.id;
const A = await signup('founder', 'Founder A', 'Alpha Labs', { code: code1 }), Bf = await signup('founder', 'Founder B', 'Beta Labs');
await A.act({ type: 'saveStartup', values: { pitch: 'Alpha does diagnostics at home', sector: 'Healthtech', stage: 'Seed', city: 'Pune', raise_lakh: 50 } });
const INV = [];
for (let i = 1; i <= 6; i++) { const c = await signup('investor', 'Investor ' + i, ''); await c.act({ type: 'setThesis', thesis: { sec: ['Healthtech'], stg: ['Seed'], chq: ['b'], geo: ['Anywhere in India'] } }); INV.push(c); }
let hs = await H1.state(); const aId = hs.cohort[0].id; await H1.act({ type: 'verify', startupId: aId });
let as = await A.state(); const invIds = as.investors.filter((x) => /^Investor/.test(x.name)).map((x) => x.id);
// one normal request A -> I1, accepted, to have something to attack
await A.act({ type: 'sendRequest', investorId: invIds[0], note: 'Hello from Alpha' });
let i1 = await INV[0].state(); const reqId = i1.requests[0].id; await INV[0].act({ type: 'acceptRequest', id: reqId });

console.log('\n== Logins and sessions');
const unauth = client();
for (const [name, tok] of [
  ['forged token with alg "none"', b64({ alg: 'none', typ: 'JWT' }) + '.' + b64({ sub: invIds[0], role: 'investor', sv: 1, iat: 1, exp: 9999999999 }) + '.'],
  ['token signed with a guessed secret', jwt({ sub: invIds[0], role: 'investor', sv: 1, iat: 1, exp: 9999999999 }, 'secret')],
  ['real token with the user id swapped', (() => { const [h, p, s] = A.cookie.split('=')[1].split('.'); const pl = JSON.parse(Buffer.from(p, 'base64url')); pl.sub = invIds[0]; return h + '.' + b64(pl) + '.' + s; })()]
]) { const r = await unauth.raw('/api/state', { headers: { cookie: 'venova_session=' + tok } }); check(name, r.status === 401, 'status ' + r.status); }
const L = await signup('founder', 'Logout Tester', 'Lo co'); const stolen = L.cookie;
await L.raw('/api/auth/logout', { body: {} });
let r = await unauth.raw('/api/state', { headers: { cookie: stolen } });
check('stolen cookie still works after the user logs out', r.status === 401, 'status ' + r.status);
const P = await signup('founder', 'Pw Tester', 'Pw co'); const old = P.cookie;
await P.act({ type: 'changePassword', current: pw, next: 'An0ther-pass-' + T });
r = await unauth.raw('/api/state', { headers: { cookie: old } });
check('old cookie works after a password change', r.status === 401, 'status ' + r.status);
let last;
for (let i = 0; i < 12; i++) last = await unauth.raw('/api/auth/login', { body: { email: 'founder' + 'a' + T + '@test.in', password: 'guess' + i, role: 'founder' }, headers: { 'x-real-ip': '10.1.1.' + i, 'x-forwarded-for': '10.1.1.' + i } });
check('password guessing on one account is stopped', last.status === 429, 'status after 12 tries ' + last.status);

console.log('\n== Forged requests from other sites');
r = await A.raw('/api/action', { body: { type: 'saveStartup', values: { pitch: 'csrf' } }, headers: { origin: 'https://evil.example', 'sec-fetch-site': 'cross-site' } });
check('another site makes the browser post an action', r.status === 403, 'status ' + r.status);
r = await A.raw('/api/action', { body: JSON.stringify({ type: 'saveStartup', values: { pitch: 'csrf' } }), headers: { 'content-type': 'text/plain' } });
check('plain-text form post (no JSON)', r.status === 403, 'status ' + r.status);

console.log('\n== Reaching other people\'s data');
const no = (x) => x && x.ok === false;
check('founder B writes in A\'s chat', no(await Bf.act({ type: 'sendMessage', requestId: reqId, body: 'hi' })));
check('founder B reports A\'s chat', no(await Bf.act({ type: 'report', requestId: reqId, reason: 'Spam' })));
await A.act({ type: 'sendRequest', investorId: invIds[1], note: 'second' });
const i2req = (await INV[1].state()).requests[0].id;
check('investor 3 accepts investor 2\'s request', no(await INV[2].act({ type: 'acceptRequest', id: i2req })));
check('investor 3 passes investor 2\'s request', no(await INV[2].act({ type: 'passRequest', id: i2req, reason: 'x' })));
check('investor 3 books a call on investor 1\'s chat', no(await INV[2].act({ type: 'scheduleMeeting', requestId: reqId, date: '2030-01-01', time: '10:00' })));
check('E-Cell 2 verifies a startup in E-Cell 1', no(await H2.act({ type: 'verify', startupId: aId })));
check('E-Cell 2 marks DPIIT on E-Cell 1\'s startup', no(await H2.act({ type: 'dpiitCheck', startupId: aId })));
check('E-Cell 2 introduces E-Cell 1\'s startup', no(await H2.act({ type: 'introduce', startupId: aId, investorId: invIds[2], note: 'I vouch for them a lot' })));
check('founder runs an E-Cell action', no(await A.act({ type: 'verify', startupId: aId })));
check('investor runs a founder action', no(await INV[0].act({ type: 'sendRequest', investorId: invIds[1], note: 'x' })));

console.log('\n== Raising your own powers');
r = await unauth.raw('/api/auth/signup', { body: { role: 'admin', name: 'Evil', email: 'evil' + T + '@test.in', password: pw, agree: true }, headers: { 'x-real-ip': '10.3.3.3' } });
check('sign up with role "admin"', !r.j.ok);
check('founder marks itself verified', no(await A.act({ type: 'saveStartup', values: { verify_status: 'verified' } })));
check('founder moves itself into E-Cell 2', no(await A.act({ type: 'saveStartup', values: { hub_id: (await H2.state()).hub.id } })));
check('investor sets its own email as verified', no(await INV[0].act({ type: 'updateInvestor', field: 'work_email_at', value: '2026-01-01' })));
await H1.act({ type: 'teamInvite', email: 'friend' + T + '@college.edu' });
const X = client({ 'x-real-ip': '10.4.4.4' });
r = await X.raw('/api/auth/signup', { body: { role: 'hub', name: 'Impostor', email: 'friend' + T + '@college.edu', password: pw, agree: true, team: h1id } });
check('stranger claims an E-Cell team seat using only the invited email', !r.j.ok, r.j.ok ? 'joined E-Cell One as a team member' : r.j.error);
const link = (await H1.state()).links.team; const tok = new URL(link, B).searchParams.get('team');
check('team link no longer exposes the E-Cell id', tok !== h1id && tok.length >= 20);
const Y = client({ 'x-real-ip': '10.4.4.9' });
r = await Y.raw('/api/auth/signup', { body: { role: 'hub', name: 'Real Friend', email: 'friend' + T + '@college.edu', password: pw, agree: true, team: tok } });
check('invited teammate can still join with the real team link (feature check)', !!r.j.ok, r.j.error || 'joined');

console.log('\n== Demo and real accounts stay apart');
const D = client({ 'x-real-ip': '10.5.5.5' }); await D.raw('/api/auth/demo', { body: { role: 'founder' } });
check('demo founder sends a request to a real investor', no(await D.act({ type: 'sendRequest', investorId: invIds[3], note: 'from demo' })));
check('real founder joins the demo E-Cell', no(await Bf.act({ type: 'joinHub', code: 'DEMOMUM', note: 'let me in' })));
check('demo user changes the shared password', no(await D.act({ type: 'changePassword', current: 'x', next: 'Hijack-pass-123' })));

console.log('\n== Code injection');
const SQLI = ["' OR '1'='1", "x'; drop table users; --", '1 union select password_hash from users--'];
let bad500 = false;
for (const p of SQLI) { const x = await A.raw('/api/action', { body: { type: 'saveStartup', values: { pitch: p } } }); if (x.status >= 500) bad500 = true; const y = await A.raw('/api/action', { body: { type: 'sendMessage', requestId: p, body: p } }); if (y.status >= 500) bad500 = true; }
const after = await A.state();
check('SQL injection in text and ids', !bad500 && after.startup.pitch === SQLI[2], 'pitch stored as plain text');
check('javascript: link as pitch deck', no(await A.act({ type: 'saveStartup', values: { deck_url: 'javascript:alert(document.cookie)' } })));
const weird = await A.raw('/api/action', { body: { type: 'sendMessage', requestId: { $ne: '' }, body: ['x'] } });
check('odd data types give a plain error, no internals', weird.status < 500 && !/sql|syntax|column|relation|stack/i.test(JSON.stringify(weird.j)), JSON.stringify(weird.j).slice(0, 80));

console.log('\n== Making the server fetch private addresses');
for (const u of ['http://127.0.0.1:3123/', 'localhost', 'http://0x7f000001/', 'http://2130706433/', 'http://[::1]/', 'http://169.254.169.254/latest/meta-data/', 'file:///etc/passwd', 'gopher://127.0.0.1:6379/', 'http://internal-admin.example.com/', 'https://example.com:8443/']) {
  const x = await INV[5].act({ type: 'importThesis', url: u });
  check('reader fetches ' + u, x.ok === false && !/Filled/.test(x.msg || ''), x.error);
}

console.log('\n== Flooding and racing');
const big = await A.raw('/api/action', { body: JSON.stringify({ type: 'saveStartup', values: { pitch: 'x'.repeat(6_000_000) } }) });
check('6 MB request body', big.status === 413, 'status ' + big.status);
let st429 = false; await Promise.all(Array.from({ length: 150 }, async () => { const x = await Bf.raw('/api/state'); if (x.status === 429) st429 = true; }));
check('150 data reads at once', st429, st429 ? 'limited' : 'all served');
const F2 = await signup('founder', 'Racer', 'Race co');
await F2.act({ type: 'saveStartup', values: { pitch: 'racing', sector: 'Healthtech', stage: 'Seed', city: 'Pune', raise_lakh: 50 } });
const rr = await Promise.all(invIds.map((iid) => F2.act({ type: 'sendRequest', investorId: iid, note: 'race' })));
const sent = rr.filter((x) => x.ok).length;
check('weekly limit of 3 requests beaten by sending all at once', sent <= 3, sent + ' requests went through');
console.log('\n' + results.filter((x) => !x.safe).length + ' BREACHES of ' + results.length + ' attacks');

// Labelled demo accounts. They live in a sandbox: demo accounts only see
// demo data, and real accounts never see any of it. The sandbox resets
// itself at most once an hour, when someone opens a demo.
import { q, one } from './db';
import { hashPassword } from './auth';
import { fmtDate } from './logic';

const RESET_MINUTES = 60;
const H = 3600 * 1000, D = 24 * H;

function vals(rows) {
  const params = [];
  const text = rows.map((r) => '(' + r.map((v) => { params.push(v); return '$' + params.length; }).join(', ') + ')').join(', ');
  return { text, params };
}

async function insert(table, cols, rows) {
  if (!rows.length) return;
  const v = vals(rows);
  await q(`insert into ${table} (${cols.join(', ')}) values ${v.text}`, v.params);
}

// India time on a day offset from today, e.g. at(3, 16, 0) is 4 pm three days from now.
function at(dayOffset, hh, mm) {
  const ist = new Date(Date.now() + 330 * 60000);
  const t = Date.UTC(ist.getUTCFullYear(), ist.getUTCMonth(), ist.getUTCDate() + dayOffset, hh, mm) - 330 * 60000;
  return new Date(t);
}
const ago = (ms) => new Date(Date.now() - ms);

export async function seedDemo() {
  await q('delete from users where is_demo = true');
  const pw = await hashPassword(crypto.randomUUID());

  // people
  const founders = [
    ['df1', 'Priya N.', 'Dhanvi Labs', 'Faster diagnostics for small clinics', 'Healthtech', 'Seed', 'Pune', 40, 'Priya N. (CEO), Arjun K. (CTO), Meera S. (clinical lead)', '14 clinics in a paid pilot since August; 2,300 tests run', '', false, 'verified'],
    ['df2', 'Rohan S.', 'Saaf Grid', 'Battery swaps for e-rickshaws', 'Climate', 'Seed', 'Mumbai', 60, 'Two founders, ex-EV fleet operators', '6 swap stations, 900 swaps a day', 'https://example.com/saaf-grid-deck', true, 'verified'],
    ['df3', 'Ira K.', 'Nidra Health', 'Sleep care for night-shift workers', 'Healthtech', 'Seed', 'Delhi NCR', 50, 'A doctor and an engineer', '3 employer pilots, 410 workers enrolled', 'https://example.com/nidra-deck', true, 'verified'],
    ['df4', 'Sameer P.', 'Kheti Loop', 'Soil sensors farmers rent by the season', 'Agritech', 'Pre-seed', 'Pune', 25, 'Three founders from an agri college', '40 farms in pilot', '', false, 'verified'],
    ['df5', 'Divya R.', 'Jal Mitra', 'Water-quality kits for housing societies', 'Climate', 'Pre-seed', 'Bengaluru', 30, 'Two first-time founders', '', '', false, 'waiting'],
    ['df6', 'Farah A.', 'Care Circle', 'Home nursing booked by the hour', 'Healthtech', 'Pre-seed', 'Hyderabad', 35, 'A nurse and a product designer', '120 bookings last month', '', false, 'verified'],
    ['df7', 'Kabir D.', 'Medi Route', 'Same-day medicine delivery for chemists', 'Healthtech', 'Seed', 'Mumbai', 70, 'Two founders, ex-logistics', '85 partner chemists', 'https://example.com/medi-route-deck', false, 'verified'],
    ['df8', 'Neha G.', 'Ledgerly', 'Bookkeeping for small traders', 'Fintech', 'Seed', 'Pune', 90, 'Three founders', '600 paying traders', '', false, 'verified'],
    ['df9', 'Aman B.', 'Saarthi Rides', 'Shared rides for factory shifts', 'Mobility', 'Pre-seed', 'Pune', 20, '', '', '', false, 'waiting'],
    ['df10', 'Tara V.', 'Urja Kart', 'Solar carts for street vendors', 'Climate', 'Seed', 'Mumbai', 45, 'Two founders', '210 carts on the road', 'https://example.com/urja-deck', false, 'verified'],
    ['df11', 'Ravi S.', 'Mitti Labs', 'Soil testing in an hour', 'Agritech', 'Seed', 'Nashik', 55, 'Two founders, an agronomist', '1,100 tests sold', '', false, 'waiting'],
    ['df12', 'Kavya M.', 'Voltwise', 'Smart meters for small factories', 'Climate', 'Seed', 'Pune', 65, 'Three founders, ex-utilities', '30 factories paying', 'https://example.com/voltwise-deck', false, 'verified']
  ];
  const investors = [
    ['di1', 'Anika M.', 'Healthcare angel', 'Mumbai', 'Ten years running hospitals before investing', { sec: ['Healthtech', 'Climate', 'Agritech'], stg: ['Pre-seed', 'Seed'], chq: ['b'], geo: ['Anywhere in India'] }, 4],
    ['di2', 'Health seed fund', 'Health-focused seed fund', 'Bengaluru', 'Backs health companies at seed', { sec: ['Healthtech'], stg: ['Seed'], chq: ['b', 'c'], geo: ['Anywhere in India'] }, 6],
    ['di3', 'Alumni angels network', 'Angel network', 'Pune', 'Alumni who back student founders', { sec: ['Healthtech', 'Climate', 'Agritech', 'Edtech', 'Fintech', 'Mobility'], stg: ['Idea', 'Pre-seed', 'Seed'], chq: ['a', 'b'], geo: ['Anywhere in India'] }, 8],
    ['di4', 'Climate fund', 'Climate seed fund', 'Delhi NCR', 'Only invests in climate', { sec: ['Climate'], stg: ['Seed', 'Series A'], chq: ['c'], geo: ['Anywhere in India'] }, 5],
    ['di5', 'Impact angel', 'Impact angel', 'Delhi NCR', 'Backs access to health in smaller cities', { sec: ['Healthtech'], stg: ['Seed'], chq: ['a', 'b'], geo: ['Anywhere in India'] }, 3]
  ];
  const userRows = [['dh1', 'hub', 'demo-incubator@venova.demo', 'Rhea S.'], ['dh2', 'hub', 'demo-hub-pune@venova.demo', 'Kunal D.'], ['dh3', 'hub', 'demo-school-lab@venova.demo', 'Sana P.']]
    .concat(founders.map((f) => [f[0], 'founder', f[0] + '@venova.demo', f[1]]))
    .concat(investors.map((i) => [i[0], 'investor', i[0] + '@venova.demo', i[1]]));
  await insert('users', ['id', 'role', 'email', 'name', 'password_hash', 'is_demo'], userRows.map((r) => r.concat([pw, true])));

  // E-Cells and incubators
  await insert('hubs', ['id', 'owner_id', 'name', 'kind', 'institution', 'inst_type', 'city', 'about', 'contact_email', 'is_demo', 'created_at', 'join_code'], [
    ['hub1', 'dh1', 'Demo E-Cell Incubator', 'Incubator', 'Demo Institute of Technology', 'College', 'Mumbai', 'We help student and staff founders get ready for investors, then vouch for them.', 'demo-incubator@venova.demo', true, ago(120 * D), 'DEMOMUM'],
    ['hub2', 'dh2', 'Demo Campus Incubator', 'Incubator', 'Demo University', 'University', 'Pune', 'A university incubator for deep-tech and climate founders.', 'demo-hub-pune@venova.demo', true, ago(200 * D), 'DEMOPUNE'],
    ['hub3', 'dh3', 'Demo School Innovation Lab', 'Innovation cell', 'Demo Senior Secondary School', 'School', 'Nashik', 'Where our students build their first companies.', 'demo-school-lab@venova.demo', true, ago(60 * D), 'DEMOLAB']
  ]);
  await insert('hub_members', ['hub_id', 'user_id', 'role'], [['hub1', 'dh1', 'Admin'], ['hub2', 'dh2', 'Admin'], ['hub3', 'dh3', 'Admin']]);

  // startups (all in Demo E-Cell Incubator except two)
  const EXTRA = { df1: ['Deeptech'], df2: ['Mobility'], df4: ['Hardware'], df7: ['Logistics'], df9: ['Social impact'], df10: ['D2C'], df11: ['Biotech'], df12: ['Hardware', 'SaaS'] };
  const NOTE = { df5: 'Final-year civil engineering, roll no. 1842. Our faculty mentor is Prof. Rao.', df9: 'Second-year mechanical, roll no. 2207. We pilot with the MIDC factory near campus.', df11: 'Alumni, class of 2024. Built this in the school innovation lab.' };
  await insert('startups', ['id', 'owner_id', 'name', 'pitch', 'sector', 'stage', 'city', 'raise_lakh', 'team', 'traction', 'deck_url', 'deck_private', 'registered', 'hub_id', 'verify_status', 'verified_at', 'is_demo', 'created_at', 'founder_role', 'sectors_extra', 'join_note', 'join_at'],
    founders.map((f, i) => ['s' + f[0], f[0], f[2], f[3], f[4], f[5], f[6], f[7], f[8], f[9], f[10], f[11], i % 3 !== 2, i === 7 ? 'hub2' : i === 10 ? 'hub3' : 'hub1', f[12], f[12] === 'verified' ? ago((30 + i) * D) : null, true, ago((40 + i * 3) * D), i === 0 ? 'Founder and CEO' : 'Founder',
      JSON.stringify(EXTRA[f[0]] || []), NOTE[f[0]] || '', f[12] === 'waiting' ? ago((i + 1) * 5 * H) : ago((40 + i * 3) * D)]));
  await insert('investors', ['user_id', 'headline', 'city', 'background', 'thesis', 'capacity', 'is_demo'],
    investors.map((i) => [i[0], i[2], i[3], i[4], JSON.stringify(i[5]), i[6], true]));
  await insert('portfolio', ['id', 'investor_id', 'name', 'detail', 'year'], [
    ['dp1', 'di1', 'Urja Kart', 'Climate · Seed · met through Venova', '2026'],
    ['dp2', 'di1', 'A diagnostics chain', 'Healthtech · Seed', '2023'],
    ['dp3', 'di1', 'A pharmacy app', 'Healthtech · Pre-seed', '2021']
  ]);

  // requests between them
  const VIA = {
    dr2: ['hub1', 'Priya’s team runs a paid pilot in 14 clinics. We have seen the test reports ourselves, and she answers every question we ask.', ago(2 * H)],
    dr4: ['hub1', 'Sameer’s team ran their first pilot on our campus farm. We checked the sensor data ourselves, and the farmers came back for a second season.', ago(1 * D)],
    dr8: ['hub1', 'Voltwise is the strongest hardware team in our cohort this year. Thirty factories pay them every month.', ago(9 * D)]
  };
  const reqs = [
    ['dr1', 'sdf1', 'di1', 'You ran hospitals, so you know how small clinics struggle with lab turnaround. ₹40L takes us from 14 to 60 clinics.', 'accepted', '', ago(4 * D), ago(3 * D)],
    ['dr2', 'sdf1', 'di2', 'We fit your seed health thesis. Our clinic pilot is paying and growing every month.', 'opened', '', ago(2 * H), null],
    ['dr3', 'sdf2', 'di1', 'We picked you because you back climate. ₹60L funds 20 more swap stations in Mumbai.', 'sent', '', ago(5 * H), null],
    ['dr4', 'sdf4', 'di1', 'You back early farm work. ₹25L takes our soil sensors from 40 farms to 400.', 'sent', '', ago(1 * D), null],
    ['dr11', 'sdf1', 'di3', 'Alumni angels back student founders, and three of us are alumni of the Demo Institute of Technology.', 'expired', '', ago(17 * D), ago(3 * D)],
    ['dr12', 'sdf11', 'di1', 'Soil testing in an hour, for farmers near Nashik.', 'expired', '', ago(18 * D), ago(4 * D)],
    ['dr5', 'sdf6', 'di1', 'Healthcare is your focus, and home nursing is the gap we fill. ₹35L funds our first full city.', 'sent', '', ago(3 * D), null],
    ['dr6', 'sdf7', 'di1', 'Same-day medicine for chemists outside metros.', 'accepted', '', ago(12 * D), ago(10 * D)],
    ['dr7', 'sdf8', 'di1', 'Bookkeeping for traders.', 'passed', 'Outside my sectors', ago(20 * D), ago(19 * D)],
    ['dr8', 'sdf12', 'di4', 'Smart meters cut factory power bills by 18 percent.', 'accepted', '', ago(9 * D), ago(8 * D)],
    ['dr9', 'sdf10', 'di3', 'Solar carts for street vendors.', 'accepted', '', ago(70 * D), ago(68 * D)],
    ['dr10', 'sdf3', 'di2', 'Sleep care for night shifts.', 'sent', '', ago(6 * D), null]
  ];
  await insert('requests', ['id', 'startup_id', 'investor_id', 'note', 'status', 'pass_reason', 'created_at', 'decided_at', 'via_hub', 'endorsement', 'intro_at'],
    reqs.map((r) => r.concat(VIA[r[0]] || [null, '', null])));
  await insert('intro_asks', ['id', 'startup_id', 'investor_id', 'hub_id', 'note', 'status', 'reply', 'created_at', 'decided_at'], [
    ['da1', 'sdf1', 'di5', 'hub1', 'Impact angel backs health access in smaller cities, and 9 of our 14 clinics are in Tier-2 towns. They only take intros, so we need yours.', 'waiting', '', ago(5 * H), null],
    ['da2', 'sdf3', 'di5', 'hub1', 'Our night-shift pilots are in factories outside the metros, which is exactly what Impact angel backs.', 'waiting', '', ago(1 * D), null],
    ['da3', 'sdf6', 'di2', 'hub1', 'Health seed fund backs seed health companies. We hit 120 bookings last month and want to raise our seed round.', 'waiting', '', ago(2 * D), null],
    ['da4', 'sdf8', 'di4', 'hub2', 'We save small factories money on power.', 'declined', 'Not the right investor for you: they back climate companies, and you are fintech', ago(12 * D), ago(11 * D)]
  ]);
  // investors' contact rules and checked work emails; E-Cell emails; DPIIT numbers
  await q("update investors set contact_pref = 'intros', weekly_cap = 5 where user_id = 'di5'");
  await q("update investors set weekly_cap = 6 where user_id = 'di2'");
  for (const [uid, em] of [['di1', 'anika@anikaventures.demo'], ['di2', 'deals@healthseed.demo'], ['di4', 'team@climatefund.demo']]) {
    await q('update investors set work_email = $1, work_email_at = $2 where user_id = $3', [em, ago(40 * D), uid]);
  }
  await q("update hubs set inst_email = 'ecell@demoinstitute.demo', inst_email_at = $1 where id = 'hub1'", [ago(100 * D)]);
  await q("update hubs set inst_email = 'incubator@demouniversity.demo', inst_email_at = $1 where id = 'hub2'", [ago(150 * D)]);
  for (const [sid, d, ok] of [['sdf1', '148203', true], ['sdf12', '139577', true], ['sdf10', '151864', true], ['sdf7', '162015', false]]) {
    await q('update startups set dpiit = $1, dpiit_ok_at = $2, dpiit_ok_by = $3 where id = $4', [d, ok ? ago(20 * D) : null, ok ? 'hub1' : null, sid]);
  }
  // finer matching detail: focus, who pays, model, traction, help wanted
  const BIZ = {
    sdf1: [['Diagnostics', 'Clinics and care'], ['Small businesses'], 'Subscription', 'Early revenue', ['Network and intros', 'Hiring']],
    sdf2: [['Clean energy', 'Charging'], ['Small businesses'], 'Transaction fees', 'Early revenue', ['Follow-on funding', 'Network and intros']],
    sdf3: [['Mental health', 'Clinics and care'], ['Large companies'], 'Subscription', 'Pilot users', ['Sales and marketing', 'Mentoring']],
    sdf4: [['Precision farming', 'IoT'], ['Consumers'], 'Subscription', 'Early revenue', ['Mentoring', 'Network and intros']],
    sdf5: [['Water'], ['Consumers'], 'Product sales', 'Building', ['Mentoring', 'Product and tech']],
    sdf6: [['Clinics and care'], ['Consumers'], 'Marketplace', 'Early revenue', ['Hiring', 'Sales and marketing']],
    sdf7: [['Pharmacy', 'Last mile'], ['Small businesses'], 'Transaction fees', 'Growing revenue', ['Follow-on funding', 'Network and intros']],
    sdf8: [['Payments'], ['Small businesses'], 'Subscription', 'Growing revenue', ['Follow-on funding', 'Hiring']],
    sdf9: [['Rides and rentals'], ['Large companies'], 'Subscription', 'Pilot users', ['Mentoring', 'Network and intros']],
    sdf10: [['Clean energy'], ['Small businesses'], 'Product sales', 'Early revenue', ['Sales and marketing', 'Follow-on funding']],
    sdf11: [['Precision farming', 'Farm inputs'], ['Consumers'], 'Services', 'Early revenue', ['Network and intros']],
    sdf12: [['Clean energy'], ['Small businesses'], 'Subscription', 'Growing revenue', ['Follow-on funding', 'Hiring']]
  };
  for (const [sid, b] of Object.entries(BIZ)) {
    await q('update startups set focus = $1, customers = $2, model = $3, traction_stage = $4, help = $5 where id = $6',
      [JSON.stringify(b[0]), JSON.stringify(b[1]), b[2], b[3], JSON.stringify(b[4]), sid]);
  }
  const SHARP = {
    di1: { tags: ['Diagnostics', 'Clinics and care', 'Clean energy', 'Precision farming'], cust: ['Small businesses', 'Consumers'], model: [], trac: 'Pilot users', help: ['Mentoring', 'Network and intros', 'Hiring'], strict: {} },
    di2: { tags: ['Diagnostics', 'Medical devices', 'Pharmacy'], cust: ['Small businesses', 'Large companies'], model: ['Subscription', 'Transaction fees'], trac: 'Early revenue', help: ['Follow-on funding', 'Hiring'], strict: { trac: true } },
    di3: { tags: [], cust: [], model: [], trac: '', help: ['Mentoring', 'Network and intros'], strict: {} },
    di4: { tags: ['Clean energy', 'Carbon'], cust: ['Small businesses', 'Large companies'], model: ['Subscription', 'Product sales'], trac: 'Early revenue', help: ['Follow-on funding', 'Network and intros'], strict: { sec: true } },
    di5: { tags: ['Clinics and care', 'Diagnostics', 'Mental health'], cust: ['Consumers', 'Small businesses'], model: [], trac: 'Pilot users', help: ['Mentoring'], strict: {} }
  };
  for (const [iid, add] of Object.entries(SHARP)) {
    const row = await one('select thesis from investors where user_id = $1', [iid]);
    const th = Object.assign({}, typeof row.thesis === 'string' ? JSON.parse(row.thesis) : row.thesis, add);
    await q('update investors set thesis = $1 where user_id = $2', [JSON.stringify(th), iid]);
  }
  await q("update investors set website = 'healthseed.demo', fund_name = 'Health seed fund', site_read_at = $1 where user_id = 'di2'", [ago(30 * D)]);
  await q("update investors set website = 'anikaventures.demo', fund_name = 'Anika Ventures' where user_id = 'di1'");
  await insert('messages', ['id', 'request_id', 'sender_id', 'body', 'created_at'], [
    ['dm0', 'dr1', null, 'Anika M. accepted the request. Say hello.', ago(3 * D)],
    ['dm1', 'dr1', 'di1', 'Hi Priya, thanks for the note. The clinic pilot is interesting. Could you share your unit economics before we talk?', ago(3 * D - 2 * H)],
    ['dm2', 'dr1', 'df1', 'Thank you! I will send them today. Could we do a call later this week?', ago(2 * D)],
    ['dm3', 'dr1', 'di1', 'Yes. I have booked a slot.', ago(1 * D)],
    ['dm4', 'dr1', null, 'Call booked for ' + fmtDate(at(3, 16, 0), { weekday: 'short', day: 'numeric', month: 'short', hour: 'numeric', minute: '2-digit' }) + ' (India time).', ago(1 * D - 60000)],
    ['dm5', 'dr6', 'di1', 'Looking forward to the diligence review.', ago(6 * D)]
  ]);
  await insert('meetings', ['id', 'request_id', 'starts_at', 'title'], [
    ['dmt1', 'dr1', at(3, 16, 0), 'Call with Dhanvi Labs'],
    ['dmt2', 'dr6', at(1, 11, 0), 'Medi Route · diligence']
  ]);
  await insert('pipeline', ['investor_id', 'startup_id', 'stage', 'note'], [
    ['di1', 'sdf1', 'Talking', ''], ['di1', 'sdf7', 'Diligence', ''], ['di1', 'sdf10', 'Invested', ''],
    ['di1', 'sdf3', 'Saved', ''], ['di1', 'sdf8', 'Passed', 'Passed: outside my sectors'],
    ['di4', 'sdf12', 'Talking', ''], ['di3', 'sdf10', 'Invested', '']
  ]);
  await insert('follows', ['investor_id', 'hub_id'], [['di1', 'hub1'], ['di1', 'hub2'], ['di2', 'hub1'], ['di3', 'hub1'], ['di4', 'hub1'], ['di3', 'hub3']]);
  await insert('hub_invites', ['hub_id', 'email'], [['hub1', 'seed.fund.chennai@example.com']]);
  await insert('demo_days', ['id', 'hub_id', 'title', 'starts_at', 'venue', 'shared'], [
    ['dd1', 'hub1', 'Winter demo day', at(4, 15, 0), 'Main auditorium', true],
    ['dd2', 'hub2', 'Founders showcase', at(22, 11, 0), 'Innovation centre', true]
  ]);
  await insert('lineup', ['demo_day_id', 'startup_id', 'position'], [
    ['dd1', 'sdf12', 1], ['dd1', 'sdf1', 2], ['dd1', 'sdf3', 3], ['dd1', 'sdf7', 4], ['dd1', 'sdf10', 5], ['dd1', 'sdf6', 6],
    ['dd2', 'sdf8', 1]
  ]);
  await insert('rsvps', ['demo_day_id', 'investor_id', 'status'], [['dd1', 'di1', 'Going'], ['dd1', 'di3', 'Going'], ['dd1', 'di4', 'Maybe'], ['dd2', 'di1', 'Maybe']]);
  await insert('notices', ['id', 'user_id', 'body', 'page', 'created_at'], [
    ['dn1', 'df1', 'Anika M. booked a call with you. See Messages.', 'messages', ago(1 * D)],
    ['dn2', 'df1', 'Demo E-Cell Incubator verified Dhanvi Labs. Investors now see the badge.', 'profile', ago(30 * D)],
    ['dn3', 'di1', 'Saaf Grid sent you a request.', 'requests', ago(5 * H)],
    ['dn4', 'di1', 'Demo E-Cell Incubator shared the line-up for Winter demo day.', 'ecells', ago(1 * D)],
    ['dn5', 'dh1', 'Mitti Labs asked you to verify them.', 'verify', ago(6 * H)],
    ['dn6', 'dh1', 'Anika M. answered Going for Winter demo day.', 'demo', ago(1 * D)],
    ['dn7', 'dh1', 'Dhanvi Labs asked you to introduce them to Impact angel.', 'intros', ago(5 * H)],
    ['dn8', 'di1', 'Demo E-Cell Incubator introduced Kheti Loop: “Sameer’s team ran their first pilot on our campus farm.”', 'requests', ago(1 * D)],
    ['dn9', 'df1', 'Demo E-Cell Incubator introduced you to Health seed fund. Follow it in Requests.', 'requests', ago(2 * H)]
  ]);
  await q("insert into venova_meta (k, v) values ('demo_reset', $1) on conflict (k) do update set v = excluded.v", [String(Date.now())]);
}

// Bump when the demo data changes shape, so every deploy shows the new demo straight away.
const DEMO_DATA = '5';
const DEMO_EMAIL = { founder: 'df1@venova.demo', investor: 'di1@venova.demo', hub: 'demo-incubator@venova.demo' };

export async function demoUser(role) {
  const m = await one("select v from venova_meta where k = 'demo_reset'");
  const dv = await one("select v from venova_meta where k = 'demo_data'");
  const stale = !m || Date.now() - Number(m.v) > RESET_MINUTES * 60000 || !dv || dv.v !== DEMO_DATA;
  let u = await one('select id, role, email, name, is_demo, session_version from users where email = $1 and is_demo = true', [DEMO_EMAIL[role]]);
  if (stale || !u) {
    await seedDemo();
    await q("insert into venova_meta (k, v) values ('demo_data', $1) on conflict (k) do update set v = excluded.v", [DEMO_DATA]);
    u = await one('select id, role, email, name, is_demo, session_version from users where email = $1 and is_demo = true', [DEMO_EMAIL[role]]);
  }
  return u;
}

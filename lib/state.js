// Everything one signed-in person's app needs, in one bundle.
// Demo accounts only ever see demo data, and real accounts only real data.
import { q, one } from './db';
import {
  SECTORS, SECTOR_INFO, STAGES, STAGE_INFO, MAX_EXTRA_SECTORS, extraSectors, newJoinCode, CHEQUES, GEO, HUB_KINDS, INST_TYPES, REQUESTS_PER_WEEK,
  READINESS_ITEMS, readinessParts, readinessWord, matchScore, chequeLabel, money,
  weekStart, monthStart, fmtDate, ago, initials, REQUEST_DAYS, INTRO_ASKS_OPEN, HUB_INTROS_PER_WEEK, WEEKLY_CAP_MAX,
  replyStats, emailDomain, dpiitLabel, dpiitLink, FOCUS, CUSTOMERS, MODELS, TRACTION_INFO, HELP, MAX_FOCUS, MATCH_AT, NEAR_AT, learnFrom, tagsFor, asList
} from './logic';
import { expireRequests } from './actions';
import { mailReady } from './mail';

// Words that suggest someone is asking a founder for money. Investors on Venova never charge founders.
const FEE_WORDS = /\b(fees?|retainer|deposit|advance payment|(processing|registration|listing|diligence) (charges?|amount)|(pay|transfer|send) (us|me|the amount|money|rs|inr)|upi id|bank details|account details)\b|₹\s?\d/i;
const daysLeft = (r) => Math.max(0, Math.ceil(REQUEST_DAYS - (Date.now() - new Date(r.created_at).getTime()) / 86400000));
const dpiitView = (s) => ({ dpiit: dpiitLabel(s.dpiit), dpiitLink: dpiitLink(s.dpiit), dpiitOk: !!(s.dpiit && s.dpiit_ok_at) });

const when = (d) => fmtDate(d, { weekday: 'short', day: 'numeric', month: 'short', hour: 'numeric', minute: '2-digit' });

function startupView(s) {
  const r = readinessParts(s);
  return {
    id: s.id, name: s.name, pitch: s.pitch, sector: s.sector, sectorsExtra: extraSectors(s), stage: s.stage, city: s.city,
    raise: s.raise_lakh, ask: money(s.raise_lakh), team: s.team, traction: s.traction,
    readiness: r.score, word: readinessWord(r.score), verified: s.verify_status === 'verified',
    hubName: s.hub_name || '', founderName: s.founder_name || '', isDemo: !!s.is_demo,
    ...dpiitView(s), dpiitBy: s.dpiit_by_name || ''
  };
}

async function notices(userId) {
  const rows = await q('select id, body, page, created_at, read from notices where user_id = $1 order by created_at desc limit 12', [userId]);
  return rows.map((n) => ({ id: n.id, body: n.body, page: n.page, ago: ago(n.created_at), unread: !n.read }));
}

async function threadsFor(requestIds, userId, nameOf, closedIds = [], warnFees = false) {
  if (!requestIds.length) return [];
  const msgs = await q('select id, request_id, sender_id, body, created_at from messages where request_id = any($1) order by created_at asc', [requestIds]);
  const meets = await q("select id, request_id, starts_at, title, status from meetings where request_id = any($1) and status <> 'cancelled' order by starts_at asc", [requestIds]);
  return requestIds.map((rid) => {
    const m = msgs.filter((x) => x.request_id === rid);
    const meet = meets.filter((x) => x.request_id === rid).pop();
    const other = nameOf(rid);
    return {
      requestId: rid, name: other.name, ini: initials(other.name), sub: other.sub,
      closed: closedIds.includes(rid),
      messages: m.map((x) => ({ id: x.id, mine: x.sender_id === userId, system: !x.sender_id, body: x.body, ago: ago(x.created_at),
        feeWarn: warnFees && !!x.sender_id && x.sender_id !== userId && FEE_WORDS.test(x.body) })),
      lastAt: m.length ? new Date(m[m.length - 1].created_at).getTime() : 0,
      meeting: meet ? { id: meet.id, when: when(meet.starts_at), status: meet.status, startsAt: meet.starts_at } : null
    };
  }).sort((a, b) => b.lastAt - a.lastAt);
}

// ---------------------------------------------------------------- founder
async function founderState(u) {
  const s = await one(
    `select s.*, h.name as hub_name, h.kind as hub_kind, h.institution as hub_inst, h.city as hub_city, h.contact_email as hub_email
     from startups s left join hubs h on h.id = s.hub_id where s.owner_id = $1`, [u.id]);
  if (!s) return { role: 'founder', me: meView(u), missing: true };
  const r = readinessParts(s);
  const invRows = await q(
    `select u.id, u.name, i.headline, i.city, i.thesis, i.capacity, i.contact_pref, i.weekly_cap, i.work_email, i.work_email_at, i.website, i.fund_name,
       (select count(*)::int from requests r where r.investor_id = u.id and r.via_hub is null and r.created_at >= $2) as direct_week,
       ${s.hub_id ? 'exists(select 1 from follows f where f.investor_id = u.id and f.hub_id = $3)' : 'false'} as in_hub
     from users u join investors i on i.user_id = u.id
     where u.role = 'investor' and i.visible = true and u.is_demo = $1`, s.hub_id ? [u.is_demo, weekStart(), s.hub_id] : [u.is_demo, weekStart()]);
  const statRows = invRows.length ? await q(
    'select r.investor_id, r.status, r.created_at, r.decided_at, r.pass_reason, st.sector from requests r join startups st on st.id = r.startup_id where r.investor_id = any($1)',
    [invRows.map((x) => x.id)]) : [];
  const reqRows = await q(
    `select r.*, u.name as investor_name, i.headline, h.name as via_name from requests r join users u on u.id = r.investor_id
     left join investors i on i.user_id = r.investor_id left join hubs h on h.id = r.via_hub where r.startup_id = $1 order by r.created_at desc`, [s.id]);
  const askRows = await q(
    `select a.*, u.name as investor_name from intro_asks a join users u on u.id = a.investor_id where a.startup_id = $1 order by a.created_at desc`, [s.id]);
  const askBy = {}; askRows.forEach((x) => { askBy[x.investor_id] = x; });
  const saved = (await q('select investor_id from saved_investors where startup_id = $1', [s.id])).map((x) => x.investor_id);
  const invited = (await q('select investor_id from invites where startup_id = $1', [s.id])).map((x) => x.investor_id);
  const reqBy = {};
  reqRows.forEach((x) => { reqBy[x.investor_id] = x; });

  const investors = invRows.map((iv) => {
    const t = iv.thesis || {};
    const m = matchScore(s, iv, learnFrom(statRows.filter((x) => x.investor_id === iv.id)));
    let cls, fix = '', why;
    const secs = (t.sec || []);
    if (!secs.length) { cls = 'hidden'; why = 'Still setting up what they invest in.'; }
    else if (m.blocked) { cls = 'hidden'; why = m.blocked; }
    else if (!m.sec) { cls = 'hidden'; why = 'Backs ' + secs.slice(0, 3).join(', ') + (secs.length > 3 ? ' and more' : '') + '.'; }
    else if (m.score >= MATCH_AT) {
      cls = 'match';
      const fits = m.factors.filter((f) => f.ok).map((f) => f.t.toLowerCase());
      const list = fits.length > 1 ? fits.slice(0, -1).join(', ') + ' and ' + fits[fits.length - 1] : fits[0];
      why = m.tier + ': ' + list.charAt(0).toUpperCase() + list.slice(1) + (fits.length > 1 ? ' all fit.' : ' fits.');
      if (m.secAlso) why += ' They back ' + extraSectors(s).filter((x) => secs.includes(x)).join(' and ') + ', your other sector.';
      if (m.learned) why += ' ' + m.learned;
    } else {
      cls = 'near';
      const theirTags = (t.tags || []).filter((x) => tagsFor([s.sector]).includes(x));
      if (!m.chq) fix = s.raise_lakh ? 'Their cheques are ' + chequeLabel(t) + '; you are raising ' + money(s.raise_lakh) + '.' : 'Add your funding ask on Profile.';
      else if (!m.stg) fix = 'They back ' + (t.stg || []).join(', ') + '; you are at ' + (s.stage || 'no stage yet') + '.';
      else if (!m.tracOk) fix = 'They want ' + t.trac + ' or further; you are at ' + (s.traction_stage || 'no traction stage yet') + '.';
      else if (m.tagHit === false) fix = 'They focus on ' + theirTags.join(', ') + ' within ' + s.sector + '.';
      else if (!m.geo) fix = 'They invest in ' + (t.geo || []).join(', ') + '.';
      else if (m.learned) fix = m.learned;
      else if (!s.traction_stage || !asList(s.focus).length) fix = 'Add your focus and traction so the fit is clearer.';
      else fix = 'Raise your readiness.';
      why = fix;
    }
    const req = reqBy[iv.id];
    const ask = askBy[iv.id];
    const rs = replyStats(statRows.filter((x) => x.investor_id === iv.id));
    return {
      contactPref: iv.contact_pref || 'open', slotsLeft: Math.max(0, (iv.weekly_cap || 10) - (iv.direct_week || 0)),
      reply: rs.text, replyKnown: rs.known, replyRate: rs.rate, inHub: !!iv.in_hub,
      workDomain: iv.work_email_at ? emailDomain(iv.work_email) : '',
      fundVerified: !!(iv.work_email_at && iv.website && emailDomain(iv.work_email).replace(/^www\./, '') === iv.website), fundName: iv.fund_name || '',
      factors: m.factors, tier: m.tier,
      askStatus: ask ? ask.status : '', askReply: ask ? ask.reply : '',
      id: iv.id, name: iv.name, headline: iv.headline || 'Investor', city: iv.city || '',
      line: [iv.headline || 'Investor', (t.stg || []).join(', '), chequeLabel(t)].filter(Boolean).join(' · '),
      score: m.score, sec: m.sec, secAlso: m.secAlso, stg: m.stg, chq: m.chq, geo: m.geo, cls, fix, why,
      saved: saved.includes(iv.id), invited: invited.includes(iv.id),
      requested: req ? req.status : ''
    };
  }).sort((a, b) => (b.invited - a.invited) || (b.score - a.score));

  const ws = weekStart();
  const sentThisWeek = reqRows.filter((x) => new Date(x.created_at) >= ws && !x.via_hub).length;
  const accepted = reqRows.filter((x) => x.status === 'accepted' || (x.status === 'closed' && x.decided_at && x.created_at));
  const threads = await threadsFor(accepted.map((x) => x.id), u.id, (rid) => {
    const x = accepted.find((a) => a.id === rid);
    return { name: x.investor_name, sub: (x.headline || 'Investor') + (x.status === 'closed' ? ' · closed after a report' : ' · accepted ' + ago(x.decided_at || x.created_at)) };
  }, accepted.filter((x) => x.status === 'closed').map((x) => x.id), true);
  const meetRows = await q(
    `select m.*, u.name as investor_name from meetings m join requests r on r.id = m.request_id join users u on u.id = r.investor_id
     where r.startup_id = $1 and m.status <> 'cancelled' and m.starts_at > now() - interval '1 day' order by m.starts_at asc`, [s.id]);
  const invested = await one("select count(*)::int as n from pipeline where startup_id = $1 and stage = 'Invested'", [s.id]);

  return {
    role: 'founder', me: meView(u),
    startup: {
      id: s.id, name: s.name, pitch: s.pitch, sector: s.sector, sectorsExtra: extraSectors(s), stage: s.stage, city: s.city,
      raise: s.raise_lakh, ask: money(s.raise_lakh), team: s.team, traction: s.traction, deckUrl: s.deck_url,
      deckPrivate: s.deck_private, registered: s.registered, founderRole: s.founder_role, linkedin: s.linkedin, bio: s.bio,
      hubId: s.hub_id || '', hubName: s.hub_name || '', hubSub: [s.hub_kind, s.hub_inst, s.hub_city].filter(Boolean).join(' · '), hubEmail: s.hub_email || '',
      verifyStatus: s.verify_status, verifyNote: s.verify_note, joinNote: s.join_note || '', joinAgo: s.join_at ? ago(s.join_at) : '',
      verifiedOn: s.verified_at ? fmtDate(s.verified_at, { day: 'numeric', month: 'short', year: 'numeric' }) : '',
      focus: asList(s.focus), customers: asList(s.customers), model: s.model || '', tractionStage: s.traction_stage || '', help: asList(s.help),
      dpiitRaw: s.dpiit || '', ...dpiitView(s), dpiitOn: s.dpiit_ok_at ? fmtDate(s.dpiit_ok_at, { day: 'numeric', month: 'short', year: 'numeric' }) : ''
    },
    canIntro: !!(s.hub_id && s.verify_status === 'verified'), introAsksOpen: INTRO_ASKS_OPEN, requestDays: REQUEST_DAYS,
    introAsks: askRows.map((x) => ({ investorId: x.investor_id, name: x.investor_name, status: x.status, reply: x.reply, note: x.note, ago: ago(x.created_at), decidedAgo: x.decided_at ? ago(x.decided_at) : '' })),
    readiness: { score: r.score, word: readinessWord(r.score), has: r.has, items: READINESS_ITEMS.map((it) => ({ k: it.k, t: it.t, pts: it.pts, d: it.d, on: !!r.has[it.k] })) },
    options: { sectors: SECTOR_INFO, stages: STAGE_INFO, cities: GEO.filter((g) => g !== 'Anywhere in India'), maxExtra: MAX_EXTRA_SECTORS,
      cheques: CHEQUES.map((c) => ({ k: c.k, label: c.label, min: c.min, max: c.max })),
      focus: FOCUS, customers: CUSTOMERS, models: MODELS, traction: TRACTION_INFO, help: HELP, maxFocus: MAX_FOCUS },
    investors,
    requests: reqRows.map((x) => ({
      id: x.id, investorId: x.investor_id, name: x.investor_name, headline: x.headline || 'Investor', status: x.status,
      note: x.note, passReason: x.pass_reason, ago: ago(x.created_at), decidedAgo: x.decided_at ? ago(x.decided_at) : '',
      viaHub: x.via_name || '', endorsement: x.endorsement || '', daysLeft: daysLeft(x)
    })),
    weekLeft: Math.max(0, REQUESTS_PER_WEEK - sentThisWeek), perWeek: REQUESTS_PER_WEEK,
    threads,
    meetings: meetRows.map((m) => ({ id: m.id, title: m.title, when: when(m.starts_at), startsAt: m.starts_at, name: m.investor_name, status: m.status })),
    invested: invested ? invested.n > 0 : false,
    notices: await notices(u.id)
  };
}

// ---------------------------------------------------------------- investor
async function investorState(u) {
  let iv = await one('select * from investors where user_id = $1', [u.id]);
  if (!iv) return { role: 'investor', me: meView(u), missing: true };
  const thesis = Object.assign({ sec: [], stg: [], chq: [], geo: ['Anywhere in India'], tags: [], cust: [], model: [], help: [], trac: '', strict: {} }, iv.thesis || {});
  const sRows = await q(
    `select s.*, h.name as hub_name, u.name as founder_name, dh.name as dpiit_by_name from startups s join users u on u.id = s.owner_id
     left join hubs h on h.id = s.hub_id left join hubs dh on dh.id = s.dpiit_ok_by where s.is_demo = $1 and s.verify_status <> 'declined'`, [u.is_demo]);
  const reqRows = await q(
    `select r.*, s.name as startup_name, s.owner_id, h.name as via_name from requests r join startups s on s.id = r.startup_id
     left join hubs h on h.id = r.via_hub where r.investor_id = $1
     order by (r.status in ('sent', 'opened')) desc, (r.via_hub is not null) desc, r.created_at desc`, [u.id]);
  const pipe = await q('select startup_id, stage, note, updated_at from pipeline where investor_id = $1', [u.id]);
  const invited = (await q('select startup_id from invites where investor_id = $1', [u.id])).map((x) => x.startup_id);
  const pipeBy = {}; pipe.forEach((p) => { pipeBy[p.startup_id] = p; });
  const reqBy = {}; reqRows.forEach((r) => { reqBy[r.startup_id] = r; });

  const secOf = {}; sRows.forEach((s) => { secOf[s.id] = s.sector; });
  const learn = learnFrom(reqRows.map((r) => ({ status: r.status, pass_reason: r.pass_reason, sector: secOf[r.startup_id] })));
  const startups = sRows.map((s) => {
    const m = matchScore(s, { thesis }, learn);
    const v = startupView(s);
    const req = reqBy[s.id];
    const canDeck = !!s.deck_url && (!s.deck_private || !!req);
    return Object.assign(v, {
      score: m.score, sec: m.sec, secAlso: m.secAlso, stg: m.stg, chq: m.chq, geo: m.geo, factors: m.factors, tier: m.tier, blocked: m.blocked,
      focus: asList(s.focus), customers: asList(s.customers), model: s.model || '', tractionStage: s.traction_stage || '',
      deckUrl: canDeck ? s.deck_url : '', hasDeck: !!s.deck_url,
      pipe: pipeBy[s.id] ? pipeBy[s.id].stage : '', pipeNote: pipeBy[s.id] ? pipeBy[s.id].note : '',
      invited: invited.includes(s.id), requestStatus: req ? req.status : ''
    });
  }).sort((a, b) => b.score - a.score);
  const byId = {}; startups.forEach((s) => { byId[s.id] = s; });

  const used = reqRows.filter((r) => r.status === 'accepted' && r.decided_at && new Date(r.decided_at) >= monthStart()).length;
  const accepted = reqRows.filter((r) => r.status === 'accepted' || r.status === 'closed');
  const threads = await threadsFor(accepted.map((x) => x.id), u.id, (rid) => {
    const x = accepted.find((a) => a.id === rid);
    return { name: x.startup_name, sub: x.status === 'closed' ? 'Closed after a report' : 'Accepted ' + ago(x.decided_at || x.created_at) };
  }, accepted.filter((x) => x.status === 'closed').map((x) => x.id));
  const mine = replyStats(reqRows);
  const meetRows = await q(
    `select m.*, s.name as startup_name from meetings m join requests r on r.id = m.request_id join startups s on s.id = r.startup_id
     where r.investor_id = $1 and m.status <> 'cancelled' and m.starts_at > now() - interval '1 day' order by m.starts_at asc`, [u.id]);
  const hubs = await q(
    `select h.id, h.name, h.kind, h.institution, h.inst_type, h.city,
       (select count(*)::int from startups s where s.hub_id = h.id and s.verify_status = 'verified') as verified,
       exists(select 1 from follows f where f.hub_id = h.id and f.investor_id = $1) as following
     from hubs h where h.public = true and h.is_demo = $2 order by h.name`, [u.id, u.is_demo]);
  const days = await q(
    `select d.*, h.name as hub_name from demo_days d join hubs h on h.id = d.hub_id
     where h.is_demo = $2 and d.starts_at > now() - interval '1 day'
       and (d.shared = true or exists(select 1 from follows f where f.hub_id = d.hub_id and f.investor_id = $1))
     order by d.starts_at asc`, [u.id, u.is_demo]);
  const dayIds = days.map((d) => d.id);
  const lineup = dayIds.length ? await q('select l.demo_day_id, s.name from lineup l join startups s on s.id = l.startup_id where l.demo_day_id = any($1) order by l.position', [dayIds]) : [];
  const myRsvp = dayIds.length ? await q('select demo_day_id, status from rsvps where investor_id = $1 and demo_day_id = any($2)', [u.id, dayIds]) : [];
  const portfolio = await q('select id, name, detail, year from portfolio where investor_id = $1 order by created_at', [u.id]);

  return {
    role: 'investor', me: meView(u),
    profile: { headline: iv.headline, city: iv.city, background: iv.background, linkedin: iv.linkedin, capacity: iv.capacity, visible: iv.visible,
      contactPref: iv.contact_pref || 'open', weeklyCap: iv.weekly_cap || 10, capMax: WEEKLY_CAP_MAX,
      workEmail: iv.work_email || '', workDomain: iv.work_email_at ? emailDomain(iv.work_email) : '', workVerified: !!iv.work_email_at,
      website: iv.website || '', fundName: iv.fund_name || '', siteRead: !!iv.site_read_at,
      fundVerified: !!(iv.work_email_at && iv.website && emailDomain(iv.work_email).replace(/^www\./, '') === iv.website) },
    mailReady: mailReady() && !u.is_demo, requestDays: REQUEST_DAYS,
    directWeek: reqRows.filter((r) => !r.via_hub && new Date(r.created_at) >= weekStart()).length,
    myReply: { known: mine.known, text: mine.known ? mine.text : 'Your reply rate shows after three answers', rate: mine.rate },
    thesis, chequeLabel: chequeLabel(thesis),
    options: { sectors: SECTORS, stages: STAGES, cheques: CHEQUES.map((c) => ({ k: c.k, label: c.label })), geo: GEO,
      focus: FOCUS, customers: CUSTOMERS, models: MODELS, traction: TRACTION_INFO.map((x) => x.k), help: HELP },
    startups,
    requests: reqRows.map((r) => {
      const s = byId[r.startup_id] || {};
      return {
        id: r.id, startupId: r.startup_id, name: r.startup_name, pitch: s.pitch || '', sector: s.sector || '', stage: s.stage || '',
        ask: s.ask || '', score: s.score || 0, readiness: s.readiness || 0, word: s.word || '', verified: !!s.verified, hubName: s.hubName || '',
        founder: s.founderName || '', note: r.note, status: r.status, passReason: r.pass_reason, ago: ago(r.created_at),
        sec: !!s.sec, stg: !!s.stg, chq: !!s.chq,
        viaHub: r.via_name || '', endorsement: r.endorsement || '', daysLeft: daysLeft(r), dpiitOk: !!s.dpiitOk, dpiitBy: s.dpiitBy || ''
      };
    }),
    used, capacity: iv.capacity,
    threads,
    pipeline: pipe.map((p) => ({ startupId: p.startup_id, stage: p.stage, note: p.note })),
    meetings: meetRows.map((m) => ({ id: m.id, requestId: m.request_id, title: m.title, name: m.startup_name, startsAt: m.starts_at, when: when(m.starts_at), status: m.status })),
    hubs: hubs.map((h) => ({ id: h.id, name: h.name, sub: [h.kind, [h.inst_type, h.institution].filter(Boolean).join(' '), h.city].filter(Boolean).join(' · ') + ' · ' + h.verified + ' verified', following: !!h.following })),
    demoDays: days.map((d) => ({
      id: d.id, title: d.title, host: d.hub_name, venue: d.venue, startsAt: d.starts_at,
      mon: fmtDate(d.starts_at, { month: 'short' }).toUpperCase(), n: fmtDate(d.starts_at, { day: 'numeric' }),
      when: fmtDate(d.starts_at, { weekday: 'short', hour: 'numeric', minute: '2-digit' }),
      lineup: lineup.filter((l) => l.demo_day_id === d.id).map((l) => l.name),
      rsvp: (myRsvp.find((x) => x.demo_day_id === d.id) || {}).status || ''
    })),
    portfolio: portfolio.map((p) => ({ id: p.id, name: p.name, detail: p.detail, year: p.year })),
    notices: await notices(u.id)
  };
}

// ---------------------------------------------------------------- E-Cell or incubator
async function hubState(u) {
  const mem = await one('select h.*, m.role as member_role from hub_members m join hubs h on h.id = m.hub_id where m.user_id = $1', [u.id]);
  if (!mem) return { role: 'hub', me: meView(u), missing: true };
  const h = mem;
  if (!h.join_code) {
    for (let k = 0; k < 5 && !h.join_code; k++) {
      const c = newJoinCode();
      try { await q('update hubs set join_code = $1 where id = $2 and join_code is null', [c, h.id]); h.join_code = c; } catch (e) { /* taken */ }
    }
  }
  const sRows = await q(
    `select s.*, u.name as founder_name, u.email as founder_email,
       (select count(*)::int from requests r where r.startup_id = s.id) as req_count,
       (select count(*)::int from requests r where r.startup_id = s.id and r.created_at >= $2) as req_month,
       (select count(*)::int from meetings m join requests r on r.id = m.request_id where r.startup_id = s.id and m.status <> 'cancelled') as meet_count
     from startups s join users u on u.id = s.owner_id where s.hub_id = $1 order by s.created_at`, [h.id, monthStart()]);
  const askRows = await q(
    `select a.*, s.name as startup_name, s.sector, s.stage, s.raise_lakh, s.city, s.sectors_extra, s.focus, s.customers, s.model, s.traction_stage, s.help,
       s.verify_status, s.dpiit_ok_at, s.pitch, s.team, s.traction, s.deck_url, s.registered, u.name as investor_name, i.headline, i.thesis
     from intro_asks a join startups s on s.id = a.startup_id join users u on u.id = a.investor_id join investors i on i.user_id = a.investor_id
     where a.hub_id = $1 and a.status = 'waiting' order by a.created_at`, [h.id]);
  const introRows = await q(
    `select r.status, r.intro_at, r.endorsement, s.name as startup_name, u.name as investor_name from requests r
     join startups s on s.id = r.startup_id join users u on u.id = r.investor_id
     where r.via_hub = $1 order by r.intro_at desc nulls last limit 12`, [h.id]);
  const introsWeek = (await one('select count(*)::int as n from requests where via_hub = $1 and intro_at >= $2', [h.id, weekStart()])).n;
  const invAll = await q(
    `select u.id, u.name, i.headline, i.thesis, i.contact_pref,
       exists(select 1 from follows f where f.investor_id = u.id and f.hub_id = $2) as in_net
     from users u join investors i on i.user_id = u.id where u.role = 'investor' and i.visible = true and u.is_demo = $1`, [u.is_demo, h.id]);
  const ids0 = sRows.map((s) => s.id);
  const touched = ids0.length ? await q('select startup_id, investor_id from requests where startup_id = any($1)', [ids0]) : [];
  const cohort = sRows.map((s) => {
    const r = readinessParts(s);
    const missing = READINESS_ITEMS.filter((it) => !r.has[it.k] && it.k !== 'verified').map((it) => it.t);
    if (s.verify_status !== 'verified') missing.push('Your verification');
    return {
      id: s.id, name: s.name, sector: s.sector || 'Sector not set', stage: s.stage, city: s.city, pitch: s.pitch, team: s.team,
      founderName: s.founder_name, founderEmail: s.founder_email, score: r.score, word: readinessWord(r.score),
      sectorsExtra: extraSectors(s), status: s.verify_status, note: s.verify_note, joinNote: s.join_note || '', missing,
      req: s.req_count, reqMonth: s.req_month, meet: s.meet_count, applied: ago(s.join_at || s.created_at),
      ...dpiitView(s),
      // the investors this startup fits best and has not contacted yet, for introductions
      fits: s.verify_status !== 'verified' ? [] : invAll
        .filter((iv) => !touched.some((t) => t.startup_id === s.id && t.investor_id === iv.id))
        .map((iv) => ({ id: iv.id, name: iv.name, line: iv.headline || 'Investor', score: matchScore(s, iv).score, inNet: !!iv.in_net, introsOnly: iv.contact_pref === 'intros' }))
        .filter((x) => x.score >= 50).sort((a, b) => (b.inNet - a.inNet) || (b.score - a.score)).slice(0, 6)
    };
  });
  const followers = await q(
    `select u.id, u.name, u.email, i.headline, i.city,
       (select count(*)::int from requests r join startups s on s.id = r.startup_id where r.investor_id = u.id and s.hub_id = $1) as from_cohort
     from follows f join users u on u.id = f.investor_id left join investors i on i.user_id = u.id where f.hub_id = $1 order by f.created_at`, [h.id]);
  const invites = await q('select email, created_at from hub_invites where hub_id = $1 order by created_at', [h.id]);
  const followerEmails = followers.map((f) => f.email);
  const days = await q('select * from demo_days where hub_id = $1 order by starts_at asc', [h.id]);
  const dayIds = days.map((d) => d.id);
  const lineup = dayIds.length ? await q('select l.demo_day_id, l.startup_id, l.position from lineup l where l.demo_day_id = any($1) order by l.position', [dayIds]) : [];
  const rsvps = dayIds.length ? await q('select r.demo_day_id, r.status, u.name from rsvps r join users u on u.id = r.investor_id where r.demo_day_id = any($1)', [dayIds]) : [];
  const ids = sRows.map((s) => s.id);
  const reqs = ids.length ? await q('select status, created_at, decided_at from requests where startup_id = any($1)', [ids]) : [];
  const meetTotal = sRows.reduce((a, s) => a + s.meet_count, 0);
  if (!h.team_token) {
    const { randomBytes } = await import('node:crypto');
    const t = randomBytes(18).toString('base64url');
    await q('update hubs set team_token = $1 where id = $2 and team_token is null', [t, h.id]);
    h.team_token = (await one('select team_token from hubs where id = $1', [h.id])).team_token;
  }
  const team = await q('select u.name, u.email, m.role from hub_members m join users u on u.id = m.user_id where m.hub_id = $1 order by m.role desc, u.name', [h.id]);
  const teamInv = await q('select email from hub_team_invites where hub_id = $1 order by created_at', [h.id]);

  // six months of requests, oldest first
  const months = [];
  const now = new Date();
  for (let k = 5; k >= 0; k--) {
    const d = new Date(Date.UTC(now.getUTCFullYear(), now.getUTCMonth() - k, 1));
    const e = new Date(Date.UTC(d.getUTCFullYear(), d.getUTCMonth() + 1, 1));
    const inM = reqs.filter((r) => new Date(r.created_at) >= d && new Date(r.created_at) < e);
    months.push({ k: fmtDate(d, { month: 'short' }), sent: inM.length, accepted: inM.filter((r) => r.status === 'accepted').length });
  }
  const decided = reqs.filter((r) => r.decided_at);
  const acc = reqs.filter((r) => r.status === 'accepted').length;
  const replyDays = decided.length ? decided.reduce((a, r) => a + (new Date(r.decided_at) - new Date(r.created_at)) / 86400000, 0) / decided.length : null;

  const base = '/signup';
  return {
    role: 'hub', me: Object.assign(meView(u), { memberRole: mem.member_role }),
    introAsks: askRows.map((x) => ({ id: x.id, startupId: x.startup_id, investorId: x.investor_id, startup: x.startup_name, investor: x.investor_name, line: x.headline || 'Investor',
      note: x.note, ago: ago(x.created_at), score: matchScore(x, { thesis: x.thesis }).score })),
    intros: introRows.map((x) => ({ startup: x.startup_name, investor: x.investor_name, status: x.status, ago: x.intro_at ? ago(x.intro_at) : '' })),
    introsLeft: Math.max(0, HUB_INTROS_PER_WEEK - introsWeek), introsPerWeek: HUB_INTROS_PER_WEEK, mailReady: mailReady() && !u.is_demo,
    hub: { instEmail: h.inst_email || '', instDomain: h.inst_email_at ? emailDomain(h.inst_email) : '', instVerified: !!h.inst_email_at,
      id: h.id, code: h.join_code || '', name: h.name, kind: h.kind, institution: h.institution, instType: h.inst_type, city: h.city, website: h.website, about: h.about, contactEmail: h.contact_email, public: h.public, since: fmtDate(h.created_at, { month: 'short', year: 'numeric' }) },
    options: { kinds: HUB_KINDS, instTypes: INST_TYPES },
    cohort: cohort.filter((c) => c.status !== 'declined'),
    declined: cohort.filter((c) => c.status === 'declined'),
    network: followers.map((f) => ({ name: f.name, sub: [f.headline, f.city].filter(Boolean).join(' · ') + ' · ' + f.from_cohort + (f.from_cohort === 1 ? ' request' : ' requests') + ' from your startups', status: 'Following' }))
      .concat(invites.filter((i) => !followerEmails.includes(i.email)).map((i) => ({ name: i.email, sub: 'Added ' + ago(i.created_at) + ' · not on Venova yet', status: 'Invited' }))),
    demoDays: days.map((d) => ({
      id: d.id, title: d.title, venue: d.venue, shared: d.shared, startsAt: d.starts_at, upcoming: new Date(d.starts_at) > new Date(Date.now() - 86400000),
      mon: fmtDate(d.starts_at, { month: 'short' }).toUpperCase(), n: fmtDate(d.starts_at, { day: 'numeric' }),
      when: fmtDate(d.starts_at, { weekday: 'short', day: 'numeric', month: 'short', hour: 'numeric', minute: '2-digit' }),
      lineup: lineup.filter((l) => l.demo_day_id === d.id).map((l) => l.startup_id),
      rsvps: rsvps.filter((r) => r.demo_day_id === d.id).map((r) => ({ name: r.name, status: r.status }))
    })),
    insights: {
      months, sentMonth: months[5].sent,
      acceptRate: reqs.length ? Math.round(acc / reqs.length * 100) + '%' : '–',
      replyDays: replyDays == null ? '–' : (Math.round(replyDays * 10) / 10) + (Math.round(replyDays * 10) / 10 === 1 ? ' day' : ' days'),
      meetings: meetTotal, requests: reqs.length
    },
    team: team.map((t) => ({ name: t.name, sub: t.role + ' · ' + t.email, ini: initials(t.name) }))
      .concat(teamInv.map((t) => ({ name: t.email, sub: 'Invited · signs up with the team link', ini: initials(t.email) }))),
    links: { founders: base + '?role=founder&code=' + encodeURIComponent(h.join_code || ''), investors: base + '?role=investor&hub=' + h.id, team: base + '?role=hub&team=' + encodeURIComponent(h.team_token) },
    notices: await notices(u.id)
  };
}

function meView(u) {
  return { id: u.id, name: u.name, email: u.email, ini: initials(u.name), first: String(u.name || '').split(/\s+/)[0], demo: !!u.is_demo };
}

export async function stateFor(u) {
  try { await expireRequests(); } catch (e) { console.error(e); }
  if (u.role === 'founder') return founderState(u);
  if (u.role === 'investor') return investorState(u);
  return hubState(u);
}

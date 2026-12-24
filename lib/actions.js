// Every change a signed-in person can make. Each action checks who is
// asking and what they may touch, then returns { ok } or { error }.
import { q, one, id } from './db';
import { hashPassword, checkPassword, createSession, clearSession, tooManyAttempts, noteFailedAttempt, weakPassword, overLimit } from './auth';
import {
  SECTORS, STAGES, CHEQUES, GEO, HUB_KINDS, INST_TYPES, REQUESTS_PER_WEEK,
  weekStart, monthStart, fmtDate, cleanEmail, validEmail, readinessParts, READINESS_ITEMS,
  MAX_EXTRA_SECTORS, newJoinCode, cleanCode, REQUEST_DAYS, INTRO_ASKS_OPEN, HUB_INTROS_PER_WEEK, CONTACT_PREFS, WEEKLY_CAP_MAX,
  freeMail, emailDomain, cleanDpiit, FOCUS, CUSTOMERS, MODELS, TRACTION, HELP, STRICT_KEYS, MAX_FOCUS, tagsFor, extraSectors
} from './logic';
import { readSite, readThesis } from './siteread';
import { createHash, randomInt } from 'node:crypto';
import { mailReady, sendMail, GRIEVANCE_EMAIL } from './mail';

class Bad extends Error {}
const bad = (m) => { throw new Bad(m); };

// Actions with a limit (weekly requests, investor caps, open asks, E-Cell intros, email codes) run one at a
// time per person, per investor and per E-Cell, so parallel requests cannot all pass the same check.
export async function lockKeys(u, a) {
  const t = a && a.type;
  if (t === 'sendRequest') return ['u:' + u.id, 'inv:' + String(a.investorId || '').slice(0, 64)];
  if (['askIntro', 'acceptRequest', 'sendEmailCode', 'importThesis', 'joinHub', 'setPassword', 'changePassword'].includes(t)) return ['u:' + u.id];
  if (t === 'introduce' || t === 'declineIntro' || t === 'teamInvite') {
    const m = await one('select hub_id from hub_members where user_id = $1', [u.id]);
    return [m ? 'hub:' + m.hub_id : 'u:' + u.id];
  }
  return [];
}
const str = (v, max = 500) => String(v == null ? '' : v).trim().slice(0, max);

async function notify(userId, body, page = '') {
  await q('insert into notices (id, user_id, body, page) values ($1, $2, $3, $4)', [id(), userId, str(body, 400), page]);
}

async function notifyHub(hubId, body, page) {
  const mem = await q('select user_id from hub_members where hub_id = $1', [hubId]);
  for (const m of mem) await notify(m.user_id, body, page);
}

// Times typed in the app are India time.
function istDate(date, time) {
  if (!/^\d{4}-\d{2}-\d{2}$/.test(date || '') || !/^\d{2}:\d{2}$/.test(time || '')) bad('Pick a date and a time.');
  const d = new Date(date + 'T' + time + ':00+05:30');
  if (isNaN(d.getTime())) bad('That date does not look right.');
  return d;
}

const when = (d) => fmtDate(d, { weekday: 'short', day: 'numeric', month: 'short', hour: 'numeric', minute: '2-digit' });
const codeHash = (uid, code) => createHash('sha256').update(uid + ':' + code + ':' + (process.env.AUTH_SECRET || 'venova')).digest('hex');
const visibleInvestor = (investorId, isDemo) => one(
  `select u.id, u.name, i.contact_pref, i.weekly_cap from users u join investors i on i.user_id = u.id
   where u.id = $1 and u.role = 'investor' and i.visible = true and u.is_demo = $2`, [investorId, isDemo]);

// Requests never hang: after REQUEST_DAYS without an answer they close, and both sides hear about it.
let lastExpire = 0;
export async function expireRequests() {
  if (Date.now() - lastExpire < 60000) return;
  lastExpire = Date.now();
  const rows = await q(
    `update requests set status = 'expired', decided_at = now()
     where status in ('sent', 'opened') and created_at < $1 returning id`, [new Date(Date.now() - REQUEST_DAYS * 86400000)]);
  if (!rows.length) return;
  const info = await q(
    `select s.owner_id, s.name as startup_name, r.investor_id, u.name as investor_name from requests r
     join startups s on s.id = r.startup_id join users u on u.id = r.investor_id where r.id = any($1)`, [rows.map((r) => r.id)]);
  for (const x of info) {
    await notify(x.owner_id, x.investor_name + ' did not answer in ' + REQUEST_DAYS + ' days, so your request closed. That counts against their reply rate, not against you.', 'requests');
    await notify(x.investor_id, 'A request from ' + x.startup_name + ' closed after ' + REQUEST_DAYS + ' days without an answer.', 'requests');
  }
}

// ---------------------------------------------------------------- shared by every login
async function account(u, a) {
  switch (a.type) {
    case 'setName': {
      const name = str(a.value, 80);
      if (name.length < 2) bad('Add your name.');
      await q('update users set name = $1 where id = $2', [name, u.id]);
      return 'Saved.';
    }
    case 'setEmail': {
      if (u.is_demo) bad('Demo accounts cannot change their email.');
      const email = cleanEmail(a.value);
      if (!validEmail(email)) bad('That email does not look right.');
      const taken = await one('select id from users where email = $1 and id <> $2', [email, u.id]);
      if (taken) bad('Another account already uses that email.');
      await q('update users set email = $1 where id = $2', [email, u.id]);
      return 'Email updated.';
    }
    case 'changePassword': {
      if (u.is_demo) bad('Demo accounts cannot change their password.');
      const row = await one('select password_hash, session_version from users where id = $1', [u.id]);
      if (!(await checkPassword(String(a.current || ''), row.password_hash))) bad('Your current password is not right.');
      const next = String(a.next || '');
      if (weakPassword(next)) bad(weakPassword(next));
      await q('update users set password_hash = $1, session_version = session_version + 1 where id = $2', [await hashPassword(next), u.id]);
      await createSession({ id: u.id, role: u.role, session_version: row.session_version + 1 });
      return 'Password changed. Other devices are signed out.';
    }
    case 'deleteAccount': {
      if (u.is_demo) bad('Demo accounts cannot be deleted.');
      const row = await one('select password_hash from users where id = $1', [u.id]);
      if (!(await checkPassword(String(a.password || ''), row.password_hash))) bad('Your password is not right.');
      if (u.role === 'hub') {
        // Founders keep their accounts; they just lose the verification link.
        const owned = await q('select id from hubs where owner_id = $1', [u.id]);
        for (const h of owned) await q("update startups set hub_id = null, verify_status = 'none' where hub_id = $1", [h.id]);
      }
      await q('delete from users where id = $1', [u.id]);
      await clearSession();
      return { deleted: true };
    }
    case 'readNotices': {
      await q('update notices set read = true where user_id = $1', [u.id]);
      return '';
    }
    case 'sendEmailCode': {
      if (u.role === 'founder') bad('Founders are checked by their E-Cell instead.');
      if (u.is_demo) bad('Demo accounts cannot verify an email.');
      if (!mailReady()) bad('Email checks switch on soon. Venova cannot send email yet.');
      const email = cleanEmail(a.email);
      if (!validEmail(email)) bad('That email does not look right.');
      if (freeMail(email)) bad(u.role === 'investor' ? 'Use your firm or work email, not a personal one like Gmail.' : 'Use your college or institute email, not a personal one like Gmail.');
      if (await overLimit('mail:' + u.id, 8, 86400)) bad('That is enough codes for today. Try again tomorrow.');
      const prev = await one('select sent_at from email_codes where user_id = $1', [u.id]);
      if (prev && Date.now() - new Date(prev.sent_at).getTime() < 60000) bad('A code is on its way. You can ask again in a minute.');
      const code = String(randomInt(100000, 1000000));
      await q(`insert into email_codes (user_id, email, code_hash, expires_at, tries, sent_at) values ($1, $2, $3, $4, 0, now())
               on conflict (user_id) do update set email = excluded.email, code_hash = excluded.code_hash, expires_at = excluded.expires_at, tries = 0, sent_at = now()`,
        [u.id, email, codeHash(u.id, code), new Date(Date.now() + 15 * 60000)]);
      try {
        await sendMail(email, 'Your Venova code: ' + code, 'Hi ' + u.name + ',\n\nYour Venova code is ' + code + '. It works for 15 minutes.\n\nIf you did not ask for it, you can ignore this email.\n\nVenova');
      } catch (e) {
        console.error(e);
        await q('delete from email_codes where user_id = $1', [u.id]);
        bad('Could not send the email. Check the address and try again.');
      }
      return { msg: 'Code sent to ' + email + '. It works for 15 minutes.', codeSent: true };
    }
    case 'checkEmailCode': {
      if (u.role === 'founder') bad('Founders are checked by their E-Cell instead.');
      const row = await one('select * from email_codes where user_id = $1', [u.id]);
      if (!row || new Date(row.expires_at) < new Date()) bad('That code has expired. Ask for a new one.');
      if (row.tries >= 5) bad('Too many tries. Ask for a new code.');
      const code = String(a.code || '').replace(/\D/g, '');
      if (codeHash(u.id, code) !== row.code_hash) {
        await q('update email_codes set tries = tries + 1 where user_id = $1', [u.id]);
        bad('That code is not right.');
      }
      await q('delete from email_codes where user_id = $1', [u.id]);
      if (u.role === 'investor') await q('update investors set work_email = $1, work_email_at = now() where user_id = $2', [row.email, u.id]);
      else await q('update hubs set inst_email = $1, inst_email_at = now() where id in (select hub_id from hub_members where user_id = $2)', [row.email, u.id]);
      return 'Verified. People now see @' + emailDomain(row.email) + ' on your profile.';
    }
    case 'report': {
      const r = await one('select r.*, s.owner_id, s.name as startup_name from requests r join startups s on s.id = r.startup_id where r.id = $1', [a.requestId]);
      if (!r || (r.owner_id !== u.id && r.investor_id !== u.id)) bad('That conversation is not yours.');
      if (r.status === 'closed') return 'Already reported. This conversation is closed.';
      if (u.is_demo) bad('Demo accounts cannot report. In a real account this closes the chat and alerts Venova’s grievance officer.');
      const reason = str(a.reason, 120);
      if (!reason) bad('Pick what happened.');
      const other = r.owner_id === u.id ? r.investor_id : r.owner_id;
      await q('insert into reports (id, reporter_id, reported_id, request_id, reason) values ($1, $2, $3, $4, $5)', [id(), u.id, other, r.id, reason]);
      await q("update requests set status = 'closed', decided_at = coalesce(decided_at, now()) where id = $1", [r.id]);
      await q('insert into messages (id, request_id, sender_id, body) values ($1, $2, null, $3)', [id(), r.id, 'This conversation was closed after a report. Venova is looking into it.']);
      await notify(other, 'Your conversation about ' + r.startup_name + ' was closed after a report.', 'messages');
      if (!u.is_demo && !(await overLimit('report-mail:' + u.id, 10, 86400))) {
        try {
          await sendMail(GRIEVANCE_EMAIL, 'Venova report: ' + reason,
            'Reported by: ' + u.name + ' <' + u.email + '> (' + u.role + ')\nReported user id: ' + other + '\nConversation: ' + r.id + ' (' + r.startup_name + ')\nWhat happened: ' + reason);
        } catch (e) { console.error(e); }
      }
      return 'Reported. The conversation is closed, and Venova will look into it.';
    }
    case 'sendMessage': {
      const body = str(a.body, 2000);
      if (!body) bad('Write a message first.');
      const r = await one(
        `select r.*, s.owner_id, s.name as startup_name from requests r join startups s on s.id = r.startup_id where r.id = $1`, [a.requestId]);
      if (!r || r.status !== 'accepted' || (r.owner_id !== u.id && r.investor_id !== u.id)) bad('This conversation is not open.');
      await q('insert into messages (id, request_id, sender_id, body) values ($1, $2, $3, $4)', [id(), r.id, u.id, body]);
      const to = r.owner_id === u.id ? r.investor_id : r.owner_id;
      const from = r.owner_id === u.id ? r.startup_name : u.name;
      await notify(to, 'New message from ' + from + '.', 'messages');
      return '';
    }
  }
  return null;
}

// ---------------------------------------------------------------- founder
const STARTUP_TEXT = { name: 80, pitch: 160, city: 60, team: 400, traction: 600, deck_url: 400, founder_role: 60, linkedin: 200, bio: 400 };

async function founder(u, a) {
  const s = await one('select * from startups where owner_id = $1', [u.id]);
  if (!s) bad('Your startup profile is missing.');
  switch (a.type) {
    case 'updateStartup': {
      const f = a.field;
      if (f === 'sector') { if (!SECTORS.includes(a.value)) bad('Pick a sector from the list.'); }
      else if (f === 'stage') { if (!STAGES.includes(a.value)) bad('Pick a stage from the list.'); }
      else if (f === 'raise_lakh') {
        const n = Math.round(Number(String(a.value).replace(/[^\d.]/g, '')));
        if (!(n > 0 && n < 100000)) bad('Write your ask in lakh, for example 40.');
        await q('update startups set raise_lakh = $1 where id = $2', [n, s.id]);
        return 'Saved.';
      } else if (!Object.hasOwn(STARTUP_TEXT, f)) bad('That field cannot be changed.');
      let v = str(a.value, STARTUP_TEXT[f] || 60);
      if (f === 'name' && v.length < 2) bad('Give your startup a name.');
      if (f === 'deck_url' && v && !/^https:\/\//i.test(v)) bad('Paste a link that starts with https://');
      await q(`update startups set ${f} = $1 where id = $2`, [v, s.id]);
      return 'Saved.';
    }
    case 'setFlag': {
      if (!['deck_private', 'registered'].includes(a.field)) bad('That cannot be changed.');
      await q(`update startups set ${a.field} = $1 where id = $2`, [!!a.value, s.id]);
      return '';
    }
    case 'saveStartup': {
      // Several fields at once, from the setup steps and the profile editors.
      const vals = a.values && typeof a.values === 'object' ? a.values : {};
      const set = {};
      for (const [f, raw] of Object.entries(vals)) {
        if (f === 'sector') {
          if (!SECTORS.includes(raw)) bad('Pick your main sector.');
          set.sector = raw;
        } else if (f === 'sectors_extra') {
          set.sectors_extra = Array.from(new Set((Array.isArray(raw) ? raw : []).filter((x) => SECTORS.includes(x))));
        } else if (f === 'stage') {
          if (!STAGES.includes(raw)) bad('Pick your stage.');
          set.stage = raw;
        } else if (f === 'raise_lakh') {
          if (raw === '' || raw == null) { set.raise_lakh = null; continue; }
          const n = Math.round(Number(String(raw).replace(/[^\d.]/g, '')));
          if (!(n > 0 && n < 100000)) bad('Write your ask in lakh, for example 40.');
          set.raise_lakh = n;
        } else if (f === 'focus') {
          const secs = [set.sector || s.sector, ...(set.sectors_extra || extraSectors(s))].filter(Boolean);
          set.focus = JSON.stringify(Array.from(new Set((Array.isArray(raw) ? raw : []).filter((x) => tagsFor(secs).includes(x)))).slice(0, MAX_FOCUS));
        } else if (f === 'customers') {
          set.customers = JSON.stringify(Array.from(new Set((Array.isArray(raw) ? raw : []).filter((x) => CUSTOMERS.includes(x)))).slice(0, 2));
        } else if (f === 'help') {
          set.help = JSON.stringify(Array.from(new Set((Array.isArray(raw) ? raw : []).filter((x) => HELP.includes(x)))).slice(0, 3));
        } else if (f === 'model') {
          set.model = MODELS.includes(raw) ? raw : '';
        } else if (f === 'traction_stage') {
          set.traction_stage = TRACTION.includes(raw) ? raw : '';
        } else if (f === 'dpiit') {
          const d = cleanDpiit(raw);
          if (String(raw || '').trim() && !d) bad('DPIIT numbers look like DIPP123456.');
          set.dpiit = d;
        } else if (Object.hasOwn(STARTUP_TEXT, f)) {
          const v = str(raw, STARTUP_TEXT[f]);
          if (f === 'name' && v.length < 2) bad('Give your startup a name.');
          if (f === 'deck_url' && v && !/^https:\/\/[^\s]+\.[^\s]+/i.test(v)) bad('Paste a deck link that starts with https://');
          set[f] = v;
        } else bad('That field cannot be changed.');
      }
      const main = set.sector || s.sector;
      if (set.sectors_extra) {
        const ex = set.sectors_extra.filter((x) => x !== main);
        if (ex.length > MAX_EXTRA_SECTORS) bad('Pick up to ' + MAX_EXTRA_SECTORS + ' more sectors.');
        set.sectors_extra = JSON.stringify(ex);
      }
      else if (set.sector) {
        // keep extra sectors, minus the new main one
        let ex = s.sectors_extra; if (typeof ex === 'string') { try { ex = JSON.parse(ex); } catch (e) { ex = []; } }
        set.sectors_extra = JSON.stringify((Array.isArray(ex) ? ex : []).filter((x) => x !== main));
      }
      const dpiitNew = 'dpiit' in set && set.dpiit !== (s.dpiit || '');
      if (dpiitNew) { set.dpiit_ok_at = null; set.dpiit_ok_by = null; }
      const keys = Object.keys(set);
      if (!keys.length) return '';
      if (dpiitNew && set.dpiit && s.hub_id && s.verify_status === 'verified') await notifyHub(s.hub_id, s.name + ' added a DPIIT number. Check it on Startup India.', 'verify');
      await q(`update startups set ${keys.map((k, i) => k + ' = $' + (i + 1)).join(', ')} where id = $${keys.length + 1}`, [...keys.map((k) => set[k]), s.id]);
      return 'Saved.';
    }
    case 'findHub': {
      const code = cleanCode(a.code);
      if (code.length < 4) bad('E-Cell codes have at least 4 letters or numbers.');
      const key = 'code:' + u.id;
      if (await tooManyAttempts(key)) bad('Too many wrong codes. Try again in 15 minutes.');
      const h = await one('select id, name, kind, institution, inst_type, city from hubs where join_code = $1 and is_demo = $2', [code, u.is_demo]);
      if (!h) { await noteFailedAttempt(key); bad('No E-Cell or incubator has that code. Check it with them.'); }
      return { hub: { code, name: h.name, sub: [h.kind, h.institution, h.city].filter(Boolean).join(' · ') } };
    }
    case 'joinHub': {
      const code = cleanCode(a.code);
      const h = await one('select id, name from hubs where join_code = $1 and is_demo = $2', [code, u.is_demo]);
      if (!h) bad('No E-Cell or incubator has that code. Check it with them.');
      if (s.hub_id === h.id && s.verify_status === 'verified') return 'You are already a member of ' + h.name + '.';
      if (s.hub_id === h.id && s.verify_status === 'waiting') return 'Your request is already with ' + h.name + '.';
      const note = str(a.note, 300);
      if (s.hub_id && s.hub_id !== h.id && s.verify_status === 'verified') {
        const old = await one('select name from hubs where id = $1', [s.hub_id]);
        if (old) await notifyHub(s.hub_id, s.name + ' left ' + old.name + ' to join another E-Cell or incubator.', 'verify');
      }
      await q("update startups set hub_id = $1, verify_status = 'waiting', verify_note = '', verified_at = null, join_note = $2, join_at = now() where id = $3", [h.id, note, s.id]);
      await notifyHub(h.id, s.name + ' asked to join with your code.', 'verify');
      return 'Request sent to ' + h.name + '.';
    }
    case 'replyHub': {
      if (!s.hub_id || s.verify_status !== 'asked') bad('There is nothing to reply to.');
      const note = str(a.note, 300);
      if (!note) bad('Write your reply first.');
      await q("update startups set verify_status = 'waiting', join_note = $1, join_at = now() where id = $2", [note, s.id]);
      await notifyHub(s.hub_id, s.name + ' replied to your question.', 'verify');
      return 'Sent. They will look again.';
    }
    case 'leaveHub': {
      if (!s.hub_id) return '';
      const h = await one('select name from hubs where id = $1', [s.hub_id]);
      const was = s.verify_status;
      await q("update startups set hub_id = null, verify_status = 'none', verify_note = '', verified_at = null, join_note = '', join_at = null where id = $1", [s.id]);
      if (was === 'verified' || was === 'waiting' || was === 'asked') await notifyHub(s.hub_id, s.name + (was === 'verified' ? ' left your E-Cell on Venova.' : ' withdrew their request to join.'), 'verify');
      return was === 'verified' ? 'You left ' + (h ? h.name : 'your E-Cell') + '.' : 'Request withdrawn.';
    }
    case 'sendRequest': {
      const inv = await visibleInvestor(a.investorId, u.is_demo);
      if (!inv) bad('That investor is not taking requests right now.');
      const dup = await one('select id, status from requests where startup_id = $1 and investor_id = $2', [s.id, inv.id]);
      if (dup) bad(dup.status === 'expired' ? 'Your request to ' + inv.name + ' closed without an answer. Ask your E-Cell to introduce you instead.' : 'You already sent ' + inv.name + ' a request.');
      const invitedMe = await one('select 1 as x from invites where investor_id = $1 and startup_id = $2', [inv.id, s.id]);
      if (!invitedMe) {
        if (inv.contact_pref === 'intros') bad(inv.name + ' only takes introductions from E-Cells and incubators. Ask yours to introduce you.');
        const got = await one('select count(*)::int as n from requests where investor_id = $1 and via_hub is null and created_at >= $2', [inv.id, weekStart()]);
        if (got.n >= inv.weekly_cap) bad(inv.name + ' takes ' + inv.weekly_cap + ' direct request' + (inv.weekly_cap === 1 ? '' : 's') + ' a week and is full until Monday. Ask your E-Cell for an intro instead.');
      }
      const n = await one('select count(*)::int as n from requests where startup_id = $1 and created_at >= $2', [s.id, weekStart()]);
      if (n.n >= REQUESTS_PER_WEEK) bad('You have used this week\'s ' + REQUESTS_PER_WEEK + ' requests. They reset on Monday.');
      await q('insert into requests (id, startup_id, investor_id, note) values ($1, $2, $3, $4)', [id(), s.id, inv.id, str(a.note, 600)]);
      await notify(inv.id, s.name + ' sent you a request.', 'requests');
      return 'Request sent to ' + inv.name + '.';
    }
    case 'askIntro': {
      if (!s.hub_id || s.verify_status !== 'verified') bad('Join your E-Cell or incubator first. Only they can introduce you.');
      const inv = await visibleInvestor(a.investorId, u.is_demo);
      if (!inv) bad('That investor is not taking introductions right now.');
      const req = await one('select status from requests where startup_id = $1 and investor_id = $2', [s.id, inv.id]);
      if (req && req.status !== 'expired') bad(req.status === 'passed' ? inv.name + ' already passed on your request.' : 'You are already in touch with ' + inv.name + '.');
      const ask = await one('select status from intro_asks where startup_id = $1 and investor_id = $2', [s.id, inv.id]);
      if (ask && ask.status === 'waiting') bad('Your E-Cell already has this ask.');
      const open = await one("select count(*)::int as n from intro_asks where startup_id = $1 and status = 'waiting'", [s.id]);
      if (open.n >= INTRO_ASKS_OPEN) bad('You have ' + INTRO_ASKS_OPEN + ' intro asks waiting. Your E-Cell needs to answer one first.');
      const note = str(a.note, 400);
      if (note.length < 10) bad('Tell your E-Cell why this investor, in a line or two.');
      await q(`insert into intro_asks (id, startup_id, investor_id, hub_id, note) values ($1, $2, $3, $4, $5)
               on conflict (startup_id, investor_id) do update set status = 'waiting', note = excluded.note, hub_id = excluded.hub_id, reply = '', created_at = now(), decided_at = null`,
        [id(), s.id, inv.id, s.hub_id, note]);
      await notifyHub(s.hub_id, s.name + ' asked you to introduce them to ' + inv.name + '.', 'intros');
      const h = await one('select name from hubs where id = $1', [s.hub_id]);
      return 'Asked ' + (h ? h.name : 'your E-Cell') + '. They decide whether to introduce you.';
    }
    case 'withdrawIntro': {
      await q("delete from intro_asks where startup_id = $1 and investor_id = $2 and status = 'waiting'", [s.id, a.investorId]);
      return 'Ask withdrawn.';
    }
    case 'toggleSave': {
      const had = await one('select 1 as x from saved_investors where startup_id = $1 and investor_id = $2', [s.id, a.investorId]);
      if (had) await q('delete from saved_investors where startup_id = $1 and investor_id = $2', [s.id, a.investorId]);
      else await q('insert into saved_investors (startup_id, investor_id) values ($1, $2) on conflict do nothing', [s.id, a.investorId]);
      return '';
    }
  }
  bad('Unknown action.');
}

// ---------------------------------------------------------------- investor
const INV_TEXT = { headline: 80, city: 60, background: 400, linkedin: 200 };

async function investor(u, a) {
  const iv = await one('select * from investors where user_id = $1', [u.id]);
  if (!iv) bad('Your investor profile is missing.');
  const mine = async (requestId) => {
    const r = await one('select r.*, s.owner_id, s.name as startup_name from requests r join startups s on s.id = r.startup_id where r.id = $1 and r.investor_id = $2', [requestId, u.id]);
    if (!r) bad('That request is not yours.');
    return r;
  };
  const startupOk = async (sid) => {
    const s = await one('select id, owner_id, name from startups where id = $1 and is_demo = $2', [sid, u.is_demo]);
    if (!s) bad('That startup is not on Venova.');
    return s;
  };
  const setPipe = (sid, stage, note = '') => q(
    `insert into pipeline (investor_id, startup_id, stage, note) values ($1, $2, $3, $4)
     on conflict (investor_id, startup_id) do update set stage = excluded.stage, note = excluded.note, updated_at = now()`, [u.id, sid, stage, note]);

  switch (a.type) {
    case 'updateInvestor': {
      if (!Object.hasOwn(INV_TEXT, a.field)) bad('That field cannot be changed.');
      await q(`update investors set ${a.field} = $1 where user_id = $2`, [str(a.value, INV_TEXT[a.field]), u.id]);
      return 'Saved.';
    }
    case 'setThesis': {
      const t = a.thesis || {};
      const pick = (arr, allowed) => Array.from(new Set((Array.isArray(arr) ? arr : []).filter((x) => allowed.includes(x))));
      const thesis = { sec: pick(t.sec, SECTORS), stg: pick(t.stg, STAGES), chq: pick(t.chq, CHEQUES.map((c) => c.k)), geo: pick(t.geo, GEO) };
      thesis.tags = pick(t.tags, tagsFor(thesis.sec));
      thesis.cust = pick(t.cust, CUSTOMERS); thesis.model = pick(t.model, MODELS); thesis.help = pick(t.help, HELP);
      thesis.trac = TRACTION.includes(t.trac) ? t.trac : '';
      thesis.strict = {}; STRICT_KEYS.forEach((k) => { if (t.strict && t.strict[k] === true) thesis.strict[k] = true; });
      await q('update investors set thesis = $1 where user_id = $2', [JSON.stringify(thesis), u.id]);
      return '';
    }
    case 'importThesis': {
      if (await overLimit('siteread:' + u.id, 10, 86400)) bad('That is enough reading for today. Try again tomorrow, or fill it in by hand.');
      let text = '', host = '';
      if (a.url) {
        const r = await readSite(a.url);
        if (r.error) bad(r.error);
        text = r.text; host = r.host;
      } else {
        text = str(a.text, 8000);
        if (text.length < 80) bad('Paste a paragraph or two about what you invest in.');
      }
      const got = await readThesis(text);
      const old = typeof iv.thesis === 'string' ? JSON.parse(iv.thesis || '{}') : (iv.thesis || {});
      const merged = Object.assign({}, old);
      let found = 0;
      for (const k of ['sec', 'stg', 'chq', 'geo', 'tags', 'cust', 'model', 'help']) if (got.thesis[k].length) { merged[k] = got.thesis[k]; found++; }
      if (got.thesis.trac) { merged.trac = got.thesis.trac; found++; }
      merged.tags = (merged.tags || []).filter((x) => tagsFor(merged.sec || []).includes(x));
      if (!found) bad(host ? 'Could not find what you invest in on ' + host + '. Paste your thesis text instead.' : 'Could not find what you invest in there. Try a fuller paragraph.');
      await q(`update investors set thesis = $1, site_read_at = now(),
                 website = case when $2 <> '' then $2 else website end,
                 fund_name = case when $3 <> '' then $3 else fund_name end,
                 headline = case when headline in ('', 'Angel investor') and $4 <> '' then $4 else headline end,
                 city = case when city = '' and $5 <> '' then $5 else city end
               where user_id = $6`, [JSON.stringify(merged), host, got.name, got.headline, got.city, u.id]);
      const parts = [got.thesis.sec.length && got.thesis.sec.length + ' sector' + (got.thesis.sec.length === 1 ? '' : 's'), got.thesis.stg.length && 'stages',
        got.thesis.chq.length && 'cheque size', got.thesis.tags.length && 'focus areas', got.thesis.help.length && 'the help you offer'].filter(Boolean);
      return { msg: 'Filled in ' + parts.join(', ').replace(/, ([^,]*)$/, ' and $1') + (host ? ' from ' + host : '') + '. Check them below and change anything.', readBy: got.by };
    }
    case 'setCapacity': {
      const n = Math.max(1, Math.min(12, Math.round(Number(a.value) || 4)));
      await q('update investors set capacity = $1 where user_id = $2', [n, u.id]);
      return '';
    }
    case 'setContact': {
      const pref = CONTACT_PREFS.includes(a.pref) ? a.pref : iv.contact_pref;
      const cap = a.cap == null ? iv.weekly_cap : Math.max(1, Math.min(WEEKLY_CAP_MAX, Math.round(Number(a.cap) || 10)));
      await q('update investors set contact_pref = $1, weekly_cap = $2 where user_id = $3', [pref, cap, u.id]);
      if (!a.pref) return '';
      return pref === 'intros' ? 'Founders now reach you only through an E-Cell or incubator intro.' : 'Founders can send you direct requests as well as intros.';
    }
    case 'setVisible': {
      await q('update investors set visible = $1 where user_id = $2', [!!a.value, u.id]);
      return a.value ? 'Founders can find you again.' : 'Paused. Founders will not see you.';
    }
    case 'openRequest': {
      const r = await mine(a.id);
      if (r.status === 'sent') {
        await q("update requests set status = 'opened' where id = $1", [r.id]);
        await notify(r.owner_id, u.name + ' opened your request.', 'requests');
      }
      return '';
    }
    case 'acceptRequest': {
      const r = await mine(a.id);
      if (r.status === 'accepted') return 'Already accepted.';
      if (r.status === 'closed') bad('This conversation was closed after a report.');
      const used = await one("select count(*)::int as n from requests where investor_id = $1 and status = 'accepted' and decided_at >= $2", [u.id, monthStart()]);
      if (used.n >= iv.capacity) bad('You are at your limit of ' + iv.capacity + ' new conversations this month. Raise it in Your thesis.');
      await q("update requests set status = 'accepted', pass_reason = '', decided_at = now() where id = $1", [r.id]);
      await setPipe(r.startup_id, 'Talking');
      await q('insert into messages (id, request_id, sender_id, body) values ($1, $2, null, $3)', [id(), r.id, u.name + ' accepted the request. Say hello.']);
      await notify(r.owner_id, u.name + ' accepted your request. A chat is open in Messages.', 'messages');
      return 'Accepted. A chat is open in Messages.';
    }
    case 'passRequest': {
      const r = await mine(a.id);
      if (!['sent', 'opened', 'expired'].includes(r.status)) bad('This request is already answered.');
      const reason = str(a.reason, 120);
      if (!reason) bad('Pick a reason so the founder knows why.');
      await q("update requests set status = 'passed', pass_reason = $1, decided_at = now() where id = $2", [reason, r.id]);
      await setPipe(r.startup_id, 'Passed', 'Passed: ' + reason.toLowerCase());
      await notify(r.owner_id, u.name + ' passed on your request: ' + reason + '.', 'requests');
      return 'Sent. They see your reason.';
    }
    case 'scheduleMeeting': {
      const r = await mine(a.requestId);
      if (r.status !== 'accepted') bad('Accept the request first.');
      const d = istDate(a.date, a.time);
      if (d.getTime() < Date.now()) bad('Pick a time in the future.');
      await q('insert into meetings (id, request_id, starts_at, title) values ($1, $2, $3, $4)', [id(), r.id, d, 'Call with ' + r.startup_name]);
      await q('insert into messages (id, request_id, sender_id, body) values ($1, $2, null, $3)', [id(), r.id, 'Call booked for ' + when(d) + ' (India time).']);
      await notify(r.owner_id, u.name + ' booked a call for ' + when(d) + '.', 'messages');
      return 'Call booked for ' + when(d) + '.';
    }
    case 'askMove': {
      const m = await one('select m.*, r.investor_id, r.id as rid, s.owner_id from meetings m join requests r on r.id = m.request_id join startups s on s.id = r.startup_id where m.id = $1', [a.meetingId]);
      if (!m || m.investor_id !== u.id) bad('That meeting is not yours.');
      await q("update meetings set status = 'move_asked' where id = $1", [m.id]);
      await q('insert into messages (id, request_id, sender_id, body) values ($1, $2, $3, $4)',
        [id(), m.rid, u.id, 'Could we move our call on ' + when(m.starts_at) + '? Suggest a time that suits you.']);
      await notify(m.owner_id, u.name + ' asked to move your call.', 'messages');
      return 'Asked in your chat.';
    }
    case 'pipeSet': {
      const s = await startupOk(a.startupId);
      const stage = a.stage;
      if (!['Saved', 'Talking', 'Diligence', 'Invested', 'Passed'].includes(stage)) bad('Unknown stage.');
      await setPipe(s.id, stage, stage === 'Passed' ? str(a.note || 'Passed', 120) : '');
      if (stage === 'Diligence') await notify(s.owner_id, u.name + ' moved ' + s.name + ' into diligence.', 'home');
      if (stage === 'Invested') await notify(s.owner_id, u.name + ' marked ' + s.name + ' as invested. Congratulations!', 'home');
      return stage === 'Saved' ? 'Saved to your pipeline.' : '';
    }
    case 'invite': {
      const s = await startupOk(a.startupId);
      await q('insert into invites (investor_id, startup_id) values ($1, $2) on conflict do nothing', [u.id, s.id]);
      await notify(s.owner_id, u.name + ' invited you to send them a request.', 'matches');
      return 'Invited. ' + s.name + ' can now send you a request.';
    }
    case 'follow': {
      const h = await one('select id from hubs where id = $1 and is_demo = $2', [a.hubId, u.is_demo]);
      if (!h) bad('Not found.');
      if (a.on) await q('insert into follows (investor_id, hub_id) values ($1, $2) on conflict do nothing', [u.id, h.id]);
      else await q('delete from follows where investor_id = $1 and hub_id = $2', [u.id, h.id]);
      return '';
    }
    case 'rsvp': {
      if (!['Going', 'Maybe', "Can't go"].includes(a.status)) bad('Unknown answer.');
      const d = await one('select d.id, d.hub_id, d.title from demo_days d join hubs h on h.id = d.hub_id where d.id = $1 and h.is_demo = $2', [a.demoDayId, u.is_demo]);
      if (!d) bad('That demo day is not open.');
      await q(`insert into rsvps (demo_day_id, investor_id, status) values ($1, $2, $3)
               on conflict (demo_day_id, investor_id) do update set status = excluded.status`, [d.id, u.id, a.status]);
      await notifyHub(d.hub_id, u.name + ' answered ' + a.status + ' for ' + d.title + '.', 'demo');
      return '';
    }
    case 'addPortfolio': {
      const name = str(a.name, 80);
      if (!name) bad('Add the startup\'s name.');
      await q('insert into portfolio (id, investor_id, name, detail, year) values ($1, $2, $3, $4, $5)', [id(), u.id, name, str(a.detail, 120), str(a.year, 10)]);
      return 'Added.';
    }
    case 'removePortfolio': {
      await q('delete from portfolio where id = $1 and investor_id = $2', [a.id, u.id]);
      return '';
    }
  }
  bad('Unknown action.');
}

// ---------------------------------------------------------------- E-Cell or incubator
const HUB_TEXT = { name: 100, institution: 120, city: 60, website: 200, about: 400, contact_email: 200 };

async function hub(u, a) {
  const h = await one('select h.* from hub_members m join hubs h on h.id = m.hub_id where m.user_id = $1', [u.id]);
  if (!h) bad('Your E-Cell or incubator profile is missing.');
  const inCohort = async (sid) => {
    const s = await one('select s.*, u.id as uid from startups s join users u on u.id = s.owner_id where s.id = $1 and s.hub_id = $2', [sid, h.id]);
    if (!s) bad('That startup did not apply to you.');
    return s;
  };
  switch (a.type) {
    case 'updateHub': {
      const f = a.field;
      if (f === 'kind') { if (!HUB_KINDS.includes(a.value)) bad('Pick one of the options.'); }
      else if (f === 'inst_type') { if (!INST_TYPES.includes(a.value)) bad('Pick one of the options.'); }
      else if (f === 'public') { await q('update hubs set public = $1 where id = $2', [!!a.value, h.id]); return ''; }
      else if (!Object.hasOwn(HUB_TEXT, f)) bad('That field cannot be changed.');
      const v = str(a.value, HUB_TEXT[f] || 60);
      if (f === 'name' && v.length < 2) bad('Add a name.');
      if (f === 'contact_email' && v && !validEmail(v)) bad('That email does not look right.');
      await q(`update hubs set ${f} = $1 where id = $2`, [v, h.id]);
      return 'Saved.';
    }
    case 'regenCode': {
      for (let k = 0; k < 5; k++) {
        const code = newJoinCode();
        try { await q('update hubs set join_code = $1 where id = $2', [code, h.id]); return 'New code: ' + code + '. The old one no longer works.'; } catch (e) { /* taken */ }
      }
      bad('Could not make a new code. Try again.');
    }
    case 'setCode': {
      const code = cleanCode(a.code);
      if (code.length < 4 || code.length > 12) bad('Use 4 to 12 letters or numbers.');
      if (code.startsWith('DEMO')) bad('Codes starting with DEMO are kept for demo accounts. Try another.');
      const taken = await one('select id from hubs where join_code = $1 and id <> $2', [code, h.id]);
      if (taken) bad('Another E-Cell or incubator uses that code. Try another.');
      await q('update hubs set join_code = $1 where id = $2', [code, h.id]);
      return 'Your code is now ' + code + '.';
    }
    case 'verify': {
      const s = await inCohort(a.startupId);
      await q("update startups set verify_status = 'verified', verify_note = '', verified_at = now() where id = $1", [s.id]);
      await notify(s.uid, h.name + ' accepted ' + s.name + '. You are verified, and investors now see their badge on your profile.', 'ecell');
      return s.name + ' is in, and verified.';
    }
    case 'askMore': {
      const s = await inCohort(a.startupId);
      const note = str(a.note || 'Proof of enrolment or employment for every founder', 200);
      await q("update startups set verify_status = 'asked', verify_note = $1 where id = $2", [note, s.id]);
      await notify(s.uid, h.name + ' asked: ' + (/[.?!]$/.test(note) ? note : note + '.') + ' Reply from Your E-Cell.', 'ecell');
      return 'Asked. The founder sees your note.';
    }
    case 'decline': {
      const s = await inCohort(a.startupId);
      await q("update startups set verify_status = 'declined' where id = $1", [s.id]);
      await notify(s.uid, h.name + ' did not accept ' + s.name + '. You can join with another code.', 'ecell');
      return 'Declined.';
    }
    case 'introduce': {
      const s = await inCohort(a.startupId);
      if (s.verify_status !== 'verified') bad('Verify ' + s.name + ' before you introduce them.');
      const inv = await visibleInvestor(a.investorId, u.is_demo);
      if (!inv) bad('That investor is not taking introductions right now.');
      const endorsement = str(a.note, 400);
      if (endorsement.length < 10) bad('Write a line on why you back ' + s.name + '.');
      const made = await one('select count(*)::int as n from requests where via_hub = $1 and intro_at >= $2', [h.id, weekStart()]);
      if (made.n >= HUB_INTROS_PER_WEEK) bad('You have made ' + HUB_INTROS_PER_WEEK + ' intros this week. More on Monday, so each one stays worth something.');
      const req = await one('select id, status, via_hub from requests where startup_id = $1 and investor_id = $2', [s.id, inv.id]);
      const ask = await one('select id, note from intro_asks where startup_id = $1 and investor_id = $2', [s.id, inv.id]);
      if (req && req.status === 'accepted') bad(s.name + ' is already talking with ' + inv.name + '.');
      if (req && req.status === 'passed') bad(inv.name + ' already passed on ' + s.name + '.');
      if (req && req.status === 'closed') bad('That conversation was closed after a report.');
      if (req && req.via_hub) bad('Already introduced.');
      if (req) {
        await q(`update requests set via_hub = $1, endorsement = $2, intro_at = now(),
                   status = case when status = 'expired' then 'sent' else status end,
                   created_at = case when status = 'expired' then now() else created_at end,
                   decided_at = case when status = 'expired' then null else decided_at end
                 where id = $3`, [h.id, endorsement, req.id]);
      } else {
        await q('insert into requests (id, startup_id, investor_id, note, via_hub, endorsement, intro_at) values ($1, $2, $3, $4, $5, $6, now())',
          [id(), s.id, inv.id, ask ? ask.note : '', h.id, endorsement]);
      }
      if (ask) await q("update intro_asks set status = 'done', decided_at = now() where id = $1", [ask.id]);
      await notify(inv.id, h.name + ' introduced ' + s.name + ': “' + (endorsement.length > 140 ? endorsement.slice(0, 137) + '…' : endorsement) + '”', 'requests');
      await notify(s.uid, h.name + ' introduced you to ' + inv.name + '. Follow it in Requests.', 'requests');
      return 'Introduced. ' + inv.name + ' sees your note first.';
    }
    case 'declineIntro': {
      const ask = await one(
        `select a.id, s.owner_id, u.name as investor_name from intro_asks a join startups s on s.id = a.startup_id join users u on u.id = a.investor_id
         where a.id = $1 and a.hub_id = $2 and a.status = 'waiting'`, [a.askId, h.id]);
      if (!ask) bad('That ask is not waiting any more.');
      const reply = str(a.reason, 200);
      if (!reply) bad('Pick a reason so the founder knows what to work on.');
      await q("update intro_asks set status = 'declined', reply = $1, decided_at = now() where id = $2", [reply, ask.id]);
      await notify(ask.owner_id, h.name + ' will not introduce you to ' + ask.investor_name + ' yet: ' + reply.replace(/[.]$/, '') + '.', 'requests');
      return 'Sent. They see your reason.';
    }
    case 'dpiitCheck': {
      const s = await inCohort(a.startupId);
      if (!s.dpiit) bad(s.name + ' has not added a DPIIT number.');
      if (a.on === false) {
        await q('update startups set dpiit_ok_at = null, dpiit_ok_by = null where id = $1', [s.id]);
        return 'Check removed.';
      }
      await q('update startups set dpiit_ok_at = now(), dpiit_ok_by = $1 where id = $2', [h.id, s.id]);
      await notify(s.uid, h.name + ' checked your DPIIT recognition. Investors now see it on your profile.', 'profile');
      return 'Marked as checked. Investors see the DPIIT badge.';
    }
    case 'reopen': {
      const s = await inCohort(a.startupId);
      await q("update startups set verify_status = 'waiting' where id = $1", [s.id]);
      return 'Back in Waiting.';
    }
    case 'nudge': {
      const s = await inCohort(a.startupId);
      const r = readinessParts(s);
      const missing = READINESS_ITEMS.filter((it) => !r.has[it.k] && it.k !== 'verified').map((it) => it.t.toLowerCase());
      if (!missing.length) bad('Nothing is missing.');
      await notify(s.uid, h.name + ' suggests you add: ' + missing.join(', ') + '.', 'ready');
      return 'Nudged. They see it on their home page.';
    }
    case 'hubInvite': {
      const email = cleanEmail(a.email);
      if (!validEmail(email)) bad('Add a full email address, with an @.');
      await q('insert into hub_invites (hub_id, email) values ($1, $2) on conflict do nothing', [h.id, email]);
      const ex = await one("select id from users where email = $1 and role = 'investor' and is_demo = $2", [email, u.is_demo]);
      if (ex) {
        await q('insert into follows (investor_id, hub_id) values ($1, $2) on conflict do nothing', [ex.id, h.id]);
        await notify(ex.id, h.name + ' added you to their investor network.', 'ecells');
        return 'They are on Venova, so they now follow you.';
      }
      return 'Added. Share your invite link with them to join.';
    }
    case 'teamInvite': {
      const email = cleanEmail(a.email);
      if (!validEmail(email)) bad('Add a full email address, with an @.');
      await q('insert into hub_team_invites (hub_id, email) values ($1, $2) on conflict do nothing', [h.id, email]);
      return 'Added. They join with your team link.';
    }
    case 'createDemoDay': {
      const title = str(a.title, 80) || 'Demo day';
      const d = istDate(a.date, a.time);
      if (d.getTime() < Date.now()) bad('Pick a date in the future.');
      await q('insert into demo_days (id, hub_id, title, starts_at, venue) values ($1, $2, $3, $4, $5)', [id(), h.id, title, d, str(a.venue, 120)]);
      return title + ' is planned.';
    }
    case 'lineupToggle': {
      const d = await one('select id from demo_days where id = $1 and hub_id = $2', [a.demoDayId, h.id]);
      if (!d) bad('That demo day is not yours.');
      const s = await inCohort(a.startupId);
      const has = await one('select 1 as x from lineup where demo_day_id = $1 and startup_id = $2', [d.id, s.id]);
      if (has) { await q('delete from lineup where demo_day_id = $1 and startup_id = $2', [d.id, s.id]); return ''; }
      if (s.verify_status !== 'verified') bad('Verify ' + s.name + ' first.');
      const n = await one('select count(*)::int as n, coalesce(max(position), 0) as p from lineup where demo_day_id = $1', [d.id]);
      if (n.n >= 10) bad('A line-up holds 10 startups.');
      await q('insert into lineup (demo_day_id, startup_id, position) values ($1, $2, $3)', [d.id, s.id, n.p + 1]);
      await notify(s.uid, s.name + ' is in the line-up for ' + h.name + '\'s demo day.', 'home');
      return '';
    }
    case 'shareDemoDay': {
      const d = await one('select id, title, starts_at from demo_days where id = $1 and hub_id = $2', [a.demoDayId, h.id]);
      if (!d) bad('That demo day is not yours.');
      await q('update demo_days set shared = true where id = $1', [d.id]);
      const fol = await q('select investor_id from follows where hub_id = $1', [h.id]);
      for (const f of fol) await notify(f.investor_id, h.name + ' shared the line-up for ' + d.title + ' on ' + fmtDate(d.starts_at, { day: 'numeric', month: 'short' }) + '.', 'ecells');
      return 'Sent to ' + fol.length + (fol.length === 1 ? ' investor.' : ' investors.');
    }
    case 'deleteDemoDay': {
      await q('delete from demo_days where id = $1 and hub_id = $2', [a.demoDayId, h.id]);
      return 'Removed.';
    }
  }
  bad('Unknown action.');
}

export async function runAction(u, a) {
  try {
    if (!a || typeof a.type !== 'string') bad('Unknown action.');
    let msg = await account(u, a);
    if (msg === null) {
      if (u.role === 'founder') msg = await founder(u, a);
      else if (u.role === 'investor') msg = await investor(u, a);
      else msg = await hub(u, a);
    }
    if (msg && typeof msg === 'object') return Object.assign({ ok: true }, msg);
    return { ok: true, msg: msg || '' };
  } catch (e) {
    if (e instanceof Bad) return { ok: false, error: e.message };
    console.error(e);
    return { ok: false, error: 'Something went wrong. Please try again.' };
  }
}

import { q, one, id } from './db';
import { hashPassword, weakPassword } from './auth';
import { cleanEmail, validEmail, newJoinCode, cleanCode } from './logic';

const str = (v, max) => String(v == null ? '' : v).trim().slice(0, max);

// Creates the account and its profile. Returns the user row or { error }.
export async function signUp(body) {
  const role = body.role === 'institution' ? 'hub' : body.role;
  if (!['founder', 'investor', 'hub'].includes(role)) return { error: 'Choose founder, investor, or E-Cell or incubator.' };
  const name = str(body.name, 80);
  const email = cleanEmail(body.email);
  const password = String(body.password || '');
  const org = str(body.org, 100);
  if (name.length < 2) return { error: 'Add your full name.' };
  if (!validEmail(email)) return { error: 'That email does not look right.' };
  if (weakPassword(password)) return { error: weakPassword(password) };
  if (!body.agree) return { error: 'Please agree to the Terms of Use and Privacy Policy.' };
  if (role === 'founder' && org.length < 2) return { error: 'Add your startup\'s name.' };
  if (role === 'hub' && !body.team && org.length < 2) return { error: 'Add your E-Cell or incubator\'s name.' };
  if (await one('select id from users where email = $1', [email])) return { error: 'An account with this email already exists. Log in instead.' };

  // A founder can join their E-Cell or incubator with its code (or an older invite link with its id).
  const code = cleanCode(body.code);
  let hubId = null;
  if (role === 'founder' && code) {
    hubId = await one('select id, name from hubs where join_code = $1 and is_demo = false', [code]);
    if (!hubId) return { error: 'No E-Cell or incubator has the code ' + code + '. Check it, or leave it empty and add it later.' };
  } else if (body.hub) {
    hubId = await one('select id, name from hubs where id = $1 and is_demo = false', [body.hub]);
  }

  const uid = id();
  await q('insert into users (id, role, email, name, password_hash) values ($1, $2, $3, $4, $5)', [uid, role, email, name, await hashPassword(password)]);

  if (role === 'founder') {
    await q('insert into startups (id, owner_id, name, hub_id, verify_status, join_at) values ($1, $2, $3, $4, $5, $6)',
      [id(), uid, org, hubId ? hubId.id : null, hubId ? 'waiting' : 'none', hubId ? new Date() : null]);
    if (hubId) {
      const mem = await q('select user_id from hub_members where hub_id = $1', [hubId.id]);
      for (const m of mem) await q('insert into notices (id, user_id, body, page) values ($1, $2, $3, $4)', [id(), m.user_id, org + ' signed up and asked to join with your code.', 'verify']);
    }
  } else if (role === 'investor') {
    await q('insert into investors (user_id, linkedin) values ($1, $2)', [uid, org]);
    const fromInvites = await q('select hub_id from hub_invites where email = $1', [email]);
    const hubs = new Set(fromInvites.map((x) => x.hub_id));
    if (hubId) hubs.add(hubId.id);
    for (const h of hubs) await q('insert into follows (investor_id, hub_id) values ($1, $2) on conflict do nothing', [uid, h]);
  } else {
    // the team link carries a secret per E-Cell (not its public id), and the email must also be on the invite list
    const team = body.team ? await one('select h.id from hub_team_invites t join hubs h on h.id = t.hub_id where h.team_token = $1 and t.email = $2', [String(body.team).slice(0, 80), email]) : null;
    if (body.team && !team) {
      await q('delete from users where id = $1', [uid]);
      return { error: 'This team link does not match an invite for ' + email + '. Ask your team admin to add you and send you the current team link.' };
    }
    if (team) {
      await q("insert into hub_members (hub_id, user_id, role) values ($1, $2, 'Member')", [team.id, uid]);
      await q('delete from hub_team_invites where hub_id = $1 and email = $2', [team.id, email]);
    } else {
      const hid = id();
      let made = false;
      for (let k = 0; k < 5 && !made; k++) {
        try { await q('insert into hubs (id, owner_id, name, contact_email, join_code) values ($1, $2, $3, $4, $5)', [hid, uid, org, email, newJoinCode()]); made = true; } catch (e) { if (k === 4) throw e; }
      }
      await q("insert into hub_members (hub_id, user_id, role) values ($1, $2, 'Admin')", [hid, uid]);
    }
  }
  return one('select id, role, email, name, is_demo, session_version from users where id = $1', [uid]);
}

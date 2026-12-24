// Database access. Production uses Postgres through Neon's serverless driver
// (DATABASE_URL). Without DATABASE_URL, local development uses PGlite, a real
// Postgres that stores its files in ./.pglite.
import { SCHEMA, SCHEMA_VERSION } from './schema';

let dbPromise = null;

async function connect() {
  const url = process.env.DATABASE_URL || process.env.POSTGRES_URL;
  let db;
  if (url) {
    const { neon } = await import('@neondatabase/serverless');
    const sql = neon(url);
    db = { query: (text, params = []) => sql.query(text, params) };
  } else {
    if (process.env.VERCEL) throw new Error('DATABASE_URL is not set');
    const { PGlite } = await import('@electric-sql/pglite');
    const pg = new PGlite(process.env.PGLITE_DIR || './.pglite');
    await pg.waitReady;
    let chain = Promise.resolve();
    // PGlite runs one query at a time; queue them.
    db = {
      query: (text, params = []) => {
        const run = chain.then(() => pg.query(text, params)).then((r) => r.rows);
        chain = run.catch(() => {});
        return run;
      }
    };
  }
  await ensureSchema(db);
  return db;
}

async function ensureSchema(db) {
  let current = null;
  try {
    const rows = await db.query("select v from venova_meta where k = 'schema'");
    current = rows[0] ? Number(rows[0].v) : null;
  } catch (e) {
    current = null;
  }
  if (current === SCHEMA_VERSION) return;
  for (const stmt of SCHEMA) await db.query(stmt);
  // every E-Cell or incubator needs a join code
  const { newJoinCode } = await import('./logic');
  const noCode = await db.query('select id from hubs where join_code is null');
  for (const h of noCode) {
    for (let k = 0; k < 5; k++) {
      try { await db.query('update hubs set join_code = $1 where id = $2', [newJoinCode(), h.id]); break; } catch (e) { /* taken, try another */ }
    }
  }
  await db.query(
    "insert into venova_meta (k, v) values ('schema', $1) on conflict (k) do update set v = excluded.v",
    [String(SCHEMA_VERSION)]
  );
}

export function getDb() {
  if (!dbPromise) dbPromise = connect().catch((e) => { dbPromise = null; throw e; });
  return dbPromise;
}

export async function q(text, params) {
  const db = await getDb();
  return db.query(text, params);
}

export async function one(text, params) {
  const rows = await q(text, params);
  return rows[0] || null;
}

// Holds short locks (one row per key) while a limited action runs, so two requests sent at the same
// moment cannot both read "2 of 3 used" and both go through. A lock left by a crashed request expires.
export async function withLocks(keys, fn) {
  const held = [];
  try {
    for (const k of Array.from(new Set(keys)).sort()) {
      let got = false;
      for (let i = 0; i < 25 && !got; i++) {
        got = !!(await one('insert into locks (key) values ($1) on conflict do nothing returning key', [k]));
        if (!got) {
          await q("delete from locks where key = $1 and at < now() - interval '15 seconds'", [k]);
          await new Promise((r) => setTimeout(r, 80 + Math.random() * 120));
        }
      }
      if (!got) return { busy: true };
      held.push(k);
    }
    return { value: await fn() };
  } finally {
    for (const k of held) await q('delete from locks where key = $1', [k]).catch(() => {});
  }
}

export function id() {
  return crypto.randomUUID();
}

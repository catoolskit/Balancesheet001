# Split out of app.py on 03-Dec-2026. Code moved unchanged.
# 05-Dec-2026: plan validity enforced (Option B) —
#   after validity_end, uploads_remaining() = 0 (all premium tools blocked);
#   on recharge, the unused (expired) uploads are added back.
#   Free plan and admin have no validity_end, so they never expire.
# 05-Dec-2026: "suspended" column (added automatically by init_db),
#   is_suspended / set_suspended / set_password for the admin panel.
from datetime import datetime
from datetime import timedelta
from flask import g
import hashlib

from settings import (
    ADMIN_PASSWORD,
    ADMIN_USERNAME,
    DATABASE_URL,
    DB_PATH,
    PLANS,
    UPLOAD_VALIDITY_DAYS,
    USE_POSTGRES,
)
from web import app


if USE_POSTGRES:
    import psycopg2
    import psycopg2.extras
else:
    import sqlite3

# ══════════════════════════════════════════════════════════════════════════════
#  DATABASE — PostgreSQL (Supabase) with SQLite fallback for local dev
# ══════════════════════════════════════════════════════════════════════════════

def get_db():
    if "db" not in g:
        if USE_POSTGRES:
            g.db = psycopg2.connect(DATABASE_URL)
            g.db.autocommit = False
        else:
            g.db = sqlite3.connect(DB_PATH, detect_types=sqlite3.PARSE_DECLTYPES)
            g.db.row_factory = sqlite3.Row
    return g.db

@app.teardown_appcontext
def close_db(e=None):
    db = g.pop("db", None)
    if db:
        try: db.close()
        except: pass

def _db_fetchone(sql, params=()):
    db = get_db()
    if USE_POSTGRES:
        cur = db.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
        cur.execute(sql, params)
        row = cur.fetchone()
        cur.close()
        return row
    else:
        return db.execute(sql, params).fetchone()

def _db_fetchall(sql, params=()):
    db = get_db()
    if USE_POSTGRES:
        cur = db.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
        cur.execute(sql, params)
        rows = cur.fetchall()
        cur.close()
        return rows
    else:
        return db.execute(sql, params).fetchall()

def _db_execute(sql, params=()):
    db = get_db()
    if USE_POSTGRES:
        cur = db.cursor()
        cur.execute(sql, params)
        cur.close()
        db.commit()
    else:
        db.execute(sql, params)
        db.commit()

def _placeholder(n=1):
    """Return the correct placeholder for the DB driver: %s for PG, ? for SQLite."""
    return "%s" if USE_POSTGRES else "?"

def _ph(sql_with_qmarks):
    """Convert ? placeholders to %s for PostgreSQL."""
    if USE_POSTGRES:
        return sql_with_qmarks.replace("?", "%s")
    return sql_with_qmarks

def init_db():
    if USE_POSTGRES:
        conn = psycopg2.connect(DATABASE_URL)
        cur = conn.cursor()
        cur.execute("""CREATE TABLE IF NOT EXISTS users (
            id            SERIAL PRIMARY KEY,
            username      TEXT    UNIQUE NOT NULL,
            password      TEXT    NOT NULL,
            plan          TEXT    NOT NULL DEFAULT 'free',
            is_admin      INTEGER NOT NULL DEFAULT 0,
            uploads_total INTEGER NOT NULL DEFAULT 2,
            uploads_used  INTEGER NOT NULL DEFAULT 0,
            validity_end  TEXT,
            created_at    TEXT    NOT NULL)""")
        cur.execute("""CREATE TABLE IF NOT EXISTS usage_log (
            id           SERIAL PRIMARY KEY,
            user_id      INTEGER NOT NULL REFERENCES users(id),
            filename     TEXT,
            processed_at TEXT    NOT NULL)""")
        # Supabase Data API grants (required from Oct 30 2026)
        for _tbl in ("users", "usage_log"):
            for _role in ("authenticated", "service_role"):
                try:
                    cur.execute(
                        f"GRANT SELECT, INSERT, UPDATE, DELETE "
                        f"ON public.{_tbl} TO {_role}"
                    )
                except Exception:
                    pass  # role may not exist in non-Supabase PG
        # Insert admin if not exists
        cur.execute("SELECT id FROM users WHERE username=%s", (ADMIN_USERNAME,))
        if not cur.fetchone():
            cur.execute("""INSERT INTO users
                (username,password,plan,is_admin,uploads_total,uploads_used,created_at)
                VALUES (%s,%s,'firm',1,999999,0,%s)""",
                (ADMIN_USERNAME, _hash(ADMIN_PASSWORD), datetime.utcnow().isoformat()))
        conn.commit()
        # 05-Dec-2026: suspended column (safe to run every start)
        try:
            cur.execute("ALTER TABLE users ADD COLUMN IF NOT EXISTS suspended INTEGER NOT NULL DEFAULT 0")
            conn.commit()
        except Exception:
            conn.rollback()
        cur.close()
        conn.close()
    else:
        db = sqlite3.connect(DB_PATH)
        db.execute("""CREATE TABLE IF NOT EXISTS users (
            id            INTEGER PRIMARY KEY AUTOINCREMENT,
            username      TEXT    UNIQUE NOT NULL,
            password      TEXT    NOT NULL,
            plan          TEXT    NOT NULL DEFAULT 'free',
            is_admin      INTEGER NOT NULL DEFAULT 0,
            uploads_total INTEGER NOT NULL DEFAULT 2,
            uploads_used  INTEGER NOT NULL DEFAULT 0,
            validity_end  TEXT,
            created_at    TEXT    NOT NULL)""")
        db.execute("""CREATE TABLE IF NOT EXISTS usage_log (
            id           INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id      INTEGER NOT NULL,
            filename     TEXT,
            processed_at TEXT    NOT NULL,
            FOREIGN KEY(user_id) REFERENCES users(id))""")
        db.execute("""INSERT OR IGNORE INTO users
            (username,password,plan,is_admin,uploads_total,uploads_used,created_at)
            VALUES (?,?,'firm',1,999999,0,?)""",
            (ADMIN_USERNAME, _hash(ADMIN_PASSWORD), datetime.utcnow().isoformat()))
        # 05-Dec-2026: suspended column (SQLite has no IF NOT EXISTS here)
        try:
            db.execute("ALTER TABLE users ADD COLUMN suspended INTEGER NOT NULL DEFAULT 0")
        except sqlite3.OperationalError:
            pass  # column already exists
        db.commit()
        db.close()

def _hash(p): return hashlib.sha256(p.encode("utf-8")).hexdigest()
def get_user_by_name(u): return _db_fetchone(_ph("SELECT * FROM users WHERE username=?"), (u,))
def get_user_by_id(i):   return _db_fetchone(_ph("SELECT * FROM users WHERE id=?"), (i,))


# ── Plan validity (05-Dec-2026, Option B) ────────────────────────────────────
def _parse_dt(value):
    """validity_end is stored as an ISO text string; return datetime or None."""
    if not value:
        return None
    if isinstance(value, datetime):
        return value
    try:
        return datetime.fromisoformat(str(value).strip().replace("Z", ""))
    except Exception:
        return None

def is_expired(user):
    """True only when the plan has a validity date and it has passed."""
    end = _parse_dt(user["validity_end"])
    return bool(end and datetime.utcnow() > end)

def uploads_unused(user):
    """Uploads bought but not used — ignores validity (used for carry-forward)."""
    return max(0, user["uploads_total"] - user["uploads_used"])

def uploads_remaining(user):
    """Uploads the user can use right now — 0 once the plan has expired."""
    if is_expired(user):
        return 0
    return uploads_unused(user)

def no_upload_message(user):
    """Message shown when a premium tool is blocked."""
    contact = " Recharge from the Pricing page or WhatsApp +91 84276 51580."
    if is_expired(user):
        end = _parse_dt(user["validity_end"])
        n = uploads_unused(user)
        back = (f" Your {n} unused upload{'s' if n != 1 else ''} will be added back"
                f" when you recharge.") if n else ""
        return f"Your plan expired on {end.strftime('%d/%m/%Y')}.{back}{contact}"
    return "No uploads left." + contact


# ── Suspend / password (05-Dec-2026) ─────────────────────────────────────────
def is_suspended(user):
    try:
        return bool(user["suspended"])
    except (KeyError, IndexError):
        return False

def set_suspended(user_id, flag):
    _db_execute(_ph("UPDATE users SET suspended=? WHERE id=?"), (1 if flag else 0, user_id))

def set_password(user_id, password):
    _db_execute(_ph("UPDATE users SET password=? WHERE id=?"), (_hash(password), user_id))


def log_usage(user_id, filename):
    _db_execute(_ph("UPDATE users SET uploads_used=uploads_used+1 WHERE id=?"), (user_id,))
    _db_execute(_ph("INSERT INTO usage_log (user_id,filename,processed_at) VALUES (?,?,?)"),
               (user_id, filename, datetime.utcnow().isoformat()))

def add_uploads(user_id, plan_key):
    user    = get_user_by_id(user_id)
    extra   = PLANS[plan_key]["uploads"]
    rem     = uploads_unused(user)   # Option B: expired leftovers carry forward
    new_tot = user["uploads_used"] + rem + extra
    validity = (datetime.utcnow() + timedelta(days=UPLOAD_VALIDITY_DAYS)).isoformat()
    _db_execute(_ph("UPDATE users SET plan=?,uploads_total=?,validity_end=? WHERE id=?"),
               (plan_key, new_tot, validity, user_id))

def create_user(username, password, plan_key):
    uploads  = PLANS[plan_key]["uploads"]
    validity = None if plan_key == "free" else (datetime.utcnow() + timedelta(days=UPLOAD_VALIDITY_DAYS)).isoformat()
    _db_execute(_ph("""INSERT INTO users
        (username,password,plan,is_admin,uploads_total,uploads_used,validity_end,created_at)
        VALUES (?,?,?,0,?,0,?,?)"""),
        (username, _hash(password), plan_key, uploads, validity, datetime.utcnow().isoformat()))

def del_user(uid):
    _db_execute(_ph("DELETE FROM usage_log WHERE user_id=?"), (uid,))
    _db_execute(_ph("DELETE FROM users WHERE id=?"), (uid,))

def all_users(): return _db_fetchall("SELECT * FROM users ORDER BY id")

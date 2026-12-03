# Split out of app.py on 03-Dec-2026. Code moved unchanged.
import os



# ── Database driver selection ────────────────────────────────────────────────
# If DATABASE_URL is set (Supabase/PostgreSQL), use psycopg2.
# Otherwise, fall back to SQLite for local development.
DATABASE_URL = os.environ.get("DATABASE_URL")
USE_POSTGRES = bool(DATABASE_URL)

UPLOAD_DIR = "/tmp/bs_uploads"
OUTPUT_DIR = "/tmp/bs_outputs"
DB_PATH    = os.environ.get("DB_PATH", "users.db")
os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

FREE_UPLOADS         = 2
UPLOAD_VALIDITY_DAYS = 90

ADMIN_USERNAME = os.environ.get("ADMIN_USERNAME", "admin")
ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "changeme")
CONTACT_EMAIL  = os.environ.get("CONTACT_EMAIL", "support@catoolkit.in")
CONTACT_UPI    = os.environ.get("CONTACT_UPI", "")

PLANS = {
    "free":     {"label": "Free",         "uploads": 2,   "price": 0},
    "starter":  {"label": "Starter",      "uploads": 10,  "price": 60},
    "standard": {"label": "Standard",     "uploads": 25,  "price": 130},
    "pro":      {"label": "Professional", "uploads": 60,  "price": 270},
    "firm":     {"label": "Firm",         "uploads": 150, "price": 600},
    "ca":       {"label": "CA Firm",      "uploads": 500, "price": 1000},
}

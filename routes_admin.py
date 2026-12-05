# Split out of app.py on 03-Dec-2026. Code moved unchanged.
# 05-Dec-2026: admin panel for plan validity (Option B) —
#   /admin passes expired / unused / DD/MM/YYYY dates / plan labels + nav context
#   /admin/extend  → +90 days validity, plan and uploads unchanged
#   /admin/addplan → message shows real total (unused + new pack) and new date
from datetime import datetime, timedelta
from flask import redirect
from flask import render_template_string
from flask import request
from flask import session
from flask import url_for
import re

from auth import admin_required, user_ctx
from database import (
    _db_execute,
    _parse_dt,
    _ph,
    add_uploads,
    all_users,
    create_user,
    del_user,
    get_user_by_id,
    get_user_by_name,
    is_expired,
    uploads_remaining,
    uploads_unused,
)
from pages.admin import ADMIN_T
from settings import PLANS, UPLOAD_VALIDITY_DAYS
from web import app


def _dmy(value):
    dt = _parse_dt(value)
    return dt.strftime("%d/%m/%Y") if dt else ""


# ══════════════════════════════════════════════════════════════════════════════
#  ROUTES — ADMIN
# ══════════════════════════════════════════════════════════════════════════════

@app.route("/admin")
@admin_required
def admin_panel():
    raw   = all_users()
    users = []
    for u in raw:
        d = dict(u)
        d["remaining"]  = uploads_remaining(u)
        d["unused"]     = uploads_unused(u)
        d["expired"]    = is_expired(u)
        d["valid_dmy"]  = _dmy(u["validity_end"])
        d["joined_dmy"] = _dmy(u["created_at"]) or "—"
        total = u["uploads_total"] or 0
        d["bar_pct"]    = min(int(u["uploads_used"] * 100 / total), 100) if total else 0
        users.append(d)

    stats = {
        "total":   len(users),
        "active":  sum(1 for d in users if d["valid_dmy"] and not d["expired"]),
        "expired": sum(1 for d in users if d["expired"]),
    }
    me = get_user_by_id(session["uid"])
    ctx = user_ctx(me) if me else {}
    return render_template_string(
        ADMIN_T,
        users=users,
        stats=stats,
        plans=PLANS,
        plan_labels={k: v["label"] for k, v in PLANS.items()},
        msg=request.args.get("msg", ""),
        **ctx,
    )

@app.route("/admin/create", methods=["POST"])
@admin_required
def admin_create():
    username = request.form.get("username", "").strip()
    password = request.form.get("password", "")
    plan_key = request.form.get("plan", "free")
    if not username or len(username) < 3:
        return redirect(url_for("admin_panel", msg="Username must be at least 3 characters."))
    if not re.match(r"^[a-zA-Z0-9_]+$", username):
        return redirect(url_for("admin_panel", msg="Username: only letters, numbers, underscores."))
    if len(password) < 6:
        return redirect(url_for("admin_panel", msg="Password must be at least 6 characters."))
    if get_user_by_name(username):
        return redirect(url_for("admin_panel", msg=f"Username '{username}' already exists."))
    if plan_key not in PLANS:
        plan_key = "free"
    create_user(username, password, plan_key)
    plan_label = PLANS[plan_key]["label"]
    return redirect(url_for("admin_panel",
        msg=f"✓ User '{username}' created on {plan_label} plan ({PLANS[plan_key]['uploads']} uploads)."))

@app.route("/admin/addplan", methods=["POST"])
@admin_required
def admin_addplan():
    uid      = int(request.form.get("uid"))
    plan_key = request.form.get("plan", "standard")
    if plan_key not in PLANS: plan_key = "standard"
    user = get_user_by_id(uid)
    if not user: return redirect(url_for("admin_panel", msg="User not found."))
    carried = uploads_unused(user)          # Option B: unused uploads carry forward
    add_uploads(uid, plan_key)
    extra = PLANS[plan_key]["uploads"]
    new_end = (datetime.utcnow() + timedelta(days=UPLOAD_VALIDITY_DAYS)).strftime("%d/%m/%Y")
    return redirect(url_for("admin_panel",
        msg=(f"✓ Added {extra} uploads ({PLANS[plan_key]['label']}) to '{user['username']}'. "
             f"Total available: {carried + extra} · valid till {new_end}.")))

@app.route("/admin/extend", methods=["POST"])
@admin_required
def admin_extend():
    uid  = int(request.form.get("uid"))
    user = get_user_by_id(uid)
    if not user: return redirect(url_for("admin_panel", msg="User not found."))
    end = _parse_dt(user["validity_end"])
    if not end:
        return redirect(url_for("admin_panel",
            msg=f"'{user['username']}' has no expiry date (free plan) — use Add instead."))
    base    = max(datetime.utcnow(), end)   # still valid → add to end date; expired → from today
    new_end = base + timedelta(days=UPLOAD_VALIDITY_DAYS)
    _db_execute(_ph("UPDATE users SET validity_end=? WHERE id=?"), (new_end.isoformat(), uid))
    return redirect(url_for("admin_panel",
        msg=(f"✓ '{user['username']}' extended to {new_end.strftime('%d/%m/%Y')} — "
             f"{uploads_unused(user)} uploads available, plan unchanged.")))

@app.route("/admin/delete", methods=["POST"])
@admin_required
def admin_delete():
    uid = int(request.form.get("uid"))
    if uid == session["uid"]:
        return redirect(url_for("admin_panel", msg="Cannot delete your own account."))
    user = get_user_by_id(uid)
    if not user: return redirect(url_for("admin_panel", msg="User not found."))
    name = user["username"]
    del_user(uid)
    return redirect(url_for("admin_panel", msg=f"✓ User '{name}' deleted."))

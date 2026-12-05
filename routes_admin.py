# Split out of app.py on 03-Dec-2026. Code moved unchanged.
# 05-Dec-2026: admin panel for plan validity (Option B) —
#   /admin passes expired / unused / DD/MM/YYYY dates / plan labels + nav context
#   /admin/extend  → +90 days validity, plan and uploads unchanged
#   /admin/addplan → message shows real total (unused + new pack) and new date
# 05-Dec-2026: /admin/resetpw, /admin/suspend (toggle); suspended users are
#   signed out and blocked on every page/tool (before_request below).
from datetime import datetime, timedelta
from flask import jsonify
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
    is_suspended,
    set_password,
    set_suspended,
    uploads_remaining,
    uploads_unused,
)
from pages.admin import ADMIN_T, SUSPENDED_T
from settings import PLANS, UPLOAD_VALIDITY_DAYS
from web import app


def _dmy(value):
    dt = _parse_dt(value)
    return dt.strftime("%d/%m/%Y") if dt else ""


# ══════════════════════════════════════════════════════════════════════════════
#  SUSPENDED USERS — signed out and blocked everywhere
# ══════════════════════════════════════════════════════════════════════════════

_SUSPENDED_MSG = ("Your CA Toolkit account is suspended. "
                  "Please contact WhatsApp +91 84276 51580.")
_SKIP_PREFIXES = ("/favicon", "/static", "/login", "/logout")

@app.before_request
def _block_suspended_users():
    uid = session.get("uid")
    if not uid or request.path.startswith(_SKIP_PREFIXES):
        return None
    try:
        user = get_user_by_id(uid)
    except Exception:
        return None
    if not user or user["is_admin"] or not is_suspended(user):
        return None
    session.clear()
    if request.method == "POST":
        return jsonify({"status": "error", "message": _SUSPENDED_MSG}), 403
    return render_template_string(SUSPENDED_T), 403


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
        d["suspended"]  = is_suspended(u)
        d["valid_dmy"]  = _dmy(u["validity_end"])
        d["joined_dmy"] = _dmy(u["created_at"]) or "—"
        total = u["uploads_total"] or 0
        d["bar_pct"]    = min(int(u["uploads_used"] * 100 / total), 100) if total else 0
        users.append(d)

    stats = {
        "total":     len(users),
        "active":    sum(1 for d in users if d["valid_dmy"] and not d["expired"]),
        "expired":   sum(1 for d in users if d["expired"]),
        "suspended": sum(1 for d in users if d["suspended"]),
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

@app.route("/admin/resetpw", methods=["POST"])
@admin_required
def admin_resetpw():
    uid  = int(request.form.get("uid"))
    pw   = request.form.get("pw", "")
    user = get_user_by_id(uid)
    if not user: return redirect(url_for("admin_panel", msg="User not found."))
    if user["is_admin"]:
        return redirect(url_for("admin_panel", msg="Cannot reset an admin password from here."))
    if len(pw) < 6:
        return redirect(url_for("admin_panel", msg="Password must be at least 6 characters."))
    set_password(uid, pw)
    return redirect(url_for("admin_panel",
        msg=f"✓ Password changed for '{user['username']}'. Send the new password to them on WhatsApp."))

@app.route("/admin/suspend", methods=["POST"])
@admin_required
def admin_suspend():
    uid  = int(request.form.get("uid"))
    user = get_user_by_id(uid)
    if not user: return redirect(url_for("admin_panel", msg="User not found."))
    if user["is_admin"]:
        return redirect(url_for("admin_panel", msg="Cannot suspend an admin account."))
    if is_suspended(user):
        set_suspended(uid, False)
        msg = f"✓ '{user['username']}' unsuspended — access restored."
    else:
        set_suspended(uid, True)
        msg = f"✓ '{user['username']}' suspended — signed out and blocked until you unsuspend."
    return redirect(url_for("admin_panel", msg=msg))

@app.route("/admin/delete", methods=["POST"])
@admin_required
def admin_delete():
    uid = int(request.form.get("uid"))
    if uid == session["uid"]:
        return redirect(url_for("admin_panel", msg="Cannot remove your own account."))
    user = get_user_by_id(uid)
    if not user: return redirect(url_for("admin_panel", msg="User not found."))
    name = user["username"]
    del_user(uid)
    return redirect(url_for("admin_panel", msg=f"✓ User '{name}' removed."))

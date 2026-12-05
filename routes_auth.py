# Split out of app.py on 03-Dec-2026. Code moved unchanged.
# 05-Dec-2026: shared-layout login page; suspended accounts refused at login
#   with a clear message; "next" redirect limited to this site (no open
#   redirect to other websites); "signed out" confirmation.
from flask import redirect
from flask import render_template_string
from flask import request
from flask import session
from flask import url_for

from database import _hash, get_user_by_name, is_suspended
from pages.login import LOGIN_T
from settings import CONTACT_EMAIL
from web import app


def _safe_next(value):
    """Only allow a path on this site (e.g. /tool/tshape) — never another website."""
    v = (value or "").strip()
    if v.startswith("/") and not v.startswith("//") and "\\" not in v:
        return v
    return ""


def _render(error=None, info=None, next_url=""):
    return render_template_string(LOGIN_T, error=error, info=info, email=CONTACT_EMAIL,
                                  next=next_url, username=None)


# ══════════════════════════════════════════════════════════════════════════════
#  ROUTES — AUTH
# ══════════════════════════════════════════════════════════════════════════════

@app.route("/login", methods=["GET"])
def login_page():
    if "uid" in session: return redirect(url_for("dashboard"))
    info = "You have been signed out." if request.args.get("out") else None
    return _render(info=info, next_url=_safe_next(request.args.get("next")))

@app.route("/login", methods=["POST"])
def login_post():
    u = request.form.get("username", "").strip()
    p = request.form.get("password", "")
    nxt = _safe_next(request.form.get("next") or request.args.get("next"))
    user = get_user_by_name(u)
    if not user or user["password"] != _hash(p):
        return _render(error="Invalid username or password.", next_url=nxt)
    if is_suspended(user) and not user["is_admin"]:
        return _render(error="This account is suspended. Please contact WhatsApp "
                             "+91 84276 51580 to restore access.", next_url=nxt)
    session.clear()
    session["uid"] = user["id"]
    return redirect(nxt or url_for("dashboard"))

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login_page", out=1))
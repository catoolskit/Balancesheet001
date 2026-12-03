# Split out of app.py on 03-Dec-2026. Code moved unchanged.
from flask import redirect
from flask import render_template_string
from flask import request
from flask import session
from flask import url_for

from database import _hash, get_user_by_name
from pages.login import LOGIN_T
from settings import CONTACT_EMAIL
from web import app


# ══════════════════════════════════════════════════════════════════════════════
#  ROUTES — AUTH
# ══════════════════════════════════════════════════════════════════════════════

@app.route("/login", methods=["GET"])
def login_page():
    if "uid" in session: return redirect(url_for("dashboard"))
    return render_template_string(LOGIN_T, error=None, email=CONTACT_EMAIL, next=request.args.get("next", ""))

@app.route("/login", methods=["POST"])
def login_post():
    u = request.form.get("username", "").strip()
    p = request.form.get("password", "")
    user = get_user_by_name(u)
    if not user or user["password"] != _hash(p):
        return render_template_string(LOGIN_T, error="Invalid username or password.", email=CONTACT_EMAIL, next=request.form.get("next", ""))
    session.clear()
    session["uid"] = user["id"]
    next_url = request.args.get("next") or request.form.get("next") or url_for("dashboard")
    return redirect(next_url)

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login_page"))

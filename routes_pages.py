# Split out of app.py on 03-Dec-2026. Code moved unchanged.
from flask import redirect
from flask import render_template_string
from flask import session

from auth import user_ctx
from database import get_user_by_id
from pages.dashboard import DASHBOARD_T
from pages.info import (
    CA_TOOLS_HUB_TEMPLATE,
    HOW_TO_USE_TEMPLATE,
    PRICING_TEMPLATE,
    PRIVACY_TEMPLATE,
    STORY_TEMPLATE,
)
from settings import CONTACT_EMAIL, CONTACT_UPI
from web import app


@app.route("/")
def dashboard():
    if "uid" in session:
        user = get_user_by_id(session["uid"])
        ctx = user_ctx(user)
    else:
        ctx = dict(
            username=None, plan="free", plan_label="Free",
            is_admin=False, uploads_used=0, uploads_total=2,
            uploads_left=2, uploads_remaining=2, bar_pct=0,
            validity_end=None, contact_email=CONTACT_EMAIL,
            contact_upi=CONTACT_UPI,
        )
    return render_template_string(DASHBOARD_T, **ctx)


@app.route("/bs-shift")
def bs_shift_redirect():
    return redirect("/")

@app.route("/privacy")
def privacy_page():
    if "uid" in session:
        user = get_user_by_id(session["uid"])
        ctx = user_ctx(user)
    else:
        ctx = dict(username=None, plan="free", plan_label="Free",
            is_admin=False, uploads_used=0, uploads_total=2,
            uploads_left=2, uploads_remaining=2, bar_pct=0,
            validity_end=None, contact_email=CONTACT_EMAIL, contact_upi=CONTACT_UPI)
    return render_template_string(PRIVACY_TEMPLATE, **ctx)

@app.route("/story")
def story_page():
    return render_template_string(STORY_TEMPLATE)

@app.route("/how-to-use")
def how_to_use_page():
    return render_template_string(HOW_TO_USE_TEMPLATE)

@app.route("/ca-tools-hub")
def ca_tools_hub_page():
    return render_template_string(CA_TOOLS_HUB_TEMPLATE)

@app.route("/pricing")
def pricing_page():
    if "uid" in session:
        user = get_user_by_id(session["uid"])
        ctx = user_ctx(user)
    else:
        ctx = dict(username=None, plan="free", plan_label="Free",
            is_admin=False, uploads_used=0, uploads_total=2,
            uploads_left=2, uploads_remaining=2, bar_pct=0,
            validity_end=None, contact_email=CONTACT_EMAIL, contact_upi=CONTACT_UPI)
    return render_template_string(PRICING_TEMPLATE, **ctx)

# Split out of app.py on 03-Dec-2026. Code moved unchanged.
# 05-Dec-2026: every page gets the same user context (shared header shows name
#   and plan everywhere); deleted-account session no longer crashes a page.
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


def _ctx():
    """Template context for the current visitor — logged-in user or guest."""
    if "uid" in session:
        user = get_user_by_id(session["uid"])
        if user:
            return user_ctx(user)
        session.clear()   # account no longer exists
    return dict(
        username=None, plan="free", plan_label="Free",
        is_admin=False, uploads_used=0, uploads_total=2,
        uploads_left=2, uploads_remaining=2, uploads_unused=2,
        plan_expired=False, bar_pct=0, validity_end=None,
        contact_email=CONTACT_EMAIL, contact_upi=CONTACT_UPI,
    )


@app.route("/")
def dashboard():
    return render_template_string(DASHBOARD_T, **_ctx())

@app.route("/bs-shift")
def bs_shift_redirect():
    return redirect("/")

@app.route("/privacy")
def privacy_page():
    return render_template_string(PRIVACY_TEMPLATE, **_ctx())

@app.route("/story")
def story_page():
    return render_template_string(STORY_TEMPLATE, **_ctx())

@app.route("/how-to-use")
def how_to_use_page():
    return render_template_string(HOW_TO_USE_TEMPLATE, **_ctx())

@app.route("/ca-tools-hub")
def ca_tools_hub_page():
    return render_template_string(CA_TOOLS_HUB_TEMPLATE, **_ctx())

@app.route("/pricing")
def pricing_page():
    return render_template_string(PRICING_TEMPLATE, **_ctx())
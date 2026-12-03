# Split out of app.py on 03-Dec-2026. Code moved unchanged.
from flask import render_template_string
from flask import session

from auth import user_ctx
from database import get_user_by_id
from pages.cg_calc import CG_CALC_T
from pages.tax_calc import TAX_CALC_T
from pages.tds_calc import TDS_CALC_T
from settings import CONTACT_EMAIL, CONTACT_UPI
from web import app


@app.route("/tool/tax-calculator")
def tool_tax_calculator():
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
    return render_template_string(TAX_CALC_T, **ctx)

@app.route("/tool/tds-calculator")
def tool_tds_calculator():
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
    return render_template_string(TDS_CALC_T, **ctx)


@app.route("/tool/capital-gains-calculator")
def tool_cg_calculator():
    if "uid" in session:
        user = get_user_by_id(session["uid"]); ctx = user_ctx(user)
    else:
        ctx = dict(
            username=None, plan="free", plan_label="Free",
            is_admin=False, uploads_used=0, uploads_total=2,
            uploads_left=2, uploads_remaining=2, bar_pct=0,
            validity_end=None, contact_email=CONTACT_EMAIL,
            contact_upi=CONTACT_UPI,
        )
    return render_template_string(CG_CALC_T, **ctx)

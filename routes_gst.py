# Split out of app.py on 03-Dec-2026. Code moved unchanged.
from flask import jsonify
from flask import render_template_string
from flask import request
from flask import send_file
from flask import session
import json
import os
import uuid

from auth import login_required, user_ctx
from database import get_user_by_id, log_usage, uploads_remaining
from fileconv import _convert_xls_to_xlsx
from gst_engine import _process_gst_reconciliation
from pages.gst_recon import GST_RECON_T
from samples import _GST_BRANCH_B64, _GST_CONS_B64
from settings import CONTACT_EMAIL, OUTPUT_DIR, UPLOAD_DIR
from web import app


@app.route("/gst-template/<ttype>")
def gst_template_download(ttype):
    """Serve pre-built sales summary Excel templates."""
    import base64 as _b64, io
    if ttype == "consolidated":
        data  = _b64.b64decode(_GST_CONS_B64)
        fname = "GST_Sales_Consolidated_Template.xlsx"
    else:
        data  = _b64.b64decode(_GST_BRANCH_B64)
        fname = "GST_Sales_BranchWise_Template.xlsx"
    from flask import send_file
    return send_file(
        io.BytesIO(data),
        download_name=fname,
        as_attachment=True,
        mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )


@app.route("/tool/gst-reconciliation")
@login_required
def tool_gst_reconciliation():
    user = get_user_by_id(session["uid"])
    from flask import make_response
    resp = make_response(render_template_string(GST_RECON_T, **user_ctx(user)))
    resp.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    resp.headers["Pragma"] = "no-cache"
    resp.headers["Expires"] = "0"
    return resp


# NOTE: gunicorn timeout should be >= 180s for large ZIPs.
# In gunicorn.conf.py set: timeout = 300
@app.route("/gst-process", methods=["POST"])
@login_required
def gst_process():
    try:
        user = get_user_by_id(session["uid"])
        if not user["is_admin"] and uploads_remaining(user) <= 0:
            return jsonify({"status": "error",
                "message": f"No uploads remaining. Contact {CONTACT_EMAIL} to recharge."})

        # Support both manual-entry mode and Excel-upload mode
        manual_sales_raw = request.form.get("manual_sales", "")
        manual_sales = None
        if manual_sales_raw:
            try:
                manual_sales = {k: float(v) for k, v in json.loads(manual_sales_raw).items() if v}
            except:
                return jsonify({"status": "error", "message": "Invalid manual sales data."})

        if "gst_file" not in request.files:
            return jsonify({"status": "error", "message": "Please upload the GSTR 3B ZIP file."})

        gst_f = request.files["gst_file"]
        if not gst_f.filename.lower().endswith('.zip'):
            return jsonify({"status": "error", "message": "GSTR 3B file must be a .zip"})

        # If not manual mode, require sales Excel
        sales_f = request.files.get("sales_file")
        if manual_sales is None:
            if not sales_f or not sales_f.filename:
                return jsonify({"status": "error", "message": "Please upload your Sales Summary Excel file."})
            if not sales_f.filename.lower().endswith(('.xlsx', '.xls')):
                return jsonify({"status": "error", "message": "Sales file must be .xlsx or .xls"})

        try:
            mappings = json.loads(request.form.get("mappings", "{}"))
        except:
            return jsonify({"status": "error", "message": "Invalid mapping data."})

        # Handle consolidated checkbox (only relevant for Excel mode)
        consolidated_mode = request.form.get("consolidated_mode", "").lower() == "true"
        consolidated_col  = request.form.get("consolidated_col", "").strip()
        if consolidated_mode and manual_sales is None:
            mappings["__consolidated__"] = consolidated_col or "__auto__"

        if manual_sales is None and not mappings:
            return jsonify({"status": "error", "message": "Please provide at least one state-column mapping or tick Consolidated Sales."})

        on = request.form.get("output_name", "").strip()
        h = uuid.uuid4().hex
        sales_path = os.path.join(UPLOAD_DIR, f"{h}_sales.xlsx")
        gst_path = os.path.join(UPLOAD_DIR, f"{h}_gst.zip")
        op = os.path.join(OUTPUT_DIR, f"{h}_out.xlsx")

        try:
            if manual_sales is None and sales_f:
                orig = sales_f.filename.lower()
                if orig.endswith('.xls') and not orig.endswith('.xlsx'):
                    xls_tmp = os.path.join(UPLOAD_DIR, f"{h}_sales.xls")
                    sales_f.save(xls_tmp)
                    _convert_xls_to_xlsx(xls_tmp, sales_path)
                    try: os.remove(xls_tmp)
                    except: pass
                else:
                    sales_f.save(sales_path)
            gst_f.save(gst_path)

            result = _process_gst_reconciliation(
                sales_path if manual_sales is None else None,
                gst_path, mappings, op,
                manual_sales=manual_sales
            )
        except Exception as e:
            return jsonify({"status": "error", "message": f"Processing error: {e}"})
        finally:
            for p in (sales_path, gst_path):
                try: os.remove(p)
                except: pass

        if result['status'] != 'success':
            return jsonify(result)

        fname = f"{on or 'GST_Reconciliation'}.xlsx"
        log_usage(user["id"], fname)
        return jsonify({"status": "success", "log": result["log"],
                        "file_id": h, "filename": fname})
    except Exception as e:
        return jsonify({"status": "error", "message": f"Unexpected error: {e}"}), 500

# Split out of app.py on 03-Dec-2026. Code moved unchanged.
from flask import jsonify
from flask import render_template_string
from flask import request
from flask import send_file
from flask import session
import os
import re

from auth import user_ctx
from database import get_user_by_id
from pages.pdf_tb import PDF_TB_T
from settings import CONTACT_EMAIL
from web import app


# ── PDF → Trial Balance (Excel) — standalone free feature ─────────────────────
# Reads a Tally / Busy / Marg / other Indian-accounting-software Trial Balance
# PDF and emits an editable .xlsx with Debit/Credit columns, section totals as
# SUM formulas, and a Grand Total. Does NOT share code with processor.py or
# tb_processor.py — removing pdf_tb_processor.py leaves those untouched.
try:
    from pdf_tb_processor import convert_pdf_to_tb_excel
    PDF_TB_PROCESSOR_AVAILABLE = True
except ImportError:
    PDF_TB_PROCESSOR_AVAILABLE = False


@app.route("/tool/pdf-to-tb")
def tool_pdf_to_tb():
    """Free PDF → Trial Balance converter. No login required."""
    ctx = {"username": None}
    if "uid" in session:
        user = get_user_by_id(session["uid"])
        if user:
            ctx = user_ctx(user)
    from flask import make_response
    resp = make_response(render_template_string(PDF_TB_T, **ctx))
    resp.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    resp.headers["Pragma"] = "no-cache"
    resp.headers["Expires"] = "0"
    return resp


@app.route("/pdf-to-tb-process", methods=["POST"])
def pdf_to_tb_process():
    """
    Accept a PDF upload, convert to Trial Balance .xlsx via pdf_tb_processor,
    stream the file back. No login, no quota — this is a free tool.
    """
    if not PDF_TB_PROCESSOR_AVAILABLE:
        return jsonify({
            "status": "error",
            "message": ("PDF converter is not available on this server. "
                        "Please contact " + CONTACT_EMAIL + " if this persists.")
        }), 500

    pdf_file = request.files.get("pdf_file")
    if not pdf_file or not pdf_file.filename:
        return jsonify({"status": "error",
                        "message": "Please choose a PDF file to upload."}), 400

    if not pdf_file.filename.lower().endswith(".pdf"):
        return jsonify({"status": "error",
                        "message": "Only .pdf files are accepted."}), 400

    import tempfile
    tmpdir = tempfile.mkdtemp(prefix="pdftb_")
    safe_stem = re.sub(r"[^A-Za-z0-9_.-]+", "_",
                       os.path.splitext(pdf_file.filename)[0])[:60] or "TrialBalance"
    in_path = os.path.join(tmpdir, safe_stem + ".pdf")
    out_path = os.path.join(tmpdir, safe_stem + "_TrialBalance.xlsx")
    download_name = safe_stem + "_TrialBalance.xlsx"

    try:
        pdf_file.save(in_path)
        result = convert_pdf_to_tb_excel(in_path, out_path)

        if result.get("status") != "success":
            msg = result.get("message", "Conversion failed.")
            return jsonify({"status": "error", "message": msg}), 400

        if not os.path.exists(out_path):
            return jsonify({
                "status": "error",
                "message": "Output file was not produced. Please try again."
            }), 500

        return send_file(
            out_path,
            as_attachment=True,
            download_name=download_name,
            mimetype=("application/vnd.openxmlformats-officedocument"
                      ".spreadsheetml.sheet"),
        )
    except Exception as e:
        import traceback
        return jsonify({
            "status": "error",
            "message": f"Unexpected error while converting: {e}"
        }), 500
    finally:
        # Best-effort temp cleanup. send_file streams synchronously here so
        # by the time we reach 'finally' the response has been served for
        # error paths; for the success path Flask holds a fd until the body
        # is written, so we defer cleanup by trying quickly and ignoring
        # errors — /tmp will reap eventually.
        try:
            if os.path.exists(in_path):
                os.remove(in_path)
        except Exception:
            pass

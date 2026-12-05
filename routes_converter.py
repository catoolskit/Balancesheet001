# Split out of app.py on 03-Dec-2026. Code moved unchanged.
# 05-Dec-2026: blocked message explains plan expiry (Option B);
#              /download explains that result files are deleted after 1 hour.
from flask import jsonify
from flask import render_template_string
from flask import request
from flask import send_file
from flask import session
from lumid_compat import process
import os
import re
import sys as _sys
import traceback as _traceback
import uuid

from auth import login_required, user_ctx
from bs_engine import _rollover_fixed_assets
from database import get_user_by_id, log_usage, no_upload_message, uploads_remaining
from fileconv import _convert_xls_to_xlsx, _convert_xlsb_to_xlsx
from pages.converter import CONVERTER_T
from pages.tshape import TSHAPE_T
from samples import _TSHAPE_SAMPLE_B64
from settings import CONTACT_EMAIL, OUTPUT_DIR, UPLOAD_DIR
from web import app


@app.route("/tool/converter")
@login_required
def tool_converter():
    user = get_user_by_id(session["uid"])
    return render_template_string(CONVERTER_T, **user_ctx(user))

@app.route("/tool/tshape")
@login_required
def tool_tshape():
    user = get_user_by_id(session["uid"])
    return render_template_string(TSHAPE_T, **user_ctx(user))

@app.route("/tshape-sample")
def tshape_sample_download():
    """Serve the Output_sample_format.xlsx as a downloadable sample."""
    import base64 as _b64, io
    data = _b64.b64decode(_TSHAPE_SAMPLE_B64)
    return send_file(
        io.BytesIO(data),
        download_name="Output_sample_format.xlsx",
        as_attachment=True,
        mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

# Build a list of candidate directories to search for tshape_processor.py
_search_dirs = []
try:
    _search_dirs.append(os.path.dirname(os.path.abspath(__file__)))
except Exception:
    pass
_search_dirs += [
    os.path.abspath('.'),
    os.path.abspath(os.path.join('.', '..')),
    '/opt/render/project/src',
    '/opt/render/project',
]
for _d in _search_dirs:
    if _d not in _sys.path and os.path.isfile(os.path.join(_d, 'tshape_processor.py')):
        _sys.path.insert(0, _d)
        print(f"[tshape] added to sys.path: {_d}", flush=True)
        break

try:
    from tshape_processor import process_tshape as _process_tshape
    _TSHAPE_AVAILABLE = True
    print("[tshape] import OK", flush=True)
except Exception as _e:
    _TSHAPE_AVAILABLE = False
    print(f"[tshape] import FAILED: {type(_e).__name__}: {_e}", flush=True)
    _traceback.print_exc()


def _is_tshape_xls(xls_path: str) -> bool:
    """
    Return True if the .xls file is a T-shaped balance sheet.
    Detection: LIABILITIES and ASSETS appear in the same row within the
    first 15 rows — the hallmark of a T-shaped BS layout.
    """
    try:
        import xlrd as _xlrd
        _wb = _xlrd.open_workbook(xls_path)
        _ws = _wb.sheet_by_index(0)
        for _r in range(min(15, _ws.nrows)):
            _row_str = ' '.join(
                str(_ws.cell_value(_r, _c)).upper()
                for _c in range(min(_ws.ncols, 25))
            )
            if 'LIABILIT' in _row_str and 'ASSET' in _row_str and 'AMOUNT' in _row_str:
                return True
    except Exception:
        pass
    return False


@app.route("/process", methods=["POST"])
@login_required
def process_file():
    try:
        user = get_user_by_id(session["uid"])
        if not user["is_admin"] and uploads_remaining(user) <= 0:
            return jsonify({"status": "error", "message": no_upload_message(user)})
        if "file" not in request.files:
            return jsonify({"status": "error", "message": "No file uploaded."})
        f = request.files["file"]
        orig_name = f.filename.lower()
        is_xls  = orig_name.endswith(".xls") and not orig_name.endswith(".xlsx")
        is_xlsb = orig_name.endswith(".xlsb")
        if not (orig_name.endswith(".xlsx") or is_xls or is_xlsb):
            return jsonify({"status": "error",
                "message": "Only .xlsx, .xls, and .xlsb files are supported."})
        on = request.form.get("output_name", "").strip()
        h  = uuid.uuid4().hex
        ip = os.path.join(UPLOAD_DIR, f"{h}_in.xlsx")
        op = os.path.join(OUTPUT_DIR, f"{h}_out.xlsx")

        # ── Save file & detect T-shaped XLS before any conversion ─────────────
        raw_tmp   = None
        is_tshape = False
        try:
            if is_xls:
                raw_tmp = os.path.join(UPLOAD_DIR, f"{h}_in.xls")
                f.save(raw_tmp)
                # Detect BEFORE conversion — always, regardless of processor availability
                is_tshape = _is_tshape_xls(raw_tmp)
                if not is_tshape:
                    _convert_xls_to_xlsx(raw_tmp, ip)
            elif is_xlsb:
                raw_tmp = os.path.join(UPLOAD_DIR, f"{h}_in.xlsb")
                f.save(raw_tmp)
                _convert_xlsb_to_xlsx(raw_tmp, ip)
            else:
                # .xlsx — check if it is a T-shaped file via tshape_processor detection
                raw_tmp = os.path.join(UPLOAD_DIR, f"{h}_in_raw.xlsx")
                f.save(raw_tmp)
                if _TSHAPE_AVAILABLE:
                    try:
                        from tshape_processor import _detect_input_format as _dtf
                        _fmt = _dtf(raw_tmp)
                        is_tshape = (_fmt in ('tshape_xlsx', 'multisection'))
                    except Exception:
                        is_tshape = False
                if not is_tshape:
                    import shutil as _shutil2
                    _shutil2.copy2(raw_tmp, ip)
        except Exception as e:
            for p in (raw_tmp, ip):
                if p and not is_tshape:
                    try: os.remove(p)
                    except: pass
            return jsonify({"status": "error", "message": f"File conversion error: {e}"})
        finally:
            if raw_tmp and not is_tshape:
                try: os.remove(raw_tmp)
                except: pass

        if is_tshape:
            # ── T-shaped path ─────────────────────────────────────────────────
            if not _TSHAPE_AVAILABLE:
                try: os.remove(raw_tmp)
                except: pass
                return jsonify({"status": "error",
                                "message": "tshape_processor.py not found on server. "
                                           "Please ensure it is uploaded to the repository."})
            client_name = on or None
            base_name   = on or os.path.splitext(f.filename)[0]
            fname       = f"{base_name}.xlsx"
            try:
                # Find template on disk; fall back to embedded base64 copy
                import base64 as _b64, io as _io
                base_dir = os.path.dirname(os.path.abspath(__file__))
                template_path = None
                for _tn in ('Output_sample_format.xlsx',
                            'Output sample format.xlsx',
                            'output_sample_format.xlsx'):
                    _tp = os.path.join(base_dir, _tn)
                    if os.path.exists(_tp):
                        template_path = _tp
                        break
                if not template_path:
                    # Write embedded template to a temp file
                    _tmp_tpl = os.path.join(UPLOAD_DIR, f"{h}_template.xlsx")
                    with open(_tmp_tpl, 'wb') as _tf:
                        _tf.write(_b64.b64decode(_TSHAPE_SAMPLE_B64))
                    template_path = _tmp_tpl
                result = _process_tshape(
                    input_path=raw_tmp,
                    output_path=op,
                    template_path=template_path,
                    client_name=client_name,
                    cy_year=None,   # auto-derived: py_year_end + 1
                )
                if result.get("status") != "success":
                    return jsonify({"status": "error",
                                    "message": result.get("message", "T-shape processing failed")})
            except Exception as e:
                return jsonify({"status": "error", "message": f"T-shape error: {e}"})
            finally:
                try: os.remove(raw_tmp)
                except: pass
                # Clean up tmp template if we created one
                _tmp_tpl_path = os.path.join(UPLOAD_DIR, f"{h}_template.xlsx")
                if os.path.exists(_tmp_tpl_path):
                    try: os.remove(_tmp_tpl_path)
                    except: pass

        else:
            # ── Standard year-shift path ──────────────────────────────────────
            try:
                cy = int(request.form.get("closing_year", 0))
                ny = int(request.form.get("new_year", cy + 1))
            except ValueError:
                return jsonify({"status": "error", "message": "Invalid year values."})
            if ny != cy + 1:
                return jsonify({"status": "error",
                                "message": "New year must be closing year + 1."})
            import re as _re
            base_name = on or os.path.splitext(f.filename)[0]
            for _ in range(3):
                base_name = _re.sub(r'[_\-]+\d{4}[-_]\d{2,4}$', '', base_name).strip('_- ')
                base_name = _re.sub(r'[_\-]+\d{4}$', '', base_name).strip('_- ')
            fname = f"{base_name} {cy}-{ny}.xlsx"
            try:
                result = process(ip, op, cy, ny)
                _rollover_fixed_assets(op, str(ny), result.get("log", []), source_path=ip)
            except Exception as e:
                return jsonify({"status": "error", "message": str(e)})
            finally:
                try: os.remove(ip)
                except: pass

        log_usage(user["id"], fname)
        return jsonify({"status": "success", "log": result["log"], "file_id": h, "filename": fname})
    except Exception as e:
        return jsonify({"status": "error", "message": f"Unexpected error: {e}"}), 500

@app.route("/download/<fid>")
@login_required
def download(fid):
    if not re.fullmatch(r"[a-f0-9]{32}", fid): return "Invalid ID", 400
    path = os.path.join(OUTPUT_DIR, f"{fid}_out.xlsx")
    if not os.path.exists(path):
        return ("This file has expired. For privacy, result files are deleted "
                "automatically within 1 hour of processing. Please run the tool again."), 404
    fn = request.args.get("fn", f"bs_shift_{fid[:8]}.xlsx")
    if not fn.endswith(".xlsx"): fn += ".xlsx"
    return send_file(path, as_attachment=True,
        download_name=fn,
        mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
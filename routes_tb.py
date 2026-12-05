# Split out of app.py on 03-Dec-2026. Code moved unchanged.
# 05-Dec-2026: security/code-health fixes (open bug #1):
#   - /tb-process blocks when the user has no uploads left / plan expired
#     (admin exempt, same as Year-Shift and T-Shape)
#   - /tool/tb-to-bs uses @login_required (returns to TB→BS after login)
#   - /tb-read-bs also checks the user still exists
#   - temp files always deleted (try/finally), even when processing fails
#   - full tracebacks go to the server log, not to the browser
#   Mapping / reading / processing logic unchanged.
from flask import jsonify
from flask import redirect
from flask import render_template_string
from flask import request
from flask import session
import json
import os
import re
import shutil
import tempfile
import traceback

from auth import login_required, user_ctx
from bs_engine import _inject_cap_fa
from database import get_user_by_id, log_usage, no_upload_message, uploads_remaining
from pages.tb_bs import TB_BS_TEMPLATE
from settings import OUTPUT_DIR
from web import app



# ═══════════════════════════════════════════════════════════════════════════════
#  TRIAL BALANCE → BALANCE SHEET ROUTES
# ═══════════════════════════════════════════════════════════════════════════════

try:
    from tb_processor import analyze_trial_balance, process_tb_to_bs
    TB_PROCESSOR_AVAILABLE = True
except ImportError:
    TB_PROCESSOR_AVAILABLE = False


_SESSION_MSG = "Session expired — please refresh the page and log in again"


def _api_user():
    """Logged-in user for JSON routes, or None (caller returns a 401 JSON)."""
    if "uid" not in session:
        return None
    return get_user_by_id(session["uid"])


def _cleanup(tmp):
    if tmp:
        shutil.rmtree(tmp, ignore_errors=True)


@app.route("/tool/tb-to-bs")
@login_required
def tb_to_bs_page():
    user = get_user_by_id(session["uid"])
    if not user:
        session.clear()
        return redirect("/login?next=/tool/tb-to-bs")
    ctx = user_ctx(user)
    return render_template_string(TB_BS_TEMPLATE, **ctx)


@app.route("/tb-analyse", methods=["POST"])
def tb_analyse():
    user = _api_user()
    if not user:
        return jsonify({"status": "error", "message": _SESSION_MSG}), 401
    if not TB_PROCESSOR_AVAILABLE:
        return jsonify({"status": "error", "message": "TB processor not available on this server"}), 500

    tmp = None
    try:
        tb_file = request.files.get("tb_file")
        if not tb_file:
            return jsonify({"status": "error", "message": "No trial balance file uploaded"})

        tmp = tempfile.mkdtemp()
        # Preserve original extension for PDF detection
        orig_name = tb_file.filename or "tb.xlsx"
        ext = ".pdf" if orig_name.lower().endswith(".pdf") else ".xlsx"
        tb_path = os.path.join(tmp, "tb" + ext)
        tb_file.save(tb_path)

        result = analyze_trial_balance(tb_path)

        if "error" in result:
            return jsonify({"status": "error", "message": result["error"]})

        return jsonify({"status": "success", **result})

    except Exception as e:
        app.logger.error("tb-analyse failed:\n%s", traceback.format_exc())
        return jsonify({"status": "error", "message": f"Analysis failed: {e}"}), 500
    finally:
        _cleanup(tmp)


@app.route("/tb-read-bs", methods=["POST"])
def tb_read_bs():
    """Read Capital Account and Fixed Assets sheets from uploaded BS template."""
    user = _api_user()
    if not user:
        return jsonify({"status": "error", "message": _SESSION_MSG}), 401

    tmp = None
    try:
        from openpyxl import load_workbook
        from openpyxl.cell import MergedCell
        from openpyxl.utils import column_index_from_string

        bs_file = request.files.get("bs_file")
        if not bs_file:
            return jsonify({"status": "error", "message": "No BS template uploaded"})

        tmp = tempfile.mkdtemp()
        bs_path = os.path.join(tmp, "bs.xlsx")
        bs_file.save(bs_path)

        wb = load_workbook(bs_path, read_only=True, data_only=True)
        # Parallel formula-view workbook — used to resolve cells whose
        # data_only value is None because they hold a formula with no
        # cached <v> (common after tb_processor.py's openpyxl round-trip,
        # which drops cached values for formulas it didn't itself compute).
        # E.g. capital!B8 = "=F40" (the proprietor's name lives in F40, and
        # B8 just references it) — data_only reads B8 as None, but we can
        # resolve it ourselves for simple same-sheet cell references.
        wb_f = load_workbook(bs_path, read_only=True, data_only=False)
        result = {"capital": None, "fixed_assets": None}

        def _resolve_cell(ws_do, ws_f, row, col):
            """Return ws_do.cell(row,col).value, or — if that's None and the
            formula-view cell is a simple same-sheet reference like '=F40' —
            the resolved value of the referenced cell instead."""
            val = ws_do.cell(row, col).value
            if val is not None:
                return val
            try:
                fval = ws_f.cell(row, col).value
            except Exception:
                return val
            if isinstance(fval, str) and fval.startswith('='):
                m = re.match(r'^=\$?([A-Z]+)\$?(\d+)$', fval.strip())
                if m:
                    ref_col_letters, ref_row = m.group(1), int(m.group(2))
                    ref_col = column_index_from_string(ref_col_letters)
                    try:
                        return ws_do.cell(ref_row, ref_col).value
                    except Exception:
                        return val
            return val

        # ── Read Capital Account sheet ──────────────────────────────────
        cap_sheet = None
        for sn in wb.sheetnames:
            if "capital" in sn.lower():
                cap_sheet = sn
                break

        if cap_sheet:
            ws = wb[cap_sheet]
            ws_f = wb_f[cap_sheet]
            rows_data = []
            for row_idx, row in enumerate(ws.iter_rows(min_row=1, max_row=50, max_col=15, values_only=False), start=1):
                r = []
                for col_idx, c in enumerate(row, start=1):
                    if isinstance(c, MergedCell):
                        r.append(None)
                    else:
                        r.append(_resolve_cell(ws, ws_f, row_idx, col_idx))
                rows_data.append(r)

            # Find the header row with "Sr. No." or "Name of Proprietor/Partner"
            partners = []
            header_row_idx = None
            name_col = None  # which column has names
            opening_col = None  # which column has opening balance

            for i, row in enumerate(rows_data):
                row_str = " ".join(str(v or "").lower() for v in row)
                if ("sr" in row_str and "name" in row_str) or \
                   ("name of" in row_str and ("proprietor" in row_str or "partner" in row_str)):
                    header_row_idx = i
                    # Find which col is "Name" and which is "As at 1st April"
                    for ci, val in enumerate(row):
                        vl = str(val or "").lower().strip()
                        if "name" in vl and ("proprietor" in vl or "partner" in vl or "of" in vl):
                            name_col = ci
                        if "as at" in vl and "april" in vl:
                            opening_col = ci
                    break

            if header_row_idx is None:
                # Fallback: look for "As at 1st April" row
                for i, row in enumerate(rows_data):
                    row_str = " ".join(str(v or "").lower() for v in row)
                    if "as at" in row_str and "april" in row_str:
                        header_row_idx = i
                        for ci, val in enumerate(row):
                            if isinstance(val, str) and "as at" in val.lower() and "april" in val.lower():
                                opening_col = ci
                                break
                        name_col = 1  # default
                        break

            # Stop words — rows containing these are NOT partners
            _cap_stop = {"total", "previous year", "previous year (py)", "py",
                         "chartered accountant", "ca.", "auditor", "partner ",
                         "proprietor", "director", "secretary", "for ",
                         "sd/-", "authorised", "firm", "registration",
                         "arun gupta", "arun kumar",  # signatory names from image
                         }

            if header_row_idx is not None:
                nc = name_col if name_col is not None else 1
                oc = opening_col if opening_col is not None else 2
                for i in range(header_row_idx + 1, min(header_row_idx + 12, len(rows_data))):
                    row = rows_data[i]
                    if not row or all(v is None for v in row):
                        break  # blank row = end of data

                    name_val = row[nc] if len(row) > nc else None
                    if not isinstance(name_val, str) or len(name_val.strip()) < 2:
                        continue

                    nm = name_val.strip()
                    nm_low = nm.lower()

                    # Remove parentheses wrapper if present
                    if nm.startswith("("):
                        nm = nm.lstrip("(").rstrip(")")
                        nm_low = nm.lower()

                    # Skip stop words
                    if any(sw in nm_low for sw in _cap_stop):
                        continue  # skip this row, keep scanning (don't break)

                    # Skip if too short or looks like a label
                    if len(nm) < 3:
                        continue
                    if "account" in nm_low and "capital" not in nm_low:
                        continue

                    # Skip rows that have no number at all (pure text rows / signatures)
                    has_any_number = any(
                        isinstance(row[ci], (int, float)) and row[ci] != 0
                        for ci in range(2, min(len(row), 10))
                    )
                    # Also check if opening is there (row might have 0 opening for new partner)
                    has_sr_no = isinstance(row[0], (int, float))

                    if not has_any_number and not has_sr_no:
                        continue  # no Sr. No. and no numbers = not a data row

                    # Get opening balance
                    opening = 0
                    if len(row) > oc and isinstance(row[oc], (int, float)):
                        opening = float(row[oc])
                    else:
                        for ci in range(oc, min(oc + 3, len(row))):
                            if isinstance(row[ci], (int, float)) and row[ci] != 0:
                                opening = float(row[ci])
                                break

                    partners.append({"name": nm, "opening": opening, "row": i + 1})

            if partners:
                # Detect column layout from header row
                cap_columns = []
                col_map = {}  # {field_key: column_index (1-based)}
                if header_row_idx is not None:
                    hrow = rows_data[header_row_idx]
                    for ci, hv in enumerate(hrow):
                        hs = str(hv or "").lower().strip()
                        if "introduced" in hs or "capital intro" in hs:
                            cap_columns.append({"key": "introduced", "label": "Capital Introduced", "col": ci+1})
                            col_map["introduced"] = ci + 1
                        elif "interest" in hs and "capital" in hs:
                            cap_columns.append({"key": "interest_on_capital", "label": "Interest on Capital", "col": ci+1})
                            col_map["interest_on_capital"] = ci + 1
                        elif "salary" in hs:
                            cap_columns.append({"key": "salary", "label": "Salary", "col": ci+1})
                            col_map["salary"] = ci + 1
                        elif "withdraw" in hs:
                            cap_columns.append({"key": "withdrawals", "label": "Withdrawals", "col": ci+1})
                            col_map["withdrawals"] = ci + 1

                result["capital"] = {
                    "sheet": cap_sheet,
                    "partners": partners,
                    "columns": cap_columns,
                    "col_map": col_map,
                }

        # ── Read Fixed Assets sheet ─────────────────────────────────────
        fa_sheet = None
        for sn in wb.sheetnames:
            sl = sn.lower()
            if "fixed asset" in sl or "fa " in sl or sl.startswith("fa") or "ppe" in sl:
                fa_sheet = sn
                break

        if fa_sheet:
            # ── Build opening WDV lookup from Fixed Assets P. Yr. sheet ──
            # Col I (index 8) of P.Yr. sheet = closing WDV = opening for current year
            # This is the authoritative source — C.Yr. col B is just =P.Yr.!I9 formula
            py_opening = {}  # {asset_name_lower: opening_wdv}
            py_sheet_name = None
            for sn in wb.sheetnames:
                if "p. yr" in sn.lower() or "p.yr" in sn.lower() or \
                   ("fixed" in sn.lower() and "p" in sn.lower()):
                    py_sheet_name = sn
                    break

            if py_sheet_name:
                ws_py = wb[py_sheet_name]
                py_rows = []
                for row in ws_py.iter_rows(min_row=1, max_row=45, max_col=12, values_only=False):
                    r = []
                    for c in row:
                        r.append(None if isinstance(c, MergedCell) else c.value)
                    py_rows.append(r)

                # Find header to locate closing WDV col (W.D.V AS ON 31.03.xxxx)
                py_closing_col = 8  # col I default (0-indexed)
                py_rate_col = None
                for i, row in enumerate(py_rows[:8]):
                    row_str = " ".join(str(v or "").lower() for v in row)
                    if "w.d.v" in row_str and ("31.03" in row_str or "closing" in row_str):
                        for ci, val in enumerate(row):
                            vl = str(val or "").lower()
                            if ("w.d.v" in vl or "as on" in vl) and ci > 4:
                                py_closing_col = ci
                        break

                # Read asset names and closing WDV
                import re as _re2
                _date_re2 = _re2.compile(r'^\d{1,2}[./]\d{1,2}[./]\d{2,4}$')

                # Use col I (index 8) for closing WDV if it has values,
                # otherwise fall back to col B (index 1, opening WDV of P.Yr.)
                # Col I is a formula (=F-H) and loses its cached <v> after an
                # openpyxl round-trip, while col B holds plain numeric constants
                # that survive.  Either way, the goal is to give the user a
                # non-zero reference figure to start from.
                ws_py_f = wb_f[py_sheet_name]
                for row in py_rows[5:]:
                    nm = str(row[0] or "").strip()
                    if not nm or len(nm) < 2:
                        continue
                    if nm.isupper():  # skip category headers
                        continue
                    if _date_re2.match(nm):
                        continue
                    if any(sw in nm.lower() for sw in
                           {"total", "particular", "addition", "amount", "rate",
                            "w.d.v", "building", "property", "chair"}):
                        continue
                    closing = row[py_closing_col] if len(row) > py_closing_col else None
                    if not isinstance(closing, (int, float)):
                        # col I is None → fall back to col B (opening WDV of P.Yr.)
                        closing = row[1] if len(row) > 1 else None
                    if isinstance(closing, (int, float)):
                        py_opening[nm.lower().strip()] = float(closing)

            ws = wb[fa_sheet]
            ws_f_fa = wb_f[fa_sheet]
            # Build a parallel formula-view row list for resolving cross-sheet
            # refs in col A (asset names like ='Fixed Assets P. Yr.'!A10) and
            # col B (opening WDV like ='Fixed Assets P. Yr.'!I10) that have no
            # cached <v> after an openpyxl round-trip.
            rows_data_f = []
            for row in ws_f_fa.iter_rows(min_row=1, max_row=60, max_col=15, values_only=False):
                r = []
                for c in row:
                    if isinstance(c, MergedCell):
                        r.append(None)
                    else:
                        r.append(c.value if hasattr(c, 'value') else None)
                rows_data_f.append(r)

            rows_data = []
            for row_idx, row in enumerate(ws.iter_rows(min_row=1, max_row=60, max_col=15, values_only=False), start=1):
                r = []
                for col_idx, c in enumerate(row, start=1):
                    if isinstance(c, MergedCell):
                        r.append(None)
                    else:
                        r.append(c.value if hasattr(c, 'value') else None)
                rows_data.append(r)

            # Find header row (PARTICULARS / W.D.V / ADDITIONS / SALE / RATE)
            fa_header_row = None
            wdv_col = None  # opening WDV column
            rate_col = None
            for i, row in enumerate(rows_data):
                row_str = " ".join(str(v or "").lower() for v in row)
                if ("particular" in row_str or "w.d.v" in row_str) and \
                   ("addition" in row_str or "rate" in row_str or "sale" in row_str):
                    fa_header_row = i
                    for ci, val in enumerate(row):
                        vl = str(val or "").lower().strip()
                        if "w.d.v" in vl or "opening" in vl or "01.04" in vl or "as on" in vl:
                            wdv_col = ci
                        if vl in ("rate", "%", "rate %"):
                            rate_col = ci
                    break

            # Skip words for FA — not actual assets
            import re as _re
            _fa_skip = {"particular", "w.d.v", "amount", "total", "grand total",
                        "rate", "addition", "sale", "depreciation",
                        "as on", "note", "ca.", "chartered", "auditor",
                        "sd/-", "partner", "proprietor", "director", "for ",
                        "property, plant", "intangible asset",
                        "amount in rs", "amount in"}

            # Date pattern: 01.04.2024, 31.03.2025, 1.4.2024 etc
            _date_re = _re.compile(r'^\d{1,2}[./]\d{1,2}[./]\d{2,4}$')
            # Note/reference number pattern: "7 Property, Plant..." or starts with digit+space
            _note_re = _re.compile(r'^\d+\s+\w')

            assets = []
            start_row = (fa_header_row + 1) if fa_header_row is not None else 5
            wc = wdv_col if wdv_col is not None else 1  # default col B for opening WDV
            rc = rate_col  # rate column

            for i in range(start_row, min(start_row + 40, len(rows_data))):
                row = rows_data[i]
                row_f = rows_data_f[i] if i < len(rows_data_f) else row
                if not row or all(v is None for v in row):
                    continue

                # Get asset name from col A — if data_only is None (formula cell
                # with no cached <v>), check the formula-view cell: if it's a
                # cross-sheet ref like ='Fixed Assets P. Yr.'!A10, look that
                # name up in py_opening keys as a fallback.
                name_val = row[0] if len(row) > 0 else None
                if name_val is None and len(row_f) > 0:
                    fval = row_f[0]
                    if isinstance(fval, str) and fval.startswith('=') and '!' in fval:
                        # Cross-sheet ref: find matching name from py_opening
                        for known_name in py_opening:
                            name_val = known_name
                            break
                        # Better: use formula-view of py sheet directly
                        m = __import__('re').search(r"!([A-Z]+)(\d+)$", fval)
                        if m:
                            ref_col_s = m.group(1)
                            ref_row_i = int(m.group(2))
                            from openpyxl.utils import column_index_from_string as _c2i
                            try:
                                ws_py_do_tmp = wb[py_sheet_name]
                                name_val = ws_py_do_tmp.cell(ref_row_i, _c2i(ref_col_s)).value
                            except Exception:
                                pass
                if name_val is None and len(row) > 1:
                    name_val = row[1]

                if not isinstance(name_val, str) or len(name_val.strip()) < 2:
                    continue

                nm = name_val.strip()
                nm_low = nm.lower()

                # Skip "Total" row — stop scanning
                if nm_low.strip() in ("total", "grand total"):
                    break

                # Skip if it matches any stop word
                if any(sw in nm_low for sw in _fa_skip):
                    continue

                # Skip dates like "01.04.2024"
                if _date_re.match(nm):
                    continue

                # Skip note numbers like "7 Property, Plant and Equipment"
                if _note_re.match(nm):
                    continue

                # Skip pure numbers
                if nm.replace(",", "").replace(".", "").replace("-", "").isdigit():
                    continue

                # Skip ALL-CAPS category headers (PLANT & MACHINERY, VEHICLE, etc.)
                has_own_number = False
                if len(row) > wc and isinstance(row[wc], (int, float)) and row[wc] != 0:
                    has_own_number = True
                if nm.isupper() and not has_own_number:
                    continue

                # ── Opening WDV: prefer P.Yr. closing col I (authoritative) ──
                # The C.Yr. col B is a formula (=P.Yr.!I9) — data_only may be stale.
                # Match by name to P.Yr. lookup table first.
                opening_wdv = py_opening.get(nm_low.strip(), None)
                if opening_wdv is None:
                    # Fallback: read C.Yr. col B (data_only cached value)
                    if len(row) > wc and isinstance(row[wc], (int, float)):
                        opening_wdv = float(row[wc])
                    else:
                        opening_wdv = 0

                rate = 0
                if rc is not None and len(row) > rc and isinstance(row[rc], (int, float)):
                    rate = float(row[rc])
                else:
                    # Try to find rate in later columns (look for value 5-100)
                    for ci in range(max(wc + 3, 5), min(len(row), 12)):
                        v = row[ci]
                        if isinstance(v, (int, float)) and 5 <= v <= 100:
                            rate = float(v)
                            break

                assets.append({
                    "name": nm,
                    "opening_wdv": opening_wdv,
                    "rate": rate,
                    "row": i + 1,
                })

            if assets:
                result["fixed_assets"] = {
                    "sheet": fa_sheet,
                    "assets": assets,
                }

        wb.close()
        wb_f.close()

        return jsonify({"status": "success", **result})

    except Exception as e:
        app.logger.error("tb-read-bs failed:\n%s", traceback.format_exc())
        return jsonify({"status": "error", "message": f"Failed to read BS: {e}"}), 500
    finally:
        _cleanup(tmp)


@app.route("/tb-process", methods=["POST"])
def tb_process():
    user = _api_user()
    if not user:
        return jsonify({"status": "error", "message": _SESSION_MSG}), 401

    # Premium tool: block when no uploads left or plan expired (admin exempt).
    # A failed run still costs nothing — log_usage runs only on success.
    if not user["is_admin"] and uploads_remaining(user) <= 0:
        return jsonify({"status": "error", "message": no_upload_message(user)})

    if not TB_PROCESSOR_AVAILABLE:
        return jsonify({"status": "error", "message": "TB processor not available"}), 500

    tmp = None
    try:
        tb_file = request.files.get("tb_file")
        bs_file = request.files.get("bs_file")

        if not tb_file or not bs_file:
            return jsonify({"status": "error", "message": "Both Trial Balance and BS template files are required"})

        # 🔍 Safely parse user mappings from frontend
        raw_mappings = request.form.get("user_mappings", "{}")
        try:
            user_mapping = json.loads(raw_mappings)
            # Clean keys & values: strip spaces, ignore empty/auto
            user_mapping = {
                str(k).strip(): str(v).strip()
                for k, v in user_mapping.items()
                if v and str(v).strip().lower() not in ("", "auto", "none", "ignore")
            }
        except Exception:
            user_mapping = {}

        # Read Capital & FA user entries (if any)
        raw_cap = request.form.get("capital_entries", "[]")
        raw_fa  = request.form.get("fa_entries", "[]")
        try:
            cap_entries = json.loads(raw_cap)
        except Exception:
            cap_entries = []
        try:
            fa_entries = json.loads(raw_fa)
        except Exception:
            fa_entries = []

        client_name = request.form.get("client_name", "Balance_Sheet").strip()
        cy_year = request.form.get("cy_year", "2025").strip()

        tmp = tempfile.mkdtemp()
        tb_orig = tb_file.filename or "tb.xlsx"
        tb_ext = ".pdf" if tb_orig.lower().endswith(".pdf") else ".xlsx"
        tb_path  = os.path.join(tmp, "tb" + tb_ext)
        bs_path  = os.path.join(tmp, "bs_template.xlsx")
        out_path = os.path.join(tmp, "bs_output.xlsx")

        tb_file.save(tb_path)
        bs_file.save(bs_path)

        # Process using the updated tb_processor
        result = process_tb_to_bs(
            tb_path, bs_path, out_path,
            user_mapping=user_mapping,
        )

        if result.get("status") == "error":
            return jsonify(result)

        # ── NOTE: FA rollover intentionally NOT run here ────────────────
        # _rollover_fixed_assets() is designed for the YEAR-SHIFT tool,
        # where CY data becomes PY data for a new fiscal year. The TB→BS
        # tool is a different workflow: it fills CY figures into an
        # EXISTING template whose "Fixed Assets P. Yr." sheet already
        # holds last year's correct closing data (e.g. Equipment/Car/
        # Motor Cycle WDV figures). Running the rollover here treated
        # that sheet as if it needed to be "shifted", overwriting its
        # rows/headers with the CY sheet's layout and wiping the real
        # data — causing the Fixed Assets note (and PPE on the BS) to
        # show 0 in the generated output.
        #
        # The BS template's FA C.Yr / FA P.Yr sheets are preserved
        # as-is by process_tb_to_bs() above; no further FA processing
        # is needed for this tool.

        # ── Inject Capital & FA user entries ──────────────────────────────
        if cap_entries or fa_entries:
            _inject_cap_fa(out_path, cap_entries, fa_entries, result.get("log", []))

        h = os.urandom(16).hex()
        dest = os.path.join(OUTPUT_DIR, h + "_out.xlsx")
        shutil.move(out_path, dest)

        safe_name = "".join(c if c.isalnum() or c in "-_ " else "_" for c in client_name)
        fname = f"{safe_name}_BS_{cy_year}.xlsx"
        log_usage(user["id"], fname)

        # Extract aggregated P&L figures for UI success page
        aggregated_vals = result.get("aggregated", {}) or {}
        revenue_val        = result.get("revenue", aggregated_vals.get("revenue", 0))
        other_income_val   = result.get("other_income", aggregated_vals.get("other_income", 0))
        direct_expenses_val= aggregated_vals.get("direct_expenses", 0)
        opening_stock_val  = result.get("opening_stock", aggregated_vals.get("opening_stock", 0))
        closing_stock_val  = result.get("closing_stock", aggregated_vals.get("inventories", 0))
        purchases_val      = aggregated_vals.get("purchases", 0)
        employee_exp_val   = aggregated_vals.get("employee_expenses", 0)
        other_exp_val      = aggregated_vals.get("other_expenses", 0)
        depreciation_val   = aggregated_vals.get("depreciation", 0)
        finance_cost_val   = aggregated_vals.get("finance_cost", 0)
        tax_expense_val    = aggregated_vals.get("tax_expense", 0)

        total_assets_val   = result.get("total_assets", 0)
        total_liab_val     = result.get("total_liabilities", 0)
        net_profit_val     = result.get("net_profit", 0)
        diff_val           = abs(float(total_assets_val) - float(total_liab_val))

        return jsonify({
            "status":    "success",
            "log":      result.get("log", []),
            "file_id":  h,
            "filename": fname,
            "aggregated":      aggregated_vals,
            "revenue":         revenue_val,
            "other_income":    other_income_val,
            "direct_expenses": direct_expenses_val,
            "opening_stock":   opening_stock_val,
            "closing_stock":   closing_stock_val,
            "purchases":       purchases_val,
            "employee_expenses": employee_exp_val,
            "other_expenses":  other_exp_val,
            "depreciation":    depreciation_val,
            "finance_cost":    finance_cost_val,
            "tax_expense":     tax_expense_val,
            "tally": {
                "balanced":       bool(result.get("tally_ok", False)),
                "total_assets":   total_assets_val,
                "total_liabilities": total_liab_val,
                "difference":     diff_val,
                "profit":         net_profit_val,
                "user_mappings_applied": len(user_mapping or {}),
            },
        })

    except Exception as e:
        app.logger.error("tb-process failed:\n%s", traceback.format_exc())
        return jsonify({"status": "error", "message": f"Processing failed: {e}"}), 500
    finally:
        _cleanup(tmp)
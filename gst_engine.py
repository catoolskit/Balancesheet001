# Split out of app.py on 03-Dec-2026. Code moved unchanged.
import os
import re



# ══════════════════════════════════════════════════════════════════════════════
#  GST RECONCILIATION — PROCESSING LOGIC
# ══════════════════════════════════════════════════════════════════════════════

_INDIA_STATE_CODE = {
    "jammu and kashmir":"01","jammu & kashmir":"01","j&k":"01",
    "himachal pradesh":"02","himachal":"02","punjab":"03","chandigarh":"04",
    "uttarakhand":"05","uttaranchal":"05","haryana":"06","delhi":"07","new delhi":"07",
    "rajasthan":"08","uttar pradesh":"09","u.p":"09","u.p.":"09","up":"09",
    "bihar":"10","sikkim":"11","arunachal pradesh":"12","nagaland":"13",
    "manipur":"14","mizoram":"15","tripura":"16","meghalaya":"17","assam":"18",
    "west bengal":"19","wb":"19","jharkhand":"20","odisha":"21","orissa":"21",
    "chhattisgarh":"22","chattisgarh":"22","madhya pradesh":"23","m.p":"23","mp":"23",
    "gujarat":"24","daman and diu":"25","dadra and nagar haveli":"26",
    "maharashtra":"27","andhra pradesh":"28","ap":"28","karnataka":"29","goa":"30",
    "lakshadweep":"31","kerala":"32","tamil nadu":"33","tamilnadu":"33","tn":"33",
    "puducherry":"34","pondicherry":"34","andaman and nicobar":"35",
    "telangana":"36","andhra pradesh (new)":"37","ladakh":"38",
}

def _folder_to_state_code(folder_name):
    import re as _r
    s = folder_name.strip()
    m = _r.search(r'(?:^|[/_\s-])(0[1-9]|[1-3][0-9])(?:$|[/_\s-])', s)
    if m: return m.group(1)
    if _r.fullmatch(r'(0[1-9]|[1-3][0-9])', s): return s
    sl = s.lower()
    for name in sorted(_INDIA_STATE_CODE, key=len, reverse=True):
        if name in sl: return _INDIA_STATE_CODE[name]
    return None


def _parse_gstr3b_pdf(pdf_path):
    """Extract Table 3.1(a) data from a GSTR-3B PDF using pymupdf (fitz).

    pymupdf is ~40× faster than pdfplumber (7 ms vs 300 ms per PDF) because
    it reads the raw PDF text stream directly without rendering.  It outputs
    each field on its own line (label then value), making the parse simpler
    and more reliable than pdfplumber's inline text.

    Falls back to a bytes-based call so the function also accepts raw bytes
    (for in-memory ZIP extraction without writing to disk).
    """
    import re

    result = {
        'taxable_value': 0.0, 'igst': 0.0, 'cgst': 0.0,
        'sgst': 0.0, 'cess': 0.0, 'total_tax': 0.0,
        'period': None, 'year': None, 'gstin': None,
        'trade_name': None, 'state_code': None,
    }

    def _num(s):
        try:
            return float(str(s).strip().replace(',', ''))
        except Exception:
            return 0.0

    try:
        import fitz  # pymupdf
        if isinstance(pdf_path, (bytes, bytearray)):
            doc = fitz.open(stream=pdf_path, filetype="pdf")
        else:
            doc = fitz.open(pdf_path)
        text = doc[0].get_text()
        doc.close()
    except Exception:
        return result

    lines = [ln.strip() for ln in text.split('\n')]

    # ── Metadata ─────────────────────────────────────────────────────────────
    # pymupdf puts each label on one line and the value on the next line.
    for i, line in enumerate(lines):
        nxt = lines[i + 1] if i + 1 < len(lines) else ''
        if line == 'Period':
            result['period'] = nxt or result['period']
        elif line == 'Year':
            result['year'] = nxt or result['year']
        elif line == 'GSTIN of the supplier':
            result['gstin'] = nxt
            if len(nxt) >= 2 and nxt[:2].isdigit():
                result['state_code'] = nxt[:2]
        elif 'Trade name, if any' in line:
            result['trade_name'] = nxt or result['trade_name']

    # ── Table 3.1 rows A, B, C, E — sum all four, exclude D (reverse charge) ─
    # Structure per row: label line(s), then 5 values: taxable, igst, cgst, sgst, cess
    # Row markers (as they appear in PDF text):
    #   (a) Outward taxable supplies (other than zero rated, nil rated and exempted)
    #   (b) Outward taxable supplies (zero rated)
    #   (c ) Other outward supplies (nil rated, exempted)
    #   (d) Inward supplies (liable to reverse charge)   ← EXCLUDED
    #   (e) Non-GST outward supplies

    def _extract_row_values(lines, start_idx, end_label_substr):
        """From start_idx, skip past the label (until end_label_substr found),
        then collect the next 5 numeric/dash tokens as [taxable, igst, cgst, sgst, cess]."""
        j = start_idx
        # advance until we hit the end of the label text
        while j < len(lines) and end_label_substr not in lines[j].lower():
            j += 1
        nums = []
        k = j + 1
        while k < len(lines) and len(nums) < 5:
            v = lines[k].replace(',', '').strip()
            if re.match(r'^-?\d+\.?\d*$', v):
                nums.append(float(v))
            elif v in ('-', '\u2013', '\u2014', ''):
                nums.append(0.0)
            elif v.startswith('('):
                break   # hit the next row label — stop
            k += 1
        return nums if len(nums) >= 5 else None

    row_a = row_b = row_c = row_e = None
    for i, line in enumerate(lines):
        stripped = line.strip()
        if stripped.startswith('(a)') and 'Outward taxable' in stripped and row_a is None:
            row_a = _extract_row_values(lines, i, 'exempted')
        elif stripped.startswith('(b)') and 'zero rated' in stripped.lower() and row_b is None:
            row_b = _extract_row_values(lines, i, 'zero rated')
        elif stripped.startswith('(c') and 'nil rated' in stripped.lower() and row_c is None:
            row_c = _extract_row_values(lines, i, 'exempted')
        elif stripped.startswith('(e)') and 'Non-GST' in stripped and row_e is None:
            row_e = _extract_row_values(lines, i, 'supplies')

    # Sum A + B + C + E for each column
    def _col(rows, idx):
        return sum(r[idx] for r in rows if r is not None)

    rows_abce = [r for r in [row_a, row_b, row_c, row_e] if r is not None]
    if rows_abce:
        result['taxable_value'] = _col(rows_abce, 0)
        result['igst']          = _col(rows_abce, 1)
        result['cgst']          = _col(rows_abce, 2)
        result['sgst']          = _col(rows_abce, 3)
        result['cess']          = _col(rows_abce, 4)
        result['total_tax']     = result['igst'] + result['cgst'] + result['sgst'] + result['cess']

    return result


def _month_key(period_name, fy_str):
    """Convert GSTR3B period 'December' + year '2025-26' to 'Dec-25' format.
    Handles both full names ('January') and abbreviations ('Jan')."""
    month_abbr = {
        'january': 'Jan', 'february': 'Feb', 'march': 'Mar', 'april': 'Apr',
        'may': 'May', 'june': 'Jun', 'july': 'Jul', 'august': 'Aug',
        'september': 'Sep', 'october': 'Oct', 'november': 'Nov', 'december': 'Dec',
        # Also accept 3-letter abbreviations directly
        'jan': 'Jan', 'feb': 'Feb', 'mar': 'Mar', 'apr': 'Apr',
        'jun': 'Jun', 'jul': 'Jul', 'aug': 'Aug', 'sep': 'Sep',
        'oct': 'Oct', 'nov': 'Nov', 'dec': 'Dec',
    }
    abbr = month_abbr.get(period_name.lower().strip())
    if not abbr:
        return None
    # FY "2025-26" means Apr 2025 - Mar 2026
    # Apr-Mar months: Apr,May,...,Dec use first year; Jan,Feb,Mar use second
    try:
        fy_start = int(fy_str.split('-')[0])
    except:
        return None
    if abbr in ('Jan', 'Feb', 'Mar'):
        yr = fy_start + 1
    else:
        yr = fy_start
    return f"{abbr}-{str(yr)[2:]}"


def _process_gst_reconciliation(sales_path, gst_zip_path, mappings, output_path, manual_sales=None):
    """Process GST reconciliation and generate output Excel.
    If manual_sales is provided (dict of norm_month_key: float), skip reading sales_path.
    """
    from openpyxl import load_workbook as lb
    from openpyxl import Workbook
    from openpyxl.styles import Font, Alignment, Border, Side, PatternFill
    from openpyxl.utils import get_column_letter
    import tempfile, shutil

    log = []

    # --- 1. Read Sales Summary ---
    # manual_sales bypasses Excel reading: {norm_month: total_float}
    if manual_sales is not None:
        sales_data = {k: {'__manual__': v} for k, v in manual_sales.items() if v and v > 0}
        log.append(f"Manual sales: {', '.join(sales_data.keys())}")
    else:
        wb_sales = lb(sales_path, read_only=True, data_only=True)
        ws = wb_sales[wb_sales.sheetnames[0]]
        rows = list(ws.iter_rows(min_row=1, max_row=500, values_only=False))
        wb_sales.close()

        # Find header row (first row with "Month" in col A or similar)
        header_idx = None
        for i, row in enumerate(rows):
            a_val = str(row[0].value or '').strip().lower()
            if a_val in ('month', 'months', 'period'):
                header_idx = i
                break
        if header_idx is None:
            for i, row in enumerate(rows):
                non_empty = [c for c in row if c.value is not None]
                has_text = any(
                    isinstance(c.value, str) and c.value.strip()
                    and c.value.strip().lower() not in ('total', 'grand total', 'subtotal')
                    for c in non_empty
                )
                has_numeric = any(isinstance(c.value, (int, float)) for c in non_empty)
                if len(non_empty) >= 1 and has_text and not has_numeric:
                    header_idx = i
                    break
        if header_idx is None:
            for i, row in enumerate(rows):
                if any(c.value is not None for c in row):
                    header_idx = i
                    break
        if header_idx is None:
            return {'status': 'error', 'message': 'Could not find header row in sales file.'}

        header_row = rows[header_idx]
        col_headers = {str(c.value).strip(): c.column - 1 for c in header_row if c.value}
        log.append(f"Sales columns found: {', '.join(col_headers.keys())}")

        month_col_idx = 0
        for hdr, idx in col_headers.items():
            if hdr.lower() in ('month', 'months', 'period'):
                month_col_idx = idx
                break

        def _parse_sales_val(val):
            if val is None: return 0.0
            if isinstance(val, (int, float)): return float(val)
            s = str(val).strip().replace(',', '')
            try: return float(s)
            except: return 0.0

        _DT_MNAMES = {1:'January',2:'February',3:'March',4:'April',5:'May',6:'June',
                      7:'July',8:'August',9:'September',10:'October',11:'November',12:'December'}
        sales_data = {}
        for row in rows[header_idx + 1:]:
            month_val = row[month_col_idx].value if len(row) > month_col_idx else None
            if month_val is None:
                continue
            if hasattr(month_val, 'month') and hasattr(month_val, 'year'):
                month_val = f"{_DT_MNAMES[month_val.month]}-{str(month_val.year)[2:]}"
            ms = str(month_val).strip()
            if 'total' in ms.lower() or 'grand' in ms.lower():
                continue
            row_data = {}
            for hdr, idx in col_headers.items():
                if hdr.lower() in ('month', 'months', 'period'):
                    continue
                try:
                    val = row[idx].value if len(row) > idx else None
                    row_data[hdr] = _parse_sales_val(val)
                except:
                    row_data[hdr] = 0.0
            if ms not in sales_data:
                sales_data[ms] = row_data
            else:
                if sum(abs(v) for v in row_data.values()) > sum(abs(v) for v in sales_data[ms].values()):
                    sales_data[ms] = row_data

        log.append(f"Sales months found: {', '.join(sales_data.keys())}")

    # --- 2. Extract GSTR 3B data from ZIP ---
    gst_data = {}  # {state_code: {month_key: {taxable, igst, cgst, sgst, cess, total_tax}}}
    trade_names = {}

    tmpdir = tempfile.mkdtemp()
    try:
        import zipfile as zf

        # Read PDFs directly from ZIP bytes — no extractall, no temp-file I/O.
        # Also deduplicate: some client ZIPs contain each PDF twice (once in a
        # named-city folder like "Ludhiana/" and again under the state-code
        # folder "03/").  Skip any filename already seen.
        pdf_tasks = []
        _seen_paths: set = set()
        _folder_sc_hint: dict = {}
        _sc_display_name: dict = {}
        with zf.ZipFile(gst_zip_path, 'r') as _z:
            for entry in _z.infolist():
                fname = entry.filename.split('/')[-1]
                if not fname.lower().endswith('.pdf'):
                    continue
                if 'certificate' in entry.filename.lower():
                    continue
                if entry.filename.lower() in _seen_paths:
                    continue
                _seen_paths.add(entry.filename.lower())
                import re as _rd
                for seg in reversed(entry.filename.rstrip('/').split('/')[:-1]):
                    sc = _folder_to_state_code(seg)
                    if sc:
                        _folder_sc_hint[entry.filename] = sc
                        if sc not in _sc_display_name:
                            disp = _rd.sub(r'^(gst\s*3b\s*|gst\s+)', '', seg.strip(), flags=_rd.IGNORECASE).strip() or seg.strip()
                            _sc_display_name[sc] = disp
                        break
                pdf_bytes = _z.read(entry.filename)
                pdf_tasks.append((pdf_bytes, fname, entry.filename))

        log.append(f"Found {len(pdf_tasks)} GSTR 3B PDFs — parsing...")
        if _sc_display_name:
            log.append(f"  State hints: {_sc_display_name}")

        from concurrent.futures import ThreadPoolExecutor, as_completed
        def _parse_task(args):
            pdf_bytes, fname, entry_path = args
            return fname, entry_path, _parse_gstr3b_pdf(pdf_bytes)

        with ThreadPoolExecutor(max_workers=4) as pool:
            futures = {pool.submit(_parse_task, t): t for t in pdf_tasks}
            for future in as_completed(futures):
                try:
                    fname, entry_path, result = future.result(timeout=30)
                except Exception as _e:
                    log.append(f"  ⚠ PDF parse error: {_e}")
                    continue

                if result and not result.get('state_code'):
                    _sc = _folder_sc_hint.get(entry_path)
                    # Feature 2: If no folder hint, extract state code from GSTIN
                    # embedded in filename e.g. GSTR3B_03AACCV3855D1ZM_042026.pdf
                    if not _sc:
                        import re as _rg
                        _gm = _rg.search(r'GSTR3?B_([0-9]{2}[A-Z0-9]{13})_', fname, _rg.IGNORECASE)
                        if _gm:
                            _gstin = _gm.group(1)
                            if _gstin[:2].isdigit():
                                _sc = _gstin[:2]
                                if _sc not in _sc_display_name:
                                    _sc_display_name[_sc] = _gstin
                    result['state_code'] = _sc

                if result and result['state_code'] and result['period']:
                    sc = result['state_code']

                    # ── CRITICAL FIX: derive month from FILENAME not PDF period ──
                    mk = None
                    fn_base = os.path.splitext(fname)[0]
                    fn_parts = fn_base.split('_')
                    fn_mmyyyy = fn_parts[-1] if fn_parts else ''
                    if len(fn_mmyyyy) == 6 and fn_mmyyyy.isdigit():
                        mm   = int(fn_mmyyyy[:2])
                        yyyy = int(fn_mmyyyy[2:])
                        _MNAMES = {1:'January',2:'February',3:'March',4:'April',
                                   5:'May',6:'June',7:'July',8:'August',
                                   9:'September',10:'October',11:'November',12:'December'}
                        fn_period = _MNAMES.get(mm, result['period'])
                        fn_fy_start = yyyy - 1 if mm <= 3 else yyyy
                        fn_fy = f"{fn_fy_start}-{str(fn_fy_start+1)[2:]}"
                        mk = _month_key(fn_period, fn_fy)
                        if mk and mk != _month_key(result['period'], result['year'] or ''):
                            log.append(f"  ℹ Quarterly filer: PDF says '{result['period']}' "
                                       f"but filename says {fn_period} → using '{mk}'")

                    if not mk:
                        mk = _month_key(result['period'], result['year'] or '')

                    if mk:
                        if sc not in gst_data:
                            gst_data[sc] = {}
                        if mk in gst_data[sc]:
                            existing = gst_data[sc][mk]
                            existing['taxable_value'] += result['taxable_value']
                            existing['igst']          += result['igst']
                            existing['cgst']          += result['cgst']
                            existing['sgst']          += result['sgst']
                            existing['cess']          += result['cess']
                            existing['total_tax']     += result['total_tax']
                        else:
                            gst_data[sc][mk] = result
                        if result.get('trade_name'):
                            trade_names[sc] = result['trade_name']
                        log.append(f"Parsed: State {sc} / {mk} — taxable ₹{result['taxable_value']:,.2f}")
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)

    if not gst_data:
        return {'status': 'error', 'message': 'No valid GSTR 3B PDFs found in the ZIP.'}

    for sc, disp in _sc_display_name.items():
        if sc not in trade_names:
            trade_names[sc] = disp

    # ── Normalize month keys so sales & GSTR3B match ─────────────────
    # Sales might have "April","May" or "Dec-25","Jan-26" etc.
    # GSTR3B uses "Dec-25","Mar-26" from _month_key().
    import re as _re
    _MF = {'january':'jan','february':'feb','march':'mar','april':'apr',
           'may':'may','june':'jun','july':'jul','august':'aug',
           'september':'sep','october':'oct','november':'nov','december':'dec'}

    def _norm_month(raw):
        s = str(raw).strip().lower().rstrip('.')
        # "Dec-25" / "Jan-26"
        m = _re.match(r'^([a-z]+)-?(\d{2,4})$', s)
        if m:
            mon = _MF.get(m.group(1), m.group(1)[:3])
            return f"{mon}-{m.group(2)[-2:]}"
        # "April" / "December" (full, no year)
        if s in _MF:
            return _MF[s]
        if s[:3] in _MF.values():
            return s[:3]
        return s

    # Normalize sales keys
    sales_data = {_norm_month(k): v for k, v in sales_data.items()}
    # Normalize GSTR3B month keys
    for sc in list(gst_data.keys()):
        gst_data[sc] = {_norm_month(mk): d for mk, d in gst_data[sc].items()}

    log.append(f"Normalized: Sales={sorted(sales_data.keys())}")
    if gst_data:
        sample_sc = next(iter(gst_data))
        log.append(f"  GSTR3B[{sample_sc}]={sorted(gst_data[sample_sc].keys())}")

    # ── KEY FIX: Align month keys when sales has no year suffix ──────────────
    # Sales: {"apr": {...}, "may": {...}, ...}   (bare 3-letter, no year)
    # GSTR3B: {"apr-25": {...}, "may-25": {...}, ...}  (with 2-digit year)
    # If ALL sales keys are bare (no "-") but GSTR3B keys all have "-",
    # remap sales keys by prepending the matching year from GSTR3B.
    sales_bare   = all('-' not in k for k in sales_data.keys())
    gstr_with_yr = any('-' in mk for sc_d in gst_data.values() for mk in sc_d.keys())

    if sales_bare and gstr_with_yr:
        # Build a bare→with-year map from GSTR3B keys
        # e.g. "apr" → "apr-25", "jan" → "jan-26"
        bare_to_full = {}
        for sc_d in gst_data.values():
            for mk in sc_d.keys():
                if '-' in mk:
                    bare = mk.split('-')[0]  # "apr-25" → "apr"
                    bare_to_full[bare] = mk   # last one wins (same across states)
        if bare_to_full:
            remapped = {}
            for bare_k, v in sales_data.items():
                full_k = bare_to_full.get(bare_k, bare_k)  # fallback: keep original
                remapped[full_k] = v
            sales_data = remapped
            log.append(f"Month key alignment: Sales remapped to year-suffixed keys: {sorted(sales_data.keys())}")

    # Also handle reverse: GSTR3B bare, Sales with year
    gstr_bare   = all('-' not in mk for sc_d in gst_data.values() for mk in sc_d.keys())
    sales_with_yr = any('-' in k for k in sales_data.keys())
    if gstr_bare and sales_with_yr:
        sales_bare_to_full = {}
        for k in sales_data.keys():
            if '-' in k:
                bare = k.split('-')[0]
                sales_bare_to_full[bare] = k
        for sc in list(gst_data.keys()):
            remapped = {}
            for mk, d in gst_data[sc].items():
                full_k = sales_bare_to_full.get(mk, mk)
                remapped[full_k] = d
            gst_data[sc] = remapped
        log.append(f"Month key alignment: GSTR3B remapped to year-suffixed keys")

    # --- 3. Build output Excel ---
    wb = Workbook()
    ws_out = wb.active
    ws_out.title = "Reconciliation"

    # Styles
    hdr_font = Font(name='Arial', bold=True, size=11)
    hdr_fill = PatternFill('solid', fgColor='1F4E79')
    hdr_font_w = Font(name='Arial', bold=True, size=11, color='FFFFFF')
    sub_fill = PatternFill('solid', fgColor='D6E4F0')
    num_fmt = '#,##0.00'
    thin = Side(style='thin', color='B4B4B4')
    border = Border(left=thin, right=thin, top=thin, bottom=thin)
    center = Alignment(horizontal='center', vertical='center', wrap_text=True)
    diff_neg_font = Font(name='Arial', color='CC0000', bold=True, size=10)
    diff_pos_font = Font(name='Arial', color='006600', bold=True, size=10)
    data_font = Font(name='Arial', size=10)

    # Title
    entity = trade_names.get(list(gst_data.keys())[0], 'Entity')
    ws_out['A1'] = f"{entity} — GST Reconciliation (Sales Books vs GSTR 3B)"
    ws_out['A1'].font = Font(name='Arial', bold=True, size=14, color='1F4E79')
    ws_out.merge_cells('A1:I1')
    ws_out['A2'] = "Table 3.1: Points A + B + C + E (Excludes D — Reverse Charge)"
    ws_out['A2'].font = Font(name='Arial', italic=True, size=10, color='666666')
    ws_out.merge_cells('A2:I2')

    # Headers (row 4)
    headers = ['Month', 'GST State Code', 'Sale in Books',
               'Sale in GSTR 3B\n(Excl. Tax)', 'Tax Amount\n(IGST+CGST+SGST+Cess)',
               'Difference 1\n(Books − GSTR3B)',
               'Difference 2\n(Books − GSTR3B incl. Tax)',
               'IGST', 'CGST', 'SGST']
    for c, h in enumerate(headers, 1):
        cell = ws_out.cell(row=4, column=c, value=h)
        cell.font = hdr_font_w
        cell.fill = hdr_fill
        cell.alignment = center
        cell.border = border

    # ── Detect consolidated vs split-by-location mode ──────────────────────
    # In manual_sales mode, always treat as consolidated (one figure per month)
    _is_manual = manual_sales is not None
    if _is_manual and 'col_headers' not in dir():
        col_headers = {}
    forced_consolidated = _is_manual or ("__consolidated__" in mappings)
    consolidated_hint   = mappings.pop("__consolidated__", "") if (not _is_manual and "__consolidated__" in mappings) else ""
    non_empty_cols = [v.strip() for v in mappings.values() if v and v.strip()]
    is_consolidated = forced_consolidated or (not non_empty_cols or len(set(c.lower() for c in non_empty_cols)) == 1)

    consolidated_col = None
    if _is_manual:
        # Manual mode: sales_data keys are month keys, value dict has '__manual__' key
        consolidated_col = "__manual__"
        log.append(f"✅ Manual sales entry mode — {len(sales_data)} months with data")
    elif is_consolidated:
        if forced_consolidated and consolidated_hint and consolidated_hint != "__auto__":
            matched = next((h for h in col_headers if h.lower()==consolidated_hint.lower()), consolidated_hint)
            non_empty_cols = [matched]
        if non_empty_cols:
            consolidated_col = next((h for h in col_headers if h.lower()==non_empty_cols[0].lower()), non_empty_cols[0])
        else:
            for hdr in col_headers:
                if hdr.lower() in ("month","months","period"): continue
                if any(mdata.get(hdr,0) for mdata in sales_data.values()):
                    consolidated_col = hdr; break
        if consolidated_col:
            log.append(f"✅ Consolidated mode — books column: '{consolidated_col}'")
        else:
            return {"status":"error","message":"Could not find sales data column."}

    all_state_codes = sorted(gst_data.keys())
    valid_mappings = {}
    if is_consolidated:
        for sc in all_state_codes: valid_mappings[sc] = consolidated_col
    else:
        for sc, col_name in mappings.items():
            if not col_name or not col_name.strip(): continue
            matched = next((h for h in col_headers if h.lower()==col_name.lower().strip()), None)
            if matched: valid_mappings[sc] = matched
            else: log.append(f"⚠ Column '{col_name}' not found for state {sc} — skipped")
        if not valid_mappings:
            return {"status":"error","message":"No valid mappings found."}

    log.append(f"Mode: {'Manual/Consolidated' if _is_manual else ('Consolidated' if is_consolidated else 'Split')} · States: {', '.join(sorted(valid_mappings.keys()))}")

    # GSTR3B months ONLY — never include sales-only months in output
    gstr_months_set = {mk for sc_d in gst_data.values() for mk in sc_d.keys()}
    all_months = sorted(gstr_months_set, key=lambda x: _month_sort_key(x))

    def _pretty(mk):
        p = mk.split("-"); return f"{p[0].capitalize()}-{p[1]}" if len(p)==2 else mk.capitalize()

    def _sales_val(mk, col):
        # Manual mode: col is "__manual__", value is stored directly
        if col == "__manual__":
            v = sales_data.get(mk, {}).get("__manual__") or 0.0
            return float(v)
        v = sales_data.get(mk,{}).get(col) or sales_data.get(mk.split("-")[0],{}).get(col) or 0.0
        return float(v)

    def _sc_lbl(sc):
        d = trade_names.get(sc,""); return f"{sc} — {d}" if d else sc

    row_num = 5
    month_totals = {}

    for month in all_months:
        pretty = _pretty(month)
        first = True

        if is_consolidated:
            gt=tt=it=ct=st=0.0
            for sc in all_state_codes:
                ge=gst_data.get(sc,{}).get(month)
                gv=ge["taxable_value"] if ge else 0.0; tv=ge["total_tax"] if ge else 0.0
                iv=ge["igst"] if ge else 0.0; cv=ge["cgst"] if ge else 0.0; sv=ge["sgst"] if ge else 0.0
                gt+=gv; tt+=tv; it+=iv; ct+=cv; st+=sv
                nil="  ← Nil Return" if gv==0 else ""
                vals=[pretty if first else "",_sc_lbl(sc)+nil,"",gv,tv,"","",iv,cv,sv]
                for c,v in enumerate(vals,1):
                    cell=ws_out.cell(row=row_num,column=c,value=v)
                    cell.font=data_font; cell.border=border
                    if c>=4 and isinstance(v,(int,float)):
                        cell.number_format=num_fmt; cell.alignment=Alignment(horizontal="right")
                    if c<=2: cell.alignment=center
                    if gv==0 and c>=4: cell.font=Font(name="Arial",size=10,color="999999")
                first=False; row_num+=1
            bv=_sales_val(month,consolidated_col)
            d1=bv-gt; d2=bv-(gt+tt)
            sv2=[f"{pretty} — Books vs GSTR3B Total","",bv,gt,tt,d1,d2,it,ct,st]
            for c,v in enumerate(sv2,1):
                cell=ws_out.cell(row=row_num,column=c,value=v)
                cell.font=Font(name="Arial",bold=True,size=10); cell.fill=sub_fill; cell.border=border
                if c>=3 and isinstance(v,(int,float)):
                    cell.number_format=num_fmt; cell.alignment=Alignment(horizontal="right")
                if c in(6,7) and isinstance(v,(int,float)):
                    cc="CC0000" if v<-0.5 else("006600" if v>0.5 else"000000")
                    cell.font=Font(name="Arial",bold=True,size=10,color=cc); cell.fill=sub_fill
            month_totals[month]={"books":bv,"gstr":gt,"tax":tt,"igst":it,"cgst":ct,"sgst":st}
            row_num+=2; continue

        for sc in all_state_codes:
            if sc not in valid_mappings: continue
            bv=_sales_val(month,valid_mappings[sc])
            ge=gst_data.get(sc,{}).get(month)
            gv=ge["taxable_value"] if ge else 0.0; tv=ge["total_tax"] if ge else 0.0
            iv=ge["igst"] if ge else 0.0; cv=ge["cgst"] if ge else 0.0; sv=ge["sgst"] if ge else 0.0
            if month not in month_totals:
                month_totals[month]={"books":0,"gstr":0,"tax":0,"igst":0,"cgst":0,"sgst":0}
            mt=month_totals[month]
            mt["books"]+=bv;mt["gstr"]+=gv;mt["tax"]+=tv;mt["igst"]+=iv;mt["cgst"]+=cv;mt["sgst"]+=sv
            vals=[pretty if first else "",_sc_lbl(sc),bv,gv,tv,bv-gv,bv-(gv+tv),iv,cv,sv]
            for c,v in enumerate(vals,1):
                cell=ws_out.cell(row=row_num,column=c,value=v)
                cell.font=data_font; cell.border=border
                if c>=3 and isinstance(v,(int,float)):
                    cell.number_format=num_fmt; cell.alignment=Alignment(horizontal="right")
                if c in(6,7) and isinstance(v,(int,float)):
                    cell.font=diff_neg_font if v<-0.5 else(diff_pos_font if v>0.5 else data_font)
                if c<=2: cell.alignment=center
            first=False; row_num+=1

        if month in month_totals:
            mt=month_totals[month]
            sv2=[f"{pretty} Total","",mt["books"],mt["gstr"],mt["tax"],
                 mt["books"]-mt["gstr"],mt["books"]-mt["gstr"]-mt["tax"],mt["igst"],mt["cgst"],mt["sgst"]]
            for c,v in enumerate(sv2,1):
                cell=ws_out.cell(row=row_num,column=c,value=v)
                cell.font=Font(name="Arial",bold=True,size=10); cell.fill=sub_fill; cell.border=border
                if c>=3 and isinstance(v,(int,float)):
                    cell.number_format=num_fmt; cell.alignment=Alignment(horizontal="right")
                if c in(6,7) and isinstance(v,(int,float)):
                    cc="CC0000" if v<-0.5 else("006600" if v>0.5 else"000000")
                    cell.font=Font(name="Arial",bold=True,size=10,color=cc); cell.fill=sub_fill
            row_num+=1
        row_num+=1

    grand={"books":0,"gstr":0,"tax":0,"igst":0,"cgst":0,"sgst":0}
    for mt in month_totals.values():
        for k in grand: grand[k]+=mt[k]
    gv2=["GRAND TOTAL","",grand["books"],grand["gstr"],grand["tax"],
         grand["books"]-grand["gstr"],grand["books"]-grand["gstr"]-grand["tax"],
         grand["igst"],grand["cgst"],grand["sgst"]]
    for c,v in enumerate(gv2,1):
        cell=ws_out.cell(row=row_num,column=c,value=v)
        cell.font=Font(name="Arial",bold=True,size=11,color="FFFFFF")
        cell.fill=PatternFill("solid",fgColor="1F4E79"); cell.border=border
        if c>=3 and isinstance(v,(int,float)):
            cell.number_format=num_fmt; cell.alignment=Alignment(horizontal="right")

    widths=[22,26,18,20,20,20,22,15,13,13]
    for i,w in enumerate(widths,1): ws_out.column_dimensions[get_column_letter(i)].width=w
    ws_out.freeze_panes="A5"
    wb.save(output_path)
    log.append(f"Output: {len(month_totals)} months (GSTR3B only) x {len(all_state_codes)} states")
    return {"status":"success","log":log}



def _month_sort_key(ms):
    """Sort key for month strings like 'Apr-25', 'Dec-25', 'Jan-26', or bare 'apr','may'."""
    month_order = {'apr':1,'may':2,'jun':3,'jul':4,'aug':5,'sep':6,
                   'oct':7,'nov':8,'dec':9,'jan':10,'feb':11,'mar':12}
    parts = ms.lower().split('-')
    if len(parts) == 2:
        m = month_order.get(parts[0][:3], 0)
        try: y = int(parts[1])
        except: y = 0
        return (y, m)
    # Bare month name (no year)
    m = month_order.get(ms.lower()[:3], 0)
    if m: return (0, m)
    return (99, 99)

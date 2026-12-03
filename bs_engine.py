# Split out of app.py on 03-Dec-2026. Code moved unchanged.
from processor import detect_fixed_asset_sheet_names





def _rollover_fixed_assets(output_path, cy_year, log, source_path=None):
    """
    Fixed-assets rollover for the year-shift tool.

    Behavior:
    1. Output Fixed Assets P. Yr. becomes a value snapshot of the uploaded
       Fixed Assets C. Yr. sheet.
    2. Output Fixed Assets C. Yr. keeps formulas, but additions/sale inputs are
       cleared so the new year opens from the mirrored PY closing balances.

    PERFORMANCE FIX (2026-07-10): moved workbook opens AFTER the FA sheet
    detection check so files without FA sheets (e.g. Deluxe format) return
    immediately without paying the openpyxl load cost. Also uses
    _fast_load_workbook to strip bloated styles.xml (38k+ named styles) that
    cause 7s+ load times, preventing Render request timeouts.
    """
    from openpyxl.cell import MergedCell as _MC
    import re as _re
    import zipfile as _zf

    # ── Fast sheet-name check BEFORE opening any workbook ────────────────────
    # Avoids paying 4 × ~7s openpyxl opens when no FA sheet exists.
    try:
        with _zf.ZipFile(output_path, "r") as _zi:
            _wb_xml = _zi.read("xl/workbook.xml").decode("utf-8", errors="replace")
        import re as _re2
        _snames_quick = _re2.findall(r'<sheet\b[^>]*name="([^"]+)"', _wb_xml)
    except Exception:
        _snames_quick = []
    _cy_quick, _py_quick = detect_fixed_asset_sheet_names(_snames_quick)
    if not _cy_quick:
        log.append("⚠ FA C.Yr. sheet not found — skipping FA rollover")
        return

    # ── Use fast loader to strip bloated styles before openpyxl opens ────────
    try:
        from processor import _fast_load_workbook as _flwb
    except ImportError:
        from openpyxl import load_workbook as _flwb

    def _lwb(path, **kwargs):
        return _flwb(path, **kwargs)

    wb = _lwb(output_path)
    wb_do = _lwb(output_path, data_only=True)
    src_wb = src_wb_do = None
    if source_path:
        src_wb = _lwb(source_path)
        src_wb_do = _lwb(source_path, data_only=True)

    try:
        cy_sn, py_sn = detect_fixed_asset_sheet_names(wb.sheetnames)
        if not cy_sn:
            log.append("⚠ FA C.Yr. sheet not found")
            return

        ws_cy = wb[cy_sn]
        ws_cy_do = wb_do[cy_sn]

        src_sheetnames = src_wb.sheetnames if src_wb else wb.sheetnames
        src_cy_sn, _ = detect_fixed_asset_sheet_names(src_sheetnames)
        src_cy_ws = src_wb[src_cy_sn] if src_wb and src_cy_sn else wb[cy_sn]
        src_cy_ws_do = src_wb_do[src_cy_sn] if src_wb_do and src_cy_sn else wb_do[cy_sn]

        # Detect FA layout from current CY sheet
        op_col = 2; ag_col = 3; al_col = 4; sl_col = 5; rt_col = 7; cl_col = 9
        data_start = 9
        date_row = 7
        for r in range(1, 15):
            vals = []
            for c in range(1, 12):
                cell = ws_cy.cell(r, c)
                vals.append("" if isinstance(cell, _MC) else str(cell.value or "").lower().strip())
            row_str = " ".join(vals)
            if "01.04" in row_str or "31.03" in row_str:
                date_row = r
            if "greater" in row_str or ("addition" in row_str and "sale" in row_str):
                data_start = r + 1
                for ci, v in enumerate(vals, 1):
                    if "w.d.v" in v and ci < 3: op_col = ci
                    elif "greater" in v: ag_col = ci
                    elif "less" in v and v != "less": al_col = ci
                    elif v in ("sale", "sales"): sl_col = ci
                    elif v in ("%", "rate", "rate %"): rt_col = ci
                    elif "w.d.v" in v and ci > 5: cl_col = ci

        # 1) Mirror source CY sheet → output PY sheet as a direct row-by-row copy.
        #
        # The PY sheet should be a COMPLETE HISTORICAL RECORD of the uploaded
        # CY year — including all additions (Camera DVR, Steel Angle, Car
        # additions etc.) and any sales (Property sale). This is the factual
        # data for the prior year and must not be filtered or omitted.
        #
        # Approach: copy every cell from src_cy_ws directly into ws_py,
        # row-for-row, column-for-column. For formula cells, write the
        # RESOLVED VALUE (from src_cy_ws_do) rather than the formula text,
        # since the PY sheet is a value-snapshot, not a live calculation sheet.
        # Exception: same-sheet formulas that have NO cross-sheet refs and
        # whose resolved value would be None (e.g. =B8+C8... on a section
        # header row) are left as None (blank), matching the source display.
        copied = 0
        if py_sn:
            ws_py = wb[py_sn]

            # First, blank the entire PY sheet so stale data from the old
            # prior-prior-year template doesn't bleed through.
            merged_children_py = set()
            for merged in ws_py.merged_cells.ranges:
                min_col, min_row, max_col, max_row = merged.bounds
                for rr in range(min_row, max_row + 1):
                    for cc in range(min_col, max_col + 1):
                        if (rr, cc) != (min_row, min_col):
                            merged_children_py.add((rr, cc))

            for r in range(1, ws_py.max_row + 1):
                for c in range(1, min(ws_py.max_column, src_cy_ws.max_column) + 1):
                    if (r, c) in merged_children_py:
                        continue
                    from openpyxl.cell import MergedCell as _MC2
                    tgt = ws_py.cell(r, c)
                    if isinstance(tgt, _MC2):
                        continue
                    tgt.value = None

            # Copy source CY → output PY row-by-row, cell-by-cell.
            # Find the last row that belongs to the FA table: the last row
            # that has EITHER a non-empty col A (asset/section name or Total)
            # OR a numeric rate value in col G (the Rate % column).
            # This excludes stray formula-overflow values that appear below
            # the table boundary in columns B-I with no corresponding label.
            src_last_row = 1
            for _r in range(src_cy_ws.max_row, 0, -1):
                _a = src_cy_ws_do.cell(_r, 1).value
                _g = src_cy_ws_do.cell(_r, rt_col).value
                if _a is not None or isinstance(_g, (int, float)):
                    src_last_row = _r
                    break

            for r in range(1, src_last_row + 1):
                for c in range(1, 10):  # strictly cols 1-9 only
                    src_cell_f = src_cy_ws.cell(r, c)
                    from openpyxl.cell import MergedCell as _MC3
                    if isinstance(src_cell_f, _MC3):
                        continue
                    val = src_cy_ws_do.cell(r, c).value
                    if val is None:
                        raw = src_cell_f.value
                        if not (isinstance(raw, str) and raw.startswith('=')):
                            val = raw
                    from openpyxl.cell import MergedCell as _MC4
                    tgt = ws_py.cell(r, c)
                    if isinstance(tgt, _MC4):
                        continue
                    tgt.value = val
                    # Copy cell formatting (border, font, fill, alignment,
                    # number_format) so the table borders render correctly
                    # in Excel — without this, the Total row's medium border
                    # is missing and it appears outside the table visually.
                    import copy
                    if src_cell_f.has_style:
                        tgt.border    = copy.copy(src_cell_f.border)
                        tgt.font      = copy.copy(src_cell_f.font)
                        tgt.fill      = copy.copy(src_cell_f.fill)
                        tgt.alignment = copy.copy(src_cell_f.alignment)
                        tgt.number_format = src_cell_f.number_format
                    if val is not None:
                        copied += 1

            # Copy column widths from source CY so PY columns match
            import copy
            for col_letter, col_dim in src_cy_ws.column_dimensions.items():
                ws_py.column_dimensions[col_letter].width = col_dim.width
                ws_py.column_dimensions[col_letter].hidden = col_dim.hidden
            # Copy row heights for rows we've written
            for row_num in range(1, src_last_row + 1):
                if row_num in src_cy_ws.row_dimensions:
                    src_rd = src_cy_ws.row_dimensions[row_num]
                    ws_py.row_dimensions[row_num].height = src_rd.height
                    ws_py.row_dimensions[row_num].hidden = src_rd.hidden

            log.append(f"✓ FA PY: copied source CY sheet into '{py_sn}' ({copied} cells)")

            # 1b) Fix CY opening-WDV formulas after PY restructure.
            #
            # The CY sheet's B column contains cross-sheet formulas like
            # ='Fixed Assets P. Yr.'!I9 that pull the opening WDV from the
            # original PY sheet. Those row numbers were hardcoded to the
            # OLD PY layout (e.g. Battery was at PY row 9). Now that we've
            # replaced the PY sheet with a copy of the CY sheet, the same
            # assets appear at the SAME row numbers as in CY (Battery is
            # now at PY row 10, matching CY row 10). The old formula
            # ='Fixed Assets P. Yr.'!I9 now picks up a section-header
            # (PLANT & MACHINERY, I=blank) instead of Battery's closing WDV.
            #
            # Fix: for each CY B-column cross-sheet formula referencing PY,
            # check whether the referenced PY row in the NEW PY sheet still
            # holds the correct asset name. If not, find the correct row in
            # the new PY (same row as the CY asset row) and update the
            # formula to reference that row instead.
            import re as _re_cyfix
            for r in range(1, ws_cy.max_row + 1):
                from openpyxl.cell import MergedCell as _MC5

                # B column: opening WDV formula e.g. ='Fixed Assets P. Yr.'!I9
                b_cell = ws_cy.cell(r, 2)
                if not isinstance(b_cell, _MC5):
                    bval = b_cell.value
                    if (isinstance(bval, str) and bval.startswith('=')
                            and py_sn.lower() in bval.lower()):
                        m = _re_cyfix.search(r'!I(\d+)', bval)
                        if m:
                            old_py_row = int(m.group(1))
                            new_py_row = r  # new PY = copy of CY, same row
                            if new_py_row != old_py_row:
                                b_cell.value = bval.replace(
                                    f'!I{old_py_row}', f'!I{new_py_row}')

                # A column: asset name formula e.g. ='Fixed Assets P. Yr.'!A9
                # FIX: remap A-col refs the same way as B-col so asset names
                # resolve correctly in the restructured PY sheet.
                a_cell = ws_cy.cell(r, 1)
                if not isinstance(a_cell, _MC5):
                    aval = a_cell.value
                    if (isinstance(aval, str) and aval.startswith('=')
                            and py_sn.lower() in aval.lower()):
                        m_a = _re_cyfix.search(r'!A(\d+)', aval)
                        if m_a:
                            old_a_row = int(m_a.group(1))
                            new_a_row = r  # new PY row = CY row
                            if new_a_row != old_a_row:
                                a_cell.value = aval.replace(
                                    f'!A{old_a_row}', f'!A{new_a_row}')

            # 1c) Fix bs sheet cross-references after PY restructure.
            #
            # The bs sheet contains formulas that reference specific row
            # numbers in the FA P.Yr sheet — e.g. ='Fixed Assets P. Yr.'!I38
            # which pointed to the TOTAL row in the ORIGINAL PY sheet (R38).
            # After our rollover, the new PY sheet is a copy of the CY sheet
            # where the Total row is at a DIFFERENT row (e.g. R42 for Chetan
            # Textiles). The old formula now references the wrong row (Property
            # data row = 0 instead of the Total = 183,827).
            #
            # Also: bs!F8 = '=capital!G11' (PY capital) and similar cross-
            # sheet references can be replaced by plain values by
            # processor.process — restore them from the source file.
            _bs_sn     = next((s for s in wb.sheetnames      if s.lower() == 'bs'), None)
            _bs_src_sn = next((s for s in src_wb.sheetnames  if s.lower() == 'bs'), None) if src_wb else None
            if _bs_sn and _bs_src_sn:
                ws_bs = wb[_bs_sn]
                ws_bs_src = src_wb[_bs_src_sn]

                # Find the new Total row in the new PY sheet.
                # Search by "total" label first; if not found (new PY is a copy
                # of CY whose total row label is the firm name, not "Total"),
                # fall back to finding the last row with a SUM formula in col I.
                new_py_total_row = None
                for _r in range(1, ws_py.max_row + 1):
                    _a = str(ws_py.cell(_r, 1).value or "").strip().lower()
                    if _a == "total":
                        new_py_total_row = _r
                        break
                if new_py_total_row is None:
                    from openpyxl.cell import MergedCell as _MCt
                    for _r in range(ws_py.max_row, 0, -1):
                        _i_cell = ws_py.cell(_r, 9)
                        if isinstance(_i_cell, _MCt):
                            continue
                        _iv = _i_cell.value
                        if isinstance(_iv, str) and _iv.startswith('=') and 'SUM' in _iv.upper():
                            new_py_total_row = _r
                            break
                        if isinstance(_iv, (int, float)) and _iv > 0:
                            new_py_total_row = _r
                            break

                import re as _re_bs
                for r in range(1, ws_bs.max_row + 1):
                    for c in range(1, ws_bs.max_column + 1):
                        src_val = ws_bs_src.cell(r, c).value
                        cur_val = ws_bs.cell(r, c).value
                        if not (isinstance(src_val, str) and src_val.startswith('=')):
                            continue
                        # If the source had a formula but the generated output
                        # has a plain number, restore the formula (fixes capital
                        # reference bs!F8='=capital!G11' being replaced by value)
                        if not (isinstance(cur_val, str) and cur_val.startswith('=')):
                            ws_bs.cell(r, c).value = src_val
                            cur_val = src_val
                        # Fix FA P.Yr row references in bs formulas
                        if py_sn and py_sn in cur_val and new_py_total_row:
                            # Find the old PY total row from the SOURCE bs formula
                            m = _re_bs.search(
                                r"'Fixed Assets P\. Yr\.'!I(\d+)",
                                cur_val
                            )
                            if m:
                                old_ref_row = int(m.group(1))
                                if old_ref_row != new_py_total_row:
                                    new_formula = cur_val.replace(
                                        f'!I{old_ref_row}',
                                        f'!I{new_py_total_row}'
                                    )
                                    ws_bs.cell(r, c).value = new_formula


        cy_data_rows = set()
        rate_values_found = sum(
            1 for r in range(data_start, min(ws_cy.max_row + 1, data_start + 40))
            if isinstance(ws_cy_do.cell(r, rt_col).value, (int, float))
            and ws_cy_do.cell(r, rt_col).value in (5, 10, 15, 20, 25, 30, 40, 60, 100)
        )
        if rate_values_found == 0:
            for try_col in range(6, 11):
                cnt = sum(
                    1 for r in range(data_start, min(ws_cy.max_row + 1, data_start + 40))
                    if isinstance(ws_cy_do.cell(r, try_col).value, (int, float))
                    and ws_cy_do.cell(r, try_col).value in (5, 10, 15, 20, 25, 30, 40, 60, 100)
                )
                if cnt >= 2:
                    rt_col = try_col
                    break
        for r in range(data_start, ws_cy.max_row + 1):
            if isinstance(ws_cy.cell(r, rt_col), _MC):
                continue
            rate_v = ws_cy_do.cell(r, rt_col).value
            if not isinstance(rate_v, (int, float)):
                continue
            nm = str(ws_cy.cell(r, 1).value or "").strip().lower()
            if nm not in ("total", "grand total"):
                cy_data_rows.add(r)

        header_skip = {"additions", "greater than", "less than", "sale", "180 days", "amount in rs.", "particulars", "w.d.v", "amount in rs", "180days"}
        cleared = 0
        for r in range(1, ws_cy.max_row + 1):
            is_data_row = r in cy_data_rows
            for col in (ag_col, al_col, sl_col):
                cell = ws_cy.cell(r, col)
                if isinstance(cell, _MC):
                    continue
                v = cell.value
                if v is None:
                    continue
                vs = str(v).strip().lower()
                if vs in header_skip:
                    continue
                if isinstance(v, str) and 'sum' in vs:
                    continue
                if is_data_row:
                    if isinstance(v, (int, float)):
                        cell.value = None
                        cleared += 1
                    elif isinstance(v, str) and v.startswith('='):
                        body = v[1:].strip()
                        import re as _re2
                        is_arith = _re2.sub(r'[\d\s\.\+\-\*\/\(\)]+', '', body) == ''
                        if is_arith:
                            cell.value = None
                            cleared += 1
                else:
                    if isinstance(v, (int, float)):
                        cell.value = None
                        cleared += 1
                    elif isinstance(v, str) and not v.startswith('='):
                        if _re.fullmatch(r'\d{1,2}[./]\d{1,2}[./]\d{2,4}', v.strip()):
                            cell.value = None
                            cleared += 1

        # Keep CY dates aligned to the new year; PY dates come from mirrored source CY
        try:
            new_oy = int(cy_year) - 1
            new_cy = int(cy_year)
            for r in range(1, max(date_row, data_start) + 2):
                for c in range(1, 12):
                    cell = ws_cy.cell(r, c)
                    if isinstance(cell, _MC):
                        continue
                    v = str(cell.value or "").strip()
                    if _re.fullmatch(r"\d{1,2}[./]04[./]\d{4}", v):
                        cell.value = f"01.04.{new_oy}"
                    elif _re.fullmatch(r"\d{1,2}[./]03[./]\d{4}", v):
                        cell.value = f"31.03.{new_cy}"
        except Exception:
            pass

        try:
            wb.calculation.fullCalcOnLoad = True
            wb.calculation.forceFullCalc = True
            wb.calculation.calcMode = 'auto'
        except Exception:
            pass

        wb.save(output_path)
        log.append(f"✓ FA CY: additions/sale inputs cleared ({cleared} cells)")
        log.append("✓ FA rollover complete")
    finally:
        wb.close()
        wb_do.close()
        if src_wb:
            src_wb.close()
        if src_wb_do:
            src_wb_do.close()


def _inject_cap_fa(output_path, cap_entries, fa_entries, log):
    """Inject user-entered Capital A/c and Fixed Assets values into the output BS."""
    from openpyxl import load_workbook
    from openpyxl.cell import MergedCell
    wb = load_workbook(output_path)

    def _is_formula(v):
        return isinstance(v, str) and v.startswith("=")

    def _safe_write(ws, row, col, value):
        """Write to cell only if it's not merged and not a formula."""
        try:
            cell = ws.cell(row, col)
            if isinstance(cell, MergedCell):
                return False
            if _is_formula(str(cell.value or "")):
                return False
            cell.value = round(float(value), 2)
            return True
        except Exception:
            return False

    # ── Capital Account injection ──────────────────────────────────────
    if cap_entries:
        cap_sheet = None
        for sn in wb.sheetnames:
            if "capital" in sn.lower():
                cap_sheet = sn
                break
        if cap_sheet:
            ws = wb[cap_sheet]
            for entry in cap_entries:
                row = entry.get("row")
                if not row:
                    continue
                # Write each field to its column using column index from entry
                fields = [
                    ("introduced", "Capital Introduced"),
                    ("interest_on_capital", "Interest on Capital"),
                    ("salary", "Salary"),
                    ("withdrawals", "Withdrawals"),
                ]
                for field_key, field_label in fields:
                    val = entry.get(field_key, 0)
                    col_idx = entry.get(f"{field_key}_col")
                    if val and col_idx:
                        if _safe_write(ws, row, col_idx, val):
                            log.append(f"✓ {cap_sheet}!{chr(64+col_idx)}{row} ({field_label}) = {float(val):,.2f}")

    # ── Fixed Assets injection ─────────────────────────────────────────
    if fa_entries:
        fa_sheet = None
        for sn in wb.sheetnames:
            sl = sn.lower()
            if "fixed asset" in sl or "fa " in sl or sl.startswith("fa") or "ppe" in sl:
                fa_sheet = sn
                break
        if fa_sheet:
            ws = wb[fa_sheet]

            # ── FIX Bug 1: Handle row=0 entries (new assets added by user) ──
            # When the user adds a completely new asset (e.g. Generator, Mobile)
            # via "Add Row", row=0 because it has no existing row in the template.
            # We INSERT a new row in the correct FA section (determined by rate:
            # 15%→Plant & Machinery, 40%→Computers, 10%→Furniture/Building, etc.).
            new_asset_entries = [e for e in fa_entries if not e.get('row')]
            existing_entries  = [e for e in fa_entries if e.get('row')]

            if new_asset_entries:
                # Rate → section keyword mapping (standard IT Act rates)
                RATE_TO_SECTION_KW = {
                    0:  ['land'],
                    5:  ['building'],
                    10: ['furniture', 'building'],
                    15: ['plant', 'machiner'],
                    20: ['vehicle'],
                    30: ['vehicle'],
                    40: ['computer'],
                }

                # Scan the sheet for section header rows (ALL-CAPS, no number in col B)
                section_info = []
                prev_header_row = None
                prev_header_name = None
                for r_idx in range(1, 60):
                    a_val = ws.cell(r_idx, 1).value
                    b_val = ws.cell(r_idx, 2).value
                    if a_val and isinstance(a_val, str):
                        nm = a_val.strip()
                        # Section header: ALL-CAPS, no numeric value in col B
                        if nm.isupper() and len(nm) > 3 and not isinstance(b_val, (int, float)):
                            if prev_header_name is not None:
                                section_info.append({
                                    'header_row': prev_header_row,
                                    'name': prev_header_name,
                                    'end_row': r_idx - 1,
                                })
                            prev_header_row = r_idx
                            prev_header_name = nm
                        # Total row marks end of all sections
                        elif nm.lower() in ('total', 'grand total') and prev_header_name:
                            section_info.append({
                                'header_row': prev_header_row,
                                'name': prev_header_name,
                                'end_row': r_idx - 1,
                            })
                            prev_header_name = None
                            break

                def _section_for_rate(rate, section_label=""):
                    """Find the FA sheet section that matches by label first, then by rate."""
                    rate_int = int(rate) if rate else 15
                    kws = RATE_TO_SECTION_KW.get(rate_int, ['plant', 'machiner'])
                    # If a section label was provided by the user (from the dropdown), try that first
                    if section_label:
                        sec_low = section_label.lower()
                        for sec in section_info:
                            if any(kw in sec['name'].lower() for kw in sec_low.split()):
                                return sec
                    # Fall back to rate-based matching
                    for sec in section_info:
                        sec_low = sec['name'].lower()
                        if any(kw in sec_low for kw in kws):
                            return sec
                    # Default: first Plant & Machinery section
                    for sec in section_info:
                        if 'plant' in sec['name'].lower() or 'machin' in sec['name'].lower():
                            return sec
                    return section_info[0] if section_info else None

                for entry in new_asset_entries:
                    name  = (entry.get('name') or '').strip()
                    rate  = float(entry.get('rate') or 15)
                    gt    = float(entry.get('additions_gt180') or 0)
                    lt    = float(entry.get('additions_lt180') or 0)
                    sale  = float(entry.get('sale') or 0)
                    if not name or (gt == 0 and lt == 0 and sale == 0):
                        continue

                    sec = _section_for_rate(rate, entry.get('section', ''))
                    if not sec:
                        log.append(f"⚠ {fa_sheet}: no section found for new asset '{name}' (rate {rate}%) — skipped")
                        continue

                    # Find the last data row in this section (last non-empty named asset row)
                    insert_at = sec['header_row'] + 1  # default: right after header
                    for scan_r in range(sec['header_row'] + 1, sec['end_row'] + 1):
                        a = ws.cell(scan_r, 1).value
                        if a and isinstance(a, str) and a.strip() and not a.strip().isupper():
                            insert_at = scan_r + 1  # insert after this row

                    # Insert a blank row, then fill it
                    ws.insert_rows(insert_at)

                    ws.cell(insert_at, 1).value = name
                    ws.cell(insert_at, 2).value = 0  # opening WDV (new asset)
                    if gt:
                        ws.cell(insert_at, 3).value = round(gt, 2)
                    if lt:
                        ws.cell(insert_at, 4).value = round(lt, 2)
                    if sale:
                        ws.cell(insert_at, 5).value = round(sale, 2)
                    total_cost = round(gt + lt - sale, 2)
                    # Use formulas (not hardcoded values) so Excel recalculates correctly
                    ws.cell(insert_at, 6).value = f"=B{insert_at}+C{insert_at}+D{insert_at}-E{insert_at}"
                    ws.cell(insert_at, 7).value = rate
                    ws.cell(insert_at, 8).value = (
                        f"=(B{insert_at}+C{insert_at}-E{insert_at})*G{insert_at}/100"
                        f"+(D{insert_at}*G{insert_at}/200)"
                    )
                    ws.cell(insert_at, 9).value = f"=F{insert_at}-H{insert_at}"

                    # FIX (2026-07-16 v2): After insert_rows openpyxl does NOT update
                    # formula text. We must expand SUM ranges and shift same-sheet refs.
                    #
                    # CRITICAL RULE: ONLY touch same-sheet formulas.
                    # Cross-sheet refs like ='Fixed Assets P. Yr.'!I35 point to the PY
                    # sheet's OWN fixed layout. Shifting them (I35→I36) is WRONG — the
                    # PY sheet was not modified by insert_rows on the CY sheet.
                    # Only bare same-sheet refs (=B9+C9, =F9-H9, =SUM(B8:B41)) need updating.
                    #
                    # Three formula types in the FA sheet, and what we do with each:
                    #
                    # Type 1 — =SUM(B8:B41)   → expand END by 1 if end >= insert_at
                    #           (total row: covers all assets; must include new row)
                    #           START is never moved (always row 8, before any insert)
                    #
                    # Type 2 — =B32+C32+D32-E32  (col F, same-row arithmetic)
                    #           =F32-H32            (col I)
                    #           These reference only the CURRENT row, which openpyxl
                    #           already shifts correctly when rows move. We leave them alone.
                    #           (Actually _repair_fa_formula handles these in Pass 2.)
                    #
                    # Type 3 — ='Fixed Assets P. Yr.'!I35  (col B cross-sheet)
                    #           NEVER touch — PY sheet layout is unchanged.
                    #
                    # Summary: only expand =SUM(...) end-of-range. Skip everything else.
                    import re as _fa_re
                    _sum_pat = _fa_re.compile(
                        r'=SUM\(([A-Z]+)(\d+):([A-Z]+)(\d+)\)', _fa_re.IGNORECASE
                    )
                    for _fr in range(1, 120):
                        for _fc in range(1, 15):
                            _fv = ws.cell(_fr, _fc).value
                            if not (isinstance(_fv, str) and _fv.startswith('=')):
                                continue
                            # Skip cross-sheet formulas completely — never shift them.
                            if '!' in _fv:
                                continue
                            _m = _sum_pat.match(_fv)
                            if not _m:
                                continue  # not a SUM — leave all other same-sheet formulas
                                          # to _repair_fa_formula (Pass 2) which handles
                                          # per-row arithmetic refs correctly
                            # Expand SUM range end if it reaches at or past insert_at.
                            # Start is left alone (always row 8 = before any insertion).
                            c1, r1, c2, r2 = (
                                _m.group(1), int(_m.group(2)),
                                _m.group(3), int(_m.group(4))
                            )
                            if r2 >= insert_at:
                                _new_fv = f'=SUM({c1}{r1}:{c2}{r2 + 1})'
                                ws.cell(_fr, _fc).value = _new_fv
                                log.append(
                                    f"✓ {fa_sheet}!{chr(64+_fc)}{_fr}: SUM expanded "
                                    f"{_fv} → {_new_fv} (new asset row at {insert_at})"
                                )

                    log.append(
                        f"✓ {fa_sheet}: inserted new asset '{name}' at row {insert_at} "
                        f"(section: {sec['name']}, rate: {rate}%) — "
                        f">180d={gt:,.2f}, <180d={lt:,.2f}"
                    )

            # ── Existing rows: write additions/sale ────────────────────────
            # FIX (FA Formula Shift Bug):
            # openpyxl reads shared formulas (Excel's 'si' attribute) and
            # stores them as expanded per-cell formulas.  But when a PREVIOUS
            # tb-process run wrote plain numeric values into F/H/I of a row
            # (e.g. Machine row 12: F12=5200000, H12=780000, I12=4420000),
            # those cells lost their formula text.  Because Excel stored the
            # NEXT row's formulas as shared-formula references to the base cell
            # (row 12), openpyxl now reads them as =B12+C12+D12-E12 instead of
            # the correct =B13+C13+D13-E13 — one row off for every row below.
            #
            # Fix strategy (two passes):
            #   Pass 1: For each entry row, ALWAYS re-write F, H, I with
            #           correct per-row formulas (even if they look like plain
            #           values — the plain value IS the corruption).
            #   Pass 2: After all entries are written, scan all FA data rows
            #           and repair any F/H/I formula that still references a
            #           row number other than its own (the shifted-formula
            #           symptom: row 13 having =B12+... instead of =B13+...).
            #
            # This is safe because:
            #   - The formulas are always =B{r}+C{r}+D{r}-E{r} etc. — we know
            #     the canonical form.
            #   - We only touch F, H, I — never B, C, D, E, G (user data cols).
            #   - If a cell already has the correct formula we leave it alone.

            def _fa_formula_for_row(r):
                """Return the canonical (F, H, I) formulas for FA row r."""
                f_col = f"=B{r}+C{r}+D{r}-E{r}"
                # Rate column is G (7); depreciation formula uses G{r}
                h_col = f"=(B{r}+C{r}-E{r})*G{r}/100+(D{r}*G{r}/200)"
                i_col = f"=F{r}-H{r}"
                return f_col, h_col, i_col

            def _repair_fa_formula(ws_fa, r):
                """
                Repair F, H, I for row r if they are:
                  (a) a plain numeric value (formula was previously over-written), OR
                  (b) a formula referencing a row number other than r (shared-formula shift).
                Returns True if a repair was made.
                """
                import re as _re
                repaired = False
                for col_idx, get_formula in (
                    (6,  lambda r: f"=B{r}+C{r}+D{r}-E{r}"),
                    (8,  lambda r: f"=(B{r}+C{r}-E{r})*G{r}/100+(D{r}*G{r}/200)"),
                    (9,  lambda r: f"=F{r}-H{r}"),
                ):
                    cell = ws_fa.cell(r, col_idx)
                    v = cell.value
                    correct = get_formula(r)
                    needs_repair = False
                    if v is None:
                        pass  # blank — leave it (Land has no H/I formula)
                    elif isinstance(v, (int, float)):
                        # Plain value where a formula should be → repair
                        needs_repair = True
                    elif isinstance(v, str) and v.startswith("="):
                        # Formula that references wrong row → repair
                        # Extract first row number referenced in the formula
                        nums = _re.findall(r'\d+', v)
                        if nums and int(nums[0]) != r:
                            needs_repair = True
                    if needs_repair:
                        cell.value = correct
                        repaired = True
                return repaired

            for entry in existing_entries:
                row = entry.get("row")
                if not row:
                    continue
                fields = [
                    ("additions_gt180", 3, "Addition >180d"),
                    ("additions_lt180", 4, "Addition <180d"),
                    ("sale", 5, "Sale"),
                ]
                wrote_any = False
                for field_key, default_col, label in fields:
                    val = entry.get(field_key, 0)
                    col_idx = entry.get(f"{field_key}_col", default_col)
                    if val:
                        if _safe_write(ws, row, col_idx, val):
                            log.append(f"✓ {fa_sheet}!{chr(64+col_idx)}{row} ({label}) = {float(val):,.2f}")
                            wrote_any = True

                # Pass 1: Always repair F/H/I for the row we just wrote into
                if wrote_any:
                    if _repair_fa_formula(ws, row):
                        log.append(f"✓ {fa_sheet} row {row}: repaired F/H/I formulas (shared-formula fix)")

            # Pass 2: Scan ALL data rows in the FA sheet and repair any
            # shifted shared-formula references — catches rows BELOW the
            # injection target that reference the wrong row number.
            # FIX: previously used a_s.isupper() to skip section headers, but
            # asset names like "E.P.B.X", "COMPUTER", "LAND" are also all-caps
            # and their isupper() returns True — causing them to be skipped.
            # Better heuristic: a SECTION HEADER row has no formula or numeric
            # value in col B (opening WDV), while an asset data row always has
            # either a number or a cross-sheet formula there.
            max_fa_row = 60
            for r_scan in range(8, max_fa_row + 1):
                a_val = ws.cell(r_scan, 1).value
                b_val = ws.cell(r_scan, 2).value
                # Skip completely blank rows
                if not a_val:
                    continue
                if not isinstance(a_val, str):
                    continue
                a_s = a_val.strip()
                if not a_s:
                    continue
                # Skip total/subtotal rows
                if a_s.lower() in ("total", "grand total"):
                    continue
                # FIX: distinguish section headers from asset rows using col B:
                # - Section header: B is None/empty and row has no F formula
                # - Asset row: B has a number, a formula, or 0
                b_is_empty = (b_val is None or str(b_val).strip() == "")
                f_val = ws.cell(r_scan, 6).value
                f_is_empty = (f_val is None)
                if b_is_empty and f_is_empty:
                    # This is a section header (PLANT & MACHINERY, VEHICLE etc.) — skip
                    continue
                if _repair_fa_formula(ws, r_scan):
                    log.append(f"✓ {fa_sheet} row {r_scan} ('{a_s}'): repaired shifted FA formulas")

    wb.save(output_path)
    wb.close()

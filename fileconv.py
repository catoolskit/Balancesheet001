# Split out of app.py on 03-Dec-2026. Code moved unchanged.
from datetime import datetime



# ══════════════════════════════════════════════════════════════════════════════
#  ROUTES — PROCESS & DOWNLOAD
# ══════════════════════════════════════════════════════════════════════════════

def _convert_xls_to_xlsx(xls_path, xlsx_path):
    """Convert legacy .xls to .xlsx using xlrd + openpyxl with formatting."""
    import xlrd
    from openpyxl import Workbook
    from openpyxl.styles import Font, Alignment, Border, Side, PatternFill
    from openpyxl.utils import get_column_letter

    wb_xls = xlrd.open_workbook(xls_path, formatting_info=True)
    wb_out = Workbook()
    wb_out.remove(wb_out.active)

    colour_map = wb_xls.colour_map
    def xlrd_color_to_hex(idx):
        if idx is None or idx < 8 or idx > 63: return None
        rgb = colour_map.get(idx)
        if rgb and rgb != (0, 0, 0): return f'{rgb[0]:02X}{rgb[1]:02X}{rgb[2]:02X}'
        return None

    border_styles = {0: None, 1: 'thin', 2: 'medium', 3: 'dashed',
                     4: 'dotted', 5: 'thick', 6: 'double', 7: 'hair'}

    for sheet_name in wb_xls.sheet_names():
        xls_ws = wb_xls.sheet_by_name(sheet_name)
        xlsx_ws = wb_out.create_sheet(title=sheet_name)

        for row_idx in range(xls_ws.nrows):
            for col_idx in range(xls_ws.ncols):
                ctype = xls_ws.cell_type(row_idx, col_idx)
                if ctype == xlrd.XL_CELL_EMPTY:
                    continue
                val = xls_ws.cell_value(row_idx, col_idx)
                cell = xlsx_ws.cell(row=row_idx + 1, column=col_idx + 1)

                if ctype == xlrd.XL_CELL_NUMBER and val == int(val):
                    val = int(val)
                if ctype == xlrd.XL_CELL_DATE:
                    try:
                        from datetime import datetime
                        dt = xlrd.xldate_as_tuple(val, wb_xls.datemode)
                        cell.value = datetime(*dt)
                    except:
                        cell.value = val
                else:
                    cell.value = val

                # Copy formatting
                try:
                    xf = wb_xls.xf_list[xls_ws.cell_xf_index(row_idx, col_idx)]
                    font_xls = wb_xls.font_list[xf.font_index]

                    cell.font = Font(
                        name=font_xls.name or 'Calibri',
                        size=font_xls.height / 20 if font_xls.height else 11,
                        bold=font_xls.bold, italic=font_xls.italic,
                        underline='single' if font_xls.underline_type else None,
                    )

                    ha = {0: None, 1: 'left', 2: 'center', 3: 'right',
                          5: 'justify'}.get(xf.alignment.hor_align)
                    va = {0: 'top', 1: 'center', 2: 'bottom'}.get(
                        xf.alignment.vert_align, 'bottom')
                    cell.alignment = Alignment(
                        horizontal=ha, vertical=va,
                        wrap_text=bool(xf.alignment.text_wrapped),
                        indent=xf.alignment.indent_level,
                    )

                    fmt_str = wb_xls.format_map.get(xf.format_key)
                    if fmt_str:
                        cell.number_format = fmt_str.format_str

                    def _side(style_idx):
                        s = border_styles.get(style_idx)
                        return Side(style=s) if s else Side()
                    brd = xf.border
                    cell.border = Border(
                        left=_side(brd.left_line_style),
                        right=_side(brd.right_line_style),
                        top=_side(brd.top_line_style),
                        bottom=_side(brd.bottom_line_style),
                    )

                    bg_idx = xf.background.pattern_colour_index
                    bg_hex = xlrd_color_to_hex(bg_idx)
                    if bg_hex and xf.background.fill_pattern:
                        cell.fill = PatternFill('solid', fgColor=bg_hex)
                except Exception:
                    pass

        # Merged cells (after data so we don't write to merged cells)
        for crange in xls_ws.merged_cells:
            r1, r2, c1, c2 = crange
            xlsx_ws.merge_cells(
                start_row=r1 + 1, start_column=c1 + 1,
                end_row=r2, end_column=c2)

        # Column widths
        for c, ci in xls_ws.colinfo_map.items():
            if ci.width:
                xlsx_ws.column_dimensions[get_column_letter(c + 1)].width = ci.width / 256

        # Row heights
        for r, rh in xls_ws.rowinfo_map.items():
            if rh.height:
                xlsx_ws.row_dimensions[r + 1].height = rh.height / 20

    wb_out.save(xlsx_path)

def _convert_xlsb_to_xlsx(xlsb_path: str, xlsx_path: str) -> None:
    """
    Convert a .xlsb (Excel Binary Workbook) to .xlsx using pyxlsb + openpyxl.

    pyxlsb reads the BIFF12 binary format reliably without requiring any
    external system tools (LibreOffice is not available on Render).

    What is preserved: all cell values (numbers, text, dates, booleans).
    What is NOT preserved: cell formatting, colors, borders, merged cells,
    print settings, formulas. For the year-shift tool this is acceptable
    because only cell values are shifted; formatting is irrelevant to the
    algorithm. The output .xlsx will have plain formatting.

    After conversion the year-shift runs on the clean .xlsx exactly like any
    natively-uploaded .xlsx file.

    REQUIRES: pyxlsb  (pip install pyxlsb)
    Add 'pyxlsb' to requirements.txt so Render installs it on deploy.
    """
    try:
        import pyxlsb
    except ImportError:
        raise ImportError(
            "pyxlsb is not installed. Add 'pyxlsb' to requirements.txt and redeploy. "
            "Run: pip install pyxlsb"
        )

    from openpyxl import Workbook
    from datetime import datetime

    # pyxlsb serial-date epoch: days since 1899-12-30
    _EPOCH = datetime(1899, 12, 30)

    # pyxlsb formula placeholder values — when pyxlsb cannot decode a
    # formula's cached result it returns the raw BIFF12 record type as a
    # hex string (e.g. '0x17' = BrtFmlaError, '0x7' = BrtFmlaNum).
    # These are formula artifacts from cross-sheet references, NOT real values.
    # Treat them as empty so they don't pollute the converted xlsx.
    _XLSB_FORMULA_ARTIFACTS = frozenset({"0x17", "0x7", "0x6", "0x9"})

    def _xlsb_val(cell_val):
        """Convert pyxlsb cell value to a Python type openpyxl can write."""
        if cell_val is None:
            return None
        if isinstance(cell_val, bool):
            return cell_val
        if isinstance(cell_val, (int, float)):
            # Dates in xlsb are stored as floats. We cannot reliably distinguish
            # date-formatted numbers without the style table (pyxlsb does not
            # expose it). Return as float — the year-shift only reads numeric
            # values and date strings, so this is safe.
            return cell_val
        if isinstance(cell_val, str):
            # Filter out pyxlsb BIFF12 formula-record-type artifacts
            if cell_val in _XLSB_FORMULA_ARTIFACTS:
                return None
            return cell_val
        # Fallback: coerce to string
        return str(cell_val)

    wb_out = Workbook()
    wb_out.remove(wb_out.active)  # remove default empty sheet

    with pyxlsb.open_workbook(xlsb_path) as wb_in:
        for sheet_name in wb_in.sheets:
            ws_out = wb_out.create_sheet(title=sheet_name)
            with wb_in.get_sheet(sheet_name) as ws_in:
                for row in ws_in.rows():
                    for cell in row:
                        val = _xlsb_val(cell.v)
                        if val is None:
                            continue
                        # pyxlsb cell.r and cell.c are 0-based
                        r = cell.r
                        c = cell.c
                        # Guard: pyxlsb occasionally returns r=-1 or c=-1
                        # for header/metadata rows — skip those.
                        if r < 0 or c < 0:
                            continue
                        ws_out.cell(row=r + 1, column=c + 1, value=val)

    wb_out.save(xlsx_path)

# Split out of app.py on 03-Dec-2026. Code moved unchanged.
from pages.common import BASE_CSS



# ══════════════════════════════════════════════════════════════════════════════
#  TDS CALCULATOR TEMPLATE
# ══════════════════════════════════════════════════════════════════════════════

TDS_CALC_T = r"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>TDS / TCS Calculator (IT Act 2025) – CA Toolkit</title>

<style>
""" + BASE_CSS + """
.nav-links{display:flex;gap:20px;list-style:none}
.nav-links a{text-decoration:none;color:var(--muted);font-size:13px;font-weight:500}
.nav-links a:hover{color:var(--brand)}
.hero{text-align:center;padding:32px 24px 16px;max-width:760px;margin:0 auto}
.hero-badge{display:inline-flex;align-items:center;gap:6px;background:#ECFDF5;color:#065F46;
            border:1px solid #A7F3D0;border-radius:99px;padding:5px 14px;font-size:12px;font-weight:600;margin-bottom:12px}
h1{font-size:clamp(20px,4vw,32px);font-weight:800;line-height:1.15;letter-spacing:-.5px;margin-bottom:8px}
h1 em{font-style:normal;color:var(--accent)}
.hero p{font-size:13px;color:var(--muted);line-height:1.7;max-width:520px;margin:0 auto}
.act-note{max-width:1100px;margin:0 auto;padding:0 24px 10px}
.act-box{background:#EFF6FF;border:1px solid #BFDBFE;border-radius:8px;padding:9px 14px;
         font-size:12px;color:#1e40af;display:flex;align-items:flex-start;gap:6px}
/* Toggle */
.toggle-wrap{max-width:1100px;margin:0 auto;padding:0 24px 16px;display:flex;gap:10px}
.toggle-btn{flex:1;padding:12px;border-radius:10px;border:2px solid var(--border);
            font-family:inherit;font-size:14px;font-weight:700;cursor:pointer;
            background:var(--white);color:var(--muted);transition:all .2s}
.toggle-btn.active{background:var(--brand);color:#fff;border-color:var(--brand)}
.toggle-btn:hover:not(.active){border-color:var(--brand);color:var(--brand)}
/* Layout */
.main{max-width:1100px;margin:0 auto;padding:0 24px 48px;
      display:grid;grid-template-columns:1.1fr 1fr;gap:20px;align-items:start}
@media(max-width:800px){.main{grid-template-columns:1fr}}
.card{background:var(--white);border-radius:var(--radius);border:1px solid var(--border);
      box-shadow:var(--shadow);overflow:hidden;margin-bottom:16px}
.card:last-child{margin-bottom:0}
.card-head{padding:14px 18px;border-bottom:1px solid var(--border);display:flex;align-items:center;gap:10px}
.card-head .icon{width:30px;height:30px;border-radius:8px;display:flex;align-items:center;justify-content:center;font-size:15px}
.card-head h2{font-size:14px;font-weight:700}
.card-head p{font-size:12px;color:var(--muted);margin-top:1px}
.card-body{padding:16px}
.field{margin-bottom:13px}
.row2{display:grid;grid-template-columns:1fr 1fr;gap:12px}
label{display:block;font-size:11px;font-weight:600;text-transform:uppercase;letter-spacing:.04em;color:var(--muted);margin-bottom:4px}
.hint{font-size:11px;color:var(--muted);margin-top:3px}
select,input[type=number],input[type=date]{width:100%;border:1.5px solid var(--border);border-radius:8px;
  padding:8px 11px;font-family:inherit;font-size:13px;color:var(--ink);background:var(--white);
  transition:border-color .2s;outline:none}
select:focus,input:focus{border-color:var(--brand)}
.btn{width:100%;background:var(--brand);color:#fff;border:none;border-radius:8px;
     padding:11px;font-family:inherit;font-size:14px;font-weight:700;cursor:pointer;transition:background .2s}
.btn:hover{background:var(--brand-d)}
/* Results */
.result-section{display:none;margin-top:14px}
.rboxes{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-bottom:12px}
.rbox{border-radius:10px;padding:14px 16px}
.rbox-main {background:#EFF6FF;border:1.5px solid #BFDBFE}
.rbox-int  {background:#FFFBEB;border:1.5px solid #FDE68A}
.rbox-total{background:#1D4ED8;border:1.5px solid #1D4ED8;grid-column:1/-1}
.rbox .val {font-size:22px;font-weight:800;margin-bottom:2px}
.rbox .lbl {font-size:10px;font-weight:700;text-transform:uppercase;letter-spacing:.06em;opacity:.75}
.rbox .sub {font-size:11px;margin-top:5px;opacity:.8}
.rbox-main  .val{color:#1D4ED8}.rbox-main  .lbl{color:#1D4ED8}
.rbox-int   .val{color:#92400E}.rbox-int   .lbl{color:#92400E}
.rbox-total .val{color:#fff;font-size:26px}
.rbox-total .lbl{color:rgba(255,255,255,.75)}
.rbox-total .sub{color:rgba(255,255,255,.8);font-size:12px}
.detail-table{width:100%;border-collapse:collapse;font-size:12px;margin-top:10px}
.detail-table td{padding:7px 2px;border-bottom:1px solid var(--border)}
.detail-table tr:last-child td{border:none;font-weight:700;font-size:13px}
.detail-table td:last-child{text-align:right;font-weight:600}
.ontime-box{background:#ECFDF5;border:1.5px solid #A7F3D0;border-radius:8px;
            padding:12px 14px;font-size:13px;color:#065F46;font-weight:600;margin-top:14px;text-align:center}
.note-box{background:#FFFBEB;border:1px solid #FDE68A;border-radius:8px;
          padding:10px 12px;font-size:11px;color:#92400E;margin-top:10px;line-height:1.6}
.info-box{background:#EFF6FF;border:1px solid #BFDBFE;border-radius:8px;
          padding:10px 12px;font-size:11px;color:#1e40af;margin-top:10px;line-height:1.6}
/* Rate tables */
.rate-table{width:100%;border-collapse:collapse;font-size:11px}
.rate-table th{text-align:left;font-size:10px;letter-spacing:.06em;text-transform:uppercase;
               color:var(--muted);border-bottom:1.5px solid var(--border);padding:5px 6px}
.rate-table td{padding:6px;border-bottom:1px solid var(--border);vertical-align:top;line-height:1.5}
.rate-table tr:last-child td{border:none}
.rate-table tr:hover td{background:#F9FAFB}
.code{background:#EFF6FF;color:var(--brand);font-size:10px;font-weight:700;
      padding:1px 5px;border-radius:4px;font-family:monospace;white-space:nowrap}
.tcs-code{background:#F5F3FF;color:#5B21B6;font-size:10px;font-weight:700;
          padding:1px 5px;border-radius:4px;font-family:monospace;white-space:nowrap}
footer{background:#0f1b2d;color:#9CA3AF;font-size:12px;padding:0}
.ft-main{display:grid;grid-template-columns:2fr 1fr 1.4fr;gap:40px;padding:40px 48px;max-width:1200px;margin:0 auto}
.ft-brand-name{color:#fff;font-size:18px;font-weight:800;margin-bottom:12px}
.ft-brand-desc{font-size:12.5px;line-height:1.75;color:#9CA3AF;max-width:340px;text-align:justify}
.ft-col-title{color:#fff;font-size:14px;font-weight:700;margin-bottom:14px}
.ft-links{list-style:none;padding:0;margin:0}
.ft-links li{margin-bottom:8px}
.ft-links a{color:#9CA3AF;text-decoration:none;font-size:13px;transition:color .2s}
.ft-links a:hover{color:#fff}
.ft-contact-name{color:#fff;font-weight:700;font-size:13px;margin-bottom:6px}
.ft-contact-addr{color:#9CA3AF;font-size:12px;line-height:1.7;margin-bottom:10px}
.ft-contact-line{color:#9CA3AF;font-size:12px;margin-bottom:4px}
.ft-socials{display:flex;gap:14px;margin-top:12px}
.ft-socials a{color:#9CA3AF;transition:color .2s}
.ft-socials a:hover{color:#fff}
.ft-socials svg{width:20px;height:20px;fill:currentColor}
.ft-bottom{background:#0a1422;border-top:1px solid #1e2d42;padding:12px 48px;display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px}
.ft-bottom-left{font-size:11px;color:#6B7280}
.ft-bottom-right{font-size:11px;color:#6B7280}
@media(max-width:768px){.ft-main{grid-template-columns:1fr;padding:28px 20px;gap:24px}.ft-bottom{padding:12px 20px;flex-direction:column;text-align:center}}
</style></head><body>

<nav>
  <a href="/" class="logo">CA<span class="logo-dot"></span><span>Toolkit</span></a>
  
  <div class="nav-right">
    {% if username %}<div class="nav-user"><span class="nav-avatar">{{ username[0].upper() }}</span><strong>{{ username }}</strong></div><div class="nav-sep"></div>{% if is_admin %}<a href="/admin" class="nav-btn ghost">⚙ Admin</a>{% endif %}{% endif %}
    <a href="/" class="nav-btn dash">⬅ Dashboard</a>
    {% if username %}<a href="/logout" class="nav-link">Sign out</a>{% else %}<a href="/login" class="nav-btn">Sign In →</a>{% endif %}
  </div>
</nav>

<section class="hero">
  <div class="hero-badge">🆓 Free · No Login Required</div>
  <h1>TDS / TCS Calculator — <em>IT Act 2025</em></h1>
  <p>Calculate TDS or TCS liability, late deposit interest and total payable amount as per new Section 393 / Section 394 of IT Act 2025.</p>
</section>

<div class="act-note">
  <div class="act-box">ℹ️ <span><strong>IT Act 2025 (w.e.f. 1 Apr 2026):</strong> TDS consolidated under Section 393 (non-salary) &amp; Section 392 (salary). TCS under Section 394. Numeric payment codes replace old section numbers in returns. Rates &amp; thresholds unchanged.</span></div>
</div>

<!-- TDS / TCS TOGGLE -->
<div class="toggle-wrap">
  <button class="toggle-btn active" id="btnTDS" onclick="switchMode('tds')">📑 TDS — Tax Deducted at Source</button>
  <button class="toggle-btn" id="btnTCS" onclick="switchMode('tcs')">🧾 TCS — Tax Collected at Source</button>
</div>

<div class="main">
  <!-- LEFT: INPUT -->
  <div>
    <div class="card">
      <div class="card-head">
        <div class="icon" style="background:#EFF6FF" id="formIcon">📑</div>
        <div>
          <h2 id="formTitle">TDS Calculator</h2>
          <p id="formSub">IT Act 2025 · Tax Year 2026-27</p>
        </div>
      </div>
      <div class="card-body">

        <div class="field">
          <label id="sectionLabel">Nature of Payment (TDS)</label>
          <select id="mainSection" onchange="updateHint()">
            <option value="">— Select Payment Type —</option>
          </select>
          <p class="hint" id="sectionHint">Select a payment type to see rate and threshold</p>
        </div>

        <div class="field">
          <label id="amtLabel">Payment Amount (₹)</label>
          <input type="number" id="paymentAmt" placeholder="e.g. 100000" min="0"/>
          <p class="hint" id="amtHint">Gross payment amount before TDS deduction</p>
        </div>

        <hr style="border:none;border-top:1.5px dashed var(--border);margin:14px 0"/>
        <p style="font-size:11px;font-weight:700;text-transform:uppercase;letter-spacing:.06em;color:var(--muted);margin-bottom:12px">Late Deposit Interest (Optional)</p>

        <div class="row2">
          <div class="field">
            <label id="d1label">Date of Deduction</label>
            <input type="date" id="deductionDate"/>
            <p class="hint" id="d1hint">When TDS was deducted</p>
          </div>
          <div class="field">
            <label>Date of Actual Deposit</label>
            <input type="date" id="depositDate"/>
            <p class="hint">When you paid the challan</p>
          </div>
        </div>

        <button class="btn" id="calcBtn" onclick="calculate()">Calculate TDS &amp; Interest →</button>

        <!-- RESULTS -->
        <div class="result-section" id="resultSection">
          <div class="ontime-box" id="ontimeBox" style="display:none"></div>
          <div id="lateBoxes" style="display:none">
            <div class="rboxes">
              <div class="rbox rbox-main">
                <div class="lbl" id="r-main-lbl">TDS Amount</div>
                <div class="val" id="r-main"></div>
                <div class="sub" id="r-main-sub"></div>
              </div>
              <div class="rbox rbox-int">
                <div class="lbl">Interest u/s 201(1A)</div>
                <div class="val" id="r-int"></div>
                <div class="sub" id="r-int-sub"></div>
              </div>
              <div class="rbox rbox-total">
                <div class="lbl">Total Amount Payable</div>
                <div class="val" id="r-total"></div>
                <div class="sub" id="r-total-sub"></div>
              </div>
            </div>
            <table class="detail-table">
              <tr><td id="d-amt-lbl">Payment Amount</td><td id="d-payment"></td></tr>
              <tr><td>New Section (IT Act 2025)</td><td id="d-newsec"></td></tr>
              <tr><td>Old Section (for reference)</td><td id="d-oldsec"></td></tr>
              <tr><td>Payment Code</td><td id="d-code"></td></tr>
              <tr><td id="d-rate-lbl">TDS Rate</td><td id="d-rate"></td></tr>
              <tr><td id="d-tax-lbl">TDS Amount</td><td id="d-tds"></td></tr>
              <tr><td id="d-date1-lbl">Date of Deduction</td><td id="d-ddate"></td></tr>
              <tr><td>Due Date for Deposit</td><td id="d-due"></td></tr>
              <tr><td>Actual Deposit Date</td><td id="d-adate"></td></tr>
              <tr><td>Delay (months)</td><td id="d-months"></td></tr>
              <tr><td>Interest Rate</td><td>1.5% per month</td></tr>
              <tr><td>Interest Amount</td><td id="d-intamt"></td></tr>
              <tr><td id="d-total-lbl" style="color:var(--brand)">Total Payable</td><td id="d-total" style="color:var(--brand)"></td></tr>
            </table>
            <div class="note-box">⚠ As per IT Act 2025, a fractional month is counted as a full month for interest calculation. Interest runs from date of deduction/collection to actual date of deposit.</div>
          </div>
          <div id="basicBox" style="display:none">
            <div class="rboxes">
              <div class="rbox rbox-main" style="grid-column:1/-1">
                <div class="lbl" id="b-main-lbl">TDS Amount</div>
                <div class="val" id="b-main"></div>
                <div class="sub" id="b-sub"></div>
              </div>
            </div>
            <table class="detail-table">
              <tr><td id="b-amt-lbl">Payment Amount</td><td id="b-payment"></td></tr>
              <tr><td>New Section (IT Act 2025)</td><td id="b-newsec"></td></tr>
              <tr><td>Old Section (for reference)</td><td id="b-oldsec"></td></tr>
              <tr><td>Payment Code</td><td id="b-code"></td></tr>
              <tr><td id="b-rate-lbl">TDS Rate</td><td id="b-rate"></td></tr>
              <tr><td id="b-tax-lbl">TDS Amount</td><td id="b-tds2"></td></tr>
              <tr><td id="b-net-lbl">Net Payment to Payee</td><td id="b-net"></td></tr>
            </table>
            <div class="info-box">ℹ Enter deduction and deposit dates above to also calculate late deposit interest.</div>
          </div>
        </div>

      </div>
    </div>
  </div>

  <!-- RIGHT: RATE CHARTS + DUE DATES -->
  <div>
    <!-- TDS rate chart -->
    <div id="tdsRateCard" class="card">
      <div class="card-head">
        <div class="icon" style="background:#FFFBEB">📋</div>
        <div><h2>TDS Quick Rate Chart</h2><p>Section 393 — IT Act 2025</p></div>
      </div>
      <div class="card-body" style="padding:0;overflow-x:auto">
        <table class="rate-table">
          <thead><tr><th>Code</th><th>Old Sec</th><th>Nature</th><th>Rate</th><th>Threshold</th></tr></thead>
          <tbody>
            <tr><td><span class="code">1001</span></td><td>192</td><td>Salary</td><td>Slab</td><td>Basic exemption</td></tr>
            <tr><td><span class="code">1021</span></td><td>194A</td><td>Interest (Bank/PO)</td><td>10%</td><td>₹50,000</td></tr>
            <tr><td><span class="code">1022</span></td><td>194A</td><td>Interest (Others)</td><td>10%</td><td>₹10,000</td></tr>
            <tr><td><span class="code">1023</span></td><td>194C</td><td>Contractor (Ind)</td><td>1%</td><td>₹30K/₹1L pa</td></tr>
            <tr><td><span class="code">1024</span></td><td>194C</td><td>Contractor (Others)</td><td>2%</td><td>₹30K/₹1L pa</td></tr>
            <tr><td><span class="code">1006</span></td><td>194H</td><td>Commission/Brokerage</td><td>2%</td><td>₹20,000</td></tr>
            <tr><td><span class="code">1008</span></td><td>194I(a)</td><td>Rent (P&amp;M)</td><td>2%</td><td>₹50K/mo</td></tr>
            <tr><td><span class="code">1009</span></td><td>194I(b)</td><td>Rent (Land/Bldg)</td><td>10%</td><td>₹50K/mo</td></tr>
            <tr><td><span class="code">1036</span></td><td>194IA</td><td>Immovable Property</td><td>1%</td><td>₹50L</td></tr>
            <tr><td><span class="code">1027</span></td><td>194J(b)</td><td>Professional Fees</td><td>10%</td><td>₹50,000</td></tr>
            <tr><td><span class="code">1026</span></td><td>194J(a)</td><td>Technical Services</td><td>2%</td><td>₹50,000</td></tr>
            <tr><td><span class="code">1031</span></td><td>194Q</td><td>Purchase of Goods</td><td>0.1%</td><td>₹50L pa</td></tr>
            <tr><td><span class="code">1039</span></td><td>194S</td><td>VDA/Crypto</td><td>1%</td><td>₹10,000</td></tr>
            <tr><td><span class="code">1041</span></td><td>194T</td><td>Partner Salary</td><td>10%</td><td>₹20,000</td></tr>
          </tbody>
        </table>
      </div>
    </div>

    <!-- TCS rate chart -->
    <div id="tcsRateCard" class="card" style="display:none">
      <div class="card-head">
        <div class="icon" style="background:#F5F3FF">🧾</div>
        <div><h2>TCS Quick Rate Chart</h2><p>Section 394 — IT Act 2025</p></div>
      </div>
      <div class="card-body" style="padding:0;overflow-x:auto">
        <table class="rate-table">
          <thead><tr><th>Code</th><th>Old Sec</th><th>Nature of Goods/Transaction</th><th>Rate</th><th>Threshold</th></tr></thead>
          <tbody>
            <tr><td><span class="tcs-code">2001</span></td><td>206C(1)</td><td>Alcoholic Liquor for Human Consumption</td><td>2%</td><td>Nil</td></tr>
            <tr><td><span class="tcs-code">2002</span></td><td>206C(1)</td><td>Tendu Leaves</td><td>2%</td><td>Nil</td></tr>
            <tr><td><span class="tcs-code">2003</span></td><td>206C(1)</td><td>Timber (forest lease)</td><td>2%</td><td>Nil</td></tr>
            <tr><td><span class="tcs-code">2004</span></td><td>206C(1)</td><td>Timber (other than forest lease)</td><td>2%</td><td>Nil</td></tr>
            <tr><td><span class="tcs-code">2005</span></td><td>206C(1)</td><td>Any other forest produce</td><td>2%</td><td>Nil</td></tr>
            <tr><td><span class="tcs-code">2006</span></td><td>206C(1)</td><td>Scrap</td><td>2%</td><td>Nil</td></tr>
            <tr><td><span class="tcs-code">2007</span></td><td>206C(1)</td><td>Minerals (coal/lignite/iron ore)</td><td>2%</td><td>Nil</td></tr>
            <tr><td><span class="tcs-code">2009</span></td><td>206C(1F)</td><td>Motor Vehicle &gt; ₹10L</td><td>1%</td><td>₹10L</td></tr>
            <tr><td><span class="tcs-code">2010</span></td><td>206C(1G)</td><td>Foreign Remittance (LRS) — Education/Medical</td><td>2%</td><td>₹10L</td></tr>
            <tr><td><span class="tcs-code">2011</span></td><td>206C(1G)</td><td>Foreign Remittance (LRS) — Other purposes</td><td>20%</td><td>₹10L</td></tr>
            <tr><td><span class="tcs-code">2012</span></td><td>206C(1G)</td><td>Overseas Tour Package</td><td>2%</td><td>Nil</td></tr>
            <tr><td><span class="tcs-code">2013</span></td><td>206C(1H)</td><td>Sale of Goods &gt; ₹50L</td><td>0.1%</td><td>₹50L pa</td></tr>
            <tr><td><span class="tcs-code">2014</span></td><td>206C(1)</td><td>Parking lot / Toll Plaza / Mining &amp; Quarrying</td><td>2%</td><td>Nil</td></tr>
          </tbody>
        </table>
      </div>
    </div>

    <!-- Due dates -->
    <div class="card">
      <div class="card-head">
        <div class="icon" style="background:#F0FDF4">📅</div>
        <div><h2 id="dueDateTitle">TDS Deposit Due Dates</h2><p>Rule 218 — IT Rules 2026</p></div>
      </div>
      <div class="card-body">
        <div id="tdsduedates" style="font-size:12px;line-height:2;color:var(--muted)">
          <p><strong style="color:var(--ink)">April – February:</strong> 7th of the following month</p>
          <p><strong style="color:var(--ink)">March deductions:</strong> 30th April</p>
          <p><strong style="color:var(--ink)">Sec 194IA/194IB/194M/194S:</strong> 30 days from end of deduction month</p>
          <p style="margin-top:8px;color:var(--red)"><strong>Late interest:</strong> 1.5% per month · Fractional month = full month</p>
        </div>
        <div id="tcsduedates" style="display:none;font-size:12px;line-height:1.9;color:var(--muted)">
          <div style="margin-bottom:10px;padding:8px 12px;background:#F0FDF4;border:1px solid #BBF7D0;border-radius:8px;font-size:11px;color:#065F46">
            <strong>IT Act 2025 Reference:</strong> Section 394 (TCS) · Rule 219 (IT Rules 2026) · Challan 281
          </div>
          <p><strong style="color:var(--ink)">📅 Deposit Due Date:</strong></p>
          <p>Collections <strong>April – February</strong> → <strong>7th of following month</strong></p>
          <p>Collections in <strong>March</strong> → <strong>7th April</strong> of next FY</p>
          <div style="margin:10px 0;border-top:1px solid var(--border)"></div>
          <p><strong style="color:var(--ink)">🗓️ Quarterly Return — Form 27EQ:</strong></p>
          <table style="width:100%;border-collapse:collapse;font-size:11px;margin:6px 0">
            <thead><tr style="background:#F9FAFB">
              <th style="padding:5px 8px;border:1px solid var(--border);text-align:left">Quarter</th>
              <th style="padding:5px 8px;border:1px solid var(--border);text-align:left">Period</th>
              <th style="padding:5px 8px;border:1px solid var(--border);text-align:left">Due Date</th>
            </tr></thead>
            <tbody>
              <tr><td style="padding:5px 8px;border:1px solid var(--border)">Q1</td><td style="padding:5px 8px;border:1px solid var(--border)">Apr – Jun</td><td style="padding:5px 8px;border:1px solid var(--border);font-weight:600;color:var(--ink)">15th July</td></tr>
              <tr><td style="padding:5px 8px;border:1px solid var(--border)">Q2</td><td style="padding:5px 8px;border:1px solid var(--border)">Jul – Sep</td><td style="padding:5px 8px;border:1px solid var(--border);font-weight:600;color:var(--ink)">15th October</td></tr>
              <tr><td style="padding:5px 8px;border:1px solid var(--border)">Q3</td><td style="padding:5px 8px;border:1px solid var(--border)">Oct – Dec</td><td style="padding:5px 8px;border:1px solid var(--border);font-weight:600;color:var(--ink)">15th January</td></tr>
              <tr><td style="padding:5px 8px;border:1px solid var(--border)">Q4</td><td style="padding:5px 8px;border:1px solid var(--border)">Jan – Mar</td><td style="padding:5px 8px;border:1px solid var(--border);font-weight:600;color:var(--ink)">15th May</td></tr>
            </tbody>
          </table>
          <div style="margin-top:10px;padding:8px 12px;background:#FEF2F2;border:1px solid #FECACA;border-radius:8px;font-size:11px">
            <strong style="color:#991B1B">⚠ Default Consequences:</strong><br>
            <span style="color:#991B1B">Non-collection/deposit: Interest <strong>1%/month</strong> u/s 394(6) · Fractional month = full month<br>
            Late 27EQ filing: <strong>₹200/day</strong> u/s 267 (max = TCS amount)</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</div>

<footer>
  <div class="ft-main">
    <div>
      <div class="ft-brand-name">CA<span>Toolkit</span></div>
      <p class="ft-brand-desc">CA Toolkit is a comprehensive utility platform built by a CA Article from Ludhiana, Punjab, providing automation tools for Indian Chartered Accountants. The platform saves hours of manual work every year — from Balance Sheet year-shift to GST reconciliation, tax calculations, and more.</p>
    </div>
    <div>
      <div class="ft-col-title">Know More</div>
      <ul class="ft-links">
        <li><a href="/">Home</a></li>
        <li><a href="/">BS Year Shift</a></li>
        <li><a href="/tool/tb-to-bs">TB → Balance Sheet</a></li>
        <li><a href="/tool/tax-calculator">Tax Calculator</a></li>
        <li><a href="/privacy">Privacy Policy</a></li>
      </ul>
    </div>
    <div>
      <div class="ft-col-title">Contact Us</div>
      <div class="ft-contact-name">CA Toolkit</div>
      <div class="ft-contact-addr">Built for Indian Chartered Accountants<br/>Created by CA Article · Ludhiana, Punjab</div>
    </div>
  </div>
  <div class="ft-bottom">
    <span class="ft-bottom-left">©2026 CA Toolkit · All Rights Reserved</span>
    <span class="ft-bottom-right">Built for Indian CAs · Ludhiana, Punjab</span>
  </div>
</footer>

<script>
// ── DATA ─────────────────────────────────────────────────────────────────────

const TDS_DATA = {
  "1001":{rate:0,    thresh:0,       label:"Salary",                       newSec:"Sec 392",                    oldSec:"Sec 192",     note:"Slab rate"},
  "1004":{rate:10,   thresh:50000,   label:"PF Accumulated Balance",        newSec:"Sec 392(7)",                 oldSec:"Sec 192A",    note:"No PAN: 20%"},
  "1005":{rate:2,    thresh:20000,   label:"Insurance Commission",          newSec:"Sec 393(1) Sl.1(i)",         oldSec:"Sec 194D",    note:"Ind: 2%, Others: 10%"},
  "1006":{rate:2,    thresh:20000,   label:"Commission/Brokerage",          newSec:"Sec 393(1) Sl.1(ii)",        oldSec:"Sec 194H",    note:""},
  "1008":{rate:2,    thresh:50000,   label:"Rent – Machinery/Plant",        newSec:"Sec 393(1) Sl.2(ii).D(a)",  oldSec:"Sec 194I(a)", note:"Monthly threshold"},
  "1009":{rate:10,   thresh:50000,   label:"Rent – Land/Building",          newSec:"Sec 393(1) Sl.2(ii).D(b)",  oldSec:"Sec 194I(b)", note:"Monthly threshold"},
  "1010":{rate:2,    thresh:50000,   label:"Rent by Ind/HUF",               newSec:"Sec 393(1) Sl.2(i)",         oldSec:"Sec 194IB",   note:"Per month. Reduced from 5% to 2%"},
  "1011":{rate:10,   thresh:0,       label:"JDA Consideration",             newSec:"Sec 393(1) Sl.3(ii)",        oldSec:"Sec 194IC",   note:""},
  "1012":{rate:10,   thresh:500000,  label:"Land Acquisition Comp.",        newSec:"Sec 393(1) Sl.3(iii)",       oldSec:"Sec 194LA",   note:"Threshold ₹5L"},
  "1013":{rate:10,   thresh:10000,   label:"Mutual Fund Units",             newSec:"Sec 393(1) Sl.4(i)",         oldSec:"Sec 194K",    note:""},
  "1014":{rate:10,   thresh:0,       label:"Business Trust – Interest",     newSec:"Sec 393(1) Sl.4(ii)",        oldSec:"Sec 194LBA",  note:""},
  "1017":{rate:10,   thresh:0,       label:"Investment Fund Income",        newSec:"Sec 393(1) Sl.4(iii)",       oldSec:"Sec 194LBB",  note:""},
  "1018":{rate:10,   thresh:0,       label:"Securitisation Trust",          newSec:"Sec 393(1) Sl.4(iv)",        oldSec:"Sec 194LBC",  note:""},
  "1019":{rate:10,   thresh:10000,   label:"Interest on Securities",        newSec:"Sec 393(1) Sl.5(i)",         oldSec:"Sec 193",     note:""},
  "1020":{rate:10,   thresh:100000,  label:"Interest – Senior Citizen",     newSec:"Sec 393(1) Sl.5(ii).D(a)",  oldSec:"Sec 194A",    note:"Threshold ₹1L"},
  "1021":{rate:10,   thresh:50000,   label:"Interest – Bank/Post Office",   newSec:"Sec 393(1) Sl.5(ii).D(b)",  oldSec:"Sec 194A",    note:"Threshold ₹50K"},
  "1022":{rate:10,   thresh:10000,   label:"Interest – Others",             newSec:"Sec 393(1) Sl.5(iii)",       oldSec:"Sec 194A",    note:"Threshold ₹10K"},
  "1023":{rate:1,    thresh:30000,   label:"Contractor – Ind/HUF",          newSec:"Sec 393(1) Sl.6(i).D(a)",   oldSec:"Sec 194C",    note:"Single ₹30K / Annual ₹1L"},
  "1024":{rate:2,    thresh:30000,   label:"Contractor – Others",           newSec:"Sec 393(1) Sl.6(i).D(b)",   oldSec:"Sec 194C",    note:"Single ₹30K / Annual ₹1L"},
  "1026":{rate:2,    thresh:50000,   label:"Technical Services/Royalty",    newSec:"Sec 393(1) Sl.6(iii).D(a)", oldSec:"Sec 194J(a)", note:""},
  "1027":{rate:10,   thresh:50000,   label:"Professional Fees",             newSec:"Sec 393(1) Sl.6(iii).D(b)", oldSec:"Sec 194J(b)", note:""},
  "1028":{rate:10,   thresh:0,       label:"Director Remuneration",         newSec:"Sec 393(1) Sl.6(iii).D(b)", oldSec:"Sec 194J(b)", note:"No threshold"},
  "1029":{rate:10,   thresh:10000,   label:"Dividends",                     newSec:"Sec 393(1) Sl.7",            oldSec:"Sec 194",     note:""},
  "1030":{rate:2,    thresh:100000,  label:"Life Insurance Proceeds",       newSec:"Sec 393(1) Sl.8(i)",         oldSec:"Sec 194DA",   note:"On taxable portion"},
  "1031":{rate:0.1,  thresh:5000000, label:"Purchase of Goods",             newSec:"Sec 393(1) Sl.8(ii)",        oldSec:"Sec 194Q",    note:"Annual > ₹50L"},
  "1033":{rate:10,   thresh:20000,   label:"Benefit/Perquisite",            newSec:"Sec 393(1) Sl.8(iv)",        oldSec:"Sec 194R",    note:""},
  "1035":{rate:0.1,  thresh:500000,  label:"E-Commerce Operator",           newSec:"Sec 393(1) Sl.8(vi)",        oldSec:"Sec 194O",    note:"Annual > ₹5L"},
  "1036":{rate:1,    thresh:5000000, label:"Purchase of Immovable Property",newSec:"Sec 393(1) Sl.3(i)",         oldSec:"Sec 194IA",   note:"Threshold ₹50L"},
  "1037":{rate:5,    thresh:5000000, label:"Contractor/Prof by Ind/HUF",    newSec:"Sec 393(1) Sl.6(iv)",        oldSec:"Sec 194M",    note:"Annual > ₹50L"},
  "1038":{rate:2,    thresh:2000000, label:"Cash Withdrawal",               newSec:"Sec 393(1) Sl.8(vii)",       oldSec:"Sec 194N",    note:"3% if no ITR filed"},
  "1039":{rate:1,    thresh:10000,   label:"VDA/Crypto",                    newSec:"Sec 393(1) Sl.8(viii)",      oldSec:"Sec 194S",    note:"₹50K for specified persons"},
  "1040":{rate:30,   thresh:10000,   label:"Lottery/Puzzle Winnings",       newSec:"Sec 393(1) Sl.8(ix)",        oldSec:"Sec 194B",    note:""},
  "1041":{rate:10,   thresh:20000,   label:"Partner Salary/Remuneration",   newSec:"Sec 393(1) Sl.6(v)",         oldSec:"Sec 194T",    note:"Threshold ₹20K pa"},
};

const TCS_DATA = {
  "2001":{rate:2,    thresh:0,        label:"Alcoholic Liquor for Human Consumption", newSec:"Sec 394(1)(i)",   oldSec:"Sec 206C(1)(a)",  note:"Increased from 1% to 2% w.e.f. 01.04.2026"},
  "2002":{rate:2,    thresh:0,        label:"Tendu Leaves",                           newSec:"Sec 394(1)(ii)",  oldSec:"Sec 206C(1)(b)",  note:"Reduced from 5% to 2% w.e.f. 01.04.2026"},
  "2003":{rate:2,    thresh:0,        label:"Timber – Forest Lease",                  newSec:"Sec 394(1)(iii)", oldSec:"Sec 206C(1)(c)",  note:"Reduced from 2.5% to 2% w.e.f. 01.04.2026"},
  "2004":{rate:2,    thresh:0,        label:"Timber – Other than Forest Lease",       newSec:"Sec 394(1)(iv)",  oldSec:"Sec 206C(1)(d)",  note:"Reduced from 2.5% to 2% w.e.f. 01.04.2026"},
  "2005":{rate:2,    thresh:0,        label:"Any Other Forest Produce",               newSec:"Sec 394(1)(v)",   oldSec:"Sec 206C(1)(e)",  note:"Reduced from 2.5% to 2% w.e.f. 01.04.2026"},
  "2006":{rate:2,    thresh:0,        label:"Scrap",                                  newSec:"Sec 394(1)(vi)",  oldSec:"Sec 206C(1)(f)",  note:"Increased from 1% to 2% w.e.f. 01.04.2026"},
  "2007":{rate:2,    thresh:0,        label:"Minerals (Coal/Lignite/Iron Ore)",       newSec:"Sec 394(1)(vii)", oldSec:"Sec 206C(1)(g)",  note:"Increased from 1% to 2% w.e.f. 01.04.2026"},
  "2009":{rate:1,    thresh:1000000,  label:"Motor Vehicle > ₹10L",                   newSec:"Sec 394(1F)",     oldSec:"Sec 206C(1F)",    note:"On sale consideration"},
  "2010":{rate:2,    thresh:1000000,  label:"Foreign Remittance (LRS) – Education/Medical > ₹10L",newSec:"Sec 394(1G)(i)",oldSec:"Sec 206C(1G)",   note:"Reduced from 5% to 2%. Nil if loan from bank. Threshold now ₹10L"},
  "2011":{rate:20,   thresh:1000000,  label:"Foreign Remittance (LRS) – Other > ₹10L",newSec:"Sec 394(1G)(ii)", oldSec:"Sec 206C(1G)",    note:"20% above ₹10L. Threshold changed from ₹7L to ₹10L"},
  "2012":{rate:2,    thresh:0,        label:"Overseas Tour Package",                  newSec:"Sec 394(1G)(iii)",oldSec:"Sec 206C(1G)",    note:"Flat 2% (was 5%/20%). Threshold removed w.e.f. 01.04.2026"},
  "2013":{rate:0.1,  thresh:5000000,  label:"Sale of Goods > ₹50L",                   newSec:"Sec 394(1H)",     oldSec:"Sec 206C(1H)",    note:"Annual turnover > ₹10Cr"},
  "2014":{rate:2,    thresh:0,        label:"Parking Lot / Toll Plaza / Mining",       newSec:"Sec 394(1)(viii)",oldSec:"Sec 206C(1)(h)",  note:""},
};

const TDS_SPECIAL_30 = ["1036","1010","1037","1039"];

let currentMode = "tds";

// ── Build dropdowns ───────────────────────────────────────────────────────────

function buildTDSOptions(){
  return `<option value="">— Select Payment Type —</option>
    <optgroup label="── Salary ──">
      <option value="1001">Salary (Sec 392) — Slab rate</option>
      <option value="1004">PF Accumulated Balance — 10%</option>
    </optgroup>
    <optgroup label="── Commission &amp; Brokerage ──">
      <option value="1005">Insurance Commission (Old: 194D) — 2%</option>
      <option value="1006">Commission / Brokerage (Old: 194H) — 2%</option>
    </optgroup>
    <optgroup label="── Rent ──">
      <option value="1008">Rent – Machinery/Plant (Old: 194I(a)) — 2%</option>
      <option value="1009">Rent – Land/Building (Old: 194I(b)) — 10%</option>
      <option value="1010">Rent by Individual/HUF (Old: 194IB) — 2%</option>
    </optgroup>
    <optgroup label="── Property ──">
      <option value="1011">JDA Consideration (Old: 194IC) — 10%</option>
      <option value="1012">Compensation – Land Acquisition (Old: 194LA) — 10%</option>
      <option value="1036">Purchase of Immovable Property (Old: 194IA) — 1%</option>
    </optgroup>
    <optgroup label="── Interest ──">
      <option value="1019">Interest on Securities (Old: 193) — 10%</option>
      <option value="1020">Interest – Senior Citizen (Old: 194A) — 10%</option>
      <option value="1021">Interest – Bank/Post Office (Old: 194A) — 10%</option>
      <option value="1022">Interest – Others (Old: 194A) — 10%</option>
    </optgroup>
    <optgroup label="── Investment Income ──">
      <option value="1013">Mutual Fund Units (Old: 194K) — 10%</option>
      <option value="1029">Dividends (Old: 194) — 10%</option>
      <option value="1014">Business Trust – Interest (Old: 194LBA) — 10%</option>
    </optgroup>
    <optgroup label="── Contractor &amp; Professional ──">
      <option value="1023">Contractor – Individual/HUF (Old: 194C) — 1%</option>
      <option value="1024">Contractor – Others/Company (Old: 194C) — 2%</option>
      <option value="1026">Technical Services/Royalty (Old: 194J(a)) — 2%</option>
      <option value="1027">Professional Fees (Old: 194J(b)) — 10%</option>
      <option value="1028">Director Remuneration (Old: 194J(b)) — 10%</option>
      <option value="1037">Contractor/Prof by Ind/HUF (Old: 194M) — 5%</option>
      <option value="1041">Partner Salary/Remuneration (Old: 194T) — 10%</option>
    </optgroup>
    <optgroup label="── Other Payments ──">
      <option value="1030">Life Insurance Proceeds (Old: 194DA) — 2%</option>
      <option value="1031">Purchase of Goods (Old: 194Q) — 0.1%</option>
      <option value="1033">Benefit/Perquisite (Old: 194R) — 10%</option>
      <option value="1035">E-Commerce Operator (Old: 194O) — 0.1%</option>
      <option value="1038">Cash Withdrawal (Old: 194N) — 2%</option>
      <option value="1039">VDA / Crypto (Old: 194S) — 1%</option>
      <option value="1040">Lottery/Puzzle Winnings (Old: 194B) — 30%</option>
    </optgroup>`;
}

function buildTCSOptions(){
  return `<option value="">— Select Nature of Goods/Transaction —</option>
    <optgroup label="── Goods (All rationalised to 2%) ──">
      <option value="2001">Alcoholic Liquor for Human Consumption — 2%</option>
      <option value="2002">Tendu Leaves — 2%</option>
      <option value="2003">Timber – Forest Lease — 2%</option>
      <option value="2004">Timber – Other than Forest Lease — 2%</option>
      <option value="2005">Any Other Forest Produce — 2%</option>
      <option value="2006">Scrap — 2%</option>
      <option value="2007">Minerals (Coal/Lignite/Iron Ore) — 2%</option>
      <option value="2014">Parking Lot / Toll Plaza / Mining &amp; Quarrying — 2%</option>
    </optgroup>
    <optgroup label="── High Value Transactions ──">
      <option value="2009">Motor Vehicle Sale &gt; ₹10 Lakh — 1%</option>
      <option value="2013">Sale of Goods &gt; ₹50L (Annual) — 0.1%</option>
    </optgroup>
    <optgroup label="── Foreign Remittance (LRS) ──">
      <option value="2010">Foreign Remittance – Education/Medical &gt; ₹10L — 2%</option>
      <option value="2011">Foreign Remittance – Other Purposes &gt; ₹10L — 20%</option>
      <option value="2012">Overseas Tour Package — 2% (flat)</option>
    </optgroup>`;
}

// ── Toggle mode ───────────────────────────────────────────────────────────────

function switchMode(mode){
  currentMode = mode;
  const sel = document.getElementById("mainSection");
  sel.innerHTML = mode==="tds" ? buildTDSOptions() : buildTCSOptions();
  document.getElementById("sectionHint").textContent = "Select a payment type to see rate and threshold";

  const isTDS = mode==="tds";
  document.getElementById("btnTDS").className = "toggle-btn"+(isTDS?" active":"");
  document.getElementById("btnTCS").className = "toggle-btn"+(!isTDS?" active":"");
  document.getElementById("formIcon").textContent     = isTDS?"📑":"🧾";
  document.getElementById("formTitle").textContent    = isTDS?"TDS Calculator":"TCS Calculator";
  document.getElementById("formSub").textContent      = isTDS?"IT Act 2025 · Tax Year 2026-27":"IT Act 2025 · Tax Year 2026-27";
  document.getElementById("sectionLabel").textContent = isTDS?"Nature of Payment (TDS)":"Nature of Goods / Transaction (TCS)";
  document.getElementById("amtLabel").textContent     = isTDS?"Payment Amount (₹)":"Sale / Collection Amount (₹)";
  document.getElementById("amtHint").textContent      = isTDS?"Gross payment amount before TDS deduction":"Gross sale/receipt amount before TCS collection";
  document.getElementById("d1label").textContent      = isTDS?"Date of Deduction":"Date of Collection";
  document.getElementById("d1hint").textContent       = isTDS?"When TDS was deducted":"When TCS was collected";
  document.getElementById("calcBtn").textContent      = isTDS?"Calculate TDS & Interest →":"Calculate TCS & Interest →";
  document.getElementById("r-main-lbl").textContent   = isTDS?"TDS Amount":"TCS Amount";
  document.getElementById("b-main-lbl").textContent   = isTDS?"TDS Amount":"TCS Amount";
  document.getElementById("d-rate-lbl").textContent   = isTDS?"TDS Rate":"TCS Rate";
  document.getElementById("d-tax-lbl").textContent    = isTDS?"TDS Amount":"TCS Amount";
  document.getElementById("d-date1-lbl").textContent  = isTDS?"Date of Deduction":"Date of Collection";
  document.getElementById("d-amt-lbl").textContent    = isTDS?"Payment Amount":"Sale Amount";
  document.getElementById("b-amt-lbl").textContent    = isTDS?"Payment Amount":"Sale Amount";
  document.getElementById("b-rate-lbl").textContent   = isTDS?"TDS Rate":"TCS Rate";
  document.getElementById("b-tax-lbl").textContent    = isTDS?"TDS Amount":"TCS Amount";
  document.getElementById("b-net-lbl").textContent    = isTDS?"Net Payment to Payee":"Amount Receivable from Buyer";
  document.getElementById("d-total-lbl").textContent  = isTDS?"Total Payable (TDS + Interest)":"Total Payable (TCS + Interest)";
  document.getElementById("tdsRateCard").style.display = isTDS?"block":"none";
  document.getElementById("tcsRateCard").style.display = !isTDS?"block":"none";
  document.getElementById("tdsduedates").style.display = isTDS?"block":"none";
  document.getElementById("tcsduedates").style.display = !isTDS?"block":"none";
  document.getElementById("dueDateTitle").textContent = isTDS?"TDS Deposit Due Dates":"TCS Deposit Due Dates";

  // Update interest section label for TCS
  const intLbl = document.getElementById("r-int");
  if(intLbl){
    const lbl = intLbl.closest(".rbox")?.querySelector(".lbl");
    if(lbl) lbl.textContent = isTDS?"Interest u/s 201(1A)":"Interest u/s 206C(7)";
  }

  document.getElementById("resultSection").style.display = "none";
}

// ── Hint update ───────────────────────────────────────────────────────────────

function updateHint(){
  const code = document.getElementById("mainSection").value;
  const el   = document.getElementById("sectionHint");
  if(!code){ el.textContent="Select a payment type to see rate and threshold"; return; }
  const data = currentMode==="tds" ? TDS_DATA : TCS_DATA;
  const d    = data[code];
  if(!d) return;
  el.textContent = (d.rate===0?"Rate: Slab rate":"Rate: "+d.rate+"%")
    + (d.thresh?" · Threshold: ₹"+Math.round(d.thresh).toLocaleString("en-IN"):" · No threshold")
    + (d.note?" · "+d.note:"");
}

// ── Due date calc ─────────────────────────────────────────────────────────────

function getDueDate(deductDate, code, mode){
  const d     = new Date(deductDate);
  const month = d.getMonth();
  const year  = d.getFullYear();
  if(mode==="tds" && TDS_SPECIAL_30.includes(code)){
    const endOfMonth = new Date(year, month+1, 0);
    return new Date(endOfMonth.getTime() + 30*24*60*60*1000);
  }
  if(month===2) return new Date(year, 3, 30); // March → 30 April
  return new Date(year, month+1, 7);          // Others → 7th next month
}

function calcMonthsLate(dueDate, depositDate){
  if(new Date(depositDate) <= new Date(dueDate)) return 0;
  let months=0, cur=new Date(dueDate);
  while(cur < new Date(depositDate)){ cur.setMonth(cur.getMonth()+1); months++; }
  return months;
}

// ── Main calculate ─────────────────────────────────────────────────────────────

function calculate(){
  const code   = document.getElementById("mainSection").value;
  const amt    = parseFloat(document.getElementById("paymentAmt").value);
  const dDate  = document.getElementById("deductionDate").value;
  const aDate  = document.getElementById("depositDate").value;

  if(!code){ alert("Please select a payment type."); return; }
  if(!amt||amt<=0){ alert("Please enter a valid amount."); return; }

  const data = currentMode==="tds" ? TDS_DATA : TCS_DATA;
  const d    = data[code];
  if(!d){ alert("Data not found."); return; }

  const isTCS      = currentMode==="tcs";
  const intRate    = isTCS ? 0.01 : 0.015; // TCS: 1%/mo, TDS: 1.5%/mo
  const intSecLbl  = isTCS ? "u/s 206C(7)" : "u/s 201(1A)";

  const belowThresh = d.thresh && amt < d.thresh;
  const tax         = belowThresh ? 0 : (d.rate===0 ? 0 : Math.round(amt * d.rate / 100));
  const net         = isTCS ? amt + tax : amt - tax;

  const fmt = n => "₹"+Math.round(n).toLocaleString("en-IN");
  const fmtDate = dt => new Date(dt).toLocaleDateString("en-IN",{day:"2-digit",month:"short",year:"numeric"});

  document.getElementById("resultSection").style.display = "block";

  if(!dDate||!aDate){
    // Basic result only
    document.getElementById("ontimeBox").style.display = "none";
    document.getElementById("lateBoxes").style.display = "none";
    document.getElementById("basicBox").style.display  = "block";
    document.getElementById("b-main").textContent = belowThresh?"No "+(isTCS?"TCS":"TDS"):d.rate===0?"Slab Rate":fmt(tax);
    document.getElementById("b-sub").textContent  = belowThresh?"Below threshold of "+fmt(d.thresh):d.rate===0?"Compute at slab rate":d.rate+"% on "+fmt(amt);
    document.getElementById("b-payment").textContent = fmt(amt);
    document.getElementById("b-newsec").textContent  = d.newSec;
    document.getElementById("b-oldsec").textContent  = d.oldSec+" (ref only)";
    document.getElementById("b-code").textContent    = code;
    document.getElementById("b-rate").textContent    = d.rate===0?"Slab rate":d.rate+"%";
    document.getElementById("b-tds2").textContent    = belowThresh?"Nil (below threshold)":d.rate===0?"As per slab":fmt(tax);
    document.getElementById("b-net").textContent     = isTCS?fmt(net)+" (incl. TCS)":fmt(net);
    return;
  }

  const dueDate    = getDueDate(dDate, code, currentMode);
  const monthsLate = calcMonthsLate(dueDate, aDate);
  const interest   = Math.round(tax * intRate * monthsLate);
  const total      = tax + interest;
  const isOnTime   = monthsLate===0;

  document.getElementById("basicBox").style.display = "none";

  if(isOnTime||belowThresh||d.rate===0){
    document.getElementById("ontimeBox").style.display = "block";
    document.getElementById("lateBoxes").style.display = "none";
    if(belowThresh) document.getElementById("ontimeBox").textContent = "No "+(isTCS?"TCS":"TDS")+" — Below threshold of "+fmt(d.thresh);
    else if(d.rate===0) document.getElementById("ontimeBox").textContent = "Salary TDS — compute at applicable slab rate";
    else document.getElementById("ontimeBox").textContent = "✓ Deposit is on time — No interest. "+(isTCS?"TCS":"TDS")+": "+fmt(tax);
    return;
  }

  document.getElementById("ontimeBox").style.display = "none";
  document.getElementById("lateBoxes").style.display = "block";

  document.getElementById("r-main").textContent     = fmt(tax);
  document.getElementById("r-main-sub").textContent = d.rate+"% on "+fmt(amt);
  document.getElementById("r-int").textContent      = fmt(interest);
  document.getElementById("r-int-sub").textContent  = (intRate*100)+"% × "+monthsLate+" month"+(monthsLate>1?"s":"");
  document.getElementById("r-total").textContent    = fmt(total);
  document.getElementById("r-total-sub").textContent= (isTCS?"TCS":"TDS")+" "+fmt(tax)+" + Interest "+fmt(interest);
  document.getElementById("d-payment").textContent  = fmt(amt);
  document.getElementById("d-newsec").textContent   = d.newSec;
  document.getElementById("d-oldsec").textContent   = d.oldSec+" (ref only)";
  document.getElementById("d-code").textContent     = code;
  document.getElementById("d-rate").textContent     = d.rate+"%";
  document.getElementById("d-tds").textContent      = fmt(tax);
  document.getElementById("d-ddate").textContent    = fmtDate(dDate);
  document.getElementById("d-due").textContent      = dueDate.toLocaleDateString("en-IN",{day:"2-digit",month:"short",year:"numeric"});
  document.getElementById("d-adate").textContent    = fmtDate(aDate);
  document.getElementById("d-months").textContent   = monthsLate+" month"+(monthsLate>1?"s":"")+" (fractional = full month)";
  document.getElementById("d-intamt").textContent   = fmt(interest)+" "+intSecLbl;
  document.getElementById("d-total").textContent    = fmt(total);
}

// Init
document.getElementById("mainSection").innerHTML = buildTDSOptions();
</script>
<a href="https://wa.me/918427651580" target="_blank" class="wa-float" title="WhatsApp Support"><svg viewBox="0 0 24 24"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413z"/></svg></a>

<button class="help-btn" onclick="openHelp()" title="How to use this tool">?</button>
<div class="help-overlay" id="helpOverlay">
  <div class="help-modal">
    <div class="help-modal-head"><h3>How to Use — TDS/TCS Calculator</h3><button class="help-close" onclick="closeHelp()">&#10005;</button></div>
    <div class="help-modal-body"><div class="help-step"><div class="help-step-num">1</div><div class="help-step-body"><h4>Select Section</h4><p>Choose the TDS/TCS section (e.g. 194C, 194J, 206C etc.).</p></div></div><div class="help-step"><div class="help-step-num">2</div><div class="help-step-body"><h4>Enter Amount</h4><p>Enter the payment/receipt amount.</p></div></div><div class="help-step"><div class="help-step-num">3</div><div class="help-step-body"><h4>Check Threshold</h4><p>The tool shows whether TDS is applicable based on annual threshold.</p></div></div><div class="help-step"><div class="help-step-num">4</div><div class="help-step-body"><h4>View Rate</h4><p>See applicable TDS/TCS rate, deductible amount, and net payable.</p></div></div><div class="help-tip">💡 Updated for IT Act 2025 new payment codes (Sections 393/394).</div></div>
  </div>
</div>
<script>function openHelp(){document.getElementById('helpOverlay').classList.add('open')}function closeHelp(){document.getElementById('helpOverlay').classList.remove('open')}document.getElementById('helpOverlay').addEventListener('click',function(e){if(e.target===this)closeHelp()})</script>
</body></html>"""

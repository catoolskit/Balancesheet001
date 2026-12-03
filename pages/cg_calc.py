# Split out of app.py on 03-Dec-2026. Code moved unchanged.
from pages.common import BASE_CSS


# ══════════════════════════════════════════════════════════════════════════════
#  ADMIN PANEL
# ══════════════════════════════════════════════════════════════════════════════



# ══════════════════════════════════════════════════════════════════════════════
#  CAPITAL GAINS CALCULATOR
# ══════════════════════════════════════════════════════════════════════════════

CG_CALC_T = r"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Capital Gains Calculator – CA Toolkit</title>

<style>
""" + BASE_CSS + """
.hero{text-align:center;padding:32px 24px 16px;max-width:760px;margin:0 auto}
.hero-badge{display:inline-flex;align-items:center;gap:6px;background:#ECFDF5;color:#065F46;
            border:1px solid #A7F3D0;border-radius:99px;padding:5px 14px;font-size:12px;font-weight:600;margin-bottom:12px}
h1{font-size:clamp(20px,4vw,32px);font-weight:800;line-height:1.15;letter-spacing:-.5px;margin-bottom:8px}
h1 em{font-style:normal;color:var(--accent)}
.hero p{font-size:13px;color:var(--muted);line-height:1.7;max-width:520px;margin:0 auto}
.wrap{max-width:1100px;margin:0 auto;padding:16px 24px 48px;display:grid;grid-template-columns:1fr 1fr;gap:20px;align-items:start}
@media(max-width:800px){.wrap{grid-template-columns:1fr}}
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
select,input[type=number],input[type=text]{width:100%;border:1.5px solid var(--border);border-radius:8px;
  padding:8px 11px;font-family:inherit;font-size:13px;color:var(--ink);background:var(--white);
  transition:border-color .2s;outline:none}
select:focus,input:focus{border-color:var(--brand)}
.btn{width:100%;background:var(--brand);color:#fff;border:none;border-radius:8px;
     padding:11px;font-family:inherit;font-size:14px;font-weight:700;cursor:pointer;transition:background .2s}
.btn:hover{background:var(--brand-d)}
/* Tabs */
.tabs{display:flex;gap:0;margin-bottom:16px;border-radius:8px;overflow:hidden;border:1px solid var(--border)}
.tab{flex:1;padding:9px;font-family:inherit;font-size:12px;font-weight:600;cursor:pointer;
     background:var(--white);color:var(--muted);border:none;transition:all .2s}
.tab.active{background:var(--brand);color:#fff}
/* Result boxes */
.rboxes{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-bottom:14px}
.rbox{border-radius:10px;padding:13px 15px}
.rbox-blue{background:#EFF6FF;border:1.5px solid #BFDBFE}
.rbox-green{background:#ECFDF5;border:1.5px solid #A7F3D0}
.rbox-red{background:#FEF2F2;border:1.5px solid #FECACA}
.rbox-total{background:#1D4ED8;border:1.5px solid #1D4ED8;grid-column:1/-1}
.rbox .val{font-size:20px;font-weight:800;margin-bottom:2px}
.rbox .lbl{font-size:10px;font-weight:700;text-transform:uppercase;letter-spacing:.05em;opacity:.75}
.rbox .sub{font-size:11px;margin-top:4px;opacity:.8}
.rbox-blue  .val{color:#1D4ED8}.rbox-blue  .lbl{color:#1D4ED8}
.rbox-green .val{color:#065F46}.rbox-green .lbl{color:#065F46}
.rbox-red   .val{color:#991B1B}.rbox-red   .lbl{color:#991B1B}
.rbox-total .val{color:#fff;font-size:22px}.rbox-total .lbl{color:rgba(255,255,255,.75)}
.rbox-total .sub{color:rgba(255,255,255,.8);font-size:11px}
.dtable{width:100%;border-collapse:collapse;font-size:12px;margin-top:10px}
.dtable td{padding:6px 2px;border-bottom:1px solid var(--border)}
.dtable tr:last-child td{border:none;font-weight:700}
.dtable td:last-child{text-align:right;font-weight:600}
.compare-grid{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:12px}
.cbox{border-radius:10px;padding:13px 15px;border:1.5px solid var(--border);background:var(--white)}
.cbox.winner{border-color:var(--green);background:#ECFDF5}
.cbox h3{font-size:12px;font-weight:700;margin-bottom:8px;color:var(--ink)}
.cbox .ctax{font-size:20px;font-weight:800;color:var(--brand);margin-bottom:3px}
.cbox.winner .ctax{color:#065F46}
.cbox .csub{font-size:11px;color:var(--muted)}
.winner-badge{background:var(--green);color:#fff;font-size:10px;font-weight:700;
              padding:2px 8px;border-radius:99px;display:inline-block;margin-bottom:6px}
.reverse-box{background:#F5F3FF;border:1.5px solid #DDD6FE;border-radius:10px;padding:14px 16px;margin-top:12px}
.reverse-box h3{font-size:12px;font-weight:700;color:#5B21B6;margin-bottom:8px}
.reverse-box .rval{font-size:22px;font-weight:800;color:#5B21B6;margin-bottom:3px}
.reverse-box .rsub{font-size:11px;color:var(--muted)}
.info-box{background:#EFF6FF;border:1px solid #BFDBFE;border-radius:8px;padding:10px 14px;
          font-size:12px;color:#1e40af;margin-bottom:14px;line-height:1.7}
.note-box{background:#FFFBEB;border:1px solid #FDE68A;border-radius:8px;
          padding:10px 12px;font-size:11px;color:#92400E;margin-top:10px;line-height:1.6}
/* CII table */
.cii-table{width:100%;border-collapse:collapse;font-size:11px}
.cii-table th{text-align:left;font-size:10px;letter-spacing:.06em;text-transform:uppercase;
              color:var(--muted);border-bottom:1.5px solid var(--border);padding:5px 6px}
.cii-table td{padding:5px 6px;border-bottom:1px solid var(--border)}
.cii-table tr:last-child td{border:none}
.cii-table tr:hover td{background:#F9FAFB}
.cii-table .highlight{background:#EFF6FF;font-weight:700}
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
    {% if username %}<span class="nav-user">👤 <strong>{{ username }}</strong></span>
    {% if is_admin %}<a href="/admin" class="nav-btn">Admin</a>{% endif %}
    <a href="/logout" class="nav-link">Sign out</a>
    {% else %}<a href="/login" class="nav-btn">Sign In</a>{% endif %}
    <a href="/" class="nav-btn dash">⬅ Dashboard</a>
  </div>
</nav>

<section class="hero">
  <div class="hero-badge">🆓 Free · No Login Required</div>
  <h1>Capital Gains Tax Calculator</h1>
  <p>Calculate LTCG / STCG on property, shares, mutual funds and more. Compare old regime (with indexation) vs new regime. Includes reverse calculator — find the <strong>sale price for zero tax</strong>.</p>
</section>

<div class="wrap">
  <!-- LEFT: INPUT -->
  <div>
    <div class="card">
      <div class="card-head">
        <div class="icon" style="background:#EFF6FF">💰</div>
        <div><h2>Capital Gains Calculator</h2><p>IT Act 2025 · Tax Year 2026-27</p></div>
      </div>
      <div class="card-body">

        <div class="info-box">ℹ️ Under IT Act 2025: LTCG on property is <strong>12.5% without indexation</strong>. Old regime (20% with indexation) applicable for assets purchased before 23 Jul 2023. Choose as applicable.</div>

        <div class="field">
          <label>Asset Type</label>
          <select id="assetType" onchange="updateAssetUI()">
            <option value="property">Immovable Property (Land/Building)</option>
            <option value="equity">Listed Equity Shares / Equity MF</option>
            <option value="debt">Debt Mutual Funds / Bonds</option>
            <option value="gold">Gold / Gold ETF / Sovereign Gold Bond</option>
            <option value="unlisted">Unlisted Shares</option>
            <option value="other">Other Capital Assets</option>
          </select>
        </div>

        <div class="row2">
          <div class="field">
            <label>Date of Purchase</label>
            <input type="text" id="purchaseDate" placeholder="DD/MM/YYYY" maxlength="10" oninput="autoDateSlash(this)" autocomplete="off" inputmode="numeric"/>
            <p class="hint">Original acquisition date</p>
          </div>
          <div class="field">
            <label>Date of Sale</label>
            <input type="text" id="saleDate" placeholder="DD/MM/YYYY" maxlength="10" oninput="autoDateSlash(this)" autocomplete="off" inputmode="numeric"/>
            <p class="hint">Date of transfer/sale</p>
          </div>
        </div>

        <div class="row2">
          <div class="field">
            <label>Purchase Price (₹)</label>
            <input type="number" id="purchasePrice" placeholder="e.g. 2000000" min="0"/>
            <p class="hint">Cost of acquisition</p>
          </div>
          <div class="field">
            <label>Sale Price (₹)</label>
            <input type="number" id="salePrice" placeholder="e.g. 5000000" min="0"/>
            <p class="hint">Full value of consideration</p>
          </div>
        </div>

        <div class="row2">
          <div class="field">
            <label>Improvement Cost (₹)</label>
            <input type="number" id="improveCost" placeholder="0" min="0" value="0"/>
            <p class="hint">Cost of any improvements made</p>
          </div>
          <div class="field">
            <label>Transfer Expenses (₹)</label>
            <input type="number" id="transferCost" placeholder="0" min="0" value="0"/>
            <p class="hint">Brokerage, registration, legal fees</p>
          </div>
        </div>

        <div class="field" id="exemptionField">
          <label>Exemption Claimed</label>
          <select id="exemptionType">
            <option value="0">None</option>
            <option value="54">Sec 54 — Residential House Property</option>
            <option value="54B">Sec 54B — Agricultural Land</option>
            <option value="54EC">Sec 54EC — NHAI/REC Bonds (Max ₹50L)</option>
            <option value="54F">Sec 54F — Any LTCG → Residential House</option>
          </select>
        </div>
        <div class="field" id="exemptionAmtField">
          <label>Exemption Amount (₹)</label>
          <input type="number" id="exemptionAmt" placeholder="0" min="0" value="0"/>
          <p class="hint">Amount claimed under selected exemption</p>
        </div>

        <div class="row2">
          <div class="field">
            <label>Tax Year (Previous Year)</label>
            <select id="taxYear" onchange="updateCIITable()">
              <option value="2025-26" selected>PY 2025-26 (AY 2026-27)</option>
              <option value="2026-27">PY 2026-27 (AY 2027-28) · Future</option>
              <option value="2024-25">PY 2024-25 (AY 2025-26)</option>
              <option value="2023-24">PY 2023-24 (AY 2024-25)</option>
            </select>
            <p class="hint">FY in which asset is sold / will be sold</p>
          </div>
          <div class="field">
            <label>Assessee Type</label>
            <select id="assesseeType">
              <option value="individual">Individual / HUF</option>
              <option value="firm">Firm / LLP</option>
              <option value="company">Company</option>
            </select>
          </div>
        </div>

        <button class="btn" onclick="calcCG()">Calculate Capital Gains →</button>

        <!-- RESULTS -->
        <div id="cgResults" style="display:none;margin-top:16px">
          <div id="cgTypeLabel" style="font-size:13px;font-weight:700;margin-bottom:10px;color:var(--ink)"></div>

          <!-- Regime comparison -->
          <div class="compare-grid" id="compareGrid"></div>

          <!-- Detail breakdown -->
          <div id="detailBreakdown"></div>

          <!-- Reverse calculator result -->
          <div class="reverse-box" id="reverseBox" style="display:none">
            <h3>🔄 Reverse Calculator — Zero Tax Sale Price</h3>
            <div class="rval" id="revSalePrice"></div>
            <div class="rsub" id="revSub"></div>
          </div>

          <div class="note-box" id="cgNote"></div>
        </div>

      </div>
    </div>
  </div>

  <!-- RIGHT: INFO PANELS -->
  <div>
    <div class="card">
      <div class="card-head">
        <div class="icon" style="background:#FFFBEB">📋</div>
        <div><h2>Tax Rates — IT Act 2025</h2><p>LTCG &amp; STCG at a glance</p></div>
      </div>
      <div class="card-body" style="padding:0;overflow-x:auto">
        <table class="cii-table">
          <thead><tr><th>Asset</th><th>Holding</th><th>Rate</th><th>Threshold</th></tr></thead>
          <tbody>
            <tr><td>Immovable Property</td><td>&gt;24 months</td><td>12.5% (no idx) / 20% (with idx pre Jul-23)</td><td>₹1.25L (old ₹1L)</td></tr>
            <tr><td>Listed Equity / Eq MF</td><td>&gt;12 months</td><td>12.5%</td><td>₹1.25L exempt</td></tr>
            <tr><td>Listed Equity / Eq MF</td><td>≤12 months</td><td>20% (STCG)</td><td>Nil</td></tr>
            <tr><td>Debt MF / Bonds</td><td>Any</td><td>Slab rate</td><td>Nil</td></tr>
            <tr><td>Gold / Gold ETF</td><td>&gt;24 months</td><td>12.5%</td><td>Nil</td></tr>
            <tr><td>Unlisted Shares</td><td>&gt;24 months</td><td>12.5%</td><td>Nil</td></tr>
            <tr><td>Unlisted Shares</td><td>≤24 months</td><td>Slab rate</td><td>Nil</td></tr>
            <tr><td>Any STCG (others)</td><td>≤24/36 months</td><td>Slab rate</td><td>Nil</td></tr>
          </tbody>
        </table>
      </div>
    </div>

    <div class="card">
      <div class="card-head">
        <div class="icon" style="background:#F5F3FF">📈</div>
        <div><h2>Cost Inflation Index (CII)</h2><p>As notified by CBDT</p></div>
      </div>
      <div class="card-body" style="padding:0;max-height:260px;overflow-y:auto">
        <table class="cii-table">
          <thead><tr><th>FY</th><th>CII</th><th>FY</th><th>CII</th></tr></thead>
          <tbody>
            <tr><td>2001-02</td><td>100</td><td>2014-15</td><td>240</td></tr>
            <tr><td>2002-03</td><td>105</td><td>2015-16</td><td>254</td></tr>
            <tr><td>2003-04</td><td>109</td><td>2016-17</td><td>264</td></tr>
            <tr><td>2004-05</td><td>113</td><td>2017-18</td><td>272</td></tr>
            <tr><td>2005-06</td><td>117</td><td>2018-19</td><td>280</td></tr>
            <tr><td>2006-07</td><td>122</td><td>2019-20</td><td>289</td></tr>
            <tr><td>2007-08</td><td>129</td><td>2020-21</td><td>301</td></tr>
            <tr><td>2008-09</td><td>137</td><td>2021-22</td><td>317</td></tr>
            <tr><td>2009-10</td><td>148</td><td>2022-23</td><td>331</td></tr>
            <tr><td>2010-11</td><td>167</td><td>2023-24</td><td>348</td></tr>
            <tr><td>2011-12</td><td>184</td><td>2024-25</td><td>363</td></tr>
            <tr><td>2012-13</td><td>200</td><td>2025-26</td><td>380</td></tr>
            <tr><td>2013-14</td><td>220</td><td>2026-27</td><td>TBA</td></tr>
          </tbody>
        </table>
      </div>
    </div>

    <div class="card">
      <div class="card-head">
        <div class="icon" style="background:#F0FDF4">🏠</div>
        <div><h2>Key Exemptions</h2><p>Reduce your capital gains tax</p></div>
      </div>
      <div class="card-body">
        <div style="font-size:12px;line-height:2;color:var(--muted)">
          <p><strong style="color:var(--ink)">Sec 54</strong> — LTCG on residential property → invest in new house (within 2yr purchase / 3yr construct)</p>
          <p><strong style="color:var(--ink)">Sec 54B</strong> — LTCG on agricultural land → invest in new agricultural land</p>
          <p><strong style="color:var(--ink)">Sec 54EC</strong> — Any LTCG → NHAI/REC bonds (max ₹50L, lock-in 5yr)</p>
          <p><strong style="color:var(--ink)">Sec 54F</strong> — LTCG on any asset → invest in residential house (net consideration)</p>
          <p style="margin-top:8px;color:var(--red)"><strong>Note:</strong> Exemptions available only on LTCG. Claim only if actually investing.</p>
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
// CII table
const CII = {2001:100,2002:105,2003:109,2004:113,2005:117,2006:122,2007:129,2008:137,
             2009:148,2010:167,2011:184,2012:200,2013:220,2014:240,2015:254,2016:264,
             2017:272,2018:280,2019:289,2020:301,2021:317,2022:331,2023:348,2024:363,
             2025:380, 2026:400}; // CII 2026 = estimated, not yet notified by CBDT

const TAX_YEAR_FY = {"2023-24":2023,"2024-25":2024,"2025-26":2025,"2026-27":2026};
const TAX_YEAR_AY = {"2023-24":"AY 2024-25","2024-25":"AY 2025-26","2025-26":"AY 2026-27","2026-27":"AY 2027-28"};

function getSelectedSaleFY(){
  const el = document.getElementById("taxYear");
  return TAX_YEAR_FY[(el||{value:"2025-26"}).value] || 2025;
}

function updateCIITable(){
  const saleFY = getSelectedSaleFY();
  document.querySelectorAll(".cii-table tr").forEach(tr=>{
    const c = tr.cells[0]; if(!c) return;
    const yr = parseInt((c.textContent||"").replace("FY ","").split("-")[0]);
    tr.classList.toggle("highlight", yr === saleFY);
  });
  if(document.getElementById("cgResults").style.display !== "none") calcCG();
}

const fmt   = n => "₹"+Math.round(n).toLocaleString("en-IN");
const fmtPct= n => n.toFixed(2)+"%";

function parseMyDate(s){
  if(!s) return null;
  const p=String(s).trim().split("/");
  if(p.length===3) return new Date(parseInt(p[2]),parseInt(p[1])-1,parseInt(p[0]));
  return new Date(s);
}

function getFY(d){ return d.getMonth()>=3 ? d.getFullYear() : d.getFullYear()-1; }

function holdingMonths(d1,d2){
  return (d2.getFullYear()-d1.getFullYear())*12 + (d2.getMonth()-d1.getMonth());
}

function getCII(fy){ return CII[fy] || 380; }

function updateAssetUI(){
  const t = document.getElementById("assetType").value;
  const showExemption = ["property","equity","other","gold","unlisted"].includes(t);
  document.getElementById("exemptionField").style.display    = showExemption?"block":"none";
  document.getElementById("exemptionAmtField").style.display = showExemption?"block":"none";
}

function calcCG(){
  const asset     = document.getElementById("assetType").value;
  const pd        = parseMyDate(document.getElementById("purchaseDate").value);
  const sd        = parseMyDate(document.getElementById("saleDate").value);
  const pp        = parseFloat(document.getElementById("purchasePrice").value)||0;
  const sp        = parseFloat(document.getElementById("salePrice").value)||0;
  const ic        = parseFloat(document.getElementById("improveCost").value)||0;
  const tc        = parseFloat(document.getElementById("transferCost").value)||0;
  const exemAmt   = parseFloat(document.getElementById("exemptionAmt").value)||0;
  const exemType  = document.getElementById("exemptionType").value;
  const assessee  = document.getElementById("assesseeType").value;

  if(!pd||!sd){ alert("Please enter both purchase and sale dates."); return; }
  if(!pp||!sp){ alert("Please enter purchase price and sale price."); return; }
  if(sd<=pd){ alert("Sale date must be after purchase date."); return; }

  const months = holdingMonths(pd,sd);
  const pyFY   = getFY(pd);
  const selectedTY  = (document.getElementById("taxYear")||{value:"2025-26"}).value||"2025-26";
  const syFY        = getSelectedSaleFY();
  const ayLabel     = TAX_YEAR_AY[selectedTY]||"AY 2026-27";
  const isFutureTY  = selectedTY === "2026-27";

  // Determine LTCG/STCG threshold
  let ltcgMonths = 24;
  if(asset==="equity") ltcgMonths = 12;
  const isLTCG = months >= ltcgMonths;
  const cgType = isLTCG ? "Long-Term Capital Gain (LTCG)" : "Short-Term Capital Gain (STCG)";

  // Net sale consideration
  const netSale = sp - tc;

  // ── New Regime (no indexation) ────────────────────────────────────────────
  let newCOA = pp + ic;
  let newCG  = Math.max(0, netSale - newCOA - exemAmt);
  let newRate, newExempt=0, newTax=0;

  if(!isLTCG){
    // STCG
    if(asset==="equity") newRate=20;
    else newRate=0; // slab
  } else {
    if(asset==="equity"){ newRate=12.5; newExempt=125000; }
    else if(asset==="debt") newRate=0; // slab
    else newRate=12.5;
  }
  if(newRate>0){
    const taxableNew = Math.max(0, newCG - newExempt);
    newTax = Math.round(taxableNew * newRate / 100);
  }

  // ── Old Regime (with indexation) — only for LTCG on property purchased pre Jul 2023 ──
  const preJul23 = pd < new Date(2023,6,23);
  const showOldRegime = isLTCG && (asset==="property"||asset==="other"||asset==="gold") && preJul23;
  let oldCOA=0, oldCG=0, oldRate=0, oldExempt=0, oldTax=0;

  if(showOldRegime){
    const ciiPurchase = getCII(pyFY);
    const ciiSale     = getCII(syFY);
    oldCOA  = Math.round((pp + ic) * ciiSale / ciiPurchase);
    oldCG   = Math.max(0, netSale - oldCOA - exemAmt);
    oldRate = 20;
    const taxableOld = Math.max(0, oldCG - oldExempt);
    oldTax  = Math.round(taxableOld * oldRate / 100);
  }

  // ── Reverse calculator ─────────────────────────────────────────────────────
  // Sale price at which capital gains tax = 0 (new regime)
  // Formula: netSale = COA + exemAmt + exempt_threshold
  //  → sp - tc = COA + exemAmt + exempt_threshold
  //  → sp = COA + tc + exemAmt + exempt_threshold
  let zeroTaxSale = null;
  let zeroTaxNote = "";
  if(newRate > 0){
    // Fixed-rate: solve for sp where taxable gain = 0
    zeroTaxSale = newCOA + tc + exemAmt + newExempt;
    zeroTaxNote = "Sell at or below this price → zero tax (New Regime, " + newRate + "% rate). Capital gain will be ≤ ₹0 / within exempt threshold.";
  } else if(newRate === 0 && isLTCG){
    // Debt/Slab LTCG — zero tax when gain is zero (COA = sale)
    zeroTaxSale = newCOA + tc + exemAmt;
    zeroTaxNote = "Slab-rate LTCG. Zero capital gain (no addition to income) when sold at or below this price.";
  } else if(!isLTCG && newRate === 0){
    // STCG slab rate — zero capital gain
    zeroTaxSale = newCOA + tc + exemAmt;
    zeroTaxNote = "Slab-rate STCG. Zero capital gain (no addition to income) when sold at or below this price.";
  }

  // ── Render results ─────────────────────────────────────────────────────────
  document.getElementById("cgTypeLabel").innerHTML =
    `<span style="background:${isLTCG?"#EFF6FF":"#FFFBEB"};color:${isLTCG?"var(--brand)":"#92400E"};
     padding:4px 12px;border-radius:99px;font-size:12px">${cgType} · ${months} months holding</span>
     <span style="margin-left:8px;background:#F0FDF4;color:#065F46;padding:4px 12px;border-radius:99px;font-size:12px;font-weight:600">
       ${selectedTY} (${ayLabel})${isFutureTY?" · Projected":""}
     </span>`;

  // Compare grid
  let compareHTML = "";
  const winner = (showOldRegime && oldTax < newTax) ? "old" : "new";

  compareHTML += `<div class="cbox ${winner==="new"?"winner":""}">
    ${winner==="new"?'<span class="winner-badge">✓ Lower Tax</span><br>':""}
    <h3>New Regime (No Indexation)</h3>
    <div class="ctax">${newRate===0?"Slab Rate":fmt(newTax)}</div>
    <div class="csub">${newRate===0?"Tax at applicable slab rate":newRate+"% on "+fmt(Math.max(0,newCG-newExempt))}</div>
  </div>`;

  if(showOldRegime){
    compareHTML += `<div class="cbox ${winner==="old"?"winner":""}">
      ${winner==="old"?'<span class="winner-badge">✓ Lower Tax</span><br>':""}
      <h3>Old Regime (With Indexation)</h3>
      <div class="ctax">${fmt(oldTax)}</div>
      <div class="csub">20% on ${fmt(Math.max(0,oldCG))} (Indexed COA: ${fmt(oldCOA)})</div>
    </div>`;
  } else {
    compareHTML += `<div class="cbox" style="background:#F9FAFB;border-style:dashed">
      <h3 style="color:var(--muted)">Old Regime (Indexation)</h3>
      <div class="ctax" style="color:var(--muted);font-size:14px">Not Applicable</div>
      <div class="csub">${!isLTCG?"STCG — no indexation benefit":!preJul23?"Asset purchased after 23 Jul 2023":"Not applicable for this asset type"}</div>
    </div>`;
  }
  document.getElementById("compareGrid").innerHTML = compareHTML;

  // Detail breakdown (new regime)
  let detailHTML = `<div class="card" style="margin-top:12px">
    <div class="card-head"><div class="icon" style="background:#EFF6FF">🧮</div>
    <div><h2>Computation (New Regime)</h2><p>Step-by-step breakdown</p></div></div>
    <div class="card-body" style="padding:12px 16px">
    <table class="dtable">
      <tr><td>Full Value of Consideration (Sale Price)</td><td>${fmt(sp)}</td></tr>
      <tr><td>Less: Transfer Expenses</td><td>(${fmt(tc)})</td></tr>
      <tr><td>Net Sale Consideration</td><td>${fmt(netSale)}</td></tr>
      <tr><td>Less: Cost of Acquisition</td><td>(${fmt(pp)})</td></tr>
      <tr><td>Less: Cost of Improvement</td><td>(${fmt(ic)})</td></tr>
      <tr><td>Capital Gain (Before Exemption)</td><td>${fmt(Math.max(0,netSale-pp-ic))}</td></tr>
      ${exemAmt>0?`<tr><td>Less: Exemption u/s ${exemType}</td><td>(${fmt(exemAmt)})</td></tr>`:""}
      <tr><td>Taxable Capital Gain</td><td>${fmt(newCG)}</td></tr>
      ${newExempt>0?`<tr><td>Less: Basic Exemption (₹1.25L)</td><td>(${fmt(Math.min(newExempt,newCG))})</td></tr>`:""}
      <tr><td>Tax @ ${newRate===0?"Slab":newRate+"%"}</td><td><strong>${newRate===0?"As per slab":fmt(newTax)}</strong></td></tr>
    </table></div></div>`;

  if(showOldRegime){
    const ciiP = getCII(pyFY), ciiS = getCII(syFY);
    detailHTML += `<div class="card" style="margin-top:12px">
      <div class="card-head"><div class="icon" style="background:#F5F3FF">📊</div>
      <div><h2>Computation (Old Regime with Indexation)</h2><p>CII ${pyFY}-${pyFY+1}: ${ciiP} → ${syFY}-${syFY+1}: ${ciiS}</p></div></div>
      <div class="card-body" style="padding:12px 16px">
      <table class="dtable">
        <tr><td>Net Sale Consideration</td><td>${fmt(netSale)}</td></tr>
        <tr><td>Indexed Cost of Acquisition (${pp} × ${ciiS}/${ciiP})</td><td>(${fmt(oldCOA)})</td></tr>
        <tr><td>Capital Gain (After Indexation)</td><td>${fmt(oldCG)}</td></tr>
        ${exemAmt>0?`<tr><td>Less: Exemption u/s ${exemType}</td><td>(${fmt(exemAmt)})</td></tr>`:""}
        <tr><td>Tax @ 20%</td><td><strong>${fmt(oldTax)}</strong></td></tr>
      </table></div></div>`;
  }

  document.getElementById("detailBreakdown").innerHTML = detailHTML;

  // Reverse calculator — always show if zeroTaxSale computed
  if(zeroTaxSale !== null && zeroTaxSale > 0){
    document.getElementById("reverseBox").style.display = "block";
    document.getElementById("revSalePrice").innerHTML =
      `<span style="font-size:22px;font-weight:800;color:var(--brand)">${fmt(zeroTaxSale)}</span>`;
    document.getElementById("revSub").innerHTML =
      `<span style="font-size:12px;color:var(--muted)">${zeroTaxNote}</span>` +
      (showOldRegime && isLTCG ? `<br><span style="font-size:12px;color:var(--muted);margin-top:4px;display:block">` +
        `Old Regime (indexed): Sell at or below <strong>${fmt(oldCOA + tc + exemAmt)}</strong> for zero tax.</span>` : "");
  } else {
    document.getElementById("reverseBox").style.display = "none";
  }

  // Note
  let note = "";
  if(newRate===0) note = "Tax at applicable slab rate. Add capital gain to total income and apply applicable tax slab.";
  else if(!isLTCG) note = "Short-term capital gain — taxed at "+newRate+"% (equity) or slab rate (others).";
  else note = `LTCG taxed at ${newRate}%. ${showOldRegime?"Both regimes shown — choose the one with lower tax.":""}`;
  if(exemAmt>0) note += ` Exemption of ${fmt(exemAmt)} claimed u/s ${exemType}.`;
  document.getElementById("cgNote").textContent = "⚠ " + note + " This is an estimate — verify with actual CII and consult your CA.";

  document.getElementById("cgResults").style.display = "block";
  document.getElementById("cgResults").scrollIntoView({behavior:"smooth"});
}

updateAssetUI();

function autoDateSlash(el) {
  // Auto-insert "/" after DD and MM as user types digits
  let v = el.value.replace(/[^0-9]/g, ""); // strip non-digits
  let out = "";
  if (v.length > 2) out = v.slice(0,2) + "/" + v.slice(2);
  else out = v;
  if (v.length > 4) out = v.slice(0,2) + "/" + v.slice(2,4) + "/" + v.slice(4,8);
  el.value = out;
}
</script>
<a href="https://wa.me/918427651580" target="_blank" class="wa-float" title="WhatsApp Support"><svg viewBox="0 0 24 24"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413z"/></svg></a>
</body></html>"""

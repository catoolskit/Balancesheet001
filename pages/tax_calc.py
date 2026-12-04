# Split out of app.py on 03-Dec-2026. Redesigned + fixes 04-Dec-2026.
from pages.common import BASE_CSS, TOOL_CSS, TOOL_NAV, TOOL_FOOTER


# ══════════════════════════════════════════════════════════════════════════════
#  INCOME TAX CALCULATOR — Multi-Year: PY 2023-24 to Tax Year 2026-27
# ══════════════════════════════════════════════════════════════════════════════

TAX_CALC_T = r"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Income Tax Calculator – CA Toolkit</title>

<style>
""" + BASE_CSS + TOOL_CSS + r"""
.main-wrap{max-width:var(--tk-max);margin:0 auto;padding:6px 24px 40px}

.regime-toggle{display:flex;gap:10px;margin-bottom:20px;flex-wrap:wrap}
.regime-btn{padding:10px 22px;border-radius:10px;border:1.5px solid var(--border2);
            background:var(--white);font-family:inherit;font-size:13px;font-weight:700;
            cursor:pointer;transition:all .2s;color:var(--muted)}
.regime-btn.active{border-color:var(--brand-d);background:var(--brand-l);color:var(--brand-dk)}
.regime-btn:hover{border-color:var(--brand)}

.calc-grid{display:grid;grid-template-columns:1fr 1fr;gap:20px;align-items:start}
@media(max-width:900px){.calc-grid{grid-template-columns:1fr}}
.card{background:var(--white);border-radius:14px;border:1px solid var(--border);
      box-shadow:var(--shadow);overflow:hidden;margin-bottom:20px}
.card::before{content:'';display:block;height:3px;background:var(--tk-strip)}
.card-head{padding:14px 18px;border-bottom:1px solid var(--border);
           display:flex;align-items:center;gap:10px}
.card-head .icon{width:32px;height:32px;border-radius:8px;display:flex;
                 align-items:center;justify-content:center;font-size:16px;background:var(--brand-l)!important}
.card-head h2{font-family:var(--font-head);font-size:14.5px;font-weight:700;color:var(--ink)}
.card-head p{font-size:12px;color:var(--muted);margin-top:1px}
.card-body{padding:18px}

.section-title{font-size:12px;font-weight:700;color:var(--brand-d);text-transform:uppercase;
               letter-spacing:.06em;margin:16px 0 10px;padding-bottom:6px;
               border-bottom:1px solid var(--border);display:flex;align-items:center;gap:6px}
.section-title:first-child{margin-top:0}
.field{margin-bottom:12px}
label{display:block;font-size:11px;font-weight:600;text-transform:uppercase;
      letter-spacing:.04em;color:var(--muted);margin-bottom:4px}
.hint{font-size:10.5px;color:var(--muted);margin-top:3px;font-style:italic}
input[type=number]{width:100%;border:1.5px solid var(--border2);border-radius:8px;
    padding:9px 12px;font-family:inherit;font-size:13px;color:var(--ink);
    background:var(--white);outline:none;transition:border-color .2s}
input[type=number]::-webkit-outer-spin-button,
input[type=number]::-webkit-inner-spin-button{-webkit-appearance:none;margin:0}
input[type=number]{-moz-appearance:textfield}
select{width:100%;border:1.5px solid var(--border2);border-radius:8px;padding:9px 12px;
       font-family:inherit;font-size:13px;color:var(--ink);background:var(--white);outline:none}
.row2{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.row3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px}
@media(max-width:480px){.row2,.row3{grid-template-columns:1fr}}

.btn-calc{width:100%;background:var(--brand-d);color:#fff;border:none;border-radius:10px;
          padding:13px;font-family:inherit;font-size:14px;font-weight:700;cursor:pointer;
          transition:background .2s;display:flex;align-items:center;justify-content:center;gap:8px;
          margin-top:8px}
.btn-calc:hover{background:var(--brand-dk)}
.btn-reset{width:100%;background:#F3F4F6;color:var(--ink);border:none;border-radius:10px;
           padding:10px;font-family:inherit;font-size:13px;font-weight:600;cursor:pointer;
           transition:background .2s;margin-top:8px}
.btn-reset:hover{background:#E5E7EB}

.result-panel{display:none}
.result-panel.show{display:block}
.result-row{display:flex;justify-content:space-between;align-items:center;
            padding:10px 0;border-bottom:1px solid var(--border);font-size:13px}
.result-row:last-child{border-bottom:none}
.result-row .lbl{color:var(--muted);font-weight:500}
.result-row .val{font-weight:700;color:var(--ink);text-align:right}
.result-row.total{padding:14px 0;font-size:15px}
.result-row.total .lbl{color:var(--ink);font-weight:800}
.result-row.total .val{color:var(--brand-d);font-size:17px}
.result-row.refund .val{color:var(--green)}
.result-row.payable .val{color:var(--red)}
.result-row.sub{font-size:12px;padding:6px 0}
.result-row.sub .lbl{padding-left:16px;font-size:11px}
.result-row.sub .val{font-size:12px}

.compare-box{background:var(--brand-l);border:1.5px solid var(--brand-d);
             border-radius:14px;padding:20px;text-align:center;margin-top:0}
.compare-box h3{font-size:14px;font-weight:800;margin-bottom:6px}
.compare-box .savings{font-size:28px;font-weight:800;color:var(--green);margin:8px 0}
.compare-box .regime-winner{font-size:13px;color:var(--muted)}
.compare-box .regime-winner strong{color:var(--ink)}
.compare-table{width:100%;margin-top:14px;font-size:12px;border-collapse:collapse;background:#fff;border-radius:8px}
.compare-table th{text-align:center;font-size:10px;text-transform:uppercase;letter-spacing:.06em;
                  color:var(--muted);padding:6px 8px;border-bottom:1.5px solid var(--border)}
.compare-table td{text-align:center;padding:8px;border-bottom:1px solid var(--border);font-weight:600}
.compare-table .winner{background:#ECFDF5;color:#065F46;border-radius:6px}

.slab-table{width:100%;font-size:12px;border-collapse:collapse;margin-top:8px}
.slab-table th{text-align:left;font-size:10px;text-transform:uppercase;letter-spacing:.06em;
               color:var(--muted);padding:6px 8px;border-bottom:1.5px solid var(--border)}
.slab-table td{padding:7px 8px;border-bottom:1px solid var(--border);font-size:12px}
.slab-table tr:last-child td{border-bottom:none}
.slab-table .amt{text-align:right;font-weight:700;font-family:'Inter',monospace}

.disclaimer{font-size:11px;color:var(--muted);line-height:1.6;margin-top:16px;
            padding:12px;background:#F9FAFB;border-radius:8px;border:1px solid var(--border)}
.disclaimer.future{background:#FFFBEB;border-color:#FDE68A}
.toast{position:fixed;bottom:24px;right:24px;background:var(--ink);color:#fff;
       padding:11px 18px;border-radius:10px;font-size:13px;font-weight:500;
       transform:translateY(80px);transition:transform .3s;z-index:999}
.toast.show{transform:translateY(0)}

.print-btn{display:inline-flex;align-items:center;gap:5px;background:#F3F4F6;color:var(--ink);
           border:1px solid var(--border);border-radius:8px;padding:7px 14px;font-size:12px;
           font-weight:600;cursor:pointer;font-family:inherit;transition:all .2s;margin-top:8px}
.print-btn:hover{background:#E5E7EB}

.year-pills{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:6px}
.year-pill{padding:6px 14px;border-radius:8px;border:1.5px solid var(--border2);background:var(--white);
           font-size:12px;font-weight:600;cursor:pointer;transition:all .2s;color:var(--muted);font-family:inherit}
.year-pill.active{border-color:var(--brand-d);background:var(--brand-l);color:var(--brand-dk)}
.year-pill:hover{border-color:var(--brand)}

.at-group-label{font-size:10px;font-weight:700;text-transform:uppercase;letter-spacing:.07em;color:var(--muted);margin:12px 0 6px;padding:3px 8px;background:var(--bg);border-radius:5px;display:inline-block}
.at-btn-row{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:4px}
.at-btn{padding:7px 13px;border:1.5px solid var(--border2);border-radius:20px;background:#fff;font-size:12px;font-weight:500;color:var(--ink);cursor:pointer;transition:all .15s;white-space:nowrap;font-family:inherit}
.at-btn:hover{border-color:var(--brand);color:var(--brand-d);background:var(--brand-l)}
.at-btn.active{border-color:var(--brand-d);background:var(--brand-d);color:#fff;font-weight:700}

.mat-row:last-child{border-bottom:none}
.mat-row .ml{color:#78350F;font-weight:500}
.mat-row .mv{font-weight:700;color:#92400E}
.mat-row.mt{font-size:13px;padding:10px 0;border-top:1.5px solid #FDE68A;margin-top:4px}
.mat-row.mt .ml{color:#451A03;font-weight:800}
.mat-row.mt .mv{color:#B45309;font-size:14px}
.mat-badge{display:inline-flex;align-items:center;gap:5px;padding:4px 12px;border-radius:20px;font-size:11px;font-weight:700;margin-top:10px}
.mat-badge.normal{background:#ECFDF5;color:#065F46}
.mat-badge.mat{background:#FEF3C7;color:#92400E}

.at-table{width:100%;border-collapse:collapse;font-size:12px;margin-bottom:6px}
.at-table th{text-align:left;font-size:10px;text-transform:uppercase;letter-spacing:.06em;color:var(--muted);padding:7px 10px;border-bottom:2px solid var(--border);background:#F9FAFB}
.at-table td{padding:10px 10px;border-bottom:1px solid var(--border);vertical-align:top}
.at-table tr:last-child td{border-bottom:none}
.at-table .due{font-weight:700;color:var(--brand-d)}
.at-table .pct{font-weight:800;font-size:14px;color:var(--brand-dk);text-align:center}
.at-table .cumul{font-size:11px;color:var(--muted)}
.at-table .amt-cell{font-weight:700;color:var(--ink);text-align:right}
.at-table tr.overdue td{background:#FEF2F2}
.at-table tr.upcoming td{background:#FFFBEB}
.at-table tr.done td{background:#F0FDF4}

.assessee-badge{display:inline-flex;align-items:center;gap:5px;padding:4px 12px;border-radius:20px;font-size:11px;font-weight:700;background:var(--brand-l);color:var(--brand-dk);margin-bottom:10px}
.info-teal{padding:10px 14px;background:var(--brand-l);border:1px solid var(--brand-m);border-radius:8px;font-size:11px;color:var(--brand-dk)}

/* ═══ ANIMATIONS (unchanged behaviour) ═══ */
.reveal{opacity:0;transform:translateY(28px);transition:opacity .55s cubic-bezier(.22,1,.36,1),transform .55s cubic-bezier(.22,1,.36,1)}
.reveal.visible{opacity:1;transform:translateY(0)}
.reveal-delay-1{transition-delay:.08s}
.reveal-delay-2{transition-delay:.16s}
.reveal-delay-3{transition-delay:.24s}
.reveal-delay-4{transition-delay:.32s}
@keyframes slideUp{from{opacity:0;transform:translateY(32px)}to{opacity:1;transform:translateY(0)}}
@keyframes fadeIn{from{opacity:0}to{opacity:1}}
.result-panel.show{animation:slideUp .5s cubic-bezier(.22,1,.36,1) forwards}
.btn-calc{position:relative;overflow:hidden}
.btn-calc .btn-text{transition:opacity .2s}
.btn-calc .btn-spinner{position:absolute;display:none;width:18px;height:18px;border:2px solid rgba(255,255,255,.3);border-top-color:#fff;border-radius:50%;animation:spin .7s linear infinite}
@keyframes spin{to{transform:rotate(360deg)}}
.btn-calc.loading .btn-text{opacity:0}
.btn-calc.loading .btn-spinner{display:block}
.btn-calc .ripple{position:absolute;border-radius:50%;background:rgba(255,255,255,.35);transform:scale(0);animation:rippleAnim .55s linear;pointer-events:none}
@keyframes rippleAnim{to{transform:scale(4);opacity:0}}
#calcProgress{position:fixed;top:0;left:0;width:0;height:3px;background:var(--brand);z-index:9999;transition:width .35s ease;border-radius:0 3px 3px 0}
.count-anim{display:inline-block;transition:transform .1s}
#taxChartWrap{margin-top:20px;padding:16px;background:#F9FAFB;border-radius:12px;border:1px solid var(--border)}
#taxChartWrap h3{font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:.05em;color:var(--muted);margin-bottom:14px;text-align:center}
.donut-container{display:flex;align-items:center;gap:20px;flex-wrap:wrap;justify-content:center}
.donut-svg{flex-shrink:0}
.donut-legend{display:flex;flex-direction:column;gap:8px;min-width:140px}
.donut-legend-item{display:flex;align-items:center;gap:8px;font-size:12px}
.donut-dot{width:10px;height:10px;border-radius:50%;flex-shrink:0}
.donut-label{color:var(--muted);font-weight:500}
.donut-val{font-weight:700;color:var(--ink);margin-left:auto}
.donut-segment{transition:stroke-dasharray .8s cubic-bezier(.22,1,.36,1),stroke-dashoffset .8s cubic-bezier(.22,1,.36,1)}
#regimeChartWrap{margin-top:16px;padding:16px;background:#F9FAFB;border-radius:12px;border:1px solid var(--border)}
#regimeChartWrap h3{font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:.05em;color:var(--muted);margin-bottom:14px;text-align:center}
.bar-chart{display:flex;flex-direction:column;gap:10px}
.bar-row{display:flex;align-items:center;gap:10px;font-size:12px}
.bar-label{width:90px;font-weight:600;color:var(--muted);font-size:11px;text-align:right;flex-shrink:0}
.bar-track{flex:1;height:22px;background:#E5E7EB;border-radius:6px;overflow:hidden;position:relative}
.bar-fill{height:100%;border-radius:6px;width:0;transition:width 1s cubic-bezier(.22,1,.36,1);display:flex;align-items:center;justify-content:flex-end;padding-right:8px}
.bar-fill span{font-size:10px;font-weight:700;color:#fff;white-space:nowrap}
.bar-val{width:90px;font-weight:700;font-size:11px;color:var(--ink);flex-shrink:0}
.confetti-piece{position:fixed;width:8px;height:8px;top:-10px;border-radius:2px;pointer-events:none;z-index:9998;animation:confettiFall linear forwards}
@keyframes confettiFall{0%{transform:translateY(0) rotate(0deg);opacity:1}100%{transform:translateY(110vh) rotate(720deg);opacity:0}}
.at-btn:active{transform:scale(.97)}
input[type=number]:focus{border-color:var(--brand);box-shadow:0 0 0 3px rgba(13,148,136,.12)}
select:focus{border-color:var(--brand);box-shadow:0 0 0 3px rgba(13,148,136,.12);outline:none}
@keyframes rowIn{from{opacity:0;transform:translateX(-10px)}to{opacity:1;transform:translateX(0)}}
.result-row{animation:rowIn .3s ease both}
.result-row.total{animation:rowIn .4s ease both}
nav{transition:box-shadow .3s}
nav.scrolled{box-shadow:0 4px 24px rgba(0,0,0,.08)}

@media print{nav,footer,.tk-head,.regime-toggle,.card:first-child,.btn-calc,.btn-reset,.print-btn,.toast,.year-pills,#calcProgress,.wa-float,.help-btn{display:none!important}
             .result-panel{display:block!important}.calc-grid{display:block!important}
             .card{box-shadow:none!important;border:1px solid #ccc!important}}
</style></head><body>

<div id="calcProgress"></div>
""" + TOOL_NAV + r"""

<header class="tk-head">
  <span class="tk-badge free">Free · PY 2023-24 to Tax Year 2026-27</span>
  <h1 class="tk-title">Income Tax <em>Calculator</em></h1>
  <p class="tk-sub">Old vs New regime for every assessee type — 5 heads of income, deductions, capital gains, MAT/AMT, TDS/TCS and the advance tax schedule, with slab-wise breakup.</p>
</header>

<div class="main-wrap">

<!-- Regime Toggle -->
<div class="regime-toggle">
  <button class="regime-btn active" onclick="setRegime('new')" id="btn-new">🆕 New Regime (Default)</button>
  <button class="regime-btn" onclick="setRegime('old')" id="btn-old">📜 Old Regime</button>
  <button class="regime-btn" onclick="setRegime('both')" id="btn-both">⚖️ Compare Both</button>
</div>

<div class="calc-grid" id="input">
  <!-- LEFT: Input Section -->
  <div>
    <!-- ──── BASIC INFO ──── -->
    <div class="card reveal reveal-delay-1">
      <div class="card-head">
        <div class="icon">👤</div>
        <div><h2>Basic Information</h2><p>Assessee details &amp; year</p></div>
      </div>
      <div class="card-body">
        <div class="field">
          <label>Year</label>
          <div class="year-pills" id="yearPills">
            <button class="year-pill" onclick="setYear('2023-24')">PY 2023-24<br/><span style="font-size:10px;font-weight:400;color:var(--muted)">AY 2024-25</span></button>
            <button class="year-pill" onclick="setYear('2024-25')">PY 2024-25<br/><span style="font-size:10px;font-weight:400;color:var(--muted)">AY 2025-26</span></button>
            <button class="year-pill" onclick="setYear('2025-26')">PY 2025-26<br/><span style="font-size:10px;font-weight:400;color:var(--muted)">AY 2026-27</span></button>
            <button class="year-pill active" onclick="setYear('2026-27')">Tax Year 2026-27<br/><span style="font-size:10px;font-weight:400;color:var(--muted)">IT Act 2025 · current</span></button>
          </div>
          <div id="futureYearNote" class="info-teal" style="margin-top:6px">
            ℹ️ Tax Year 2026-27 (FY 2026-27) is the first year under the Income-tax Act 2025. Slabs and rates used here are the same as PY 2025-26 — verify against the Finance Act before filing.
          </div>
        </div>
        <div class="field">
          <label>Assessee Name <span style="font-weight:400;text-transform:none">(optional)</span></label>
          <input type="text" id="assesseeName" placeholder="e.g. Rajesh Kumar / ABC Pvt Ltd" style="border:1.5px solid var(--border2);border-radius:8px;padding:9px 12px;font-family:inherit;font-size:13px;width:100%"/>
        </div>

        <!-- ── TYPE OF ASSESSEE — visible button grid ── -->
        <div class="field">
          <label>Type of Assessee</label>
          <!-- hidden select keeps existing JS logic intact -->
          <select id="assesseeType" onchange="onAssesseeTypeChange()" style="display:none">
            <option value="individual_below60" selected>Individual – Below 60 yrs</option>
            <option value="individual_senior">Individual – Senior Citizen (60–80)</option>
            <option value="individual_supersenior">Individual – Super Senior Citizen (80+)</option>
            <option value="individual_nri">Individual – Non-Resident (NRI)</option>
            <option value="huf">HUF (Hindu Undivided Family)</option>
            <option value="firm">Partnership Firm / LLP</option>
            <option value="company_domestic">Domestic Company</option>
            <option value="company_foreign">Foreign Company</option>
            <option value="company_mfg_new">Domestic Company – New Mfg (Sec 115BAB)</option>
            <option value="company_small">Domestic Company – Small (≤ ₹400 Cr, Sec 115BA)</option>
            <option value="aop_boi">AOP / BOI</option>
            <option value="cooperative">Co-operative Society</option>
            <option value="trust_aop">Trust / AOP (Registered)</option>
            <option value="local_authority">Local Authority</option>
            <option value="artificial_person">Artificial Juridical Person</option>
          </select>

          <div class="at-group-label">👤 Individual</div>
          <div class="at-btn-row">
            <button class="at-btn active" data-val="individual_below60" onclick="selectAssessee(this,'individual_below60')">Below 60 yrs</button>
            <button class="at-btn" data-val="individual_senior" onclick="selectAssessee(this,'individual_senior')">Senior (60–80)</button>
            <button class="at-btn" data-val="individual_supersenior" onclick="selectAssessee(this,'individual_supersenior')">Super Senior (80+)</button>
            <button class="at-btn" data-val="individual_nri" onclick="selectAssessee(this,'individual_nri')">NRI</button>
          </div>

          <div class="at-group-label">🏠 HUF</div>
          <div class="at-btn-row">
            <button class="at-btn" data-val="huf" onclick="selectAssessee(this,'huf')">HUF (Hindu Undivided Family)</button>
          </div>

          <div class="at-group-label">🤝 Firm / LLP</div>
          <div class="at-btn-row">
            <button class="at-btn" data-val="firm" onclick="selectAssessee(this,'firm')">Partnership Firm / LLP</button>
          </div>

          <div class="at-group-label">🏢 Company</div>
          <div class="at-btn-row">
            <button class="at-btn" data-val="company_domestic" onclick="selectAssessee(this,'company_domestic')">Domestic Co.</button>
            <button class="at-btn" data-val="company_foreign" onclick="selectAssessee(this,'company_foreign')">Foreign Co.</button>
            <button class="at-btn" data-val="company_mfg_new" onclick="selectAssessee(this,'company_mfg_new')">New Mfg Co. (115BAB)</button>
            <button class="at-btn" data-val="company_small" onclick="selectAssessee(this,'company_small')">Small Co. (115BA)</button>
          </div>

          <div class="at-group-label">🏛️ Others</div>
          <div class="at-btn-row">
            <button class="at-btn" data-val="aop_boi" onclick="selectAssessee(this,'aop_boi')">AOP / BOI</button>
            <button class="at-btn" data-val="cooperative" onclick="selectAssessee(this,'cooperative')">Co-operative Society</button>
            <button class="at-btn" data-val="trust_aop" onclick="selectAssessee(this,'trust_aop')">Trust</button>
            <button class="at-btn" data-val="local_authority" onclick="selectAssessee(this,'local_authority')">Local Authority</button>
            <button class="at-btn" data-val="artificial_person" onclick="selectAssessee(this,'artificial_person')">Artificial Juridical Person</button>
          </div>
        </div>

        <!-- Individual-only fields -->
        <div id="individualFields">
          <div class="row2">
            <div class="field">
              <label>Age Category</label>
              <div id="ageBadge" style="padding:8px 14px;background:var(--brand-l);border-radius:8px;font-size:12px;font-weight:600;color:var(--brand-dk);display:inline-block">Below 60 years</div>
            </div>
            <div class="field">
              <label>Residential Status</label>
              <select id="residentialStatus">
                <option value="resident">Resident</option>
                <option value="nri">Non-Resident</option>
              </select>
            </div>
          </div>
        </div>

        <!-- Company-specific info -->
        <div id="companyFields" style="display:none">
          <div id="matInfo" class="info-teal" style="margin-top:4px">
            <strong>ℹ️ MAT u/s 115JB:</strong> Tax payable is higher of normal tax or 15% of Book Profit (+ surcharge + cess). Enter Book Profit in the MAT section below.
          </div>
        </div>
        <!-- Firm info -->
        <div id="firmFields" style="display:none">
          <div style="padding:10px 14px;background:#F0FDF4;border:1px solid #BBF7D0;border-radius:8px;font-size:11px;color:#065F46;margin-top:4px">
            <strong>ℹ️ Firm / LLP:</strong> Flat 30% on total income + surcharge (12% if income &gt; ₹1 Cr) + cess 4%. AMT @ 18.5% of Adjusted Total Income applies u/s 115JC.
          </div>
        </div>
        <!-- AOP / Co-op info -->
        <div id="aopFields" style="display:none">
          <div style="padding:10px 14px;background:#FFF7ED;border:1px solid #FED7AA;border-radius:8px;font-size:11px;color:#92400E;margin-top:4px">
            <strong>ℹ️ AOP / BOI / Co-op / Trust:</strong> Taxed at applicable slab rates as per specific provisions. AMT @ 18.5% may apply u/s 115JC.
          </div>
        </div>
      </div>
    </div>

    <!-- ──── INCOME HEADS (Dynamic per assessee) ──── -->
    <div class="card">
      <div class="card-head">
        <div class="icon">💰</div>
        <div><h2>Income Details</h2><p id="incomeCardSub">Gross Total Income computation</p></div>
      </div>
      <div class="card-body">

        <!-- ═══ INDIVIDUAL / HUF / AOP / TRUST (all 5 heads) ═══ -->
        <div id="inc_individual">
          <div class="section-title">📋 1. Income from Salary</div>
          <div class="row2">
            <div class="field">
              <label>Gross Salary</label>
              <input type="number" id="grossSalary" placeholder="0" min="0"/>
            </div>
            <div class="field">
              <label>Exempt Allowances (HRA, LTA etc.)</label>
              <input type="number" id="exemptAllow" placeholder="0" min="0"/>
              <p class="hint">Old regime: HRA, LTA etc. New regime: mostly nil</p>
            </div>
          </div>
          <div class="field">
            <label>Standard Deduction</label>
            <input type="number" id="stdDeduction" value="75000" placeholder="75000" min="0"/>
            <p class="hint" id="stdDedHint">₹75,000 for PY 2024-25 onwards. ₹50,000 for PY 2023-24.</p>
          </div>

          <div class="section-title">🏠 2. Income from House Property</div>
          <div class="row2">
            <div class="field">
              <label>Net Annual Value / Rental Income</label>
              <input type="number" id="houseIncome" placeholder="0"/>
              <p class="hint">Can be negative for self-occupied (loss)</p>
            </div>
            <div class="field">
              <label>Interest on Home Loan (Sec 24b)</label>
              <input type="number" id="homeLoanInterest" placeholder="0" min="0"/>
              <p class="hint">Max ₹2L self-occupied</p>
            </div>
          </div>

          <div class="section-title">💼 3. Profits from Business / Profession</div>
          <div class="field">
            <label>Net Profit from Business / Profession</label>
            <input type="number" id="businessIncome" placeholder="0"/>
            <p class="hint">After all business deductions. Can be loss (negative)</p>
          </div>

          <div class="section-title">📈 4. Capital Gains</div>
          <div id="transitionalNotice" style="display:none;margin-bottom:12px;padding:10px 14px;background:#FFFBEB;border:1px solid #FDE68A;border-radius:8px;font-size:11px;color:#92400E;line-height:1.6">
            <strong>⚠️ PY 2024-25 Transitional Year:</strong> Budget 2024 changed capital gains rates from 23 July 2024. Enter gains sold <strong>before 23 July</strong> separately from gains sold <strong>on/after 23 July</strong>.
          </div>
          <div id="preJulyFields" style="display:none">
            <div style="font-size:11px;font-weight:700;color:#92400E;text-transform:uppercase;letter-spacing:.05em;margin:8px 0 8px;padding:4px 10px;background:#FFFBEB;border-radius:6px;display:inline-block">📅 Pre-23 July 2024 (Old Rates)</div>
            <div class="row2">
              <div class="field">
                <label>STCG 111A — Pre-July (equity) @ 15%</label>
                <input type="number" id="stcg111aPreJuly" placeholder="0" min="0"/>
              </div>
              <div class="field">
                <label>LTCG 112A — Pre-July (equity) @ 10%</label>
                <input type="number" id="ltcg112aPreJuly" placeholder="0" min="0"/>
                <p class="hint">Exempt up to ₹1 lakh (old limit)</p>
              </div>
            </div>
            <div class="row2">
              <div class="field">
                <label>LTCG Other — Pre-July @ 20%</label>
                <input type="number" id="ltcgOtherPreJuly" placeholder="0" min="0"/>
                <p class="hint">With indexation benefit (pre-July rule)</p>
              </div>
              <div class="field"></div>
            </div>
            <div style="font-size:11px;font-weight:700;color:var(--brand-dk);text-transform:uppercase;letter-spacing:.05em;margin:12px 0 8px;padding:4px 10px;background:var(--brand-l);border-radius:6px;display:inline-block">📅 Post-23 July 2024 (New Rates)</div>
          </div>
          <div class="row2">
            <div class="field">
              <label id="stcg111aLabel">STCG u/s 111A (equity, STT paid)</label>
              <input type="number" id="stcg111a" placeholder="0" min="0"/>
              <p class="hint" id="stcgRateHint">Taxed at 20%</p>
            </div>
            <div class="field">
              <label>STCG — Other (non-equity)</label>
              <input type="number" id="stcgOther" placeholder="0" min="0"/>
              <p class="hint">Taxed at slab rates</p>
            </div>
          </div>
          <div class="row2">
            <div class="field">
              <label id="ltcg112aLabel">LTCG u/s 112A (equity, STT paid)</label>
              <input type="number" id="ltcg112a" placeholder="0" min="0"/>
              <p class="hint" id="ltcgRateHint">12.5% above ₹1.25 lakh exemption</p>
            </div>
            <div class="field">
              <label id="ltcgOtherLabel">LTCG — Other (property, debt etc.)</label>
              <input type="number" id="ltcgOther" placeholder="0" min="0"/>
              <p class="hint" id="ltcgOtherHint">12.5%</p>
            </div>
          </div>

          <div id="bfLossSection" style="margin-top:4px;padding:12px 14px;background:#FFF7ED;border:1px solid #FED7AA;border-radius:10px">
            <div style="font-size:11.5px;font-weight:700;color:#92400E;margin-bottom:10px;display:flex;align-items:center;gap:6px">
              ↩️ Brought Forward Capital Losses (B/F C/F Losses)
              <span style="font-size:10px;font-weight:500;color:#B45309;background:#FEF3C7;padding:2px 7px;border-radius:99px">Set-off u/s 74</span>
            </div>
            <div class="row2">
              <div class="field">
                <label>B/F Short-Term Capital Loss (STCL)</label>
                <input type="number" id="bf_stcl" placeholder="0" min="0"/>
                <p class="hint">Enter as positive. Can be set off against any STCG or LTCG.</p>
              </div>
              <div class="field">
                <label>B/F Long-Term Capital Loss (LTCL)</label>
                <input type="number" id="bf_ltcl" placeholder="0" min="0"/>
                <p class="hint">Enter as positive. Can only be set off against LTCG.</p>
              </div>
            </div>
          </div>

          <div class="section-title">📦 5. Income from Other Sources</div>
          <div class="row2">
            <div class="field">
              <label>Interest / Dividends / Other Income</label>
              <input type="number" id="otherIncome" placeholder="0" min="0"/>
            </div>
            <div class="field">
              <label>Winnings (lottery, games etc.)</label>
              <input type="number" id="winningsIncome" placeholder="0" min="0"/>
              <p class="hint">Taxed at 30% flat</p>
            </div>
          </div>
        </div>

        <!-- ═══ COMPANY ═══ -->
        <div id="inc_company" style="display:none">
          <div class="info-teal" style="margin-bottom:14px">
            <strong>ℹ️ Company Income:</strong> Enter net taxable income computed as per IT Act provisions (after all allowable business deductions, depreciation, etc.).
          </div>

          <div class="section-title">💼 Business / Profession Income</div>
          <div class="field">
            <label>Net Taxable Business Income (₹)</label>
            <input type="number" id="co_businessIncome" placeholder="0"/>
            <p class="hint">Net profit after all IT Act allowable deductions &amp; depreciation</p>
          </div>

          <div class="section-title">📈 Capital Gains</div>
          <div class="row2">
            <div class="field">
              <label>STCG u/s 111A (equity, STT paid)</label>
              <input type="number" id="co_stcg111a" placeholder="0" min="0"/>
            </div>
            <div class="field">
              <label>STCG — Other assets</label>
              <input type="number" id="co_stcgOther" placeholder="0" min="0"/>
            </div>
          </div>
          <div class="row2">
            <div class="field">
              <label>LTCG u/s 112A (equity)</label>
              <input type="number" id="co_ltcg112a" placeholder="0" min="0"/>
            </div>
            <div class="field">
              <label>LTCG — Other assets</label>
              <input type="number" id="co_ltcgOther" placeholder="0" min="0"/>
            </div>
          </div>

          <div class="section-title">📦 Other Sources</div>
          <div class="field">
            <label>Interest / Dividend / Other Income (₹)</label>
            <input type="number" id="co_otherIncome" placeholder="0" min="0"/>
          </div>

          <div class="section-title">⚖️ MAT — Book Profit (Sec 115JB)</div>
          <div class="row2">
            <div class="field">
              <label>Book Profit u/s 115JB (₹)</label>
              <input type="number" id="co_bookProfit" placeholder="0" min="0" oninput="syncMatBookProfit()"/>
              <p class="hint">Net profit per P&amp;L + mandatory add-backs as per Sch VII</p>
            </div>
            <div class="field">
              <label>Turnover / Gross Receipts (₹)</label>
              <input type="number" id="co_turnover" placeholder="0" min="0"/>
              <p class="hint">For reference / threshold checks</p>
            </div>
          </div>
        </div>

        <!-- ═══ FIRM / LLP ═══ -->
        <div id="inc_firm" style="display:none">
          <div style="margin-bottom:14px;padding:10px 14px;background:#F0FDF4;border:1px solid #BBF7D0;border-radius:8px;font-size:11px;color:#065F46">
            <strong>ℹ️ Firm / LLP Income:</strong> Firms are not allowed salary to partners for tax purposes beyond limits. Enter total firm income after all deductions. Remuneration &amp; interest to partners allowed u/s 40(b) already deducted.
          </div>

          <div class="section-title">💼 Business / Profession Income</div>
          <div class="field">
            <label>Net Taxable Business Income (₹)</label>
            <input type="number" id="firm_businessIncome" placeholder="0"/>
            <p class="hint">Firm profit after partner remuneration / interest u/s 40(b)</p>
          </div>

          <div class="section-title">📈 Capital Gains</div>
          <div class="row2">
            <div class="field">
              <label>STCG (equity u/s 111A)</label>
              <input type="number" id="firm_stcg111a" placeholder="0" min="0"/>
            </div>
            <div class="field">
              <label>LTCG (equity u/s 112A)</label>
              <input type="number" id="firm_ltcg112a" placeholder="0" min="0"/>
            </div>
          </div>
          <div class="row2">
            <div class="field">
              <label>STCG — Other</label>
              <input type="number" id="firm_stcgOther" placeholder="0" min="0"/>
            </div>
            <div class="field">
              <label>LTCG — Other</label>
              <input type="number" id="firm_ltcgOther" placeholder="0" min="0"/>
            </div>
          </div>

          <div class="section-title">📦 Other Sources</div>
          <div class="field">
            <label>Interest / Other Income (₹)</label>
            <input type="number" id="firm_otherIncome" placeholder="0" min="0"/>
          </div>

          <div class="section-title">⚖️ AMT — Adjusted Total Income (Sec 115JC)</div>
          <div class="field">
            <label>Adjusted Total Income for AMT (₹)</label>
            <input type="number" id="firm_amtAti" placeholder="0" min="0" oninput="syncAmtAti()"/>
            <p class="hint">GTI + deductions claimed u/s 10AA / 35AD / 80H–80RRB added back</p>
          </div>
        </div>

        <!-- ═══ CO-OPERATIVE SOCIETY ═══ -->
        <div id="inc_coop" style="display:none">
          <div style="margin-bottom:14px;padding:10px 14px;background:#FFF7ED;border:1px solid #FED7AA;border-radius:8px;font-size:11px;color:#92400E">
            <strong>ℹ️ Co-operative Society:</strong> Taxed on slab — 10% up to ₹10K / 20% up to ₹20K / 30% above. Surcharge 12% if income &gt; ₹1 Cr. Cess 4%.
          </div>
          <div class="section-title">💼 Business Income</div>
          <div class="field">
            <label>Net Taxable Income (₹)</label>
            <input type="number" id="coop_businessIncome" placeholder="0"/>
          </div>
          <div class="section-title">📦 Other Sources</div>
          <div class="field">
            <label>Interest / Dividend / Other (₹)</label>
            <input type="number" id="coop_otherIncome" placeholder="0" min="0"/>
          </div>
        </div>

        <!-- ═══ LOCAL AUTHORITY ═══ -->
        <div id="inc_local" style="display:none">
          <div style="margin-bottom:14px;padding:10px 14px;background:#F5F3FF;border:1px solid #DDD6FE;border-radius:8px;font-size:11px;color:#4C1D95">
            <strong>ℹ️ Local Authority:</strong> Flat 30% on total income + 4% cess. No surcharge.
          </div>
          <div class="section-title">💼 Business / Property / Other Income</div>
          <div class="field">
            <label>Net Taxable Income (₹)</label>
            <input type="number" id="local_income" placeholder="0"/>
          </div>
        </div>

      </div>
    </div>

    <!-- ──── DEDUCTIONS (OLD REGIME) ──── -->
    <div class="card" id="deductions-card">
      <div class="card-head">
        <div class="icon">🧾</div>
        <div><h2>Deductions (Chapter VI-A)</h2><p>Applicable in Old Regime only (except 80CCD(2))</p></div>
      </div>
      <div class="card-body">
        <div class="row2">
          <div class="field">
            <label>80C (PPF, LIC, ELSS, etc.)</label>
            <input type="number" id="ded80c" placeholder="0" min="0" max="150000"/>
            <p class="hint">Max ₹1,50,000</p>
          </div>
          <div class="field">
            <label>80CCD(1B) — NPS Extra</label>
            <input type="number" id="ded80ccd1b" placeholder="0" min="0" max="50000"/>
            <p class="hint">Max ₹50,000</p>
          </div>
        </div>
        <div class="row2">
          <div class="field">
            <label>80CCD(2) — Employer NPS</label>
            <input type="number" id="ded80ccd2" placeholder="0" min="0"/>
            <p class="hint">Available in both regimes</p>
          </div>
          <div class="field">
            <label>80D — Medical Insurance</label>
            <input type="number" id="ded80d" placeholder="0" min="0"/>
            <p class="hint">₹25K self + ₹25K/₹50K parents</p>
          </div>
        </div>
        <div class="row2">
          <div class="field">
            <label>80E — Education Loan Interest</label>
            <input type="number" id="ded80e" placeholder="0" min="0"/>
          </div>
          <div class="field">
            <label>80G — Donations</label>
            <input type="number" id="ded80g" placeholder="0" min="0"/>
          </div>
        </div>
        <div class="row2">
          <div class="field">
            <label>80TTA/80TTB — Savings Interest</label>
            <input type="number" id="ded80tta" placeholder="0" min="0"/>
            <p class="hint">₹10K (80TTA) / ₹50K seniors (80TTB)</p>
          </div>
          <div class="field">
            <label>Other Deductions (80DD, 80DDB, etc.)</label>
            <input type="number" id="dedOther" placeholder="0" min="0"/>
          </div>
        </div>
      </div>
    </div>

    <!-- ──── MAT / AMT ──── -->
    <div class="card" id="matAmtCard" style="display:none">
      <div class="card-head">
        <div class="icon">⚖️</div>
        <div><h2 id="matAmtCardTitle">MAT / AMT Computation</h2><p id="matAmtCardSub">Minimum Alternate Tax u/s 115JB / 115JC</p></div>
      </div>
      <div class="card-body">
        <div id="matSection">
          <div class="section-title">📋 MAT u/s 115JB — Companies</div>
          <div class="row2">
            <div class="field">
              <label>Book Profit u/s 115JB (₹)</label>
              <input type="number" id="matBookProfit" placeholder="0" min="0" oninput="computeMatAmt()"/>
              <p class="hint">Net profit per P&amp;L + mandatory add-backs (Sch VII items)</p>
            </div>
            <div class="field">
              <label>MAT Rate</label>
              <select id="matRate" onchange="computeMatAmt()">
                <option value="0.15" selected>15% – Domestic Company (general)</option>
                <option value="0.09">9% – New Mfg Co. u/s 115BAB</option>
                <option value="0.075">7.5% – Co. in IFSC u/s 115A(4)</option>
              </select>
            </div>
          </div>
          <div id="matResult" style="display:none;margin-top:12px;padding:14px;background:#FFFBEB;border:1.5px solid #FDE68A;border-radius:10px">
            <div style="font-size:12px;font-weight:700;color:#92400E;margin-bottom:8px">MAT Computation</div>
            <div id="matResultRows"></div>
          </div>
        </div>
        <div id="amtSection" style="display:none">
          <div class="section-title">📋 AMT u/s 115JC — Firms / LLPs / Individuals / HUF / AOP</div>
          <div class="field">
            <label>Adjusted Total Income (ATI) for AMT (₹)</label>
            <input type="number" id="amtAti" placeholder="0" min="0" oninput="computeMatAmt()"/>
            <p class="hint">GTI + deductions claimed u/s 10AA / 35AD / 80H–80RRB added back (u/s 115JC)</p>
          </div>
          <div id="amtResult" style="display:none;margin-top:12px;padding:14px;background:#FFFBEB;border:1.5px solid #FDE68A;border-radius:10px">
            <div style="font-size:12px;font-weight:700;color:#92400E;margin-bottom:8px">AMT Computation</div>
            <div id="amtResultRows"></div>
          </div>
        </div>
        <div style="margin-top:12px;padding:10px 14px;background:#F0FDF4;border:1px solid #BBF7D0;border-radius:8px;font-size:11px;color:#065F46">
          <strong>📌 Credit:</strong> If normal tax &gt; MAT/AMT, MAT/AMT credit u/s 115JAA/115JD is carried forward for up to 15 years and can be set off in future years when normal tax exceeds MAT/AMT.
        </div>
      </div>
    </div>

    <!-- ──── TDS / TCS / ADVANCE TAX ──── -->
    <div class="card">
      <div class="card-head">
        <div class="icon">🏦</div>
        <div><h2>Tax Already Paid</h2><p>TDS, TCS &amp; Advance Tax</p></div>
      </div>
      <div class="card-body">
        <div class="row3">
          <div class="field">
            <label>TDS (Estimated)</label>
            <input type="number" id="tds" placeholder="0" min="0"/>
          </div>
          <div class="field">
            <label>TCS (Estimated)</label>
            <input type="number" id="tcs" placeholder="0" min="0"/>
          </div>
          <div class="field">
            <label>Advance Tax Paid</label>
            <input type="number" id="advanceTax" placeholder="0" min="0"/>
          </div>
        </div>
      </div>
    </div>

    <!-- ──── RETURN FILING / INTEREST / ITR-U (completed years) ──── -->
    <div class="card" id="filingInputCard" style="display:none">
      <div class="card-head">
        <div class="icon">⏰</div>
        <div><h2>Return Filing, Interest &amp; ITR-U</h2><p>Late fee u/s 234F, interest u/s 234A / 234B / 234C, updated return</p></div>
      </div>
      <div class="card-body">
        <div class="row2">
          <div class="field">
            <label>Return Category</label>
            <select id="rfCategory" onchange="document.getElementById('rfCustomWrap').style.display=this.value==='custom'?'block':'none'">
              <option value="itr12">ITR-1 / ITR-2 (no business income)</option>
              <option value="bus">ITR-3 / ITR-4 — business, no audit</option>
              <option value="audit">Audit case / Company</option>
              <option value="custom">Other — enter due date</option>
            </select>
          </div>
          <div class="field">
            <label>Return Status</label>
            <select id="rfMode" onchange="document.getElementById('rfEarlierWrap').style.display=this.value==='update'?'block':'none'">
              <option value="none">Not filed yet / filing now</option>
              <option value="update">Filed — adding income (ITR-U)</option>
            </select>
          </div>
        </div>
        <div class="field" id="rfCustomWrap" style="display:none">
          <label>Due Date u/s 139(1)</label>
          <input type="date" id="rfCustomDue" style="width:100%;border:1.5px solid var(--border2);border-radius:8px;padding:9px 12px;font-family:inherit;font-size:13px"/>
        </div>
        <div class="field" id="rfEarlierWrap" style="display:none">
          <label>Tax + interest paid with earlier return (₹)</label>
          <input type="number" id="rfEarlier" placeholder="0" min="0"/>
          <p class="hint">Self-assessment tax paid with the original return (excl. TDS / advance tax)</p>
        </div>
        <div class="field">
          <label>Date of Filing (actual or planned)</label>
          <input type="date" id="rfDate" style="width:100%;border:1.5px solid var(--border2);border-radius:8px;padding:9px 12px;font-family:inherit;font-size:13px"/>
          <p class="hint">Defaults to today</p>
        </div>
        <div class="section-title">💳 Advance tax paid — instalment-wise</div>
        <div class="row2">
          <div class="field"><label>Up to 15 June</label><input type="number" id="rfAt1" placeholder="0" min="0"/></div>
          <div class="field"><label>16 June – 15 Sept</label><input type="number" id="rfAt2" placeholder="0" min="0"/></div>
        </div>
        <div class="row2">
          <div class="field"><label>16 Sept – 15 Dec</label><input type="number" id="rfAt3" placeholder="0" min="0"/></div>
          <div class="field"><label>16 Dec – 31 March</label><input type="number" id="rfAt4" placeholder="0" min="0"/></div>
        </div>
        <p class="hint" style="margin:-4px 0 12px">Leave blank to treat "Advance Tax Paid" (below) as paid in the last instalment.</p>
        <div class="row2">
          <div class="field"><label>Self-assessment tax paid (₹)</label><input type="number" id="rfSat" placeholder="0" min="0"/></div>
          <div class="field"><label>Date paid</label><input type="date" id="rfSatDate" style="width:100%;border:1.5px solid var(--border2);border-radius:8px;padding:9px 12px;font-family:inherit;font-size:13px"/></div>
        </div>
        <label style="display:flex;align-items:center;gap:8px;text-transform:none;letter-spacing:0;font-size:12px;color:var(--ink);cursor:pointer;margin-top:4px">
          <input type="checkbox" id="rfPresumptive" style="width:16px;height:16px;accent-color:var(--brand-d)"/> Presumptive income (Sec 44AD / 44ADA) — single instalment by 15 March
        </label>
      </div>
    </div>
    
    <button class="btn-calc" id="calcBtn" onclick="calculateTax(event)">
      <span class="btn-text">🧮 Calculate Tax</span>
      <div class="btn-spinner"></div>
    </button>
    <button class="btn-reset" onclick="resetForm()">↺ Reset All Fields</button>
  </div>

  <!-- RIGHT: Results Section -->
  <div id="result-section">
    <div class="result-panel" id="resultPanel">

      <div class="card" id="singleResult" style="display:none">
        <div class="card-head">
          <div class="icon">📊</div>
          <div><h2 id="resultTitle">Tax Computation</h2><p id="resultSubtitle"></p></div>
        </div>
        <div class="card-body">
          <div id="resultBody"></div>
          <div id="taxChartWrap" style="display:none">
            <h3>Tax Breakdown</h3>
            <div class="donut-container">
              <svg class="donut-svg" width="140" height="140" viewBox="0 0 140 140">
                <circle cx="70" cy="70" r="54" fill="none" stroke="#F3F4F6" stroke-width="22"/>
                <circle id="donut-base" class="donut-segment" cx="70" cy="70" r="54" fill="none" stroke="#2563EB" stroke-width="22" stroke-dasharray="0 339.3" stroke-dashoffset="84.8" stroke-linecap="round"/>
                <circle id="donut-surcharge" class="donut-segment" cx="70" cy="70" r="54" fill="none" stroke="#F59E0B" stroke-width="22" stroke-dasharray="0 339.3" stroke-dashoffset="84.8" stroke-linecap="round"/>
                <circle id="donut-cess" class="donut-segment" cx="70" cy="70" r="54" fill="none" stroke="#10B981" stroke-width="22" stroke-dasharray="0 339.3" stroke-dashoffset="84.8" stroke-linecap="round"/>
                <text x="70" y="65" text-anchor="middle" font-size="10" fill="#6B7280" font-weight="600" font-family="Inter,sans-serif">Total Tax</text>
                <text id="donut-center-val" x="70" y="82" text-anchor="middle" font-size="13" fill="#111827" font-weight="800" font-family="Inter,sans-serif">₹0</text>
              </svg>
              <div class="donut-legend" id="donutLegend"></div>
            </div>
          </div>
          <button class="print-btn" onclick="window.print()">🖨️ Print / Save PDF</button>
        </div>
      </div>

      <div id="compareResult" style="display:none">
        <div class="compare-box">
          <h3>⚖️ Regime Comparison — <span id="compareYearLabel"></span></h3>
          <div class="regime-winner" id="regimeWinner"></div>
          <div class="savings" id="savingsAmt"></div>
          <table class="compare-table">
            <thead><tr><th></th><th>🆕 New Regime</th><th>📜 Old Regime</th></tr></thead>
            <tbody id="compareBody"></tbody>
          </table>
        </div>

        <div id="regimeChartWrap">
          <h3>📊 Visual Comparison</h3>
          <div class="bar-chart" id="regimeBarChart"></div>
        </div>

        <div class="card" style="margin-top:16px">
          <div class="card-head">
            <div class="icon">📊</div>
            <div><h2>New Regime — Detailed</h2></div>
          </div>
          <div class="card-body"><div id="newRegimeDetail"></div></div>
        </div>

        <div class="card" style="margin-top:16px">
          <div class="card-head">
            <div class="icon">📊</div>
            <div><h2>Old Regime — Detailed</h2></div>
          </div>
          <div class="card-body"><div id="oldRegimeDetail"></div></div>
        </div>

        <button class="print-btn" onclick="window.print()">🖨️ Print / Save PDF</button>
      </div>

      <div class="card" style="margin-top:16px" id="slabCard">
        <div class="card-head">
          <div class="icon">📋</div>
          <div><h2>Slab-wise Tax Breakup</h2><p id="slabRegimeLabel"></p></div>
        </div>
        <div class="card-body" id="slabBody"></div>
      </div>

      <div id="zeroTaxCard" style="display:none;margin-top:16px"></div>
      <div id="filingCard" style="display:none;margin-top:16px"></div>
        <strong>⚠ Disclaimer:</strong> This calculator is for estimation purposes only. Actual tax liability may differ
        based on specific exemptions, deductions, and interpretations. Always consult a qualified Chartered Accountant
        for final tax computation. Surcharge marginal relief is indicative. Rebate u/s 87A is only for resident
        individuals and is not allowed against tax on special-rate incomes (capital gains, winnings).
      </div>
      <div class="disclaimer future" id="futureDisclaimer" style="display:none;margin-top:8px">
        <strong>📅 Note:</strong> Rates for this year are subject to any later amendment. Verify with the latest Finance Act before finalising.
      </div>

      <div id="matAmtResultCard" style="display:none;margin-top:16px">
        <div class="card">
          <div class="card-head">
            <div class="icon">⚖️</div>
            <div><h2 id="matAmtResTitle">MAT / AMT Summary</h2><p>Minimum Alternate Tax computation result</p></div>
          </div>
          <div class="card-body" id="matAmtResBody"></div>
        </div>
      </div>

      <div id="advanceTaxCard" style="display:none;margin-top:16px">
        <div class="card">
          <div class="card-head">
            <div class="icon">📅</div>
            <div><h2>Advance Tax Schedule — Tax Year 2026-27</h2><p>Instalment-wise liability u/s 208 &amp; 211</p></div>
          </div>
          <div class="card-body">
            <div class="info-teal" style="margin-bottom:14px">
              <strong>ℹ️ Who must pay?</strong> Every assessee whose estimated tax liability for the year is ₹10,000 or more (after TDS/TCS) must pay advance tax. Senior citizens (60+) with no business income are exempt u/s 207.
            </div>
            <div id="advanceTaxTable"></div>
            <div style="margin-top:14px;padding:10px 14px;background:#FFF7ED;border:1px solid #FED7AA;border-radius:8px;font-size:11px;color:#92400E">
              <strong>⚠️ Interest for default:</strong> u/s 234B — 1% per month on 90% of assessed tax not paid as advance tax. u/s 234C — 1% per month for 3 months on shortfall per instalment (single month for last instalment). u/s 234A — 1% per month on self-assessment tax if return filed late.
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Before calculation: show slab reference -->
    <div id="preCalcInfo">
      <div class="card" id="refSlabCard">
        <div class="card-head">
          <div class="icon">📋</div>
          <div><h2 id="refSlabTitle">New Regime Slab Rates</h2><p id="refSlabSub"></p></div>
        </div>
        <div class="card-body" id="refSlabBody"></div>
      </div>
      <div class="card">
        <div class="card-head">
          <div class="icon">📋</div>
          <div><h2>Old Regime Slab Rates</h2><p>Unchanged across all years</p></div>
        </div>
        <div class="card-body">
          <table class="slab-table">
            <thead><tr><th>Income Slab</th><th style="text-align:right">Rate</th></tr></thead>
            <tbody>
              <tr><td>Up to ₹2,50,000</td><td class="amt">Nil</td></tr>
              <tr><td>₹2,50,001 – ₹5,00,000</td><td class="amt">5%</td></tr>
              <tr><td>₹5,00,001 – ₹10,00,000</td><td class="amt">20%</td></tr>
              <tr><td>Above ₹10,00,000</td><td class="amt">30%</td></tr>
            </tbody>
          </table>
          <p class="hint" style="margin-top:10px">Senior citizens (60-80): exempt up to ₹3L. Super seniors (80+): exempt up to ₹5L. Rebate u/s 87A (resident individuals): total income up to ₹5L → max ₹12,500.</p>
        </div>
      </div>
      <div class="card">
        <div class="card-head">
          <div class="icon">📋</div>
          <div><h2>Special Rate Incomes</h2><p id="refSpecialSub"></p></div>
        </div>
        <div class="card-body" id="refSpecialBody"></div>
      </div>
    </div>
  </div>
</div>
</div>

""" + TOOL_FOOTER + r"""
<div class="toast" id="toast"></div>

<script>
/* ═══════════════════════════════════════════════════════════════════════
   INCOME TAX CALCULATOR — Multi-Year Engine
   PY 2023-24 | PY 2024-25 | PY 2025-26 | Tax Year 2026-27 (IT Act 2025)
   ═══════════════════════════════════════════════════════════════════════ */

let currentRegime = 'new';
let currentYear = '2026-27';

/* ── ASSESSEE TYPE CONFIGURATION ──────────────────────────────────── */
const ASSESSEE_CFG = {
  individual_below60:    { label:'Individual – Below 60', group:'individual', age:'below60', canAmt:true },
  individual_senior:     { label:'Individual – Senior Citizen (60–80)', group:'individual', age:'senior', canAmt:true },
  individual_supersenior:{ label:'Individual – Super Senior (80+)', group:'individual', age:'supersenior', canAmt:true },
  individual_nri:        { label:'Individual – NRI', group:'individual', age:'below60', isNRI:true, canAmt:true },
  huf:                   { label:'HUF', group:'individual', age:'below60', canAmt:true },
  firm:                  { label:'Firm / LLP', group:'firm', flatRate:0.30, surchargeThreshold:1e7, surchargeRate:0.12, canAmt:true },
  company_domestic:      { label:'Domestic Company', group:'company', flatRate:0.22, surchargeThreshold:1e7, surchargeRateLow:0.07, surchargeRateHigh:0.12, canMat:true },
  company_foreign:       { label:'Foreign Company', group:'company', flatRate:0.40, surchargeRateLow:0.02, surchargeRateHigh:0.05, surchargeThreshold:1e7, canMat:true },
  company_mfg_new:       { label:'New Mfg Co. u/s 115BAB', group:'company', flatRate:0.15, surchargeRate:0.10, matRate:0.09, canMat:true },
  company_small:         { label:'Domestic Co. ≤₹400Cr (Sec 115BA)', group:'company', flatRate:0.25, surchargeRateLow:0.07, surchargeRateHigh:0.12, surchargeThreshold:1e7, canMat:true },
  aop_boi:               { label:'AOP / BOI', group:'individual', age:'below60', canAmt:true },
  cooperative:           { label:'Co-operative Society', group:'coop', canAmt:true },
  trust_aop:             { label:'Trust / AOP (Registered)', group:'individual', age:'below60', canAmt:true },
  local_authority:       { label:'Local Authority', group:'local', flatRate:0.30, canAmt:false },
  artificial_person:     { label:'Artificial Juridical Person', group:'individual', age:'below60', canAmt:true },
};

function getAssesseeCfg() {
  const t = document.getElementById('assesseeType').value;
  return ASSESSEE_CFG[t] || ASSESSEE_CFG['individual_below60'];
}

/* ── Assessee button selector ─────────────────────────────────────── */
function selectAssessee(btn, val) {
  document.querySelectorAll('.at-btn').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');
  document.getElementById('assesseeType').value = val;
  onAssesseeTypeChange();
}

function onAssesseeTypeChange() {
  const t = document.getElementById('assesseeType').value;
  const ac = ASSESSEE_CFG[t];

  const isInd  = ac.group === 'individual';
  const isCo   = ac.group === 'company';
  const isFirm = ac.group === 'firm';
  const isCoop = ac.group === 'coop';
  const isLocal= ac.group === 'local';

  document.getElementById('inc_individual').style.display = (isInd) ? 'block' : 'none';
  document.getElementById('inc_company').style.display    = isCo   ? 'block' : 'none';
  document.getElementById('inc_firm').style.display       = isFirm ? 'block' : 'none';
  document.getElementById('inc_coop').style.display       = isCoop ? 'block' : 'none';
  document.getElementById('inc_local').style.display      = isLocal? 'block' : 'none';

  const subMap = {
    individual:'All 5 Heads of Income', huf:'All 5 Heads of Income',
    firm:'Business, Capital Gains & Other Sources',
    company_domestic:'Business, Capital Gains & MAT',
    company_foreign:'Business, Capital Gains & MAT',
    company_mfg_new:'Business, Capital Gains & MAT',
    company_small:'Business, Capital Gains & MAT',
    aop_boi:'All applicable Heads of Income',
    cooperative:'Business & Other Sources',
    trust_aop:'All applicable Heads of Income',
    local_authority:'Net Taxable Income',
    artificial_person:'All 5 Heads of Income',
  };
  document.getElementById('incomeCardSub').textContent = subMap[t] || 'Gross Total Income computation';

  const ageBadge = document.getElementById('ageBadge');
  if (ageBadge) {
    const ageMap = {
      individual_below60:'Below 60 years', individual_senior:'Senior Citizen (60–80)',
      individual_supersenior:'Super Senior Citizen (80+)', individual_nri:'Non-Resident (NRI)', huf:'HUF',
      aop_boi:'AOP / BOI', trust_aop:'Trust', artificial_person:'Juridical Person',
    };
    ageBadge.textContent = ageMap[t] || '';
  }

  document.getElementById('individualFields').style.display  = isInd  ? 'block' : 'none';
  document.getElementById('companyFields').style.display     = isCo   ? 'block' : 'none';
  document.getElementById('firmFields').style.display        = isFirm ? 'block' : 'none';
  document.getElementById('aopFields').style.display         = (isCoop || isLocal) ? 'block' : 'none';

  const regimeToggle = document.querySelector('.regime-toggle');
  if (isCo || isFirm || isLocal) {
    regimeToggle.style.display = 'none';
    currentRegime = 'new';
  } else {
    regimeToggle.style.display = 'flex';
  }

  const dc = document.getElementById('deductions-card');
  if (isCo || isFirm || isCoop || isLocal) {
    dc.style.display = 'none';
  } else {
    dc.style.display = 'block';
    dc.style.opacity = currentRegime === 'new' ? '0.4' : '1';
    dc.style.pointerEvents = currentRegime === 'new' ? 'none' : 'auto';
  }

  const bfLossEl = document.getElementById('bfLossSection');
  if (bfLossEl) bfLossEl.style.display = (isInd) ? 'block' : 'none';

  const matCard = document.getElementById('matAmtCard');
  if (ac.canMat) {
    matCard.style.display = 'block';
    document.getElementById('matSection').style.display = 'block';
    document.getElementById('amtSection').style.display = 'none';
    document.getElementById('matAmtCardTitle').textContent = 'MAT Computation';
    document.getElementById('matAmtCardSub').textContent = 'Minimum Alternate Tax u/s 115JB';
    const mr = document.getElementById('matRate');
    if (t === 'company_mfg_new') mr.value = '0.09';
    else mr.value = '0.15';
  } else if (ac.canAmt && (isFirm || isCoop)) {
    matCard.style.display = 'block';
    document.getElementById('matSection').style.display = 'none';
    document.getElementById('amtSection').style.display = 'block';
    document.getElementById('matAmtCardTitle').textContent = 'AMT Computation';
    document.getElementById('matAmtCardSub').textContent = 'Alternate Minimum Tax u/s 115JC';
  } else {
    matCard.style.display = 'none';
  }

  if (ac.isNRI) {
    const rs = document.getElementById('residentialStatus');
    if (rs) rs.value = 'nri';
  }

  computeMatAmt();
}

/* ── YEAR-SPECIFIC TAX CONFIGURATIONS ─────────────────────────────── */
const YEAR_CONFIG = {
  '2023-24': {
    label: 'PY 2023-24 (AY 2024-25)',
    ayLabel: 'AY 2024-25',
    isFuture: false,
    stdDeduction: 50000,
    newSlabs: [
      { upto: 300000,  rate: 0 },
      { upto: 600000,  rate: 0.05 },
      { upto: 900000,  rate: 0.10 },
      { upto: 1200000, rate: 0.15 },
      { upto: 1500000, rate: 0.20 },
      { upto: Infinity, rate: 0.30 },
    ],
    rebateNew: { limit: 700000, max: 25000 },
    rebateOld: { limit: 500000, max: 12500 },
    stcg111aRate: 0.15,
    ltcg112aRate: 0.10,
    ltcg112aExempt: 100000,
    ltcgOtherRate: 0.20,
    ltcgOtherLabel: '20% (with indexation)',
    maxSurchargeNew: 0.25,
  },
  '2024-25': {
    label: 'PY 2024-25 (AY 2025-26)',
    ayLabel: 'AY 2025-26',
    isFuture: false,
    stdDeduction: 75000,
    hasTransitional: true,
    newSlabs: [
      { upto: 300000,  rate: 0 },
      { upto: 700000,  rate: 0.05 },
      { upto: 1000000, rate: 0.10 },
      { upto: 1200000, rate: 0.15 },
      { upto: 1500000, rate: 0.20 },
      { upto: Infinity, rate: 0.30 },
    ],
    rebateNew: { limit: 700000, max: 25000 },
    rebateOld: { limit: 500000, max: 12500 },
    stcg111aRate: 0.20,
    ltcg112aRate: 0.125,
    ltcg112aExempt: 125000,
    ltcgOtherRate: 0.125,
    ltcgOtherLabel: '12.5% (post July 2024)',
    stcg111aRateOld: 0.15,
    ltcg112aRateOld: 0.10,
    ltcg112aExemptOld: 100000,
    ltcgOtherRateOld: 0.20,
    ltcgOtherLabelOld: '20% with indexation (pre July 2024)',
    maxSurchargeNew: 0.25,
  },
  '2025-26': {
    label: 'PY 2025-26 (AY 2026-27)',
    ayLabel: 'AY 2026-27',
    isFuture: false,
    stdDeduction: 75000,
    newSlabs: [
      { upto: 400000,  rate: 0 },
      { upto: 800000,  rate: 0.05 },
      { upto: 1200000, rate: 0.10 },
      { upto: 1600000, rate: 0.15 },
      { upto: 2000000, rate: 0.20 },
      { upto: 2400000, rate: 0.25 },
      { upto: Infinity, rate: 0.30 },
    ],
    rebateNew: { limit: 1200000, max: 60000 },
    rebateOld: { limit: 500000, max: 12500 },
    stcg111aRate: 0.20,
    ltcg112aRate: 0.125,
    ltcg112aExempt: 125000,
    ltcgOtherRate: 0.125,
    ltcgOtherLabel: '12.5%',
    maxSurchargeNew: 0.25,
  },
  '2026-27': {
    label: 'Tax Year 2026-27',
    ayLabel: 'Tax Year 2026-27',
    isFuture: false,
    showNote: true,
    stdDeduction: 75000,
    newSlabs: [
      { upto: 400000,  rate: 0 },
      { upto: 800000,  rate: 0.05 },
      { upto: 1200000, rate: 0.10 },
      { upto: 1600000, rate: 0.15 },
      { upto: 2000000, rate: 0.20 },
      { upto: 2400000, rate: 0.25 },
      { upto: Infinity, rate: 0.30 },
    ],
    rebateNew: { limit: 1200000, max: 60000 },
    rebateOld: { limit: 500000, max: 12500 },
    stcg111aRate: 0.20,
    ltcg112aRate: 0.125,
    ltcg112aExempt: 125000,
    ltcgOtherRate: 0.125,
    ltcgOtherLabel: '12.5%',
    maxSurchargeNew: 0.25,
  },
};

/* ── OLD REGIME SLABS ─────────────────────────────────────────────── */
const OLD_SLABS_BELOW60 = [
  { upto: 250000,  rate: 0 },
  { upto: 500000,  rate: 0.05 },
  { upto: 1000000, rate: 0.20 },
  { upto: Infinity, rate: 0.30 },
];
const OLD_SLABS_SENIOR = [
  { upto: 300000,  rate: 0 },
  { upto: 500000,  rate: 0.05 },
  { upto: 1000000, rate: 0.20 },
  { upto: Infinity, rate: 0.30 },
];
const OLD_SLABS_SUPERSENIOR = [
  { upto: 500000,  rate: 0 },
  { upto: 1000000, rate: 0.20 },
  { upto: Infinity, rate: 0.30 },
];
const COOP_SLABS = [
  { upto: 10000,  rate: 0.10 },
  { upto: 20000,  rate: 0.20 },
  { upto: Infinity, rate: 0.30 },
];

function getOldSlabs() {
  const ac = getAssesseeCfg();
  if (ac.group === 'coop') return COOP_SLABS;
  const age = ac.age || 'below60';
  if (age === 'supersenior') return OLD_SLABS_SUPERSENIOR;
  if (age === 'senior') return OLD_SLABS_SENIOR;
  return OLD_SLABS_BELOW60;
}

function cfg() { return YEAR_CONFIG[currentYear]; }

/* ── UI: Year selection ───────────────────────────────────────────── */
function setYear(yr) {
  currentYear = yr;
  document.querySelectorAll('.year-pill').forEach(b => b.classList.remove('active'));
  event.currentTarget.classList.add('active');

  const c = cfg();
  document.getElementById('stdDeduction').value = c.stdDeduction;
  document.getElementById('stdDedHint').textContent =
    c.stdDeduction === 50000 ? '₹50,000 for PY 2023-24' : '₹75,000 for PY 2024-25 onwards';

  const isTrans = c.hasTransitional || false;
  document.getElementById('transitionalNotice').style.display = isTrans ? 'block' : 'none';
  document.getElementById('preJulyFields').style.display = isTrans ? 'block' : 'none';

  if (isTrans) {
    document.getElementById('stcg111aLabel').textContent = 'STCG 111A — Post-July (equity) @ 20%';
    document.getElementById('ltcg112aLabel').textContent = 'LTCG 112A — Post-July (equity) @ 12.5%';
    document.getElementById('ltcgOtherLabel').textContent = 'LTCG Other — Post-July @ 12.5%';
  } else {
    document.getElementById('stcg111aLabel').textContent = 'STCG u/s 111A (equity, STT paid)';
    document.getElementById('ltcg112aLabel').textContent = 'LTCG u/s 112A (equity, STT paid)';
    document.getElementById('ltcgOtherLabel').textContent = 'LTCG — Other (property, debt etc.)';
  }

  document.getElementById('stcgRateHint').textContent =
    'Taxed at ' + (c.stcg111aRate * 100) + '%' + (isTrans ? ' (post 23 July 2024)' : '');
  document.getElementById('ltcgRateHint').textContent =
    (c.ltcg112aRate * 100) + '% above ₹' + (c.ltcg112aExempt / 100000).toFixed(2).replace('.00','') + ' lakh exemption';
  document.getElementById('ltcgOtherHint').textContent = c.ltcgOtherLabel;

  document.getElementById('filingInputCard').style.display = (yr === '2026-27') ? 'none' : 'block';

  if (!isTrans) {
    ['stcg111aPreJuly','ltcg112aPreJuly','ltcgOtherPreJuly'].forEach(id => {
      const el = document.getElementById(id);
      if (el) el.value = '';
    });
  }

  updateRefSlabs();
  document.getElementById('resultPanel').classList.remove('show');
  document.getElementById('preCalcInfo').style.display = 'block';
  document.getElementById('advanceTaxCard').style.display = 'none';
  document.getElementById('matAmtResultCard').style.display = 'none';
}

function setRegime(r) {
  currentRegime = r;
  document.querySelectorAll('.regime-btn').forEach(b => b.classList.remove('active'));
  document.getElementById('btn-' + r).classList.add('active');
  const dc = document.getElementById('deductions-card');
  if (r === 'new') { dc.style.opacity = '0.4'; dc.style.pointerEvents = 'none'; }
  else { dc.style.opacity = '1'; dc.style.pointerEvents = 'auto'; }
}

function updateRefSlabs() {
  const c = cfg();
  const slabs = c.newSlabs;
  document.getElementById('refSlabTitle').textContent = 'New Regime Slab Rates';
  document.getElementById('refSlabSub').textContent = c.label + (c.isFuture ? ' (Estimated)' : '');
  let h = '<table class="slab-table"><thead><tr><th>Income Slab</th><th style="text-align:right">Rate</th></tr></thead><tbody>';
  let prev = 0;
  for (const s of slabs) {
    const from = '₹' + prev.toLocaleString('en-IN');
    const to = s.upto === Infinity ? '& above' : '₹' + s.upto.toLocaleString('en-IN');
    const label = s.upto === Infinity ? 'Above ' + from : from + ' – ' + to;
    h += '<tr><td>' + (prev === 0 ? 'Up to ' + to : label) + '</td><td class="amt">' + (s.rate === 0 ? 'Nil' : (s.rate*100)+'%') + '</td></tr>';
    prev = s.upto;
  }
  h += '</tbody></table>';
  const rebateInfo = 'Rebate u/s 87A (resident individuals): total income up to ₹' + (c.rebateNew.limit/100000) + ' lakh → zero tax (max rebate ₹' + c.rebateNew.max.toLocaleString('en-IN') + '), with marginal relief just above the limit.';
  h += '<p class="hint" style="margin-top:10px">' + rebateInfo + ' Standard deduction ₹' + c.stdDeduction.toLocaleString('en-IN') + ' for salaried.</p>';
  document.getElementById('refSlabBody').innerHTML = h;

  document.getElementById('refSpecialSub').textContent = c.label;
  let sp = '<table class="slab-table"><thead><tr><th>Type</th><th style="text-align:right">Rate</th></tr></thead><tbody>';
  sp += '<tr><td>STCG u/s 111A (equity, STT paid)</td><td class="amt">' + (c.stcg111aRate*100) + '%</td></tr>';
  sp += '<tr><td>LTCG u/s 112A (equity) above ₹' + (c.ltcg112aExempt/100000).toFixed(2).replace('.00','') + 'L</td><td class="amt">' + (c.ltcg112aRate*100) + '%</td></tr>';
  sp += '<tr><td>LTCG — Other assets</td><td class="amt">' + c.ltcgOtherLabel + '</td></tr>';
  sp += '<tr><td>Winnings (lottery, games, etc.)</td><td class="amt">30%</td></tr>';
  sp += '</tbody></table>';
  sp += '<p class="hint" style="margin-top:10px">Health &amp; Education Cess @ 4% on tax + surcharge. Max surcharge under new regime: 25%.</p>';
  document.getElementById('refSpecialBody').innerHTML = sp;
}

function syncMatBookProfit() {
  const v = document.getElementById('co_bookProfit').value;
  const el = document.getElementById('matBookProfit');
  if (el) el.value = v;
  computeMatAmt();
}
function syncAmtAti() {
  const v = document.getElementById('firm_amtAti').value;
  const el = document.getElementById('amtAti');
  if (el) el.value = v;
  computeMatAmt();
}

/* helper: read value by id safely */
function v(id) { return parseFloat(document.getElementById(id).value) || 0; }
function fmt(n) {
  if (n < 0) return '-₹' + Math.abs(Math.round(n)).toLocaleString('en-IN');
  return '₹' + Math.round(n).toLocaleString('en-IN');
}

/* ── Slab-based tax ───────────────────────────────────────────────── */
function calcSlabTax(taxableIncome, slabs) {
  let tax = 0, prev = 0;
  const breakup = [];
  for (const slab of slabs) {
    if (taxableIncome <= prev) break;
    const chunk = Math.min(taxableIncome, slab.upto) - prev;
    const t = chunk * slab.rate;
    breakup.push({ from: prev, to: Math.min(taxableIncome, slab.upto), rate: slab.rate, amount: chunk, tax: t });
    tax += t;
    prev = slab.upto;
  }
  return { tax, breakup };
}

/* ── Surcharge ────────────────────────────────────────────────────── */
function calcSurcharge(tax, totalIncome, isNewRegime) {
  if (totalIncome <= 5000000) return 0;
  let rate = 0;
  const maxNew = cfg().maxSurchargeNew;
  if (isNewRegime) {
    if (totalIncome <= 10000000) rate = 0.10;
    else if (totalIncome <= 20000000) rate = 0.15;
    else rate = maxNew;
  } else {
    if (totalIncome <= 10000000) rate = 0.10;
    else if (totalIncome <= 20000000) rate = 0.15;
    else if (totalIncome <= 50000000) rate = 0.25;
    else rate = 0.37;
  }
  return tax * rate;
}

function calcMarginalRelief(normalTax, specialTax, totalIncome, surcharge, slabs, isNew, normalTaxable) {
  const specialIncomeGross = totalIncome - (normalTaxable !== undefined ? normalTaxable : 0);
  const lowerRates = {5000000: 0, 10000000: 0.10, 20000000: 0.15, 50000000: 0.25};
  const thresholds  = [5000000, 10000000, 20000000, 50000000];
  const totalBaseTax        = normalTax + specialTax;
  const totalWithSurcharge  = totalBaseTax + surcharge;
  let relief      = 0;
  let reliefDetail = { applies: false, threshold: 0, taxAtTh: 0, surchargeAtTh: 0, excess: 0, maxAllowed: 0, actualWithSurcharge: 0 };
  for (const th of thresholds) {
    if (totalIncome <= th) break;
    const excess       = totalIncome - th;
    const lowerRate    = lowerRates[th] || 0;
    const normalAtTh   = Math.max(0, th - specialIncomeGross);
    const taxAtThNormal  = calcSlabTax(normalAtTh, slabs).tax;
    const taxAtTh        = taxAtThNormal + specialTax;
    const surchargeAtTh  = taxAtTh * lowerRate;
    const maxAllowed     = taxAtTh + surchargeAtTh + excess;
    if (totalWithSurcharge > maxAllowed) {
      const r = totalWithSurcharge - maxAllowed;
      if (r > relief) {
        relief       = r;
        reliefDetail = { applies: true, threshold: th, taxAtTh, surchargeAtTh, excess, maxAllowed, actualWithSurcharge: totalWithSurcharge };
      }
    }
  }
  return { relief: Math.max(0, relief), detail: reliefDetail };
}

function calcSurchargeCapped(tax, totalIncome) {
  if (totalIncome <= 5000000) return 0;
  let rate = Math.min(0.15, totalIncome > 10000000 ? 0.15 : 0.10);
  return tax * rate;
}

/* ── Company / Firm tax computation ───────────────────────────────── */
function computeForCompanyFirm(ac, totalIncome) {
  const flatRate = ac.flatRate;
  let baseTax = totalIncome * flatRate;
  let surcharge = 0;
  if (ac.group === 'company') {
    const low = ac.surchargeRateLow || 0;
    const high = ac.surchargeRateHigh || 0;
    const th = ac.surchargeThreshold || 1e7;
    if (totalIncome > th) surcharge = baseTax * high;
    else if (totalIncome > 1e7) surcharge = baseTax * low;
    else surcharge = baseTax * low;
  } else if (ac.group === 'firm') {
    if (totalIncome > 1e7) surcharge = baseTax * (ac.surchargeRate || 0.12);
  }
  const cess = (baseTax + surcharge) * 0.04;
  const totalTax = baseTax + surcharge + cess;
  return { baseTax, surcharge, cess, totalTax, flatRate };
}

/* ── MAT / AMT Computation ────────────────────────────────────────── */
function computeMatAmt() {
  const t = document.getElementById('assesseeType').value;
  const ac = ASSESSEE_CFG[t];
  if (!ac) return;

  if (ac.canMat) {
    const bookProfit = parseFloat(document.getElementById('matBookProfit').value) || 0;
    if (!bookProfit) { document.getElementById('matResult').style.display='none'; return; }
    const matRate = parseFloat(document.getElementById('matRate').value) || 0.15;
    const matBase = bookProfit * matRate;
    let surcharge = 0;
    if (ac.surchargeRateLow) surcharge = matBase * (bookProfit > 1e7 ? (ac.surchargeRateHigh||0) : (ac.surchargeRateLow||0));
    const matCess = (matBase + surcharge) * 0.04;
    const matTotal = matBase + surcharge + matCess;
    let h = '';
    h += `<div class="mat-row"><span class="ml">Book Profit u/s 115JB</span><span class="mv">${fmt(bookProfit)}</span></div>`;
    h += `<div class="mat-row"><span class="ml">MAT Rate</span><span class="mv">${(matRate*100).toFixed(1)}%</span></div>`;
    h += `<div class="mat-row"><span class="ml">MAT (before surcharge/cess)</span><span class="mv">${fmt(matBase)}</span></div>`;
    if (surcharge) h += `<div class="mat-row"><span class="ml">Surcharge</span><span class="mv">${fmt(surcharge)}</span></div>`;
    h += `<div class="mat-row"><span class="ml">Cess @ 4%</span><span class="mv">${fmt(matCess)}</span></div>`;
    h += `<div class="mat-row mt"><span class="ml">Total MAT Payable</span><span class="mv">${fmt(matTotal)}</span></div>`;
    h += `<p style="font-size:11px;margin-top:8px;color:#78350F">Tax payable = <strong>MAX(Normal Tax, MAT)</strong>. If MAT &gt; Normal Tax, excess = MAT Credit u/s 115JAA (carry fwd 15 yrs).</p>`;
    document.getElementById('matResultRows').innerHTML = h;
    document.getElementById('matResult').style.display = 'block';

  } else if (ac.canAmt && document.getElementById('amtSection').style.display !== 'none') {
    const ati = parseFloat(document.getElementById('amtAti').value) || 0;
    if (!ati) { document.getElementById('amtResult').style.display='none'; return; }
    const amtBase = ati * 0.185;
    let surcharge = 0;
    if (ac.group === 'firm' && ati > 1e7) surcharge = amtBase * 0.12;
    const amtCess = (amtBase + surcharge) * 0.04;
    const amtTotal = amtBase + surcharge + amtCess;
    let h = '';
    h += `<div class="mat-row"><span class="ml">Adjusted Total Income (ATI)</span><span class="mv">${fmt(ati)}</span></div>`;
    h += `<div class="mat-row"><span class="ml">AMT Rate</span><span class="mv">18.5%</span></div>`;
    h += `<div class="mat-row"><span class="ml">AMT (before surcharge/cess)</span><span class="mv">${fmt(amtBase)}</span></div>`;
    if (surcharge) h += `<div class="mat-row"><span class="ml">Surcharge</span><span class="mv">${fmt(surcharge)}</span></div>`;
    h += `<div class="mat-row"><span class="ml">Cess @ 4%</span><span class="mv">${fmt(amtCess)}</span></div>`;
    h += `<div class="mat-row mt"><span class="ml">Total AMT Payable</span><span class="mv">${fmt(amtTotal)}</span></div>`;
    h += `<p style="font-size:11px;margin-top:8px;color:#78350F">Tax payable = <strong>MAX(Normal Tax, AMT)</strong>. If AMT &gt; Normal Tax, excess = AMT Credit u/s 115JD (carry fwd 15 yrs).</p>`;
    document.getElementById('amtResultRows').innerHTML = h;
    document.getElementById('amtResult').style.display = 'block';
  }
}

/* ── Advance Tax Schedule ─────────────────────────────────────────── */
function renderAdvanceTaxSchedule(totalTax, tdsPaid, tcsPaid) {
  if (currentYear !== '2026-27') {
    document.getElementById('advanceTaxCard').style.display = 'none';
    return;
  }
  const netLiability = Math.max(0, totalTax - tdsPaid - tcsPaid);
  if (netLiability < 10000) {
    document.getElementById('advanceTaxCard').style.display = 'none';
    return;
  }

  const today = new Date();
  const instalments = [
    { due: new Date('2026-06-15'), cumPct: 15,  pct: 15,  label: '1st Instalment' },
    { due: new Date('2026-09-15'), cumPct: 45,  pct: 30,  label: '2nd Instalment' },
    { due: new Date('2026-12-15'), cumPct: 75,  pct: 30,  label: '3rd Instalment' },
    { due: new Date('2027-03-15'), cumPct: 100, pct: 25,  label: '4th Instalment' },
  ];

  let h = `<div style="margin-bottom:12px;padding:10px 14px;background:#F0FDF4;border:1px solid #BBF7D0;border-radius:8px;font-size:11px;color:#065F46">
    <strong>💡 Total Tax Liability (after TDS/TCS):</strong> ${fmt(netLiability)} — Advance Tax required (≥ ₹10,000)
  </div>`;

  h += `<table class="at-table">
    <thead>
      <tr>
        <th>Instalment</th>
        <th style="text-align:center">% of Tax</th>
        <th>Due Date</th>
        <th style="text-align:right">Amount Due</th>
        <th style="text-align:right">Cumulative</th>
      </tr>
    </thead>
    <tbody>`;

  instalments.forEach((inst, idx) => {
    const amt = Math.round(netLiability * inst.pct / 100);
    const cumAmt = Math.round(netLiability * inst.cumPct / 100);
    const isPast = today > inst.due;
    const isNext = !isPast && (idx === 0 || today > instalments[idx-1].due);
    const rowClass = isPast ? 'overdue' : (isNext ? 'upcoming' : '');
    const statusBadge = isPast
      ? '<span style="font-size:10px;background:#FEE2E2;color:#B91C1C;padding:2px 7px;border-radius:10px;margin-left:6px;font-weight:700">Due</span>'
      : (isNext ? '<span style="font-size:10px;background:#FEF3C7;color:#92400E;padding:2px 7px;border-radius:10px;margin-left:6px;font-weight:700">Next</span>' : '');
    const dueDateStr = inst.due.toLocaleDateString('en-IN', { day:'numeric', month:'short', year:'numeric' });
    h += `<tr class="${rowClass}">
      <td><strong>${inst.label}</strong>${statusBadge}</td>
      <td class="pct">${inst.pct}%</td>
      <td class="due">${dueDateStr}</td>
      <td class="amt-cell">${fmt(amt)}</td>
      <td class="amt-cell"><span class="cumul">Cumul: </span>${fmt(cumAmt)}</td>
    </tr>`;
  });

  h += `</tbody>
    <tfoot>
      <tr style="background:var(--brand-l);font-weight:800">
        <td colspan="3" style="padding:10px;font-size:12px">Total Advance Tax</td>
        <td></td>
        <td class="amt-cell" style="color:var(--brand-d);font-size:13px">${fmt(netLiability)}</td>
      </tr>
    </tfoot>
  </table>`;

  h += `<div style="margin-top:12px;font-size:11px;color:var(--muted);line-height:1.7">
    <strong>📌 Notes:</strong>
    <ul style="margin:6px 0 0 16px;padding:0">
      <li>Instalments calculated on <em>estimated</em> total income for Tax Year 2026-27.</li>
      <li>Assessees under presumptive taxation (old Sec 44AD / 44ADA) may pay <strong>entire advance tax by 15 March 2027</strong> (single instalment).</li>
      <li>Senior citizens (60+) with <em>no</em> business income are <strong>exempt</strong> from advance tax.</li>
      <li>If advance tax paid &lt; 90% of assessed tax → interest @ 1%/month on shortfall.</li>
      <li>Shortfall in each instalment → interest @ 1%/month for 3 months (1 month for last instalment).</li>
    </ul>
  </div>`;

  document.getElementById('advanceTaxTable').innerHTML = h;
  document.getElementById('advanceTaxCard').style.display = 'block';
}

/* ── Main Computation ─────────────────────────────────────────────── */
function computeForRegime(isNew) {
  const c = cfg();
  const ac = getAssesseeCfg();
  const t = document.getElementById('assesseeType').value;
  const name = document.getElementById('assesseeName').value.trim();
  const isResident = (ac.isNRI || (document.getElementById('residentialStatus') && document.getElementById('residentialStatus').value === 'nri')) ? false : true;

  const isCo   = ac.group === 'company';
  const isFirm = ac.group === 'firm';
  const isCoop = ac.group === 'coop';
  const isLocal= ac.group === 'local';
  const isInd  = ac.group === 'individual';

  let grossSalary=0, exemptAllow=0, stdDed=0, salaryIncome=0;
  let houseRaw=0, loanInt=0, houseIncome=0, houseLossCapped=0;
  let businessIncome=0;
  let stcg111a=0, stcgOther=0, ltcg112a=0, ltcgOther=0;
  let stcg111aPreJuly=0, ltcg112aPreJuly=0, ltcgOtherPreJuly=0;
  let ltcg112aPreJulyExemptAmt=0;
  let otherIncome=0, winnings=0;
  let bf_stcl=0, bf_ltcl=0;

  if (isInd) {
    grossSalary  = v('grossSalary');
    exemptAllow  = isNew ? 0 : v('exemptAllow');
    stdDed       = isNew ? v('stdDeduction') : Math.min(v('stdDeduction'), 50000);
    salaryIncome = Math.max(0, grossSalary - exemptAllow - stdDed);
    houseRaw     = v('houseIncome');
    loanInt      = v('homeLoanInterest');
    houseIncome  = houseRaw - loanInt;
    houseLossCapped = Math.max(Math.min(0, houseIncome), -200000);
    businessIncome= v('businessIncome');
    stcg111a     = v('stcg111a');
    stcgOther    = v('stcgOther');
    ltcg112a     = v('ltcg112a');
    ltcgOther    = v('ltcgOther');
    const isTrans= c.hasTransitional || false;
    if (isTrans) {
      stcg111aPreJuly = v('stcg111aPreJuly');
      ltcg112aPreJuly = v('ltcg112aPreJuly');
      ltcgOtherPreJuly= v('ltcgOtherPreJuly');
      ltcg112aPreJulyExemptAmt = Math.min(ltcg112aPreJuly, c.ltcg112aExemptOld||100000);
    }
    otherIncome  = v('otherIncome');
    winnings     = v('winningsIncome');
    bf_stcl      = Math.max(0, v('bf_stcl'));
    bf_ltcl      = Math.max(0, v('bf_ltcl'));

  } else if (isCo) {
    businessIncome= v('co_businessIncome');
    stcg111a     = v('co_stcg111a');
    stcgOther    = v('co_stcgOther');
    ltcg112a     = v('co_ltcg112a');
    ltcgOther    = v('co_ltcgOther');
    otherIncome  = v('co_otherIncome');
    const bp = v('co_bookProfit');
    const matEl = document.getElementById('matBookProfit');
    if (matEl && bp) matEl.value = bp;

  } else if (isFirm) {
    businessIncome= v('firm_businessIncome');
    stcg111a     = v('firm_stcg111a');
    stcgOther    = v('firm_stcgOther');
    ltcg112a     = v('firm_ltcg112a');
    ltcgOther    = v('firm_ltcgOther');
    otherIncome  = v('firm_otherIncome');
    const ati = v('firm_amtAti');
    const amtEl = document.getElementById('amtAti');
    if (amtEl && ati) amtEl.value = ati;

  } else if (isCoop) {
    businessIncome= v('coop_businessIncome');
    otherIncome  = v('coop_otherIncome');

  } else if (isLocal) {
    businessIncome= v('local_income');
  }

  const isTrans = c.hasTransitional || false;

  const normalIncome = salaryIncome + Math.max(0, houseIncome) + businessIncome + stcgOther + otherIncome;
  const normalAfterLoss = Math.max(0, normalIncome + houseLossCapped);

  let totalDeductions = 0;
  if (isInd) {
    const ded80ccd2 = v('ded80ccd2');
    if (isNew) {
      totalDeductions = ded80ccd2;
    } else {
      totalDeductions = Math.min(v('ded80c'), 150000) + Math.min(v('ded80ccd1b'), 50000) +
        ded80ccd2 + v('ded80d') + v('ded80e') + v('ded80g') + v('ded80tta') + v('dedOther');
    }
  }

  const normalTaxable = Math.max(0, normalAfterLoss - totalDeductions);

  let normalTax, surchargeNormal, surchargeSpecial, totalSurcharge, slabResult;
  let rebate87a = 0;

  if (isCo || isFirm || isLocal) {
    const flatRes = computeForCompanyFirm(ac, normalTaxable);
    normalTax = flatRes.baseTax;
    surchargeNormal = flatRes.surcharge;
    surchargeSpecial = 0;
    totalSurcharge = flatRes.surcharge;
    slabResult = { tax: flatRes.baseTax, breakup: [{ from:0, to:normalTaxable, rate:ac.flatRate, amount:normalTaxable, tax:flatRes.baseTax }] };

    const taxSTCG111A = stcg111a * c.stcg111aRate;
    const taxLTCG112A = Math.max(0, ltcg112a - c.ltcg112aExempt) * c.ltcg112aRate;
    const taxLTCGOther= ltcgOther * c.ltcgOtherRate;
    const totalSpecialTax = taxSTCG111A + taxLTCG112A + taxLTCGOther;
    const ltcg112aExemptAmt = Math.min(ltcg112a, c.ltcg112aExempt);
    const totalIncome = normalTaxable + stcg111a + ltcg112a + ltcgOther;
    const flatRes2 = computeForCompanyFirm(ac, normalTaxable);
    const cess = flatRes2.cess;
    const totalTax = flatRes2.totalTax + totalSpecialTax;
    const tdsPaid = v('tds'); const tcsPaid = v('tcs'); const advTax = v('advanceTax');
    const totalPrepaid = tdsPaid + tcsPaid + advTax;
    const netPayable = totalTax - totalPrepaid;

    return {
      yearLabel:c.label, ayLabel:c.ayLabel, isFuture:c.isFuture, isTrans:false,
      name, isNew, isResident, c, ac, assesseeType:t,
      grossSalary:0, exemptAllow:0, stdDed:0, salaryIncome:0,
      houseRaw:0, loanInt:0, houseIncome:0, houseLossCapped:0,
      businessIncome, stcg111a, stcgOther, ltcg112a, ltcg112aExemptAmt, ltcgOther,
      stcg111aPreJuly:0, ltcg112aPreJuly:0, ltcg112aPreJulyExemptAmt:0, ltcgOtherPreJuly:0,
      otherIncome, winnings:0,
      normalIncome:normalAfterLoss, totalDeductions:0, normalTaxable,
      slabResult:{ tax:flatRes2.baseTax, breakup:[{ from:0, to:normalTaxable, rate:ac.flatRate, amount:normalTaxable, tax:flatRes2.baseTax }] },
      normalTax:flatRes2.baseTax, rebate87a:0, normalTaxAfterRebate:flatRes2.baseTax,
      taxSTCG111A, taxLTCG112A, taxLTCGOther, taxWinnings:0,
      taxSTCG111APreJuly:0, taxLTCG112APreJuly:0, taxLTCGOtherPreJuly:0,
      totalSpecialTax, totalIncome, surchargeNormal:flatRes2.surcharge, surchargeSpecial:0, totalSurcharge:flatRes2.surcharge,
      cess, totalTax, tdsPaid, tcsPaid, advTax, totalPrepaid, netPayable,
      isFlatRate:true, flatRate:ac.flatRate,
    };
  }

  if (isCoop) {
    slabResult = calcSlabTax(normalTaxable, COOP_SLABS);
    normalTax  = slabResult.tax;
    const surcharge = normalTaxable > 1e7 ? normalTax * 0.12 : 0;
    const cess = (normalTax + surcharge) * 0.04;
    const totalTax = normalTax + surcharge + cess;
    const tdsPaid = v('tds'); const tcsPaid = v('tcs'); const advTax = v('advanceTax');
    const totalPrepaid = tdsPaid + tcsPaid + advTax;
    const netPayable = totalTax - totalPrepaid;
    return {
      yearLabel:c.label, ayLabel:c.ayLabel, isFuture:c.isFuture, isTrans:false,
      name, isNew:false, isResident, c, ac, assesseeType:t,
      grossSalary:0, exemptAllow:0, stdDed:0, salaryIncome:0,
      houseRaw:0, loanInt:0, houseIncome:0, houseLossCapped:0,
      businessIncome, stcg111a:0, stcgOther:0, ltcg112a:0, ltcg112aExemptAmt:0, ltcgOther:0,
      stcg111aPreJuly:0, ltcg112aPreJuly:0, ltcg112aPreJulyExemptAmt:0, ltcgOtherPreJuly:0,
      otherIncome, winnings:0,
      normalIncome:normalAfterLoss, totalDeductions:0, normalTaxable,
      slabResult, normalTax, rebate87a:0, normalTaxAfterRebate:normalTax,
      taxSTCG111A:0, taxLTCG112A:0, taxLTCGOther:0, taxWinnings:0,
      taxSTCG111APreJuly:0, taxLTCG112APreJuly:0, taxLTCGOtherPreJuly:0,
      totalSpecialTax:0, totalIncome:normalTaxable,
      surchargeNormal:surcharge, surchargeSpecial:0, totalSurcharge:surcharge,
      cess, totalTax, tdsPaid, tcsPaid, advTax, totalPrepaid, netPayable,
    };
  }

  // Individual / HUF / AOP / Trust / Artificial Person — slab-based
  const slabs = isNew ? c.newSlabs : getOldSlabs();
  slabResult = calcSlabTax(normalTaxable, slabs);
  normalTax  = slabResult.tax;
  // (Rebate u/s 87A is applied further below, after total income is known.)

  const raw_stcg111a = stcg111a;
  const raw_stcgOther = stcgOther;
  const raw_ltcg112a  = ltcg112a;
  const raw_ltcgOther = ltcgOther;
  const cy_stcl = Math.max(0, -raw_stcg111a) + Math.max(0, -raw_stcgOther);
  const cy_ltcl = Math.max(0, -raw_ltcg112a) + Math.max(0, -raw_ltcgOther);
  stcg111a  = Math.max(0, stcg111a);
  stcgOther = Math.max(0, stcgOther);
  ltcg112a  = Math.max(0, ltcg112a);
  ltcgOther = Math.max(0, ltcgOther);
  if (isTrans) {
    stcg111aPreJuly  = Math.max(0, stcg111aPreJuly);
    ltcg112aPreJuly  = Math.max(0, ltcg112aPreJuly);
    ltcgOtherPreJuly = Math.max(0, ltcgOtherPreJuly);
  }

  // B/F Loss Set-off u/s 74
  let stcl_remaining = bf_stcl;
  let ltcl_remaining = bf_ltcl;

  const stcl_vs_ltcg112a = Math.min(stcl_remaining, ltcg112a);
  ltcg112a      -= stcl_vs_ltcg112a;
  stcl_remaining -= stcl_vs_ltcg112a;
  const stcl_vs_ltcgOther = Math.min(stcl_remaining, ltcgOther);
  ltcgOther      -= stcl_vs_ltcgOther;
  stcl_remaining  -= stcl_vs_ltcgOther;
  if (isTrans) {
    const stcl_vs_ltcgOtherPJ = Math.min(stcl_remaining, ltcgOtherPreJuly);
    ltcgOtherPreJuly -= stcl_vs_ltcgOtherPJ;
    stcl_remaining   -= stcl_vs_ltcgOtherPJ;
    const stcl_vs_ltcg112aPJ = Math.min(stcl_remaining, ltcg112aPreJuly);
    ltcg112aPreJuly -= stcl_vs_ltcg112aPJ;
    stcl_remaining  -= stcl_vs_ltcg112aPJ;
  }
  const stcl_vs_stcg111a = Math.min(stcl_remaining, stcg111a);
  stcg111a       -= stcl_vs_stcg111a;
  stcl_remaining  -= stcl_vs_stcg111a;

  const ltcl_vs_ltcg112a = Math.min(ltcl_remaining, ltcg112a);
  ltcg112a       -= ltcl_vs_ltcg112a;
  ltcl_remaining  -= ltcl_vs_ltcg112a;
  const ltcl_vs_ltcgOther = Math.min(ltcl_remaining, ltcgOther);
  ltcgOther      -= ltcl_vs_ltcgOther;
  ltcl_remaining  -= ltcl_vs_ltcgOther;
  if (isTrans) {
    const ltcl_vs_ltcgOtherPJ = Math.min(ltcl_remaining, ltcgOtherPreJuly);
    ltcgOtherPreJuly -= ltcl_vs_ltcgOtherPJ;
    ltcl_remaining   -= ltcl_vs_ltcgOtherPJ;
    const ltcl_vs_ltcg112aPJ = Math.min(ltcl_remaining, ltcg112aPreJuly);
    ltcg112aPreJuly -= ltcl_vs_ltcg112aPJ;
    ltcl_remaining  -= ltcl_vs_ltcg112aPJ;
  }
  const bf_stcl_utilised = bf_stcl - stcl_remaining;
  const bf_ltcl_utilised = bf_ltcl - ltcl_remaining;
  const bf_stcl_cf = stcl_remaining;
  const bf_ltcl_cf = ltcl_remaining;

  const taxSTCG111A = Math.max(0, stcg111a) * c.stcg111aRate;
  const taxLTCG112A = Math.max(0, ltcg112a - c.ltcg112aExempt) * c.ltcg112aRate;
  const taxLTCGOther= Math.max(0, ltcgOther) * c.ltcgOtherRate;
  const taxWinnings = winnings * 0.30;

  let taxSTCG111APreJuly=0, taxLTCG112APreJuly=0, taxLTCGOtherPreJuly=0;
  if (isTrans) {
    taxSTCG111APreJuly = Math.max(0, stcg111aPreJuly) * (c.stcg111aRateOld||0.15);
    taxLTCG112APreJuly = Math.max(0, ltcg112aPreJuly - ltcg112aPreJulyExemptAmt) * (c.ltcg112aRateOld||0.10);
    taxLTCGOtherPreJuly= Math.max(0, ltcgOtherPreJuly) * (c.ltcgOtherRateOld||0.20);
  }

  const totalSpecialTax = taxSTCG111A + taxLTCG112A + taxLTCGOther + taxWinnings +
                          taxSTCG111APreJuly + taxLTCG112APreJuly + taxLTCGOtherPreJuly;

  const totalIncome = normalTaxable + stcg111a + stcg111aPreJuly + ltcg112a + ltcg112aPreJuly +
                      ltcgOther + ltcgOtherPreJuly + winnings;

  // ── Rebate u/s 87A — resident INDIVIDUALS only; eligibility on TOTAL income;
  //    allowed only against tax on normal (slab) income. New regime: marginal relief
  //    so that tax on normal income never exceeds the income above the rebate limit.
  if (isResident && t.indexOf('individual') === 0) {
    const rebateCfg = isNew ? c.rebateNew : c.rebateOld;
    if (totalIncome <= rebateCfg.limit) {
      rebate87a = Math.min(normalTax, rebateCfg.max);
    } else if (isNew) {
      const excessOverLimit = totalIncome - rebateCfg.limit;
      if (normalTax > excessOverLimit) rebate87a = normalTax - excessOverLimit;
    }
  }
  normalTax = Math.max(0, normalTax - rebate87a);

  surchargeNormal  = calcSurcharge(normalTax, totalIncome, isNew);
  surchargeSpecial = calcSurchargeCapped(totalSpecialTax, totalIncome);
  totalSurcharge   = surchargeNormal + surchargeSpecial;

  const mrResult = calcMarginalRelief(normalTax, totalSpecialTax, totalIncome, totalSurcharge, slabs, isNew, normalTaxable);
  const marginalRelief = mrResult.relief;
  const marginalReliefDetail = mrResult.detail;
  totalSurcharge = Math.max(0, totalSurcharge - marginalRelief);

  const totalBeforeCess = normalTax + totalSpecialTax + totalSurcharge;
  const cess     = totalBeforeCess * 0.04;
  const totalTax = totalBeforeCess + cess;
  const tdsPaid  = v('tds'); const tcsPaid = v('tcs'); const advTax = v('advanceTax');
  const totalPrepaid = tdsPaid + tcsPaid + advTax;
  const netPayable   = totalTax - totalPrepaid;
  const ltcg112aExemptAmt = Math.min(ltcg112a, c.ltcg112aExempt);

  return {
    yearLabel:c.label, ayLabel:c.ayLabel, isFuture:c.isFuture, isTrans,
    name, isNew, isResident, c, ac, assesseeType:t,
    grossSalary, exemptAllow, stdDed, salaryIncome,
    houseRaw, loanInt, houseIncome, houseLossCapped,
    businessIncome,
    stcg111a, stcgOther, ltcg112a, ltcg112aExemptAmt, ltcgOther,
    stcg111aPreJuly, ltcg112aPreJuly, ltcg112aPreJulyExemptAmt, ltcgOtherPreJuly,
    otherIncome, winnings,
    bf_stcl, bf_ltcl, bf_stcl_utilised, bf_ltcl_utilised, bf_stcl_cf, bf_ltcl_cf,
    cy_stcl, cy_ltcl,
    normalIncome:normalAfterLoss, totalDeductions, normalTaxable,
    slabResult,
    normalTax: normalTax + rebate87a, rebate87a,
    normalTaxAfterRebate: normalTax,
    taxSTCG111A, taxLTCG112A, taxLTCGOther, taxWinnings,
    taxSTCG111APreJuly, taxLTCG112APreJuly, taxLTCGOtherPreJuly,
    totalSpecialTax, totalIncome,
    surchargeNormal, surchargeSpecial, totalSurcharge,
    marginalRelief: marginalRelief||0, marginalReliefDetail: marginalReliefDetail||{},
    cess, totalTax, tdsPaid, tcsPaid, advTax, totalPrepaid, netPayable,
  };
}

/* ── Render result rows ────────────────────────────────────────────── */
function row(lbl, val, cls) {
  return '<div class="result-row '+(cls||'')+'"><span class="lbl">'+lbl+'</span><span class="val">'+val+'</span></div>';
}

function renderResult(r) {
  const c = r.c;
  const ac = r.ac;
  let h = '';

  h += `<div class="assessee-badge">👤 ${ac.label || ''}</div>`;

  h += row('Gross Salary', fmt(r.grossSalary));
  if (!r.isNew && !r.isFlatRate) h += row('Less: Exempt Allowances', fmt(-r.exemptAllow), 'sub');
  if (!r.isFlatRate) h += row('Less: Standard Deduction (₹'+c.stdDeduction.toLocaleString('en-IN')+')', fmt(-r.stdDed), 'sub');
  h += row('Net Salary Income (Head 1)', fmt(r.salaryIncome));
  h += '<div style="height:6px"></div>';
  h += row('House Property Income (Head 2)', fmt(r.houseIncome));
  if (r.houseLossCapped < 0) h += row('Loss set-off (max ₹2L)', fmt(r.houseLossCapped), 'sub');
  h += row('Business Income (Head 3)', fmt(r.businessIncome));

  const _hasCG = r.stcg111a || r.stcgOther || r.ltcg112a || r.ltcgOther ||
                 r.stcg111aPreJuly || r.ltcg112aPreJuly || r.ltcgOtherPreJuly ||
                 r.bf_stcl || r.bf_ltcl;
  if (_hasCG) {
    const totalCG = r.stcg111a + r.stcgOther + r.ltcg112a + r.ltcgOther +
                    r.stcg111aPreJuly + r.ltcg112aPreJuly + r.ltcgOtherPreJuly;
    h += row('Capital Gains (Head 4) — Net after B/F set-off', fmt(totalCG));
  }
  if (r.isTrans && (r.stcg111aPreJuly || r.ltcg112aPreJuly || r.ltcgOtherPreJuly)) {
    if (r.stcg111aPreJuly) h += row('STCG 111A pre-July @ '+(c.stcg111aRateOld*100)+'%', fmt(r.stcg111aPreJuly), 'sub');
    if (r.ltcg112aPreJuly) h += row('LTCG 112A pre-July (exempt ₹'+(c.ltcg112aExemptOld/100000)+'L) @ '+(c.ltcg112aRateOld*100)+'%', fmt(r.ltcg112aPreJuly), 'sub');
    if (r.ltcgOtherPreJuly) h += row('LTCG Other pre-July @ '+c.ltcgOtherLabelOld, fmt(r.ltcgOtherPreJuly), 'sub');
  }
  if (r.stcg111a) h += row((r.isTrans?'STCG 111A post-July':'STCG u/s 111A')+' @ '+(c.stcg111aRate*100)+'%', fmt(r.stcg111a), 'sub');
  if (r.stcgOther) h += row('STCG — Other (slab rate)', fmt(r.stcgOther), 'sub');
  if (r.ltcg112a) h += row((r.isTrans?'LTCG 112A post-July':'LTCG u/s 112A')+' (exempt ₹'+(c.ltcg112aExempt/100000)+'L)', fmt(r.ltcg112a), 'sub');
  if (r.ltcgOther) h += row((r.isTrans?'LTCG Other post-July':'LTCG — Other')+' @ '+c.ltcgOtherLabel, fmt(r.ltcgOther), 'sub');
  if (r.bf_stcl_utilised > 0) h += row('Less: B/F STCL set off u/s 74', fmt(-r.bf_stcl_utilised), 'sub');
  if (r.bf_ltcl_utilised > 0) h += row('Less: B/F LTCL set off u/s 74', fmt(-r.bf_ltcl_utilised), 'sub');

  {
    const cfNotes = [];
    if (r.bf_stcl_cf > 0)
      cfNotes.push('Unadjusted B/F Short-Term Capital Loss of <strong>' + fmt(r.bf_stcl_cf) + '</strong> is still available to carry forward to the next year (can be set off against any capital gain).');
    if (r.bf_ltcl_cf > 0)
      cfNotes.push('Unadjusted B/F Long-Term Capital Loss of <strong>' + fmt(r.bf_ltcl_cf) + '</strong> is still available to carry forward to the next year (can only be set off against LTCG).');
    if (r.cy_stcl > 0)
      cfNotes.push('Current-year Short-Term Capital Loss of <strong>' + fmt(r.cy_stcl) + '</strong> will be carried forward and can be set off against any capital gain (u/s 74), for up to <strong>8 years</strong>.');
    if (r.cy_ltcl > 0)
      cfNotes.push('Current-year Long-Term Capital Loss of <strong>' + fmt(r.cy_ltcl) + '</strong> will be carried forward and can only be set off against Long-Term Capital Gains (u/s 74), for up to <strong>8 years</strong>.');
    if (cfNotes.length > 0) {
      h += '<div style="margin:10px 0 4px;padding:11px 14px;background:#FFF7ED;border:1.5px solid #FED7AA;border-radius:9px;font-size:12px;line-height:1.75;color:#92400E">'
         + '<div style="font-weight:700;margin-bottom:6px;font-size:12px">📌 Capital Loss Carry-Forward Note</div>'
         + cfNotes.map(n => '• ' + n).join('<br>')
         + '</div>';
    }
  }

  h += row('Other Sources (Head 5)', fmt(r.otherIncome + r.winnings));
  if (r.winnings) h += row('Winnings @ 30%', fmt(r.winnings), 'sub');

  h += '<div style="height:4px;border-top:2px solid var(--border);margin:10px 0"></div>';
  const gtiTotal = r.normalIncome + r.stcg111a + r.ltcg112a + r.ltcgOther + r.winnings + r.stcg111aPreJuly + r.ltcg112aPreJuly + r.ltcgOtherPreJuly;
  h += row('Gross Total Income', fmt(gtiTotal), 'total');
  if (r.totalDeductions > 0) h += row('Less: Deductions Ch VI-A', fmt(-r.totalDeductions));
  h += row('Total Taxable Income (Normal)', fmt(r.normalTaxable), 'total');

  h += '<div style="height:4px;border-top:2px solid var(--border);margin:10px 0"></div>';
  if (r.isFlatRate) {
    h += row('Tax @ '+(r.flatRate*100)+'% (flat)', fmt(r.normalTax));
  } else {
    h += row('Tax on Normal Income (slab)', fmt(r.normalTax));
    if (r.rebate87a > 0) h += row('Less: Rebate u/s 87A' + (r.normalTaxAfterRebate > 0 && r.isNew ? ' (incl. marginal relief)' : ''), fmt(-r.rebate87a), 'sub');
    h += row('Tax after Rebate', fmt(r.normalTaxAfterRebate));
  }

  if (r.totalSpecialTax > 0) {
    h += '<div style="height:6px"></div>';
    if (r.taxSTCG111APreJuly) h += row('Tax STCG 111A pre-July @ '+(c.stcg111aRateOld*100)+'%', fmt(r.taxSTCG111APreJuly), 'sub');
    if (r.taxLTCG112APreJuly) h += row('Tax LTCG 112A pre-July @ '+(c.ltcg112aRateOld*100)+'%', fmt(r.taxLTCG112APreJuly), 'sub');
    if (r.taxLTCGOtherPreJuly) h += row('Tax LTCG Other pre-July @ '+(c.ltcgOtherRateOld*100)+'%', fmt(r.taxLTCGOtherPreJuly), 'sub');
    if (r.taxSTCG111A) h += row('Tax '+(r.isTrans?'STCG 111A post-July':'STCG 111A')+' @ '+(c.stcg111aRate*100)+'%', fmt(r.taxSTCG111A), 'sub');
    if (r.taxLTCG112A) h += row('Tax '+(r.isTrans?'LTCG 112A post-July':'LTCG 112A')+' @ '+(c.ltcg112aRate*100)+'%', fmt(r.taxLTCG112A), 'sub');
    if (r.taxLTCGOther) h += row('Tax '+(r.isTrans?'LTCG Other post-July':'LTCG Other')+' @ '+c.ltcgOtherLabel, fmt(r.taxLTCGOther), 'sub');
    if (r.taxWinnings) h += row('Tax on Winnings @ 30%', fmt(r.taxWinnings), 'sub');
    h += row('Total Special Rate Tax', fmt(r.totalSpecialTax));
  }

  if (r.totalSurcharge > 0) h += row('Surcharge', fmt(r.totalSurcharge));
  if (r.marginalRelief > 0) h += row('Less: Marginal Relief', fmt(-r.marginalRelief), 'sub');
  h += row('Health & Education Cess @ 4%', fmt(r.cess));
  h += row('Total Tax Liability', fmt(r.totalTax), 'total');

  const _baseTax = (r.normalTaxAfterRebate||0) + (r.totalSpecialTax||0);
  const _surchargeGross = (r.surchargeNormal||0) + (r.surchargeSpecial||0);
  const _mrAmt = r.marginalRelief||0;
  const _mrd = r.marginalReliefDetail||{};
  h += `<div style="margin-top:12px">
    <button onclick="var d=this.nextElementSibling;d.style.display=d.style.display==='none'?'block':'none';this.textContent=d.style.display==='block'?'▼ Hide Details':'▶ Show Detailed Explanation'"
      style="background:none;border:1px solid var(--brand-d);color:var(--brand-d);border-radius:6px;padding:6px 14px;font-size:12px;cursor:pointer;width:100%">▶ Show Detailed Explanation</button>
    <div style="display:none;background:var(--brand-l);border-radius:8px;padding:12px;margin-top:6px;font-size:12px;line-height:1.8">
      <b>📊 Step-by-step Tax Computation</b><br><br>
      <b>1. Income &amp; Base Tax</b><br>
      &nbsp;• Normal Taxable Income: ${fmt(r.normalTaxable||0)}<br>
      &nbsp;• Total Income: ${fmt(r.totalIncome||0)}<br>
      &nbsp;• Normal slab tax: ${fmt(r.normalTaxAfterRebate||0)}${r.rebate87a ? ' (after 87A rebate)' : ''}<br>
      ${(r.totalSpecialTax||0) > 0 ? `&nbsp;• Capital gains tax (special rate): ${fmt(r.totalSpecialTax)}<br>` : ''}
      &nbsp;• <b>Total base tax: ${fmt(_baseTax)}</b><br><br>
      <b>2. Surcharge</b><br>
      &nbsp;• Total income ${fmt(r.totalIncome||0)} → surcharge bracket: ${(r.totalIncome||0)>50000000?'> ₹5Cr':(r.totalIncome||0)>20000000?'> ₹2Cr':(r.totalIncome||0)>10000000?'> ₹1Cr':(r.totalIncome||0)>5000000?'> ₹50L':'≤ ₹50L (Nil)'}<br>
      &nbsp;• Gross surcharge: ${fmt(_surchargeGross)}<br>
      ${_mrAmt > 0 ?
        `&nbsp;• <span style="color:#059669"><b>Marginal Relief applies! ${fmt(_mrAmt)}</b></span><br>
      &nbsp;&nbsp;&nbsp;Actual tax+surcharge (${fmt(_mrd.actualWithSurcharge||0)}) &gt; Max allowed (${fmt(_mrd.maxAllowed||0)}) by ${fmt(_mrAmt)}<br>
      &nbsp;&nbsp;&nbsp;Max allowed = Tax at ${fmt(_mrd.threshold||0)} threshold (${fmt((_mrd.taxAtTh||0)+(_mrd.surchargeAtTh||0))}) + Excess ${fmt(_mrd.excess||0)}`
        :
        `&nbsp;• Marginal Relief on surcharge: <b>₹0 — not applicable</b>`}<br>
      &nbsp;• <b>Net surcharge: ${fmt(r.totalSurcharge||0)}</b><br><br>
      <b>3. Health &amp; Education Cess @ 4%</b><br>
      &nbsp;• 4% × ${fmt(_baseTax + (r.totalSurcharge||0))} = <b>${fmt(r.cess||0)}</b><br><br>
      <b>4. Total Tax Liability = ${fmt(r.totalTax||0)}</b>
    </div>
  </div>`;

  h += '<div style="height:4px;border-top:2px solid var(--border);margin:10px 0"></div>';
  if (r.tdsPaid) h += row('Less: TDS', fmt(-r.tdsPaid), 'sub');
  if (r.tcsPaid) h += row('Less: TCS', fmt(-r.tcsPaid), 'sub');
  if (r.advTax) h += row('Less: Advance Tax', fmt(-r.advTax), 'sub');

  const cls = r.netPayable > 0 ? 'payable' : 'refund';
  const lbl = r.netPayable > 0 ? 'Net Tax Payable' : 'Refund Due';
  h += row(lbl, fmt(Math.abs(r.netPayable)), 'total ' + cls);
  return h;
}

function renderSlabs(result) {
  const slabs = result.slabResult.breakup;
  let h = '<table class="slab-table"><thead><tr><th>Slab</th><th style="text-align:right">Income</th><th style="text-align:right">Rate</th><th style="text-align:right">Tax</th></tr></thead><tbody>';
  for (const s of slabs) {
    h += '<tr><td>₹'+Math.round(s.from).toLocaleString('en-IN')+' – ₹'+(s.to===Infinity?'∞':Math.round(s.to).toLocaleString('en-IN'))+'</td>';
    h += '<td class="amt">'+fmt(s.amount)+'</td><td class="amt">'+(s.rate*100).toFixed(0)+'%</td><td class="amt">'+fmt(s.tax)+'</td></tr>';
  }
  h += '<tr style="font-weight:800;border-top:2px solid var(--border)"><td>Total</td><td></td><td></td><td class="amt">'+fmt(result.slabResult.tax)+'</td></tr>';
  h += '</tbody></table>';
  return h;
}

/* ── MAT/AMT in results panel ─────────────────────────────────────── */
function renderMatAmtResult(result) {
  const t = document.getElementById('assesseeType').value;
  const ac = ASSESSEE_CFG[t];
  const matCard = document.getElementById('matAmtResultCard');

  if (ac.canMat) {
    const bookProfit = parseFloat(document.getElementById('matBookProfit').value) || 0;
    if (!bookProfit) { matCard.style.display = 'none'; return; }
    const matRate = parseFloat(document.getElementById('matRate').value) || 0.15;
    const matBase = bookProfit * matRate;
    let surcharge = 0;
    if (ac.surchargeRateLow && bookProfit > (ac.surchargeThreshold||1e7)) surcharge = matBase * (ac.surchargeRateHigh||0);
    const matCess = (matBase + surcharge) * 0.04;
    const matTotal = matBase + surcharge + matCess;
    const normalTax = result.totalTax;
    const isMatApplicable = matTotal > normalTax;

    document.getElementById('matAmtResTitle').textContent = 'MAT Summary u/s 115JB';
    let h = '';
    h += `<div style="display:flex;gap:10px;margin-bottom:12px;flex-wrap:wrap">
      <div style="flex:1;min-width:120px;padding:12px;background:var(--brand-l);border-radius:10px;text-align:center">
        <div style="font-size:11px;color:var(--muted);margin-bottom:4px">Normal Tax</div>
        <div style="font-size:16px;font-weight:800;color:var(--brand-dk)">${fmt(normalTax)}</div>
      </div>
      <div style="flex:1;min-width:120px;padding:12px;background:#FEF3C7;border-radius:10px;text-align:center">
        <div style="font-size:11px;color:var(--muted);margin-bottom:4px">MAT</div>
        <div style="font-size:16px;font-weight:800;color:#B45309">${fmt(matTotal)}</div>
      </div>
      <div style="flex:1;min-width:120px;padding:12px;background:${isMatApplicable?'#FEF3C7':'#F0FDF4'};border-radius:10px;text-align:center">
        <div style="font-size:11px;color:var(--muted);margin-bottom:4px">Tax Payable</div>
        <div style="font-size:16px;font-weight:800;color:${isMatApplicable?'#B45309':'#065F46'}">${fmt(Math.max(normalTax, matTotal))}</div>
      </div>
    </div>`;
    if (isMatApplicable) {
      h += `<div style="padding:10px 14px;background:#FEF3C7;border:1px solid #FDE68A;border-radius:8px;font-size:12px;color:#92400E;font-weight:600">
        ⚠️ MAT applies — MAT (${fmt(matTotal)}) &gt; Normal Tax (${fmt(normalTax)}). MAT Credit u/s 115JAA = ${fmt(matTotal - normalTax)} (carry fwd up to 15 years).
      </div>`;
    } else {
      h += `<div style="padding:10px 14px;background:#F0FDF4;border:1px solid #BBF7D0;border-radius:8px;font-size:12px;color:#065F46;font-weight:600">
        ✅ Normal Tax (${fmt(normalTax)}) &gt; MAT (${fmt(matTotal)}). Normal tax provisions apply.
      </div>`;
    }
    document.getElementById('matAmtResBody').innerHTML = h;
    matCard.style.display = 'block';
  } else {
    matCard.style.display = 'none';
  }
}

/* ── CALCULATE ────────────────────────────────────────────────────── */
function calculateTax() {
  const c = cfg();
  const panel = document.getElementById('resultPanel');
  const preInfo = document.getElementById('preCalcInfo');
  const ac = getAssesseeCfg();
  const isCo  = ac.group === 'company';
  const isFirm = ac.group === 'firm';

  if (currentRegime === 'both' && !isCo && !isFirm) {
    const rNew = computeForRegime(true);
    const rOld = computeForRegime(false);

    document.getElementById('singleResult').style.display = 'none';
    document.getElementById('compareResult').style.display = 'block';
    document.getElementById('compareYearLabel').textContent = c.label;

    const diff = Math.abs(rNew.totalTax - rOld.totalTax);
    const winner = rNew.totalTax <= rOld.totalTax ? 'New Regime' : 'Old Regime';
    document.getElementById('regimeWinner').innerHTML = '<strong>' + winner + '</strong> saves you more tax';
    document.getElementById('savingsAmt').textContent = 'Save ' + fmt(diff);

    let ct = '';
    ct += cmpRow('Taxable Income', rNew.normalTaxable, rOld.normalTaxable, true);
    ct += cmpRow('Tax on Normal Income', rNew.normalTaxAfterRebate, rOld.normalTaxAfterRebate, true);
    ct += cmpRow('Tax on Special Income', rNew.totalSpecialTax, rOld.totalSpecialTax, true);
    ct += cmpRow('Surcharge', rNew.totalSurcharge, rOld.totalSurcharge, true);
    ct += cmpRow('Cess', rNew.cess, rOld.cess, true);
    ct += cmpRow('Total Tax', rNew.totalTax, rOld.totalTax, true);
    ct += cmpRow('Net Payable/Refund', rNew.netPayable, rOld.netPayable, true);
    document.getElementById('compareBody').innerHTML = ct;

    document.getElementById('newRegimeDetail').innerHTML = renderResult(rNew);
    document.getElementById('oldRegimeDetail').innerHTML = renderResult(rOld);

    document.getElementById('slabRegimeLabel').textContent = c.label;
    document.getElementById('slabBody').innerHTML =
      '<h3 style="font-size:13px;font-weight:700;margin-bottom:8px">🆕 New Regime Slabs</h3>' +
      renderSlabs(rNew) +
      '<div style="height:16px"></div>' +
      '<h3 style="font-size:13px;font-weight:700;margin-bottom:8px">📜 Old Regime Slabs</h3>' +
      renderSlabs(rOld);

    setTimeout(() => renderRegimeBarChart(rNew, rOld), 400);

    renderAdvanceTaxSchedule(rNew.totalTax, rNew.tdsPaid, rNew.tcsPaid);
    renderMatAmtResult(rNew);
  } else {
    const isNew = currentRegime === 'new' || isCo || isFirm;
    const result = computeForRegime(isNew);

    document.getElementById('singleResult').style.display = 'block';
    document.getElementById('compareResult').style.display = 'none';

    let label = '';
    if (isCo) label = '🏢 Company';
    else if (isFirm) label = '🤝 Firm / LLP';
    else label = isNew ? '🆕 New Regime' : '📜 Old Regime';

    document.getElementById('resultTitle').textContent = 'Tax Computation — ' + label;
    document.getElementById('resultSubtitle').textContent =
      (result.name ? result.name + ' · ' : '') + c.label;

    document.getElementById('resultBody').innerHTML = renderResult(result);
    document.getElementById('slabRegimeLabel').textContent = (isCo ? 'Company' : isFirm ? 'Firm/LLP' : (isNew ? 'New Regime' : 'Old Regime')) + ' · ' + c.label;
    document.getElementById('slabBody').innerHTML = renderSlabs(result);

    renderAdvanceTaxSchedule(result.totalTax, result.tdsPaid, result.tcsPaid);
    renderMatAmtResult(result);
  }

  document.getElementById('futureDisclaimer').style.display = c.isFuture ? 'block' : 'none';
  renderZeroTax();
  renderFilingCard();
  
  panel.classList.add('show');
  preInfo.style.display = 'none';
  document.getElementById('slabCard').style.display = 'block';
  document.getElementById('result-section').scrollIntoView({ behavior: 'smooth', block: 'start' });
  toast('Tax calculated for ' + c.label + '!');
}

/* ═══════════════════════════════════════════════════════════════════
   ZERO-TAX INCOME + RETURN FILING / INTEREST / ITR-U  (added 04-Dec-2026)
   ═══════════════════════════════════════════════════════════════════ */

function renderZeroTax() {
  const box = document.getElementById('zeroTaxCard');
  if (!box) return;
  const c = cfg(); const ac = getAssesseeCfg();
  const t = document.getElementById('assesseeType').value;
  const rs = document.getElementById('residentialStatus');
  const isResident = !(ac.isNRI || (rs && rs.value === 'nri'));
  const isIndPerson = t.indexOf('individual') === 0;
  let h = '';
  if (ac.group !== 'individual') {
    h = `<p style="font-size:12.5px;line-height:1.7;color:var(--ink)">${ac.label}: there is <strong>no basic exemption limit</strong> — ${ac.group==='coop'?'tax starts at 10% from the first rupee':'tax applies from the first rupee'}. A return must be filed every year, even with nil income or a loss.</p>`;
  } else {
    const rebateOK = isResident && isIndPerson;
    const oldBasic = (isIndPerson && isResident) ? (ac.age==='supersenior'?500000:ac.age==='senior'?300000:250000) : 250000;
    const newBasic = c.newSlabs[0].upto;
    const newZero = rebateOK ? c.rebateNew.limit : newBasic;
    const oldZero = rebateOK ? Math.max(c.rebateOld.limit, oldBasic) : oldBasic;
    const d2 = v('ded80ccd2');
    const dedOld = Math.min(v('ded80c'),150000) + Math.min(v('ded80ccd1b'),50000) + d2 + v('ded80d') + v('ded80e') + v('ded80g') + v('ded80tta') + v('dedOther');
    const r1 = (l,a,b) => `<tr><td>${l}</td><td class="amt">${a}</td><td class="amt">${b}</td></tr>`;
    h += `<table class="slab-table"><thead><tr><th></th><th style="text-align:right">New regime</th><th style="text-align:right">Old regime</th></tr></thead><tbody>`;
    h += r1('<strong>Zero tax</strong> — total income up to', fmt(newZero), fmt(oldZero));
    if (isIndPerson) h += r1('Salaried — gross salary up to', fmt(newZero + c.stdDeduction + d2), fmt(oldZero + 50000 + dedOld + v('exemptAllow')));
    h += r1('Other income (no salary) — up to', fmt(newZero), fmt(oldZero + dedOld - d2));
    h += r1('<strong>No return needed / no late fee</strong> — income up to', fmt(newBasic), fmt(oldBasic));
    h += `</tbody></table>`;
    const notes = [];
    if (rebateOK) {
      notes.push(`Rebate u/s 87A makes tax nil up to ${fmt(c.rebateNew.limit)} (new) / ₹5,00,000 (old)${c.rebateNew.limit>=1200000?', with marginal relief just above ₹12 lakh':''}. It does <strong>not</strong> cover tax on special-rate income (STCG 111A, LTCG 112A above the exemption, winnings).`);
      notes.push(`Between ${fmt(newBasic)} and ${fmt(newZero)} the tax is nil, but the return <strong>must still be filed</strong> — filing late costs ₹1,000 (income up to ₹5 lakh) or ₹5,000.`);
    } else {
      notes.push(`${isResident ? ac.label : 'A non-resident'} does not get the 87A rebate, so tax is nil only up to the basic exemption.`);
    }
    notes.push('Old-regime figures include the deductions entered above. A return is also compulsory in some other cases (foreign assets, large deposits or expenses, etc.).');
    h += `<div style="margin-top:10px;font-size:11.5px;color:var(--muted);line-height:1.7">${notes.map(n=>'• '+n).join('<br>')}</div>`;
  }
  box.innerHTML = `<div class="card"><div class="card-head"><div class="icon">🎯</div><div><h2>Maximum income for zero tax</h2><p>${ac.label} · ${c.label}</p></div></div><div class="card-body">${h}</div></div>`;
  box.style.display = 'block';
}

// ── Due dates u/s 139(1) as extended by CBDT, and belated-return deadlines ──
const RF_DUE = {
  '2023-24': { itr12:[2024,7,31], bus:[2024,7,31], audit:[2024,11,15], belated:[2025,1,15] },
  '2024-25': { itr12:[2025,9,16], bus:[2025,9,16], audit:[2025,12,10], belated:[2025,12,31] },
  '2025-26': { itr12:[2026,7,31], bus:[2026,8,31], audit:[2026,11,21], belated:[2026,12,31] },
};
function rfParse(s){ if(!s) return null; const p=String(s).split('-'); if(p.length!==3) return null; return new Date(+p[0], +p[1]-1, +p[2]); }
function rfAddMonths(d,n){ const r=new Date(d.getFullYear(), d.getMonth()+n, d.getDate()); if(r.getDate()!==d.getDate()) r.setDate(0); return r; }
function rfMonths(start,end){ if(end < start) return 0; let k=0; while(rfAddMonths(start,k) <= end && k < 600) k++; return k; }  // month or part = full month
function rfDayAfter(d){ return new Date(d.getFullYear(), d.getMonth(), d.getDate()+1); }
function rfFloor100(n){ return Math.max(0, Math.floor(n/100)*100); }
function rfDate(d){ return d.toLocaleDateString('en-IN',{day:'2-digit',month:'short',year:'numeric'}); }

(function(){ const el=document.getElementById('rfDate'); if(el && !el.value){ const d=new Date(); el.value=d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0'); } })();

function renderFilingCard() {
  const card = document.getElementById('filingCard');
  if (!card) return;
  if (!RF_DUE[currentYear]) { card.style.display = 'none'; return; }
  const c = cfg(); const ac = getAssesseeCfg();
  const t = document.getElementById('assesseeType').value;
  const fy = parseInt(currentYear.split('-')[0], 10);
  const ayLbl = 'AY ' + (fy+1) + '-' + String(fy+2).slice(-2);
  const D = RF_DUE[currentYear];
  const cat = document.getElementById('rfCategory').value;
  const mode = document.getElementById('rfMode').value;
  const presumptive = document.getElementById('rfPresumptive').checked;
  const due = cat === 'custom' ? rfParse(document.getElementById('rfCustomDue').value) : new Date(D[cat][0], D[cat][1]-1, D[cat][2]);
  const fileD = rfParse(document.getElementById('rfDate').value) || new Date();
  const wrap = inner => `<div class="card"><div class="card-head"><div class="icon">⏰</div><div><h2>Late filing, interest &amp; ITR-U</h2><p>${ayLbl} · Income-tax Act 1961</p></div></div><div class="card-body">${inner}</div></div>`;
  if (!due) { card.innerHTML = wrap('<p style="font-size:12px">Enter the due date for "Other" category.</p>'); card.style.display='block'; return; }
  const belatedEnd = new Date(D.belated[0], D.belated[1]-1, D.belated[2]);
  const isLate = fileD > due;

  // Regime: belated / updated return by a non-filer → new regime only
  const isIndGroup = ac.group === 'individual';
  const rN = computeForRegime(true);
  const rO = isIndGroup ? computeForRegime(false) : null;
  let r = rN, regimeNote = '';
  if (isIndGroup) {
    const sel = currentRegime === 'old' ? rO : currentRegime === 'new' ? rN : (rO.totalTax < rN.totalTax ? rO : rN);
    if (mode === 'update' || !isLate) r = sel;
    else if (sel === rO) regimeNote = 'The old regime can be chosen only in a return filed by the due date u/s 139(1). A belated or updated return is taxed under the new regime, so the new regime is used here.';
  }

  const tdsTcs = r.tdsPaid + r.tcsPaid;
  const NT = Math.max(0, Math.round(r.totalTax - tdsTcs));
  let a = ['rfAt1','rfAt2','rfAt3','rfAt4'].map(id => v(id));
  let atNote = '';
  if (a.every(x => x === 0) && r.advTax > 0) { a = [0,0,0,r.advTax]; atNote = '"Advance Tax Paid" is treated as paid in the last instalment — enter the instalment-wise split above for an exact 234C.'; }
  const c1 = a[0], c2 = c1+a[1], c3 = c2+a[2], adv = c3+a[3];
  const sat = mode === 'update' ? 0 : v('rfSat');
  const satD = rfParse(document.getElementById('rfSatDate').value) || fileD;
  const earlier = mode === 'update' ? v('rfEarlier') : 0;

  // Liability to pay advance tax
  const srExempt = t.indexOf('individual') === 0 && r.isResident && (ac.age==='senior' || ac.age==='supersenior') && !(r.businessIncome > 0);
  const liableAdv = NT >= 10000 && !srExempt;

  // 234C
  let i234C = 0; const cTxt = [];
  if (liableAdv) {
    const inst = presumptive ? [[1.00,1.00,adv,1,'15 Mar']]
      : [[0.15,0.12,c1,3,'15 Jun'],[0.45,0.36,c2,3,'15 Sep'],[0.75,0.75,c3,3,'15 Dec'],[1.00,1.00,adv,1,'15 Mar']];
    inst.forEach(([req,tol,paid,m,lbl]) => {
      if (paid < NT*tol) { const sh = NT*req - paid; if (sh > 0) { i234C += rfFloor100(sh)*0.01*m; cTxt.push(`${lbl}: ${fmt(rfFloor100(sh))}×1%×${m}`); } }
    });
  }
  // 234B
  let i234B = 0, bTxt = '';
  const ayStart = new Date(fy+1, 3, 1);
  if (liableAdv && adv < 0.9*NT) {
    const sh = NT - adv;
    const satEarly = sat > 0 && satD < fileD;
    const m1 = rfMonths(ayStart, satEarly ? satD : fileD);
    i234B = rfFloor100(sh)*0.01*m1; bTxt = `${fmt(rfFloor100(sh))}×1%×${m1}`;
    if (satEarly && sat < sh) {
      const rem = sh - sat; const mAll = rfMonths(ayStart, fileD);
      i234B += rfFloor100(rem)*0.01*Math.max(0, mAll-m1); bTxt += ` + ${fmt(rfFloor100(rem))}×1%×${Math.max(0,mAll-m1)}`;
    }
  }
  // 234A
  let i234A = 0, aTxt = '';
  if (isLate) {
    const base = NT - adv - ((sat > 0 && satD <= due) ? sat : 0);
    if (base > 0) { const m = rfMonths(rfDayAfter(due), fileD); i234A = rfFloor100(base)*0.01*m; aTxt = `${fmt(rfFloor100(base))}×1%×${m}`; }
  }
  const interest = Math.round(i234A + i234B + i234C);

  // 234F
  const basic = isIndGroup ? (r === rO ? ((t.indexOf('individual')===0 && r.isResident) ? (ac.age==='supersenior'?500000:ac.age==='senior'?300000:250000) : 250000) : c.newSlabs[0].upto) : 0;
  const fee = (isLate && mode === 'none' && r.totalIncome > basic) ? (r.totalIncome <= 500000 ? 1000 : 5000) : 0;

  // Route + ITR-U
  let route = mode === 'update' ? 'updated' : (!isLate ? 'ontime' : (fileD <= belatedEnd ? 'belated' : 'updated'));
  let rate = 0;
  if (route === 'updated') {
    const lim = [[new Date(fy+3,3,1),25],[new Date(fy+4,3,1),50],[new Date(fy+5,3,1),60],[new Date(fy+6,3,1),70]];
    const hit = lim.find(x => fileD < x[0]); rate = hit ? hit[1] : -1;
  }
  const taxDue = mode === 'update' ? Math.max(0, NT - adv - earlier) : Math.max(0, NT - adv - sat);
  let addl = 0, uNote = '';
  if (route === 'updated') {
    const base = mode === 'update' ? (Math.max(0, NT - adv) + interest - earlier) : (taxDue + interest);
    if (rate < 0) uNote = 'The 48-month window for an updated return has closed for this year.';
    else if (base <= 0) { uNote = 'An updated return can be filed only if it increases the tax payable — not for a refund, a loss or lower tax.'; rate = -2; }
    else addl = Math.round(base * rate / 100);
  }
  const totalNow = taxDue + interest + fee + addl;

  // Status line
  const sbox = (bg,bd,col) => `padding:10px 14px;background:${bg};border:1px solid ${bd};border-radius:8px;font-size:12px;color:${col};line-height:1.6;margin-bottom:12px`;
  const today0 = new Date(); const t0 = new Date(today0.getFullYear(), today0.getMonth(), today0.getDate());
  let st;
  if (route === 'ontime') st = `<div style="${sbox('#F0FDF4','#BBF7D0','#065F46')}">✓ Filed by the due date (${rfDate(due)}) — no late fee and no interest u/s 234A.</div>`;
  else if (route === 'belated') { const dl = Math.round((belatedEnd - t0)/86400000); st = `<div style="${sbox('#FFFBEB','#FDE68A','#92400E')}">⚠ <strong>Belated return u/s 139(4)</strong> — due date was ${rfDate(due)}. Allowed till <strong>${rfDate(belatedEnd)}</strong>${dl>=0?` (<strong>${dl} days left</strong>)`:''}. Losses (except house property) cannot be carried forward.</div>`; }
  else if (rate > 0) st = `<div style="${sbox('#FEF2F2','#FECACA','#991B1B')}">⛔ ${mode==='update'?'Updated return':'Belated-return deadline ('+rfDate(belatedEnd)+') is over'} → <strong>Updated return (ITR-U) u/s 139(8A)</strong> with additional tax of <strong>${rate}%</strong> of tax + interest. Last date: 31 Mar ${fy+6}.</div>`;
  else st = `<div style="${sbox('#FEF2F2','#FECACA','#991B1B')}">⛔ ${uNote}</div>`;

  const sm = s => s ? ` <span style="font-size:10.5px;color:var(--muted);font-weight:400">(${s})</span>` : '';
  let h = st;
  if (regimeNote) h += `<div style="${sbox('#FFF7ED','#FED7AA','#92400E')}">${regimeNote}</div>`;
  h += row('Due date u/s 139(1)', rfDate(due));
  h += row('Date of filing', rfDate(fileD));
  if (isIndGroup) h += row('Regime used', r === rO ? 'Old regime' : 'New regime');
  h += row('Total tax liability', fmt(r.totalTax));
  if (tdsTcs) h += row('Less: TDS / TCS', fmt(-tdsTcs), 'sub');
  if (adv) h += row('Less: Advance tax', fmt(-adv), 'sub');
  if (sat) h += row('Less: Self-assessment tax paid', fmt(-sat), 'sub');
  if (earlier) h += row('Less: Paid with earlier return', fmt(-earlier), 'sub');
  h += row('Tax still payable', fmt(taxDue));
  h += row('Interest u/s 234A — late return' + sm(aTxt), fmt(i234A));
  h += row('Interest u/s 234B — advance tax &lt; 90%' + sm(bTxt), fmt(i234B));
  h += row('Interest u/s 234C — instalments' + sm(cTxt.join('; ')), fmt(i234C));
  h += row('Late fee u/s 234F', fmt(fee));
  if (route === 'updated' && rate > 0) h += row(`Additional tax u/s 140B (ITR-U @ ${rate}%)`, fmt(addl));
  h += row('Total payable now', fmt(totalNow), 'total payable');

  const notes = [];
  if (!liableAdv) notes.push(srExempt ? 'Resident senior citizen without business income — no advance tax, so no 234B / 234C.' : 'Tax after TDS/TCS is below ₹10,000 — no advance tax, so no 234B / 234C.');
  if (atNote) notes.push(atNote);
  notes.push('Interest is 1% per month or part of a month, on amounts rounded down to ₹100.');
  notes.push('234C here does not adjust for capital gains or winnings that arose after an instalment date.');
  notes.push('Where CBDT extended the due date, check the circular: 234A can still run from the original date in some cases (e.g. large self-assessment tax).');
  if (route === 'updated') notes.push('ITR-U cannot be filed if search / survey / assessment proceedings are pending for the year.');
  h += `<div style="margin-top:12px;font-size:11px;color:var(--muted);line-height:1.7">${notes.map(n=>'• '+n).join('<br>')}</div>`;
  card.innerHTML = wrap(h);
  card.style.display = 'block';
}

function cmpRow(label, valNew, valOld, lowerBetter) {
  const nw = fmt(valNew), ol = fmt(valOld);
  let nCls = '', oCls = '';
  if (lowerBetter) {
    if (valNew < valOld) nCls = 'winner'; else if (valOld < valNew) oCls = 'winner';
  }
  return '<tr><td style="text-align:left;font-weight:500">'+label+'</td><td class="'+nCls+'">'+nw+'</td><td class="'+oCls+'">'+ol+'</td></tr>';
}

function resetForm() {
  document.querySelectorAll('input[type=number]').forEach(i => {
    if (i.id === 'stdDeduction') i.value = cfg().stdDeduction;
    else i.value = '';
  });
  document.getElementById('assesseeName').value = '';
  document.querySelectorAll('.at-btn').forEach(b => b.classList.remove('active'));
  const firstBtn = document.querySelector('.at-btn[data-val="individual_below60"]');
  if (firstBtn) firstBtn.classList.add('active');
  document.getElementById('assesseeType').value = 'individual_below60';
  document.getElementById('resultPanel').classList.remove('show');
  document.getElementById('preCalcInfo').style.display = 'block';
  document.getElementById('singleResult').style.display = 'none';
  document.getElementById('compareResult').style.display = 'none';
  document.getElementById('advanceTaxCard').style.display = 'none';
  document.getElementById('matAmtResultCard').style.display = 'none';
  onAssesseeTypeChange();
  setRegime('new');
  toast('Form reset');
}

function toast(msg) {
  const t = document.getElementById('toast');
  t.textContent = msg;
  t.classList.add('show');
  setTimeout(() => t.classList.remove('show'), 3000);
}

// Initialize
setRegime('new');
updateRefSlabs();
onAssesseeTypeChange();

/* ═══════════════════════════════════════════
   ANIMATION ENGINE
   ═══════════════════════════════════════════ */

function initReveal() {
  const obs = new IntersectionObserver((entries) => {
    entries.forEach(e => { if (e.isIntersecting) { e.target.classList.add('visible'); obs.unobserve(e.target); } });
  }, { threshold: 0.08 });
  document.querySelectorAll('.reveal').forEach(el => obs.observe(el));
}
initReveal();

window.addEventListener('scroll', () => {
  document.querySelector('nav').classList.toggle('scrolled', window.scrollY > 10);
});

function showProgress() {
  const bar = document.getElementById('calcProgress');
  bar.style.width = '0';
  bar.style.transition = 'none';
  requestAnimationFrame(() => {
    bar.style.transition = 'width .35s ease';
    bar.style.width = '70%';
    setTimeout(() => { bar.style.width = '95%'; }, 350);
  });
}
function finishProgress() {
  const bar = document.getElementById('calcProgress');
  bar.style.width = '100%';
  setTimeout(() => { bar.style.width = '0'; bar.style.transition = 'none'; }, 400);
}

function addRipple(btn, e) {
  const rect = btn.getBoundingClientRect();
  const size = Math.max(rect.width, rect.height) * 2;
  const r = document.createElement('span');
  r.className = 'ripple';
  r.style.cssText = `width:${size}px;height:${size}px;left:${e.clientX - rect.left - size/2}px;top:${e.clientY - rect.top - size/2}px`;
  btn.appendChild(r);
  r.addEventListener('animationend', () => r.remove());
}

function animateCounter(el, target, prefix, suffix, duration) {
  const start = performance.now();
  const startVal = 0;
  function update(now) {
    const progress = Math.min((now - start) / duration, 1);
    const ease = 1 - Math.pow(1 - progress, 3);
    const current = Math.round(startVal + (target - startVal) * ease);
    el.textContent = prefix + current.toLocaleString('en-IN') + suffix;
    if (progress < 1) requestAnimationFrame(update);
  }
  requestAnimationFrame(update);
}

function animateAllCounters() {
  document.querySelectorAll('.val').forEach(el => {
    const text = el.textContent.trim();
    const isNeg = text.startsWith('-₹');
    const clean = text.replace(/[₹,\-]/g, '');
    const num = parseFloat(clean);
    if (!isNaN(num) && num > 0) {
      animateCounter(el, num, isNeg ? '-₹' : '₹', '', 900);
    }
  });
}

const CIRC = 2 * Math.PI * 54;

function renderDonutChart(baseTax, surcharge, cess, specialTax) {
  const wrap = document.getElementById('taxChartWrap');
  const total = baseTax + surcharge + cess + specialTax;
  if (total <= 0) { wrap.style.display = 'none'; return; }
  wrap.style.display = 'block';

  document.getElementById('donut-center-val').textContent = '₹' + Math.round(total).toLocaleString('en-IN');

  const oldSpecial = document.getElementById('donut-special');
  if (oldSpecial) oldSpecial.remove();

  const ids = ['donut-base', 'donut-surcharge', 'donut-cess'];
  const colors = ['#0F766E', '#F59E0B', '#10B981'];
  const mainVals = [baseTax, surcharge, cess];

  if (specialTax > 0) {
    const svg = document.querySelector('.donut-svg');
    const circle = document.createElementNS('http://www.w3.org/2000/svg', 'circle');
    circle.setAttribute('id', 'donut-special');
    circle.setAttribute('class', 'donut-segment');
    circle.setAttribute('cx', '70'); circle.setAttribute('cy', '70'); circle.setAttribute('r', '54');
    circle.setAttribute('fill', 'none'); circle.setAttribute('stroke', '#EF4444');
    circle.setAttribute('stroke-width', '22');
    circle.setAttribute('stroke-dasharray', '0 339.3');
    circle.setAttribute('stroke-dashoffset', '84.8');
    circle.setAttribute('stroke-linecap', 'round');
    svg.appendChild(circle);
    ids.push('donut-special'); colors.push('#EF4444'); mainVals.push(specialTax);
  }

  let cumOffset = CIRC * 0.25;
  ids.forEach((id, i) => {
    const el = document.getElementById(id);
    if (!el) return;
    const pct = mainVals[i] / total;
    const dash = pct * CIRC;
    const gap  = CIRC - dash;
    el.setAttribute('stroke', colors[i]);
    setTimeout(() => {
      el.style.strokeDasharray = `${dash} ${gap}`;
      el.style.strokeDashoffset = cumOffset;
    }, 80 + i * 60);
    cumOffset -= dash;
  });

  const legend = document.getElementById('donutLegend');
  const allLabels = ['Base Tax', 'Surcharge', 'Cess', 'Special Rate'];
  legend.innerHTML = ids.map((id, i) => {
    if (mainVals[i] <= 0) return '';
    const pct = ((mainVals[i] / total) * 100).toFixed(1);
    return `<div class="donut-legend-item">
      <span class="donut-dot" style="background:${colors[i]}"></span>
      <span class="donut-label">${allLabels[i]}</span>
      <span class="donut-val">${pct}%</span>
    </div>`;
  }).join('');
}

function renderRegimeBarChart(rNew, rOld) {
  const chart = document.getElementById('regimeBarChart');
  const rows = [
    { label: 'Taxable Income', nv: rNew.normalTaxable, ov: rOld.normalTaxable },
    { label: 'Base Tax', nv: rNew.normalTaxAfterRebate, ov: rOld.normalTaxAfterRebate },
    { label: 'Total Tax', nv: rNew.totalTax, ov: rOld.totalTax },
    { label: 'Net Payable', nv: Math.max(0,rNew.netPayable), ov: Math.max(0,rOld.netPayable) },
  ];
  const maxAll = Math.max(...rows.map(r => Math.max(r.nv, r.ov)), 1);

  chart.innerHTML = rows.map(r => {
    const nPct = (r.nv / maxAll * 100).toFixed(1);
    const oPct = (r.ov / maxAll * 100).toFixed(1);
    const nWinner = r.nv <= r.ov;
    return `<div style="margin-bottom:14px">
      <div style="font-size:11px;font-weight:700;color:var(--muted);margin-bottom:6px;text-transform:uppercase;letter-spacing:.04em">${r.label}</div>
      <div class="bar-row">
        <div class="bar-label" style="color:#0F766E;font-size:10px">🆕 New</div>
        <div class="bar-track">
          <div class="bar-fill" style="background:${nWinner?'#0F766E':'#5EEAD4'}" data-pct="${nPct}">
            <span>₹${Math.round(r.nv/1000)}K</span>
          </div>
        </div>
        <div class="bar-val" style="color:${nWinner?'#0F766E':'var(--muted)'}">₹${Math.round(r.nv).toLocaleString('en-IN')}</div>
      </div>
      <div class="bar-row" style="margin-top:4px">
        <div class="bar-label" style="color:#F59E0B;font-size:10px">📜 Old</div>
        <div class="bar-track">
          <div class="bar-fill" style="background:${!nWinner?'#F59E0B':'#FCD34D'}" data-pct="${oPct}">
            <span>₹${Math.round(r.ov/1000)}K</span>
          </div>
        </div>
        <div class="bar-val" style="color:${!nWinner?'#F59E0B':'var(--muted)'}">₹${Math.round(r.ov).toLocaleString('en-IN')}</div>
      </div>
    </div>`;
  }).join('');

  requestAnimationFrame(() => {
    setTimeout(() => {
      document.querySelectorAll('.bar-fill').forEach(bar => {
        bar.style.width = bar.dataset.pct + '%';
      });
    }, 100);
  });
}

function fireConfetti() {
  const colors = ['#0F766E','#10B981','#F59E0B','#EF4444','#8B5CF6','#EC4899'];
  for (let i = 0; i < 60; i++) {
    const piece = document.createElement('div');
    piece.className = 'confetti-piece';
    piece.style.cssText = `
      left: ${Math.random()*100}vw;
      background: ${colors[Math.floor(Math.random()*colors.length)]};
      width: ${4+Math.random()*6}px;
      height: ${4+Math.random()*6}px;
      border-radius: ${Math.random()>.5?'50%':'2px'};
      animation-duration: ${1.5+Math.random()*2}s;
      animation-delay: ${Math.random()*.5}s;
      opacity: 1;
    `;
    document.body.appendChild(piece);
    piece.addEventListener('animationend', () => piece.remove());
  }
}

/* ── Wire animations around calculateTax ── */
const _origCalc = calculateTax;
calculateTax = function(e) {
  const btn = document.getElementById('calcBtn');
  if (e && btn) addRipple(btn, e);
  if (btn) btn.classList.add('loading');
  showProgress();
  setTimeout(() => {
    _origCalc();
    if (btn) btn.classList.remove('loading');
    finishProgress();
    setTimeout(animateAllCounters, 200);
    document.querySelectorAll('#resultPanel .card, #resultPanel > div').forEach((el, i) => {
      el.classList.add('reveal');
      el.style.transitionDelay = (i * 0.07) + 's';
      setTimeout(() => el.classList.add('visible'), 50 + i * 70);
    });
  }, 380);
};

/* Hook into renderResult to trigger donut */
const _origRenderResult = renderResult;
renderResult = function(r) {
  const html = _origRenderResult(r);
  setTimeout(() => {
    const baseTax = r.normalTaxAfterRebate || r.normalTax || 0;
    const surcharge = r.totalSurcharge || 0;
    const cess = r.cess || 0;
    const special = r.totalSpecialTax || 0;
    renderDonutChart(baseTax, surcharge, cess, special);
    if ((r.totalTax || 0) === 0 || (r.netPayable || 0) <= 0) {
      fireConfetti();
    }
  }, 500);
  return html;
};

calculateTax = (function(prev) {
  return function(e) {
    prev(e);
    setTimeout(() => {
      if (document.getElementById('compareResult').style.display !== 'none') {
        document.getElementById('regimeChartWrap').style.display = 'block';
      }
    }, 500);
  };
})(calculateTax);
</script>

<button class="help-btn" onclick="openHelp()" title="How to use this tool">?</button>
<div class="help-overlay" id="helpOverlay">
  <div class="help-modal">
    <div class="help-modal-head"><h3>How to Use — Income Tax Calculator</h3><button class="help-close" onclick="closeHelp()">&#10005;</button></div>
    <div class="help-modal-body"><div class="help-step"><div class="help-step-num">1</div><div class="help-step-body"><h4>Select Year</h4><p>Choose the year and assessee type (Individual, HUF, Firm, Company, etc.).</p></div></div><div class="help-step"><div class="help-step-num">2</div><div class="help-step-body"><h4>Enter Income</h4><p>Fill income under Salary, House Property, Business/Profession, Capital Gains, and Other Sources.</p></div></div><div class="help-step"><div class="help-step-num">3</div><div class="help-step-body"><h4>Add Deductions</h4><p>Enter 80C, 80D and other deductions (applicable under old regime).</p></div></div><div class="help-step"><div class="help-step-num">4</div><div class="help-step-body"><h4>View Result</h4><p>Choose Compare Both to see old and new regime side by side.</p></div></div><div class="help-step"><div class="help-step-num">5</div><div class="help-step-body"><h4>Advance Tax</h4><p>For Tax Year 2026-27, scroll down to see the advance tax schedule.</p></div></div><div class="help-tip">⚠️ For estimation only. Verify with the latest CBDT notifications and consult a CA for complex cases.</div></div>
  </div>
</div>
<script>function openHelp(){document.getElementById('helpOverlay').classList.add('open')}function closeHelp(){document.getElementById('helpOverlay').classList.remove('open')}document.getElementById('helpOverlay').addEventListener('click',function(e){if(e.target===this)closeHelp()})</script>
</body></html>"""

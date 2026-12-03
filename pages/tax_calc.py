# Split out of app.py on 03-Dec-2026. Code moved unchanged.
from pages.common import BASE_CSS


# ══════════════════════════════════════════════════════════════════════════════
#  INCOME TAX CALCULATOR — PY 2025-26 / AY 2026-27
# ══════════════════════════════════════════════════════════════════════════════


# ══════════════════════════════════════════════════════════════════════════════
#  INCOME TAX CALCULATOR — Multi-Year: PY 2023-24 to PY 2026-27
# ══════════════════════════════════════════════════════════════════════════════

TAX_CALC_T = r"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Income Tax Calculator – CA Toolkit</title>

<style>
""" + BASE_CSS + r"""
.nav-links{display:flex;gap:20px;list-style:none}
.nav-links a{text-decoration:none;color:var(--muted);font-size:13px;font-weight:500;transition:color .2s}
.nav-links a:hover{color:var(--brand)}

.hero{text-align:center;padding:44px 24px 32px;max-width:700px;margin:0 auto}
.hero-badge{display:inline-flex;align-items:center;gap:6px;background:#FFFBEB;
            color:#92400E;border:1px solid #FDE68A;border-radius:99px;
            padding:5px 14px;font-size:12px;font-weight:600;margin-bottom:18px}
h1{font-size:clamp(22px,3.5vw,34px);font-weight:800;line-height:1.15;letter-spacing:-.5px;margin-bottom:12px}
h1 em{font-style:normal;color:var(--accent)}
.hero p{font-size:14px;color:var(--muted);line-height:1.7;max-width:520px;margin:0 auto}

.main-wrap{max-width:1200px;margin:0 auto;padding:0 24px 48px}

.regime-toggle{display:flex;justify-content:center;gap:12px;margin-bottom:28px;flex-wrap:wrap}
.regime-btn{padding:10px 28px;border-radius:10px;border:2px solid var(--border);
            background:var(--white);font-family:inherit;font-size:13px;font-weight:700;
            cursor:pointer;transition:all .2s;color:var(--muted)}
.regime-btn.active{border-color:var(--brand);background:#EFF6FF;color:var(--brand);box-shadow:0 2px 12px rgba(29,78,216,.12)}
.regime-btn:hover{border-color:var(--brand)}

.calc-grid{display:grid;grid-template-columns:1fr 1fr;gap:20px;align-items:start}
@media(max-width:860px){.calc-grid{grid-template-columns:1fr}}
.card{background:var(--white);border-radius:var(--radius);border:1px solid var(--border);
      box-shadow:var(--shadow);overflow:hidden;margin-bottom:20px}
.card-head{padding:14px 20px;border-bottom:1px solid var(--border);
           display:flex;align-items:center;gap:10px}
.card-head .icon{width:32px;height:32px;border-radius:8px;display:flex;
                 align-items:center;justify-content:center;font-size:16px}
.card-head h2{font-size:14px;font-weight:700}
.card-head p{font-size:12px;color:var(--muted);margin-top:1px}
.card-body{padding:20px}

.section-title{font-size:12px;font-weight:700;color:var(--brand);text-transform:uppercase;
               letter-spacing:.06em;margin:16px 0 10px;padding-bottom:6px;
               border-bottom:1px solid var(--border);display:flex;align-items:center;gap:6px}
.section-title:first-child{margin-top:0}
.field{margin-bottom:12px}
label{display:block;font-size:11px;font-weight:600;text-transform:uppercase;
      letter-spacing:.04em;color:var(--muted);margin-bottom:4px}
.hint{font-size:10px;color:var(--muted);margin-top:3px;font-style:italic}
input[type=number]{width:100%;border:1.5px solid var(--border);border-radius:8px;
    padding:9px 12px;font-family:inherit;font-size:13px;color:var(--ink);
    background:var(--white);outline:none;transition:border-color .2s}
input[type=number]:focus{border-color:var(--brand)}
input[type=number]::-webkit-outer-spin-button,
input[type=number]::-webkit-inner-spin-button{-webkit-appearance:none;margin:0}
input[type=number]{-moz-appearance:textfield}
select{width:100%;border:1.5px solid var(--border);border-radius:8px;padding:9px 12px;
       font-family:inherit;font-size:13px;color:var(--ink);background:var(--white);outline:none}
.row2{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.row3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px}
@media(max-width:480px){.row2,.row3{grid-template-columns:1fr}}

.btn-calc{width:100%;background:var(--brand);color:#fff;border:none;border-radius:10px;
          padding:13px;font-family:inherit;font-size:14px;font-weight:700;cursor:pointer;
          transition:all .2s;display:flex;align-items:center;justify-content:center;gap:8px;
          margin-top:8px}
.btn-calc:hover{background:var(--brand-d);transform:translateY(-1px);box-shadow:0 4px 16px rgba(29,78,216,.2)}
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
.result-row.total .val{color:var(--brand);font-size:17px}
.result-row.refund .val{color:var(--green)}
.result-row.payable .val{color:var(--red)}
.result-row.sub{font-size:12px;padding:6px 0}
.result-row.sub .lbl{padding-left:16px;font-size:11px}
.result-row.sub .val{font-size:12px}

.compare-box{background:linear-gradient(135deg,#EFF6FF,#FFFBEB);border:2px solid var(--brand);
             border-radius:var(--radius);padding:20px;text-align:center;margin-top:16px}
.compare-box h3{font-size:14px;font-weight:800;margin-bottom:6px}
.compare-box .savings{font-size:28px;font-weight:800;color:var(--green);margin:8px 0}
.compare-box .regime-winner{font-size:13px;color:var(--muted)}
.compare-box .regime-winner strong{color:var(--ink)}
.compare-table{width:100%;margin-top:14px;font-size:12px;border-collapse:collapse}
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
.year-pill{padding:6px 14px;border-radius:8px;border:1.5px solid var(--border);background:var(--white);
           font-size:12px;font-weight:600;cursor:pointer;transition:all .2s;color:var(--muted);font-family:inherit}
.year-pill.active{border-color:var(--brand);background:#EFF6FF;color:var(--brand)}
.year-pill:hover{border-color:var(--brand)}
.year-pill .future-tag{font-size:9px;background:#FDE68A;color:#92400E;padding:1px 5px;border-radius:4px;margin-left:4px;font-weight:700}

.at-group-label{font-size:10px;font-weight:700;text-transform:uppercase;letter-spacing:.07em;color:var(--muted);margin:12px 0 6px;padding:3px 8px;background:var(--surface);border-radius:5px;display:inline-block}
.at-btn-row{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:4px}
.at-btn{padding:7px 13px;border:1.5px solid var(--border);border-radius:20px;background:#fff;font-size:12px;font-weight:500;color:var(--ink);cursor:pointer;transition:all .15s;white-space:nowrap;font-family:inherit}
.at-btn:hover{border-color:var(--brand);color:var(--brand);background:#EFF6FF}
.at-btn.active{border-color:var(--brand);background:var(--brand);color:#fff;font-weight:700;box-shadow:0 2px 8px rgba(37,99,235,.25)}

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
.at-table .due{font-weight:700;color:var(--brand)}
.at-table .pct{font-weight:800;font-size:14px;color:#1E40AF;text-align:center}
.at-table .cumul{font-size:11px;color:var(--muted)}
.at-table .amt-cell{font-weight:700;color:var(--ink);text-align:right}
.at-table tr.overdue td{background:#FEF2F2}
.at-table tr.upcoming td{background:#FFFBEB}
.at-table tr.done td{background:#F0FDF4}

.assessee-badge{display:inline-flex;align-items:center;gap:5px;padding:4px 12px;border-radius:20px;font-size:11px;font-weight:700;background:#EFF6FF;color:#1E40AF;margin-bottom:10px}

/* ═══════════════════════════════════════════
   ANIMATIONS & MICRO-INTERACTIONS
   ═══════════════════════════════════════════ */

/* ── Scroll-reveal cards ── */
.reveal{opacity:0;transform:translateY(28px);transition:opacity .55s cubic-bezier(.22,1,.36,1),transform .55s cubic-bezier(.22,1,.36,1)}
.reveal.visible{opacity:1;transform:translateY(0)}
.reveal-delay-1{transition-delay:.08s}
.reveal-delay-2{transition-delay:.16s}
.reveal-delay-3{transition-delay:.24s}
.reveal-delay-4{transition-delay:.32s}

/* ── Result panel slide-in ── */
@keyframes slideUp{from{opacity:0;transform:translateY(32px)}to{opacity:1;transform:translateY(0)}}
@keyframes fadeIn{from{opacity:0}to{opacity:1}}
.result-panel.show{animation:slideUp .5s cubic-bezier(.22,1,.36,1) forwards}
.result-row{animation:fadeIn .3s ease both}

/* ── Calculate button states ── */
.btn-calc{position:relative;overflow:hidden}
.btn-calc .btn-text{transition:opacity .2s}
.btn-calc .btn-spinner{position:absolute;display:none;width:18px;height:18px;border:2px solid rgba(255,255,255,.3);border-top-color:#fff;border-radius:50%;animation:spin .7s linear infinite}
@keyframes spin{to{transform:rotate(360deg)}}
.btn-calc.loading .btn-text{opacity:0}
.btn-calc.loading .btn-spinner{display:block}
.btn-calc .ripple{position:absolute;border-radius:50%;background:rgba(255,255,255,.35);transform:scale(0);animation:rippleAnim .55s linear;pointer-events:none}
@keyframes rippleAnim{to{transform:scale(4);opacity:0}}

/* ── Progress bar ── */
#calcProgress{position:fixed;top:0;left:0;width:0;height:3px;background:linear-gradient(90deg,var(--brand),#60A5FA,var(--green));z-index:9999;transition:width .35s ease;border-radius:0 3px 3px 0;box-shadow:0 0 8px rgba(37,99,235,.5)}

/* ── Number counter ── */
.count-anim{display:inline-block;transition:transform .1s}

/* ── Tax Donut Chart ── */
#taxChartWrap{margin-top:20px;padding:16px;background:#F9FAFB;border-radius:12px;border:1px solid var(--border)}
#taxChartWrap h3{font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:.05em;color:var(--muted);margin-bottom:14px;text-align:center}
.donut-container{display:flex;align-items:center;gap:20px;flex-wrap:wrap;justify-content:center}
.donut-svg{flex-shrink:0;filter:drop-shadow(0 4px 12px rgba(0,0,0,.08))}
.donut-legend{display:flex;flex-direction:column;gap:8px;min-width:140px}
.donut-legend-item{display:flex;align-items:center;gap:8px;font-size:12px}
.donut-dot{width:10px;height:10px;border-radius:50%;flex-shrink:0}
.donut-label{color:var(--muted);font-weight:500}
.donut-val{font-weight:700;color:var(--ink);margin-left:auto}
.donut-segment{transition:stroke-dasharray .8s cubic-bezier(.22,1,.36,1),stroke-dashoffset .8s cubic-bezier(.22,1,.36,1)}

/* ── Regime bar chart ── */
#regimeChartWrap{margin-top:16px;padding:16px;background:#F9FAFB;border-radius:12px;border:1px solid var(--border)}
#regimeChartWrap h3{font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:.05em;color:var(--muted);margin-bottom:14px;text-align:center}
.bar-chart{display:flex;flex-direction:column;gap:10px}
.bar-row{display:flex;align-items:center;gap:10px;font-size:12px}
.bar-label{width:90px;font-weight:600;color:var(--muted);font-size:11px;text-align:right;flex-shrink:0}
.bar-track{flex:1;height:22px;background:#E5E7EB;border-radius:6px;overflow:hidden;position:relative}
.bar-fill{height:100%;border-radius:6px;width:0;transition:width 1s cubic-bezier(.22,1,.36,1);display:flex;align-items:center;justify-content:flex-end;padding-right:8px}
.bar-fill span{font-size:10px;font-weight:700;color:#fff;white-space:nowrap}
.bar-val{width:90px;font-weight:700;font-size:11px;color:var(--ink);flex-shrink:0}

/* ── Confetti ── */
.confetti-piece{position:fixed;width:8px;height:8px;top:-10px;border-radius:2px;pointer-events:none;z-index:9998;animation:confettiFall linear forwards}
@keyframes confettiFall{0%{transform:translateY(0) rotate(0deg);opacity:1}100%{transform:translateY(110vh) rotate(720deg);opacity:0}}

/* ── Assessee button pop ── */
.at-btn{transition:all .18s cubic-bezier(.34,1.56,.64,1)}
.at-btn.active{transform:scale(1.05)}
.at-btn:active{transform:scale(.95)}

/* ── Input focus ring glow ── */
input[type=number]:focus{border-color:var(--brand);box-shadow:0 0 0 3px rgba(37,99,235,.12)}
select:focus{border-color:var(--brand);box-shadow:0 0 0 3px rgba(37,99,235,.12);outline:none}

/* ── Card hover lift ── */
.card{transition:box-shadow .25s,transform .25s}
.card:hover{box-shadow:0 8px 32px rgba(0,0,0,.10);transform:translateY(-2px)}

/* ── Year pill bounce ── */
.year-pill{transition:all .2s cubic-bezier(.34,1.56,.64,1)}
.year-pill.active{transform:scale(1.06)}

/* ── Regime btn pop ── */
.regime-btn{transition:all .2s cubic-bezier(.34,1.56,.64,1)}
.regime-btn.active{transform:scale(1.04)}

/* ── Result row stagger ── */
@keyframes rowIn{from{opacity:0;transform:translateX(-10px)}to{opacity:1;transform:translateX(0)}}
.result-row{animation:rowIn .3s ease both}

/* ── Total row pulse ── */
@keyframes totalPulse{0%{transform:scale(1)}50%{transform:scale(1.02)}100%{transform:scale(1)}}
.result-row.total{animation:rowIn .4s ease both, totalPulse .4s ease .5s}

/* ── Toast slide & bounce ── */
@keyframes toastIn{0%{transform:translateY(80px) scale(.9)}70%{transform:translateY(-4px) scale(1.02)}100%{transform:translateY(0) scale(1)}}
.toast.show{animation:toastIn .4s cubic-bezier(.34,1.56,.64,1) forwards}

/* ── Hero text shimmer on load ── */
@keyframes shimmer{0%{background-position:200% center}100%{background-position:-200% center}}
.hero-shimmer{background:linear-gradient(90deg,var(--brand) 0%,#60A5FA 40%,var(--brand) 80%);background-size:200% auto;-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;animation:shimmer 3s linear infinite}

/* ── Nav scroll shadow ── */
nav{transition:box-shadow .3s}
nav.scrolled{box-shadow:0 4px 24px rgba(0,0,0,.10)}

@media print{nav,footer,.hero,.regime-toggle,.card:first-child,.btn-calc,.btn-reset,.print-btn,.toast,.year-pills,#calcProgress{display:none!important}
             .result-panel{display:block!important}.calc-grid{display:block!important}
             .card{box-shadow:none!important;border:1px solid #ccc!important}}
</style></head><body>

<div id="calcProgress"></div>
<nav>
  <a href="/" class="logo">CA<span class="logo-dot"></span><span>Toolkit</span></a>
  <ul class="nav-links">
    <li><a href="#input">Calculator</a></li>
    <li><a href="#result-section">Results</a></li>
  </ul>
  <div class="nav-right">
    {% if username %}<div class="nav-user"><span class="nav-avatar">{{ username[0].upper() }}</span><strong>{{ username }}</strong><span class="badge b-{{ plan }}">{{ plan_label }}</span>{% if is_admin %}<span class="badge" style="background:#EDE9FE;color:#5B21B6">Admin</span>{% endif %}</div><div class="nav-sep"></div>{% if is_admin %}<a href="/admin" class="nav-btn ghost">⚙ Admin</a>{% endif %}{% endif %}
    <a href="/" class="nav-btn dash">⬅ Dashboard</a>
    {% if username %}<a href="/logout" class="nav-link">Sign out</a>{% else %}<a href="/login" class="nav-btn">Sign In →</a>{% endif %}
  </div>
</nav>

<section class="hero">
  <div class="hero-badge">🧮 Multi-Year · PY 2023-24 to PY 2026-27</div>
  <h1>Income Tax <em class="hero-shimmer">Calculator</em></h1>
  <p>Calculate tax under Old &amp; New Regime for any year from PY 2023-24 to PY 2026-27. Income under 5 heads, deductions, TDS/TCS — instant comparison with slab-wise breakup.</p>
</section>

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
        <div class="icon" style="background:#EFF6FF">👤</div>
        <div><h2>Basic Information</h2><p>Assessee details &amp; Assessment Year</p></div>
      </div>
      <div class="card-body">
        <div class="field">
          <label>Assessment Year</label>
          <div class="year-pills" id="yearPills">
            <button class="year-pill" onclick="setYear('2023-24')">PY 2023-24<br/><span style="font-size:10px;font-weight:400;color:var(--muted)">AY 2024-25</span></button>
            <button class="year-pill" onclick="setYear('2024-25')">PY 2024-25<br/><span style="font-size:10px;font-weight:400;color:var(--muted)">AY 2025-26</span></button>
            <button class="year-pill active" onclick="setYear('2025-26')">PY 2025-26<br/><span style="font-size:10px;font-weight:400;color:var(--muted)">AY 2026-27</span></button>
            <button class="year-pill" onclick="setYear('2026-27')">PY 2026-27<br/><span style="font-size:10px;font-weight:400;color:var(--muted)">AY 2027-28</span><span class="future-tag">Upcoming</span></button>
          </div>
          <div id="futureYearNote" style="display:none;margin-top:6px;padding:8px 12px;background:#FFFBEB;border:1px solid #FDE68A;border-radius:8px;font-size:11px;color:#92400E;font-weight:500">
            ⚠️ PY 2026-27 rates are based on Union Budget 2026 (no changes from PY 2025-26). Final rates subject to any future amendments.
          </div>
        </div>
        <div class="field">
          <label>Assessee Name <span style="font-weight:400;text-transform:none">(optional)</span></label>
          <input type="text" id="assesseeName" placeholder="e.g. Rajesh Kumar / ABC Pvt Ltd" style="border:1.5px solid var(--border);border-radius:8px;padding:9px 12px;font-family:inherit;font-size:13px;width:100%"/>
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

          <!-- Group: Individuals -->
          <div class="at-group-label">👤 Individual</div>
          <div class="at-btn-row">
            <button class="at-btn active" data-val="individual_below60" onclick="selectAssessee(this,'individual_below60')">Below 60 yrs</button>
            <button class="at-btn" data-val="individual_senior" onclick="selectAssessee(this,'individual_senior')">Senior (60–80)</button>
            <button class="at-btn" data-val="individual_supersenior" onclick="selectAssessee(this,'individual_supersenior')">Super Senior (80+)</button>
            <button class="at-btn" data-val="individual_nri" onclick="selectAssessee(this,'individual_nri')">NRI</button>
          </div>

          <!-- Group: HUF -->
          <div class="at-group-label">🏠 HUF</div>
          <div class="at-btn-row">
            <button class="at-btn" data-val="huf" onclick="selectAssessee(this,'huf')">HUF (Hindu Undivided Family)</button>
          </div>

          <!-- Group: Firm / LLP -->
          <div class="at-group-label">🤝 Firm / LLP</div>
          <div class="at-btn-row">
            <button class="at-btn" data-val="firm" onclick="selectAssessee(this,'firm')">Partnership Firm / LLP</button>
          </div>

          <!-- Group: Companies -->
          <div class="at-group-label">🏢 Company</div>
          <div class="at-btn-row">
            <button class="at-btn" data-val="company_domestic" onclick="selectAssessee(this,'company_domestic')">Domestic Co.</button>
            <button class="at-btn" data-val="company_foreign" onclick="selectAssessee(this,'company_foreign')">Foreign Co.</button>
            <button class="at-btn" data-val="company_mfg_new" onclick="selectAssessee(this,'company_mfg_new')">New Mfg Co. (115BAB)</button>
            <button class="at-btn" data-val="company_small" onclick="selectAssessee(this,'company_small')">Small Co. (115BA)</button>
          </div>

          <!-- Group: Others -->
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
              <div id="ageBadge" style="padding:8px 14px;background:#EFF6FF;border-radius:8px;font-size:12px;font-weight:600;color:#1E40AF;display:inline-block">Below 60 years</div>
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
          <div id="matInfo" style="padding:10px 14px;background:#EFF6FF;border:1px solid #BFDBFE;border-radius:8px;font-size:11px;color:#1E40AF;margin-top:4px">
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
        <div class="icon" style="background:#F0FDF4">💰</div>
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
            <div style="font-size:11px;font-weight:700;color:var(--brand);text-transform:uppercase;letter-spacing:.05em;margin:12px 0 8px;padding:4px 10px;background:#EFF6FF;border-radius:6px;display:inline-block">📅 Post-23 July 2024 (New Rates)</div>
          </div>
          <div class="row2">
            <div class="field">
              <label id="stcg111aLabel">STCG u/s 111A (equity, STT paid)</label>
              <input type="number" id="stcg111a" placeholder="0" min="0"/>
              <p class="hint" id="stcgRateHint">Rate varies by year</p>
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
              <p class="hint" id="ltcgRateHint">Rate &amp; exemption varies by year</p>
            </div>
            <div class="field">
              <label id="ltcgOtherLabel">LTCG — Other (property, debt etc.)</label>
              <input type="number" id="ltcgOther" placeholder="0" min="0"/>
              <p class="hint" id="ltcgOtherHint">Rate varies by year</p>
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
          <div style="margin-bottom:14px;padding:10px 14px;background:#EFF6FF;border:1px solid #BFDBFE;border-radius:8px;font-size:11px;color:#1E40AF">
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
        <div class="icon" style="background:#FFFBEB">🧾</div>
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
        <div class="icon" style="background:#FEF3C7">⚖️</div>
        <div><h2 id="matAmtCardTitle">MAT / AMT Computation</h2><p id="matAmtCardSub">Minimum Alternate Tax u/s 115JB / 115JC</p></div>
      </div>
      <div class="card-body">
        <!-- MAT (Companies) -->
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
        <!-- AMT (Non-companies) -->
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
        <div class="icon" style="background:#F5F3FF">🏦</div>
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
          <div class="icon" style="background:#ECFDF5">📊</div>
          <div><h2 id="resultTitle">Tax Computation</h2><p id="resultSubtitle"></p></div>
        </div>
        <div class="card-body">
          <div id="resultBody"></div>
          <!-- Donut chart -->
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

        <!-- Regime bar chart -->
        <div id="regimeChartWrap">
          <h3>📊 Visual Comparison</h3>
          <div class="bar-chart" id="regimeBarChart"></div>
        </div>

        <div class="card" style="margin-top:16px">
          <div class="card-head">
            <div class="icon" style="background:#EFF6FF">📊</div>
            <div><h2>New Regime — Detailed</h2></div>
          </div>
          <div class="card-body"><div id="newRegimeDetail"></div></div>
        </div>

        <div class="card" style="margin-top:16px">
          <div class="card-head">
            <div class="icon" style="background:#FFFBEB">📊</div>
            <div><h2>Old Regime — Detailed</h2></div>
          </div>
          <div class="card-body"><div id="oldRegimeDetail"></div></div>
        </div>

        <button class="print-btn" onclick="window.print()">🖨️ Print / Save PDF</button>
      </div>

      <div class="card" style="margin-top:16px" id="slabCard">
        <div class="card-head">
          <div class="icon" style="background:#F0FDF4">📋</div>
          <div><h2>Slab-wise Tax Breakup</h2><p id="slabRegimeLabel"></p></div>
        </div>
        <div class="card-body" id="slabBody"></div>
      </div>

      <div class="disclaimer" id="disclaimerBox">
        <strong>⚠ Disclaimer:</strong> This calculator is for estimation purposes only. Actual tax liability may differ
        based on specific exemptions, deductions, and interpretations. Always consult a qualified Chartered Accountant
        for final tax computation. Surcharge marginal relief is indicative. Special rate incomes (capital gains, winnings)
        are not eligible for Section 87A rebate.
      </div>
      <div class="disclaimer future" id="futureDisclaimer" style="display:none;margin-top:8px">
        <strong>📅 Future Year Note:</strong> PY 2026-27 (AY 2027-28) rates are based on the Union Budget 2026 which
        retained PY 2025-26 slab rates without changes. These rates are subject to any future amendments or notifications
        by the Government. Always verify with the latest Finance Act before finalizing.
      </div>

      <!-- ──── MAT/AMT RESULT IN RESULTS PANEL ──── -->
      <div id="matAmtResultCard" style="display:none;margin-top:16px">
        <div class="card">
          <div class="card-head">
            <div class="icon" style="background:#FEF3C7">⚖️</div>
            <div><h2 id="matAmtResTitle">MAT / AMT Summary</h2><p>Minimum Alternate Tax computation result</p></div>
          </div>
          <div class="card-body" id="matAmtResBody"></div>
        </div>
      </div>

      <!-- ──── ADVANCE TAX SCHEDULE (PY 2026-27 only) ──── -->
      <div id="advanceTaxCard" style="display:none;margin-top:16px">
        <div class="card">
          <div class="card-head">
            <div class="icon" style="background:#EFF6FF">📅</div>
            <div><h2>Advance Tax Schedule — PY 2026-27</h2><p>Instalment-wise liability u/s 208 &amp; 211</p></div>
          </div>
          <div class="card-body">
            <div style="padding:10px 14px;background:#EFF6FF;border:1px solid #BFDBFE;border-radius:8px;font-size:11px;color:#1E40AF;margin-bottom:14px">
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
          <div class="icon" style="background:#EFF6FF">📋</div>
          <div><h2 id="refSlabTitle">New Regime Slab Rates</h2><p id="refSlabSub"></p></div>
        </div>
        <div class="card-body" id="refSlabBody"></div>
      </div>
      <div class="card">
        <div class="card-head">
          <div class="icon" style="background:#FFFBEB">📋</div>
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
          <p class="hint" style="margin-top:10px">Senior citizens (60-80): exempt up to ₹3L. Super seniors (80+): exempt up to ₹5L. Rebate u/s 87A: up to ₹5L → max ₹12,500.</p>
        </div>
      </div>
      <div class="card">
        <div class="card-head">
          <div class="icon" style="background:#F5F3FF">📋</div>
          <div><h2>Special Rate Incomes</h2><p id="refSpecialSub"></p></div>
        </div>
        <div class="card-body" id="refSpecialBody"></div>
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
<div class="toast" id="toast"></div>

<script>
/* ═══════════════════════════════════════════════════════════════════════
   INCOME TAX CALCULATOR — Multi-Year Engine (Enhanced)
   PY 2023-24 | PY 2024-25 | PY 2025-26 | PY 2026-27 (upcoming)
   Features: All Assessee Types · MAT/AMT · Advance Tax Schedule
   ═══════════════════════════════════════════════════════════════════════ */

let currentRegime = 'new';
let currentYear = '2025-26';

/* ── ASSESSEE TYPE CONFIGURATION ──────────────────────────────────── */
const ASSESSEE_CFG = {
  // Individuals
  individual_below60:    { label:'Individual – Below 60', group:'individual', age:'below60', canAmt:true },
  individual_senior:     { label:'Individual – Senior Citizen (60–80)', group:'individual', age:'senior', canAmt:true },
  individual_supersenior:{ label:'Individual – Super Senior (80+)', group:'individual', age:'supersenior', canAmt:true },
  individual_nri:        { label:'Individual – NRI', group:'individual', age:'below60', isNRI:true, canAmt:true },
  // HUF
  huf:                   { label:'HUF', group:'individual', age:'below60', canAmt:true },
  // Firms / LLPs
  firm:                  { label:'Firm / LLP', group:'firm', flatRate:0.30, surchargeThreshold:1e7, surchargeRate:0.12, canAmt:true },
  // Companies
  company_domestic:      { label:'Domestic Company', group:'company', flatRate:0.22, surchargeThreshold:1e7, surchargeRateLow:0.07, surchargeRateHigh:0.12, canMat:true },
  company_foreign:       { label:'Foreign Company', group:'company', flatRate:0.40, surchargeRateLow:0.02, surchargeRateHigh:0.05, surchargeThreshold:1e7, canMat:true },
  company_mfg_new:       { label:'New Mfg Co. u/s 115BAB', group:'company', flatRate:0.15, surchargeRate:0.10, matRate:0.09, canMat:true },
  company_small:         { label:'Domestic Co. ≤₹400Cr (Sec 115BA)', group:'company', flatRate:0.25, surchargeRateLow:0.07, surchargeRateHigh:0.12, surchargeThreshold:1e7, canMat:true },
  // Others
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

  // ── Income panel visibility ──────────────────────────────────────
  document.getElementById('inc_individual').style.display = (isInd) ? 'block' : 'none';
  document.getElementById('inc_company').style.display    = isCo   ? 'block' : 'none';
  document.getElementById('inc_firm').style.display       = isFirm ? 'block' : 'none';
  document.getElementById('inc_coop').style.display       = isCoop ? 'block' : 'none';
  document.getElementById('inc_local').style.display      = isLocal? 'block' : 'none';

  // Card subtitle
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

  // ── Age badge for individuals ────────────────────────────────────
  const ageBadge = document.getElementById('ageBadge');
  if (ageBadge) {
    const ageMap = {
      individual_below60:'Below 60 years', individual_senior:'Senior Citizen (60–80)',
      individual_supersenior:'Super Senior Citizen (80+)', individual_nri:'Non-Resident (NRI)', huf:'HUF',
      aop_boi:'AOP / BOI', trust_aop:'Trust', artificial_person:'Juridical Person',
    };
    ageBadge.textContent = ageMap[t] || '';
  }

  // ── Show/hide Basic Info sub-sections ───────────────────────────
  document.getElementById('individualFields').style.display  = isInd  ? 'block' : 'none';
  document.getElementById('companyFields').style.display     = isCo   ? 'block' : 'none';
  document.getElementById('firmFields').style.display        = isFirm ? 'block' : 'none';
  document.getElementById('aopFields').style.display         = (isCoop || isLocal) ? 'block' : 'none';

  // ── Regime toggle visibility ─────────────────────────────────────
  const regimeToggle = document.querySelector('.regime-toggle');
  if (isCo || isFirm || isLocal) {
    regimeToggle.style.display = 'none';
    currentRegime = 'new';
  } else {
    regimeToggle.style.display = 'flex';
  }

  // ── Deductions card ──────────────────────────────────────────────
  const dc = document.getElementById('deductions-card');
  if (isCo || isFirm || isCoop || isLocal) {
    dc.style.display = 'none';
  } else {
    dc.style.display = 'block';
    dc.style.opacity = currentRegime === 'new' ? '0.4' : '1';
    dc.style.pointerEvents = currentRegime === 'new' ? 'none' : 'auto';
  }

  // ── B/F Capital Loss fields — only for individuals / HUF / AOP (not co/firm/coop/local) ──
  const bfLossEl = document.getElementById('bfLossSection');
  if (bfLossEl) bfLossEl.style.display = (isInd) ? 'block' : 'none';

  // ── MAT / AMT card ───────────────────────────────────────────────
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

  // ── NRI auto-set ─────────────────────────────────────────────────
  if (ac.isNRI) {
    const rs = document.getElementById('residentialStatus');
    if (rs) rs.value = 'nri';
  }

  computeMatAmt();
}

/* ── YEAR-SPECIFIC TAX CONFIGURATIONS ─────────────────────────────── */
const YEAR_CONFIG = {
  '2023-24': {
    label: 'Tax Year 2024-25',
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
    label: 'Tax Year 2025-26',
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
    label: 'Tax Year 2026-27',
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
    label: 'Tax Year 2027-28',
    ayLabel: 'AY 2027-28',
    isFuture: true,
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
/* Co-operative Society slabs */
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

  document.getElementById('futureYearNote').style.display = c.isFuture ? 'block' : 'none';

  if (!isTrans) {
    ['stcg111aPreJuly','ltcg112aPreJuly','ltcgOtherPreJuly'].forEach(id => {
      const el = document.getElementById(id);
      if (el) el.value = '';
    });
  }

  updateRefSlabs();
  document.getElementById('resultPanel').classList.remove('show');
  document.getElementById('preCalcInfo').style.display = 'block';
  // Hide advance tax card until recalculated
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
  const rebateInfo = c.rebateNew.limit >= 1200000
    ? 'Rebate u/s 87A: Income up to ₹' + (c.rebateNew.limit/100000) + ' lakh → zero tax (max rebate ₹' + c.rebateNew.max.toLocaleString('en-IN') + ').'
    : 'Rebate u/s 87A: Income up to ₹' + (c.rebateNew.limit/100000) + ' lakh → zero tax (max rebate ₹' + c.rebateNew.max.toLocaleString('en-IN') + ').';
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

// Compute marginal relief separately so it can be shown in detail
function calcMarginalRelief(normalTax, specialTax, totalIncome, surcharge, slabs, isNew, normalTaxable) {
  // Marginal relief: ensures that crossing a surcharge threshold doesn't leave
  // the taxpayer worse off than if they had earned just at the threshold.
  //
  // Standard ICAI formula for each threshold boundary T:
  //   maxAllowed = (taxAtT + lowerSurchargeAtT) + (actualIncome - T)
  //   where taxAtT = slab_tax_on_(T - specialIncomeGross) + specialTax
  //         lowerSurchargeAtT = taxAtT × rateBelow (rate that applied just below T)
  //   relief = max(0, actualTaxPlusSurcharge - maxAllowed)
  //
  // specialIncomeGross = gross LTCG + STCG income (kept constant at threshold)
  const specialIncomeGross = totalIncome - (normalTaxable !== undefined ? normalTaxable : 0);

  // Surcharge rates: {threshold: rate_BELOW_this_threshold}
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

    // Normal income if total GTI were exactly at threshold (keep special income same)
    const normalAtTh   = Math.max(0, th - specialIncomeGross);

    // Tax at threshold
    const taxAtThNormal  = calcSlabTax(normalAtTh, slabs).tax;
    const taxAtTh        = taxAtThNormal + specialTax;          // special rate tax stays same

    // Surcharge at the LOWER rate (rate applicable just below this threshold)
    const surchargeAtTh  = taxAtTh * lowerRate;

    // Maximum tax+surcharge the taxpayer should pay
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

  // Surcharge for companies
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
  // Only for PY 2026-27
  if (currentYear !== '2026-27') {
    document.getElementById('advanceTaxCard').style.display = 'none';
    return;
  }
  const netLiability = Math.max(0, totalTax - tdsPaid - tcsPaid);
  if (netLiability < 10000) {
    document.getElementById('advanceTaxCard').style.display = 'none';
    return;
  }

  // Instalments for PY 2026-27 (u/s 211)
  const today = new Date();
  const instalments = [
    { due: new Date('2026-06-15'), cumPct: 15,  pct: 15,  label: '1st Instalment' },
    { due: new Date('2026-09-15'), cumPct: 45,  pct: 30,  label: '2nd Instalment' },
    { due: new Date('2026-12-15'), cumPct: 75,  pct: 30,  label: '3rd Instalment' },
    { due: new Date('2027-03-15'), cumPct: 100, pct: 25,  label: '4th Instalment' },
  ];

  // For presumptive income assessees (Sec 44AD/44ADA) — single instalment
  const isPrespumptive = false; // could add toggle later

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

  let cumAmount = 0;
  instalments.forEach((inst, idx) => {
    const amt = Math.round(netLiability * inst.pct / 100);
    const cumAmt = Math.round(netLiability * inst.cumPct / 100);
    cumAmount = cumAmt;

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
      <tr style="background:#EFF6FF;font-weight:800">
        <td colspan="3" style="padding:10px;font-size:12px">Total Advance Tax</td>
        <td></td>
        <td class="amt-cell" style="color:var(--brand);font-size:13px">${fmt(netLiability)}</td>
      </tr>
    </tfoot>
  </table>`;

  h += `<div style="margin-top:12px;font-size:11px;color:var(--muted);line-height:1.7">
    <strong>📌 Notes:</strong>
    <ul style="margin:6px 0 0 16px;padding:0">
      <li>Instalments calculated on <em>estimated</em> total income for PY 2026-27.</li>
      <li>Assessees under Sec 44AD / 44ADA (presumptive) may pay <strong>entire advance tax by 15 March 2027</strong> (single instalment).</li>
      <li>Senior citizens (60+) with <em>no</em> business income are <strong>exempt</strong> from advance tax u/s 207.</li>
      <li>If advance tax paid &lt; 90% of assessed tax → interest u/s 234B @ 1%/month on shortfall.</li>
      <li>Shortfall in each instalment → interest u/s 234C @ 1%/month for 3 months (1 month for last instalment).</li>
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

  /* ── Read income from the right panel ── */
  let grossSalary=0, exemptAllow=0, stdDed=0, salaryIncome=0;
  let houseRaw=0, loanInt=0, houseIncome=0, houseLossCapped=0;
  let businessIncome=0;
  let stcg111a=0, stcgOther=0, ltcg112a=0, ltcgOther=0;
  let stcg111aPreJuly=0, ltcg112aPreJuly=0, ltcgOtherPreJuly=0;
  let ltcg112aPreJulyExemptAmt=0;
  let otherIncome=0, winnings=0;
  // B/F Capital Losses — Issue 1 fix: new inputs read here
  let bf_stcl=0, bf_ltcl=0;

  if (isInd) {
    grossSalary  = v('grossSalary');
    exemptAllow  = isNew ? 0 : v('exemptAllow');
    stdDed       = v('stdDeduction');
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
    // Issue 1 fix: read B/F carry-forward losses (always positive from user)
    bf_stcl      = Math.max(0, v('bf_stcl'));
    bf_ltcl      = Math.max(0, v('bf_ltcl'));

  } else if (isCo) {
    businessIncome= v('co_businessIncome');
    stcg111a     = v('co_stcg111a');
    stcgOther    = v('co_stcgOther');
    ltcg112a     = v('co_ltcg112a');
    ltcgOther    = v('co_ltcgOther');
    otherIncome  = v('co_otherIncome');
    // Sync book profit to MAT field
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

  // Deductions (only individuals, not companies/firms/coop/local)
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

    // Special rate taxes for company/firm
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
    // Co-operative society slabs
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

  if (isResident) {
    const rebateCfg = isNew ? c.rebateNew : c.rebateOld;
    if (normalTaxable <= rebateCfg.limit) {
      rebate87a = Math.min(normalTax, rebateCfg.max);
    }
  }
  normalTax = Math.max(0, normalTax - rebate87a);

  // ── Issue 2 fix: Guard negative CG inputs — user shouldn't enter negative here ──
  // Capture raw (possibly negative) values first so we can report current-year losses as C/F notes.
  const raw_stcg111a = stcg111a;
  const raw_stcgOther = stcgOther;
  const raw_ltcg112a  = ltcg112a;
  const raw_ltcgOther = ltcgOther;
  // Current-year STCL = sum of all negative CG fields (absolute value = loss to c/f next year)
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

  // ── Issue 1 fix: B/F Loss Set-off u/s 74 ──
  // Rule: STCL c/f can be set off against ANY capital gain (STCG or LTCG).
  //       LTCL c/f can ONLY be set off against LTCG.
  // We apply set-off in the most tax-efficient order:
  //   Step 1: Use B/F STCL against LTCG 112A first (highest-rate savings), then LTCG Other, then STCG 111A.
  //   Step 2: Use B/F LTCL against remaining LTCG 112A, then LTCG Other.
  // Gains are floored at 0 — losses cannot create negative taxable income under this head.
  let stcl_remaining = bf_stcl;
  let ltcl_remaining = bf_ltcl;

  // STCL set-off: absorb into LTCG 112A first (reduces special-rate tax)
  const stcl_vs_ltcg112a = Math.min(stcl_remaining, ltcg112a);
  ltcg112a      -= stcl_vs_ltcg112a;
  stcl_remaining -= stcl_vs_ltcg112a;
  // Then into LTCG Other
  const stcl_vs_ltcgOther = Math.min(stcl_remaining, ltcgOther);
  ltcgOther      -= stcl_vs_ltcgOther;
  stcl_remaining  -= stcl_vs_ltcgOther;
  // Then into LTCG Other (Pre-July if transitional)
  if (isTrans) {
    const stcl_vs_ltcgOtherPJ = Math.min(stcl_remaining, ltcgOtherPreJuly);
    ltcgOtherPreJuly -= stcl_vs_ltcgOtherPJ;
    stcl_remaining   -= stcl_vs_ltcgOtherPJ;
    const stcl_vs_ltcg112aPJ = Math.min(stcl_remaining, ltcg112aPreJuly);
    ltcg112aPreJuly -= stcl_vs_ltcg112aPJ;
    stcl_remaining  -= stcl_vs_ltcg112aPJ;
  }
  // Finally into STCG 111A
  const stcl_vs_stcg111a = Math.min(stcl_remaining, stcg111a);
  stcg111a       -= stcl_vs_stcg111a;
  stcl_remaining  -= stcl_vs_stcg111a;

  // LTCL set-off: only against LTCG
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
  // Store how much B/F loss was actually utilised and remaining c/f
  const bf_stcl_utilised = bf_stcl - stcl_remaining;
  const bf_ltcl_utilised = bf_ltcl - ltcl_remaining;
  const bf_stcl_cf = stcl_remaining;   // still to be carried forward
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

  surchargeNormal  = calcSurcharge(normalTax, totalIncome, isNew);
  surchargeSpecial = calcSurchargeCapped(totalSpecialTax, totalIncome);
  totalSurcharge   = surchargeNormal + surchargeSpecial;

  // Marginal relief: proper formula — if tax+surcharge exceeds tax-at-threshold + excess income
  // Note: 'slabs' is already declared above via const slabs = isNew ? c.newSlabs : getOldSlabs()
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

  // Assessee badge
  h += `<div class="assessee-badge">👤 ${ac.label || ''}</div>`;

  h += row('Gross Salary', fmt(r.grossSalary));
  if (!r.isNew && !r.isFlatRate) h += row('Less: Exempt Allowances', fmt(-r.exemptAllow), 'sub');
  if (!r.isFlatRate) h += row('Less: Standard Deduction (₹'+c.stdDeduction.toLocaleString('en-IN')+')', fmt(-r.stdDed), 'sub');
  h += row('Net Salary Income (Head 1)', fmt(r.salaryIncome));
  h += '<div style="height:6px"></div>';
  h += row('House Property Income (Head 2)', fmt(r.houseIncome));
  if (r.houseLossCapped < 0) h += row('Loss set-off (max ₹2L)', fmt(r.houseLossCapped), 'sub');
  h += row('Business Income (Head 3)', fmt(r.businessIncome));

  // Determine whether any CG or BF loss exists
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
  // B/F loss set-off display rows
  if (r.bf_stcl_utilised > 0) h += row('Less: B/F STCL set off u/s 74', fmt(-r.bf_stcl_utilised), 'sub');
  if (r.bf_ltcl_utilised > 0) h += row('Less: B/F LTCL set off u/s 74', fmt(-r.bf_ltcl_utilised), 'sub');

  // ── C/F note box: remaining B/F loss not absorbed + current-year fresh loss ──
  {
    const cfNotes = [];
    if (r.bf_stcl_cf > 0)
      cfNotes.push('Unadjusted B/F Short-Term Capital Loss of <strong>₹' + fmt(r.bf_stcl_cf) + '</strong> is still available to carry forward to the next year (can be set off against any capital gain).');
    if (r.bf_ltcl_cf > 0)
      cfNotes.push('Unadjusted B/F Long-Term Capital Loss of <strong>₹' + fmt(r.bf_ltcl_cf) + '</strong> is still available to carry forward to the next year (can only be set off against LTCG).');
    if (r.cy_stcl > 0)
      cfNotes.push('Current-year Short-Term Capital Loss of <strong>₹' + fmt(r.cy_stcl) + '</strong> will be carried forward to the next assessment year and can be set off against any capital gain (u/s 74). It can be carried forward for up to <strong>8 assessment years</strong>.');
    if (r.cy_ltcl > 0)
      cfNotes.push('Current-year Long-Term Capital Loss of <strong>₹' + fmt(r.cy_ltcl) + '</strong> will be carried forward to the next assessment year and can only be set off against Long-Term Capital Gains (u/s 74). It can be carried forward for up to <strong>8 assessment years</strong>.');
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
    if (r.rebate87a > 0) h += row('Less: Rebate u/s 87A', fmt(-r.rebate87a), 'sub');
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

  // Detailed explanation section
  const _baseTax = (r.normalTaxAfterRebate||0) + (r.totalSpecialTax||0);
  const _surchargeGross = (r.surchargeNormal||0) + (r.surchargeSpecial||0);
  const _mrAmt = r.marginalRelief||0;
  const _mrd = r.marginalReliefDetail||{};
  h += `<div style="margin-top:12px">
    <button onclick="var d=this.nextElementSibling;d.style.display=d.style.display==='none'?'block':'none';this.textContent=d.style.display==='block'?'▼ Hide Details':'▶ Show Detailed Explanation'"
      style="background:none;border:1px solid var(--brand);color:var(--brand);border-radius:6px;padding:6px 14px;font-size:12px;cursor:pointer;width:100%">▶ Show Detailed Explanation</button>
    <div style="display:none;background:#F0F9FF;border-radius:8px;padding:12px;margin-top:6px;font-size:12px;line-height:1.8">
      <b>📊 Step-by-step Tax Computation</b><br><br>
      <b>1. Income &amp; Base Tax</b><br>
      &nbsp;• Normal Taxable Income: ₹${fmt(r.normalTaxable||0)}<br>
      &nbsp;• Gross Total Income (GTI): ₹${fmt(r.totalIncome||0)}<br>
      &nbsp;• Normal slab tax: ₹${fmt(r.normalTaxAfterRebate||0)}${r.rebate87a ? ' (after 87A rebate)' : ''}<br>
      ${(r.totalSpecialTax||0) > 0 ? `&nbsp;• Capital gains tax (special rate): ₹${fmt(r.totalSpecialTax)}<br>` : ''}
      &nbsp;• <b>Total base tax: ₹${fmt(_baseTax)}</b><br><br>
      <b>2. Surcharge</b><br>
      &nbsp;• GTI ₹${fmt(r.totalIncome||0)} → surcharge bracket: ${(r.totalIncome||0)>50000000?'> ₹5Cr':(r.totalIncome||0)>20000000?'> ₹2Cr':(r.totalIncome||0)>10000000?'> ₹1Cr':(r.totalIncome||0)>5000000?'> ₹50L':'≤ ₹50L (Nil)'}<br>
      &nbsp;• Gross surcharge: ₹${fmt(_surchargeGross)}<br>
      ${_mrAmt > 0 ?
        `&nbsp;• <span style="color:#059669"><b>Marginal Relief applies! ₹${fmt(_mrAmt)}</b></span><br>
      &nbsp;&nbsp;&nbsp;Actual tax+surcharge (₹${fmt(_mrd.actualWithSurcharge||0)}) &gt; Max allowed (₹${fmt(_mrd.maxAllowed||0)}) by ₹${fmt(_mrAmt)}<br>
      &nbsp;&nbsp;&nbsp;Max allowed = Tax at ₹${fmt(_mrd.threshold||0)} threshold (₹${fmt((_mrd.taxAtTh||0)+(_mrd.surchargeAtTh||0))}) + Excess ₹${fmt(_mrd.excess||0)}`
        :
        `&nbsp;• Marginal Relief: <b>₹0 — not applicable</b><br>
      &nbsp;&nbsp;&nbsp;(Excess income above threshold >> surcharge amount)`}<br>
      &nbsp;• <b>Net surcharge: ₹${fmt(r.totalSurcharge||0)}</b><br><br>
      <b>3. Health &amp; Education Cess @ 4%</b><br>
      &nbsp;• 4% × ₹${fmt(_baseTax + (r.totalSurcharge||0))} = <b>₹${fmt(r.cess||0)}</b><br><br>
      <b>4. Total Tax Liability = ₹${fmt(r.totalTax||0)}</b>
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
      <div style="flex:1;min-width:120px;padding:12px;background:#EFF6FF;border-radius:10px;text-align:center">
        <div style="font-size:11px;color:var(--muted);margin-bottom:4px">Normal Tax</div>
        <div style="font-size:16px;font-weight:800;color:var(--brand)">${fmt(normalTax)}</div>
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
    document.getElementById('compareYearLabel').textContent = c.label + (c.isFuture ? ' (Estimated)' : '');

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

    document.getElementById('slabRegimeLabel').textContent = 'Tax Year ' + c.ayLabel.replace('AY ','');
    document.getElementById('slabBody').innerHTML =
      '<h3 style="font-size:13px;font-weight:700;margin-bottom:8px">🆕 New Regime Slabs</h3>' +
      renderSlabs(rNew) +
      '<div style="height:16px"></div>' +
      '<h3 style="font-size:13px;font-weight:700;margin-bottom:8px">📜 Old Regime Slabs</h3>' +
      renderSlabs(rOld);

    // Regime bar chart
    setTimeout(() => renderRegimeBarChart(rNew, rOld), 400);

    // Advance tax for 2026-27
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
      (result.name ? result.name + ' · ' : '') + c.label + (c.isFuture ? ' (Estimated)' : '');

    document.getElementById('resultBody').innerHTML = renderResult(result);
    document.getElementById('slabRegimeLabel').textContent = (isCo ? 'Company' : isFirm ? 'Firm/LLP' : (isNew ? 'New Regime' : 'Old Regime')) + ' · Tax Year ' + c.ayLabel.replace('AY ','');
    document.getElementById('slabBody').innerHTML = renderSlabs(result);

    // Advance tax for 2026-27
    renderAdvanceTaxSchedule(result.totalTax, result.tdsPaid, result.tcsPaid);
    renderMatAmtResult(result);
  }

  document.getElementById('futureDisclaimer').style.display = c.isFuture ? 'block' : 'none';

  panel.classList.add('show');
  preInfo.style.display = 'none';
  document.getElementById('slabCard').style.display = 'block';
  document.getElementById('result-section').scrollIntoView({ behavior: 'smooth', block: 'start' });
  toast('Tax calculated for ' + c.label + '!');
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
  // Reset assessee buttons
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

/* ── 1. Scroll reveal ── */
function initReveal() {
  const obs = new IntersectionObserver((entries) => {
    entries.forEach(e => { if (e.isIntersecting) { e.target.classList.add('visible'); obs.unobserve(e.target); } });
  }, { threshold: 0.08 });
  document.querySelectorAll('.reveal').forEach(el => obs.observe(el));
}
initReveal();

/* ── 2. Nav scroll shadow ── */
window.addEventListener('scroll', () => {
  document.querySelector('nav').classList.toggle('scrolled', window.scrollY > 10);
});

/* ── 3. Progress bar ── */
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

/* ── 4. Button ripple ── */
function addRipple(btn, e) {
  const rect = btn.getBoundingClientRect();
  const size = Math.max(rect.width, rect.height) * 2;
  const r = document.createElement('span');
  r.className = 'ripple';
  r.style.cssText = `width:${size}px;height:${size}px;left:${e.clientX - rect.left - size/2}px;top:${e.clientY - rect.top - size/2}px`;
  btn.appendChild(r);
  r.addEventListener('animationend', () => r.remove());
}

/* ── 5. Number counter ── */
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

/* ── 6. Donut chart ── */
const CIRC = 2 * Math.PI * 54; // 339.3
const DONUT_COLORS = ['#2563EB', '#F59E0B', '#10B981', '#EF4444'];
const DONUT_LABELS = ['Base Tax', 'Surcharge', 'Cess', 'Special Rate Tax'];
const DONUT_IDS    = ['donut-base', 'donut-surcharge', 'donut-cess', 'donut-special'];

function renderDonutChart(baseTax, surcharge, cess, specialTax) {
  const wrap = document.getElementById('taxChartWrap');
  const total = baseTax + surcharge + cess + specialTax;
  if (total <= 0) { wrap.style.display = 'none'; return; }
  wrap.style.display = 'block';

  const values = [baseTax, surcharge, cess, specialTax];
  document.getElementById('donut-center-val').textContent = '₹' + Math.round(total).toLocaleString('en-IN');

  // Build SVG segments — need 4 circles layered with correct dashoffset
  // Remove old special segment if exists
  const oldSpecial = document.getElementById('donut-special');
  if (oldSpecial) oldSpecial.remove();

  let offsetDeg = 0; // starts at top (adjusted by -85° in CSS)
  const ids = ['donut-base', 'donut-surcharge', 'donut-cess'];
  const colors = ['#2563EB', '#F59E0B', '#10B981'];
  const mainVals = [baseTax, surcharge, cess];

  // Also add special if needed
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

  let cumOffset = CIRC * 0.25; // start at top
  ids.forEach((id, i) => {
    const el = document.getElementById(id);
    if (!el) return;
    const pct = mainVals[i] / total;
    const dash = pct * CIRC;
    const gap  = CIRC - dash;
    el.setAttribute('stroke', colors[i]);
    // Animate after paint
    setTimeout(() => {
      el.style.strokeDasharray = `${dash} ${gap}`;
      el.style.strokeDashoffset = cumOffset;
    }, 80 + i * 60);
    cumOffset -= dash;
  });

  // Legend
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

/* ── 7. Regime bar chart ── */
function renderRegimeBarChart(rNew, rOld) {
  const wrap = document.getElementById('regimeChartWrap');
  const chart = document.getElementById('regimeBarChart');
  const maxVal = Math.max(rNew.totalTax, rOld.totalTax, 1);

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
        <div class="bar-label" style="color:#2563EB;font-size:10px">🆕 New</div>
        <div class="bar-track">
          <div class="bar-fill" style="background:${nWinner?'#2563EB':'#93C5FD'}" data-pct="${nPct}">
            <span>₹${Math.round(r.nv/1000)}K</span>
          </div>
        </div>
        <div class="bar-val" style="color:${nWinner?'#2563EB':'var(--muted)'}">₹${Math.round(r.nv).toLocaleString('en-IN')}</div>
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

  // Animate bars after DOM paint
  requestAnimationFrame(() => {
    setTimeout(() => {
      document.querySelectorAll('.bar-fill').forEach(bar => {
        bar.style.width = bar.dataset.pct + '%';
      });
    }, 100);
  });
}

/* ── 8. Confetti burst ── */
function fireConfetti() {
  const colors = ['#2563EB','#10B981','#F59E0B','#EF4444','#8B5CF6','#EC4899'];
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

/* ── Override calculateTax to wire animations ── */
const _origCalc = calculateTax;
calculateTax = function(e) {
  const btn = document.getElementById('calcBtn');

  // Ripple
  if (e && btn) addRipple(btn, e);

  // Spinner
  if (btn) btn.classList.add('loading');

  // Progress bar
  showProgress();

  // Small delay to show spinner, then compute
  setTimeout(() => {
    _origCalc();
    if (btn) btn.classList.remove('loading');
    finishProgress();

    // Counter animation
    setTimeout(animateAllCounters, 200);

    // Add reveal to result cards
    document.querySelectorAll('#resultPanel .card, #resultPanel > div').forEach((el, i) => {
      el.classList.add('reveal');
      el.style.transitionDelay = (i * 0.07) + 's';
      setTimeout(() => el.classList.add('visible'), 50 + i * 70);
    });

    // Wire up donut chart from result data
    // (called from calculateTax internals via hook below)

  }, 380);
};

/* Hook into renderResult to trigger donut */
const _origRenderResult = renderResult;
renderResult = function(r) {
  const html = _origRenderResult(r);
  // Schedule donut render
  setTimeout(() => {
    const baseTax = r.normalTaxAfterRebate || r.normalTax || 0;
    const surcharge = r.totalSurcharge || 0;
    const cess = r.cess || 0;
    const special = r.totalSpecialTax || 0;
    renderDonutChart(baseTax, surcharge, cess, special);

    // Confetti if zero tax
    if ((r.totalTax || 0) === 0 || (r.netPayable || 0) <= 0) {
      fireConfetti();
    }
  }, 500);
  return html;
};

/* Hook into calculateTax for regime bar chart */
const _origCmpRow = cmpRow;
let _lastRNew = null, _lastROld = null;
const _origCalcTax2 = calculateTax;
// Patch the compare path via renderResult hook on compare
const _origCalcTaxFinal = calculateTax;
calculateTax = (function(prev) {
  return function(e) {
    prev(e);
    // Regime bar chart rendered after compute
    setTimeout(() => {
      if (document.getElementById('compareResult').style.display !== 'none') {
        // bar chart data is set by calculateTax — read from compare table
        const rows = document.querySelectorAll('#compareBody tr');
        if (rows.length >= 3) {
          // parse from DOM (simpler than re-running compute)
          document.getElementById('regimeChartWrap').style.display = 'block';
        }
      }
    }, 500);
  };
})(calculateTax);

/* Store last comparison data for bar chart */
const _origCalculateTaxInner = window.calculateTax;

</script>
<a href="https://wa.me/918427651580" target="_blank" class="wa-float" title="WhatsApp Support"><svg viewBox="0 0 24 24"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413z"/></svg></a>

<button class="help-btn" onclick="openHelp()" title="How to use this tool">?</button>
<div class="help-overlay" id="helpOverlay">
  <div class="help-modal">
    <div class="help-modal-head"><h3>How to Use — Income Tax Calculator</h3><button class="help-close" onclick="closeHelp()">&#10005;</button></div>
    <div class="help-modal-body"><div class="help-step"><div class="help-step-num">1</div><div class="help-step-body"><h4>Select Year</h4><p>Choose the Assessment Year and assessee type (Individual, HUF, Firm, Company, etc.).</p></div></div><div class="help-step"><div class="help-step-num">2</div><div class="help-step-body"><h4>Enter Income</h4><p>Fill income under Salary, House Property, Business/Profession, Capital Gains, and Other Sources.</p></div></div><div class="help-step"><div class="help-step-num">3</div><div class="help-step-body"><h4>Add Deductions</h4><p>Enter 80C, 80D, HRA, and other deductions (applicable under old regime).</p></div></div><div class="help-step"><div class="help-step-num">4</div><div class="help-step-body"><h4>View Result</h4><p>Tax under old and new regime is compared automatically side by side.</p></div></div><div class="help-step"><div class="help-step-num">5</div><div class="help-step-body"><h4>Advance Tax</h4><p>Scroll down to see the quarterly advance tax schedule.</p></div></div><div class="help-tip">⚠️ For estimation only. Verify with the latest CBDT notifications and consult a CA for complex cases.</div></div>
  </div>
</div>
<script>function openHelp(){document.getElementById('helpOverlay').classList.add('open')}function closeHelp(){document.getElementById('helpOverlay').classList.remove('open')}document.getElementById('helpOverlay').addEventListener('click',function(e){if(e.target===this)closeHelp()})</script>
</body></html>"""

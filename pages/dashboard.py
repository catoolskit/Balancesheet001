# Split out of app.py on 03-Dec-2026. Redesigned 04-Dec-2026 (shared layout, richer dashboard).
# 05-Dec-2026: hero CTAs, "How access works" panel, premium pricing note, gentler card hover,
#              mobile-menu offset fix, validity date DD/MM/YYYY, anchor scroll offset,
#              compact hero, free-tools icon, pills hidden on phone, no duplicate upload count.
from pages.common import BASE_CSS, TOOL_CSS, TOOL_FOOTER


# ══════════════════════════════════════════════════════════════════════════════
#  DASHBOARD — tool selection homepage
#  Template variables (from routes_pages.dashboard): username, plan, plan_label,
#  is_admin, uploads_used, uploads_total, uploads_remaining, bar_pct, validity_end
#  NOTE: never write "{" directly followed by "#" in this file — Jinja reads it
#        as the start of a comment and the page fails (500 error).
# ══════════════════════════════════════════════════════════════════════════════

DASHBOARD_T = r"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Dashboard – CA Toolkit</title>
<style>
""" + BASE_CSS + TOOL_CSS + r"""
html,body{overflow-x:hidden}
html{scroll-behavior:smooth}

/* ── Mobile menu ── */
.dk-burger{display:none;background:none;border:none;cursor:pointer;padding:6px;border-radius:8px;
  color:var(--ink2);flex-direction:column;justify-content:center;gap:4px;margin-left:6px}
.dk-burger span{display:block;width:20px;height:2px;background:currentColor;border-radius:99px}
@media(max-width:900px){.dk-burger{display:flex}}
#mobileMenu{display:none;position:fixed;top:54px;left:0;right:0;background:#fff;
  border-bottom:1px solid var(--border);z-index:199;padding:10px 16px 14px;box-shadow:0 8px 24px rgba(15,118,110,.12)}
@media(min-width:769px){ #mobileMenu{top:62px}}
#mobileMenu.open{display:block}
#mobileMenu a{display:block;padding:10px 12px;font-size:14px;font-weight:500;color:var(--ink2);text-decoration:none;border-radius:8px}
#mobileMenu a:hover{background:var(--brand-l);color:var(--brand-d)}

/* ── Welcome banner ── */
.dk-hero{position:relative;overflow:hidden;border-bottom:1px solid var(--border);
  background:linear-gradient(120deg,#ECFDF5 0%,#F0FDFA 35%,#FFFFFF 65%,#FFF7ED 100%)}
.dk-hero::before{content:'';position:absolute;width:420px;height:420px;border-radius:50%;
  background:radial-gradient(circle,rgba(20,184,166,.16),transparent 70%);top:-180px;left:-120px;pointer-events:none}
.dk-hero::after{content:'';position:absolute;width:360px;height:360px;border-radius:50%;
  background:radial-gradient(circle,rgba(245,158,11,.12),transparent 70%);bottom:-200px;right:-80px;pointer-events:none}
.dk-head{position:relative;z-index:1;max-width:var(--tk-max);margin:0 auto;padding:24px 24px 26px;display:grid;
  grid-template-columns:minmax(0,1fr) minmax(0,380px);gap:32px;align-items:center}
@media(max-width:900px){.dk-head{grid-template-columns:1fr;gap:18px;padding:20px 18px 22px}}
.dk-hello{display:inline-flex;align-items:center;gap:6px;font-size:13px;font-weight:600;color:var(--brand-d);
  background:#fff;border:1px solid var(--brand-m);padding:5px 12px;border-radius:99px;box-shadow:0 1px 4px rgba(15,118,110,.08)}
.dk-title{font-family:var(--font-head);font-size:clamp(28px,3.8vw,42px);font-weight:800;letter-spacing:-1px;
  line-height:1.1;margin:14px 0 10px;color:var(--ink)}
.dk-title em{font-style:normal;color:var(--accent)}
.dk-sub{font-size:14.5px;color:var(--muted);line-height:1.7;max-width:600px}
.dk-ctas{display:flex;flex-wrap:wrap;gap:10px;margin-top:14px}
.dk-chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:16px}
.dk-chip{display:inline-flex;align-items:center;gap:6px;background:#fff;border:1px solid var(--border);
  border-radius:10px;padding:7px 12px;font-size:12px;color:var(--ink2);box-shadow:0 1px 3px rgba(0,0,0,.04)}
.dk-chip b{color:var(--brand-d);font-family:var(--font-head);font-size:13px}

/* ── Uploads / sign-in card ── */
.dk-usage{background:#fff;border:1px solid var(--border);border-radius:16px;box-shadow:0 10px 30px rgba(15,118,110,.10);
  padding:18px 20px;overflow:hidden;position:relative}
.dk-usage.lite{box-shadow:0 4px 16px rgba(15,118,110,.07)}
.dk-usage::before{content:'';position:absolute;top:0;left:0;right:0;height:3px;background:var(--tk-strip)}
.dk-usage-row{display:flex;align-items:center;gap:16px}
.dk-ring{flex-shrink:0}
.dk-usage h3{font-family:var(--font-head);font-size:16px;font-weight:800;color:var(--ink);margin-bottom:3px}
.dk-usage .dk-meta{font-size:12px;color:var(--muted);line-height:1.6}
.dk-usage-actions{display:flex;gap:8px;margin-top:14px;flex-wrap:wrap}
.dk-access{list-style:none;counter-reset:dka;margin:10px 0 2px}
.dk-access li{display:flex;gap:10px;align-items:flex-start;padding:6px 0;font-size:12.5px;color:var(--ink2);line-height:1.5}
.dk-access li::before{counter-increment:dka;content:counter(dka);min-width:22px;height:22px;border-radius:50%;
  background:var(--brand-l);color:var(--brand-d);border:1px solid var(--brand-m);font-size:11px;font-weight:700;
  display:flex;align-items:center;justify-content:center;flex-shrink:0}
.dk-access b{color:var(--ink);font-weight:600}
.dk-upgrade{display:inline-flex;align-items:center;gap:5px;background:var(--accent);color:#fff;
  padding:8px 16px;border-radius:99px;font-size:12.5px;font-weight:700;text-decoration:none;
  box-shadow:0 4px 14px rgba(245,158,11,.35);transition:transform .15s}
.dk-upgrade:hover{transform:translateY(-1px)}
.dk-btn{display:inline-flex;align-items:center;justify-content:center;gap:6px;background:var(--brand-d);color:#fff;
  padding:9px 16px;border-radius:10px;font-size:13px;font-weight:700;text-decoration:none;transition:background .2s}
.dk-btn:hover{background:var(--brand-dk)}
.dk-btn.ghost{background:var(--brand-l);color:var(--brand-d)}
.dk-btn.ghost:hover{background:var(--brand-m)}
.dk-btn.lg{padding:11px 20px;font-size:14px;border-radius:12px;box-shadow:0 4px 14px rgba(15,118,110,.22)}
.dk-btn.lg.ghost{background:#fff;border:1.5px solid var(--brand-m);box-shadow:none}
.dk-btn.lg.ghost:hover{background:var(--brand-l)}

/* ── Sections ── */
.dk-section{max-width:var(--tk-max);margin:0 auto;padding:30px 24px 4px;scroll-margin-top:66px}
@media(max-width:540px){.dk-section{padding:24px 18px 4px}}
.dk-sec-hd{display:flex;align-items:flex-end;justify-content:space-between;gap:12px;flex-wrap:wrap;margin-bottom:16px}
.dk-sec-title{display:flex;align-items:center;gap:12px}
.dk-sec-icon{width:38px;height:38px;border-radius:11px;display:flex;align-items:center;justify-content:center;font-size:18px;flex-shrink:0}
.dk-sec-title h2{font-family:var(--font-head);font-size:19px;font-weight:800;color:var(--ink);letter-spacing:-.3px}
.dk-sec-title p{font-size:12.5px;color:var(--muted);margin-top:1px}
.dk-pill{font-size:11.5px;font-weight:700;padding:5px 12px;border-radius:99px;
  background:var(--brand-l);color:var(--brand-d);border:1px solid var(--brand-m)}
@media(max-width:540px){.dk-pill{display:none}}
.dk-note{display:flex;align-items:center;justify-content:space-between;gap:10px 16px;flex-wrap:wrap;
  background:var(--brand-l);border:1px solid var(--brand-m);border-radius:12px;padding:10px 16px;
  margin:-4px 0 16px;font-size:12.5px;color:var(--ink2);line-height:1.6}
.dk-note b{color:var(--brand-d)}
.dk-note a{color:var(--brand-d);font-weight:700;text-decoration:none;white-space:nowrap}
.dk-note a:hover{text-decoration:underline}

/* ── Tool cards ── */
.dk-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px}
@media(max-width:1050px){.dk-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:540px){.dk-grid{grid-template-columns:1fr;gap:14px}}
.dk-card{position:relative;display:flex;flex-direction:column;background:#fff;border:1px solid var(--border);
  border-radius:16px;box-shadow:0 2px 8px rgba(15,23,42,.04);text-decoration:none;color:var(--ink);
  padding:20px 18px 16px;overflow:hidden;transition:border-color .22s,box-shadow .22s,transform .22s}
.dk-card::before{content:'';position:absolute;top:0;left:0;right:0;height:3px;background:var(--tk-strip)}
.dk-card:hover{border-color:var(--border2);transform:translateY(-3px);box-shadow:0 10px 26px rgba(15,118,110,.13)}
.dk-card:focus-visible{outline:2px solid var(--brand);outline-offset:2px}
.dk-card-top{display:flex;align-items:flex-start;justify-content:space-between;margin-bottom:14px}
.dk-icon{width:48px;height:48px;border-radius:14px;display:flex;align-items:center;justify-content:center;font-size:23px;
  background:var(--ic,#F0FDFA);transition:transform .22s}
.dk-card:hover .dk-icon{transform:scale(1.06)}
.dk-card h3{font-family:var(--font-head);font-size:15px;font-weight:700;line-height:1.3;color:var(--ink);margin-bottom:6px}
.dk-card p{font-size:12.5px;color:var(--muted);line-height:1.65;flex:1;margin-bottom:16px}
.dk-foot{display:flex;align-items:center;justify-content:space-between;padding-top:12px;border-top:1px dashed var(--border)}
.dk-feat{font-size:11px;color:var(--muted)}
.dk-open{display:inline-flex;align-items:center;gap:4px;font-size:12px;font-weight:700;color:var(--brand-d);
  background:var(--brand-l);padding:6px 12px;border-radius:99px;transition:background .2s,color .2s}
.dk-card:hover .dk-open{background:var(--brand-d);color:#fff}
.dk-lock{background:#F3F4F6!important;color:var(--muted)!important}

/* ── How it works ── */
.dk-steps{display:grid;grid-template-columns:1fr auto 1fr auto 1fr;gap:12px;align-items:center;
  background:#fff;border:1px solid var(--border);border-radius:16px;padding:18px 22px;box-shadow:0 2px 8px rgba(15,23,42,.04)}
@media(max-width:800px){.dk-steps{grid-template-columns:1fr}.dk-step-arrow{display:none}}
.dk-step{display:flex;align-items:center;gap:12px}
.dk-step-num{width:34px;height:34px;border-radius:50%;background:var(--brand-d);color:#fff;font-weight:800;
  display:flex;align-items:center;justify-content:center;font-size:14px;flex-shrink:0;box-shadow:0 3px 10px rgba(15,118,110,.3)}
.dk-step strong{display:block;font-size:13.5px;color:var(--ink)}
.dk-step small{font-size:11.5px;color:var(--muted)}
.dk-step-arrow{color:var(--brand-m);font-size:22px;font-weight:700}

/* ── Closing CTA ── */
.dk-cta{max-width:var(--tk-max);margin:24px auto 36px;padding:0 24px}
@media(max-width:540px){.dk-cta{padding:0 18px}}
.dk-cta-inner{display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap;
  background:linear-gradient(120deg,var(--brand-d),#0D9488);color:#fff;border-radius:16px;padding:20px 24px;
  box-shadow:0 10px 30px rgba(15,118,110,.25)}
.dk-cta-inner h3{font-family:var(--font-head);font-size:17px;font-weight:800;margin-bottom:3px}
.dk-cta-inner p{font-size:12.5px;color:rgba(255,255,255,.82)}
.dk-cta-btn{display:inline-flex;align-items:center;gap:6px;background:#fff;color:var(--brand-d);font-weight:700;
  font-size:13px;padding:10px 18px;border-radius:10px;text-decoration:none;white-space:nowrap}
.dk-cta-btn:hover{background:#F0FDFA}
</style></head><body>

<!-- ── NAV ── -->
<nav>
  <a href="/" class="logo">CA<span class="logo-dot"></span><span>Toolkit</span></a>
  <div class="tk-menu">
    <a href="/" class="nav-link" style="color:var(--brand-d);font-weight:600">Tools</a>
    <a href="/how-to-use" class="nav-link">How to Use</a>
    <a href="/pricing" class="nav-link">Pricing</a>
    <a href="/ca-tools-hub" class="nav-link">CA Tools Hub</a>
  </div>
  <div class="nav-right">
    {% if username %}
    <div class="nav-user">
      <span class="nav-avatar">{{ username[0].upper() }}</span>
      <strong>{{ username }}</strong>
      {% if plan_label %}<span class="badge b-{{ plan }}">{{ plan_label }}</span>{% endif %}
      {% if is_admin %}<span class="badge" style="background:#EDE9FE;color:#5B21B6">Admin</span>{% endif %}
    </div>
    <div class="nav-sep"></div>
    {% if is_admin %}<a href="/admin" class="nav-btn ghost">⚙ Admin</a>{% endif %}
    <a href="/logout" class="tk-signout">Sign out</a>
    {% else %}
    <a href="/login" class="nav-btn">Sign In →</a>
    {% endif %}
    <button class="dk-burger" id="hamburgerBtn" onclick="toggleMobileMenu()" aria-label="Open menu">
      <span></span><span></span><span></span>
    </button>
  </div>
</nav>
<div id="mobileMenu">
  <a href="/">⚡ Tools</a>
  <a href="/how-to-use">📖 How to Use</a>
  <a href="/pricing">💳 Pricing</a>
  <a href="/ca-tools-hub">🧰 CA Tools Hub</a>
  <a href="/story">✦ Our Story</a>
  {% if username %}
  {% if is_admin %}<a href="/admin">⚙ Admin Panel</a>{% endif %}
  <a href="/logout" style="color:var(--muted)">Sign out ({{ username }})</a>
  {% else %}
  <a href="/login" style="color:var(--brand-d);font-weight:700">Sign In →</a>
  {% endif %}
</div>

<!-- ── WELCOME BANNER ── -->
<div class="dk-hero">
  <header class="dk-head">
    <div>
      {% if username %}
      <span class="dk-hello">👋 Welcome back, {{ username }}</span>
      {% else %}
      <span class="dk-hello">🇮🇳 Made for Indian CAs &amp; accountants</span>
      {% endif %}
      <h1 class="dk-title">Your <em>CA Toolkit</em></h1>
      <p class="dk-sub">Year-end work in minutes — roll over balance sheets, reconcile GST, build balance sheets from trial balances and run every tax calculation in one place.</p>
      <div class="dk-ctas">
        <a href="#premium" class="dk-btn lg">⚡ View premium tools</a>
        <a href="#free" class="dk-btn lg ghost">Free calculators →</a>
      </div>
      <div class="dk-chips">
        <span class="dk-chip"><b>8</b> tools</span>
        <span class="dk-chip"><b>100%</b> formatting preserved</span>
        <span class="dk-chip"><b>&lt; 10 sec</b> per file</span>
        <span class="dk-chip">🔒 Files auto-deleted</span>
      </div>
    </div>

    {% if username %}
    {% set ring_col = '#DC2626' if uploads_remaining==0 else '#D97706' if uploads_remaining<=3 else '#0F766E' %}
    {% set ve = (validity_end or '')|string %}
    <div class="dk-usage">
      <div class="dk-usage-row">
        <svg class="dk-ring" width="78" height="78" viewBox="0 0 78 78">
          <circle cx="39" cy="39" r="30" fill="none" stroke="#E5E7EB" stroke-width="8"/>
          <circle cx="39" cy="39" r="30" fill="none" stroke="{{ ring_col }}" stroke-width="8" stroke-linecap="{{ 'round' if uploads_remaining > 0 else 'butt' }}"
                  stroke-dasharray="{{ ((100 - (bar_pct|float)) * 1.885)|round(1) }} 188.5" transform="rotate(-90 39 39)"/>
          <text x="39" y="38" text-anchor="middle" font-size="17" font-weight="800" fill="#111827" font-family="Inter,sans-serif">{{ uploads_remaining }}</text>
          <text x="39" y="52" text-anchor="middle" font-size="9" fill="#6B7280" font-family="Inter,sans-serif">left</text>
        </svg>
        <div>
          <h3>{{ uploads_remaining }} upload{{ 's' if uploads_remaining != 1 else '' }} remaining</h3>
          <div class="dk-meta">{{ uploads_used }} of {{ uploads_total }} used{% if ve %}<br/>{{ 'Expired on' if plan_expired else 'Valid till' }} {% if ve|length >= 10 and ve[4] == '-' %}{{ ve[8:10] }}/{{ ve[5:7] }}/{{ ve[:4] }}{% else %}{{ ve[:10] }}{% endif %}{% endif %}</div>
          {% if plan_expired %}<div class="dk-meta" style="color:#DC2626;font-weight:600">Plan expired — recharge to continue{% if uploads_unused %}. Your {{ uploads_unused }} unused upload{{ 's' if uploads_unused != 1 else '' }} will be added back{% endif %}</div>{% elif uploads_remaining == 0 %}<div class="dk-meta" style="color:#DC2626;font-weight:600">No uploads left — recharge to continue</div>{% endif %}
        </div>
      </div>
      <div class="dk-usage-actions">
        <a href="/pricing" class="dk-upgrade">⬆ Recharge / Upgrade</a>
        <a href="/how-to-use" class="dk-btn ghost" style="padding:8px 14px;font-size:12.5px">📖 How to use</a>
      </div>
    </div>
    {% else %}
    <div class="dk-usage lite">
      <h3>How access works</h3>
      <p class="dk-meta">Free calculators need no login. Premium tools need an account:</p>
      <ol class="dk-access">
        <li><span><b>Pick a plan</b> — from ₹60 for 10 uploads</span></li>
        <li><span><b>Pay by UPI</b>, send the screenshot on WhatsApp</span></li>
        <li><span><b>We create your account</b> — sign in and start</span></li>
      </ol>
      <div class="dk-usage-actions">
        <a href="/login" class="dk-btn">Sign In →</a>
        <a href="/pricing" class="dk-btn ghost">See plans</a>
      </div>
    </div>
    {% endif %}
  </header>
</div>

<!-- ── PREMIUM TOOLS ── -->
<section class="dk-section" id="premium">
  <div class="dk-sec-hd">
    <div class="dk-sec-title">
      <div class="dk-sec-icon" style="background:#FEF3C7">⚡</div>
      <div><h2>Premium tools</h2><p>Excel automation for audit &amp; year-end — 1 upload per file</p></div>
    </div>
    <span class="dk-pill">{% if username %}{{ uploads_remaining }} uploads left{% else %}🔒 Sign in required{% endif %}</span>
  </div>
  <div class="dk-note">
    {% if username %}
    <span><b>Each file processed uses 1 upload.</b> When you recharge, the new uploads are added to your balance.</span>
    <a href="/pricing">Recharge →</a>
    {% else %}
    <span><b>1 upload = 1 file processed.</b> Plans from ₹60 (10 uploads) to ₹1,000 (500 uploads) · 3-month validity · pay by UPI</span>
    <a href="/pricing">See all plans →</a>
    {% endif %}
  </div>
  <div class="dk-grid">

    <a href="{{ '/tool/converter' if username else '/login?next=/tool/converter' }}" class="dk-card">
      <div class="dk-card-top">
        <div class="dk-icon" style="--ic:#E0F2FE">📊</div>
        {% if username %}<span class="tk-badge premium">★ Premium</span>{% else %}<span class="tk-badge dk-lock">🔒 Sign in</span>{% endif %}
      </div>
      <h3>Balance Sheet Year-Shift</h3>
      <p>Roll a comparative balance sheet to the next year — CY moves to PY, CY is cleared, formulas restored and every date updated.</p>
      <div class="dk-foot"><span class="dk-feat">.xlsx · .xls · .xlsb</span><span class="dk-open">Open →</span></div>
    </a>

    <a href="{{ '/tool/gst-reconciliation' if username else '/login?next=/tool/gst-reconciliation' }}" class="dk-card">
      <div class="dk-card-top">
        <div class="dk-icon" style="--ic:#FEF3C7">📋</div>
        {% if username %}<span class="tk-badge premium">★ Premium</span>{% else %}<span class="tk-badge dk-lock">🔒 Sign in</span>{% endif %}
      </div>
      <h3>Sales Books vs GSTR-3B</h3>
      <p>Month-wise and state-wise difference report — your sales figures against Table 3.1 of every GSTR-3B PDF in a ZIP.</p>
      <div class="dk-foot"><span class="dk-feat">Sales + GSTR-3B ZIP</span><span class="dk-open">Open →</span></div>
    </a>

    <a href="{{ '/tool/tb-to-bs' if username else '/login?next=/tool/tb-to-bs' }}" class="dk-card">
      <div class="dk-card-top">
        <div class="dk-icon" style="--ic:#DCFCE7">🗂️</div>
        {% if username %}<span class="tk-badge premium">★ Premium</span>{% else %}<span class="tk-badge dk-lock">🔒 Sign in</span>{% endif %}
      </div>
      <h3>Balance Sheet from Trial Balance</h3>
      <p>Trial balance into your own BS template — accounts auto-mapped, you review, CY figures filled with zero formatting change.</p>
      <div class="dk-foot"><span class="dk-feat">TB + BS template</span><span class="dk-open">Open →</span></div>
    </a>

    <a href="{{ '/tool/tshape' if username else '/login?next=/tool/tshape' }}" class="dk-card">
      <div class="dk-card-top">
        <div class="dk-icon" style="--ic:#EDE9FE">📑</div>
        {% if username %}<span class="tk-badge premium">★ Premium</span>{% else %}<span class="tk-badge dk-lock">🔒 Sign in</span>{% endif %}
      </div>
      <h3>T-Shape BS Converter</h3>
      <p>T-shaped balance sheet into the comparative format — every annexure extracted and the PY column filled for you.</p>
      <div class="dk-foot"><span class="dk-feat">.xls · .xlsx</span><span class="dk-open">Open →</span></div>
    </a>

  </div>
</section>

<!-- ── FREE TOOLS ── -->
<section class="dk-section" id="free">
  <div class="dk-sec-hd">
    <div class="dk-sec-title">
      <div class="dk-sec-icon" style="background:var(--brand-l);color:var(--brand-d);font-weight:800">✓</div>
      <div><h2>Free tools</h2><p>Calculators for everyday CA work — no login, no uploads counted</p></div>
    </div>
    <span class="dk-pill">Always free</span>
  </div>
  <div class="dk-grid">

    <a href="/tool/pdf-to-tb" class="dk-card">
      <div class="dk-card-top"><div class="dk-icon" style="--ic:#FCE7F3">📄</div><span class="tk-badge free">Free</span></div>
      <h3>Trial Balance PDF → Excel</h3>
      <p>Tally / Busy / Marg trial balance PDF into a clean Excel — Debit and Credit columns, live SUM totals, no merged cells.</p>
      <div class="dk-foot"><span class="dk-feat">PDF → .xlsx</span><span class="dk-open">Open →</span></div>
    </a>

    <a href="/tool/tax-calculator" class="dk-card">
      <div class="dk-card-top"><div class="dk-icon" style="--ic:#E0E7FF">🧮</div><span class="tk-badge free">Free</span></div>
      <h3>Income Tax Calculator</h3>
      <p>Old vs new regime for every assessee type, PY 2023-24 to Tax Year 2026-27 — plus late fee, interest and ITR-U.</p>
      <div class="dk-foot"><span class="dk-feat">87A · MAT · 234A/B/C</span><span class="dk-open">Open →</span></div>
    </a>

    <a href="/tool/tds-calculator" class="dk-card">
      <div class="dk-card-top"><div class="dk-icon" style="--ic:#CCFBF1">📑</div><span class="tk-badge free">Free</span></div>
      <h3>TDS / TCS Calculator</h3>
      <p>IT Act 2025 (Sec 393 / 394) — new payment codes, rates, thresholds and late-deposit interest in one place.</p>
      <div class="dk-foot"><span class="dk-feat">IT Act 2025</span><span class="dk-open">Open →</span></div>
    </a>

    <a href="/tool/capital-gains-calculator" class="dk-card">
      <div class="dk-card-top"><div class="dk-icon" style="--ic:#FEF9C3">💰</div><span class="tk-badge free">Free</span></div>
      <h3>Capital Gains Calculator</h3>
      <p>LTCG / STCG with 12.5% vs 20%-with-indexation, CII, exemptions u/s 54 / 54EC / 54F and the zero-tax sale price.</p>
      <div class="dk-foot"><span class="dk-feat">CII · break-even</span><span class="dk-open">Open →</span></div>
    </a>

  </div>
</section>

<!-- ── HOW IT WORKS ── -->
<section class="dk-section">
  <div class="dk-steps">
    <div class="dk-step"><span class="dk-step-num">1</span><div><strong>Pick a tool</strong><small>Premium tools use 1 upload per file</small></div></div>
    <span class="dk-step-arrow">→</span>
    <div class="dk-step"><span class="dk-step-num">2</span><div><strong>Upload your file</strong><small>Your own template and format</small></div></div>
    <span class="dk-step-arrow">→</span>
    <div class="dk-step"><span class="dk-step-num">3</span><div><strong>Download in seconds</strong><small>Uploads deleted right away · result file within 1 hour</small>
</div></div>
  </div>
</section>

<!-- ── CLOSING CTA ── -->
<div class="dk-cta">
  <div class="dk-cta-inner">
    <div>
      <h3>🚀 Need a tool for your firm?</h3>
      <p>New tools are added regularly based on what CAs ask for. Tell us what would save you time.</p>
    </div>
    <a href="https://wa.me/918427651580" target="_blank" class="dk-cta-btn">💬 Suggest on WhatsApp</a>
  </div>
</div>

""" + TOOL_FOOTER + r"""

<script>
function toggleMobileMenu(){ document.getElementById('mobileMenu').classList.toggle('open'); }
document.addEventListener('click', function(e){
  var m = document.getElementById('mobileMenu'), b = document.getElementById('hamburgerBtn');
  if (m && m.classList.contains('open') && !m.contains(e.target) && !b.contains(e.target)) m.classList.remove('open');
});
</script>
</body></html>"""

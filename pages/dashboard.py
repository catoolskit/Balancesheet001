# Split out of app.py on 03-Dec-2026. Redesigned 04-Dec-2026 (shared layout, compact cards).
from pages.common import BASE_CSS, TOOL_CSS, TOOL_FOOTER


# ══════════════════════════════════════════════════════════════════════════════
#  DASHBOARD — tool selection homepage
#  Template variables (from routes_pages.dashboard): username, plan, plan_label,
#  is_admin, uploads_used, uploads_total, uploads_remaining, bar_pct, validity_end
# ══════════════════════════════════════════════════════════════════════════════

DASHBOARD_T = r"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Dashboard – CA Toolkit</title>
<style>
""" + BASE_CSS + TOOL_CSS + r"""
html,body{overflow-x:hidden}

/* ── Mobile menu ── */
.dk-burger{display:none;background:none;border:none;cursor:pointer;padding:6px;border-radius:8px;
  color:var(--ink2);flex-direction:column;justify-content:center;gap:4px;margin-left:6px}
.dk-burger span{display:block;width:20px;height:2px;background:currentColor;border-radius:99px}
@media(max-width:900px){.dk-burger{display:flex}}
#mobileMenu{display:none;position:fixed;top:60px;left:0;right:0;background:#fff;
  border-bottom:1px solid var(--border);z-index:199;padding:10px 16px 14px;box-shadow:0 8px 24px rgba(15,118,110,.12)}
#mobileMenu.open{display:block}
#mobileMenu a{display:block;padding:10px 12px;font-size:14px;font-weight:500;color:var(--ink2);
  text-decoration:none;border-radius:8px}
#mobileMenu a:hover{background:var(--brand-l);color:var(--brand-d)}

/* ── Header ── */
.dk-head{max-width:var(--tk-max);margin:0 auto;padding:22px 24px 6px;display:grid;
  grid-template-columns:minmax(0,1fr) minmax(0,420px);gap:24px;align-items:center}
@media(max-width:900px){.dk-head{grid-template-columns:1fr;gap:14px}}
.dk-trust{display:flex;flex-wrap:wrap;gap:4px 16px;margin-top:10px}
.dk-trust span{font-size:11.5px;color:var(--muted);white-space:nowrap}
.dk-trust span::before{content:"✓ ";color:var(--green);font-weight:700}

.dk-usage{background:var(--white);border:1px solid var(--border);border-radius:14px;
  box-shadow:var(--shadow);padding:14px 16px;overflow:hidden}
.dk-usage-top{display:flex;align-items:center;justify-content:space-between;gap:10px;margin-bottom:10px}
.dk-usage-top strong{font-family:var(--font-head);font-size:15px;color:var(--ink);font-weight:800}
.dk-usage-top strong small{font-size:12px;font-weight:600;color:var(--muted)}
.dk-bar{background:#F3F4F6;border-radius:99px;height:7px;overflow:hidden}
.dk-bar div{height:100%;border-radius:99px}
.dk-usage-sub{font-size:11.5px;color:var(--muted);margin-top:6px}
.dk-upgrade{display:inline-flex;align-items:center;gap:4px;background:var(--accent);color:#fff;
  padding:7px 14px;border-radius:99px;font-size:12px;font-weight:700;text-decoration:none;white-space:nowrap}
.dk-upgrade:hover{opacity:.92}
.dk-btn{display:inline-flex;align-items:center;justify-content:center;gap:6px;background:var(--brand-d);color:#fff;
  padding:9px 16px;border-radius:10px;font-size:13px;font-weight:700;text-decoration:none}
.dk-btn:hover{background:var(--brand-dk)}
.dk-btn.ghost{background:var(--brand-l);color:var(--brand-d)}

/* ── Sections & cards ── */
.dk-section{max-width:var(--tk-max);margin:0 auto;padding:18px 24px 6px}
.dk-sec-hd{display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin-bottom:12px}
.dk-sec-hd h2{font-family:var(--font-head);font-size:16px;font-weight:800;color:var(--ink)}
.dk-pill{font-size:11px;font-weight:700;padding:3px 11px;border-radius:99px;
  background:var(--brand-l);color:var(--brand-d);border:1px solid var(--brand-m)}

.dk-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
@media(max-width:1000px){.dk-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:520px){.dk-grid{grid-template-columns:1fr}}

.dk-card{display:flex;flex-direction:column;background:var(--white);border:1px solid var(--border);
  border-radius:14px;box-shadow:var(--shadow);overflow:hidden;text-decoration:none;color:var(--ink);
  transition:border-color .2s,box-shadow .2s,transform .2s}
.dk-card::before{content:'';display:block;height:3px;background:var(--tk-strip)}
.dk-card:hover{border-color:var(--brand);box-shadow:0 8px 24px rgba(15,118,110,.14);transform:translateY(-2px)}
.dk-body{padding:14px 16px;display:flex;flex-direction:column;flex:1}
.dk-top{display:flex;align-items:center;gap:10px;margin-bottom:8px}
.dk-icon{width:34px;height:34px;border-radius:9px;background:var(--brand-l);display:flex;
  align-items:center;justify-content:center;font-size:17px;flex-shrink:0}
.dk-card h3{font-family:var(--font-head);font-size:14px;font-weight:700;line-height:1.3;color:var(--ink)}
.dk-card p{font-size:12px;color:var(--muted);line-height:1.6;flex:1;margin-bottom:12px;
  display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.dk-foot{display:flex;align-items:center;justify-content:space-between}
.dk-lock{background:#F3F4F6;color:var(--muted)}
.dk-arrow{font-size:15px;color:var(--brand-d);font-weight:700;transition:transform .2s}
.dk-card:hover .dk-arrow{transform:translateX(3px)}

.dk-more{max-width:var(--tk-max);margin:0 auto;padding:16px 24px 34px;font-size:12.5px;color:var(--muted)}
.dk-more a{color:var(--brand-d);font-weight:600;text-decoration:none}
</style></head><body>

<!-- ── NAV (same as tool pages, without the "← Dashboard" button) ── -->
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

<!-- ── HEADER ── -->
<header class="dk-head">
  <div>
    <span class="tk-badge free">Made for Indian CAs</span>
    <h1 class="tk-title">Your <em>CA Toolkit</em></h1>
    <p class="tk-sub">Automation tools for year-end work — balance sheets, GST reconciliation, trial balances and tax calculators.</p>
    <div class="dk-trust">
      <span>Excel formatting preserved</span>
      <span>Files deleted after processing</span>
      <span>No data stored</span>
      <span>Nothing to install</span>
    </div>
  </div>

  {% if username %}
  <div class="dk-usage">
    <div class="dk-usage-top">
      <strong>⚡ {{ uploads_remaining }} <small>upload{{ 's' if uploads_remaining != 1 else '' }} remaining</small></strong>
      <a href="/pricing" class="dk-upgrade">⬆ Upgrade</a>
    </div>
    <div class="dk-bar">
      <div style="width:{{ bar_pct }}%;background:{{ '#DC2626' if uploads_remaining==0 else '#D97706' if uploads_remaining<=3 else '#059669' }}"></div>
    </div>
    <div class="dk-usage-sub">
      {{ uploads_used }} / {{ uploads_total }} used{% if validity_end %} · valid till {{ validity_end[:10] }}{% endif %}
      {% if uploads_remaining == 0 %} · <span style="color:#DC2626;font-weight:600">No uploads left — recharge to continue</span>{% endif %}
    </div>
  </div>
  {% else %}
  <div class="dk-usage">
    <div class="dk-usage-top"><strong>Sign in to use the premium tools</strong></div>
    <p style="font-size:12px;color:var(--muted);line-height:1.6;margin-bottom:12px">Accounts are created by the admin — message on WhatsApp to get access. The free calculators below need no login.</p>
    <div style="display:flex;gap:8px;flex-wrap:wrap">
      <a href="/login" class="dk-btn">Sign In →</a>
      <a href="https://wa.me/918427651580" target="_blank" class="dk-btn ghost">💬 Get access on WhatsApp</a>
    </div>
  </div>
  {% endif %}
</header>

<!-- ── PREMIUM TOOLS ── -->
<section class="dk-section" id="premium">
  <div class="dk-sec-hd">
    <h2>Premium tools</h2>
    <span class="dk-pill">{% if username %}1 upload per file · {{ uploads_remaining }} left{% else %}Sign in required{% endif %}</span>
  </div>
  <div class="dk-grid">

    <a href="{{ '/tool/converter' if username else '/login?next=/tool/converter' }}" class="dk-card">
      <div class="dk-body">
        <div class="dk-top"><div class="dk-icon">📊</div><h3>Balance Sheet Year-Shift</h3></div>
        <p>Roll a comparative balance sheet to the next year — CY moves to PY, CY is cleared, formulas and every date updated.</p>
        <div class="dk-foot">
          {% if username %}<span class="tk-badge premium">★ Premium</span>{% else %}<span class="tk-badge dk-lock">🔒 Sign in</span>{% endif %}
          <span class="dk-arrow">→</span>
        </div>
      </div>
    </a>

    <a href="{{ '/tool/gst-reconciliation' if username else '/login?next=/tool/gst-reconciliation' }}" class="dk-card">
      <div class="dk-body">
        <div class="dk-top"><div class="dk-icon">📋</div><h3>Sales Books vs GSTR-3B</h3></div>
        <p>Month-wise and state-wise difference report — your sales figures against Table 3.1 of every GSTR-3B PDF in a ZIP.</p>
        <div class="dk-foot">
          {% if username %}<span class="tk-badge premium">★ Premium</span>{% else %}<span class="tk-badge dk-lock">🔒 Sign in</span>{% endif %}
          <span class="dk-arrow">→</span>
        </div>
      </div>
    </a>

    <a href="{{ '/tool/tb-to-bs' if username else '/login?next=/tool/tb-to-bs' }}" class="dk-card">
      <div class="dk-body">
        <div class="dk-top"><div class="dk-icon">🗂️</div><h3>Balance Sheet from Trial Balance</h3></div>
        <p>Trial balance into your own BS template — accounts auto-mapped, you review, CY figures filled with zero formatting change.</p>
        <div class="dk-foot">
          {% if username %}<span class="tk-badge premium">★ Premium</span>{% else %}<span class="tk-badge dk-lock">🔒 Sign in</span>{% endif %}
          <span class="dk-arrow">→</span>
        </div>
      </div>
    </a>

    <a href="{{ '/tool/tshape' if username else '/login?next=/tool/tshape' }}" class="dk-card">
      <div class="dk-body">
        <div class="dk-top"><div class="dk-icon">📑</div><h3>T-Shape BS Converter</h3></div>
        <p>T-shaped balance sheet (.xls / .xlsx) into the comparative format — every annexure extracted and the PY column filled.</p>
        <div class="dk-foot">
          {% if username %}<span class="tk-badge premium">★ Premium</span>{% else %}<span class="tk-badge dk-lock">🔒 Sign in</span>{% endif %}
          <span class="dk-arrow">→</span>
        </div>
      </div>
    </a>

  </div>
</section>

<!-- ── FREE TOOLS ── -->
<section class="dk-section" id="free">
  <div class="dk-sec-hd">
    <h2>Free tools</h2>
    <span class="dk-pill">No login · no uploads counted</span>
  </div>
  <div class="dk-grid">

    <a href="/tool/pdf-to-tb" class="dk-card">
      <div class="dk-body">
        <div class="dk-top"><div class="dk-icon">📄</div><h3>Trial Balance PDF → Excel</h3></div>
        <p>Tally / Busy / Marg trial balance PDF into a clean Excel — Debit and Credit columns, live SUM totals, no merged cells.</p>
        <div class="dk-foot"><span class="tk-badge free">Free</span><span class="dk-arrow">→</span></div>
      </div>
    </a>

    <a href="/tool/tax-calculator" class="dk-card">
      <div class="dk-body">
        <div class="dk-top"><div class="dk-icon">🧮</div><h3>Income Tax Calculator</h3></div>
        <p>PY 2023-24 to Tax Year 2026-27 · old vs new regime for every assessee type, plus late fee, interest &amp; ITR-U.</p>
        <div class="dk-foot"><span class="tk-badge free">Free</span><span class="dk-arrow">→</span></div>
      </div>
    </a>

    <a href="/tool/tds-calculator" class="dk-card">
      <div class="dk-body">
        <div class="dk-top"><div class="dk-icon">📑</div><h3>TDS / TCS Calculator</h3></div>
        <p>IT Act 2025 (Sec 393 / 394) — payment codes, rates, thresholds and late-deposit interest.</p>
        <div class="dk-foot"><span class="tk-badge free">Free</span><span class="dk-arrow">→</span></div>
      </div>
    </a>

    <a href="/tool/capital-gains-calculator" class="dk-card">
      <div class="dk-body">
        <div class="dk-top"><div class="dk-icon">💰</div><h3>Capital Gains Calculator</h3></div>
        <p>LTCG / STCG with 12.5% vs 20%-with-indexation, CII, exemptions u/s 54 / 54EC / 54F and the zero-tax sale price.</p>
        <div class="dk-foot"><span class="tk-badge free">Free</span><span class="dk-arrow">→</span></div>
      </div>
    </a>

  </div>
</section>

<div class="dk-more">
  🚀 More tools are added regularly. Need something for your firm?
  <a href="https://wa.me/918427651580" target="_blank">Suggest it on WhatsApp →</a>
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

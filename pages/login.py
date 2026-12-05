# Split out of app.py on 03-Dec-2026. Code moved unchanged.
# 05-Dec-2026: shared layout (TOOL_NAV / TOOL_FOOTER / tk- cards); info message
#   (signed out); WhatsApp contact; "How access works" side card.
#   NOTE: never write "{" directly followed by "#" in this file (Jinja comment).
from pages.common import BASE_CSS, TOOL_CSS, TOOL_FOOTER, TOOL_NAV


LOGIN_T = """<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Sign in – CA Toolkit</title>
<style>
""" + BASE_CSS + TOOL_CSS + """
.lg-field{margin-bottom:14px}
.lg-field label{display:block;font-size:11px;font-weight:600;text-transform:uppercase;letter-spacing:.04em;
  color:var(--muted);margin-bottom:5px}
.lg-field input{width:100%;border:1.5px solid var(--border2);border-radius:10px;padding:11px 14px;font-family:inherit;
  font-size:14px;color:var(--ink);background:#fff;outline:none;transition:border-color .2s,box-shadow .2s}
.lg-field input:focus{border-color:var(--brand);box-shadow:0 0 0 3px rgba(13,148,136,.12)}
.lg-btn{width:100%;background:var(--brand-d);color:#fff;border:none;border-radius:10px;padding:12px;font-family:inherit;
  font-size:14px;font-weight:700;cursor:pointer;transition:background .2s;margin-top:4px}
.lg-btn:hover{background:var(--brand-dk)}
.lg-alert{padding:10px 14px;border-radius:10px;font-size:13px;margin-bottom:14px;line-height:1.6}
.lg-alert.err{background:#FEF2F2;border:1px solid #FECACA;color:#991B1B}
.lg-alert.ok{background:#ECFDF5;border:1px solid #A7F3D0;color:#065F46}
.lg-help{text-align:center;margin-top:14px;font-size:12.5px;color:var(--muted)}
.lg-help a{color:var(--brand-d);font-weight:600;text-decoration:none}
.lg-links{list-style:none}
.lg-links li{border-bottom:1px solid var(--border)}
.lg-links li:last-child{border:none}
.lg-links a{display:flex;justify-content:space-between;align-items:center;padding:9px 0;font-size:12.5px;
  color:var(--ink2);text-decoration:none;font-weight:500}
.lg-links a:hover{color:var(--brand-d)}
.lg-links a span{font-size:11px;color:var(--brand-d);font-weight:700}
</style></head><body>
""" + TOOL_NAV + """

<header class="tk-head">
  <span class="tk-badge free">Account</span>
  <h1 class="tk-title">Sign in to <em>CA Toolkit</em></h1>
  <p class="tk-sub">Premium tools need an account. The free calculators work without signing in.</p>
</header>

<main class="tk-main">
  <div class="tk-card">
    <div class="tk-card-head"><div><h2>Sign in</h2><p>Enter the username and password from your administrator</p></div></div>
    <div class="tk-card-body">
      {% if info %}<div class="lg-alert ok">{{ info }}</div>{% endif %}
      {% if error %}<div class="lg-alert err">{{ error }}</div>{% endif %}
      <form method="POST" action="/login">
        <input type="hidden" name="next" value="{{ next }}"/>
        <div class="lg-field"><label>Username</label>
          <input type="text" name="username" placeholder="Enter username" required autocomplete="username" autofocus/></div>
        <div class="lg-field"><label>Password</label>
          <input type="password" name="password" placeholder="Enter password" required autocomplete="current-password"/></div>
        <button class="lg-btn" type="submit">Sign In →</button>
      </form>
      <div class="lg-help">Forgot your password or need access? <a href="https://wa.me/918427651580" target="_blank">WhatsApp +91 84276 51580</a></div>
    </div>
  </div>

  <aside class="tk-side">
    <div class="tk-card">
      <div class="tk-card-head"><div><h2>How access works</h2><p>Accounts are created by the administrator</p></div></div>
      <div class="tk-card-body">
        <ul class="tk-steps">
          <li><div><strong>Pick a plan</strong><span>From ₹60 for 10 uploads · 3-month validity</span></div></li>
          <li><div><strong>Pay by UPI</strong><span>Send the screenshot on WhatsApp</span></div></li>
          <li><div><strong>Sign in and start</strong><span>Your account is set up within a few hours</span></div></li>
        </ul>
        <a href="/pricing" style="display:inline-block;margin-top:10px;font-size:12.5px;font-weight:700;color:var(--brand-d);text-decoration:none">See all plans →</a>
      </div>
    </div>
    <div class="tk-card">
      <div class="tk-card-head"><div><h2>Free tools — no sign-in</h2><p>No uploads counted</p></div></div>
      <div class="tk-card-body">
        <ul class="lg-links">
          <li><a href="/tool/tax-calculator">Income Tax Calculator <span>Open →</span></a></li>
          <li><a href="/tool/tds-calculator">TDS / TCS Calculator <span>Open →</span></a></li>
          <li><a href="/tool/capital-gains-calculator">Capital Gains Calculator <span>Open →</span></a></li>
          <li><a href="/tool/pdf-to-tb">Trial Balance PDF → Excel <span>Open →</span></a></li>
        </ul>
      </div>
    </div>
  </aside>
</main>

""" + TOOL_FOOTER + """
</body></html>"""
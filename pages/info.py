# Split out of app.py on 03-Dec-2026. Code moved unchanged.
# 05-Dec-2026: content accuracy pass (file handling, validity, tool list, MUNIM card).
# 05-Dec-2026: all five pages on the shared layout (TOOL_NAV / TOOL_FOOTER /
#   tk- cards, solid teal strips, no gradients, orange only for highlights).
#   Pricing gets an FAQ; Free plan CTA → WhatsApp (accounts are admin-created).
#   NOTE: never write "{" directly followed by "#" in this file (Jinja comment).
from pages.common import BASE_CSS, TOOL_CSS, TOOL_FOOTER, TOOL_NAV


INFO_CSS = """
.in-full{max-width:var(--tk-max);margin:0 auto;padding:6px 24px 32px}
.in-prose h3{font-family:var(--font-head);font-size:14.5px;font-weight:800;color:var(--brand-d);margin:20px 0 6px}
.in-prose h3:first-child{margin-top:0}
.in-prose p,.in-prose li{font-size:13.5px;line-height:1.8;color:#374151}
.in-prose ul{padding-left:20px;margin:6px 0}
.in-prose li{margin-bottom:4px}
.in-prose a{color:var(--brand-d);font-weight:600}
.in-warn{background:#FEF2F2;border-left:3px solid #EF4444;border-radius:8px;padding:10px 14px;font-size:13px;color:#991B1B;line-height:1.7}
.in-note{background:var(--brand-l);border:1px solid var(--brand-m);border-radius:10px;padding:11px 14px;font-size:12.5px;color:var(--brand-dk);line-height:1.7;margin-top:12px}
.in-quote{border-left:3px solid var(--brand-d);background:var(--brand-l);border-radius:0 10px 10px 0;padding:14px 18px;
  font-style:italic;font-size:14px;color:var(--ink2);line-height:1.8;margin:16px 0}
.in-quote cite{display:block;margin-top:8px;font-size:12px;font-style:normal;font-weight:700;color:var(--muted)}
.in-stats{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.in-stat{border:1px solid var(--border);border-radius:12px;padding:14px 10px;text-align:center;background:#fff}
.in-stat b{display:block;font-family:var(--font-head);font-size:22px;font-weight:800;color:var(--brand-d)}
.in-stat span{font-size:11.5px;color:var(--muted);line-height:1.4}
.in-tl{list-style:none;border-left:2px solid var(--border);margin-left:6px}
.in-tl li{position:relative;padding:0 0 16px 18px}
.in-tl li:last-child{padding-bottom:0}
.in-tl li::before{content:'';position:absolute;left:-6px;top:5px;width:10px;height:10px;border-radius:50%;background:var(--brand-d)}
.in-tl b{display:block;font-size:10.5px;text-transform:uppercase;letter-spacing:.06em;color:var(--brand-d);margin-bottom:2px}
.in-tl span{font-size:13px;color:var(--ink2);line-height:1.6}
.in-grid2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px;align-items:start}
.in-grid3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.in-grid4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
@media(max-width:1000px){.in-grid3,.in-grid4{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:900px){.in-grid2{grid-template-columns:1fr}}
@media(max-width:560px){.in-grid3,.in-grid4{grid-template-columns:1fr}}
.in-flow{display:flex;gap:10px;align-items:flex-start}
.in-num{min-width:28px;height:28px;border-radius:50%;background:var(--brand-d);color:#fff;font-weight:800;font-size:13px;
  display:flex;align-items:center;justify-content:center}
.in-flow strong{display:block;font-size:13.5px;color:var(--ink);margin-bottom:2px}
.in-flow p{font-size:12px;color:var(--muted);line-height:1.6}
.in-body{font-size:13px;color:var(--ink2);line-height:1.75;margin-bottom:10px}
.in-icon{width:38px;height:38px;border-radius:10px;display:flex;align-items:center;justify-content:center;font-size:19px;
  background:var(--brand-l);flex-shrink:0}
.in-head{display:flex;align-items:center;gap:12px}
.in-link{display:inline-flex;align-items:center;gap:6px;margin-top:14px;font-size:13px;font-weight:700;color:#fff;
  background:var(--brand-d);padding:9px 18px;border-radius:10px;text-decoration:none;transition:background .2s}
.in-link:hover{background:var(--brand-dk)}
.in-link.ghost{background:var(--brand-l);color:var(--brand-d)}
.in-link.ghost:hover{background:var(--brand-m)}
.in-feats{display:flex;flex-wrap:wrap;gap:6px;margin:12px 0 2px}
.in-feat{font-size:11.5px;font-weight:600;color:var(--brand-d);background:var(--brand-l);border:1px solid var(--brand-m);
  padding:3px 10px;border-radius:99px}
.in-muted{font-size:11.5px;color:var(--muted);margin-left:8px}
.tk-steps li div{font-size:12.5px;color:var(--ink2);line-height:1.6}
.pr-card{position:relative}
.pr-card.popular{border-color:var(--brand)}
.pr-pop{position:absolute;top:14px;right:14px;font-size:10px;font-weight:700;padding:3px 10px;border-radius:99px;
  background:var(--accent-vl);color:#92400E;letter-spacing:.04em;text-transform:uppercase}
.pr-name{font-size:11px;font-weight:700;color:var(--muted);text-transform:uppercase;letter-spacing:.06em;margin-bottom:6px}
.pr-price{font-family:var(--font-head);font-size:28px;font-weight:800;color:var(--ink);letter-spacing:-.02em}
.pr-up{font-size:13px;font-weight:700;color:var(--brand-d);margin-top:2px}
.pr-val{font-size:11.5px;color:var(--muted);margin:2px 0 10px}
.pr-cta{display:block;text-align:center;margin-top:12px;padding:9px;border-radius:9px;font-size:12.5px;font-weight:700;
  text-decoration:none;border:1.5px solid var(--brand-d);color:var(--brand-d);transition:background .2s,color .2s}
.pr-cta:hover,.pr-card.popular .pr-cta{background:var(--brand-d);color:#fff}
.pr-pay{display:grid;grid-template-columns:1fr 1fr;gap:12px}
@media(max-width:560px){.pr-pay{grid-template-columns:1fr}}
.pr-item{border:1px solid var(--border);border-radius:12px;padding:14px 16px;background:#fff}
.pr-item.upi{background:var(--brand-l);border-color:var(--brand-m)}
.pr-item small{display:block;font-size:10px;font-weight:700;text-transform:uppercase;letter-spacing:.06em;color:var(--muted);margin-bottom:5px}
.pr-item b{font-size:14px;color:var(--ink);word-break:break-all}
.pr-item a{color:var(--brand-d);text-decoration:none}
.pr-refund{font-size:12px;color:var(--muted);margin-top:12px;line-height:1.7}
.pr-refund strong{color:var(--red)}
"""


def _page(title, head_html, body_html):
    """Wrap page content in the shared layout."""
    return ("""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>""" + title + """ – CA Toolkit</title>
<style>
""" + BASE_CSS + TOOL_CSS + INFO_CSS + """
</style></head><body>
""" + TOOL_NAV + head_html + body_html + TOOL_FOOTER + """
</body></html>""")


_CONTACT = """<ul>
  <li>Email: <a href="mailto:sumitverma2880@gmail.com">sumitverma2880@gmail.com</a></li>
  <li>WhatsApp: <a href="https://wa.me/918427651580" target="_blank">+91 84276 51580</a></li>
</ul>"""


# ══════════════════════════════════════════════════════════════════════════════
#  PRIVACY PAGE  — /privacy
# ══════════════════════════════════════════════════════════════════════════════

PRIVACY_TEMPLATE = _page("Privacy Policy", """
<header class="tk-head">
  <span class="tk-badge free">🔒 Legal · Last updated December 2026</span>
  <h1 class="tk-title">Privacy <em>Policy</em></h1>
  <p class="tk-sub">We built CA Toolkit to save your time — not to sell your data. Here's exactly what we collect and why.</p>
</header>
""", """
<main class="tk-main">
  <div class="tk-card"><div class="tk-card-body in-prose">
    <h3>1. Data we collect</h3>
    <p>We collect only the minimum information needed to run the platform: your username for account creation, and uploaded Excel or PDF files solely to process your request. We do not collect your email unless you contact us directly.</p>

    <h3>2. File handling</h3>
    <ul>
      <li>Uploaded files are saved to the server's temporary storage only while they are being processed, and are deleted right after processing.</li>
      <li>Your result file is kept for up to 1 hour so you can download it, and is then deleted automatically.</li>
      <li>Files are never copied to permanent storage, never backed up, and never kept after deletion.</li>
      <li>No person opens your files — they are processed automatically and are never shared with any third party.</li>
    </ul>

    <h3>3. No ads · no tracking</h3>
    <p>CA Toolkit does not serve advertisements and does not use third-party tracking or analytics cookies. We do not sell your data — full stop.</p>

    <h3>4. Account data</h3>
    <p>Your username and plan information are stored securely in our database (Supabase/PostgreSQL). We do not store any payment card details — all payments are handled via UPI or direct bank transfer.</p>

    <h3>5. Account creation</h3>
    <p>Accounts on CA Toolkit are <strong>created only by the administrator</strong>. There is no self-registration. If you need access, contact us on WhatsApp or email and we will set up your account manually.</p>

    <h3>6. Plan validity</h3>
    <p>Paid plans are valid for 3 months from the date of purchase or recharge. After the validity date, premium tools are paused until you recharge. Any unused uploads are not lost — they are added back to your balance when you recharge. The free plan has no expiry.</p>

    <h3>7. Refund policy</h3>
    <div class="in-warn">No refund is issued once the first upload of a paid plan has been used. Unused credits on free plans are non-transferable. Please verify the tool works for your use case using your 2 free uploads before purchasing a plan.</div>

    <h3>8. Contact</h3>
    <p>For any privacy concerns or access requests, reach us at:</p>
    """ + _CONTACT + """
  </div></div>

  <aside class="tk-side">
    <div class="tk-card">
      <div class="tk-card-head"><div><h2>At a glance</h2><p>The short version</p></div></div>
      <div class="tk-card-body">
        <ul class="tk-checks">
          <li>Uploads deleted right after processing</li>
          <li>Result files deleted within 1 hour</li>
          <li>No ads, no tracking cookies</li>
          <li>No payment card data stored</li>
          <li>Accounts created by the admin only</li>
          <li>Unused uploads carry forward on recharge</li>
        </ul>
      </div>
    </div>
  </aside>
</main>
""")


# ══════════════════════════════════════════════════════════════════════════════
#  STORY PAGE  — /story
# ══════════════════════════════════════════════════════════════════════════════

STORY_TEMPLATE = _page("Our Story", """
<header class="tk-head">
  <span class="tk-badge free">✦ Our Story</span>
  <h1 class="tk-title">Built out of frustration — <em>and necessity</em></h1>
  <p class="tk-sub">Why a CA Article from Ludhiana spent weekends building automation tools that every CA firm in India needed.</p>
</header>
""", """
<main class="tk-main">
  <div class="tk-card"><div class="tk-card-body in-prose">
    <h3>The problem</h3>
    <p>Every financial year-end, CA firms across India face the same grind. A comparative balance sheet needs to be "rolled over" — current year figures become previous year, CY cells are cleared, and every single date reference in the file gets updated. For a typical CA firm handling 50–100 clients, this means days of repetitive, error-prone manual work. One wrong cell, one missed date, and the entire BS is wrong.</p>
    <p>Then there's the Trial Balance. After closing books in Tally, someone has to manually pick every figure and paste it into the CA-format balance sheet. Account by account. For every client. Every year.</p>

    <div class="in-quote">
      "I spent 3 hours rolling over one client's balance sheet manually — updating dates, copying PY figures, clearing CY cells. Then I looked at my list and saw 47 more clients waiting. That's when I decided to build the tool."
      <cite>— Sumit Verma, Article of G.D. Singla &amp; Co. &amp; Founder of CA Toolkit</cite>
    </div>

    <h3>The solution</h3>
    <p>CA Toolkit automates the repetitive, mechanical parts of CA work — the parts that don't require professional judgment, just time and patience. The year-shift tool does in 8 seconds what used to take 2–3 hours. The TB→BS tool does in minutes what used to take half a day.</p>
    <p>Every tool is built from real experience in a CA office, not from theory. If you've sat through a year-end close in a CA firm, you know exactly why these tools exist.</p>

    <h3>Who built this</h3>
    <p>CA Toolkit is built and maintained by <strong>Sumit Verma</strong>, a CA Article from Ludhiana, Punjab. Every tool on this platform comes from a real problem encountered while working in a CA firm — not from a product roadmap. If you have a repetitive CA task that you think could be automated, reach out.</p>
    """ + _CONTACT + """
  </div></div>

  <aside class="tk-side">
    <div class="tk-card">
      <div class="tk-card-head"><div><h2>In numbers</h2></div></div>
      <div class="tk-card-body">
        <div class="in-stats">
          <div class="in-stat"><b>3 hrs</b><span>saved per client on year-shift alone</span></div>
          <div class="in-stat"><b>8</b><span>tools live — 4 premium, 4 free</span></div>
          <div class="in-stat"><b>100%</b><span>formatting &amp; formulas preserved</span></div>
          <div class="in-stat"><b>&lt;10s</b><span>processing time per file</span></div>
        </div>
      </div>
    </div>
    <div class="tk-card">
      <div class="tk-card-head"><div><h2>How it grew</h2></div></div>
      <div class="tk-card-body">
        <ul class="in-tl">
          <li><b>March 2024</b><span>First version of the year-shift tool — built over a weekend, used internally for 50 clients.</span></li>
          <li><b>July 2024</b><span>TB→Balance Sheet tool started — solving the manual figure-picking problem after every Tally close.</span></li>
          <li><b>Jan 2025</b><span>GST Reconciliation tool added — Books vs GSTR 3B, month-wise and state-wise, in seconds.</span></li>
          <li><b>2025–26</b><span>Free tools added — Income Tax, TDS/TCS and Capital Gains calculators, and Trial Balance PDF → Excel. CA Toolkit goes public.</span></li>
          <li><b>Now</b><span>8 tools live, more coming. Every tool built from real CA office experience.</span></li>
        </ul>
      </div>
    </div>
  </aside>
</main>
""")


# ══════════════════════════════════════════════════════════════════════════════
#  HOW TO USE PAGE  — /how-to-use
# ══════════════════════════════════════════════════════════════════════════════

HOW_TO_USE_TEMPLATE = _page("How to Use", """
<header class="tk-head">
  <span class="tk-badge free">📖 Guide</span>
  <h1 class="tk-title">How to use <em>CA Toolkit</em></h1>
  <p class="tk-sub">Step-by-step instructions for every premium tool. No installation, no learning curve — just upload and download.</p>
</header>
""", """
<div class="in-full">
  <div class="tk-card" style="margin-bottom:24px">
    <div class="tk-card-head"><div><h2>General workflow — same for every tool</h2></div></div>
    <div class="tk-card-body">
      <div class="in-grid4">
        <div class="in-flow"><span class="in-num">1</span><div><strong>Get access</strong><p>Accounts are created by the administrator only. Contact us on WhatsApp or email to get your account set up.</p></div></div>
        <div class="in-flow"><span class="in-num">2</span><div><strong>Upload your file</strong><p>Excel or PDF. It is deleted from the server right after processing — never stored permanently.</p></div></div>
        <div class="in-flow"><span class="in-num">3</span><div><strong>Review &amp; confirm</strong><p>Some tools (like TB→BS) show an intermediate step to verify auto-mappings before generating.</p></div></div>
        <div class="in-flow"><span class="in-num">4</span><div><strong>Download within 1 hour</strong><p>Ready in seconds with formatting, formulas and print layout intact. Deleted automatically after 1 hour.</p></div></div>
      </div>
    </div>
  </div>

  <h2 class="tk-section-title">Premium tool guides</h2>
  <div class="in-grid2">

    <div class="tk-card">
      <div class="tk-card-head"><div class="in-head"><div class="in-icon">📊</div><div><h2>Balance Sheet Year-Shift</h2><p>Shifts CY→PY, clears CY, updates all dates — in under 10 seconds</p></div></div><span class="tk-badge premium">★ Premium</span></div>
      <div class="tk-card-body">
        <p class="in-body">Every comparative balance sheet needs a yearly "roll-over" — the CY column becomes PY, CY cells are cleared for new data, and every date reference is updated to the new financial year. Handles all date text formats ("31st March 2024", "31.03.2024", "Year ended March 31, 2024"), keeps formulas and removes external links.</p>
        <ul class="tk-steps">
          <li><div>Sign in and open <strong>Balance Sheet Year-Shift</strong></div></li>
          <li><div>Upload your comparative balance sheet (<strong>.xlsx, .xls or .xlsb</strong>)</div></li>
          <li><div>Enter the <strong>closing year</strong> (e.g. 2025) and the <strong>new year</strong> (e.g. 2026)</div></li>
          <li><div>Click <strong>Process</strong> — wait 5–10 seconds</div></li>
          <li><div>Download and check: CY blank, PY has old CY values, all dates updated ✓</div></li>
        </ul>
        <div class="in-note">💡 Formulas and formatting are preserved. A cell with a formula referencing another sheet keeps that formula — only the old CY value is cleared.</div>
        <a href="/tool/converter" class="in-link">Open Year-Shift →</a>
      </div>
    </div>

    <div class="tk-card">
      <div class="tk-card-head"><div class="in-head"><div class="in-icon">🗂️</div><div><h2>Balance Sheet from Trial Balance</h2><p>Reads your TB, classifies every account, fills your template</p></div></div><span class="tk-badge premium">★ Premium</span></div>
      <div class="tk-card-body">
        <p class="in-body">Reads your Trial Balance, auto-classifies every account into the correct BS/P&amp;L head (capital, borrowings, trade payables, fixed assets, etc.) and injects the aggregated values into your own template — without changing its formatting.</p>
        <ul class="tk-steps">
          <li><div>Sign in and open <strong>Balance Sheet from Trial Balance</strong></div></li>
          <li><div>Upload your <strong>Trial Balance</strong> (.xlsx or PDF) with account name + Dr/Cr columns</div></li>
          <li><div>Upload your <strong>BS template</strong> (.xlsx) with the CY column ready to fill</div></li>
          <li><div>Enter <strong>client name</strong> and <strong>financial year</strong>, click <strong>Analyse</strong></div></li>
          <li><div>Review the auto-mappings and <strong>override any that are wrong</strong></div></li>
          <li><div>Enter fixed asset and capital account movements if prompted</div></li>
          <li><div>Click <strong>Generate Balance Sheet</strong> and download ✓</div></li>
        </ul>
        <div class="in-note">💡 Only CY figures are filled in. If a cell had a formula (like a sum), it is overwritten with the calculated figure — review total cells if your template uses live formulas.</div>
        <a href="/tool/tb-to-bs" class="in-link">Open TB → BS →</a>
      </div>
    </div>

    <div class="tk-card">
      <div class="tk-card-head"><div class="in-head"><div class="in-icon">📋</div><div><h2>Sales Books vs GSTR-3B</h2><p>Month-wise, state-wise reconciliation in seconds</p></div></div><span class="tk-badge premium">★ Premium</span></div>
      <div class="tk-card-body">
        <p class="in-body">Compares sales as per books with your GSTR-3B returns. Parses every GSTR-3B PDF, matches the figures month by month and gives a complete difference report.</p>
        <ul class="tk-steps">
          <li><div>Sign in and open <strong>GST Reconciliation</strong></div></li>
          <li><div>Download the <strong>Sales Summary template</strong> and fill month-wise, state-wise sales from books</div></li>
          <li><div>Zip all 12 months of <strong>GSTR-3B PDFs</strong> (portal downloads) into one .zip</div></li>
          <li><div>Upload the <strong>Sales Summary</strong> and the <strong>GSTR-3B ZIP</strong>, click <strong>Reconcile</strong></div></li>
          <li><div>Download the report — differences highlighted, state-wise breakdown ✓</div></li>
        </ul>
        <div class="in-note">💡 Use the official portal PDFs, not scanned copies — the tool reads the PDF text.</div>
        <a href="/tool/gst-reconciliation" class="in-link">Open GST Reconciliation →</a>
      </div>
    </div>

    <div class="tk-card">
      <div class="tk-card-head"><div class="in-head"><div class="in-icon">📑</div><div><h2>T-Shape BS Converter</h2><p>T-shaped XLS / XLSX into a comparative balance sheet</p></div></div><span class="tk-badge premium">★ Premium</span></div>
      <div class="tk-card-body">
        <p class="in-body">Reads a T-shaped balance sheet (liabilities and assets side by side), extracts every annexure — capital, creditors, debtors, loans, fixed assets, cash &amp; bank and more — and fills the PY column of the standard comparative template. The CY column is left blank (yellow) for you to fill.</p>
        <ul class="tk-steps">
          <li><div>Sign in and open <strong>T-Shape BS Converter</strong></div></li>
          <li><div>Upload the <strong>T-shaped .xls or .xlsx</strong> file</div></li>
          <li><div>Optionally enter the <strong>client name</strong> as the output name</div></li>
          <li><div>Click <strong>Process</strong> — the format is detected automatically</div></li>
          <li><div>Download, verify the PY values, then fill the CY column ✓</div></li>
        </ul>
        <div class="in-note">💡 No separate mode needed — T-shaped files are routed automatically.</div>
        <a href="/tool/tshape" class="in-link">Open T-Shape Converter →</a>
      </div>
    </div>

  </div>

  <div class="tk-card" style="margin-top:24px">
    <div class="tk-card-body in-prose">
      <h3>Need help or access?</h3>
      <p>Accounts are created by the administrator only — there is no self-registration. For access or help with any tool, reach out directly:</p>
      """ + _CONTACT + """
    </div>
  </div>
</div>
""")


# ══════════════════════════════════════════════════════════════════════════════
#  CA TOOLS HUB PAGE  — /ca-tools-hub
# ══════════════════════════════════════════════════════════════════════════════

CA_TOOLS_HUB_TEMPLATE = _page("CA Tools Hub", """
<header class="tk-head">
  <span class="tk-badge free">🧰 CA Tools Hub</span>
  <h1 class="tk-title">Companion tools for <em>CA students &amp; firms</em></h1>
  <p class="tk-sub">Standalone products built alongside CA Toolkit — each solving a specific problem faced by CA students and practitioners.</p>
</header>
""", """
<div class="in-full">
  <div class="in-grid2">

    <div class="tk-card">
      <div class="tk-card-head"><div class="in-head"><div class="in-icon">📅</div><div><h2>Habit Tracker for CA Students</h2><p>Build consistent study habits for CA exams</p></div></div><span class="tk-badge free">Free</span></div>
      <div class="tk-card-body">
        <p class="in-body">CA preparation demands months of consistent, disciplined study. Log daily study hours, track subject-wise progress and build streaks that keep you accountable through Foundation, Intermediate and Final. Log revision, mock tests, ICAI material and practice questions, and see weekly completion at a glance. No distractions, no social feed.</p>
        <div class="in-feats">
          <span class="in-feat">✓ Daily habit logging</span><span class="in-feat">✓ Streak tracking</span>
          <span class="in-feat">✓ Subject-wise progress</span><span class="in-feat">✓ Works on mobile</span>
        </div>
        <a href="https://habit-tracker-9hcr.onrender.com" target="_blank" rel="noopener" class="in-link">Open Habit Tracker ↗</a>
        <span class="in-muted">Free · no login needed</span>
      </div>
    </div>

    <div class="tk-card">
      <div class="tk-card-head"><div class="in-head"><div class="in-icon" style="background:#071B49;color:#F4C430">🏪</div><div><h2>MUNIM Books — Accounting Software</h2><p>Offline accounting, GST billing and returns for small businesses</p></div></div><span class="tk-badge" style="background:#FEF3C7;color:#071B49">7-day free trial</span></div>
      <div class="tk-card-body">
        <p class="in-body">GST invoices, Ledger, Trial Balance, P&amp;L and Balance Sheet, plus GSTR-1 and GSTR-3B JSON for the GST portal — in one desktop app for Windows. Works 100% offline; all your data stays on your own computer at C:\\MUNIM\\. Internet is needed only to activate the licence.</p>
        <div class="in-feats">
          <span class="in-feat">✓ GST invoices (PDF)</span><span class="in-feat">✓ Trial Balance &amp; Balance Sheet</span>
          <span class="in-feat">✓ GSTR-1 &amp; GSTR-3B JSON</span><span class="in-feat">✓ 100% offline</span>
          <span class="in-feat">✓ Bill on your phone</span>
        </div>
        <a href="https://technicalmunim.vercel.app" target="_blank" rel="noopener" class="in-link" style="background:#071B49">Open MUNIM website ↗</a>
        <span class="in-muted">Windows only</span>
      </div>
    </div>

  </div>

  <div class="tk-card" style="margin-top:24px">
    <div class="tk-card-body in-prose">
      <h3>Request a tool</h3>
      <p>Every tool here comes from a real problem faced by CA students or practitioners. If you have a repetitive task that could be automated, or a tool that would genuinely help your CA preparation, reach out — the best ideas come from people in the field.</p>
      """ + _CONTACT + """
    </div>
  </div>
</div>
""")


# ══════════════════════════════════════════════════════════════════════════════
#  PRICING PAGE  — /pricing
# ══════════════════════════════════════════════════════════════════════════════

def _plan(name, price, uploads, validity, feats, cta_href, cta_text, popular=False):
    pop = '<span class="pr-pop">Most popular</span>' if popular else ''
    lis = "".join("<li>" + f + "</li>" for f in feats)
    return ('<div class="tk-card pr-card' + (' popular' if popular else '') + '"><div class="tk-card-body">' + pop +
            '<div class="pr-name">' + name + '</div><div class="pr-price">' + price + '</div>' +
            '<div class="pr-up">' + uploads + '</div><div class="pr-val">' + validity + '</div>' +
            '<ul class="tk-checks">' + lis + '</ul>' +
            '<a href="' + cta_href + '" class="pr-cta"' + (' target="_blank"' if cta_href.startswith('http') else '') + '>' + cta_text + '</a>' +
            '</div></div>')


PRICING_TEMPLATE = _page("Pricing", """
<header class="tk-head">
  <span class="tk-badge free">💳 Pricing</span>
  <h1 class="tk-title">Simple, <em>upload-based</em> pricing</h1>
  <p class="tk-sub">No subscriptions. Buy uploads when you need them — unused uploads are always added back when you recharge, even after your plan has expired.</p>
</header>
""", """
<div class="in-full">
  <div class="in-grid3">
    """ + _plan("Free", "₹0", "2 uploads", "Try it out · no expiry",
                ["All premium tools", "Up to 20 MB per file"],
                "https://wa.me/918427651580", "Ask for free account") + """
    """ + _plan("Starter", "₹60", "10 uploads", "3-month validity",
                ["All premium tools", "Up to 20 MB per file"], "#pay", "Buy via UPI ↓") + """
    """ + _plan("Standard", "₹130", "25 uploads", "3-month validity",
                ["All premium tools", "Priority support", "Up to 20 MB per file"], "#pay", "Buy via UPI ↓", popular=True) + """
    """ + _plan("Professional", "₹270", "60 uploads", "3-month validity",
                ["All premium tools", "Priority support", "Up to 20 MB per file"], "#pay", "Buy via UPI ↓") + """
    """ + _plan("Firm", "₹600", "150 uploads", "3-month validity",
                ["All premium tools", "WhatsApp support", "Up to 20 MB per file"], "#pay", "Buy via UPI ↓") + """
    """ + _plan("CA Firm", "₹1,000", "500 uploads", "3-month validity",
                ["All premium tools", "WhatsApp support", "Best for CA firms"], "#pay", "Buy via UPI ↓") + """
  </div>
</div>

<main class="tk-main" id="pay" style="scroll-margin-top:70px">
  <div class="tk-card">
    <div class="tk-card-head"><div><h2>How to purchase</h2><p>Pay by UPI, send the screenshot — your account is upgraded within a few hours</p></div></div>
    <div class="tk-card-body">
      <div class="pr-pay">
        <div class="pr-item upi"><small>💳 UPI ID</small><b>{{ contact_upi or 'sumit2615verma@okhdfcbank' }}</b></div>
        <div class="pr-item"><small>💬 WhatsApp</small><b><a href="https://wa.me/918427651580" target="_blank">+91 84276 51580</a></b></div>
      </div>
      <p class="pr-refund"><strong>No refund</strong> after the first upload of a paid plan is used · Plans are valid for 3 months · Unused uploads are added back when you recharge, even after expiry</p>
    </div>
  </div>
  <aside class="tk-side">
    <div class="tk-card">
      <div class="tk-card-head"><div><h2>Steps</h2></div></div>
      <div class="tk-card-body">
        <ul class="tk-steps">
          <li><div><strong>Pay the plan amount by UPI</strong><span>To the UPI ID shown</span></div></li>
          <li><div><strong>Send the screenshot on WhatsApp</strong><span>With your username (or the one you want)</span></div></li>
          <li><div><strong>Sign in and start</strong><span>Uploads added within a few hours</span></div></li>
        </ul>
      </div>
    </div>
  </aside>
</main>

<section class="tk-section">
  <h2 class="tk-section-title">Frequently asked questions</h2>
  <div class="tk-faq">
    <details><summary>What counts as one upload?</summary><p>One file processed by a premium tool — Year-Shift, GST Reconciliation, TB → Balance Sheet or T-Shape Converter.</p></details>
    <details><summary>How long is a plan valid?</summary><p>Paid plans are valid for 3 months from purchase or recharge. The free plan has no expiry.</p></details>
    <details><summary>What happens when my plan expires?</summary><p>Premium tools pause until you recharge. Your unused uploads are not lost — they are added back to your balance when you recharge.</p></details>
    <details><summary>Do the free calculators need a plan?</summary><p>No. Income Tax, TDS/TCS, Capital Gains and Trial Balance PDF → Excel are free and need no sign-in.</p></details>
    <details><summary>Can I get a refund?</summary><p>No refund is issued once the first upload of a paid plan has been used. Try the tools with your 2 free uploads first.</p></details>
    <details><summary>What happens to my files?</summary><p>Uploads are deleted right after processing and result files within 1 hour. See the <a href="/privacy">Privacy Policy</a>.</p></details>
  </div>
</section>
""")
# Split out of app.py on 03-Dec-2026. Code moved unchanged.
# 05-Dec-2026: content accuracy pass (layout unchanged):
#   Privacy — real file-handling wording (temp storage, uploads deleted right
#             after processing, result files within 1 hour), plan validity rule
#   How to Use — file formats match the tools, file-handling wording
#   Story — tool list matches the live site (8 tools)
#   CA Tools Hub — MUNIM card corrected (trial, link, features), card moved
#                  inside the grid, C:\\MUNIM\\ escape warning fixed (bug #3)
#   Pricing — Option B carry-forward wording, UPI fallback
from pages.common import BASE_CSS, _PAGE_FOOTER, _PAGE_NAV


# ══════════════════════════════════════════════════════════════════════════════
#  PRIVACY PAGE  — /privacy
# ══════════════════════════════════════════════════════════════════════════════

PRIVACY_TEMPLATE = """<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Privacy Policy – CA Toolkit</title>
<style>""" + BASE_CSS + """</style></head><body>
<nav>
  <a href="/" class="logo">CA<span class="logo-dot"></span><span>Toolkit</span></a>
  <div class="nav-right"><a href="/" class="nav-btn dash">← Back to Dashboard</a></div>
</nav>
<div class="page-wrap anim-up">
  <div class="page-hero">
    <div class="page-eyebrow">🔒 Legal</div>
    <h1 class="page-title">Privacy <em>Policy</em></h1>
    <p class="page-sub">We built CA Toolkit to save your time — not to sell your data. Here's exactly what we collect and why.</p>
    <p class="page-date">Last updated: December 2026</p>
  </div>
  <div class="page-divider"></div>
  <div class="page-section">
    <h2>1. Data We Collect</h2>
    <p>We collect only the minimum information needed to run the platform: your username for account creation, and uploaded Excel or PDF files solely to process your request. We do not collect your email unless you contact us directly.</p>
  </div>
  <div class="page-section">
    <h2>2. File Handling</h2>
    <ul>
      <li>Uploaded files are saved to the server's temporary storage only while they are being processed, and are deleted right after processing.</li>
      <li>Your result file is kept for up to 1 hour so you can download it, and is then deleted automatically.</li>
      <li>Files are never copied to permanent storage, never backed up, and never kept after deletion.</li>
      <li>No person opens your files — they are processed automatically and are never shared with any third party.</li>
    </ul>
  </div>
  <div class="page-section">
    <h2>3. No Ads · No Tracking</h2>
    <p>CA Toolkit does not serve advertisements and does not use third-party tracking or analytics cookies. We do not sell your data — full stop.</p>
  </div>
  <div class="page-section">
    <h2>4. Account Data</h2>
    <p>Your username and plan information are stored securely in our database (Supabase/PostgreSQL). We do not store any payment card details — all payments are handled via UPI or direct bank transfer.</p>
  </div>
  <div class="page-section">
    <h2>5. Account Creation</h2>
    <p>Accounts on CA Toolkit are <strong>created only by the administrator</strong>. There is no self-registration. If you need access, contact us on WhatsApp or email and we will set up your account manually.</p>
  </div>
  <div class="page-section">
    <h2>6. Plan Validity</h2>
    <p>Paid plans are valid for 3 months from the date of purchase or recharge. After the validity date, premium tools are paused until you recharge. Any unused uploads are not lost — they are added back to your balance when you recharge. The free plan has no expiry.</p>
  </div>
  <div class="page-section">
    <h2>7. Refund Policy</h2>
    <div class="warn">No refund is issued once the first upload of a paid plan has been used. Unused credits on free plans are non-transferable. Please verify the tool works for your use case using your 2 free uploads before purchasing a plan.</div>
  </div>
  <div class="page-section">
    <h2>8. Contact</h2>
    <p>For any privacy concerns or access requests, reach us at:</p>
    <ul>
      <li>Email: <a href="mailto:sumitverma2880@gmail.com">sumitverma2880@gmail.com</a></li>
      <li>WhatsApp: <a href="https://wa.me/918427651580">+91 84276 51580</a></li>
    </ul>
  </div>
</div>
<footer>
  <div class="ft-bottom" style="justify-content:center;background:#071812;border-top:1px solid #0D2E24;padding:14px 24px">
    <span class="ft-bottom-left">©2026 CA Toolkit · All Rights Reserved · <a href="/privacy" style="color:#6B7280;text-decoration:none">Privacy Policy</a></span>
  </div>
</footer>
<a href="https://wa.me/918427651580" target="_blank" class="wa-float" title="WhatsApp Support"><svg viewBox="0 0 24 24"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413z"/></svg></a>
</body></html>"""

# ══════════════════════════════════════════════════════════════════════════════
#  STORY PAGE  — /story
# ══════════════════════════════════════════════════════════════════════════════

STORY_TEMPLATE = """<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Our Story – CA Toolkit</title>
<style>""" + BASE_CSS + """
/* Story-specific extras */
.story-grid{display:grid;grid-template-columns:1fr 1fr;gap:48px;align-items:start;margin-bottom:48px}
@media(max-width:768px){.story-grid{grid-template-columns:1fr;gap:28px}}
.story-quote-block{background:linear-gradient(135deg,var(--brand-l),#E0F7F4);
  border-left:4px solid var(--brand-d);border-radius:0 14px 14px 0;
  padding:20px 24px;font-size:14.5px;font-style:italic;color:var(--ink2);line-height:1.8;margin:20px 0}
.story-quote-block cite{display:block;margin-top:10px;font-size:12px;font-style:normal;
  color:var(--muted);font-weight:700}
.stat-grid{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.stat-tile{background:var(--card);border:1.5px solid var(--border);border-radius:14px;
  padding:20px 16px;text-align:center;transition:border-color .2s,box-shadow .2s,transform .2s}
.stat-tile:hover{border-color:var(--brand);box-shadow:var(--shadow-md);transform:translateY(-3px)}
.stat-tile .si{font-size:28px;margin-bottom:8px}
.stat-tile .sn{font-family:var(--font-head);font-size:24px;font-weight:800;color:var(--brand-d);margin-bottom:3px}
.stat-tile .sl{font-size:11.5px;color:var(--muted);line-height:1.4}
.timeline{list-style:none;padding:0;border-left:2px solid var(--border);margin-left:12px}
.tl-item{position:relative;padding:0 0 28px 28px}
.tl-item:last-child{padding-bottom:0}
.tl-dot{position:absolute;left:-9px;top:4px;width:16px;height:16px;
  background:linear-gradient(135deg,var(--brand),var(--brand-d));border-radius:50%;
  border:2px solid white;box-shadow:0 0 0 2px var(--brand-m)}
.tl-label{font-size:10.5px;font-weight:700;color:var(--accent-d);text-transform:uppercase;
  letter-spacing:.06em;margin-bottom:4px}
.tl-text{font-size:13px;color:var(--ink2);line-height:1.7}
</style></head><body>
""" + _PAGE_NAV + """
<div class="page-wrap anim-up">
  <div class="page-hero">
    <div class="page-eyebrow">✦ Our Story</div>
    <h1 class="page-title">Built out of frustration — <em>and necessity</em></h1>
    <p class="page-sub">Why a CA Article from Ludhiana spent weekends building automation tools that every CA firm in India needed.</p>
  </div>
  <div class="page-divider"></div>

  <div class="story-grid">
    <div>
      <div class="page-section">
        <h2>The Problem</h2>
        <p>Every financial year-end, CA firms across India face the same grind. A comparative balance sheet needs to be "rolled over" — current year figures become previous year, CY cells are cleared, and every single date reference in the file gets updated. For a typical CA firm handling 50–100 clients, this means days of repetitive, error-prone manual work. One wrong cell, one missed date, and the entire BS is wrong.</p>
        <p>Then there's the Trial Balance. After closing books in Tally, someone has to manually pick every figure and paste it into the CA-format balance sheet. Account by account. For every client. Every year.</p>
      </div>
      <div class="story-quote-block">
        "I spent 3 hours rolling over one client's balance sheet manually — updating dates, copying PY figures, clearing CY cells. Then I looked at my list and saw 47 more clients waiting. That's when I decided to build the tool."
        <cite>— Sumit Verma, Article of G.D. Singla &amp; Co. &amp; Founder of CA Toolkit</cite>
      </div>
      <div class="page-section">
        <h2>The Solution</h2>
        <p>CA Toolkit automates the repetitive, mechanical parts of CA work — the parts that don't require professional judgment, just time and patience. The year-shift tool does in 8 seconds what used to take 2–3 hours. The TB→BS tool does in minutes what used to take half a day.</p>
        <p>Every tool is built from real experience in a CA office, not from theory. If you've sat through a year-end close in a CA firm, you know exactly why these tools exist.</p>
      </div>
    </div>
    <div>
      <div class="stat-grid" style="margin-bottom:28px">
        <div class="stat-tile anim-up anim-d1"><div class="si">⏱️</div><div class="sn">3 hrs</div><div class="sl">saved per client on year-shift alone</div></div>
        <div class="stat-tile anim-up anim-d2"><div class="si">📂</div><div class="sn">∞</div><div class="sl">CA templates supported — any format</div></div>
        <div class="stat-tile anim-up anim-d3"><div class="si">✅</div><div class="sn">100%</div><div class="sl">formatting &amp; formulas preserved</div></div>
        <div class="stat-tile anim-up anim-d4"><div class="si">⚡</div><div class="sn">&lt;10s</div><div class="sl">processing time per file</div></div>
      </div>
      <div class="page-section">
        <h2>How It Grew</h2>
        <ul class="timeline">
          <li class="tl-item"><div class="tl-dot"></div><div class="tl-label">March 2024</div><div class="tl-text">First version of the year-shift tool — built over a weekend, used internally for 50 clients.</div></li>
          <li class="tl-item"><div class="tl-dot"></div><div class="tl-label">July 2024</div><div class="tl-text">TB→Balance Sheet tool started — solving the manual figure-picking problem after every Tally close.</div></li>
          <li class="tl-item"><div class="tl-dot"></div><div class="tl-label">Jan 2025</div><div class="tl-text">GST Reconciliation tool added — Books vs GSTR 3B, month-wise and state-wise, in seconds.</div></li>
          <li class="tl-item"><div class="tl-dot"></div><div class="tl-label">2025–26</div><div class="tl-text">Free tools added — Income Tax, TDS/TCS and Capital Gains calculators, and Trial Balance PDF → Excel. CA Toolkit goes public.</div></li>
          <li class="tl-item"><div class="tl-dot"></div><div class="tl-label">Now</div><div class="tl-text">8 tools live, more coming. Every tool built from real CA office experience.</div></li>
        </ul>
      </div>
    </div>
  </div>

  <div class="page-divider"></div>
  <div class="page-section">
    <h2>Who Built This</h2>
    <p>CA Toolkit is built and maintained by <strong>Sumit Verma</strong>, a CA Article from Ludhiana, Punjab. Every tool on this platform comes from a real problem encountered while working in a CA firm — not from a product roadmap. If you have a repetitive CA task that you think could be automated, reach out.</p>
    <ul>
      <li>Email: <a href="mailto:sumitverma2880@gmail.com">sumitverma2880@gmail.com</a></li>
      <li>WhatsApp: <a href="https://wa.me/918427651580">+91 84276 51580</a></li>
    </ul>
  </div>
</div>
""" + _PAGE_FOOTER + """
</body></html>"""

# ══════════════════════════════════════════════════════════════════════════════
#  HOW TO USE PAGE  — /how-to-use
# ══════════════════════════════════════════════════════════════════════════════

HOW_TO_USE_TEMPLATE = """<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>How to Use – CA Toolkit</title>
<style>""" + BASE_CSS + """
/* How-to-use page extras */
.tool-guide{background:var(--card);border:1.5px solid var(--border);border-radius:var(--radius);
  padding:28px 28px 24px;margin-bottom:28px;position:relative;overflow:hidden;
  transition:border-color .22s,box-shadow .22s,transform .2s}
.tool-guide:hover{border-color:var(--brand);box-shadow:var(--shadow-md);transform:translateY(-3px)}
.tool-guide::before{content:'';position:absolute;top:0;left:0;right:0;height:3.5px;
  background:var(--tg-grad,linear-gradient(90deg,var(--brand),var(--brand-d)))}
.tg-header{display:flex;align-items:center;gap:14px;margin-bottom:16px}
.tg-icon{font-size:28px;width:52px;height:52px;border-radius:13px;
  display:flex;align-items:center;justify-content:center;flex-shrink:0;
  box-shadow:0 2px 8px rgba(0,0,0,.08)}
.tg-tag{display:inline-flex;align-items:center;font-size:10px;font-weight:700;
  padding:3px 10px;border-radius:99px;margin-bottom:6px;letter-spacing:.04em}
.tg-title{font-family:var(--font-head);font-size:17px;font-weight:800;color:var(--ink);margin-bottom:4px}
.tg-sub{font-size:12.5px;color:var(--muted);line-height:1.6}
.tg-body{font-size:13px;color:var(--ink2);line-height:1.8;margin-bottom:16px}
.tg-body strong{color:var(--ink);font-weight:600}
.tg-steps{list-style:none;padding:0;counter-reset:step;margin-bottom:18px}
.tg-steps li{display:flex;gap:12px;align-items:flex-start;padding:10px 0;
  border-bottom:1px solid var(--border);font-size:13px;color:var(--ink2);line-height:1.6}
.tg-steps li:last-child{border:none;padding-bottom:0}
.tg-steps li::before{counter-increment:step;content:counter(step);
  min-width:24px;height:24px;background:linear-gradient(135deg,var(--brand),var(--brand-d));
  color:#fff;border-radius:50%;display:flex;align-items:center;justify-content:center;
  font-size:11px;font-weight:800;flex-shrink:0;margin-top:1px}
.tg-tip{background:var(--accent-vl);border:1px solid #FDE68A;border-radius:10px;
  padding:12px 16px;font-size:12.5px;color:#78350F;line-height:1.7;margin-top:6px}
.tg-link{display:inline-flex;align-items:center;gap:6px;margin-top:14px;
  font-size:13px;font-weight:700;color:var(--brand-d);text-decoration:none;
  padding:9px 20px;border-radius:99px;border:1.5px solid var(--brand-m);
  background:var(--brand-l);transition:background .18s,border-color .18s,transform .18s}
.tg-link:hover{background:var(--brand-m);border-color:var(--brand);transform:translateX(3px)}
.universal-steps{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-bottom:36px}
@media(max-width:768px){.universal-steps{grid-template-columns:repeat(2,1fr)}}
@media(max-width:420px){.universal-steps{grid-template-columns:1fr}}
/* Light clean workflow cards — not heavy dark green */
.us-card{background:var(--white);border:1.5px solid var(--border);border-radius:16px;
  padding:22px 18px;position:relative;overflow:hidden;
  transition:border-color .22s,box-shadow .22s,transform .2s}
.us-card:hover{border-color:var(--brand);box-shadow:var(--shadow-md);transform:translateY(-3px)}
.us-card::before{content:'';position:absolute;top:0;left:0;right:0;height:3px;
  background:linear-gradient(90deg,var(--brand),var(--accent))}
.us-num{width:34px;height:34px;background:linear-gradient(135deg,var(--accent),var(--accent-d));
  border-radius:11px;display:flex;align-items:center;justify-content:center;
  font-size:14px;font-weight:800;color:#fff;margin-bottom:14px;
  box-shadow:0 3px 10px rgba(245,158,11,.35)}
.us-title{font-size:13.5px;font-weight:800;color:var(--ink);margin-bottom:6px;
  font-family:var(--font-head)}
.us-desc{font-size:12px;color:var(--muted);line-height:1.65}
</style></head><body>
""" + _PAGE_NAV + """
<div class="page-wrap anim-up">
  <div class="page-hero">
    <div class="page-eyebrow">📖 Guide</div>
    <h1 class="page-title">How to use <em>CA Toolkit</em></h1>
    <p class="page-sub">Step-by-step instructions for every tool. No installation, no learning curve — just upload and download.</p>
  </div>
  <div class="page-divider"></div>

  <!-- Universal flow -->
  <div class="page-section">
    <h2>General Workflow — same for every tool</h2>
    <p style="margin-bottom:20px">Every tool on CA Toolkit follows this 4-step pattern:</p>
    <div class="universal-steps">
      <div class="us-card anim-up anim-d1"><div class="us-num">1</div><div class="us-title">Get access</div><div class="us-desc">Accounts are created by the administrator only. Contact us on WhatsApp or email to get your account set up.</div></div>
      <div class="us-card anim-up anim-d2"><div class="us-num">2</div><div class="us-title">Upload your file</div><div class="us-desc">Drag and drop your Excel or PDF file. It is deleted from the server right after processing — never stored permanently.</div></div>
      <div class="us-card anim-up anim-d3"><div class="us-num">3</div><div class="us-title">Review &amp; confirm</div><div class="us-desc">Some tools (like TB→BS) show you an intermediate step to verify auto-mappings before generating.</div></div>
      <div class="us-card anim-up anim-d4"><div class="us-num">4</div><div class="us-title">Download within 1 hour</div><div class="us-desc">Your processed file is ready in seconds with all formatting, formulas and print layout intact. For privacy it is deleted automatically after 1 hour.</div></div>
    </div>
  </div>

  <div class="page-divider"></div>
  <div class="page-section"><h2>Premium Tool Guides</h2></div>

  <!-- Tool 1: Year Shift -->
  <div class="tool-guide anim-up anim-d1" style="--tg-grad:linear-gradient(90deg,#14B8A6,#0F766E,#F59E0B)">
    <div class="tg-header">
      <div class="tg-icon" style="background:linear-gradient(135deg,#E0F7F4,#CCFBF1)">📊</div>
      <div>
        <div class="tg-tag" style="background:#F0FDFB;color:#0F766E;border:1px solid #99F6E4">⭐ Premium · Balance Sheet Year-Shift</div>
        <div class="tg-title">Roll over a comparative Balance Sheet</div>
        <div class="tg-sub">Shifts CY→PY, clears CY, updates all dates — in under 10 seconds</div>
      </div>
    </div>
    <div class="tg-body">
      Every comparative balance sheet needs a yearly "roll-over" — the current year (CY) column becomes the previous year (PY) column, CY cells are cleared for new data, and every date reference in the file is updated to the new financial year. This tool handles all of that automatically, without changing a single formula or cell format.
      <br/><br/><strong>What it handles:</strong> CY→PY column shift, CY cell clearing, all date text formats ("31st March 2024", "31.03.2024", "Year ended March 31, 2024"), formula preservation, and external link removal.
    </div>
    <ul class="tg-steps">
      <li>Sign in to your account and go to <strong>Balance Sheet Year-Shift</strong></li>
      <li>Upload your existing comparative balance sheet (<strong>.xlsx, .xls or .xlsb</strong>)</li>
      <li>Enter the <strong>closing financial year</strong> (e.g. 2025 — the year you are rolling over from)</li>
      <li>Enter the <strong>new financial year</strong> (e.g. 2026 — the year you are rolling into)</li>
      <li>Click <strong>Process</strong> — wait 5–10 seconds</li>
      <li>Download the output file — open in Excel and verify: CY column is blank, PY has old CY values, all dates are updated ✓</li>
    </ul>
    <div class="tg-tip">💡 <strong>Tip:</strong> The tool preserves all formulas and does not remove any formatting. If a cell had a formula referencing another sheet, it will still have that formula — just with the old CY value cleared.</div>
    <a href="/tool/converter" class="tg-link">Open Year-Shift Tool →</a>
  </div>

  <!-- Tool 2: TB to BS -->
  <div class="tool-guide anim-up anim-d2" style="--tg-grad:linear-gradient(90deg,#F59E0B,#D97706)">
    <div class="tg-header">
      <div class="tg-icon" style="background:linear-gradient(135deg,#FFFBEB,#FEF3C7)">🗂️</div>
      <div>
        <div class="tg-tag" style="background:#FFFBEB;color:#92400E;border:1px solid #FDE68A">⭐ Premium · Trial Balance → Balance Sheet</div>
        <div class="tg-title">Auto-fill a BS template from a Trial Balance</div>
        <div class="tg-sub">Reads your TB, classifies every account, injects figures into your template</div>
      </div>
    </div>
    <div class="tg-body">
      After closing books in Tally or any accounting software, you have a Trial Balance. Manually picking each figure and filling it into a CA-format balance sheet is slow and error-prone. This tool reads your TB, auto-classifies every account into the correct BS/P&amp;L head (capital, borrowings, trade payables, fixed assets, etc.), and injects the aggregated values into your template — <strong>without changing a single cell's formatting or formula</strong>.
    </div>
    <ul class="tg-steps">
      <li>Sign in and go to <strong>Balance Sheet from Trial Balance</strong></li>
      <li>Upload your <strong>Trial Balance</strong> (.xlsx or PDF — export from Tally or any software). Must have account name + Dr/Cr balance columns</li>
      <li>Upload your <strong>BS Template</strong> (.xlsx — your existing CA-format balance sheet with CY column ready to fill)</li>
      <li>Enter <strong>client name</strong> and <strong>financial year</strong></li>
      <li>Click <strong>Analyse</strong> — the tool auto-maps every account to a BS head. Review the mappings and <strong>override any that are wrong</strong></li>
      <li>Enter <strong>fixed asset additions, sales, and depreciation</strong> for the year if prompted</li>
      <li>Enter <strong>capital account movements</strong> (drawings, fresh capital) if applicable</li>
      <li>Click <strong>Generate Balance Sheet</strong> — download the filled template ✓</li>
    </ul>
    <div class="tg-tip">💡 <strong>Tip:</strong> The tool never changes your template's formatting. Only the CY figures are filled in. If a cell had a formula (like a sum), it will be overwritten with the calculated figure — so review total cells if your template uses live formulas.</div>
    <a href="/tool/tb-to-bs" class="tg-link">Open TB → BS Tool →</a>
  </div>

  <!-- Tool 3: GST Recon -->
  <div class="tool-guide anim-up anim-d3" style="--tg-grad:linear-gradient(90deg,#7C3AED,#6D28D9)">
    <div class="tg-header">
      <div class="tg-icon" style="background:linear-gradient(135deg,#EDE9FE,#DDD6FE)">📋</div>
      <div>
        <div class="tg-tag" style="background:#EDE9FE;color:#5B21B6;border:1px solid #C4B5FD">⭐ Premium · GST Reconciliation</div>
        <div class="tg-title">Books vs GSTR 3B — find the differences</div>
        <div class="tg-sub">Month-wise, state-wise reconciliation report in seconds</div>
      </div>
    </div>
    <div class="tg-body">
      GST reconciliation — comparing sales as per books with GSTR 3B returns — is mandatory for every registered business during audit and ITR filing. Doing it manually across 12 months and multiple states takes hours. This tool parses your GSTR 3B PDFs, compares them with your sales summary, and gives you a complete difference report instantly.
    </div>
    <ul class="tg-steps">
      <li>Sign in and go to <strong>GST Reconciliation</strong></li>
      <li>Download the <strong>Sales Summary Template</strong> from the tool page and fill in your month-wise, state-wise sales figures from books</li>
      <li>Collect all 12 months of <strong>GSTR 3B PDFs</strong> (downloaded from the GST portal) and zip them into a single .zip file</li>
      <li>Upload the <strong>Sales Summary Excel</strong> and the <strong>GSTR 3B ZIP</strong></li>
      <li>Click <strong>Reconcile</strong> — the tool auto-parses each PDF and matches figures month by month</li>
      <li>Download the <strong>Reconciliation Report</strong> — differences are highlighted, state-wise breakdown included ✓</li>
    </ul>
    <div class="tg-tip">💡 <strong>Tip:</strong> Make sure your GSTR 3B PDFs are the official portal downloads (not scanned copies). The tool reads structured PDF text — scanned images won't work.</div>
    <a href="/tool/gst-reconciliation" class="tg-link">Open GST Recon Tool →</a>
  </div>

  <!-- Tool 4: T-Shape BS Converter -->
  <div class="tool-guide anim-up anim-d4" style="--tg-grad:linear-gradient(90deg,#EF4444,#DC2626,#F97316)">
    <div class="tg-header">
      <div class="tg-icon" style="background:linear-gradient(135deg,#FEE2E2,#FECACA)">&#128209;</div>
      <div>
        <div class="tg-tag" style="background:#FEF2F2;color:#991B1B;border:1px solid #FECACA">&#11088; Premium &middot; T-Shape BS Converter</div>
        <div class="tg-title">Convert a T-shaped XLS or XLSX into a comparative Balance Sheet</div>
        <div class="tg-sub">Extracts every annexure &mdash; fills PY column automatically across all notes</div>
      </div>
    </div>
    <div class="tg-body">
      Some CA firms produce balance sheets in a T-shaped format (.xls / .xlsx) where liabilities and assets sit side by side in the same rows. This tool reads that format forensically &mdash; extracting every annexure (capital account, creditors, debtors, unsecured loans, fixed assets, cash &amp; bank, short-term loans, and more) &mdash; and fills the PY column of the standard comparative output template. The CY column is left blank (yellow-highlighted) for the CA to fill.
    </div>
    <ul class="tg-steps">
      <li>Sign in and go to <strong>T-Shape BS Converter</strong></li>
      <li>Upload the <strong>T-shaped .xls or .xlsx file</strong></li>
      <li>Enter <strong>Closing Year</strong> (e.g. 2024 &mdash; the year of the T-shaped BS) and <strong>New Year</strong> (e.g. 2025)</li>
      <li>Optionally enter the <strong>client name</strong> in the Output Name field</li>
      <li>Click <strong>Process</strong> &mdash; the tool auto-detects the T-shaped format and converts it</li>
      <li>Download the output .xlsx &mdash; open in Excel, verify PY values, then fill the CY column &#10003;</li>
    </ul>
    <div class="tg-tip">&#128161; <strong>Tip:</strong> The tool auto-detects T-shaped .xls and .xlsx files &mdash; no separate mode needed. Just upload and it will route automatically.</div>
    <a href="/tool/tshape" class="tg-link">Open T-Shape Converter &#8594;</a>
  </div>

  <div class="page-divider"></div>
  <div class="page-section">
    <h2>Need help or access?</h2>
    <p>Accounts are created by the administrator only — there is no self-registration. To get access or for any help using the tools, reach out directly:</p>
    <ul>
      <li>Email: <a href="mailto:sumitverma2880@gmail.com">sumitverma2880@gmail.com</a></li>
      <li>WhatsApp: <a href="https://wa.me/918427651580">+91 84276 51580</a></li>
    </ul>
  </div>
</div>
""" + _PAGE_FOOTER + """
</body></html>"""


# ══════════════════════════════════════════════════════════════════════════════
#  CA TOOLS HUB PAGE  — /ca-tools-hub
# ══════════════════════════════════════════════════════════════════════════════

CA_TOOLS_HUB_TEMPLATE = """<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>CA Tools Hub – CA Toolkit</title>
<style>""" + BASE_CSS + """
.hub-grid{display:grid;grid-template-columns:1fr;gap:24px;margin-top:8px}
.hub-card{background:var(--card);border:1.5px solid var(--border);border-radius:var(--radius);
  padding:28px 26px;position:relative;overflow:hidden;
  transition:border-color .22s,box-shadow .25s,transform .22s}
.hub-card:hover{border-color:var(--brand);
  box-shadow:0 0 0 3px rgba(20,184,166,.09),0 18px 52px rgba(15,118,110,.18);
  transform:translateY(-4px)}
.hub-card::before{content:'';position:absolute;top:0;left:0;right:0;height:4px;
  background:var(--hc-grad,linear-gradient(90deg,var(--brand),var(--accent)))}
.hub-card-head{display:flex;align-items:flex-start;gap:16px;margin-bottom:14px}
.hub-icon{width:54px;height:54px;border-radius:14px;display:flex;align-items:center;
  justify-content:center;font-size:26px;flex-shrink:0;box-shadow:0 2px 10px rgba(0,0,0,.07)}
.hub-tag{display:inline-flex;align-items:center;font-size:10px;font-weight:700;
  padding:3px 10px;border-radius:99px;margin-bottom:7px;letter-spacing:.04em;
  background:var(--brand-l);color:var(--brand-d);border:1px solid var(--brand-m)}
.hub-name{font-family:var(--font-head);font-size:19px;font-weight:800;
  color:var(--ink);letter-spacing:-.3px;margin-bottom:4px;line-height:1.2}
.hub-tagline{font-size:13px;color:var(--muted);line-height:1.6}
.hub-desc{font-size:13.5px;color:#374151;line-height:1.85;margin-bottom:18px}
.hub-features{display:flex;flex-wrap:wrap;gap:7px;margin-bottom:20px}
.hub-feat{display:inline-flex;align-items:center;gap:5px;font-size:12px;font-weight:500;
  color:var(--brand-d);background:var(--brand-l);border:1px solid var(--brand-m);
  padding:4px 11px;border-radius:99px}
.hub-cta{display:inline-flex;align-items:center;gap:8px;
  background:linear-gradient(135deg,var(--brand),var(--brand-d));color:#fff;
  padding:10px 24px;border-radius:99px;font-size:13px;font-weight:700;
  text-decoration:none;transition:transform .18s,box-shadow .18s,opacity .18s;
  box-shadow:0 4px 16px rgba(15,118,110,.30)}
.hub-cta:hover{transform:translateY(-2px);box-shadow:0 7px 24px rgba(15,118,110,.40);opacity:.95}
.hub-cta:active{transform:scale(0.97)}
.hub-cta-row{display:flex;align-items:center;gap:12px;flex-wrap:wrap}
.hub-note{font-size:11.5px;color:var(--muted);font-style:italic}
</style></head><body>
""" + _PAGE_NAV + """
<div class="page-wrap anim-up">
  <div class="page-hero">
    <div class="page-eyebrow">🧰 CA Tools Hub</div>
    <h1 class="page-title">Companion tools for <em>CA students &amp; firms</em></h1>
    <p class="page-sub">Standalone products built alongside CA Toolkit — each solving a specific problem faced by CA students and practitioners.</p>
  </div>
  <div class="page-divider"></div>

  <div class="hub-grid">

    <!-- Habit Tracker -->
    <div class="hub-card anim-up anim-d1" style="--hc-grad:linear-gradient(90deg,#6D28D9,#8B5CF6,#F59E0B)">
      <div class="hub-card-head">
        <div class="hub-icon" style="background:linear-gradient(135deg,#EDE9FE,#DDD6FE)">📅</div>
        <div>
          <div class="hub-tag" style="background:#EDE9FE;color:#5B21B6;border-color:#C4B5FD">Free · For CA Students</div>
          <div class="hub-name">Habit Tracker for CA Students</div>
          <div class="hub-tagline">Build consistent study habits and track your daily CA exam preparation.</div>
        </div>
      </div>
      <p class="hub-desc">
        CA preparation demands months of consistent, disciplined study. This Habit Tracker is built specifically for CA students — log daily study hours, track subject-wise progress, and build streaks that keep you accountable through Foundation, Intermediate, and Final.
        <br/><br/>
        Log habits like revision, mock tests, ICAI material reading, and practice questions. See weekly completion rates at a glance and stay on track toward your exam date. No distractions, no social feed — just you and your goals.
      </p>
      <div class="hub-features">
        <span class="hub-feat">✓ Daily habit logging</span>
        <span class="hub-feat" style="background:#EDE9FE;color:#5B21B6;border-color:#C4B5FD">✓ Streak tracking</span>
        <span class="hub-feat">✓ Subject-wise progress</span>
        <span class="hub-feat" style="background:#EDE9FE;color:#5B21B6;border-color:#C4B5FD">✓ Free to use</span>
        <span class="hub-feat">✓ Works on mobile</span>
      </div>
      <div class="hub-cta-row">
        <a href="https://habit-tracker-9hcr.onrender.com" target="_blank" rel="noopener"
           class="hub-cta" style="background:linear-gradient(135deg,#6D28D9,#7C3AED)">
          Open Habit Tracker ↗
        </a>
        <span class="hub-note">Free · Opens in new tab · No login needed</span>
      </div>
    </div>

    <!-- MUNIM Books -->
    <div class="hub-card anim-up anim-d2" style="--hc-grad:linear-gradient(90deg,#071B49,#0D2560,#071B49)">
      <div class="hub-card-head">
        <div class="hub-icon" style="background:linear-gradient(135deg,#071B49,#1a3a7a)">🏪</div>
        <div>
          <div class="hub-tag" style="background:#F4C430;color:#071B49;border-color:#D4A820">7-day free trial · For Small Businesses</div>
          <div class="hub-name">MUNIM Books — Accounting Software</div>
          <div class="hub-tagline">Offline accounting, GST billing and GST returns for Indian traders and small businesses.</div>
        </div>
      </div>
      <p class="hub-desc">
        GST invoices, Ledger, Trial Balance, P&amp;L and Balance Sheet, plus GSTR-1 and GSTR-3B JSON for the GST portal — in one desktop app for Windows. Works 100% offline; all your data stays on your own computer at C:\\MUNIM\\. Internet is needed only to activate the licence.
      </p>
      <div class="hub-features">
        <span class="hub-feat">✓ GST invoices (PDF)</span>
        <span class="hub-feat" style="background:#F4C430;color:#071B49;border-color:#D4A820">✓ Trial Balance &amp; Balance Sheet</span>
        <span class="hub-feat">✓ GSTR-1 &amp; GSTR-3B JSON</span>
        <span class="hub-feat" style="background:#F4C430;color:#071B49;border-color:#D4A820">✓ 100% offline</span>
        <span class="hub-feat">✓ Bill on your phone</span>
      </div>
      <div class="hub-cta-row">
        <a href="https://technicalmunim.vercel.app" target="_blank" rel="noopener"
          class="hub-cta" style="background:linear-gradient(135deg,#F4C430,#D4A820);color:#071B49">
          Open MUNIM Website ↗
        </a>
        <span class="hub-note">7-day free trial · Opens in new tab · Windows only</span>
      </div>
    </div>

  </div>

  <div class="page-divider"></div>
  <div class="page-section">
    <h2>Request a tool</h2>
    <p>Every tool here comes from a real problem faced by CA students or practitioners. If you have a repetitive task that could be automated, or a tool that would genuinely help your CA preparation, reach out — the best ideas come from people in the field.</p>
    <ul>
      <li>WhatsApp: <a href="https://wa.me/918427651580">+91 84276 51580</a></li>
      <li>Email: <a href="mailto:sumitverma2880@gmail.com">sumitverma2880@gmail.com</a></li>
    </ul>
  </div>
</div>
""" + _PAGE_FOOTER + """
</body></html>"""


# ══════════════════════════════════════════════════════════════════════════════
#  PRICING PAGE  — /pricing
# ══════════════════════════════════════════════════════════════════════════════

PRICING_TEMPLATE = """<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Pricing – CA Toolkit</title>
<style>""" + BASE_CSS + """
.plans-wrap{max-width:960px;margin:0 auto}
.plans-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-bottom:28px}
@media(max-width:700px){.plans-grid{grid-template-columns:repeat(2,1fr)}}
@media(max-width:440px){.plans-grid{grid-template-columns:1fr}}
.plan-card{background:var(--card);border:1.5px solid var(--border);border-radius:var(--radius);
  padding:22px 18px;position:relative;transition:border-color .22s,box-shadow .22s,transform .2s}
.plan-card:hover{border-color:var(--brand);box-shadow:var(--shadow-md);transform:translateY(-4px)}
.plan-card.popular{border-color:var(--brand);box-shadow:var(--shadow-md)}
.plan-card.popular::before{content:'Most Popular';position:absolute;top:-11px;left:50%;
  transform:translateX(-50%);background:linear-gradient(135deg,var(--brand),var(--brand-d));
  color:#fff;font-size:10px;font-weight:700;padding:3px 12px;border-radius:99px;white-space:nowrap;
  letter-spacing:.04em}
.plan-name{font-size:10.5px;font-weight:700;color:var(--muted);text-transform:uppercase;
  letter-spacing:.06em;margin-bottom:8px}
.plan-price{font-family:var(--font-mono,monospace);font-size:28px;font-weight:700;
  color:var(--ink);margin-bottom:2px;letter-spacing:-.02em}
.plan-uploads{font-family:var(--font-mono,monospace);font-size:13px;font-weight:600;
  color:var(--brand-d);margin-bottom:2px}
.plan-validity{font-size:11px;color:var(--muted);margin-bottom:14px}
.plan-features{list-style:none;padding:0;margin-bottom:18px}
.plan-features li{font-size:12px;color:var(--ink2);padding:4px 0;display:flex;gap:6px;
  border-bottom:1px solid var(--border)}
.plan-features li:last-child{border:none}
.plan-features li::before{content:"✓";color:var(--green);font-weight:700;flex-shrink:0}
.plan-cta{display:block;text-align:center;padding:9px;border-radius:9px;
  font-size:12px;font-weight:700;text-decoration:none;transition:all .2s;
  border:1.5px solid var(--brand);color:var(--brand);background:transparent}
.plan-cta:hover{background:var(--brand);color:#fff}
.plan-card.popular .plan-cta{background:var(--brand);color:#fff}
.plan-card.popular .plan-cta:hover{background:var(--brand-d)}
/* Payment box */
.pay-box{background:var(--white);border:1.5px solid var(--border);border-radius:var(--radius);
  padding:28px;max-width:560px;margin:0 auto}
.pay-grid{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:20px}
@media(max-width:480px){.pay-grid{grid-template-columns:1fr}}
.pay-item{background:var(--bg);border:1.5px solid var(--border);border-radius:12px;
  padding:16px 18px}
.pay-item .pi-label{font-size:10px;font-weight:700;text-transform:uppercase;
  letter-spacing:.06em;color:var(--muted);margin-bottom:6px}
.pay-item .pi-value{font-size:14px;font-weight:600;color:var(--ink)}
.pay-item .pi-value a{color:var(--brand-d);text-decoration:none}
.pay-item.upi-item{border-color:var(--brand-m);background:var(--brand-l)}
.pay-item.upi-item .pi-label{color:var(--brand-d)}
.pay-item.upi-item .pi-value{font-family:var(--font-mono,monospace);font-size:13px;
  letter-spacing:-.01em;color:var(--brand-dk)}
.refund-note{font-size:11.5px;color:var(--muted);text-align:center;margin-top:16px;line-height:1.7}
.refund-note strong{color:var(--red)}
</style></head><body>
""" + _PAGE_NAV + """
<div class="page-wrap anim-up">
  <div class="page-hero">
    <div class="page-eyebrow">💳 Pricing</div>
    <h1 class="page-title">Simple, <em>upload-based</em> pricing</h1>
    <p class="page-sub">No subscriptions. Buy uploads when you need them — unused uploads are always added back when you recharge, even after your plan has expired.</p>
  </div>
  <div class="page-divider"></div>

  <div class="plans-wrap">
    <div class="plans-grid">
      <div class="plan-card anim-up anim-d1">
        <div class="plan-name">Free</div>
        <div class="plan-price">₹0</div>
        <div class="plan-uploads">2 uploads</div>
        <div class="plan-validity">Try it out · no expiry</div>
        <ul class="plan-features"><li>All features</li><li>All sheet types</li><li>Up to 20 MB</li></ul>
        <a href="/" class="plan-cta">Get Started</a>
      </div>
      <div class="plan-card anim-up anim-d2">
        <div class="plan-name">Starter</div>
        <div class="plan-price">₹60</div>
        <div class="plan-uploads">10 uploads</div>
        <div class="plan-validity">3 month validity</div>
        <ul class="plan-features"><li>All features</li><li>All sheet types</li><li>Up to 20 MB</li></ul>
        <a href="#pay" class="plan-cta">Buy via UPI ↓</a>
      </div>
      <div class="plan-card popular anim-up anim-d3">
        <div class="plan-name">Standard</div>
        <div class="plan-price">₹130</div>
        <div class="plan-uploads">25 uploads</div>
        <div class="plan-validity">3 month validity</div>
        <ul class="plan-features"><li>All features</li><li>Priority support</li><li>Up to 20 MB</li></ul>
        <a href="#pay" class="plan-cta">Buy via UPI ↓</a>
      </div>
      <div class="plan-card anim-up anim-d4">
        <div class="plan-name">Professional</div>
        <div class="plan-price">₹270</div>
        <div class="plan-uploads">60 uploads</div>
        <div class="plan-validity">3 month validity</div>
        <ul class="plan-features"><li>All features</li><li>Priority support</li><li>Up to 20 MB</li></ul>
        <a href="#pay" class="plan-cta">Buy via UPI ↓</a>
      </div>
      <div class="plan-card anim-up anim-d5">
        <div class="plan-name">Firm</div>
        <div class="plan-price">₹600</div>
        <div class="plan-uploads">150 uploads</div>
        <div class="plan-validity">3 month validity</div>
        <ul class="plan-features"><li>All features</li><li>WhatsApp support</li><li>Up to 20 MB</li></ul>
        <a href="#pay" class="plan-cta">Buy via UPI ↓</a>
      </div>
      <div class="plan-card anim-up anim-d6">
        <div class="plan-name">CA Firm</div>
        <div class="plan-price">₹1,000</div>
        <div class="plan-uploads">500 uploads</div>
        <div class="plan-validity">3 month validity</div>
        <ul class="plan-features"><li>All features</li><li>WhatsApp support</li><li>Best for CA firms</li></ul>
        <a href="#pay" class="plan-cta">Buy via UPI ↓</a>
      </div>
    </div>

    <div class="page-divider"></div>

    <!-- Payment section — UPI only, email only in contact -->
    <div class="pay-box" id="pay">
      <div style="text-align:center;margin-bottom:6px">
        <div class="page-eyebrow" style="justify-content:center">How to Purchase</div>
        <p style="font-size:13.5px;color:var(--muted);line-height:1.8;margin-top:8px">
          Pay via UPI below and send your payment screenshot on WhatsApp or email.
          Your account will be upgraded within a few hours.
        </p>
      </div>
      <div class="pay-grid">
        <div class="pay-item upi-item">
          <div class="pi-label">💳 UPI Payment</div>
          <div class="pi-value">{{ contact_upi or 'sumit2615verma@okhdfcbank' }}</div>
        </div>
        <div class="pay-item">
          <div class="pi-label">💬 WhatsApp</div>
          <div class="pi-value"><a href="https://wa.me/918427651580">+91 84276 51580</a></div>
        </div>
      </div>
      <p class="refund-note">
        <strong>No refund</strong> after first upload of a paid plan is used ·
        Plans are valid for 3 months · Unused uploads are added back when you recharge, even after expiry
      </p>
    </div>
  </div>
</div>
""" + _PAGE_FOOTER + """
</body></html>"""
# Split out of app.py on 03-Dec-2026. Code moved unchanged.
from pages.common import BASE_CSS



# ── TB→BS Page Template ───────────────────────────────────────────────────────
TB_BS_TEMPLATE = """<!DOCTYPE html><html lang="en"><head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Balance Sheet from Trial Balance – CA Toolkit</title>
<link rel=\"stylesheet\" href=\"https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap\"/>
<style>
""" + BASE_CSS + """
nav{background:#fff;border-bottom:1px solid var(--border);padding:0 24px;height:56px;display:flex;align-items:center;justify-content:space-between;position:sticky;top:0;z-index:100;box-shadow:0 1px 4px rgba(0,0,0,.06)}
.hero{background:linear-gradient(135deg,#0F172A,#1E3A5F);color:#fff;padding:40px 24px 32px;text-align:center}
.hero h1{font-size:clamp(22px,4vw,32px);font-weight:800;margin-bottom:8px}
.hero p{color:#94A3B8;font-size:14px;max-width:600px;margin:0 auto}
.hero-badge{display:inline-flex;align-items:center;gap:6px;background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.15);border-radius:20px;padding:4px 14px;font-size:11px;font-weight:600;color:#CBD5E1;margin-bottom:14px}
.page{max-width:1000px;margin:0 auto;padding:24px 16px 60px}
.card{background:#fff;border:1px solid var(--border);border-radius:14px;box-shadow:0 2px 8px rgba(0,0,0,.05);margin-bottom:20px;overflow:hidden}
.card-head{display:flex;align-items:center;gap:14px;padding:16px 20px;border-bottom:1px solid var(--border);background:#FAFAFA}
.card-head .icon{width:36px;height:36px;border-radius:10px;display:flex;align-items:center;justify-content:center;font-size:18px;flex-shrink:0}
.card-head h2{font-size:15px;font-weight:700;margin:0}
.card-head p{font-size:12px;color:var(--muted);margin:2px 0 0}
.card-body{padding:20px}
.row2{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.field label{display:block;font-size:11px;font-weight:700;text-transform:uppercase;letter-spacing:.06em;color:var(--muted);margin-bottom:6px}
.upload-zone{border:2px dashed var(--border);border-radius:10px;padding:24px 20px;text-align:center;cursor:pointer;transition:all .2s;background:#FAFAFA;position:relative;min-height:90px}
.upload-zone:hover,.upload-zone.drag{border-color:var(--brand);background:#EFF6FF}
.upload-zone input[type=file]{position:absolute;inset:0;opacity:0;cursor:pointer;width:100%;height:100%}
.upload-zone .uzicon{font-size:26px;margin-bottom:6px}
.upload-zone .uztitle{font-size:13px;font-weight:600;color:var(--ink)}
.upload-zone .uzsub{font-size:11px;color:var(--muted);margin-top:3px}
.uz-done{display:none;margin-top:8px;padding:6px 12px;background:#ECFDF5;border-radius:6px;font-size:11px;font-weight:700;color:#065F46}
select,input[type=text]{width:100%;border:1.5px solid var(--border);border-radius:8px;padding:8px 10px;font-family:inherit;font-size:13px;box-sizing:border-box}
select:focus,input:focus{outline:none;border-color:var(--brand)}
.btn-main{width:100%;padding:14px;background:var(--brand);color:#fff;border:none;border-radius:10px;font-size:14px;font-weight:700;cursor:pointer;font-family:inherit;transition:all .2s}
.btn-main:hover{background:#1D4ED8}
.btn-main:disabled{background:#93C5FD;cursor:not-allowed}
.btn-sec{padding:10px 20px;background:#F3F4F6;color:var(--ink);border:1.5px solid var(--border);border-radius:8px;font-size:13px;font-weight:600;cursor:pointer;font-family:inherit}
.btn-sec:hover{background:#E5E7EB}

/* Steps */
.steps{display:flex;margin-bottom:20px;border-radius:10px;overflow:hidden;border:1px solid var(--border)}
.step-item{flex:1;padding:10px 8px;text-align:center;font-size:11px;font-weight:600;color:var(--muted);background:#F9FAFB;border-right:1px solid var(--border);transition:all .2s}
.step-item:last-child{border-right:none}
.step-item.active{background:var(--brand);color:#fff}
.step-item.done{background:#ECFDF5;color:#065F46}
.step-num{display:block;font-size:15px;margin-bottom:2px}

/* Mapping table */
.map-table{width:100%;border-collapse:collapse;font-size:12px}
.map-table th{padding:8px 10px;border-bottom:2px solid var(--border);font-size:10px;text-transform:uppercase;letter-spacing:.05em;color:var(--muted);background:#F9FAFB;text-align:left}
.map-table td{padding:7px 10px;border-bottom:1px solid var(--border);vertical-align:middle}
.map-table tr:hover td{background:#F9FAFB}
.acc-name{font-weight:600;color:var(--ink);font-size:12px}
.acc-grp{font-size:10px;color:var(--muted)}
.amt{font-weight:700;text-align:right;white-space:nowrap;font-size:12px}
.amt.cr{color:var(--green)}
.amt.dr{color:#2563EB}
.conf-pill{display:inline-flex;align-items:center;padding:2px 8px;border-radius:10px;font-size:10px;font-weight:700;white-space:nowrap}
.conf-high{background:#ECFDF5;color:#065F46}
.conf-med{background:#FFFBEB;color:#92400E}
.conf-low{background:#FEF2F2;color:#B91C1C}
.conf-user{background:#EFF6FF;color:#1E40AF}
.map-sel{width:100%;border:1.5px solid var(--border);border-radius:6px;padding:5px 7px;font-size:11px;font-family:inherit;background:#fff;cursor:pointer}
.map-sel:focus{border-color:var(--brand);outline:none}
.map-sel.changed{border-color:#F59E0B;background:#FFFBEB;font-weight:700}
.map-sel.user{border-color:var(--brand);background:#EFF6FF;font-weight:700}

/* Summary */
.sum-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:10px;margin-bottom:16px}
.sum-card{padding:10px;background:#F9FAFB;border:1px solid var(--border);border-radius:10px;text-align:center}
.sum-val{font-size:18px;font-weight:800;color:var(--brand)}
.sum-lbl{font-size:10px;color:var(--muted);font-weight:600;text-transform:uppercase;margin-top:2px}

/* Spinner */
.spinner{width:44px;height:44px;border:4px solid #E5E7EB;border-top-color:var(--brand);border-radius:50%;animation:spin .8s linear infinite;margin:0 auto 14px}
@keyframes spin{to{transform:rotate(360deg)}}

/* Result */
.result-ok{padding:16px;background:#F0FDF4;border:1.5px solid #BBF7D0;border-radius:10px;text-align:center}
.result-err{padding:16px;background:#FEF2F2;border:1.5px solid #FECACA;border-radius:10px;text-align:center}
.trow{display:flex;justify-content:space-between;padding:7px 0;border-bottom:1px solid rgba(0,0,0,.05);font-size:13px}
.trow:last-child{border:none}
.tlbl{color:var(--muted);font-weight:500}
.tval{font-weight:700}
.note-box{font-size:11px;color:var(--muted);line-height:1.7;padding:10px 14px;background:#FFFBEB;border:1px solid #FDE68A;border-radius:8px;margin-top:12px}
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
@media(max-width:600px){.row2{grid-template-columns:1fr}.steps{flex-direction:column}}
</style></head><body>
<nav>
  <a href="/" class="logo">CA<span class="logo-dot"></span><span>Toolkit</span></a>
  <div class="nav-right">
    <span class="nav-user">👤 <strong>{{ username }}</strong>
      <span class="badge b-{{ plan }}">{{ plan_label }}</span></span>
    <a href="/" class="nav-btn dash">⬅ Dashboard</a>
    <a href="/logout" class="nav-link">Sign out</a>
  </div>
</nav>
<section class="hero">
  <div class="hero-badge">📋 Premium · Zero Formatting Change</div>
  <h1>Balance Sheet from Trial Balance</h1>
  <p>Upload trial balance + BS template. Auto-maps accounts, lets you correct, then injects CY figures.</p>
</section>

<div class="page">
  <div class="steps">
    <div class="step-item active" id="s1"><span class="step-num">1</span>Upload</div>
    <div class="step-item" id="s2b"><span class="step-num">2</span>Capital &amp; FA</div>
    <div class="step-item" id="s2"><span class="step-num">3</span>Review Mapping</div>
    <div class="step-item" id="s3"><span class="step-num">4</span>Download</div>
  </div>

  <!-- STEP 1 -->
  <div id="step1">
    <div class="card">
      <div class="card-head"><div class="icon" style="background:#EFF6FF">📤</div>
        <div><h2>Upload Files</h2><p>Trial Balance (.xlsx or .pdf) and Balance Sheet template (.xlsx)</p></div></div>
      <div class="card-body">
        <div class="row2">
          <div class="field">
            <label>Trial Balance</label>
            <div class="upload-zone" id="tbZone">
              <input type="file" id="tbFile" accept=".xlsx,.xls,.pdf" onchange="onFile(this,'tb')"/>
              <div class="uzicon">📊</div>
              <div class="uztitle">Click or drag Trial Balance</div>
              <div class="uzsub">Tally / Busy / Manual — .xlsx or .pdf</div>
            </div>
            <div class="uz-done" id="tbDone"></div>
          </div>
          <div class="field">
            <label>Balance Sheet Template</label>
            <div class="upload-zone" id="bsZone">
              <input type="file" id="bsFile" accept=".xlsx" onchange="onFile(this,'bs')"/>
              <div class="uzicon">📋</div>
              <div class="uztitle">Click or drag BS Template</div>
              <div class="uzsub">PY filled · CY blank · formatting intact</div>
            </div>
            <div class="uz-done" id="bsDone"></div>
          </div>
        </div>
        <div class="row2" style="margin-top:14px">
          <div class="field">
            <label>Financial Year (CY)</label>
            <select id="cyYear">
              <option value="2025">2024-25 (31 March 2025)</option>
              <option value="2026">2025-26 (31 March 2026)</option>
            </select>
          </div>
          <div class="field">
            <label>Client / Firm Name</label>
            <input type="text" id="clientName" placeholder="XYZ Enterprises..."/>
          </div>
        </div>
        <div style="margin-top:18px">
          <button class="btn-main" id="analyseBtn" onclick="doAnalyse()" disabled>
            🔍 Analyse Trial Balance
          </button>
        </div>
      </div>
    </div>
  </div>

  <!-- STEP 2 (now Capital & FA — shown first after upload) -->
  <div id="step2b" style="display:none">
    <div class="card">
      <div class="card-head"><div class="icon" style="background:#FEF3C7">📋</div>
        <div><h2>Capital Account &amp; Fixed Assets</h2>
        <p>Enter additions, withdrawals (capital) and additions, sales (fixed assets) from ledger.</p></div></div>
      <div class="card-body">

        <div style="background:#FEF3C7;border:1px solid #FDE68A;border-radius:10px;padding:12px 16px;font-size:12px;color:#92400E;margin-bottom:16px;line-height:1.7">
          <strong>Why this step?</strong> The Trial Balance only has closing balances. Capital A/c needs opening + additions + withdrawals from the ledger. Same for Fixed Assets — additions &amp; sales come from ledger, not TB.
        </div>

        <div style="margin-bottom:24px">
          <h3 style="font-size:14px;font-weight:700;margin-bottom:10px">👤 Owner's Capital Account</h3>
          <div id="capTableWrap" style="overflow-x:auto">
            <p style="color:var(--muted);font-size:12px">Loading from BS template...</p>
          </div>
        </div>

        <div style="margin-bottom:20px">
          <h3 style="font-size:14px;font-weight:700;margin-bottom:10px;display:flex;align-items:center;gap:8px">
            🏭 Fixed Assets Chart
            <button onclick="openAddAssetModal()" style="margin-left:auto;background:var(--brand);color:#fff;border:none;border-radius:6px;padding:5px 14px;font-size:11px;cursor:pointer;font-weight:600">+ Add Asset</button>
          </h3>
          <div id="faTableWrap" style="overflow-x:auto">
            <p style="color:var(--muted);font-size:12px">Loading from BS template...</p>
          </div>
        </div>

        <!-- Add Asset Modal -->
        <div id="addAssetModal" style="display:none;position:fixed;inset:0;background:rgba(0,0,0,.45);z-index:2000;align-items:center;justify-content:center;padding:16px">
          <div style="background:#fff;border-radius:12px;max-width:420px;width:100%;box-shadow:0 24px 60px rgba(0,0,0,.2);padding:24px">
            <h3 style="font-size:15px;font-weight:800;margin-bottom:16px">➕ Add New Asset</h3>
            <div style="margin-bottom:12px">
              <label style="display:block;font-size:11px;font-weight:600;text-transform:uppercase;letter-spacing:.04em;color:var(--muted);margin-bottom:4px">Asset Name</label>
              <input type="text" id="newAssetName" placeholder="e.g. Generator, Laptop, Shed" style="width:100%;border:1.5px solid var(--border);border-radius:8px;padding:9px 12px;font-family:inherit;font-size:13px;outline:none"/>
            </div>
            <div style="margin-bottom:12px">
              <label style="display:block;font-size:11px;font-weight:600;text-transform:uppercase;letter-spacing:.04em;color:var(--muted);margin-bottom:4px">Asset Section</label>
              <select id="newAssetSection" onchange="onAssetSectionChange()" style="width:100%;border:1.5px solid var(--border);border-radius:8px;padding:9px 12px;font-family:inherit;font-size:13px;outline:none;background:#fff">
                <option value="plant_15">Plant &amp; Machinery (15%)</option>
                <option value="vehicle_15">Vehicle (15%)</option>
                <option value="computer_40">Computers &amp; Peripherals (40%)</option>
                <option value="furniture_10">Furniture &amp; Fixtures (10%)</option>
                <option value="building_10">Building (10%)</option>
                <option value="land_0">Land (0% — No depreciation)</option>
                <option value="other_custom">Other (specify rate)</option>
              </select>
            </div>
            <div id="customRateWrap" style="display:none;margin-bottom:12px">
              <label style="display:block;font-size:11px;font-weight:600;text-transform:uppercase;letter-spacing:.04em;color:var(--muted);margin-bottom:4px">Depreciation Rate %</label>
              <input type="number" id="newAssetRate" placeholder="e.g. 15" min="0" max="100" style="width:100%;border:1.5px solid var(--border);border-radius:8px;padding:9px 12px;font-family:inherit;font-size:13px;outline:none"/>
            </div>
            <div style="background:#EFF6FF;border:1px solid #BFDBFE;border-radius:8px;padding:10px 12px;font-size:11px;color:#1E40AF;margin-bottom:16px">
              ℹ️ <strong>Section determines where in the Fixed Assets chart this asset goes.</strong> Rate is pre-filled based on IT Act. You can customize for special cases.
            </div>
            <div style="display:flex;gap:10px">
              <button onclick="closeAddAssetModal()" style="flex:1;background:#F3F4F6;color:var(--ink);border:none;border-radius:8px;padding:10px;font-family:inherit;font-size:13px;font-weight:600;cursor:pointer">Cancel</button>
              <button onclick="confirmAddAsset()" style="flex:2;background:var(--brand);color:#fff;border:none;border-radius:8px;padding:10px;font-family:inherit;font-size:13px;font-weight:700;cursor:pointer">Add to Chart →</button>
            </div>
          </div>
        </div>

        <div style="display:flex;gap:12px">
          <button class="btn-sec" onclick="goStep(1)">← Back</button>
          <button class="btn-main" style="flex:1" onclick="goStep(2)">
            Next → Review Mapping
          </button>
        </div>
      </div>
    </div>
  </div>

  <!-- STEP 3 (Review Mapping — two-panel BS | P&L) -->
  <div id="step2" style="display:none">
    <div class="card">
      <div class="card-head"><div class="icon" style="background:#EFF6FF">🗂️</div>
        <div><h2>Review &amp; Confirm Account Mapping</h2>
          <p id="mapSub">Verify auto-detected heads — change any using the dropdown</p></div></div>
      <div class="card-body">
        <div id="tbFormatBox" style="padding:10px 14px;background:#EFF6FF;border:1px solid #BFDBFE;border-radius:8px;font-size:12px;color:#1E40AF;margin-bottom:14px"></div>
        <div class="sum-grid" id="sumGrid"></div>
        <div id="preChecks"></div>

        <div style="margin-bottom:10px;display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:8px">
          <div style="font-size:12px;color:var(--muted)">
            🟢 Auto &nbsp;|&nbsp; 🟡 Review &nbsp;|&nbsp; 🔴 Manual &nbsp;|&nbsp; 🔵 Changed
          </div>
          <button class="btn-sec" onclick="expandAll()">Expand All Groups</button>
        </div>

        <!-- Tab-based BS | P&L layout -->
        <div style="display:flex;gap:0;margin-bottom:16px">
          <button id="tabBS" onclick="switchTab('bs')" style="flex:1;padding:12px;font-size:14px;font-weight:700;border:2px solid var(--brand);border-radius:10px 0 0 10px;cursor:pointer;background:var(--brand);color:#fff;transition:all .2s">📊 Balance Sheet</button>
          <button id="tabPL" onclick="switchTab('pl')" style="flex:1;padding:12px;font-size:14px;font-weight:700;border:2px solid var(--brand);border-left:none;border-radius:0 10px 10px 0;cursor:pointer;background:#fff;color:var(--brand);transition:all .2s">📈 Profit &amp; Loss</button>
        </div>
        <div id="bsPanel" style="max-height:65vh;overflow-y:auto"></div>
        <div id="plPanel" style="max-height:65vh;overflow-y:auto;display:none"></div>

        <div style="margin-top:20px;display:flex;gap:12px">
          <button class="btn-sec" onclick="goStep('2b')">← Back</button>
          <button class="btn-main" id="generateBtn" onclick="doGenerate()" style="flex:1">
            ✅ Generate Balance Sheet
          </button>
        </div>
      </div>
    </div>
  </div>

  <!-- PROCESSING -->
  <div id="loadWrap" style="display:none">
    <div class="card"><div class="card-body" style="text-align:center;padding:48px">
      <div class="spinner"></div>
      <div style="font-size:15px;font-weight:700">Generating Balance Sheet...</div>
      <div style="font-size:12px;color:var(--muted);margin-top:6px" id="loadMsg">Applying your mapping and injecting figures...</div>
    </div></div>
  </div>

  <!-- STEP 3 -->
  <div id="step3" style="display:none">
    <div class="card">
      <div class="card-head"><div class="icon" style="background:#ECFDF5">✅</div>
        <div><h2>Balance Sheet Ready</h2><p id="resSub"></p></div></div>
      <div class="card-body">
        <div id="resBox"></div>
        <div style="margin-top:18px;display:flex;gap:12px">
          <button class="btn-sec" onclick="goStep(2)">← Back to Mapping</button>
          <a id="dlBtn" class="btn-main" style="flex:1;text-decoration:none;display:flex;align-items:center;justify-content:center;gap:8px" href="#">
            📥 Download Balance Sheet
          </a>
        </div>
        <button class="btn-sec" style="width:100%;margin-top:10px" onclick="location.reload()">🔄 New Client</button>
      </div>
    </div>
    <div class="note-box">⚠️ <strong>Always verify:</strong> Total Assets = Total Liabilities · All figures match TB · Profit matches capital account · Notes sheets populated correctly.</div>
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
      <div class="ft-contact-line">Support · <a href="https://wa.me/918427651580" style="color:#9CA3AF">WhatsApp Chat</a></div>
      <div class="ft-socials">
        <a href="https://wa.me/918427651580" target="_blank" title="WhatsApp"><svg viewBox="0 0 24 24"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413z"/></svg></a>
      </div>
    </div>
  </div>
  <div class="ft-bottom">
    <span class="ft-bottom-left">©2026 CA Toolkit · All Rights Reserved · <a href="/privacy" style="color:#6B7280;text-decoration:none">Privacy Policy</a> · <span style="color:#EF4444">No refund after first upload is used</span></span>
    <span class="ft-bottom-right">Built for Indian CAs · Ludhiana, Punjab</span>
  </div>
</footer>

<script>
// ═══════════════════════════════════════
//  STATE
// ═══════════════════════════════════════
let tbFile = null, bsFile = null;
let analysisData = null;
// KEY STORAGE: maps account unique key → currently selected bs_head
// This is what gets sent to the server on Generate
let userMappings = {};

const BS_HEADS = [
  {v:"capital",       l:"Owner's Capital / Partners Capital"},
  {v:"lt_borrowings", l:"Long Term Borrowings"},
  {v:"st_borrowings", l:"Short Term Borrowings"},
  {v:"trade_payables",l:"Trade Payables (Creditors)"},
  {v:"advance_from_customer", l:"Advance from Customer (under Sundry Creditors)"},
  {v:"other_cl",      l:"Other Current Liabilities"},
  {v:"st_provisions", l:"Short Term Provisions"},
  {v:"fixed_assets",  l:"Fixed Assets / PPE"},
  {v:"investments",   l:"Non-Current Investments"},
  {v:"inventories",   l:"Closing Stock / Inventories"},
  {v:"trade_rec",     l:"Trade Receivables (Debtors)"},
  {v:"advance_to_supplier", l:"Advance to Supplier / Customer (under Sundry Debtors)"},
  {v:"cash_bank",     l:"Cash and Bank Balances"},
  {v:"stla",          l:"Short Term Loans & Advances"},
  {v:"other_ca",      l:"Other Current Assets"},
  {v:"revenue",       l:"Revenue from Operations"},
  {v:"other_income",  l:"Other Income"},
  {v:"opening_stock", l:"Opening Stock"},
  {v:"purchases",     l:"Purchases"},
  {v:"direct_expenses",l:"Direct Expenses"},
  {v:"employee_expenses",l:"Employee / Salary Expenses"},
  {v:"finance_cost",  l:"Finance Cost / Bank Interest"},
  {v:"depreciation",  l:"Depreciation"},
  {v:"other_expenses",l:"Other Expenses"},
  {v:"tax_expense",   l:"Tax Expense"},
  {v:"ignore",        l:"⊘ Ignore / Skip"},
];

const HEAD_LABEL = Object.fromEntries(BS_HEADS.map(h=>[h.v, h.l]));

// ═══════════════════════════════════════
//  STEPS
// ═══════════════════════════════════════
function goStep(n) {
  document.getElementById('step1').style.display = n===1?'block':'none';
  document.getElementById('step2b').style.display = n==='2b'?'block':'none';
  document.getElementById('step2').style.display = n===2?'block':'none';
  document.getElementById('step3').style.display = n===3?'block':'none';
  document.getElementById('loadWrap').style.display = 'none';
  // Step order: s1=1, s2b=2, s2=3, s3=4
  const order = {s1:1, s2b:2, s2:3, s3:4};
  const curVal = n===1?1 : n==='2b'?2 : n===2?3 : n===3?4 : 0;
  ['s1','s2b','s2','s3'].forEach(id=>{
    const s = document.getElementById(id);
    s.className = 'step-item' + (order[id]===curVal?' active':(order[id]<curVal?' done':''));
  });
  window.scrollTo({top:0,behavior:'smooth'});
}

// ═══════════════════════════════════════
//  FILE UPLOAD + DRAG & DROP
// ═══════════════════════════════════════
function onFile(inp, type) {
  const f = inp.files[0]; if(!f) return;
  _setFile(f, type);
}

function _setFile(f, type) {
  if (type==='tb') {
    tbFile = f;
    // Clear stale session mappings whenever a new TB file is loaded
    try { sessionStorage.removeItem('tb_mappings'); sessionStorage.removeItem('tb_mappings_fp'); } catch(e) {}
    document.getElementById('tbDone').style.display='block';
    document.getElementById('tbDone').textContent='✓ '+f.name;
    document.getElementById('tbZone').style.borderColor='var(--green)';
  } else {
    bsFile = f;
    document.getElementById('bsDone').style.display='block';
    document.getElementById('bsDone').textContent='✓ '+f.name;
    document.getElementById('bsZone').style.borderColor='var(--green)';
  }
  document.getElementById('analyseBtn').disabled = !(tbFile && bsFile);
}

// Drag-and-drop for both upload zones
['tbZone','bsZone'].forEach(id => {
  const zone = document.getElementById(id);
  if (!zone) return;
  const type = id === 'tbZone' ? 'tb' : 'bs';
  zone.addEventListener('dragover', e => { e.preventDefault(); zone.classList.add('drag'); });
  zone.addEventListener('dragleave', () => zone.classList.remove('drag'));
  zone.addEventListener('drop', e => {
    e.preventDefault(); zone.classList.remove('drag');
    const f = e.dataTransfer.files[0];
    if (f && (f.name.endsWith('.xlsx') || f.name.endsWith('.xls') || (type==='tb' && f.name.endsWith('.pdf')))) {
      _setFile(f, type);
      // Update the hidden input too
      const dt = new DataTransfer(); dt.items.add(f);
      zone.querySelector('input[type=file]').files = dt.files;
    }
  });
});

// ═══════════════════════════════════════
//  ANALYSE
// ═══════════════════════════════════════
async function doAnalyse() {
  const btn = document.getElementById('analyseBtn');
  btn.disabled = true; btn.textContent = '⏳ Analysing...';
  document.getElementById('step1').style.display='none';
  document.getElementById('loadWrap').style.display='block';
  document.getElementById('loadMsg').textContent = 'Reading trial balance and auto-classifying accounts...';

  const fd = new FormData();
  fd.append('tb_file', tbFile);

  try {
    const res = await fetch('/tb-analyse', {method:'POST', body:fd, credentials:'include'});
    const data = await res.json();

    if (data.status !== 'success') {
      document.getElementById('loadWrap').style.display='none';
      document.getElementById('step1').style.display='block';
      btn.disabled=false; btn.textContent='🔍 Analyse Trial Balance';
      if (res.status === 401) {
        // Session expired — redirect to login
        if (confirm('Session expired. Click OK to go to login page.')) {
          window.location.href = '/login?next=' + encodeURIComponent(window.location.pathname);
        }
      } else {
        alert('Error: ' + data.message);
      }
      return;
    }

    analysisData = data;
    userMappings = {};
    (data.accounts || []).forEach(a => {
      userMappings[a.key] = a.bs_head || 'ignore';
    });

    // Restore saved mappings from sessionStorage ONLY if they belong to
    // the same TB file (matched by a fingerprint of account keys).
    // Without this guard, stale mappings from a previous session (e.g.
    // all accounts mapped to 'other_cl' by an old buggy version) get
    // restored over the correct new auto-classifications.
    try {
      const saved = JSON.parse(sessionStorage.getItem('tb_mappings') || '{}');
      const savedFp = sessionStorage.getItem('tb_mappings_fp') || '';
      const currentFp = Object.keys(userMappings).sort().slice(0,5).join('|');
      if (savedFp === currentFp) {
        Object.keys(saved).forEach(k => {
          if (saved[k] && userMappings.hasOwnProperty(k)) userMappings[k] = saved[k];
        });
      } else {
        // Different TB file — discard stale mappings
        sessionStorage.removeItem('tb_mappings');
        sessionStorage.removeItem('tb_mappings_fp');
      }
    } catch(e) {}

    buildMappingUI(data);
    // Go to Capital & FA step first, then user proceeds to mapping
    goToCapFA();

  } catch(e) {
    alert('Network error: '+e);
    document.getElementById('step1').style.display='block';
    document.getElementById('loadWrap').style.display='none';
    btn.disabled=false; btn.textContent='🔍 Analyse Trial Balance';
  }
}

// ═══════════════════════════════════════
//  BUILD MAPPING UI
// ═══════════════════════════════════════
function buildMappingUI(data) {
  const accts = data.accounts || [];
  const fi = data.detection || {};
  const colLetter = (idx) => idx != null && idx >= 0 ? String.fromCharCode(65 + idx) : null;
  const drL = colLetter(fi.debit_col);
  const crL = colLetter(fi.credit_col);
  const netL = colLetter(fi.net_col);
  let colInfo = '';
  if (drL && crL) { colInfo = `Dr: <strong>${drL}</strong> | Cr: <strong>${crL}</strong>`; }
  else if (netL) { colInfo = `Amount: <strong>${netL}</strong>`; }
  else { colInfo = `Amounts: <strong>auto</strong>`; }

  document.getElementById('tbFormatBox').innerHTML =
    `<strong>📊 Detected:</strong> ${fi.format_type ? 'Format '+fi.format_type : 'Auto'} &nbsp;|&nbsp; ` +
    `Name col: <strong>${colLetter(fi.account_col)||'A'}</strong> &nbsp;|&nbsp; ` +
    colInfo + ` &nbsp;|&nbsp; ` +
    `<strong>${accts.length}</strong> accounts`;

  const hi = accts.filter(a=>a.confidence==='high').length;
  const me = accts.filter(a=>a.confidence==='med').length;
  const lo = accts.filter(a=>a.confidence==='low').length;
  document.getElementById('sumGrid').innerHTML = `
    <div class="sum-card"><div class="sum-val">${accts.length}</div><div class="sum-lbl">Total</div></div>
    <div class="sum-card"><div class="sum-val" style="color:var(--green)">${hi}</div><div class="sum-lbl">Auto ✅</div></div>
    <div class="sum-card"><div class="sum-val" style="color:#F59E0B">${me}</div><div class="sum-lbl">Review ⚠️</div></div>
    <div class="sum-card"><div class="sum-val" style="color:#EF4444">${lo}</div><div class="sum-lbl">Manual ❌</div></div>`;

  const checks = data.pre_checks || [];
  document.getElementById('preChecks').innerHTML = checks.map(c=>
    `<div style="padding:6px 12px;border-radius:6px;font-size:12px;margin-bottom:6px;
      background:${c.ok?'#F0FDF4':'#FFFBEB'};color:${c.ok?'#065F46':'#92400E'};
      border:1px solid ${c.ok?'#BBF7D0':'#FDE68A'}">${c.ok?'✅':'⚠️'} ${c.message}</div>`
  ).join('');

  document.getElementById('mapSub').textContent =
    `${accts.length} accounts · ${hi} auto-mapped · ${me+lo} need review`;

  rebuildPanels();
}

// BS heads go in left panel, P&L heads in right panel
const BS_HEAD_KEYS = ['capital','lt_borrowings','st_borrowings',
  'trade_payables','advance_from_customer','other_cl',
  'st_provisions','fixed_assets','investments','inventories',
  'trade_rec','advance_to_supplier','cash_bank','stla','other_ca'];
const PL_HEAD_KEYS = ['revenue','other_income','opening_stock','purchases','direct_expenses',
  'employee_expenses','finance_cost','depreciation','other_expenses','tax_expense'];

function rebuildPanels() {
  const accts = analysisData?.accounts || [];
  // Group by CURRENT userMappings value
  const groups = {};
  accts.forEach(a => {
    const h = userMappings[a.key] || a.bs_head || 'ignore';
    if (!groups[h]) groups[h] = [];
    groups[h].push(a);
  });

  // Low confidence accounts with no user override
  const lowConf = accts.filter(a => a.confidence === 'low' && !(userMappings[a.key] && userMappings[a.key] !== 'ignore'));

  // ── FIX (Issue 1): Use the server-provided manual_review list (full
  // account objects from tb_processor) and split them by suggested_side
  // so the user sees them at the BOTTOM of the BS / P&L panels with a
  // dropdown populated from bs_head_options. Submission still happens
  // through userMappings (keyed by `name_row`).
  const manualReview   = analysisData?.manual_review || [];
  const bsHeadOptions  = analysisData?.bs_head_options || [];
  const manualBS = manualReview.filter(m => (m.suggested_side || 'asset') === 'asset');
  const manualPL = manualReview.filter(m => (m.suggested_side || 'asset') === 'liability');

  let bsHtml = '';
  if (lowConf.length) bsHtml += buildGroup('❌ Needs Manual Mapping', lowConf, true, true);
  BS_HEAD_KEYS.forEach(h => {
    const g = groups[h] || [];
    if (g.length) bsHtml += buildGroup(HEAD_LABEL[h]||h, g, false, false);
  });
  if (groups['ignore']?.length) bsHtml += buildGroup('Ignored', groups['ignore'], false, false);
  // Append server-provided Manual rows at the BOTTOM of BS panel
  if (manualBS.length) bsHtml += buildManualGroup('🔍 Manual Review — Dr Balances (Asset side)', manualBS, bsHeadOptions);
  document.getElementById('bsPanel').innerHTML = bsHtml || '<p style="padding:16px;color:var(--muted);font-size:12px">No BS accounts</p>';

  let plHtml = '';
  PL_HEAD_KEYS.forEach(h => {
    const g = groups[h] || [];
    if (g.length) plHtml += buildGroup(HEAD_LABEL[h]||h, g, false, false);
  });
  // Append server-provided Manual rows at the BOTTOM of P&L panel
  if (manualPL.length) plHtml += buildManualGroup('🔍 Manual Review — Cr Balances (Income / Liability side)', manualPL, bsHeadOptions);
  document.getElementById('plPanel').innerHTML = plHtml || '<p style="padding:16px;color:var(--muted);font-size:12px">No P&L accounts</p>';
}

// ── NEW: Build a group panel for server-provided manual_review items.
// These items only carry {name,row,group,net,dr_cr,bs_head,suggested_side}
// (no `key`), so we look up the matching account in analysisData.accounts
// (which DOES have `key`) to wire the dropdown back into userMappings.
function _findAcctKeyForManual(m) {
  const accts = analysisData?.accounts || [];
  // Primary match: by row number
  if (m.row != null) {
    const byRow = accts.find(a => a.row === m.row && a.name === m.name);
    if (byRow) return byRow.key;
    const byRowOnly = accts.find(a => a.row === m.row);
    if (byRowOnly) return byRowOnly.key;
  }
  // Fallback: by name only
  const byName = accts.find(a => (a.name || '').toUpperCase() === (m.name || '').toUpperCase());
  if (byName) return byName.key;
  // Last resort: synthesize a key in the same format tb_processor uses
  return `${m.name}_${m.row || 0}`;
}

function buildManualGroup(title, manualItems, headOptions) {
  if (!manualItems || !manualItems.length) return '';
  const total = manualItems.reduce((s,m) => s + Math.abs(m.net || 0), 0);
  const opts = (headOptions && headOptions.length)
    ? headOptions
    : BS_HEADS.map(h => ({key: h.v, label: h.l}));

  const rows = manualItems.map(m => {
    const net = m.net || 0;
    const drcr = m.dr_cr || (net < 0 ? 'Cr' : 'Dr');
    const amtCls = drcr === 'Cr' ? 'cr' : 'dr';
    const amtStr = drcr + ' ₹' + Math.abs(net).toLocaleString('en-IN', {maximumFractionDigits:2});
    const key = _findAcctKeyForManual(m);
    const currentHead = userMappings[key] || m.bs_head || 'ignore';
    const selOpts = opts.map(o =>
      `<option value="${escHtml(o.key)}"${currentHead === o.key ? ' selected' : ''}>${escHtml(o.label)}</option>`
    ).join('') + `<option value="ignore"${currentHead === 'ignore' ? ' selected' : ''}>⊘ Ignore / Skip</option>`;

    return `<tr>
      <td><div class="acc-name">${escHtml(m.name)}</div><div class="acc-grp">${escHtml(m.group||'')}</div></td>
      <td class="amt ${amtCls}">${amtStr}</td>
      <td><span class="conf-pill conf-low">❌ Manual</span></td>
      <td><select class="map-sel" data-key="${escHtml(key)}" onchange="onMapChange(this)">
        ${selOpts}
      </select></td>
    </tr>`;
  }).join('');

  const id = 'grp_manual_' + title.replace(/[^a-z0-9]/gi,'_');
  return `<div style="margin-bottom:8px;border-radius:8px;overflow:hidden;border:1px solid #FDE68A">
    <div style="padding:10px 14px;background:#FFFBEB;display:flex;justify-content:space-between;align-items:center;cursor:pointer;user-select:none" onclick="toggleGroup('${id}',this)">
      <span style="font-size:13px;font-weight:700;color:#92400E"><span class="grp-arrow">▼</span> ${escHtml(title)}</span>
      <span style="font-size:12px;font-weight:600;color:var(--ink)">₹${Math.round(total).toLocaleString('en-IN')} <span style="color:var(--muted);font-weight:400">(${manualItems.length})</span></span>
    </div>
    <div id="${id}">
      <table class="map-table">
        <thead><tr><th>Account Name</th><th style="text-align:right">Balance</th><th>Status</th><th>Map To BS Head</th></tr></thead>
        <tbody>${rows}</tbody>
      </table>
    </div>
  </div>`;
}

function buildGroup(title, accounts, highlight, startExpanded) {
  const total = accounts.reduce((s,a)=>s+Math.abs(a.net||0),0);
  const rows = accounts.map(a => {
    const net = a.net || 0;
    const amtCls = net < 0 ? 'cr' : 'dr';
    const amtStr = (net<0?'Cr ':'Dr ') + '₹' + Math.abs(net).toLocaleString('en-IN',{maximumFractionDigits:2});
    const conf = a.confidence || 'low';
    const pill = conf==='high' ? '<span class="conf-pill conf-high">✅ Auto</span>'
               : conf==='med'  ? '<span class="conf-pill conf-med">⚠️ Review</span>'
               : conf==='user' ? '<span class="conf-pill conf-user">🔵 User</span>'
               :                 '<span class="conf-pill conf-low">❌ Manual</span>';

    // Use CURRENT mapping from userMappings for selected value
    const currentHead = userMappings[a.key] || a.bs_head || 'ignore';
    const selOpts = BS_HEADS.map(h =>
      `<option value="${h.v}"${currentHead===h.v?' selected':''}>${h.l}</option>`
    ).join('');

    return `<tr>
      <td><div class="acc-name">${escHtml(a.name)}</div><div class="acc-grp">${escHtml(a.group||'')}</div></td>
      <td class="amt ${amtCls}">${amtStr}</td>
      <td>${pill}</td>
      <td><select class="map-sel" data-key="${escHtml(a.key)}" onchange="onMapChange(this)">
        ${selOpts}
      </select></td>
    </tr>`;
  }).join('');

  const bg = highlight ? '#FFFBEB' : '#FAFAFA';
  const border = highlight ? '1px solid #FDE68A' : '1px solid var(--border)';
  const id = 'grp_' + title.replace(/[^a-z0-9]/gi,'_');
  const collapsed = startExpanded ? '' : 'display:none';
  const arrow = startExpanded ? '▼' : '▶';

  return `<div style="margin-bottom:8px;border-radius:8px;overflow:hidden;border:${border}">
    <div style="padding:10px 14px;background:${bg};display:flex;justify-content:space-between;align-items:center;cursor:pointer;user-select:none" onclick="toggleGroup('${id}',this)">
      <span style="font-size:13px;font-weight:700"><span class="grp-arrow">${arrow}</span> ${escHtml(title)}</span>
      <span style="font-size:12px;font-weight:600;color:var(--ink)">₹${Math.round(total).toLocaleString('en-IN')} <span style="color:var(--muted);font-weight:400">(${accounts.length})</span></span>
    </div>
    <div id="${id}" style="${collapsed}">
      <table class="map-table">
        <thead><tr><th>Account Name</th><th style="text-align:right">Balance</th><th>Status</th><th>Map To BS Head</th></tr></thead>
        <tbody>${rows}</tbody>
      </table>
    </div>
  </div>`;
}

function toggleGroup(id, headerEl) {
  const el = document.getElementById(id);
  if (!el) return;
  const showing = el.style.display === 'none';
  el.style.display = showing ? '' : 'none';
  // Update arrow
  if (headerEl) {
    const arrow = headerEl.querySelector('.grp-arrow');
    if (arrow) arrow.textContent = showing ? '▼' : '▶';
  }
}
function expandAll() {
  document.querySelectorAll('[id^="grp_"]').forEach(el => { el.style.display = ''; });
  document.querySelectorAll('.grp-arrow').forEach(el => { el.textContent = '▼'; });
}

function switchTab(tab) {
  const bsP = document.getElementById('bsPanel');
  const plP = document.getElementById('plPanel');
  const bsB = document.getElementById('tabBS');
  const plB = document.getElementById('tabPL');
  if (tab === 'bs') {
    bsP.style.display = ''; plP.style.display = 'none';
    bsB.style.background = 'var(--brand)'; bsB.style.color = '#fff';
    plB.style.background = '#fff'; plB.style.color = 'var(--brand)';
  } else {
    bsP.style.display = 'none'; plP.style.display = '';
    plB.style.background = 'var(--brand)'; plB.style.color = '#fff';
    bsB.style.background = '#fff'; bsB.style.color = 'var(--brand)';
  }
}

// ═══════════════════════════════════════
//  KEY FIX: onMapChange stores to userMappings immediately
// ═══════════════════════════════════════
function onMapChange(sel) {
  const key = sel.dataset.key;
  const val = sel.value;
  userMappings[key] = val;
  sel.classList.add('changed');
  try {
    sessionStorage.setItem('tb_mappings', JSON.stringify(userMappings));
    const fp = Object.keys(userMappings).sort().slice(0,5).join('|');
    sessionStorage.setItem('tb_mappings_fp', fp);
  } catch(e) {}
  // Track expanded groups before rebuild
  const expanded = new Set();
  document.querySelectorAll('[id^="grp_"]').forEach(el => {
    if (el.style.display !== 'none') expanded.add(el.id);
  });
  rebuildPanels();
  // Restore expanded state
  expanded.forEach(id => {
    const el = document.getElementById(id);
    if (el) {
      el.style.display = '';
      const hdr = el.previousElementSibling;
      if (hdr) { const a = hdr.querySelector('.grp-arrow'); if (a) a.textContent = '▼'; }
    }
  });
}

// ═══════════════════════════════════════
//  STEP 2.5: CAPITAL & FIXED ASSETS
// ═══════════════════════════════════════
let capData = null, faData = null;

async function goToCapFA() {
  document.getElementById('step1').style.display = 'none';
  document.getElementById('loadWrap').style.display = 'block';
  document.getElementById('loadMsg').textContent = 'Reading Capital Account & Fixed Assets from BS template...';

  try {
    const fd = new FormData();
    fd.append('bs_file', bsFile);
    const res = await fetch('/tb-read-bs', {method:'POST', body:fd, credentials:'include'});
    const data = await res.json();
    document.getElementById('loadWrap').style.display = 'none';

    if (data.status !== 'success') {
      // If reading fails, still proceed — user can fill manually later
      capData = null; faData = null;
      buildCapTable(null);
      buildFATable(null);
      goStep('2b');
      return;
    }

    capData = data.capital;
    faData  = data.fixed_assets;
    buildCapTable(capData);
    buildFATable(faData);
    goStep('2b');

  } catch(e) {
    document.getElementById('loadWrap').style.display = 'none';
    capData = null; faData = null;
    buildCapTable(null);
    buildFATable(null);
    goStep('2b');
  }
}

function buildCapTable(cap) {
  const wrap = document.getElementById('capTableWrap');
  if (!cap || !cap.partners || !cap.partners.length) {
    wrap.innerHTML = '<p style="color:var(--muted);font-size:12px">No capital account sheet found in BS template. You can fill it manually in Excel after download.</p>';
    return;
  }
  // Detect columns from the template data
  const cols = cap.columns || [];
  const hasInterest = cols.some(c => c.key === 'interest_on_capital');
  const hasSalary = cols.some(c => c.key === 'salary');

  let html = '<table style="width:100%;border-collapse:collapse;font-size:12px">';
  html += '<tr style="background:#F1F5F9"><th style="padding:8px;text-align:left;border:1px solid var(--border)">Name</th>';
  html += '<th style="padding:8px;text-align:right;border:1px solid var(--border)">Opening</th>';
  html += '<th style="padding:8px;text-align:center;border:1px solid var(--border)">Capital Introduced</th>';
  if (hasInterest) html += '<th style="padding:8px;text-align:center;border:1px solid var(--border)">Interest on Capital</th>';
  if (hasSalary) html += '<th style="padding:8px;text-align:center;border:1px solid var(--border)">Salary</th>';
  html += '<th style="padding:8px;text-align:center;border:1px solid var(--border)">Withdrawals</th></tr>';

  cap.partners.forEach((p, i) => {
    html += `<tr>
      <td style="padding:8px;border:1px solid var(--border);font-weight:600">${escHtml(p.name)}
        <input type="hidden" class="cap-row" value="${p.row}">
        <input type="hidden" class="cap-cols" value='${JSON.stringify(cap.col_map||{})}'>
      </td>
      <td style="padding:8px;border:1px solid var(--border);text-align:right;color:var(--muted)">₹${(p.opening||0).toLocaleString('en-IN',{maximumFractionDigits:2})}</td>
      <td style="padding:4px;border:1px solid var(--border)"><input type="number" class="cap-intro" data-idx="${i}" step="0.01" value="0" style="width:100%;padding:6px;border:1.5px solid var(--border);border-radius:6px;text-align:right;font-size:12px"></td>`;
    if (hasInterest) html += `<td style="padding:4px;border:1px solid var(--border)"><input type="number" class="cap-interest" data-idx="${i}" step="0.01" value="0" style="width:100%;padding:6px;border:1.5px solid var(--border);border-radius:6px;text-align:right;font-size:12px"></td>`;
    if (hasSalary) html += `<td style="padding:4px;border:1px solid var(--border)"><input type="number" class="cap-salary" data-idx="${i}" step="0.01" value="0" style="width:100%;padding:6px;border:1.5px solid var(--border);border-radius:6px;text-align:right;font-size:12px"></td>`;
    html += `<td style="padding:4px;border:1px solid var(--border)"><input type="number" class="cap-wd" data-idx="${i}" step="0.01" value="0" style="width:100%;padding:6px;border:1.5px solid var(--border);border-radius:6px;text-align:right;font-size:12px"></td>
    </tr>`;
  });
  html += '</table>';
  wrap.innerHTML = html;
}

function buildFATable(fa) {
  const wrap = document.getElementById('faTableWrap');
  if (!fa || !fa.assets || !fa.assets.length) {
    wrap.innerHTML = '<p style="color:var(--muted);font-size:12px">No fixed assets sheet found in BS template. You can fill it manually in Excel after download.</p>';
    return;
  }
  let html = '<table id="faTable" style="width:100%;border-collapse:collapse;font-size:12px">';
  html += '<tr style="background:#F1F5F9"><th style="padding:8px;text-align:left;border:1px solid var(--border)">Asset</th>';
  html += '<th style="padding:8px;text-align:right;border:1px solid var(--border)">Opening WDV</th>';
  html += '<th style="padding:8px;text-align:center;border:1px solid var(--border)">Additions &gt;180d</th>';
  html += '<th style="padding:8px;text-align:center;border:1px solid var(--border)">Additions &lt;180d</th>';
  html += '<th style="padding:8px;text-align:center;border:1px solid var(--border)">Sale</th>';
  html += '<th style="padding:8px;text-align:right;border:1px solid var(--border)">Rate %</th></tr>';
  fa.assets.forEach((a, i) => {
    html += buildFARow(a, i);
  });
  html += '</table>';
  wrap.innerHTML = html;
}

function buildFARow(a, i) {
  return `<tr class="fa-row" data-idx="${i}">
    <td style="padding:8px;border:1px solid var(--border);font-weight:600">${escHtml(a.name)}<input type="hidden" class="fa-rownum" value="${a.row}"></td>
    <td style="padding:8px;border:1px solid var(--border);text-align:right;color:var(--muted)">₹${(a.opening_wdv||0).toLocaleString('en-IN',{maximumFractionDigits:2})}</td>
    <td style="padding:4px;border:1px solid var(--border)"><input type="number" class="fa-add-gt" step="0.01" value="0" style="width:100%;padding:6px;border:1.5px solid var(--border);border-radius:6px;text-align:right;font-size:12px"></td>
    <td style="padding:4px;border:1px solid var(--border)"><input type="number" class="fa-add-lt" step="0.01" value="0" style="width:100%;padding:6px;border:1.5px solid var(--border);border-radius:6px;text-align:right;font-size:12px"></td>
    <td style="padding:4px;border:1px solid var(--border)"><input type="number" class="fa-sale" step="0.01" value="0" style="width:100%;padding:6px;border:1.5px solid var(--border);border-radius:6px;text-align:right;font-size:12px"></td>
    <td style="padding:8px;border:1px solid var(--border);text-align:right;color:var(--muted)">${a.rate||0}%</td>
  </tr>`;
}

// ── Add Asset modal functions (Bug 1 fix: proper section dropdown) ──
const FA_SECTION_RATES = {
  'plant_15':     { label: 'PLANT & MACHINERY', rate: 15 },
  'vehicle_15':   { label: 'VEHICLE',            rate: 15 },
  'computer_40':  { label: 'COMPUTERS',          rate: 40 },
  'furniture_10': { label: 'FURNITURE AND FIXTURES', rate: 10 },
  'building_10':  { label: 'BUILDING',           rate: 10 },
  'land_0':       { label: 'LAND',               rate: 0 },
  'other_custom': { label: null,                 rate: 15 },
};

function openAddAssetModal() {
  document.getElementById('newAssetName').value = '';
  document.getElementById('newAssetSection').value = 'plant_15';
  document.getElementById('newAssetRate').value = '15';
  document.getElementById('customRateWrap').style.display = 'none';
  const modal = document.getElementById('addAssetModal');
  modal.style.display = 'flex';
  setTimeout(() => document.getElementById('newAssetName').focus(), 100);
}

function closeAddAssetModal() {
  document.getElementById('addAssetModal').style.display = 'none';
}

function onAssetSectionChange() {
  const sec = document.getElementById('newAssetSection').value;
  const info = FA_SECTION_RATES[sec] || { rate: 15 };
  const customWrap = document.getElementById('customRateWrap');
  if (sec === 'other_custom') {
    customWrap.style.display = 'block';
    document.getElementById('newAssetRate').value = '15';
  } else {
    customWrap.style.display = 'none';
    document.getElementById('newAssetRate').value = info.rate;
  }
}

function confirmAddAsset() {
  const name = document.getElementById('newAssetName').value.trim();
  if (!name) { alert('Please enter an asset name.'); return; }
  const sec = document.getElementById('newAssetSection').value;
  const info = FA_SECTION_RATES[sec] || { rate: 15 };
  const rate = sec === 'other_custom'
    ? (parseFloat(document.getElementById('newAssetRate').value) || 15)
    : info.rate;
  const sectionLabel = info.label || 'PLANT & MACHINERY';

  addFARow(name, rate, sectionLabel);
  closeAddAssetModal();
}

function addFARow(name, rate, sectionLabel) {
  let tbl = document.getElementById('faTable');
  if (!tbl) {
    // Create table if it doesn't exist yet
    const wrap = document.getElementById('faTableWrap');
    wrap.innerHTML = '<table id="faTable" style="width:100%;border-collapse:collapse;font-size:12px"><tr style="background:#F1F5F9"><th style="padding:8px;text-align:left;border:1px solid var(--border)">Asset</th><th style="padding:8px;text-align:right;border:1px solid var(--border)">Opening WDV</th><th style="padding:8px;text-align:center;border:1px solid var(--border)">Additions &gt;180d</th><th style="padding:8px;text-align:center;border:1px solid var(--border)">Additions &lt;180d</th><th style="padding:8px;text-align:center;border:1px solid var(--border)">Sale</th><th style="padding:8px;text-align:right;border:1px solid var(--border)">Rate %</th></tr></table>';
    tbl = document.getElementById('faTable');
  }
  const idx = tbl.querySelectorAll('.fa-row').length;
  const tr = document.createElement('tr');
  tr.className = 'fa-row';
  tr.dataset.idx = idx;
  // FIX (2026-07-16): New assets (row=0) show an editable text input for the name
  // so the user can correct typos or rename before submitting. Static text was used
  // before, making the name uneditable once the row was added.
  tr.innerHTML = `
    <td style="padding:6px;border:1px solid var(--border);font-weight:600">
      <input type="text" class="fa-name-input" value="${escHtml(name)}"
        style="width:100%;border:1.5px solid var(--brand);border-radius:5px;
               padding:4px 7px;font-size:12px;font-weight:600;font-family:inherit;
               background:#EFF6FF;outline:none"
        placeholder="Asset name…">
      <input type="hidden" class="fa-rownum" value="0">
      <input type="hidden" class="fa-rate-val" value="${rate}">
      <input type="hidden" class="fa-section-val" value="${escHtml(sectionLabel||'PLANT & MACHINERY')}">
      <span style="display:block;font-size:10px;color:var(--muted);font-weight:400;margin-top:2px">${escHtml(sectionLabel||'')} · editable</span>
    </td>
    <td style="padding:8px;border:1px solid var(--border);text-align:right;color:var(--muted)">₹0</td>
    <td style="padding:4px;border:1px solid var(--border)"><input type="number" class="fa-add-gt" step="0.01" value="0" style="width:100%;padding:6px;border:1.5px solid var(--border);border-radius:6px;text-align:right;font-size:12px"></td>
    <td style="padding:4px;border:1px solid var(--border)"><input type="number" class="fa-add-lt" step="0.01" value="0" style="width:100%;padding:6px;border:1.5px solid var(--border);border-radius:6px;text-align:right;font-size:12px"></td>
    <td style="padding:4px;border:1px solid var(--border)"><input type="number" class="fa-sale" step="0.01" value="0" style="width:100%;padding:6px;border:1.5px solid var(--border);border-radius:6px;text-align:right;font-size:12px"></td>
    <td style="padding:8px;border:1px solid var(--border);text-align:right;color:var(--muted)">${rate}%</td>`;
  tbl.appendChild(tr);
}

// Close modal on backdrop click
document.addEventListener('click', function(e) {
  const modal = document.getElementById('addAssetModal');
  if (modal && e.target === modal) closeAddAssetModal();
});

function collectCapEntries() {
  const entries = [];
  document.querySelectorAll('.cap-row').forEach((el, i) => {
    const row = parseInt(el.value);
    let colMap = {};
    try { colMap = JSON.parse(document.querySelectorAll('.cap-cols')[i]?.value || '{}'); } catch(e) {}
    const intro = parseFloat(document.querySelectorAll('.cap-intro')[i]?.value) || 0;
    const interest = parseFloat(document.querySelectorAll('.cap-interest')[i]?.value) || 0;
    const salary = parseFloat(document.querySelectorAll('.cap-salary')[i]?.value) || 0;
    const wd = parseFloat(document.querySelectorAll('.cap-wd')[i]?.value) || 0;
    if (row && (intro || interest || salary || wd)) {
      entries.push({
        row,
        introduced: intro, introduced_col: colMap.introduced || 4,
        interest_on_capital: interest, interest_on_capital_col: colMap.interest_on_capital || 5,
        salary: salary, salary_col: colMap.salary || 6,
        withdrawals: wd, withdrawals_col: colMap.withdrawals || 7,
      });
    }
  });
  return entries;
}

function collectFAEntries() {
  const entries = [];
  document.querySelectorAll('.fa-row').forEach(tr => {
    const row = parseInt(tr.querySelector('.fa-rownum')?.value) || 0;
    const gt = parseFloat(tr.querySelector('.fa-add-gt')?.value) || 0;
    const lt = parseFloat(tr.querySelector('.fa-add-lt')?.value) || 0;
    const sale = parseFloat(tr.querySelector('.fa-sale')?.value) || 0;
    // FIX (2026-07-16): read name from the editable input (.fa-name-input) for
    // new assets (row=0). Old assets use static text extracted from the first <td>.
    let name = '';
    const nameInput = tr.querySelector('.fa-name-input');
    if (nameInput) {
      // New asset row — name is in the editable text input
      name = nameInput.value.trim();
    } else {
      // Existing asset row — name is static text in first <td>
      const nameEl = tr.querySelector('td:first-child');
      const nameNode = nameEl ? Array.from(nameEl.childNodes).find(n => n.nodeType === 3) : null;
      name = nameNode ? nameNode.textContent.trim() : (nameEl ? nameEl.textContent.trim() : '');
    }
    const rateEl = tr.querySelector('.fa-rate-val');
    const rate = rateEl ? (parseFloat(rateEl.value) || 0) : 0;
    const sectionEl = tr.querySelector('.fa-section-val');
    const section = sectionEl ? (sectionEl.value || '') : '';
    // For existing rows (row>0): only send if there's actual data
    if (row && (gt || lt || sale)) {
      entries.push({row, name, rate, section, additions_gt180: gt, additions_lt180: lt, sale});
    } else if (!row && name && (gt || lt || sale)) {
      // New asset: row=0, must send name, rate, section for server-side insertion
      entries.push({row: 0, name, rate, section, additions_gt180: gt, additions_lt180: lt, sale});
    }
  });
  return entries;
}

// ═══════════════════════════════════════
//  GENERATE — sends ALL data to server
// ═══════════════════════════════════════
async function doGenerate() {
  // Collect ALL current dropdown values
  document.querySelectorAll('.map-sel').forEach(sel => {
    const key = sel.dataset.key;
    if (key) userMappings[key] = sel.value;
  });

  document.getElementById('step2').style.display = 'none';
  document.getElementById('loadWrap').style.display = 'block';
  document.getElementById('loadMsg').textContent = 'Applying mapping and injecting figures into Balance Sheet...';

  const fd = new FormData();
  fd.append('tb_file', tbFile);
  fd.append('bs_file', bsFile);
  fd.append('cy_year', document.getElementById('cyYear').value);
  fd.append('client_name', document.getElementById('clientName').value || 'Client');
  fd.append('user_mappings', JSON.stringify(userMappings));
  fd.append('capital_entries', JSON.stringify(collectCapEntries()));
  fd.append('fa_entries', JSON.stringify(collectFAEntries()));

  try {
    const res = await fetch('/tb-process', {method:'POST', body:fd, credentials:'include'});
    const data = await res.json();
    document.getElementById('loadWrap').style.display = 'none';

    if (data.status !== 'success') {
      alert('Error: ' + data.message);
      document.getElementById('step2').style.display = 'block';
      return;
    }

    // Skip tally page — download directly
    const fn = data.filename || 'Balance_Sheet.xlsx';
    const dlUrl = '/download/' + data.file_id + '?fn=' + encodeURIComponent(fn);
    
    // Trigger download
    const a = document.createElement('a');
    a.href = dlUrl; a.download = fn; a.click();

    // ── FIX (Issue 2 & 3): Show P&L summary cards (Revenue, Other Income,
    // Direct Expenses, etc.) on the success page. Server now returns these
    // values from result["aggregated"] via /tb-process JSON.
    const t = data.tally || {};
    const ok = !!t.balanced;
    const fmtMoney = (n) => '₹' + (Math.round(n||0)).toLocaleString('en-IN');
    const plRows = [
      ['Revenue from Operations', data.revenue],
      ['Other Income',            data.other_income],          // NEW Issue 2
      ['Opening Stock',           data.opening_stock],
      ['Purchases',               data.purchases],
      ['Direct Expenses',         data.direct_expenses],       // NEW Issue 3
      ['Employee / Salary Exp.',  data.employee_expenses],
      ['Finance Cost',            data.finance_cost],
      ['Depreciation',            data.depreciation],
      ['Other Expenses',          data.other_expenses],
      ['Tax Expense',             data.tax_expense],
      ['Closing Stock',           data.closing_stock],
    ].filter(r => r[1] != null && Math.abs(r[1]) > 0.005);

    const plCardsHtml = plRows.map(r => `
      <div class="sum-card" style="padding:10px 12px;text-align:left">
        <div class="sum-lbl" style="margin:0 0 4px">${escHtml(r[0])}</div>
        <div class="sum-val" style="font-size:15px">${fmtMoney(r[1])}</div>
      </div>`).join('');

    document.getElementById('resBox').innerHTML = `
      <div style="text-align:center;padding:24px 20px 16px">
        <div style="font-size:48px;margin-bottom:8px">✅</div>
        <h2 style="font-size:20px;font-weight:800;margin-bottom:6px">Balance Sheet Downloaded!</h2>
        <p style="color:var(--muted);font-size:13px;margin-bottom:18px">${escHtml(fn)}</p>
        <a href="${dlUrl}" class="btn-main" style="display:inline-flex;padding:12px 32px;text-decoration:none">
          ⬇ Download Again
        </a>
      </div>

      <div class="${ok?'result-ok':'result-ok'}" style="margin-top:6px">
        <div style="font-size:16px;font-weight:800;color:#065F46">
          Balance Sheet Generated ✅
        </div>
      </div>

      <div style="margin-top:14px">
        <div class="trow"><span class="tlbl">Profit / (Loss)</span><span class="tval">${fmtMoney(t.profit)}</span></div>
        <div class="trow"><span class="tlbl">User Mapping Overrides Applied</span><span class="tval" style="color:var(--brand)">${t.user_mappings_applied||0}</span></div>
      </div>

      ${plCardsHtml ? `
      <h3 style="margin:20px 0 8px;font-size:13px;font-weight:700;color:var(--ink);text-transform:uppercase;letter-spacing:.04em">P&amp;L Summary</h3>
      <div class="sum-grid">${plCardsHtml}</div>` : ''}

      ${data.log ? '<div style="margin-top:10px;padding:10px;background:#F9FAFB;border-radius:8px;font-size:10px;color:var(--muted);max-height:120px;overflow-y:auto">'+data.log.slice(-12).map(l=>'<div>'+escHtml(l)+'</div>').join('')+'</div>' : ''}
    `;
    document.getElementById('resSub').textContent = fn;
    goStep(3);

  } catch(e) {
    alert('Error: '+e);
    document.getElementById('step2').style.display = 'block';
    document.getElementById('loadWrap').style.display = 'none';
  }
}

// ═══════════════════════════════════════
//  RESULT
// ═══════════════════════════════════════
function buildResult(data) {
  const t = data.tally || {};
  const ok = t.balanced;
  document.getElementById('resSub').textContent =
    (document.getElementById('clientName').value||'Balance Sheet') + ' · CY figures populated';

  document.getElementById('resBox').innerHTML = `
    <div class="result-ok">
      <div style="font-size:22px;margin-bottom:6px">🎉</div>
      <div style="font-size:16px;font-weight:800;color:#065F46">Balance Sheet Generated ✅</div>
    </div>
    <div style="margin-top:14px">
      <div class="trow"><span class="tlbl">Profit / (Loss)</span><span class="tval">₹${fmt(t.profit)}</span></div>
      <div class="trow"><span class="tlbl">User Mapping Overrides Applied</span><span class="tval" style="color:var(--brand)">${t.user_mappings_applied||0}</span></div>
    </div>
    ${data.log ? '<div style="margin-top:10px;padding:10px;background:#F9FAFB;border-radius:8px;font-size:10px;color:var(--muted);max-height:100px;overflow-y:auto">'+data.log.slice(-10).map(l=>'<div>'+escHtml(l)+'</div>').join('')+'</div>' : ''}`;

  const dlBtn = document.getElementById('dlBtn');
  dlBtn.href = '/download/' + data.file_id + '?fn=' + encodeURIComponent(data.filename);
  dlBtn.setAttribute('download', data.filename);
}

function fmt(n) { return (Math.round(n||0)).toLocaleString('en-IN'); }
function escHtml(s) { return String(s||'').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;'); }

// Drag & drop
['tbZone','bsZone'].forEach(id=>{
  const el=document.getElementById(id);
  el.addEventListener('dragover',e=>{e.preventDefault();el.classList.add('drag')});
  el.addEventListener('dragleave',()=>el.classList.remove('drag'));
  el.addEventListener('drop',e=>{
    e.preventDefault();el.classList.remove('drag');
    const f=e.dataTransfer.files[0]; if(!f) return;
    const type=id==='tbZone'?'tb':'bs';
    onFile({files:[f]},type);
    if(type==='tb') {
      tbFile=f;
      // Clear stale mappings from any previous session whenever a new
      // TB file is picked — prevents old classifications (e.g. all accounts
      // mapped to 'other_cl' by a previous buggy version) from overwriting
      // the fresh auto-classifications returned by the server.
      try {
        sessionStorage.removeItem('tb_mappings');
        sessionStorage.removeItem('tb_mappings_fp');
      } catch(e) {}
    } else { bsFile=f; }
    document.getElementById('analyseBtn').disabled=!(tbFile&&bsFile);
  });
});
</script><a href="https://wa.me/918427651580" target="_blank" class="wa-float" title="WhatsApp Support"><svg viewBox="0 0 24 24"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413z"/></svg></a>

<button class="help-btn" onclick="openHelp()" title="How to use this tool">?</button>
<div class="help-overlay" id="helpOverlay">
  <div class="help-modal">
    <div class="help-modal-head"><h3>How to Use — Trial Balance → Balance Sheet</h3><button class="help-close" onclick="closeHelp()">&#10005;</button></div>
    <div class="help-modal-body"><div class="help-step"><div class="help-step-num">1</div><div class="help-step-body"><h4>Upload Trial Balance</h4><p>Upload your Excel trial balance with account names and debit/credit balances.</p></div></div><div class="help-step"><div class="help-step-num">2</div><div class="help-step-body"><h4>Upload BS Template</h4><p>Upload your existing Balance Sheet template with CY column cells ready to fill.</p></div></div><div class="help-step"><div class="help-step-num">3</div><div class="help-step-body"><h4>Enter Details</h4><p>Set client name, financial year, and review auto-mapped accounts.</p></div></div><div class="help-step"><div class="help-step-num">4</div><div class="help-step-body"><h4>Fixed Assets & Capital</h4><p>Enter additions, sales, and capital account movements if prompted.</p></div></div><div class="help-step"><div class="help-step-num">5</div><div class="help-step-body"><h4>Generate & Download</h4><p>Click Generate — CY figures are injected into your BS template. Download instantly.</p></div></div><div class="help-tip">💡 Your BS template's formatting and formulas are never changed — only the CY figures are filled in.</div></div>
  </div>
</div>
<script>function openHelp(){document.getElementById('helpOverlay').classList.add('open')}function closeHelp(){document.getElementById('helpOverlay').classList.remove('open')}document.getElementById('helpOverlay').addEventListener('click',function(e){if(e.target===this)closeHelp()})</script>
</body></html>"""

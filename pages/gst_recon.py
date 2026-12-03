# Split out of app.py on 03-Dec-2026. Code moved unchanged.
from pages.common import BASE_CSS


# ══════════════════════════════════════════════════════════════════════════════
#  TEMPLATE — GST RECONCILIATION
# ══════════════════════════════════════════════════════════════════════════════

GST_RECON_T = r"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Cache-Control" content="no-cache, no-store, must-revalidate">
<meta http-equiv="Pragma" content="no-cache">
<meta http-equiv="Expires" content="0">
<title>GST Reconciliation – CA Toolkit</title>

<style>
""" + BASE_CSS + """
.nav-links{display:flex;gap:20px;list-style:none}
.nav-links a{text-decoration:none;color:var(--muted);font-size:13px;font-weight:500;transition:color .2s}
.nav-links a:hover{color:var(--brand)}
.hero{text-align:center;padding:40px 24px 30px;max-width:700px;margin:0 auto}
.hero-badge{display:inline-flex;align-items:center;gap:6px;background:#FEF3C7;
            color:#92400E;border:1px solid #FDE68A;border-radius:99px;
            padding:5px 14px;font-size:12px;font-weight:600;margin-bottom:18px}
h1{font-size:clamp(22px,3.5vw,34px);font-weight:800;line-height:1.15;letter-spacing:-.5px;margin-bottom:10px}
h1 em{font-style:normal;color:var(--accent)}
.hero p{font-size:14px;color:var(--muted);line-height:1.7;max-width:520px;margin:0 auto}
.main{max-width:900px;margin:0 auto;padding:30px 24px}
.card{background:var(--white);border-radius:var(--radius);border:1px solid var(--border);
      box-shadow:var(--shadow);overflow:hidden;margin-bottom:24px}
.card-head{padding:14px 20px;border-bottom:1px solid var(--border);display:flex;align-items:center;gap:10px}
.card-head .icon{width:32px;height:32px;border-radius:8px;display:flex;align-items:center;justify-content:center;font-size:16px}
.card-head h2{font-size:14px;font-weight:700}
.card-body{padding:20px}
.field{margin-bottom:16px}
label{display:block;font-size:11px;font-weight:600;text-transform:uppercase;letter-spacing:.04em;color:var(--muted);margin-bottom:5px}
.hint{font-size:11px;color:var(--muted);margin-top:4px}
.dropzone{border:2px dashed var(--border);border-radius:10px;padding:24px 14px;text-align:center;cursor:pointer;transition:all .2s;position:relative;background:var(--bg)}
.dropzone:hover,.dropzone.drag{border-color:var(--brand);background:#EFF6FF}
.dropzone input{position:absolute;inset:0;opacity:0;cursor:pointer;width:100%;height:100%;pointer-events:none}
.dz-icon{font-size:26px;margin-bottom:6px}
.dz-text{font-size:12px;color:var(--muted)}
.dz-text strong{color:var(--brand)}
.dz-file{font-size:12px;font-weight:600;color:var(--green);margin-top:5px;display:none}
.row2{display:grid;grid-template-columns:1fr 1fr;gap:12px}
input[type=text]{width:100%;border:1.5px solid var(--border);border-radius:8px;padding:9px 12px;font-size:13px;font-family:inherit;outline:none;transition:border .2s;box-sizing:border-box}
input[type=text]:focus{border-color:var(--brand)}
.btn{width:100%;padding:12px;background:var(--brand);color:#fff;border:none;border-radius:10px;font-size:14px;font-weight:700;cursor:pointer;display:flex;align-items:center;justify-content:center;gap:8px;transition:background .2s;font-family:inherit}
.btn:hover{background:#1E40AF}
.btn:disabled{background:#93C5FD;cursor:not-allowed}
.spinner{display:none;width:16px;height:16px;border:2.5px solid #fff;border-top-color:transparent;border-radius:50%;animation:spin .7s linear infinite}
@keyframes spin{to{transform:rotate(360deg)}}
.status{padding:14px 16px;border-radius:10px;font-size:13px;margin-top:16px;display:none;line-height:1.6}
.status.success{background:#ECFDF5;border:1px solid #A7F3D0;color:#065F46}
.status.error{background:#FEF2F2;border:1px solid #FECACA;color:#991B1B}
.dl-link{display:none;margin-top:14px;padding:12px 18px;background:#ECFDF5;border:1px solid #A7F3D0;border-radius:10px;color:#065F46;font-weight:700;font-size:13px;text-decoration:none;text-align:center}
.dl-link:hover{background:#D1FAE5}
.info-box{background:#FEF3C7;border:1px solid #FDE68A;border-radius:10px;padding:14px 16px;font-size:12px;color:#92400E;line-height:1.7;margin-bottom:16px}
.log-list{margin:10px 0 0;padding:0;list-style:none;font-size:12px;line-height:1.8}
.log-list li{padding:2px 0}
.mapping-row{display:grid;grid-template-columns:80px 1fr 30px;gap:8px;align-items:center;margin-bottom:8px}
.mapping-row input{font-size:13px}
.mapping-row .remove-btn{background:none;border:none;color:#EF4444;cursor:pointer;font-size:18px;padding:0}
#add-mapping{background:none;border:1px dashed var(--border);border-radius:8px;padding:8px;font-size:12px;color:var(--muted);cursor:pointer;width:100%;margin-top:4px}
#add-mapping:hover{border-color:var(--brand);color:var(--brand)}
</style><script>
function gstDrop(e,dzId,inputId,sfId){
  e.preventDefault();e.stopPropagation();
  var dz=document.getElementById(dzId);if(dz)dz.classList.remove('drag');
  var inp=document.getElementById(inputId);if(!inp)return;
  var files=e.dataTransfer&&e.dataTransfer.files;if(!files||!files.length)return;
  try{var dt=new DataTransfer();dt.items.add(files[0]);inp.files=dt.files;}catch(_){}
  if(inp.files&&inp.files.length){
    var sf=document.getElementById(sfId);
    if(sf){sf.textContent='✓ '+inp.files[0].name;sf.style.display='block';}
    if(sfId==='sf-gst')setTimeout(function(){if(typeof detectStateCodes==='function')detectStateCodes(inp.files[0]);},0);
  }
}
function gstDragOver(e,dzId){
  e.preventDefault();e.stopPropagation();
  if(e.dataTransfer)e.dataTransfer.dropEffect='copy';
  var dz=document.getElementById(dzId);if(dz)dz.classList.add('drag');
}
function gstDragLeave(e,dzId){
  var dz=document.getElementById(dzId);
  if(dz&&!dz.contains(e.relatedTarget))dz.classList.remove('drag');
}
</script>
</head><body>
<nav>
  <a href="/" class="logo">CA<span class="logo-dot"></span><span>Toolkit</span></a>
  <div class="nav-right">
    {% if username %}<div class="nav-user"><span class="nav-avatar">{{ username[0].upper() }}</span><strong>{{ username }}</strong></div><div class="nav-sep"></div>{% if is_admin %}<a href="/admin" class="nav-btn ghost">⚙ Admin</a>{% endif %}{% endif %}
    <a href="/" class="nav-btn dash">⬅ Dashboard</a>
    {% if username %}<a href="/logout" class="nav-link">Sign out</a>{% else %}<a href="/login" class="nav-btn">Sign In →</a>{% endif %}
  </div>
</nav>

<div class="hero">
  <div class="hero-badge">📊 GST Reconciliation</div>
  <h1>Sales <em>Books vs GSTR 3B</em> <span style="font-size:11px;background:#16a34a;color:#fff;padding:2px 8px;border-radius:99px;vertical-align:middle;font-weight:600">v3.0</span></h1>
  <p>Upload your month-wise sales summary and GSTR 3B PDFs to get an instant reconciliation report showing differences by state and month.</p>
</div>
<div class="main">
  <div class="card">
    <div class="card-head">
      <div class="icon" style="background:#FEF3C7">📄</div>
      <div><h2>Upload Files</h2><p style="font-size:12px;color:var(--muted)">Sales summary (.xlsx) + GSTR 3B PDFs (.zip)</p></div>
    </div>
    <div class="card-body">

      <div class="info-box">
        <strong>✏️ Sales Entry:</strong> Select financial year and type your monthly sales figures directly — no Excel needed.<br>
        <strong>📁 GSTR 3B ZIP:</strong> Upload your ZIP of GSTR-3B PDFs. No sub-folder structure required — state code is auto-detected from filename or PDF. Reads Table 3.1 A+B+C+E only.
      </div>

      <!-- ── FY Selector + Manual Month Entry (default) ── -->
      <div class="field" style="margin-bottom:10px">
        <label>Financial Year</label>
        <select id="fy-select" onchange="buildMonthInputs()"
          style="width:100%;border:1.5px solid var(--border);border-radius:8px;padding:9px 12px;font-size:13px;font-family:inherit;outline:none">
          <option value="2026-27" selected>2026-27 (Apr 2026 – Mar 2027)</option>
          <option value="2025-26">2025-26 (Apr 2025 – Mar 2026)</option>
          <option value="2024-25">2024-25 (Apr 2024 – Mar 2025)</option>
          <option value="2023-24">2023-24 (Apr 2023 – Mar 2024)</option>
        </select>
      </div>

      <!-- Consolidated / Split toggle -->
      <div class="field" style="margin-bottom:10px">
        <label style="display:flex;align-items:center;gap:10px;cursor:pointer;font-size:13px;font-weight:600;text-transform:none;letter-spacing:0">
          <input type="checkbox" id="consolidated-chk" onchange="onConsolidatedChange()"
            style="width:18px;height:18px;accent-color:var(--brand);cursor:pointer;flex-shrink:0"/>
          <span>
            <strong>Consolidated Sales Data</strong>
            <span style="font-weight:400;color:var(--muted);margin-left:6px">— tick if you have ONE total figure per month (all states combined)</span>
          </span>
        </label>
        <div id="consolidated-hint" style="display:none;margin-top:8px;padding:8px 12px;background:#EFF6FF;border:1px solid #BFDBFE;border-radius:8px;font-size:12px;color:#1E40AF">
          ✅ <strong>Consolidated mode:</strong> One total sales figure per month, compared against sum of all GSTR 3B states.
        </div>
        <div id="split-hint" style="margin-top:8px;padding:8px 12px;background:#F0FDF4;border:1px solid #BBF7D0;border-radius:8px;font-size:12px;color:#065F46">
          📍 <strong>Location-wise mode:</strong> Upload Excel and map each state column below.
        </div>
      </div>

      <!-- Manual month entry grid -->
      <div id="manual-entry-section">
        <label style="display:block;font-size:11px;font-weight:600;text-transform:uppercase;letter-spacing:.04em;color:var(--muted);margin-bottom:8px">
          Monthly Sales (₹) — <span id="fy-label">2026-27</span>
        </label>
        <div id="month-inputs-grid" style="display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-bottom:10px">
<div style="display:flex;flex-direction:column;gap:3px"><label style="font-size:10px;font-weight:600;color:#4B6A72;text-transform:uppercase;display:block;margin-bottom:3px">April 2026</label><input type="number" min="0" step="0.01" id="ms_apr-26" placeholder="0.00" style="border:1.5px solid #E0F2EE;border-radius:8px;padding:7px 9px;font-size:13px;font-family:inherit;outline:none;width:100%;box-sizing:border-box"></div><div style="display:flex;flex-direction:column;gap:3px"><label style="font-size:10px;font-weight:600;color:#4B6A72;text-transform:uppercase;display:block;margin-bottom:3px">May 2026</label><input type="number" min="0" step="0.01" id="ms_may-26" placeholder="0.00" style="border:1.5px solid #E0F2EE;border-radius:8px;padding:7px 9px;font-size:13px;font-family:inherit;outline:none;width:100%;box-sizing:border-box"></div><div style="display:flex;flex-direction:column;gap:3px"><label style="font-size:10px;font-weight:600;color:#4B6A72;text-transform:uppercase;display:block;margin-bottom:3px">June 2026</label><input type="number" min="0" step="0.01" id="ms_jun-26" placeholder="0.00" style="border:1.5px solid #E0F2EE;border-radius:8px;padding:7px 9px;font-size:13px;font-family:inherit;outline:none;width:100%;box-sizing:border-box"></div><div style="display:flex;flex-direction:column;gap:3px"><label style="font-size:10px;font-weight:600;color:#4B6A72;text-transform:uppercase;display:block;margin-bottom:3px">July 2026</label><input type="number" min="0" step="0.01" id="ms_jul-26" placeholder="0.00" style="border:1.5px solid #E0F2EE;border-radius:8px;padding:7px 9px;font-size:13px;font-family:inherit;outline:none;width:100%;box-sizing:border-box"></div><div style="display:flex;flex-direction:column;gap:3px"><label style="font-size:10px;font-weight:600;color:#4B6A72;text-transform:uppercase;display:block;margin-bottom:3px">August 2026</label><input type="number" min="0" step="0.01" id="ms_aug-26" placeholder="0.00" style="border:1.5px solid #E0F2EE;border-radius:8px;padding:7px 9px;font-size:13px;font-family:inherit;outline:none;width:100%;box-sizing:border-box"></div><div style="display:flex;flex-direction:column;gap:3px"><label style="font-size:10px;font-weight:600;color:#4B6A72;text-transform:uppercase;display:block;margin-bottom:3px">September 2026</label><input type="number" min="0" step="0.01" id="ms_sep-26" placeholder="0.00" style="border:1.5px solid #E0F2EE;border-radius:8px;padding:7px 9px;font-size:13px;font-family:inherit;outline:none;width:100%;box-sizing:border-box"></div><div style="display:flex;flex-direction:column;gap:3px"><label style="font-size:10px;font-weight:600;color:#4B6A72;text-transform:uppercase;display:block;margin-bottom:3px">October 2026</label><input type="number" min="0" step="0.01" id="ms_oct-26" placeholder="0.00" style="border:1.5px solid #E0F2EE;border-radius:8px;padding:7px 9px;font-size:13px;font-family:inherit;outline:none;width:100%;box-sizing:border-box"></div><div style="display:flex;flex-direction:column;gap:3px"><label style="font-size:10px;font-weight:600;color:#4B6A72;text-transform:uppercase;display:block;margin-bottom:3px">November 2026</label><input type="number" min="0" step="0.01" id="ms_nov-26" placeholder="0.00" style="border:1.5px solid #E0F2EE;border-radius:8px;padding:7px 9px;font-size:13px;font-family:inherit;outline:none;width:100%;box-sizing:border-box"></div><div style="display:flex;flex-direction:column;gap:3px"><label style="font-size:10px;font-weight:600;color:#4B6A72;text-transform:uppercase;display:block;margin-bottom:3px">December 2026</label><input type="number" min="0" step="0.01" id="ms_dec-26" placeholder="0.00" style="border:1.5px solid #E0F2EE;border-radius:8px;padding:7px 9px;font-size:13px;font-family:inherit;outline:none;width:100%;box-sizing:border-box"></div><div style="display:flex;flex-direction:column;gap:3px"><label style="font-size:10px;font-weight:600;color:#4B6A72;text-transform:uppercase;display:block;margin-bottom:3px">January 2027</label><input type="number" min="0" step="0.01" id="ms_jan-27" placeholder="0.00" style="border:1.5px solid #E0F2EE;border-radius:8px;padding:7px 9px;font-size:13px;font-family:inherit;outline:none;width:100%;box-sizing:border-box"></div><div style="display:flex;flex-direction:column;gap:3px"><label style="font-size:10px;font-weight:600;color:#4B6A72;text-transform:uppercase;display:block;margin-bottom:3px">February 2027</label><input type="number" min="0" step="0.01" id="ms_feb-27" placeholder="0.00" style="border:1.5px solid #E0F2EE;border-radius:8px;padding:7px 9px;font-size:13px;font-family:inherit;outline:none;width:100%;box-sizing:border-box"></div><div style="display:flex;flex-direction:column;gap:3px"><label style="font-size:10px;font-weight:600;color:#4B6A72;text-transform:uppercase;display:block;margin-bottom:3px">March 2027</label><input type="number" min="0" step="0.01" id="ms_mar-27" placeholder="0.00" style="border:1.5px solid #E0F2EE;border-radius:8px;padding:7px 9px;font-size:13px;font-family:inherit;outline:none;width:100%;box-sizing:border-box"></div>
        </div>
      </div>

            <!-- Excel upload toggle (optional) -->
      <div style="margin-bottom:14px;text-align:center">
        <button type="button" id="excel-toggle-btn" onclick="toggleExcelMode()"
          style="background:var(--brand-l);border:1px solid var(--brand);border-radius:8px;padding:8px 18px;font-size:12px;font-weight:600;color:var(--brand-d);cursor:pointer;font-family:inherit">
          Or upload an Excel file instead &#8594;
        </button>
      </div>

      <!-- Excel upload (hidden by default) -->
      <div id="excel-upload-section" style="display:none;border-top:2px solid var(--brand);padding-top:14px;margin-top:4px">
        <div class="field">
          <label>Sales Summary (Excel)</label>
          <div class="dropzone" id="dz-sales" ondragover="gstDragOver(event,'dz-sales')" ondragleave="gstDragLeave(event,'dz-sales')" ondrop="gstDrop(event,'dz-sales','file-sales','sf-sales')">
            <div class="dz-icon">📊</div>
            <div class="dz-text"><strong>Click or drag</strong> your sales summary .xlsx</div>
            <div class="dz-file" id="sf-sales"></div>
            <input type="file" id="file-sales" accept=".xlsx,.xls" onchange="pickFile(this,'sf-sales')">
          </div>
        </div>
        <div style="padding:8px 12px;background:#F0FDF4;border:1px solid #BBF7D0;border-radius:8px;margin-bottom:10px;font-size:12px">
          <strong>Excel column mapping:</strong>
          <div id="mapping-field" style="margin-top:8px">
            <div id="mapping-container"></div>
            <button id="add-mapping" onclick="addMapping()">+ Add Mapping</button>
          </div>
          <div id="consolidated-col-field" style="display:none;margin-top:8px">
            <input type="text" id="consolidated-col-input" placeholder="Sales column header — leave blank to auto-detect"/>
          </div>
        </div>
        <div style="margin-bottom:8px;font-size:12px;color:var(--muted)">
          ⬇ Templates:
          <a href="/gst-template/consolidated" style="color:var(--brand);font-weight:600">Consolidated</a> ·
          <a href="/gst-template/branchwise" style="color:var(--brand);font-weight:600">Branch-wise</a>
        </div>
      </div><!-- /excel-upload-section -->

      <div class="field">
        <label>GSTR 3B PDFs (ZIP file)</label>
        <div class="dropzone" id="dz-gst" ondragover="gstDragOver(event,'dz-gst')" ondragleave="gstDragLeave(event,'dz-gst')" ondrop="gstDrop(event,'dz-gst','file-gst','sf-gst')">
          <div class="dz-icon">📁</div>
          <div class="dz-text"><strong>Click or drag</strong> your GSTR 3B ZIP file</div>
          <div class="dz-file" id="sf-gst"></div>
          <input type="file" id="file-gst" accept=".zip" onchange="pickFile(this,'sf-gst')">
        </div>
      </div>

      <div class="field">
        <label>Output File Name (optional)</label>
        <input type="text" id="output-name" placeholder="GST_Reconciliation">
      </div>

      <button class="btn" id="proc-btn" onclick="doProcess()">
        <span id="bt">⚡ Process & Download</span>
        <div class="spinner" id="sp"></div>
      </button>

      <div class="status" id="status"></div>
      <a class="dl-link" id="dl-link" href="#">⬇ Download</a>
    </div>
  </div>
</div>

<section style="background:var(--white);border-top:1px solid var(--border);border-bottom:1px solid var(--border);padding:48px 24px">
  <h2 style="text-align:center;font-size:24px;font-weight:800;margin-bottom:6px">Simple Pricing</h2>
  <p style="text-align:center;color:var(--muted);font-size:13px;margin-bottom:32px">Upload-based · 3-month validity · Shared across all premium tools</p>
  <div style="max-width:1080px;margin:0 auto;display:grid;grid-template-columns:repeat(6,1fr);gap:14px">
    <div style="border:1.5px solid var(--border);border-radius:var(--radius);padding:20px 16px">
      <div style="font-size:10px;font-weight:700;color:var(--muted);text-transform:uppercase;letter-spacing:.06em;margin-bottom:6px">Free</div>
      <div style="font-size:24px;font-weight:800;margin-bottom:2px">₹0</div>
      <div style="font-size:12px;font-weight:700;color:var(--brand);margin-bottom:2px">2 uploads</div>
      <div style="font-size:10px;color:var(--muted);margin-bottom:14px">Try it out</div>
      <ul style="list-style:none;margin-bottom:16px;font-size:11px"><li style="padding:3px 0">✓ All premium tools</li><li style="padding:3px 0">✓ BS + GST Recon</li></ul>
      <a href="#" style="display:block;text-align:center;padding:8px;border-radius:7px;font-size:12px;font-weight:700;background:var(--bg);color:var(--ink);text-decoration:none;border:1px solid var(--border)">Get Started</a>
    </div>
    <div style="border:1.5px solid var(--border);border-radius:var(--radius);padding:20px 16px">
      <div style="font-size:10px;font-weight:700;color:var(--muted);text-transform:uppercase;letter-spacing:.06em;margin-bottom:6px">Starter</div>
      <div style="font-size:24px;font-weight:800;margin-bottom:2px">₹60</div>
      <div style="font-size:12px;font-weight:700;color:var(--brand);margin-bottom:2px">10 uploads</div>
      <div style="font-size:10px;color:var(--muted);margin-bottom:14px">3 month validity</div>
      <ul style="list-style:none;margin-bottom:16px;font-size:11px"><li style="padding:3px 0">✓ All premium tools</li><li style="padding:3px 0">✓ BS + GST Recon</li></ul>
      <a href="#gst-contact" style="display:block;text-align:center;padding:8px;border-radius:7px;font-size:12px;font-weight:700;background:var(--bg);color:var(--ink);text-decoration:none;border:1px solid var(--border)">Contact to Buy</a>
    </div>
    <div style="border:1.5px solid var(--brand);border-radius:var(--radius);padding:20px 16px;position:relative">
      <div style="position:absolute;top:-10px;left:50%;transform:translateX(-50%);background:var(--brand);color:#fff;font-size:10px;font-weight:700;padding:2px 10px;border-radius:99px;white-space:nowrap">Most Popular</div>
      <div style="font-size:10px;font-weight:700;color:var(--muted);text-transform:uppercase;letter-spacing:.06em;margin-bottom:6px">Standard</div>
      <div style="font-size:24px;font-weight:800;margin-bottom:2px">₹130</div>
      <div style="font-size:12px;font-weight:700;color:var(--brand);margin-bottom:2px">25 uploads</div>
      <div style="font-size:10px;color:var(--muted);margin-bottom:14px">3 month validity</div>
      <ul style="list-style:none;margin-bottom:16px;font-size:11px"><li style="padding:3px 0">✓ All premium tools</li><li style="padding:3px 0">✓ Priority support</li></ul>
      <a href="#gst-contact" style="display:block;text-align:center;padding:8px;border-radius:7px;font-size:12px;font-weight:700;background:var(--brand);color:#fff;text-decoration:none">Contact to Buy</a>
    </div>
    <div style="border:1.5px solid var(--border);border-radius:var(--radius);padding:20px 16px">
      <div style="font-size:10px;font-weight:700;color:var(--muted);text-transform:uppercase;letter-spacing:.06em;margin-bottom:6px">Professional</div>
      <div style="font-size:24px;font-weight:800;margin-bottom:2px">₹270</div>
      <div style="font-size:12px;font-weight:700;color:var(--brand);margin-bottom:2px">60 uploads</div>
      <div style="font-size:10px;color:var(--muted);margin-bottom:14px">3 month validity</div>
      <ul style="list-style:none;margin-bottom:16px;font-size:11px"><li style="padding:3px 0">✓ All premium tools</li><li style="padding:3px 0">✓ Priority support</li></ul>
      <a href="#gst-contact" style="display:block;text-align:center;padding:8px;border-radius:7px;font-size:12px;font-weight:700;background:var(--bg);color:var(--ink);text-decoration:none;border:1px solid var(--border)">Contact to Buy</a>
    </div>
    <div style="border:1.5px solid var(--border);border-radius:var(--radius);padding:20px 16px">
      <div style="font-size:10px;font-weight:700;color:var(--muted);text-transform:uppercase;letter-spacing:.06em;margin-bottom:6px">Firm</div>
      <div style="font-size:24px;font-weight:800;margin-bottom:2px">₹600</div>
      <div style="font-size:12px;font-weight:700;color:var(--brand);margin-bottom:2px">150 uploads</div>
      <div style="font-size:10px;color:var(--muted);margin-bottom:14px">3 month validity</div>
      <ul style="list-style:none;margin-bottom:16px;font-size:11px"><li style="padding:3px 0">✓ All premium tools</li><li style="padding:3px 0">✓ WhatsApp support</li></ul>
      <a href="#gst-contact" style="display:block;text-align:center;padding:8px;border-radius:7px;font-size:12px;font-weight:700;background:var(--bg);color:var(--ink);text-decoration:none;border:1px solid var(--border)">Contact to Buy</a>
    </div>
    <div style="border:1.5px solid var(--border);border-radius:var(--radius);padding:20px 16px">
      <div style="font-size:10px;font-weight:700;color:var(--muted);text-transform:uppercase;letter-spacing:.06em;margin-bottom:6px">CA Firm</div>
      <div style="font-size:24px;font-weight:800;margin-bottom:2px">₹1,000</div>
      <div style="font-size:12px;font-weight:700;color:var(--brand);margin-bottom:2px">500 uploads</div>
      <div style="font-size:10px;color:var(--muted);margin-bottom:14px">3 month validity</div>
      <ul style="list-style:none;margin-bottom:16px;font-size:11px"><li style="padding:3px 0">✓ All premium tools</li><li style="padding:3px 0">✓ Best for CA firms</li></ul>
      <a href="#gst-contact" style="display:block;text-align:center;padding:8px;border-radius:7px;font-size:12px;font-weight:700;background:var(--bg);color:var(--ink);text-decoration:none;border:1px solid var(--border)">Contact to Buy</a>
    </div>
  </div>
  <p style="text-align:center;font-size:11px;color:var(--muted);margin-top:16px">⚠ No refund after first upload is used · Unused uploads stack when you recharge</p>
</section>

<section style="max-width:700px;margin:0 auto;padding:48px 24px" id="gst-contact">
  <h2 style="text-align:center;font-size:20px;font-weight:800;margin-bottom:16px">Purchase a Plan</h2>
  <p style="text-align:center;color:var(--muted);font-size:13px;margin-bottom:24px">Pay via UPI and send your payment screenshot to our email. Account upgraded within a few hours.</p>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:16px;max-width:400px;margin:0 auto">
    <div style="text-align:center">
      <strong style="font-size:11px;color:var(--muted);text-transform:uppercase">Email</strong><br>
      <a href="mailto:{{ contact_email }}" style="font-size:13px;color:var(--brand)">{{ contact_email }}</a>
    </div>
    <div style="text-align:center">
      <strong style="font-size:11px;color:var(--muted);text-transform:uppercase">UPI Payment</strong><br>
      <span style="font-size:13px;font-weight:600">{{ contact_upi }}</span>
    </div>
  </div>
</section>

<div id="toast" style="position:fixed;bottom:24px;right:24px;background:#065F46;color:#fff;padding:12px 20px;border-radius:10px;font-size:13px;font-weight:600;opacity:0;transition:opacity .3s;pointer-events:none;z-index:999"></div>

<script>
function pickFile(inp, sfId){
  const sf=document.getElementById(sfId);
  if(inp.files.length){sf.textContent='✓ '+inp.files[0].name;sf.style.display='block';}
  if(sfId==='sf-gst' && inp.files[0]){detectStateCodes(inp.files[0]);}
}

// ── Financial Year → Month inputs ───────────────────────────────────────
var _excelMode = false;
var _fyMonths = [];

function buildMonthInputs() {
  var sel = document.getElementById('fy-select');
  if (!sel) return;
  var fy = sel.value;
  var fyStart = parseInt(fy.split('-')[0], 10);
  var lbl = document.getElementById('fy-label');
  if (lbl) lbl.textContent = fy;
  var MONTHS = [
    ['April','apr',0],['May','may',0],['June','jun',0],
    ['July','jul',0],['August','aug',0],['September','sep',0],
    ['October','oct',0],['November','nov',0],['December','dec',0],
    ['January','jan',1],['February','feb',1],['March','mar',1]
  ];
  var grid = document.getElementById('month-inputs-grid');
  if (!grid) return;
  grid.innerHTML = '';
  MONTHS.forEach(function(m) {
    var yr = fyStart + m[2];
    var key = m[1] + '-' + String(yr).slice(-2);
    var mlbl = document.createElement('label');
    mlbl.style.cssText = 'font-size:10px;font-weight:600;color:#4B6A72;text-transform:uppercase;display:block;margin-bottom:3px';
    mlbl.textContent = m[0] + ' ' + yr;
    var inp = document.createElement('input');
    inp.type = 'number'; inp.min = '0'; inp.step = '0.01';
    inp.id = 'ms_' + key; inp.placeholder = '0.00';
    inp.style.cssText = 'border:1.5px solid #E0F2EE;border-radius:8px;padding:7px 9px;font-size:13px;font-family:inherit;outline:none;width:100%;box-sizing:border-box';
    var wrap = document.createElement('div');
    wrap.style.cssText = 'display:flex;flex-direction:column;gap:3px';
    wrap.appendChild(mlbl); wrap.appendChild(inp);
    grid.appendChild(wrap);
  });
}

function toggleExcelMode() {
  _excelMode = !_excelMode;
  var eu = document.getElementById('excel-upload-section');
  var me = document.getElementById('manual-entry-section');
  var tb = document.getElementById('excel-toggle-btn');
  if (eu) eu.style.display = _excelMode ? 'block' : 'none';
  if (me) me.style.display = _excelMode ? 'none' : 'block';
  if (tb) tb.textContent = _excelMode ? 'Back to manual entry' : 'Prefer uploading an Excel file instead? Click here';
}

function collectManualSales() {
  // Returns {norm_month_key: float} or null if all blank
  var result = {};
  var fy = document.getElementById('fy-select').value;
  var fyStart = parseInt(fy.split('-')[0], 10);
  var months = ['apr','may','jun','jul','aug','sep','oct','nov','dec','jan','feb','mar'];
  var yrs = [fyStart,fyStart,fyStart,fyStart,fyStart,fyStart,fyStart,fyStart,fyStart,fyStart+1,fyStart+1,fyStart+1];
  var hasAny = false;
  months.forEach(function(abbr, i) {
    var key = abbr + '-' + String(yrs[i]).slice(-2);
    var el = document.getElementById('ms_' + key);
    if (el && el.value.trim() !== '' && parseFloat(el.value) > 0) {
      result[key] = parseFloat(el.value);
      hasAny = true;
    }
  });
  return hasAny ? result : null;
}

// buildMonthInputs is called inline after the grid div (see HTML above)

// Drag-and-drop for GST upload zones
// pointer-events:none on the input passes drags to the .dropzone div.
// dragleave fires on child-element crossings too, so we use relatedTarget
// to ignore those false leaves and only clear 'drag' when truly leaving the zone.
['file-sales', 'file-gst'].forEach(function(inputId) {
  var inp  = document.getElementById(inputId);
  var dz   = inp ? inp.closest('.dropzone') : null;
  var sfId = inputId.replace('file-', 'sf-');
  if (!inp || !dz) return;

  dz.addEventListener('dragenter', function(e) {
    e.preventDefault(); e.stopPropagation();
    dz.classList.add('drag');
  });
  dz.addEventListener('dragover', function(e) {
    e.preventDefault(); e.stopPropagation();
    dz.classList.add('drag');
    e.dataTransfer.dropEffect = 'copy';
  });
  dz.addEventListener('dragleave', function(e) {
    e.preventDefault();
    // Only remove highlight when the drag truly leaves the zone (not a child)
    if (!dz.contains(e.relatedTarget)) {
      dz.classList.remove('drag');
    }
  });
  dz.addEventListener('drop', function(e) {
    e.preventDefault(); e.stopPropagation();
    dz.classList.remove('drag');
    var files = e.dataTransfer && e.dataTransfer.files;
    if (!files || !files.length) return;
    var f = files[0];
    try {
      var dt = new DataTransfer();
      dt.items.add(f);
      inp.files = dt.files;
    } catch(_) {}
    pickFile(inp, sfId);
  });
  // Clicking anywhere on the zone opens the file picker
  dz.addEventListener('click', function() { inp.click(); });
});

// India state name -> GST state code (for ZIP folder detection)
const _INDIA_SC = {'jammu and kashmir':'01','jammu & kashmir':'01','j&k':'01','himachal pradesh':'02','punjab':'03','chandigarh':'04','uttarakhand':'05','haryana':'06','delhi':'07','new delhi':'07','rajasthan':'08','uttar pradesh':'09','u.p':'09','u.p.':'09','bihar':'10','sikkim':'11','arunachal pradesh':'12','nagaland':'13','manipur':'14','mizoram':'15','tripura':'16','meghalaya':'17','assam':'18','west bengal':'19','jharkhand':'20','odisha':'21','orissa':'21','chhattisgarh':'22','chattisgarh':'22','madhya pradesh':'23','gujarat':'24','maharashtra':'27','andhra pradesh':'28','karnataka':'29','goa':'30','lakshadweep':'31','kerala':'32','tamil nadu':'33','tamilnadu':'33','puducherry':'34','pondicherry':'34','andaman and nicobar':'35','telangana':'36','ladakh':'38'};
function _folderToSC(seg) {
  var nm = /(?:^|[\/_\s-])(0[1-9]|[1-3][0-9])(?:$|[\/_\s-])/.exec(seg);
  if (nm) return nm[1];
  if (/^(0[1-9]|[1-3][0-9])$/.test(seg.trim())) return seg.trim();
  var sl = seg.toLowerCase();
  var keys = Object.keys(_INDIA_SC).sort(function(a,b){return b.length-a.length;});
  for (var i=0; i<keys.length; i++) { if (sl.indexOf(keys[i]) !== -1) return _INDIA_SC[keys[i]]; }
  return null;
}
async function detectStateCodes(file) {
  var ab   = await file.arrayBuffer();
  var text = new TextDecoder('utf-8', {fatal: false}).decode(new Uint8Array(ab));
  var codes = new Map();
  // Split on forward-slash to get ZIP path segments. No regex = no escape issues.
  var parts = text.split('/');
  for (var i = 0; i < parts.length; i++) {
    var seg = parts[i].trim();
    if (!seg || seg.length < 2 || seg.length > 80) continue;
    var sc = _folderToSC(seg);
    if (sc && !codes.has(sc)) codes.set(sc, seg);
  }
  if (codes.size > 0) {
    document.getElementById('mapping-container').innerHTML = '';
    var sorted = Array.from(codes.entries()).sort(function(a,b){return a[0].localeCompare(b[0]);});
    sorted.forEach(function(pair) { addMapping(pair[0], ''); });

    // FIX Bug 1: Show a visible banner prompting the user to fill in column headers.
    // Without this, the user has no idea the mapping rows need input — the button
    // silently rejects because code is set but col is blank.
    var mf = document.getElementById('mapping-field');
    var existingBanner = document.getElementById('autodetect-banner');
    if (!existingBanner) {
      var banner = document.createElement('div');
      banner.id = 'autodetect-banner';
      banner.style.cssText = 'margin-top:10px;padding:10px 14px;background:#FEF9C3;border:1.5px solid #FDE047;border-radius:8px;font-size:12px;color:#713F12;font-weight:600';
      banner.innerHTML = '⚠️ ' + codes.size + ' state codes detected from your ZIP. <strong>Please fill in the matching column header</strong> from your Excel sales file for each row below, then click Process & Download.';
      mf.appendChild(banner);
    }
    // Scroll the mapping section into view
    mf.scrollIntoView({behavior: 'smooth', block: 'center'});
  }
}

function onConsolidatedChange(){
  const chk = document.getElementById('consolidated-chk').checked;
  document.getElementById('consolidated-hint').style.display = chk ? 'block' : 'none';
  document.getElementById('split-hint').style.display        = chk ? 'none'  : 'block';
  // mapping-field and consolidated-col-field are inside excel-upload-section
  // only toggle them when in Excel mode
  var mf  = document.getElementById('mapping-field');
  var ccf = document.getElementById('consolidated-col-field');
  if (mf)  mf.style.display  = chk ? 'none'  : 'block';
  if (ccf) ccf.style.display = chk ? 'block' : 'none';
}

function addMapping(code,col){
  const container=document.getElementById('mapping-container');
  const div=document.createElement('div');div.className='mapping-row';
  // FIX Bug 3: When auto-detected (code set, col blank), highlight the column
  // input in amber so the user immediately sees what needs to be filled.
  const colStyle = (code && !col) ? 'border:2px solid #F59E0B;background:#FFFBEB;' : '';
  const colPlaceholder = (code && !col) ? '⚠ Enter your Excel column header here' : 'Column header (e.g. DRH/LDH)';
  div.innerHTML=`<input type="text" class="map-code" value="${code||''}" placeholder="03">
    <input type="text" class="map-col" value="${col||''}" placeholder="${colPlaceholder}" style="${colStyle}"
      oninput="this.style.border='';this.style.background='';this.placeholder='Column header (e.g. DRH/LDH)'">
    <button class="remove-btn" onclick="this.parentElement.remove()">✕</button>`;
  container.appendChild(div);
}

function showStatus(t,m){const e=document.getElementById('status');e.className=t;e.innerHTML=m;e.style.display=m?'block':'none';}
function toast(msg){const t=document.getElementById('toast');t.textContent=msg;t.style.opacity='1';setTimeout(()=>t.style.opacity='0',3000);}

async function doProcess(){
  const btn=document.getElementById('proc-btn'),sp=document.getElementById('sp'),bt=document.getElementById('bt');
  const dl=document.getElementById('dl-link');
  const gstFile=document.getElementById('file-gst').files[0];
  if(!gstFile){showStatus('error','✗ Please upload your GSTR 3B ZIP file.');return;}

  const fd=new FormData();
  fd.append('gst_file',gstFile);
  fd.append('output_name',document.getElementById('output-name').value.trim());

  if(!_excelMode){
    // Manual entry mode (default)
    const manualSales=collectManualSales();
    if(!manualSales){showStatus('error','✗ Please enter at least one month\u2019s sales value.');return;}
    fd.append('manual_sales',JSON.stringify(manualSales));
    fd.append('mappings',JSON.stringify({}));
  } else {
    // Excel upload mode
    const salesFile=document.getElementById('file-sales').files[0];
    if(!salesFile){showStatus('error','✗ Please upload your Sales Summary Excel file.');return;}
    fd.append('sales_file',salesFile);
    const chkEl=document.getElementById('consolidated-chk');
    const isConsolidated=chkEl&&chkEl.checked;
    const mappings={};
    if(!isConsolidated){
      const rows=document.querySelectorAll('.mapping-row');
      for(const r of rows){
        const code=r.querySelector('.map-code').value.trim();
        const col=r.querySelector('.map-col').value.trim();
        if(code&&col)mappings[code]=col;
      }
      if(Object.keys(mappings).length===0){
        const allRows=document.querySelectorAll('.mapping-row');
        const hasIncomplete=Array.from(allRows).some(r=>r.querySelector('.map-code').value.trim()&&!r.querySelector('.map-col').value.trim());
        showStatus('error',hasIncomplete?'✗ Please fill in the Column Header for each state row.':'✗ Please add at least one State Code → Column mapping, or tick Consolidated Sales.');
        return;
      }
    }
    fd.append('mappings',JSON.stringify(mappings));
    if(isConsolidated){
      const colName=(document.getElementById('consolidated-col-input')||{value:''}).value.trim();
      fd.append('consolidated_mode','true');
      fd.append('consolidated_col',colName);
    }
  }

  btn.disabled=true;sp.style.display='inline-block';bt.textContent='Processing…';
  showStatus('info','⏳ Processing — this may take 30–60 seconds for large ZIP files…');
  dl.style.display='none';

  // Live counter so user knows it's working
  let _secs=0;
  const _timer=setInterval(()=>{
    _secs++;
    bt.textContent=`Processing… ${_secs}s`;
  },1000);

  // 5-minute timeout — large ZIPs (many states × months) can exceed 3 min
  // on free-tier Render; deduplication (server-side) halves parse count but
  // we keep a generous client timeout to avoid false "Timed out" errors.
  const _ctrl=new AbortController();
  const _tout=setTimeout(()=>_ctrl.abort(),300000);

  try{
    const res=await fetch('/gst-process',{method:'POST',body:fd,
      credentials:'include',signal:_ctrl.signal});
    clearTimeout(_tout);
    const ct=res.headers.get('content-type')||'';
    if(!ct.includes('application/json')){
      showStatus('error','✗ Server error (not JSON). Please try again.');return;
    }
    const data=await res.json();
    if(data.status==='success'){
      const logHtml='<ul class="log-list">'+data.log.map(l=>`<li>${l}</li>`).join('')+'</ul>';
      showStatus('success','✓ Reconciliation complete! ('+_secs+'s)'+logHtml);
      dl.href='/download/'+data.file_id+'?fn='+encodeURIComponent(data.filename);dl.download=data.filename;
      dl.textContent='⬇  Download — '+data.filename;dl.style.display='block';
      toast('Reconciliation done!');
    }else{showStatus('error','✗ '+data.message);}
  }catch(e){
    clearTimeout(_tout);
    if(e.name==='AbortError'){
      showStatus('error','✗ Timed out after 5 minutes. Try splitting the ZIP into smaller batches or contact support.');
    }else{
      showStatus('error','✗ Network error: '+e.message);
    }
  }
  finally{
    clearInterval(_timer);
    btn.disabled=false;sp.style.display='none';bt.textContent='⚡ Process & Download';
  }
}
</script>
<a href="https://wa.me/918427651580" target="_blank" class="wa-float" title="WhatsApp Support"><svg viewBox="0 0 24 24"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413z"/></svg></a>

<button class="help-btn" onclick="openHelp()" title="How to use this tool">?</button>
<div class="help-overlay" id="helpOverlay">
  <div class="help-modal" style="max-width:600px">
    <div class="help-modal-head"><h3>How to Use — GST Reconciliation</h3><button class="help-close" onclick="closeHelp()">&#10005;</button></div>
    <div class="help-modal-body">

      <div class="help-step">
        <div class="help-step-num">1</div>
        <div class="help-step-body">
          <h4>Enter Your Sales Data — 2 Ways</h4>
          <p><strong>Option A — Type manually:</strong> Select the financial year and type each month's total sales figure directly into the boxes shown on screen. Best when you have one combined total per month.</p>
          <p style="margin-top:6px"><strong>Option B — Upload an Excel file:</strong> Click <em>"Or upload an Excel file instead →"</em> to upload your books sales summary. The Excel should have month-wise columns (Apr, May… Mar) and state-wise rows, or one consolidated row if you have a single total per month. After uploading, map your column headers to the required fields on screen.</p>
        </div>
      </div>

      <div class="help-step">
        <div class="help-step-num">2</div>
        <div class="help-step-body">
          <h4>Prepare &amp; Upload Your GSTR-3B ZIP</h4>
          <p>Download GSTR-3B PDFs from the GST portal (one PDF per filing month) and ZIP them together. The tool automatically reads PDFs from all of these ZIP structures — use whichever matches how your portal exports them:</p>
          <div style="margin-top:10px;display:flex;flex-direction:column;gap:8px">
            <div style="background:#F0FDF4;border:1px solid #BBF7D0;border-radius:8px;padding:10px 12px">
              <div style="font-weight:700;font-size:13px;color:#065F46;margin-bottom:3px">📁 State-Code Folders (most common)</div>
              <div style="font-size:12px;color:#374151">ZIP contains sub-folders named by state code — e.g. <code style="background:#D1FAE5;padding:1px 4px;border-radius:3px">03/</code>, <code style="background:#D1FAE5;padding:1px 4px;border-radius:3px">04/</code>, <code style="background:#D1FAE5;padding:1px 4px;border-radius:3px">29/</code>. Each folder holds the GSTR-3B PDFs for that state.</div>
            </div>
            <div style="background:#EFF6FF;border:1px solid #BFDBFE;border-radius:8px;padding:10px 12px">
              <div style="font-weight:700;font-size:13px;color:#1D4ED8;margin-bottom:3px">📁 Named Folders (by state name)</div>
              <div style="font-size:12px;color:#374151">ZIP contains sub-folders named after states — e.g. <code style="background:#DBEAFE;padding:1px 4px;border-radius:3px">Punjab/</code>, <code style="background:#DBEAFE;padding:1px 4px;border-radius:3px">Haryana/</code>. PDFs sit inside each state folder.</div>
            </div>
            <div style="background:#FFF7ED;border:1px solid #FED7AA;border-radius:8px;padding:10px 12px">
              <div style="font-weight:700;font-size:13px;color:#C2410C;margin-bottom:3px">📄 Flat ZIP (no sub-folders)</div>
              <div style="font-size:12px;color:#374151">ZIP contains 10–12 GSTR-3B PDFs directly at the root level, with different state codes in the file names — no folders at all. The tool reads the state code from each PDF's filename or content.</div>
            </div>
          </div>
        </div>
      </div>

      <div class="help-step">
        <div class="help-step-num">3</div>
        <div class="help-step-body">
          <h4>Review Mappings (Excel upload only)</h4>
          <p>If you uploaded an Excel file, confirm that your column headers are correctly mapped to Month, State, and Sales Amount fields before proceeding.</p>
        </div>
      </div>

      <div class="help-step">
        <div class="help-step-num">4</div>
        <div class="help-step-body">
          <h4>Process</h4>
          <p>Click <strong>Process</strong> to compare your books sales against GSTR-3B figures and generate the reconciliation report.</p>
        </div>
      </div>

      <div class="help-step">
        <div class="help-step-num">5</div>
        <div class="help-step-body">
          <h4>Download Report</h4>
          <p>Download the Excel report showing month-wise and state-wise differences between your books and GSTR-3B, with mismatches highlighted.</p>
        </div>
      </div>

      <div class="help-tip">📌 Export GSTR-3B PDFs from the GST portal. All three ZIP structures above are supported — just ZIP whatever you have and upload.</div>
    </div>
  </div>
</div>
<script>function openHelp(){document.getElementById('helpOverlay').classList.add('open')}function closeHelp(){document.getElementById('helpOverlay').classList.remove('open')}document.getElementById('helpOverlay').addEventListener('click',function(e){if(e.target===this)closeHelp()})</script>

</body></html>"""

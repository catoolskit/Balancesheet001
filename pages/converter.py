# Split out of app.py on 03-Dec-2026. Redesigned 03-Dec-2026 (shared tool layout).
from pages.common import BASE_CSS, TOOL_CSS, TOOL_NAV, TOOL_FOOTER


# ══════════════════════════════════════════════════════════════════════════════
#  BALANCE SHEET YEAR-SHIFT TOOL PAGE
# ══════════════════════════════════════════════════════════════════════════════

CONVERTER_T = """<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Balance Sheet Year-Shift – CA Toolkit</title>

<style>
""" + BASE_CSS + TOOL_CSS + """
label{display:block;font-size:11px;font-weight:600;text-transform:uppercase;
      letter-spacing:.04em;color:var(--muted);margin-bottom:5px}
.field{margin-bottom:14px}
.hint{font-size:11px;color:var(--muted);margin-top:4px}
.usage-row{display:flex;justify-content:space-between;align-items:center;
           font-size:12px;font-weight:600;margin-bottom:5px}
.usage-bar-bg{background:#F3F4F6;border-radius:99px;height:6px;overflow:hidden;margin-bottom:14px}
.usage-bar-fill{height:100%;border-radius:99px;transition:width .4s}
.dropzone{border:2px dashed var(--border2);border-radius:10px;padding:20px 14px;
          text-align:center;cursor:pointer;transition:all .2s;position:relative;background:var(--bg)}
.dropzone:hover,.dropzone.drag{border-color:var(--brand);background:var(--brand-l)}
.dropzone input{position:absolute;inset:0;opacity:0;cursor:pointer;width:100%;height:100%;pointer-events:none}
.dz-icon{font-size:24px;margin-bottom:4px}
.dz-text{font-size:12px;color:var(--muted)}
.dz-text strong{color:var(--brand-d)}
.dz-file{font-size:12px;font-weight:600;color:var(--green);margin-top:5px;display:none}
.row2{display:grid;grid-template-columns:1fr 1fr;gap:12px}
input[type=number],input[type=text]{width:100%;border:1.5px solid var(--border2);
  border-radius:8px;padding:9px 12px;font-family:inherit;font-size:13px;
  color:var(--ink);background:var(--white);transition:border-color .2s;outline:none}
input:focus{border-color:var(--brand)}
input[readonly]{background:var(--bg)}
.btn{width:100%;background:var(--brand-d);color:#fff;border:none;border-radius:10px;
     padding:12px;font-family:inherit;font-size:14px;font-weight:700;cursor:pointer;
     transition:background .2s;display:flex;align-items:center;justify-content:center;gap:8px}
.btn:hover{background:var(--brand-dk)}
.btn:disabled{background:var(--border2);cursor:not-allowed}
.spinner{width:16px;height:16px;border:2px solid rgba(255,255,255,.3);
         border-top-color:#fff;border-radius:50%;animation:spin .7s linear infinite;display:none}
@keyframes spin{to{transform:rotate(360deg)}}
#status{margin-top:12px;border-radius:8px;padding:12px 14px;font-size:13px;display:none;line-height:1.6}
#status.success{background:#ECFDF5;border:1px solid #A7F3D0;color:#065F46}
#status.error{background:#FEF2F2;border:1px solid #FECACA;color:#991B1B}
.log-list{margin-top:6px;padding-left:14px;font-size:11px;color:#374151;line-height:2}
.dl-btn{display:none;margin-top:10px;width:100%;background:var(--green);color:#fff;
        border:none;border-radius:10px;padding:11px;font-family:inherit;font-size:13px;
        font-weight:600;cursor:pointer;text-decoration:none;text-align:center;transition:background .2s}
.dl-btn:hover{background:#047857}
.limit-box{background:#FEF2F2;border:1px solid #FECACA;border-radius:10px;
           padding:14px 16px;text-align:center;margin-bottom:14px}
.limit-box h3{font-size:14px;font-weight:700;color:#991B1B;margin-bottom:6px}
.limit-box p{font-size:12.5px;color:#7F1D1D;line-height:1.7;margin-bottom:6px}
.limit-box a{color:var(--brand-d);font-weight:600;text-decoration:none}
.toast{position:fixed;bottom:24px;right:24px;background:var(--ink);color:#fff;
       padding:11px 18px;border-radius:10px;font-size:13px;font-weight:500;
       transform:translateY(80px);transition:transform .3s;z-index:999}
.toast.show{transform:translateY(0)}
@media(max-width:480px){.row2{grid-template-columns:1fr}}
</style></head><body>

""" + TOOL_NAV + """

<header class="tk-head">
  <span class="tk-badge premium">★ Premium</span>
  <h1 class="tk-title">Balance Sheet <em>Year-Shift</em></h1>
  <p class="tk-sub">Upload your comparative balance sheet — CY moves to PY, CY is cleared, formulas are restored and every date is updated.</p>
</header>

<main class="tk-main" id="tool">
  <section class="tk-card">
    <div class="tk-card-head">
      <div>
        <h2>Process your balance sheet</h2>
        <p>{{ plan_label }} · {{ uploads_left }} upload{{ 's' if uploads_left != 1 else '' }} remaining</p>
      </div>
    </div>
    <div class="tk-card-body">
      {% if uploads_left == 0 %}
      <div class="limit-box">
        <h3>🔒 No uploads remaining</h3>
        <p>You've used all your uploads. Pay via UPI and send the screenshot — your account is upgraded within a few hours.</p>
        <p>📧 <a href="mailto:{{ contact_email }}">{{ contact_email }}</a> &nbsp;|&nbsp;
           💳 UPI: <strong>{{ contact_upi }}</strong></p>
        <p style="font-size:11px;color:#9CA3AF;margin:0">No refund after first upload is used.</p>
      </div>
      {% endif %}
      <div class="usage-row">
        <span style="color:var(--muted)">Uploads used</span>
        <span><strong>{{ uploads_used }}</strong> / {{ uploads_total }}
          {% if validity_end %}<span style="color:#9CA3AF;font-weight:400"> · expires {{ validity_end[:10] }}</span>{% endif %}
        </span>
      </div>
      <div class="usage-bar-bg">
        <div class="usage-bar-fill"
             style="width:{{ bar_pct }}%;background:{{ '#EF4444' if uploads_left==0 else '#F59E0B' if uploads_left<=3 else '#10B981' }}">
        </div>
      </div>
      <div class="field">
        <label>Upload Excel File (.xlsx / .xls)</label>
        <div class="dropzone" id="dropzone">
          <input type="file" id="xlFile" accept=".xlsx,.xls,.xlsb" {{ 'disabled' if uploads_left==0 else '' }}/>
          <div class="dz-icon">📁</div>
          <div class="dz-text"><strong>Click to browse</strong> or drag &amp; drop · .xlsx or .xls · max 20 MB</div>
          <div class="dz-text" style="margin-top:2px;font-size:11px">(.xlsb also accepted — formatting not preserved)</div>
          <div class="dz-file" id="dzFile"></div>
        </div>
      </div>
      <div class="row2">
        <div class="field">
          <label>Closing year (31 March)</label>
          <input type="number" id="closingYear" placeholder="e.g. 2026" min="2000" max="2100"
                 {{ 'disabled' if uploads_left==0 else '' }}/>
          <p class="hint">2026 for FY 2025-26</p>
        </div>
        <div class="field">
          <label>New year</label>
          <input type="number" id="newYear" placeholder="Auto-filled" readonly/>
          <p class="hint">Auto-filled — the year you are preparing</p>
        </div>
      </div>
      <div class="field">
        <label>Output Filename <span style="font-weight:400;text-transform:none;color:var(--muted)">(optional)</span></label>
        <input type="text" id="outputName" placeholder="e.g. ClientName_BS"
               {{ 'disabled' if uploads_left==0 else '' }}/>
        <p class="hint">Leave blank to auto-generate</p>
      </div>
      <button class="btn" id="processBtn" onclick="processFile()"
              {{ 'disabled' if uploads_left==0 else '' }}>
        <span id="btnText">⚡ Process &amp; Download</span>
        <div class="spinner" id="spinner"></div>
      </button>
      <div id="status"></div>
      <a id="dlBtn" class="dl-btn" href="#">⬇&nbsp; Download Processed File</a>
    </div>
  </section>

  <aside class="tk-side">
    <section class="tk-card">
      <div class="tk-card-head"><div><h2>How it works</h2><p>4 steps, fully automatic</p></div></div>
      <div class="tk-card-body">
        <ol class="tk-steps">
          <li><div><strong>Upload your Excel file</strong>
              <span>Comparative balance sheet with CY and PY columns</span></div></li>
          <li><div><strong>CY/PY columns auto-detected</strong>
              <span>Every sheet scanned for the right data columns</span></div></li>
          <li><div><strong>CY shifts to PY, CY cleared</strong>
              <span>Formulas and cross-sheet links restored, CY ready for fresh entry</span></div></li>
          <li><div><strong>Every date updated</strong>
              <span>All date text across all sheets updated in one go</span></div></li>
        </ol>
      </div>
    </section>
    <section class="tk-card">
      <div class="tk-card-head"><div><h2>Your data is safe</h2><p>Privacy first</p></div></div>
      <div class="tk-card-body">
        <ul class="tk-checks">
          <li>File deleted from the server after processing</li>
          <li>All transfers encrypted (HTTPS)</li>
          <li>Your financial data is never stored or shared</li>
        </ul>
      </div>
    </section>
  </aside>
</main>

<section class="tk-section" id="faq">
  <h2 class="tk-section-title">Frequently asked questions</h2>
  <div class="tk-faq">
    <div>
      <details><summary>Which Excel formats are supported?</summary>
        <p>.xlsx (Excel 2007+), .xls (legacy Excel) and .xlsb (Excel Binary). .xls and .xlsb files are converted automatically before processing.</p></details>
      <details><summary>Will it work with my firm's custom template?</summary>
        <p>Yes. CY/PY columns are found by scanning date headers like "31.03.2026". Works with any Indian CA template.</p></details>
      <details><summary>Are my formulas and formatting safe?</summary>
        <p>Yes. Formulas in the PY column are snapshotted before and restored after. Formatting is never touched.</p></details>
    </div>
    <div>
      <details><summary>What happens to my uploaded file?</summary>
        <p>It is deleted from our server after processing. We never store or share your data.</p></details>
      <details><summary>How do I purchase a plan?</summary>
        <p>See <a href="/pricing">plans</a>. Pay via UPI to <strong>{{ contact_upi }}</strong> and send the screenshot on WhatsApp or to <strong>{{ contact_email }}</strong>. Your account is upgraded within a few hours.</p></details>
      <details><summary>Do unused uploads carry over when I recharge?</summary>
        <p>Yes. Remaining uploads stack on top of the new plan if you recharge before expiry.</p></details>
    </div>
  </div>
</section>

""" + TOOL_FOOTER + """
<div class="toast" id="toast"></div>

<script>
const dz=document.getElementById('dropzone'),fi=document.getElementById('xlFile'),dzFile=document.getElementById('dzFile');
if(dz&&fi){
  dz.addEventListener('click',e=>{if(e.target!==fi&&!fi.disabled)fi.click();});
  dz.addEventListener('dragover',e=>{e.preventDefault();dz.classList.add('drag');});
  dz.addEventListener('dragleave',()=>dz.classList.remove('drag'));
  dz.addEventListener('drop',e=>{e.preventDefault();dz.classList.remove('drag');
    if(e.dataTransfer.files.length){fi.files=e.dataTransfer.files;showFile(fi.files[0]);}});
  fi.addEventListener('change',()=>{if(fi.files.length)showFile(fi.files[0]);});
}
function showFile(f){dzFile.textContent='✓ '+f.name;dzFile.style.display='block';}
document.getElementById('closingYear').addEventListener('input',function(){
  const v=parseInt(this.value);if(!isNaN(v))document.getElementById('newYear').value=v+1;});
async function processFile(){
  const f=fi?fi.files[0]:null,cYr=parseInt(document.getElementById('closingYear').value),
        nYr=parseInt(document.getElementById('newYear').value),
        oNm=document.getElementById('outputName').value.trim(),
        btn=document.getElementById('processBtn'),sp=document.getElementById('spinner'),
        bt=document.getElementById('btnText'),dl=document.getElementById('dlBtn');
  if(!f){showStatus('error','✗ Please select an Excel file first.');return;}
  if(isNaN(cYr)){showStatus('error','✗ Enter a valid closing year.');return;}
  btn.disabled=true;sp.style.display='block';bt.textContent='Processing…';
  dl.style.display='none';showStatus('','');
  const fd=new FormData();
  fd.append('file',f);fd.append('closing_year',cYr);fd.append('new_year',nYr);fd.append('output_name',oNm);
  try{
    const res=await fetch('/process',{method:'POST',body:fd});
    const ct=res.headers.get('content-type')||'';
    if(!ct.includes('application/json')){
      showStatus('error','✗ Server error (non-JSON response). Please try again or contact support.');return;
    }
    const data=await res.json();
    if(data.status==='success'){
      const logHtml='<ul class="log-list">'+data.log.map(l=>`<li>${l}</li>`).join('')+'</ul>';
      showStatus('success','✓ Done! Your file is ready.'+logHtml);
      dl.href='/download/'+data.file_id+'?fn='+encodeURIComponent(data.filename);dl.download=data.filename;
      dl.textContent='⬇  Download — '+data.filename;dl.style.display='block';
      toast('Processed successfully!');
    }else{showStatus('error','✗ '+data.message);}
  }catch(e){showStatus('error','✗ Network error: '+e.message);}
  finally{btn.disabled=false;sp.style.display='none';bt.textContent='⚡ Process & Download';}
}
function showStatus(t,m){const e=document.getElementById('status');e.className=t;e.innerHTML=m;e.style.display=m?'block':'none';}
function toast(msg){const t=document.getElementById('toast');t.textContent=msg;t.classList.add('show');setTimeout(()=>t.classList.remove('show'),3000);}
</script>

<button class="help-btn" onclick="openHelp()" title="How to use this tool">?</button>
<div class="help-overlay" id="helpOverlay">
  <div class="help-modal">
    <div class="help-modal-head"><h3>How to Use — Balance Sheet Year Shift</h3><button class="help-close" onclick="closeHelp()">&#10005;</button></div>
    <div class="help-modal-body"><div class="help-step"><div class="help-step-num">1</div><div class="help-step-body"><h4>Upload BS File</h4><p>Click or drag-drop your comparative Excel balance sheet (.xlsx). It needs CY and PY columns with date headers like '31.03.2026'.</p></div></div><div class="help-step"><div class="help-step-num">2</div><div class="help-step-body"><h4>Enter Years</h4><p>Set Closing year (e.g. 2026 for FY 2025-26). New year (2027) fills automatically.</p></div></div><div class="help-step"><div class="help-step-num">3</div><div class="help-step-body"><h4>Optional: Custom Filename</h4><p>Enter a custom output name, or leave blank for auto-naming.</p></div></div><div class="help-step"><div class="help-step-num">4</div><div class="help-step-body"><h4>Click Process</h4><p>The tool shifts CY→PY, clears CY columns, updates all dates, and rolls over Fixed Assets automatically.</p></div></div><div class="help-step"><div class="help-step-num">5</div><div class="help-step-body"><h4>Download</h4><p>Download the result. Your file is auto-deleted from our server within minutes.</p></div></div><div class="help-tip">✅ Works with DP Thapar, HFPL, Atultex, and most Indian CA firm templates. Formulas in PY are preserved.</div></div>
  </div>
</div>
<script>function openHelp(){document.getElementById('helpOverlay').classList.add('open')}function closeHelp(){document.getElementById('helpOverlay').classList.remove('open')}document.getElementById('helpOverlay').addEventListener('click',function(e){if(e.target===this)closeHelp()})</script>
</body></html>"""

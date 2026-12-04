# Split out of app.py on 03-Dec-2026. Redesigned 03-Dec-2026 (shared tool layout).
from pages.common import BASE_CSS, TOOL_CSS, TOOL_NAV, TOOL_FOOTER


# ── T-Shape BS Converter tool page ────────────────────────────────────────────
TSHAPE_T = """<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>T-Shape BS Converter &ndash; CA Toolkit</title>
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
input[type=text]{width:100%;border:1.5px solid var(--border2);
  border-radius:8px;padding:9px 12px;font-family:inherit;font-size:13px;
  color:var(--ink);background:var(--white);transition:border-color .2s;outline:none}
input:focus{border-color:var(--brand)}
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
.info-box{background:var(--brand-l);border:1px solid var(--brand-m);border-radius:10px;
          padding:10px 14px;font-size:12px;color:var(--brand-dk);line-height:1.7;margin-bottom:14px}
.tpl-btn{display:flex;align-items:center;justify-content:center;gap:8px;background:var(--brand-d);
         color:#fff;border-radius:10px;padding:11px 16px;text-decoration:none;font-size:13px;
         font-weight:700;transition:background .2s}
.tpl-btn:hover{background:var(--brand-dk)}
.tpl-note{margin-top:12px;background:var(--brand-l);border:1px solid var(--brand-m);border-radius:8px;
          padding:10px 12px;font-size:11px;color:var(--brand-dk);line-height:1.8}
</style></head><body>

""" + TOOL_NAV + """

<header class="tk-head">
  <span class="tk-badge premium">&#9733; Premium</span>
  <h1 class="tk-title">T-Shaped Balance Sheet &rarr; <em>Comparative Format</em></h1>
  <p class="tk-sub">Upload a T-shaped balance sheet (.xls or .xlsx) &mdash; every annexure is extracted and the PY column of the comparative template is filled. CY is left blank (yellow) for you.</p>
</header>

<main class="tk-main" id="tool">
  <section class="tk-card">
    <div class="tk-card-head">
      <div>
        <h2>Convert T-shaped balance sheet</h2>
        <p>{{ plan_label }} &middot; {{ uploads_left }} upload{{ 's' if uploads_left != 1 else '' }} remaining</p>
      </div>
    </div>
    <div class="tk-card-body">
      {% if uploads_left == 0 %}
      <div class="limit-box">
        <h3>&#128274; No uploads remaining</h3>
        <p>You've used all your uploads. Pay via UPI and send the screenshot &mdash; your account is upgraded within a few hours.</p>
        <p>&#128231; <a href="mailto:{{ contact_email }}">{{ contact_email }}</a> &nbsp;|&nbsp;
           &#128179; UPI: <strong>{{ contact_upi }}</strong></p>
      </div>
      {% endif %}
      <div class="usage-row">
        <span style="color:var(--muted)">Uploads used</span>
        <span><strong>{{ uploads_used }}</strong> / {{ uploads_total }}
          {% if validity_end %}<span style="color:#9CA3AF;font-weight:400"> &middot; expires {{ validity_end[:10] }}</span>{% endif %}
        </span>
      </div>
      <div class="usage-bar-bg">
        <div class="usage-bar-fill"
             style="width:{{ bar_pct }}%;background:{{ '#EF4444' if uploads_left==0 else '#F59E0B' if uploads_left<=3 else '#10B981' }}"></div>
      </div>
      <div class="info-box">
        <strong>&#9432; .xls / .xlsx supported.</strong> The format is auto-detected, the financial year is read from the file, and the PY column is filled automatically.
      </div>
      <div class="field">
        <label>Upload T-Shaped XLS / XLSX</label>
        <div class="dropzone" id="dropzone">
          <div class="dz-icon">&#128196;</div>
          <div class="dz-text"><strong>Click to browse</strong> or drag &amp; drop &middot; .xls or .xlsx</div>
          <div class="dz-file" id="dzFile"></div>
          <input type="file" id="xlFile" accept=".xls,.xlsx">
        </div>
      </div>
      <div class="field">
        <label>Client Name <span style="font-weight:400;text-transform:none">(optional)</span></label>
        <input type="text" id="outputName" placeholder="e.g. M/S Ashok Kumar Gupta &amp; Co.">
        <div class="hint">Leave blank to auto-detect from the file.</div>
      </div>
      <button class="btn" id="processBtn" onclick="processFile()">
        <div class="spinner" id="spinner"></div>
        <span id="btnText">&#9889; Convert &amp; Download</span>
      </button>
      <div id="status"></div>
      <a class="dl-btn" id="dlBtn" download>&#11015; Download Output</a>
    </div>
  </section>

  <aside class="tk-side">
    <section class="tk-card">
      <div class="tk-card-head"><div><h2>How to use</h2><p>4 steps</p></div></div>
      <div class="tk-card-body">
        <ol class="tk-steps">
          <li><div><strong>Upload the .xls or .xlsx file</strong><span>Click or drag the T-shaped balance sheet</span></div></li>
          <li><div><strong>Client name (optional)</strong><span>Overrides the name auto-detected from the file</span></div></li>
          <li><div><strong>Click Convert</strong><span>Financial year is read from the file; takes under 15 seconds</span></div></li>
          <li><div><strong>Download and verify</strong><span>PY column filled; yellow cells are CY inputs for you</span></div></li>
        </ol>
      </div>
    </section>
    <section class="tk-card">
      <div class="tk-card-head"><div><h2>Output format</h2><p>See the template before you upload</p></div></div>
      <div class="tk-card-body">
        <a href="/tshape-sample" download="Output_sample_format.xlsx" class="tpl-btn">&#11015; Download output template (.xlsx)</a>
        <div class="tpl-note">
          <strong>Sheets:</strong> bs &middot; p&amp;l &middot; notes to accounts &middot; capital &middot;
          notes to bs &middot; notes to p&amp;l &middot; Fixed Assets C.Yr. &middot; Fixed Assets P.Yr. &middot;
          Details &middot; GROSS PROFIT<br/>
          <strong>PY column</strong> = auto-filled &nbsp;&middot;&nbsp; <strong>CY column</strong> = yellow (you fill)
        </div>
      </div>
    </section>
  </aside>
</main>

""" + TOOL_FOOTER + """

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
function showFile(f){
  if(!f.name.toLowerCase().endsWith('.xls')&&!f.name.toLowerCase().endsWith('.xlsx')){
    showStatus('error','Please upload a .xls or .xlsx file.');
    return;
  }
  dzFile.textContent='\\u2713 '+f.name;dzFile.style.display='block';
}
async function processFile(){
  const f=fi?fi.files[0]:null,
        oNm=document.getElementById('outputName').value.trim(),
        btn=document.getElementById('processBtn'),
        sp=document.getElementById('spinner'),
        bt=document.getElementById('btnText'),
        dl=document.getElementById('dlBtn');
  if(!f){showStatus('error','Please select a .xls or .xlsx file first.');return;}
  if(!f.name.toLowerCase().endsWith('.xls')&&!f.name.toLowerCase().endsWith('.xlsx')){
    showStatus('error','Only .xls and .xlsx files are supported.');return;}
  btn.disabled=true;sp.style.display='block';bt.textContent='Converting\\u2026';
  dl.style.display='none';showStatus('','');
  const fd=new FormData();
  fd.append('file',f);
  fd.append('output_name',oNm);
  /* closing_year/new_year not needed — server auto-derives from XLS */
  try{
    const res=await fetch('/process',{method:'POST',body:fd});
    const ct=res.headers.get('content-type')||'';
    if(!ct.includes('application/json')){
      showStatus('error','Server error. Please try again.');return;}
    const data=await res.json();
    if(data.status==='success'){
      const logHtml='<ul class="log-list">'+data.log.map(l=>`<li>${l}</li>`).join('')+'</ul>';
      showStatus('success','\\u2713 Done! Your comparative BS is ready.'+logHtml);
      dl.href='/download/'+data.file_id+'?fn='+encodeURIComponent(data.filename);
      dl.download=data.filename;
      dl.textContent='\\u2b07  Download \\u2014 '+data.filename;
      dl.style.display='block';
    }else{showStatus('error','\\u2717 '+data.message);}
  }catch(e){showStatus('error','Network error: '+e.message);}
  finally{btn.disabled=false;sp.style.display='none';bt.textContent='\\u26a1 Convert & Download';}
}
function showStatus(t,m){const e=document.getElementById('status');e.className=t;e.innerHTML=m;e.style.display=m?'block':'none';}
</script>
<button class="help-btn" onclick="openHelp()" title="How to use this tool">?</button>
<div class="help-overlay" id="helpOverlay">
  <div class="help-modal">
    <div class="help-modal-head"><h3>How to Use — T-Shape BS Converter</h3><button class="help-close" onclick="closeHelp()">&#10005;</button></div>
    <div class="help-modal-body"><div class="help-step"><div class="help-step-num">1</div><div class="help-step-body"><h4>Upload File</h4><p>Click or drag your T-shaped balance sheet (.xls or .xlsx).</p></div></div><div class="help-step"><div class="help-step-num">2</div><div class="help-step-body"><h4>Client Name (optional)</h4><p>Leave blank to use the name detected from the file.</p></div></div><div class="help-step"><div class="help-step-num">3</div><div class="help-step-body"><h4>Convert</h4><p>The financial year is read from the file and every annexure is extracted.</p></div></div><div class="help-step"><div class="help-step-num">4</div><div class="help-step-body"><h4>Download &amp; Verify</h4><p>PY column is filled; yellow cells are CY inputs for you.</p></div></div><div class="help-tip">💡 Download the output template from the right-hand card to see the format first.</div></div>
  </div>
</div>
<script>function openHelp(){document.getElementById('helpOverlay').classList.add('open')}function closeHelp(){document.getElementById('helpOverlay').classList.remove('open')}document.getElementById('helpOverlay').addEventListener('click',function(e){if(e.target===this)closeHelp()})</script>
</body></html>"""

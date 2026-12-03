# Split out of app.py on 03-Dec-2026. Code moved unchanged.
from pages.common import BASE_CSS


# ── T-Shape BS Converter tool page ────────────────────────────────────────────
TSHAPE_T = """<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>T-Shape BS Converter &ndash; CA Toolkit</title>
<style>
""" + BASE_CSS + """
.nav-links{display:flex;gap:20px;list-style:none}
.nav-links a{text-decoration:none;color:var(--muted);font-size:13px;font-weight:500;transition:color .2s}
.nav-links a:hover{color:var(--brand)}
.hero{text-align:center;padding:56px 24px 40px;max-width:700px;margin:0 auto}
.hero-badge{display:inline-flex;align-items:center;gap:6px;background:var(--brand-l);
            color:var(--brand-d);border:1px solid var(--brand-m);border-radius:99px;
            padding:5px 14px;font-size:12px;font-weight:600;margin-bottom:18px}
h1{font-size:clamp(24px,4vw,40px);font-weight:800;line-height:1.15;letter-spacing:-.5px;margin-bottom:14px}
h1 em{font-style:normal;color:var(--accent)}
.hero p{font-size:15px;color:var(--muted);line-height:1.7;max-width:520px;margin:0 auto 28px}
.stats{display:flex;justify-content:center;gap:36px;flex-wrap:wrap;padding:16px 24px;
       background:var(--white);border-top:1px solid var(--border);border-bottom:1px solid var(--border)}
.stat-n{font-size:20px;font-weight:800;color:var(--brand-d)}
.stat-l{font-size:11px;color:var(--muted);margin-top:2px}
.main{max-width:1160px;margin:0 auto;padding:40px 24px;
      display:grid;grid-template-columns:1fr 1fr;gap:24px;align-items:start}
@media(max-width:768px){.main{grid-template-columns:1fr}}
.card{background:var(--white);border-radius:var(--radius);border:1px solid var(--border);
      box-shadow:var(--shadow);overflow:hidden}
.card-head{padding:16px 20px;border-bottom:1px solid var(--border);
           display:flex;align-items:center;gap:10px}
.card-head .icon{width:32px;height:32px;border-radius:8px;display:flex;
                 align-items:center;justify-content:center;font-size:16px}
.card-head h2{font-size:14px;font-weight:700}
.card-head p{font-size:12px;color:var(--muted);margin-top:1px}
.card-body{padding:20px}
.usage-row{display:flex;justify-content:space-between;align-items:center;
           font-size:12px;font-weight:600;margin-bottom:5px}
.usage-bar-bg{background:#F3F4F6;border-radius:99px;height:6px;overflow:hidden;margin-bottom:14px}
.usage-bar-fill{height:100%;border-radius:99px;background:linear-gradient(90deg,var(--brand),var(--brand-d));transition:width .4s}
.field{margin-bottom:16px}
label{display:block;font-size:11px;font-weight:600;text-transform:uppercase;
      letter-spacing:.04em;color:var(--muted);margin-bottom:5px}
.hint{font-size:11px;color:var(--muted);margin-top:4px}
.dropzone{border:2px dashed var(--border);border-radius:10px;padding:24px 14px;
          text-align:center;cursor:pointer;transition:all .2s;position:relative;background:var(--bg)}
.dropzone:hover,.dropzone.drag{border-color:var(--brand);background:var(--brand-l)}
.dropzone input{position:absolute;inset:0;opacity:0;cursor:pointer;width:100%;height:100%;pointer-events:none}
.dz-icon{font-size:26px;margin-bottom:6px}
.dz-text{font-size:12px;color:var(--muted)}
.dz-text strong{color:var(--brand-d)}
.dz-file{font-size:12px;font-weight:600;color:var(--green);margin-top:5px;display:none}
.row2{display:grid;grid-template-columns:1fr 1fr;gap:12px}
input[type=number],input[type=text]{width:100%;border:1.5px solid var(--border);
  border-radius:8px;padding:9px 12px;font-family:inherit;font-size:13px;
  color:var(--ink);background:var(--white);transition:border-color .2s;outline:none}
input:focus{border-color:var(--brand)}
.btn{width:100%;background:linear-gradient(135deg,var(--brand),var(--brand-d));color:#fff;border:none;
     border-radius:10px;padding:12px;font-family:inherit;font-size:14px;font-weight:700;cursor:pointer;
     transition:opacity .2s;display:flex;align-items:center;justify-content:center;gap:8px}
.btn:hover{opacity:.88}
.btn:disabled{opacity:.5;cursor:not-allowed}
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
.dl-btn:hover{background:#059669}
.steps{padding:0;list-style:none;counter-reset:step}
.steps li{display:flex;gap:10px;align-items:flex-start;padding:12px 0;border-bottom:1px solid var(--border)}
.steps li:last-child{border:none}
.steps li::before{counter-increment:step;content:counter(step);min-width:24px;height:24px;
                  background:linear-gradient(135deg,var(--brand),var(--brand-d));color:#fff;border-radius:50%;
                  display:flex;align-items:center;justify-content:center;font-size:11px;font-weight:700;margin-top:1px}
.steps li strong{display:block;font-size:12px;font-weight:600;margin-bottom:2px}
.steps li span{font-size:11px;color:var(--muted)}
.limit-banner{max-width:640px;margin:0 auto;padding:0 24px}
.limit-box{background:#FEF2F2;border:1px solid #FECACA;border-radius:var(--radius);
           padding:20px 24px;text-align:center;margin-top:16px}
.limit-box h3{font-size:15px;font-weight:700;color:#991B1B;margin-bottom:8px}
.limit-box p{font-size:13px;color:#7F1D1D;line-height:1.7;margin-bottom:10px}
.limit-box a{color:var(--brand);font-weight:600;text-decoration:none}
.info-box{background:var(--brand-l);border:1px solid var(--brand-m);border-radius:10px;
          padding:12px 16px;font-size:12px;color:var(--brand-dk);line-height:1.7;margin-bottom:16px}
.info-box strong{color:var(--brand-dk)}
@media(max-width:480px){.row2{grid-template-columns:1fr}}
</style></head><body>

<nav>
  <a href="/" class="logo">CA<span class="logo-dot"></span><span>Toolkit</span></a>
  <ul class="nav-links">
    <li><a href="/#tool">Tools</a></li>
    <li><a href="/how-to-use">How to Use</a></li>
  </ul>
  <div class="nav-right">
    {% if username %}
    <div class="nav-user">
      <span class="nav-avatar">{{ username[0].upper() }}</span>
      <strong>{{ username }}</strong>
      <span class="badge b-{{ plan }}">{{ plan_label }}</span>
    </div>
    <div class="nav-sep"></div>
    {% if is_admin %}<a href="/admin" class="nav-btn ghost">&#9881; Admin</a>{% endif %}
    {% endif %}
    <a href="/" class="nav-btn dash">&#8678; Dashboard</a>
    {% if username %}<a href="/logout" class="nav-link">Sign out</a>
    {% else %}<a href="/login" class="nav-btn">Sign In &rarr;</a>{% endif %}
  </div>
</nav>

<section class="hero">
  <div class="hero-badge">&#128209; T-Shape &rarr; Comparative BS</div>
  <h1>T-Shaped Balance Sheet &rarr;<br/><em>Comparative Format</em> Automatically</h1>
  <p>Upload a T-shaped balance sheet (.xls or .xlsx) &mdash; the tool extracts every annexure and fills the PY column of the output template. CY column left blank (yellow) for you to fill.</p>
</section>

{% if uploads_left == 0 %}
<div class="limit-banner">
  <div class="limit-box">
    <h3>&#128274; No uploads remaining</h3>
    <p>You've used all your uploads. Contact us to recharge your account.</p>
    <p>&#128231; <a href="mailto:{{ contact_email }}">{{ contact_email }}</a> &nbsp;|&nbsp;
       &#128179; UPI: <strong>{{ contact_upi }}</strong></p>
  </div>
</div>
{% endif %}

<div class="stats">
  <div class="stat"><div class="stat-n">PY Auto</div><div class="stat-l">Filled from XLS</div></div>
  <div class="stat"><div class="stat-n">All annexures</div><div class="stat-l">Capital, debtors, creditors &amp; more</div></div>
  <div class="stat"><div class="stat-n">&lt;15 sec</div><div class="stat-l">Processing time</div></div>
  <div class="stat"><div class="stat-n">Year auto-read</div><div class="stat-l">No manual input needed</div></div>
</div>

<div class="main" id="tool">
  <div class="card">
    <div class="card-head">
      <div class="icon" style="background:var(--brand-l)">&#128209;</div>
      <div>
        <h2>Convert T-Shaped Balance Sheet</h2>
        <p>{{ plan_label }} &middot; {{ uploads_left }} upload{{ 's' if uploads_left != 1 else '' }} remaining</p>
      </div>
    </div>
    <div class="card-body">
      <div class="usage-row">
        <span style="color:var(--muted)">Uploads used</span>
        <span><strong>{{ uploads_used }}</strong> / {{ uploads_total }}
          {% if validity_end %}<span style="color:#9CA3AF;font-weight:400"> &middot; expires {{ validity_end[:10] }}</span>{% endif %}
        </span>
      </div>
      <div class="usage-bar-bg"><div class="usage-bar-fill" style="width:{{ bar_pct }}%"></div></div>
      <div class="info-box">
        <strong>&#9432; .xls / .xlsx supported.</strong> Upload the T-shaped XLS or XLSX file. The tool auto-detects the format, reads the financial year from the file, and fills the PY column automatically.
      </div>
      <div class="field">
        <label>Upload T-Shaped XLS / XLSX</label>
        <div class="dropzone" id="dropzone">
          <div class="dz-icon">&#128196;</div>
          <div class="dz-text">Drag &amp; drop or <strong>click to browse</strong></div>
          <div class="dz-text" style="margin-top:3px">.xls and .xlsx files supported</div>
          <div class="dz-file" id="dzFile"></div>
          <input type="file" id="xlFile" accept=".xls,.xlsx">
        </div>
      </div>
      <div class="field">
        <label>Client Name (optional)</label>
        <input type="text" id="outputName" placeholder="e.g. M/S Ashok Kumar Gupta &amp; Co.">
        <div class="hint">Used as client name in output. Leave blank to auto-detect from file.</div>
      </div>
      <button class="btn" id="processBtn" onclick="processFile()">
        <div class="spinner" id="spinner"></div>
        <span id="btnText">&#9889; Convert &amp; Download</span>
      </button>
      <div id="status"></div>
      <a class="dl-btn" id="dlBtn" download>&#11015; Download Output</a>
    </div>
  </div>

  <div style="display:flex;flex-direction:column;gap:24px">

    <div class="card">
      <div class="card-head">
        <div class="icon" style="background:var(--brand-l)">&#128218;</div>
        <div><h2>How to Use</h2><p>Step-by-step guide</p></div>
      </div>
      <div class="card-body">
        <ol class="steps">
          <li><strong>Upload the .xls or .xlsx file</strong><span>Click or drag the T-shaped XLS or XLSX file.</span></li>
          <li><strong>Client Name (optional)</strong><span>Overrides the entity name auto-detected from the XLS. Leave blank if unsure.</span></li>
          <li><strong>Click Convert</strong><span>The tool reads the financial year from the file and fills the PY column automatically. Takes under 15 seconds.</span></li>
          <li><strong>Download &amp; verify</strong><span>Open in Excel. PY column is filled. Yellow cells = CY inputs for you to enter.</span></li>
        </ol>
      </div>
    </div>

    <div class="card">
      <div class="card-head">
        <div class="icon" style="background:#EDE9FE">&#128196;</div>
        <div><h2>Output Format</h2><p>Download the blank output template</p></div>
      </div>
      <div class="card-body">
        <p style="font-size:13px;color:var(--muted);line-height:1.7;margin-bottom:16px">
          The tool fills the <strong>PY column</strong> of this template automatically from the T-shaped XLS.
          Download it to see the exact sheet structure and what each section looks like before you upload.
        </p>
        <a href="/tshape-sample" download="Output_sample_format.xlsx"
           style="display:flex;align-items:center;justify-content:center;gap:10px;
                  background:linear-gradient(135deg,var(--brand),var(--brand-d));color:#fff;
                  border-radius:10px;padding:12px 20px;text-decoration:none;
                  font-size:13px;font-weight:700;transition:opacity .2s"
           onmouseover="this.style.opacity='.88'" onmouseout="this.style.opacity='1'">
          &#11015; Download Output Template (.xlsx)
        </a>
        <div style="margin-top:14px;background:var(--brand-l);border-radius:8px;padding:12px;
                    font-size:11px;color:var(--brand-dk);line-height:1.8;border:1px solid var(--brand-m)">
          <strong>Sheets included:</strong> bs &middot; p&amp;l &middot; notes to accounts &middot; capital &middot;
          notes to bs &middot; notes to p&amp;l &middot; Fixed Assets C.Yr. &middot; Fixed Assets P.Yr. &middot;
          Details &middot; GROSS PROFIT<br/>
          <strong>PY column</strong> = auto-filled &nbsp;&middot;&nbsp;
          <strong>CY column</strong> = yellow (you fill these)
        </div>
      </div>
    </div>

  </div>
</div>

<script>
const dz=document.getElementById('dropzone'),fi=document.getElementById('xlFile'),dzFile=document.getElementById('dzFile');
if(dz&&fi){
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
</body></html>"""

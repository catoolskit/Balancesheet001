# Split out of app.py on 03-Dec-2026. Code moved unchanged.
from pages.common import BASE_CSS



# ═══════════════════════════════════════════════════════════════════════════════
#  PDF → TRIAL BALANCE (EXCEL) — FREE FEATURE
#  Standalone tool. Reads any Trial Balance PDF (Tally / Busy / Marg / other
#  Indian accounting software) and returns a clean, editable .xlsx with real
#  SUM formulas and no merged cells.
#  Does not consume upload quota — completely free, no login required.
# ═══════════════════════════════════════════════════════════════════════════════

PDF_TB_T = r"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Cache-Control" content="no-cache, no-store, must-revalidate">
<meta http-equiv="Pragma" content="no-cache">
<meta http-equiv="Expires" content="0">
<title>Trial Balance PDF → Excel – CA Toolkit</title>
<style>
""" + BASE_CSS + """
/* Hero band — matches TDS Calculator / MSME / other free tools */
.hero{text-align:center;padding:32px 24px 16px;max-width:760px;margin:0 auto}
.hero-badge{display:inline-flex;align-items:center;gap:6px;background:#ECFDF5;color:#065F46;
            border:1px solid #A7F3D0;border-radius:99px;padding:5px 14px;font-size:12px;font-weight:600;margin-bottom:12px}
h1{font-size:clamp(20px,4vw,32px);font-weight:800;line-height:1.15;letter-spacing:-.5px;margin-bottom:8px}
h1 em{font-style:normal;color:var(--accent)}
.hero p{font-size:13px;color:var(--muted);line-height:1.7;max-width:560px;margin:0 auto}

/* Info banner under the hero */
.act-note{max-width:820px;margin:0 auto;padding:0 24px 14px}
.act-box{background:#EFF6FF;border:1px solid #BFDBFE;border-radius:8px;padding:9px 14px;
         font-size:12px;color:#1e40af;display:flex;align-items:flex-start;gap:6px;line-height:1.6}

/* Main layout — single centred column, ~820px */
.wrap{max-width:820px;margin:0 auto;padding:0 24px 48px}

/* Card head/body follow BASE_CSS .card conventions */
.card-body{padding:22px}

/* Upload dropzone (label styled as a block) */
.upload-zone{display:block;border:2px dashed #A7F3D0;background:#F0FDF4;border-radius:12px;
  padding:34px 20px;text-align:center;cursor:pointer;transition:all .2s;
  margin-bottom:16px;box-sizing:border-box}
.upload-zone:hover{border-color:#059669;background:#DCFCE7}
.upload-zone.dragover{border-color:#059669;background:#BBF7D0;transform:scale(1.01)}
.upload-zone .u-icon{font-size:36px;margin-bottom:10px;line-height:1}
.upload-zone .u-txt{font-size:14px;color:#065F46;font-weight:700;margin-bottom:4px}
.upload-zone .u-sub{font-size:12px;color:#059669}
#pdfFile{display:none}

.picked{display:none;background:#ECFDF5;border:1px solid #A7F3D0;border-radius:10px;
  padding:11px 14px;margin-bottom:14px;font-size:13px;color:#065F46;
  justify-content:space-between;align-items:center;gap:12px}
.picked.show{display:flex}
.picked .pname{font-weight:600;word-break:break-all}
.picked .remove{background:none;border:none;color:#DC2626;cursor:pointer;
  font-size:20px;font-weight:700;line-height:1;padding:0 4px;flex:none}

.action-row{display:flex;gap:10px;flex-wrap:wrap}
.btn-back{background:#F3F4F6;color:#374151;border:none;padding:12px 20px;
  border-radius:8px;font-size:14px;font-weight:600;cursor:pointer;
  text-decoration:none;display:inline-flex;align-items:center;
  font-family:inherit}
.btn-back:hover{background:#E5E7EB}
.btn-convert{flex:1;min-width:200px;background:var(--brand);
  color:#fff;border:none;padding:12px 20px;border-radius:8px;font-size:14px;
  font-weight:700;cursor:pointer;transition:background .2s;font-family:inherit}
.btn-convert:hover:not(:disabled){background:var(--brand-d)}
.btn-convert:disabled{opacity:.5;cursor:not-allowed}

.status-box{margin-top:14px;padding:12px 16px;border-radius:8px;font-size:13px;
  line-height:1.6;display:none}
.status-box.show{display:block}
.status-box.info{background:#EFF6FF;color:#1E40AF;border:1px solid #BFDBFE}
.status-box.error{background:#FEF2F2;color:#991B1B;border:1px solid #FECACA}
.status-box.success{background:#F0FDF4;color:#065F46;border:1px solid #A7F3D0}
.spinner{display:inline-block;width:14px;height:14px;border:2px solid rgba(255,255,255,.3);
  border-top-color:#fff;border-radius:50%;animation:spin .8s linear infinite;
  vertical-align:-2px;margin-right:8px}
@keyframes spin{to{transform:rotate(360deg)}}

/* Feature tiles */
.info-grid{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:18px}
@media(max-width:600px){.info-grid{grid-template-columns:1fr}}
.info-tile{background:#F9FAFB;border:1px solid #E5E7EB;border-radius:10px;padding:14px}
.info-tile h4{margin:0 0 5px;font-family:'Plus Jakarta Sans',sans-serif;
  font-size:13px;font-weight:800;color:#0B5D4A}
.info-tile p{margin:0;font-size:12px;color:#4B5563;line-height:1.55}
</style></head><body>

<nav>
  <a href="/" class="logo">CA<span class="logo-dot"></span><span>Toolkit</span></a>

  <div class="nav-right">
    {% if username %}<div class="nav-user"><span class="nav-avatar">{{ username[0].upper() }}</span><strong>{{ username }}</strong></div><div class="nav-sep"></div>{% if is_admin %}<a href="/admin" class="nav-link">Admin</a>{% endif %}{% endif %}
    <a href="/" class="nav-btn dash">⬅ Dashboard</a>
    {% if username %}<a href="/logout" class="nav-link">Sign out</a>{% else %}<a href="/login" class="nav-btn">Sign In →</a>{% endif %}
  </div>
</nav>

<section class="hero">
  <div class="hero-badge">🆓 Free · No Login Required</div>
  <h1>Trial Balance PDF → <em>Excel</em></h1>
  <p>Upload any Trial Balance PDF exported from Tally, Busy, Marg or other accounting software. Get back a clean, editable .xlsx with proper Debit / Credit columns, section totals, and Grand Total — no merged cells, all totals as live SUM formulas.</p>
</section>

<div class="act-note">
  <div class="act-box">ℹ️ <span><strong>Supports every format:</strong> Group-wise with "Total :" rows (Busy / Marg / GST software) and Tally hierarchical with parent subtotals — both handled automatically. No login, no upload counter.</span></div>
</div>

<div class="wrap">
  <div class="card">
    <div class="card-head">
      <div class="icon" style="background:#ECFDF5">📄</div>
      <div>
        <h2>Upload &amp; Convert</h2>
        <p>PDF in, editable Excel out — usually in 3–10 seconds.</p>
      </div>
    </div>

    <div class="card-body">
      <label for="pdfFile" class="upload-zone" id="dropZone">
        <div class="u-icon">📎</div>
        <div class="u-txt">Click here or drop your Trial Balance PDF</div>
        <div class="u-sub">Supports Tally, Busy, Marg &amp; other GST-software exports</div>
        <input type="file" id="pdfFile" accept=".pdf,application/pdf">
      </label>

      <div class="picked" id="picked">
        <span class="pname" id="pickedName">–</span>
        <button class="remove" id="removeBtn" title="Remove" type="button">×</button>
      </div>

      <div class="action-row">
        <a href="/" class="btn-back">← Back</a>
        <button class="btn-convert" id="convertBtn" disabled type="button">
          <span id="btnText">Convert to Excel</span>
        </button>
      </div>

      <div class="status-box" id="statusBox"></div>

      <div class="info-grid">
        <div class="info-tile">
          <h4>✓ Preserves Format</h4>
          <p>Debit amounts land in the Debit column, Credit in Credit — never mixed. Grouping and sub-groups are kept.</p>
        </div>
        <div class="info-tile">
          <h4>✓ Editable Output</h4>
          <p>Zero merged cells. Every total is a live SUM formula. Change a value and every total recalculates.</p>
        </div>
        <div class="info-tile">
          <h4>✓ Every PDF Layout</h4>
          <p>Group-wise "Total :" rows or Tally hierarchical with parent subtotals — both handled automatically.</p>
        </div>
        <div class="info-tile">
          <h4>✓ Truly Free</h4>
          <p>No login, no upload counter, no watermark. Convert as many PDFs as you like.</p>
        </div>
      </div>
    </div>
  </div>
</div>

<script>
const fileInput=document.getElementById('pdfFile');
const dropZone=document.getElementById('dropZone');
const picked=document.getElementById('picked');
const pickedName=document.getElementById('pickedName');
const removeBtn=document.getElementById('removeBtn');
const convertBtn=document.getElementById('convertBtn');
const btnText=document.getElementById('btnText');
const statusBox=document.getElementById('statusBox');

function showStatus(msg,kind){
  statusBox.className='status-box show '+kind;
  statusBox.innerHTML=msg;
}
function clearStatus(){statusBox.className='status-box';statusBox.innerHTML='';}

function setFile(f){
  if(!f){picked.classList.remove('show');convertBtn.disabled=true;return;}
  if(!f.name.toLowerCase().endsWith('.pdf')){
    showStatus('Only PDF files are accepted.','error');
    fileInput.value='';return;
  }
  pickedName.textContent=f.name+' ('+(f.size/1024).toFixed(1)+' KB)';
  picked.classList.add('show');
  convertBtn.disabled=false;
  clearStatus();
}

fileInput.addEventListener('change',e=>setFile(e.target.files[0]));
removeBtn.addEventListener('click',e=>{
  e.preventDefault();e.stopPropagation();
  fileInput.value='';setFile(null);
});
['dragenter','dragover'].forEach(ev=>dropZone.addEventListener(ev,e=>{
  e.preventDefault();dropZone.classList.add('dragover');
}));
['dragleave','drop'].forEach(ev=>dropZone.addEventListener(ev,e=>{
  e.preventDefault();dropZone.classList.remove('dragover');
}));
dropZone.addEventListener('drop',e=>{
  const f=e.dataTransfer.files[0];
  if(f){fileInput.files=e.dataTransfer.files;setFile(f);}
});

convertBtn.addEventListener('click',async()=>{
  const f=fileInput.files[0];
  if(!f){showStatus('Please choose a PDF first.','error');return;}
  convertBtn.disabled=true;
  btnText.innerHTML='<span class="spinner"></span>Converting…';
  showStatus('Extracting text and building your Excel file. This usually takes 3–10 seconds.','info');
  const fd=new FormData();fd.append('pdf_file',f);
  try{
    const resp=await fetch('/pdf-to-tb-process',{method:'POST',body:fd});
    const ct=resp.headers.get('content-type')||'';
    if(!resp.ok || ct.indexOf('application/json')!==-1){
      const j=await resp.json();
      showStatus('❌ '+(j.message||'Conversion failed'),'error');
    } else {
      const blob=await resp.blob();
      const cd=resp.headers.get('content-disposition')||'';
      let name=f.name.replace(/[.]pdf$/i,'')+'_TrialBalance.xlsx';
      const m=cd.match(/filename="?([^";]+)"?/i);
      if(m) name=m[1];
      const url=URL.createObjectURL(blob);
      const a=document.createElement('a');a.href=url;a.download=name;
      document.body.appendChild(a);a.click();document.body.removeChild(a);
      URL.revokeObjectURL(url);
      showStatus('✅ Downloaded <strong>'+name+'</strong>. Open it in Excel and you’re done!','success');
    }
  }catch(err){
    showStatus('❌ Network / server error: '+err.message,'error');
  }finally{
    convertBtn.disabled=false;
    btnText.textContent='Convert to Excel';
  }
});
</script>
</body></html>"""

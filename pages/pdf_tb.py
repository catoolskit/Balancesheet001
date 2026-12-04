# Split out of app.py on 03-Dec-2026. Redesigned 03-Dec-2026 (shared tool layout).
from pages.common import BASE_CSS, TOOL_CSS, TOOL_NAV, TOOL_FOOTER


# ═══════════════════════════════════════════════════════════════════════════════
#  PDF → TRIAL BALANCE (EXCEL) — FREE FEATURE
#  Reads any Trial Balance PDF (Tally / Busy / Marg / other Indian accounting
#  software) and returns a clean, editable .xlsx with real SUM formulas and no
#  merged cells. Does not consume upload quota — free, no login required.
# ═══════════════════════════════════════════════════════════════════════════════

PDF_TB_T = r"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Cache-Control" content="no-cache, no-store, must-revalidate">
<meta http-equiv="Pragma" content="no-cache">
<meta http-equiv="Expires" content="0">
<title>Trial Balance PDF → Excel – CA Toolkit</title>
<style>
""" + BASE_CSS + TOOL_CSS + """
.upload-zone{display:block;border:2px dashed var(--border2);background:var(--bg);border-radius:10px;
  padding:30px 20px;text-align:center;cursor:pointer;transition:all .2s;
  margin-bottom:14px;box-sizing:border-box}
.upload-zone:hover{border-color:var(--brand);background:var(--brand-l)}
.upload-zone.dragover{border-color:var(--brand-d);background:var(--brand-l)}
.upload-zone .u-icon{font-size:30px;margin-bottom:8px;line-height:1}
.upload-zone .u-txt{font-size:14px;color:var(--ink);font-weight:700;margin-bottom:4px}
.upload-zone .u-sub{font-size:12px;color:var(--muted)}
#pdfFile{display:none}
.picked{display:none;background:#ECFDF5;border:1px solid #A7F3D0;border-radius:10px;
  padding:11px 14px;margin-bottom:14px;font-size:13px;color:#065F46;
  justify-content:space-between;align-items:center;gap:12px}
.picked.show{display:flex}
.picked .pname{font-weight:600;word-break:break-all}
.picked .remove{background:none;border:none;color:#DC2626;cursor:pointer;
  font-size:20px;font-weight:700;line-height:1;padding:0 4px;flex:none}
.btn-convert{width:100%;background:var(--brand-d);color:#fff;border:none;padding:12px 20px;
  border-radius:10px;font-size:14px;font-weight:700;cursor:pointer;transition:background .2s;font-family:inherit}
.btn-convert:hover:not(:disabled){background:var(--brand-dk)}
.btn-convert:disabled{opacity:.5;cursor:not-allowed}
.status-box{margin-top:14px;padding:12px 16px;border-radius:8px;font-size:13px;
  line-height:1.6;display:none}
.status-box.show{display:block}
.status-box.info{background:var(--brand-l);color:var(--brand-dk);border:1px solid var(--brand-m)}
.status-box.error{background:#FEF2F2;color:#991B1B;border:1px solid #FECACA}
.status-box.success{background:#F0FDF4;color:#065F46;border:1px solid #A7F3D0}
.spinner{display:inline-block;width:14px;height:14px;border:2px solid rgba(255,255,255,.3);
  border-top-color:#fff;border-radius:50%;animation:spin .8s linear infinite;
  vertical-align:-2px;margin-right:8px}
@keyframes spin{to{transform:rotate(360deg)}}
</style></head><body>

""" + TOOL_NAV + """

<header class="tk-head">
  <span class="tk-badge free">Free · No login</span>
  <h1 class="tk-title">Trial Balance PDF → <em>Excel</em></h1>
  <p class="tk-sub">Upload a Trial Balance PDF from Tally, Busy, Marg or any accounting software — get a clean, editable .xlsx with Debit / Credit columns and live SUM totals.</p>
</header>

<main class="tk-main">
  <section class="tk-card">
    <div class="tk-card-head">
      <div><h2>Upload &amp; convert</h2><p>PDF in, editable Excel out — usually 3–10 seconds</p></div>
    </div>
    <div class="tk-card-body">
      <label for="pdfFile" class="upload-zone" id="dropZone">
        <div class="u-icon">📄</div>
        <div class="u-txt">Click here or drop your Trial Balance PDF</div>
        <div class="u-sub">Tally, Busy, Marg &amp; other GST-software exports</div>
        <input type="file" id="pdfFile" accept=".pdf,application/pdf">
      </label>

      <div class="picked" id="picked">
        <span class="pname" id="pickedName">–</span>
        <button class="remove" id="removeBtn" title="Remove" type="button">×</button>
      </div>

      <button class="btn-convert" id="convertBtn" disabled type="button">
        <span id="btnText">Convert to Excel</span>
      </button>

      <div class="status-box" id="statusBox"></div>
    </div>
  </section>

  <aside class="tk-side">
    <section class="tk-card">
      <div class="tk-card-head"><div><h2>What you get</h2><p>Clean, editable output</p></div></div>
      <div class="tk-card-body">
        <ul class="tk-checks">
          <li>Debit and Credit never mixed; groups and sub-groups kept</li>
          <li>Zero merged cells; every total is a live SUM formula</li>
          <li>Group-wise "Total :" and Tally hierarchical layouts both handled</li>
          <li>No login, no upload counter, no watermark</li>
        </ul>
      </div>
    </section>
    <section class="tk-card">
      <div class="tk-card-head"><div><h2>How it works</h2><p>3 steps</p></div></div>
      <div class="tk-card-body">
        <ol class="tk-steps">
          <li><div><strong>Upload the PDF</strong><span>Exported from your accounting software (not scanned)</span></div></li>
          <li><div><strong>Click Convert</strong><span>Text is extracted and rebuilt into columns</span></div></li>
          <li><div><strong>Excel downloads automatically</strong><span>Open, edit, and totals recalculate</span></div></li>
        </ol>
      </div>
    </section>
  </aside>
</main>

""" + TOOL_FOOTER + """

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
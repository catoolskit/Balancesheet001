# Split out of app.py on 03-Dec-2026. Redesigned + CG fixes 04-Dec-2026.
from pages.common import BASE_CSS, TOOL_CSS, TOOL_NAV, TOOL_FOOTER


# ══════════════════════════════════════════════════════════════════════════════
#  CAPITAL GAINS CALCULATOR
# ══════════════════════════════════════════════════════════════════════════════

CG_CALC_T = r"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Capital Gains Calculator – CA Toolkit</title>

<style>
""" + BASE_CSS + TOOL_CSS + r"""
.field{margin-bottom:13px}
.row2{display:grid;grid-template-columns:1fr 1fr;gap:12px}
label{display:block;font-size:11px;font-weight:600;text-transform:uppercase;letter-spacing:.04em;color:var(--muted);margin-bottom:4px}
.hint{font-size:11px;color:var(--muted);margin-top:3px}
select,input[type=number],input[type=text]{width:100%;border:1.5px solid var(--border2);border-radius:8px;
  padding:9px 11px;font-family:inherit;font-size:13px;color:var(--ink);background:var(--white);
  transition:border-color .2s;outline:none}
select:focus,input:focus{border-color:var(--brand)}
.btn{width:100%;background:var(--brand-d);color:#fff;border:none;border-radius:10px;
     padding:12px;font-family:inherit;font-size:14px;font-weight:700;cursor:pointer;transition:background .2s}
.btn:hover{background:var(--brand-dk)}
.info-box{background:var(--brand-l);border:1px solid var(--brand-m);border-radius:8px;padding:10px 14px;
          font-size:12px;color:var(--brand-dk);margin-bottom:14px;line-height:1.7}
.note-box{background:#FFFBEB;border:1px solid #FDE68A;border-radius:8px;
          padding:10px 12px;font-size:11.5px;color:#92400E;margin-top:12px;line-height:1.7}
.pill{display:inline-block;padding:4px 12px;border-radius:99px;font-size:12px;font-weight:600;margin:0 6px 6px 0}
.pill.lt{background:var(--brand-l);color:var(--brand-dk)}
.pill.st{background:#FFFBEB;color:#92400E}
.pill.yr{background:#F0FDF4;color:#065F46}
.pill.warn{background:#FEF3C7;color:#92400E}
/* Options */
.compare-grid{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:6px}
.cbox{border-radius:10px;padding:13px 15px;border:1.5px solid var(--border);background:var(--white)}
.cbox.winner{border-color:var(--green);background:#ECFDF5}
.cbox.na{background:#F9FAFB;border-style:dashed}
.cbox h3{font-size:12px;font-weight:700;margin-bottom:8px;color:var(--ink)}
.cbox .ctax{font-size:20px;font-weight:800;color:var(--brand-dk);margin-bottom:3px}
.cbox.winner .ctax{color:#065F46}
.cbox.na .ctax{color:var(--muted);font-size:14px}
.cbox .csub{font-size:11px;color:var(--muted);line-height:1.5}
.winner-badge{background:var(--green);color:#fff;font-size:10px;font-weight:700;
              padding:2px 8px;border-radius:99px;display:inline-block;margin-bottom:6px}
/* Computation tables */
.calc-box{border:1px solid var(--border);border-radius:10px;margin-top:12px;overflow:hidden}
.calc-box h3{font-size:12.5px;font-weight:700;padding:10px 14px;background:var(--bg);border-bottom:1px solid var(--border);color:var(--ink)}
.calc-box h3 span{font-weight:400;color:var(--muted);font-size:11.5px;margin-left:6px}
.dtable{width:100%;border-collapse:collapse;font-size:12px}
.dtable td{padding:6px 14px;border-bottom:1px solid var(--border)}
.dtable tr:last-child td{border:none;font-weight:700}
.dtable td:last-child{text-align:right;font-weight:600;white-space:nowrap}
.reverse-box{background:var(--brand-l);border:1.5px solid var(--brand-m);border-radius:10px;padding:14px 16px;margin-top:12px}
.reverse-box h3{font-size:12px;font-weight:700;color:var(--brand-dk);margin-bottom:6px}
.reverse-box .rval{font-size:22px;font-weight:800;color:var(--brand-dk);margin-bottom:3px}
.reverse-box .rsub{font-size:11.5px;color:var(--muted);line-height:1.6}
/* Rate / CII tables */
.cii-table{width:100%;border-collapse:collapse;font-size:11.5px}
.cii-table th{text-align:left;font-size:10px;letter-spacing:.06em;text-transform:uppercase;
              color:var(--muted);border-bottom:1.5px solid var(--border);padding:7px 10px;background:var(--bg);position:sticky;top:0}
.cii-table td{padding:6px 10px;border-bottom:1px solid var(--border);vertical-align:top;line-height:1.5}
.cii-table tr:last-child td{border:none}
.cii-table tr.highlight td{background:var(--brand-l);font-weight:700;color:var(--brand-dk)}
.ex-list p{font-size:12px;line-height:1.7;color:var(--muted);margin-bottom:8px}
.ex-list strong{color:var(--ink)}
@media(max-width:480px){.row2,.compare-grid{grid-template-columns:1fr}}
</style></head><body>

""" + TOOL_NAV + r"""

<header class="tk-head">
  <span class="tk-badge free">Free · No login</span>
  <h1 class="tk-title">Capital Gains <em>Calculator</em></h1>
  <p class="tk-sub">LTCG / STCG on property, shares, mutual funds, gold and more — with the 20%-with-indexation option where the law allows it, and a reverse calculator for the zero-tax sale price.</p>
</header>

<main class="tk-main">
  <!-- LEFT: CALCULATOR -->
  <section class="tk-card">
    <div class="tk-card-head">
      <div><h2>Calculate capital gains</h2><p>Rates applied as per the sale date</p></div>
    </div>
    <div class="tk-card-body">

      <div class="info-box">ℹ️ For transfers on or after <strong>23 July 2024</strong>, LTCG is <strong>12.5% without indexation</strong>. A <strong>resident Individual / HUF</strong> selling <strong>land or building acquired before 23 July 2024</strong> can instead choose <strong>20% with indexation</strong> (proviso to Sec 112). Sales before 23 July 2024 use the earlier rates automatically.</div>

      <div class="field">
        <label>Asset Type</label>
        <select id="assetType" onchange="updateAssetUI()">
          <option value="property">Immovable Property (Land / Building)</option>
          <option value="equity">Listed Equity Shares / Equity MF (STT paid)</option>
          <option value="debt">Debt Mutual Funds / Bonds</option>
          <option value="gold">Gold / Sovereign Gold Bond</option>
          <option value="unlisted">Unlisted Shares</option>
          <option value="other">Other Capital Assets</option>
        </select>
      </div>

      <div class="row2">
        <div class="field">
          <label>Date of Purchase</label>
          <input type="text" id="purchaseDate" placeholder="DD/MM/YYYY" maxlength="10" oninput="autoDateSlash(this)" autocomplete="off" inputmode="numeric"/>
          <p class="hint">Original acquisition date</p>
        </div>
        <div class="field">
          <label>Date of Sale</label>
          <input type="text" id="saleDate" placeholder="DD/MM/YYYY" maxlength="10" oninput="autoDateSlash(this)" autocomplete="off" inputmode="numeric"/>
          <p class="hint">Date of transfer — sets the tax year</p>
        </div>
      </div>

      <div class="row2">
        <div class="field">
          <label>Purchase Price (₹)</label>
          <input type="number" id="purchasePrice" placeholder="e.g. 2000000" min="0"/>
          <p class="hint">Bought before 01-04-2001? Enter FMV on 01-04-2001</p>
        </div>
        <div class="field">
          <label>Sale Price (₹)</label>
          <input type="number" id="salePrice" placeholder="e.g. 5000000" min="0"/>
          <p class="hint">Full value of consideration</p>
        </div>
      </div>

      <div class="row2">
        <div class="field">
          <label>Improvement Cost (₹)</label>
          <input type="number" id="improveCost" placeholder="0" min="0" value="0"/>
          <p class="hint">Cost of any improvements made</p>
        </div>
        <div class="field">
          <label>Improvement FY <span style="font-weight:400;text-transform:none">(optional)</span></label>
          <input type="number" id="improveYear" placeholder="e.g. 2018 for 2018-19" min="2001" max="2100"/>
          <p class="hint">For indexing; blank = purchase year</p>
        </div>
      </div>

      <div class="row2">
        <div class="field">
          <label>Transfer Expenses (₹)</label>
          <input type="number" id="transferCost" placeholder="0" min="0" value="0"/>
          <p class="hint">Brokerage, registration, legal fees</p>
        </div>
        <div class="field">
          <label>Assessee Type</label>
          <select id="assesseeType">
            <option value="individual">Resident Individual / HUF</option>
            <option value="individual_nr">Non-resident Individual / HUF</option>
            <option value="firm">Firm / LLP</option>
            <option value="company">Company</option>
          </select>
        </div>
      </div>

      <div class="row2">
        <div class="field" id="exemptionField">
          <label>Exemption Claimed</label>
          <select id="exemptionType">
            <option value="0">None</option>
            <option value="54">Sec 54 — Residential house → new house (cap ₹10 Cr)</option>
            <option value="54B">Sec 54B — Agricultural land → new agri land</option>
            <option value="54EC">Sec 54EC — Land/building → bonds (max ₹50L)</option>
            <option value="54F">Sec 54F — Other LTCG → residential house (cap ₹10 Cr)</option>
          </select>
        </div>
        <div class="field" id="exemptionAmtField">
          <label>Exemption Amount (₹)</label>
          <input type="number" id="exemptionAmt" placeholder="0" min="0" value="0"/>
          <p class="hint">54F: gain × cost of new house ÷ net consideration</p>
        </div>
      </div>

      <button class="btn" onclick="calcCG()">Calculate Capital Gains →</button>

      <!-- RESULTS -->
      <div id="cgResults" style="display:none;margin-top:16px">
        <div id="cgTypeLabel" style="margin-bottom:6px"></div>
        <div class="compare-grid" id="compareGrid"></div>
        <div id="detailBreakdown"></div>
        <div class="reverse-box" id="reverseBox" style="display:none">
          <h3>🔄 Reverse calculator — zero-tax sale price</h3>
          <div class="rval" id="revSalePrice"></div>
          <div class="rsub" id="revSub"></div>
        </div>
        <div class="note-box" id="cgNote"></div>
      </div>

    </div>
  </section>

  <!-- RIGHT: INFO -->
  <aside class="tk-side">
    <section class="tk-card">
      <div class="tk-card-head"><div><h2>Tax rates</h2><p>Transfers on or after 23 July 2024</p></div></div>
      <div style="overflow-x:auto">
        <table class="cii-table">
          <thead><tr><th>Asset</th><th>Holding</th><th>Rate</th><th>Exempt</th></tr></thead>
          <tbody>
            <tr><td>Land / Building</td><td>&gt; 24 months</td><td>12.5% (no indexation). Resident Ind/HUF, acquired before 23-07-2024: may choose 20% with indexation</td><td>Nil</td></tr>
            <tr><td>Listed equity / Equity MF</td><td>&gt; 12 months</td><td>12.5%</td><td>₹1.25L</td></tr>
            <tr><td>Listed equity / Equity MF</td><td>≤ 12 months</td><td>20% (STCG)</td><td>Nil</td></tr>
            <tr><td>Debt MF / Bonds</td><td>Any</td><td>Slab rate</td><td>Nil</td></tr>
            <tr><td>Gold / Unlisted / Others</td><td>&gt; 24 months</td><td>12.5%</td><td>Nil</td></tr>
            <tr><td>Gold / Unlisted / Others</td><td>≤ 24 months</td><td>Slab rate</td><td>Nil</td></tr>
          </tbody>
        </table>
      </div>
      <div class="tk-card-body" style="padding-top:10px">
        <p class="hint">Sales before 23-07-2024: equity LTCG 10% (₹1L exempt), equity STCG 15%, other LTCG 20% with indexation.</p>
      </div>
    </section>

    <section class="tk-card">
      <div class="tk-card-head"><div><h2>Cost Inflation Index</h2><p>As notified by CBDT · sale year highlighted</p></div></div>
      <div style="max-height:260px;overflow-y:auto">
        <table class="cii-table">
          <thead><tr><th>Financial Year</th><th>CII</th></tr></thead>
          <tbody id="ciiBody"></tbody>
        </table>
      </div>
    </section>

    <section class="tk-card">
      <div class="tk-card-head"><div><h2>Key exemptions</h2><p>Reduce your capital gains tax</p></div></div>
      <div class="tk-card-body ex-list">
        <p><strong>Sec 54</strong> — LTCG on a residential house → new residential house bought 1 year before or 2 years after the sale, or built within 3 years. Exemption capped at ₹10 crore.</p>
        <p><strong>Sec 54B</strong> — Gain on agricultural land (used for agriculture for 2 years) → new agricultural land within 2 years.</p>
        <p><strong>Sec 54EC</strong> — LTCG on land or building only → specified bonds (NHAI / REC / PFC / IRFC) within 6 months. Max ₹50 lakh, 5-year lock-in.</p>
        <p><strong>Sec 54F</strong> — LTCG on any asset other than a residential house → residential house. Exemption = gain × cost of new house ÷ net consideration; cost above ₹10 crore is ignored.</p>
        <p style="color:var(--red);margin-bottom:0"><strong style="color:var(--red)">Note:</strong> Claim only if you actually invest within the time limit.</p>
      </div>
    </section>
  </aside>
</main>

""" + TOOL_FOOTER + r"""

<script>
// ── CII (CBDT notified). 2026-27 not yet notified. ──
const CII = {2001:100,2002:105,2003:109,2004:113,2005:117,2006:122,2007:129,2008:137,
             2009:148,2010:167,2011:184,2012:200,2013:220,2014:240,2015:254,2016:264,
             2017:272,2018:280,2019:289,2020:301,2021:317,2022:331,2023:348,2024:363,
             2025:376};
const CII_LATEST_FY = 2025;
const CUTOFF = new Date(2024,6,23);   // 23 July 2024

const fmt  = n => "₹"+Math.round(n).toLocaleString("en-IN");
const fmtS = n => n<0 ? "("+fmt(Math.abs(n))+")" : fmt(n);

function fyLabel(fy){ return fy+"-"+String(fy+1).slice(-2); }
function getFY(d){ return d.getMonth()>=3 ? d.getFullYear() : d.getFullYear()-1; }
function getCII(fy){
  if(fy < 2001) return 100;                 // FMV on 01-04-2001 is taken as cost
  return CII[fy] || CII[CII_LATEST_FY];     // not yet notified → latest notified
}

function parseMyDate(s){
  if(!s) return null;
  const p=String(s).trim().split("/");
  if(p.length!==3) return null;
  const dd=parseInt(p[0],10), mm=parseInt(p[1],10), yy=parseInt(p[2],10);
  if(!dd||!mm||!yy||String(yy).length!==4) return null;
  const d=new Date(yy,mm-1,dd);
  if(isNaN(d.getTime()) || d.getDate()!==dd || d.getMonth()!==mm-1) return null;
  return d;
}
function addMonths(d,n){
  const r=new Date(d.getFullYear(), d.getMonth()+n, d.getDate());
  if(r.getDate()!==d.getDate()) r.setDate(0);   // e.g. 31 Jan + 1 month → 28/29 Feb
  return r;
}
function holdingMonths(d1,d2){
  let m=(d2.getFullYear()-d1.getFullYear())*12+(d2.getMonth()-d1.getMonth());
  if(d2.getDate()<d1.getDate()) m--;
  return Math.max(0,m);
}

function buildCIITable(){
  let h="";
  for(let fy=2001; fy<=CII_LATEST_FY+1; fy++){
    h+=`<tr data-fy="${fy}"><td>${fyLabel(fy)}</td><td>${CII[fy]||"Not yet notified"}</td></tr>`;
  }
  document.getElementById("ciiBody").innerHTML=h;
}
function highlightCII(fy){
  document.querySelectorAll("#ciiBody tr").forEach(tr=>tr.classList.toggle("highlight", parseInt(tr.dataset.fy,10)===fy));
}

function updateAssetUI(){
  const t = document.getElementById("assetType").value;
  const show = ["property","equity","other","gold","unlisted"].includes(t);
  document.getElementById("exemptionField").style.display    = show?"block":"none";
  document.getElementById("exemptionAmtField").style.display = show?"block":"none";
}

function calcCG(){
  const asset    = document.getElementById("assetType").value;
  const pd       = parseMyDate(document.getElementById("purchaseDate").value);
  const sd       = parseMyDate(document.getElementById("saleDate").value);
  const pp       = parseFloat(document.getElementById("purchasePrice").value)||0;
  const sp       = parseFloat(document.getElementById("salePrice").value)||0;
  const ic       = parseFloat(document.getElementById("improveCost").value)||0;
  const tc       = parseFloat(document.getElementById("transferCost").value)||0;
  const impFYIn  = parseInt(document.getElementById("improveYear").value,10);
  const exemType = document.getElementById("exemptionType").value;
  const assessee = document.getElementById("assesseeType").value;
  let   exemAmt  = parseFloat(document.getElementById("exemptionAmt").value)||0;

  if(!pd||!sd){ alert("Please enter valid purchase and sale dates (DD/MM/YYYY)."); return; }
  if(!pp||!sp){ alert("Please enter purchase price and sale price."); return; }
  if(sd<=pd){ alert("Sale date must be after purchase date."); return; }

  const notes = [];
  const postBudget = sd >= CUTOFF;
  const isEquity   = asset==="equity";
  const exemptShown = document.getElementById("exemptionField").style.display !== "none";
  if(!exemptShown || exemType==="0") exemAmt = 0;

  // ── Holding period (exact dates; "more than N months") ──
  let ltcgMonths;
  if(isEquity) ltcgMonths = 12;
  else if(postBudget) ltcgMonths = 24;
  else ltcgMonths = (asset==="property"||asset==="unlisted") ? 24 : 36;
  const isLTCG = sd > addMonths(pd, ltcgMonths);
  const months = holdingMonths(pd, sd);

  const pyFY = getFY(pd), syFY = getFY(sd);
  const ayLabel = "AY " + fyLabel(syFY+1);
  highlightCII(syFY);

  // ── Exemption checks ──
  if(exemAmt>0){
    if(exemType!=="54B" && !isLTCG){
      notes.push(`Sec ${exemType} exemption is available only on long-term gains — ignored.`); exemAmt=0;
    } else if((exemType==="54"||exemType==="54B"||exemType==="54EC") && asset!=="property"){
      notes.push(`Sec ${exemType} applies only to land / building — ignored.`); exemAmt=0;
    } else if(exemType==="54EC" && exemAmt>5000000){
      notes.push("Sec 54EC investment is capped at ₹50 lakh — exemption limited to ₹50,00,000."); exemAmt=5000000;
    } else if((exemType==="54"||exemType==="54F") && exemAmt>100000000){
      notes.push(`Sec ${exemType}: cost of new house above ₹10 crore is ignored — exemption limited to ₹10,00,00,000.`); exemAmt=100000000;
    }
  }

  // ── Costs ──
  const netSale   = sp - tc;
  const costPlain = pp + ic;
  const ciiP = getCII(pyFY), ciiS = getCII(syFY);
  const impFY = (ic>0 && !isNaN(impFYIn)) ? impFYIn : pyFY;
  const ciiI = getCII(impFY);
  const idxPP = Math.round(pp * ciiS / ciiP);
  const idxIC = Math.round(ic * ciiS / ciiI);
  const costIdx = idxPP + idxIC;

  // ── Options as per law ──
  const isResIndHUF = assessee==="individual";
  let optA=null, optB=null, naReason="";
  if(!isLTCG){
    if(isEquity) optA={title:"STCG u/s 111A", rate:postBudget?20:15, exempt:0, indexed:false};
    else         optA={title:"STCG — slab rate", rate:0, exempt:0, indexed:false};
    naReason="Short-term gain — indexation is not available";
  } else if(isEquity){
    optA={title:"LTCG u/s 112A", rate:postBudget?12.5:10, exempt:postBudget?125000:100000, indexed:false};
    naReason="Listed equity — indexation is not available";
  } else if(asset==="debt"){
    optA={title:"Debt MF / bonds — slab rate", rate:0, exempt:0, indexed:false};
    naReason="Taxed at slab rate (debt MF bought on/after 01-04-2023: Sec 50AA)";
  } else if(!postBudget){
    optA={title:"LTCG — 20% with indexation", rate:20, exempt:0, indexed:true};
    naReason="Sale before 23-07-2024 — only 20% with indexation applies";
  } else {
    optA={title:"Option A — 12.5% without indexation", rate:12.5, exempt:0, indexed:false};
    if(asset==="property" && isResIndHUF && pd < CUTOFF){
      optB={title:"Option B — 20% with indexation", rate:20, exempt:0, indexed:true};
    } else if(asset!=="property"){
      naReason="20% with indexation is available only for land / building";
    } else if(!isResIndHUF){
      naReason="20% with indexation is available only to a resident Individual / HUF";
    } else {
      naReason="Acquired on/after 23-07-2024 — indexation is not available";
    }
  }

  function evalOpt(o){
    if(!o) return;
    o.cost    = o.indexed ? costIdx : costPlain;
    o.gross   = netSale - o.cost;
    o.gain    = Math.max(0, o.gross - exemAmt);
    o.taxable = Math.max(0, o.gain - o.exempt);
    o.tax     = o.rate>0 ? Math.round(o.taxable * o.rate / 100) : 0;
    o.zeroSale= o.cost + tc + exemAmt + o.exempt;
  }
  evalOpt(optA); evalOpt(optB);
  const bWins = optB && optB.tax < optA.tax;

  // ── Labels ──
  const anyIdx = (optA && optA.indexed) || !!optB;
  const ciiPending = anyIdx && !CII[syFY];
  document.getElementById("cgTypeLabel").innerHTML =
    `<span class="pill ${isLTCG?"lt":"st"}">${isLTCG?"Long-Term Capital Gain (LTCG)":"Short-Term Capital Gain (STCG)"} · ${months} months</span>`+
    `<span class="pill yr">PY ${fyLabel(syFY)} (${ayLabel})</span>`+
    (ciiPending?`<span class="pill warn">CII ${fyLabel(syFY)} estimated</span>`:"");

  // ── Option boxes ──
  function optBox(o, isWinner, badge){
    const taxTxt = o.rate>0 ? fmt(o.tax) : "Slab rate";
    let sub;
    if(o.rate>0) sub = o.rate+"% on "+fmt(o.taxable)+(o.exempt?" (after ₹"+(o.exempt/100000).toFixed(2).replace(".00","")+"L exemption)":"")+(o.indexed?" · indexed cost "+fmt(o.cost):"");
    else sub = "Gain of "+fmt(o.gain)+" is added to total income";
    return `<div class="cbox ${isWinner?"winner":""}">${badge?'<span class="winner-badge">✓ Lower tax</span><br>':""}<h3>${o.title}</h3><div class="ctax">${taxTxt}</div><div class="csub">${sub}</div></div>`;
  }
  let cmp = "";
  if(optB){
    cmp += optBox(optA, !bWins, !bWins);
    cmp += optBox(optB, bWins, bWins);
  } else {
    cmp += optBox(optA, false, false);
    cmp += `<div class="cbox na"><h3 style="color:var(--muted)">20% with indexation</h3><div class="ctax">Not applicable</div><div class="csub">${naReason}</div></div>`;
  }
  document.getElementById("compareGrid").innerHTML = cmp;

  // ── Computation tables ──
  function detailBox(o){
    let rows = `<tr><td>Full value of consideration</td><td>${fmt(sp)}</td></tr>`;
    if(tc) rows += `<tr><td>Less: Transfer expenses</td><td>(${fmt(tc)})</td></tr>`;
    rows += `<tr><td>Net sale consideration</td><td>${fmt(netSale)}</td></tr>`;
    if(o.indexed){
      rows += `<tr><td>Less: Indexed cost of acquisition (${fmt(pp)} × ${ciiS}/${ciiP})</td><td>(${fmt(idxPP)})</td></tr>`;
      if(ic) rows += `<tr><td>Less: Indexed cost of improvement (${fmt(ic)} × ${ciiS}/${ciiI})</td><td>(${fmt(idxIC)})</td></tr>`;
    } else {
      rows += `<tr><td>Less: Cost of acquisition</td><td>(${fmt(pp)})</td></tr>`;
      if(ic) rows += `<tr><td>Less: Cost of improvement</td><td>(${fmt(ic)})</td></tr>`;
    }
    rows += `<tr><td>Capital gain / (loss)</td><td>${fmtS(o.gross)}</td></tr>`;
    if(exemAmt>0) rows += `<tr><td>Less: Exemption u/s ${exemType}</td><td>(${fmt(Math.min(exemAmt, Math.max(0,o.gross)))})</td></tr>`;
    if(o.exempt>0) rows += `<tr><td>Less: Exempt u/s 112A (₹${(o.exempt/100000).toFixed(2).replace(".00","")}L)</td><td>(${fmt(Math.min(o.exempt,o.gain))})</td></tr>`;
    rows += `<tr><td>Taxable capital gain</td><td>${fmt(o.taxable)}</td></tr>`;
    rows += `<tr><td>Tax @ ${o.rate>0?o.rate+"%":"slab rate"} (before surcharge &amp; cess)</td><td>${o.rate>0?fmt(o.tax):"As per slab"}</td></tr>`;
    const sub = o.indexed ? `CII ${fyLabel(pyFY<2001?2001:pyFY)}: ${ciiP} → ${fyLabel(syFY)}: ${ciiS}` : "Step-by-step";
    return `<div class="calc-box"><h3>${o.title}<span>${sub}</span></h3><table class="dtable">${rows}</table></div>`;
  }
  document.getElementById("detailBreakdown").innerHTML = detailBox(optA) + (optB ? detailBox(optB) : "");

    // ── Reverse calculator ──
  (function(){
    const opts = [optA].concat(optB ? [optB] : []);
    if(!opts.some(o => o.zeroSale > 0)){ document.getElementById("reverseBox").style.display = "none"; return; }
    document.getElementById("reverseBox").style.display = "block";
    const card = o => {
      let r = `<tr><td>${o.indexed ? "Indexed cost of acquisition" + (ic ? " + improvement" : "") : "Cost of acquisition" + (ic ? " + improvement" : "")}</td><td>${fmt(o.cost)}</td></tr>`;
      if(tc) r += `<tr><td>Add: Transfer expenses</td><td>${fmt(tc)}</td></tr>`;
      if(exemAmt > 0) r += `<tr><td>Add: Exemption u/s ${exemType}</td><td>${fmt(exemAmt)}</td></tr>`;
      if(o.exempt > 0) r += `<tr><td>Add: Exempt u/s 112A</td><td>${fmt(o.exempt)}</td></tr>`;
      r += `<tr><td>Zero-tax sale price</td><td>${fmt(o.zeroSale)}</td></tr>`;
      const sub = o.rate > 0 ? `At your sale price (${fmt(sp)}) tax is ${fmt(o.tax)}` : `Slab rate — no gain is added to income at or below this price`;
      return `<div style="flex:1;min-width:230px;background:#fff;border:1px solid var(--brand-m);border-radius:8px;overflow:hidden;color:var(--ink)">
        <div style="padding:8px 14px;font-size:12px;font-weight:700;color:var(--brand-dk);border-bottom:1px solid var(--border)">${o.title}</div>
        <div style="padding:6px 14px;font-size:11px;color:var(--muted)">${sub}</div>
        <table class="dtable">${r}</table></div>`;
    };
    document.getElementById("revSalePrice").innerHTML = `<div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:6px">${opts.map(card).join("")}</div>`;
    let rs = "Sell at or below the price shown → no tax under that option.";
    if(optB && optA.rate > 0 && optB.rate > 0){
      const x  = (optB.rate * optB.cost - optA.rate * optA.cost) / (optB.rate - optA.rate);
      const be = x + tc + exemAmt;
      rs += `<br><strong style="color:var(--brand-dk)">Break-even sale price: ${fmt(be)}</strong> — below this Option B gives lower tax; above it Option A gives lower tax.`;
    }
    document.getElementById("revSub").innerHTML = rs;
  })();
  // ── Notes ──
  if(optB) notes.unshift("Both options are shown — the lower one is marked. The choice is made in the return.");
  if(anyIdx && pyFY < 2001) notes.push("Asset acquired before 01-04-2001: purchase price should be FMV on 01-04-2001 (for land/building, not above stamp duty value on that date); CII 100 used.");
  if(ciiPending) notes.push(`CII for ${fyLabel(syFY)} is not yet notified — ${CII[CII_LATEST_FY]} (${fyLabel(CII_LATEST_FY)}) used as an estimate.`);
  if(optA.gross < 0) notes.push(`This is a capital loss of ${fmt(-optA.gross)}. It can be carried forward for 8 years (${isLTCG?"long-term loss only against LTCG":"short-term loss against any capital gain"}).`);
  if(optA.exempt>0) notes.push("The ₹"+(optA.exempt/100000).toFixed(2).replace(".00","")+" lakh Sec 112A exemption is for all listed-equity LTCG in the year together.");
  if(!postBudget) notes.push("Sale before 23-07-2024 — pre-Budget 2024 rates and holding periods applied.");
  notes.push("Surcharge and 4% cess are extra. Estimate only — verify and consult your CA.");
  document.getElementById("cgNote").textContent = "⚠ " + notes.join(" ");

  document.getElementById("cgResults").style.display = "block";
  document.getElementById("cgResults").scrollIntoView({behavior:"smooth"});
}

function autoDateSlash(el) {
  // Auto-insert "/" after DD and MM as user types digits
  let v = el.value.replace(/[^0-9]/g, "");
  let out = v;
  if (v.length > 2) out = v.slice(0,2) + "/" + v.slice(2);
  if (v.length > 4) out = v.slice(0,2) + "/" + v.slice(2,4) + "/" + v.slice(4,8);
  el.value = out;
}

buildCIITable();
highlightCII(getFY(new Date()));
updateAssetUI();
</script>
</body></html>"""

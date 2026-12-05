# Split out of app.py on 03-Dec-2026. Code moved unchanged.
# 05-Dec-2026: mobile WhatsApp button smaller + bottom-right; footer text kept clear of it.



# ══════════════════════════════════════════════════════════════════════════════
#  SHARED CSS
# ══════════════════════════════════════════════════════════════════════════════

BASE_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:ital,wght@0,400;0,500;0,600;0,700;0,800;1,700&family=Inter:wght@400;500;600&display=swap');
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
:root{
  /* ── Option 1: Professional Premium — Teal + Amber ── */
  --brand:#14B8A6;--brand-d:#0F766E;--brand-dk:#0D5C55;--brand-l:#F0FDFB;--brand-m:#99F6E4;
  --accent:#F59E0B;--accent-d:#EFA600;--accent-l:#FFFBEB;--accent-vl:#FEF3C7;
  --purple:#6D28D9;--purple-l:#EDE9FE;
  --green:#059669;--green-l:#ECFDF5;
  --red:#DC2626;--red-l:#FEF2F2;
  --ink:#0F172A;--ink2:#1E3A4A;--muted:#4B6A72;
  /* Subtle green-tinted borders instead of grey */
  --border:#E0F2EE;--border2:#99D6CB;
  /* Very slightly tinted card backgrounds */
  --bg:#F8FAFC;--bg2:#EEF9F7;--card:#FAFCFB;--white:#fff;
  --radius:18px;--radius-sm:11px;
  --shadow:0 1px 4px rgba(15,118,110,.06),0 4px 18px rgba(15,118,110,.08);
  --shadow-md:0 4px 10px rgba(15,118,110,.08),0 14px 44px rgba(15,118,110,.14);
  --shadow-lg:0 8px 24px rgba(15,118,110,.10),0 24px 64px rgba(15,118,110,.18);
  --font-head:'Plus Jakarta Sans',sans-serif;
  --font-body:'Inter',sans-serif;
}
body{font-family:var(--font-body);background:var(--bg);color:var(--ink);min-height:100vh;-webkit-font-smoothing:antialiased}

/* ── NAV ─────────────────────────────────────────────────────────── */
nav{background:rgba(255,255,255,.97);backdrop-filter:blur(14px);
    border-bottom:1px solid var(--border);padding:0 16px;
    display:flex;align-items:center;justify-content:space-between;height:54px;
    position:sticky;top:0;z-index:200;box-shadow:0 1px 0 var(--border)}
@media(min-width:769px){nav{padding:0 28px;height:62px}}
.logo{font-family:var(--font-head);font-size:19px;font-weight:800;
      color:var(--brand-d);letter-spacing:-.6px;text-decoration:none;display:flex;align-items:center;gap:2px}
@media(min-width:769px){.logo{font-size:21px}}
.logo-dot{width:7px;height:7px;background:var(--accent);border-radius:50%;margin-bottom:2px;flex-shrink:0}
.logo span{color:var(--accent)}
.nav-right{display:flex;align-items:center;gap:8px}
@media(min-width:769px){.nav-right{gap:10px}}
.nav-user{font-size:12.5px;color:var(--muted);display:flex;align-items:center;gap:6px}
.nav-user strong{color:var(--ink);font-weight:600}
/* Hide username text + plan badge on mobile — keep only avatar */
@media(max-width:768px){
  .nav-user strong,.nav-user .badge,.nav-sep,.nav-link{display:none!important}
  nav .nav-btn.ghost{display:none!important}
}
.nav-avatar{width:30px;height:30px;background:linear-gradient(135deg,var(--brand),var(--brand-d));border-radius:50%;
            display:inline-flex;align-items:center;justify-content:center;
            font-size:12px;font-weight:700;color:#fff;box-shadow:0 2px 8px rgba(15,118,110,.35)}
.nav-btn{background:linear-gradient(135deg,var(--brand),var(--brand-d));color:#fff;padding:7px 14px;border-radius:var(--radius-sm);
         font-size:12px;font-weight:700;text-decoration:none;letter-spacing:.01em;
         transition:opacity .18s,transform .15s,box-shadow .18s;white-space:nowrap;
         font-family:var(--font-body);display:inline-flex;align-items:center;gap:5px;
         box-shadow:0 2px 12px rgba(15,118,110,.28)}
@media(min-width:769px){.nav-btn{padding:8px 18px;font-size:12.5px}}
.nav-btn:hover{opacity:.93;transform:translateY(-1px);box-shadow:0 5px 20px rgba(15,118,110,.38)}
.nav-btn:active{transform:scale(0.97)!important}
.nav-btn.ghost{background:transparent;color:var(--ink2);border:1.5px solid var(--border2);box-shadow:none}
.nav-btn.ghost:hover{background:var(--bg2);border-color:var(--brand-d);color:var(--brand-d)}
.nav-btn.dash{background:var(--bg2);color:var(--ink2);border:1.5px solid var(--border);font-weight:600;box-shadow:none}
.nav-btn.dash:hover{background:var(--brand-l);color:var(--brand-d);border-color:var(--brand);transform:translateY(-1px)}
.nav-link{font-size:12.5px;color:var(--muted);text-decoration:none;font-weight:500;padding:4px 2px;
          transition:color .18s;position:relative}
.nav-link::after{content:'';position:absolute;bottom:-2px;left:0;width:0;height:1.5px;
  background:var(--brand-d);border-radius:99px;transition:width .22s ease}
.nav-link:hover{color:var(--brand-d)}
.nav-link:hover::after{width:100%}
.nav-sep{width:1px;height:20px;background:var(--border);margin:0 2px}

/* ── BADGES ────────────────────────────────────────────────────────── */
.badge{display:inline-flex;align-items:center;font-size:10px;font-weight:700;
       padding:2px 9px;border-radius:99px;text-transform:uppercase;letter-spacing:.05em}
.b-free{background:#F1F5F9;color:var(--muted)}
.b-starter{background:var(--green-l);color:#065F46}
.b-standard{background:var(--brand-l);color:var(--brand-d)}
.b-pro{background:var(--accent-vl);color:#92400E}
.b-firm{background:var(--purple-l);color:#5B21B6}
.b-ca{background:#FDF2F8;color:#9D174D}

/* ── FOOTER ─────────────────────────────────────────────────────────── */
footer{background:#071812;color:#94A3B8;font-size:12px;padding:0}
.ft-main{display:grid;grid-template-columns:2fr 1fr 1.5fr;gap:44px;
         padding:48px 56px;max-width:1280px;margin:0 auto}
.ft-brand-name{color:#fff;font-family:var(--font-head);font-size:20px;font-weight:800;
               margin-bottom:12px;letter-spacing:-.3px}
.ft-brand-name span{color:var(--accent)}
.ft-brand-desc{font-size:12.5px;line-height:1.85;color:#94A3B8;max-width:340px;margin-bottom:14px}
.ft-col-title{color:#fff;font-size:13px;font-weight:700;margin-bottom:15px;letter-spacing:.03em;
              text-transform:uppercase;font-size:11px}
.ft-links{list-style:none;padding:0;margin:0}
.ft-links li{margin-bottom:13px}
.ft-links a{color:#94A3B8;text-decoration:none;font-size:12.5px;
            transition:color .18s,padding-left .18s}
.ft-links a:hover{color:var(--accent);padding-left:4px}
.ft-contact-name{color:#fff;font-weight:700;font-size:13.5px;margin-bottom:8px}
.ft-contact-addr{color:#94A3B8;font-size:12px;line-height:1.9;margin-bottom:10px}
.ft-contact-line{color:#94A3B8;font-size:12px;margin-bottom:6px}
.ft-contact-line a{color:#6EE7B7;text-decoration:none;transition:color .18s}
.ft-contact-line a:hover{color:var(--accent)}
.ft-socials{display:flex;gap:10px;margin-top:16px}
.ft-socials a{width:36px;height:36px;background:#0D2E24;border-radius:10px;
              display:flex;align-items:center;justify-content:center;
              color:#94A3B8;transition:background .2s,color .2s,transform .2s}
.ft-socials a:hover{background:var(--brand-d);color:#fff;transform:translateY(-2px)}
.ft-socials svg{width:16px;height:16px;fill:currentColor}
.ft-bottom{background:#030D09;border-top:1px solid #0D2E24;
           padding:14px 56px;display:flex;justify-content:space-between;
           align-items:center;flex-wrap:wrap;gap:8px}
.ft-bottom-left{font-size:11px;color:#475569}
.ft-bottom-right{font-size:11px;color:#475569}
@media(max-width:768px){
  .ft-main{grid-template-columns:1fr;padding:32px 24px;gap:28px}
  .ft-bottom{padding:12px 24px;flex-direction:column;text-align:center}
}

/* ── WA FLOAT ─────────────────────────────────────────────────────────── */
.wa-float{position:fixed;bottom:24px;left:24px;width:50px;height:50px;
          background:#25D366;border-radius:50%;display:flex;align-items:center;
          justify-content:center;box-shadow:0 4px 16px rgba(37,211,102,.4);
          z-index:999;text-decoration:none;transition:transform .2s,box-shadow .2s}
.wa-float:hover{transform:scale(1.1);box-shadow:0 6px 24px rgba(37,211,102,.5)}
.wa-float svg{width:22px;height:22px;fill:#fff}

/* ── WA FLOAT vs FOOTER (05-Dec-2026) ─────────────────────────────────
   Desktop: footer text starts after the button.
   Phone: smaller button in the bottom-right corner, footer text sits above it. */
@media(min-width:769px){footer .ft-bottom{padding-left:96px}}
@media(max-width:768px){
  .wa-float{left:auto;right:16px;bottom:16px;width:46px;height:46px}
  .wa-float svg{width:20px;height:20px}
  footer .ft-bottom{padding-bottom:76px!important}
}

/* ── HELP MODAL ─────────────────────────────────────────────────────────── */
.help-btn{position:fixed;bottom:86px;right:20px;width:42px;height:42px;
          background:linear-gradient(135deg,var(--brand),var(--brand-d));color:#fff;border-radius:50%;
          display:flex;align-items:center;justify-content:center;
          font-size:18px;font-weight:800;cursor:pointer;
          box-shadow:0 4px 14px rgba(15,118,110,.4);z-index:998;border:none;
          transition:transform .2s,box-shadow .2s;text-decoration:none}
.help-btn:hover{transform:scale(1.1);box-shadow:0 6px 20px rgba(15,118,110,.5)}
.help-overlay{display:none;position:fixed;inset:0;background:rgba(7,24,18,.6);
              z-index:1001;align-items:center;justify-content:center;padding:16px}
.help-overlay.open{display:flex}
.help-modal{background:#fff;border-radius:20px;max-width:540px;width:100%;
            max-height:82vh;overflow-y:auto;box-shadow:0 24px 72px rgba(0,0,0,.22)}
.help-modal-head{padding:22px 24px 16px;border-bottom:1px solid var(--border);
                 display:flex;justify-content:space-between;align-items:center}
.help-modal-head h3{font-size:16px;font-weight:800;color:var(--ink);font-family:var(--font-head)}
.help-close{background:none;border:none;font-size:22px;cursor:pointer;color:var(--muted);line-height:1}
.help-modal-body{padding:20px 24px}
.help-step{display:flex;gap:14px;margin-bottom:18px;align-items:flex-start}
.help-step-num{min-width:28px;height:28px;background:linear-gradient(135deg,var(--brand),var(--brand-d));color:#fff;
               border-radius:50%;display:flex;align-items:center;justify-content:center;
               font-size:12px;font-weight:800;flex-shrink:0;margin-top:1px}
.help-step-body h4{font-size:13px;font-weight:700;margin-bottom:3px;color:var(--ink)}
.help-step-body p{font-size:12px;color:var(--muted);line-height:1.6;margin:0}
.help-tip{background:var(--brand-l);border:1px solid var(--brand-m);border-radius:8px;
          padding:10px 14px;font-size:12px;color:var(--brand-d);margin-top:4px;line-height:1.6}

/* ── ANIMATIONS (CSS-only, Render-safe) ─────────────────────────────── */
@keyframes fadeUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:translateY(0)}}
@keyframes fadeIn{from{opacity:0}to{opacity:1}}
@keyframes slideIn{from{opacity:0;transform:translateX(-12px)}to{opacity:1;transform:translateX(0)}}
@keyframes meshShift{0%,100%{background-position:0% 50%}50%{background-position:100% 50%}}
@keyframes pulseRing{0%,100%{opacity:.6;transform:scale(1)}50%{opacity:.25;transform:scale(1.08)}}
@keyframes shimmer{0%{background-position:-200% 0}100%{background-position:200% 0}}
.anim-up{animation:fadeUp .45s cubic-bezier(.22,.68,0,1.2) both}
.anim-in{animation:fadeIn .35s ease-out both}
.anim-d1{animation-delay:.08s}.anim-d2{animation-delay:.16s}.anim-d3{animation-delay:.24s}
.anim-d4{animation-delay:.32s}.anim-d5{animation-delay:.40s}.anim-d6{animation-delay:.48s}
@media(prefers-reduced-motion:reduce){*{animation-duration:.01ms!important;transition-duration:.01ms!important}}

/* ── SHARED PAGE WRAPPER (privacy / story / how-to-use) ─────────────── */
.page-wrap{max-width:820px;margin:48px auto;padding:0 28px 80px}
.page-hero{margin-bottom:36px}
.page-eyebrow{display:inline-flex;align-items:center;gap:6px;
  background:var(--brand-l);color:var(--brand-d);border:1px solid var(--brand-m);
  padding:5px 14px;border-radius:99px;font-size:11px;font-weight:700;
  letter-spacing:.06em;text-transform:uppercase;margin-bottom:12px}
.page-title{font-family:var(--font-head);font-size:clamp(24px,4vw,38px);font-weight:800;
  color:var(--ink);letter-spacing:-.6px;line-height:1.15;margin-bottom:10px}
.page-title em{font-style:italic;color:var(--brand-d)}
.page-sub{font-size:14.5px;color:var(--muted);line-height:1.8;max-width:580px}
.page-date{font-size:11.5px;color:var(--muted);margin-top:6px}
.page-divider{height:1px;background:linear-gradient(90deg,var(--border),transparent);
  margin:32px 0}
.page-section{margin-bottom:36px}
.page-section h2{font-family:var(--font-head);font-size:16px;font-weight:800;
  color:var(--brand-d);margin-bottom:10px;letter-spacing:-.2px}
.page-section p,.page-section li{font-size:13.5px;line-height:1.85;color:#374151}
.page-section ul{padding-left:20px;margin-bottom:12px}
.page-section ul li{margin-bottom:6px}
.page-section .warn{color:#B91C1C;font-weight:600;background:#FEF2F2;
  padding:10px 14px;border-radius:8px;border-left:4px solid #EF4444;
  font-size:13px;line-height:1.7}
.page-section a{color:var(--brand-d);text-decoration:underline}
"""

WA_SVG = """<svg viewBox="0 0 24 24"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413z"/></svg>"""

_PAGE_NAV = """<nav>
  <a href="/" class="logo">CA<span class="logo-dot"></span><span>Toolkit</span></a>
  <div class="nav-right">
    <a href="/story" class="nav-link">Our Story</a>
    <a href="/how-to-use" class="nav-link">How to Use</a>
    <a href="/ca-tools-hub" class="nav-link">CA Tools Hub</a>
    <a href="/pricing" class="nav-link">Pricing</a>
    <div class="nav-sep"></div>
    <a href="/" class="nav-btn dash">← Dashboard</a>
  </div>
</nav>"""

_PAGE_FOOTER = """<footer>
  <div class="ft-bottom" style="justify-content:center;background:#071812;border-top:1px solid #0D2E24;padding:14px 24px">
    <span class="ft-bottom-left" style="text-align:center;line-height:2">©2026 CA Toolkit · All Rights Reserved ·
      <a href="/privacy" style="color:#6B7280;text-decoration:none">Privacy</a> ·
      <a href="/story" style="color:#6B7280;text-decoration:none">Our Story</a> ·
      <a href="/how-to-use" style="color:#6B7280;text-decoration:none">How to Use</a> ·
      <a href="/ca-tools-hub" style="color:#6B7280;text-decoration:none">CA Tools Hub</a> ·
      <a href="/pricing" style="color:#6B7280;text-decoration:none">Pricing</a>
    </span>
  </div>
</footer>
<a href="https://wa.me/918427651580" target="_blank" class="wa-float" title="WhatsApp Support">""" + WA_SVG + """</a>
<button id="pageScrollTop" onclick="window.scrollTo({top:0,behavior:'scroll'})" title="Back to top" aria-label="Scroll to top" style="position:fixed;bottom:82px;right:24px;width:40px;height:40px;background:var(--white);border:1.5px solid var(--border2);border-radius:50%;display:flex;align-items:center;justify-content:center;cursor:pointer;font-size:17px;color:var(--brand-d);box-shadow:var(--shadow-md);opacity:0;transform:translateY(10px);transition:opacity .26s,transform .26s;z-index:997;pointer-events:none">↑</button>
<script>(function(){var b=document.getElementById('pageScrollTop');if(!b)return;window.addEventListener('scroll',function(){var s=window.scrollY>320;b.style.opacity=s?'1':'0';b.style.transform=s?'translateY(0)':' translateY(10px)';b.style.pointerEvents=s?'auto':'none';},{passive:true});})();</script>"""



# ══════════════════════════════════════════════════════════════════════════════
#  SHARED TOOL-PAGE LAYOUT (added 03-Dec-2026)
#  Used by redesigned tool pages. Every class starts with "tk-" so it never
#  clashes with the styles of pages that are not redesigned yet.
#  Change the card strip colour for the whole site in --tk-strip below.
# ══════════════════════════════════════════════════════════════════════════════

TOOL_CSS = """
:root{--tk-strip:var(--brand-d);--tk-max:1160px}
.tk-menu{display:flex;gap:22px}
@media(max-width:900px){.tk-menu{display:none}}
.tk-signout{font-size:12.5px;color:var(--muted);text-decoration:none;font-weight:500}
.tk-signout:hover{color:var(--red)}
.tk-head{max-width:var(--tk-max);margin:0 auto;padding:22px 24px 14px}
.tk-badge{display:inline-flex;align-items:center;gap:5px;white-space:nowrap;font-size:10.5px;font-weight:700;
  padding:3px 10px;border-radius:99px;letter-spacing:.05em;text-transform:uppercase}
.tk-badge.premium{background:var(--accent-vl);color:#92400E}
.tk-badge.free{background:var(--brand-l);color:var(--brand-d)}
.tk-title{font-family:var(--font-head);font-size:clamp(22px,2.6vw,28px);font-weight:800;
  letter-spacing:-.4px;line-height:1.2;margin:8px 0 4px;color:var(--ink)}
.tk-title em{font-style:normal;color:var(--accent)}
.tk-sub{font-size:13.5px;color:var(--muted);line-height:1.6;max-width:760px}
.tk-main{max-width:var(--tk-max);margin:0 auto;padding:6px 24px 32px;display:grid;
  grid-template-columns:minmax(0,1.45fr) minmax(0,1fr);gap:20px;align-items:start}
@media(max-width:900px){.tk-main{grid-template-columns:1fr}}
.tk-side{display:flex;flex-direction:column;gap:20px}
.tk-card{background:var(--white);border:1px solid var(--border);border-radius:14px;
  box-shadow:var(--shadow);overflow:hidden}
.tk-card::before{content:'';display:block;height:3px;background:var(--tk-strip)}
.tk-card-head{padding:14px 18px;border-bottom:1px solid var(--border);display:flex;
  align-items:center;justify-content:space-between;gap:10px}
.tk-card-head h2{font-family:var(--font-head);font-size:14.5px;font-weight:700;color:var(--ink)}
.tk-card-head p{font-size:12px;color:var(--muted);margin-top:1px}
.tk-card-body{padding:16px 18px}
.tk-steps{list-style:none;counter-reset:tks}
.tk-steps li{display:flex;gap:10px;padding:9px 0;border-bottom:1px solid var(--border);font-size:12px}
.tk-steps li:last-child{border:none}
.tk-steps li::before{counter-increment:tks;content:counter(tks);min-width:22px;height:22px;
  background:var(--brand-l);color:var(--brand-d);border-radius:50%;display:flex;
  align-items:center;justify-content:center;font-size:11px;font-weight:700}
.tk-steps strong{display:block;font-weight:600;color:var(--ink);margin-bottom:1px}
.tk-steps span{color:var(--muted);font-size:11.5px;line-height:1.5}
.tk-checks{list-style:none}
.tk-checks li{display:flex;gap:8px;padding:6px 0;font-size:12px;color:var(--ink2)}
.tk-checks li::before{content:"✓";color:var(--green);font-weight:700}
.tk-section{max-width:var(--tk-max);margin:0 auto;padding:0 24px 36px}
.tk-section-title{font-family:var(--font-head);font-size:16px;font-weight:800;
  color:var(--ink);margin-bottom:12px}
.tk-faq{display:grid;grid-template-columns:1fr 1fr;gap:0 16px;align-items:start}
@media(max-width:900px){.tk-faq{grid-template-columns:1fr}}
.tk-faq details{background:var(--white);border:1px solid var(--border);border-radius:10px;margin-bottom:8px}
.tk-faq summary{padding:11px 16px;font-size:13px;font-weight:600;cursor:pointer;list-style:none;
  display:flex;justify-content:space-between;gap:10px}
.tk-faq summary::-webkit-details-marker{display:none}
.tk-faq summary::after{content:"+";color:var(--muted)}
.tk-faq details[open] summary::after{content:"−"}
.tk-faq details p{padding:0 16px 12px;font-size:12.5px;color:var(--muted);line-height:1.7}
.tk-faq a{color:var(--brand-d);font-weight:600}
"""

TOOL_NAV = """<nav>
  <a href="/" class="logo">CA<span class="logo-dot"></span><span>Toolkit</span></a>
  <div class="tk-menu">
    <a href="/" class="nav-link">Tools</a>
    <a href="/how-to-use" class="nav-link">How to Use</a>
    <a href="/pricing" class="nav-link">Pricing</a>
    <a href="/ca-tools-hub" class="nav-link">CA Tools Hub</a>
  </div>
  <div class="nav-right">
    {% if username %}
    <div class="nav-user">
      <span class="nav-avatar">{{ username[0].upper() }}</span>
      <strong>{{ username }}</strong>
      {% if plan_label %}<span class="badge b-{{ plan }}">{{ plan_label }}</span>{% endif %}
      {% if is_admin %}<span class="badge" style="background:#EDE9FE;color:#5B21B6">Admin</span>{% endif %}
    </div>
    <div class="nav-sep"></div>
    {% if is_admin %}<a href="/admin" class="nav-btn ghost">⚙ Admin</a>{% endif %}
    <a href="/" class="nav-btn dash">← Dashboard</a>
    <a href="/logout" class="tk-signout">Sign out</a>
    {% else %}
    <a href="/" class="nav-btn dash">← Dashboard</a>
    <a href="/login" class="nav-btn">Sign In →</a>
    {% endif %}
  </div>
</nav>"""

TOOL_FOOTER = """<footer>
  <div class="ft-bottom">
    <span class="ft-bottom-left">©2026 CA Toolkit ·
      <a href="/privacy" style="color:#6B7280;text-decoration:none">Privacy</a> ·
      <a href="/story" style="color:#6B7280;text-decoration:none">Our Story</a> ·
      <a href="/how-to-use" style="color:#6B7280;text-decoration:none">How to Use</a> ·
      <a href="/pricing" style="color:#6B7280;text-decoration:none">Pricing</a> ·
      <span style="color:#EF4444">No refund after first upload is used</span></span>
    <span class="ft-bottom-right">Built for Indian CAs · Ludhiana, Punjab ·
      <a href="https://wa.me/918427651580" target="_blank" style="color:#6EE7B7;text-decoration:none">WhatsApp +91 84276 51580</a></span>
  </div>
</footer>
<a href="https://wa.me/918427651580" target="_blank" class="wa-float" title="WhatsApp Support">""" + WA_SVG + """</a>"""

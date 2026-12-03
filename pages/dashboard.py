# Split out of app.py on 03-Dec-2026. Code moved unchanged.
from pages.common import BASE_CSS


# ══════════════════════════════════════════════════════════════════════════════
#  DASHBOARD — tool selection homepage
# ══════════════════════════════════════════════════════════════════════════════

DASHBOARD_T = """<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Dashboard – CA Toolkit</title>
<style>
""" + BASE_CSS + """
/* ── DASHBOARD NAV EXTRAS ───────────────────────────────────────── */
.nav-links-center{display:flex;align-items:center;gap:4px;position:absolute;
  left:50%;transform:translateX(-50%)}
.nav-link-item{font-size:13px;color:var(--muted);text-decoration:none;font-weight:500;
  padding:6px 12px;border-radius:8px;transition:background .18s,color .18s;white-space:nowrap}
.nav-link-item:hover{background:var(--bg2);color:var(--brand-d)}
.nav-link-item.active{color:var(--brand-d);font-weight:600}
@media(max-width:768px){.nav-links-center{display:none}}
/* Mobile hamburger */
.hamburger{display:none;background:none;border:none;cursor:pointer;
  padding:6px;border-radius:8px;color:var(--ink2);transition:background .18s;
  flex-direction:column;justify-content:center;gap:4px}
.hamburger:hover{background:var(--bg2)}
.hamburger span{display:block;width:20px;height:2px;background:currentColor;border-radius:99px;transition:transform .22s,opacity .22s}
@media(max-width:768px){.hamburger{display:flex}}
#mobileMenu{display:none;position:fixed;top:54px;left:0;right:0;
  background:rgba(255,255,255,.98);backdrop-filter:blur(14px);
  border-bottom:1px solid var(--border);z-index:199;
  padding:12px 16px 16px;box-shadow:0 8px 24px rgba(15,118,110,.12)}
#mobileMenu.open{display:block}
#mobileMenu a{display:block;padding:11px 14px;font-size:14px;font-weight:500;
  color:var(--ink2);text-decoration:none;border-radius:10px;
  transition:background .18s,color .18s;margin-bottom:2px}
#mobileMenu a:hover,#mobileMenu a.active{background:var(--brand-l);color:var(--brand-d);font-weight:600}
#mobileMenu .mob-divider{height:1px;background:var(--border);margin:8px 0}
/* Bigger logo */
.logo-lg{font-size:24px!important;letter-spacing:-.8px!important}
/* Amber Sign In button */
.nav-btn-amber{background:linear-gradient(135deg,#F59E0B,#EFA600)!important;
  box-shadow:0 2px 12px rgba(245,158,11,.35)!important}
.nav-btn-amber:hover{box-shadow:0 4px 20px rgba(245,158,11,.5)!important}

/* ── TRUST STRIP ────────────────────────────────────────────────── */
.trust-strip{background:var(--white);border-bottom:1px solid var(--border);
  padding:10px 24px}
.trust-inner{max-width:1320px;margin:0 auto;display:flex;align-items:center;
  justify-content:center;gap:28px;flex-wrap:wrap}
.trust-item{display:inline-flex;align-items:center;gap:6px;
  font-size:12px;color:var(--muted);font-weight:500;white-space:nowrap}
.trust-item .ti-check{width:16px;height:16px;background:linear-gradient(135deg,var(--brand),var(--brand-d));
  border-radius:50%;display:inline-flex;align-items:center;justify-content:center;
  font-size:9px;color:#fff;flex-shrink:0}

/* ── DASHBOARD HERO ─────────────────────────────────────────────── */
/* ── DASHBOARD HERO ─────────────────────────────────────────────── */
@keyframes heroGlow{0%,100%{opacity:.7}50%{opacity:1}}
.dash-hero{
  background:linear-gradient(135deg,#0A5244 0%,#0E7E6F 40%,#12A896 70%,#0A5244 100%);
  padding:28px 16px 30px;text-align:center;position:relative;overflow:hidden}
@media(min-width:769px){.dash-hero{padding:24px 24px 26px}}
.dash-hero::before{content:'';position:absolute;inset:0;
  background:radial-gradient(ellipse 70% 60% at 50% 40%,rgba(245,158,11,.13) 0%,transparent 70%);
  animation:heroGlow 8s ease-in-out infinite;
  pointer-events:none}
.dash-hero::after{content:'';position:absolute;inset:0;
  background:url("data:image/svg+xml,%3Csvg width='32' height='32' viewBox='0 0 32 32' xmlns='http://www.w3.org/2000/svg'%3E%3Crect x='15' y='15' width='2' height='2' rx='1' fill='%23ffffff' fill-opacity='0.04'/%3E%3C/svg%3E");
  pointer-events:none}
.dash-hero-inner{position:relative;max-width:740px;margin:0 auto}
.dash-hero-badge{display:inline-flex;align-items:center;gap:6px;
  background:rgba(245,158,11,.18);backdrop-filter:blur(6px);
  color:#FDE68A;border:1px solid rgba(245,158,11,.35);border-radius:99px;
  padding:5px 14px;font-size:11px;font-weight:700;margin-bottom:10px;letter-spacing:.04em}
@media(min-width:769px){.dash-hero-badge{padding:5px 16px;font-size:11.5px}}
.dash-hero h1{font-family:var(--font-head);font-size:clamp(24px,6vw,42px);
  font-weight:800;line-height:1.12;letter-spacing:-1px;color:#fff;margin-bottom:8px}
.dash-hero h1 em{font-style:italic;color:#A7F3D0}
.dash-hero p{font-size:15px;color:rgba(255,255,255,.82);line-height:1.7;
  max-width:480px;margin:0 auto 18px;letter-spacing:.01em}
@media(min-width:769px){.dash-hero p{font-size:17px;line-height:1.75}}
.hero-cta-row{display:flex;gap:10px;justify-content:center;flex-wrap:wrap;margin-bottom:10px}
.hero-link-row{display:flex;gap:12px;justify-content:center;flex-wrap:wrap}
@media(min-width:769px){.hero-link-row{gap:18px}}
.hero-link{font-size:11.5px;color:rgba(255,255,255,.5);text-decoration:none;
  transition:color .2s;letter-spacing:.01em}
@media(min-width:769px){.hero-link{font-size:12px}}
.hero-link:hover{color:rgba(255,255,255,.88)}
.hero-cta{display:inline-flex;align-items:center;gap:6px;padding:11px 22px;border-radius:99px;
  font-size:13px;font-weight:700;text-decoration:none;transition:transform .18s,box-shadow .18s}
@media(min-width:769px){.hero-cta{padding:10px 24px}}
.hero-cta.primary{background:linear-gradient(135deg,#F59E0B,#EFA600);color:#fff;
  box-shadow:0 4px 22px rgba(245,158,11,.45)}
.hero-cta.primary:hover{transform:translateY(-2px);box-shadow:0 7px 30px rgba(245,158,11,.55)}
.hero-cta.secondary{background:rgba(255,255,255,.13);color:#fff;border:1.5px solid rgba(255,255,255,.32)}
.hero-cta.secondary:hover{background:rgba(255,255,255,.22);transform:translateY(-2px)}

/* ── USAGE STRIP ─────────────────────────────────────────────────── */
.usage-strip{max-width:1080px;margin:-18px auto 0;padding:0 16px;position:relative;z-index:10}
@media(min-width:769px){.usage-strip{padding:0 24px}}
.usage-box{background:var(--white);border:1px solid var(--border);
  border-radius:var(--radius);padding:12px 16px;
  display:flex;align-items:center;justify-content:space-between;
  flex-wrap:nowrap;gap:10px;box-shadow:var(--shadow-md);overflow:hidden}
@media(min-width:769px){.usage-box{padding:16px 22px;gap:14px}}
.usage-left{display:flex;align-items:center;gap:10px;flex:1;min-width:0;overflow:hidden}
@media(min-width:769px){.usage-left{gap:16px}}
.usage-icon{width:36px;height:36px;background:linear-gradient(135deg,var(--brand),var(--brand-d));border-radius:10px;
  display:flex;align-items:center;justify-content:center;font-size:16px;flex-shrink:0;
  box-shadow:0 2px 10px rgba(13,148,136,.3)}
@media(min-width:769px){.usage-icon{width:40px;height:40px;font-size:18px;border-radius:11px}}
.usage-text{min-width:0;overflow:hidden}
.usage-text strong{display:block;font-size:13px;font-weight:700;color:var(--ink);
  white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
@media(min-width:769px){.usage-text strong{font-size:14px}}
.usage-text span{font-size:11px;color:var(--muted);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;display:block}
@media(min-width:769px){.usage-text span{font-size:12px}}
/* Hide progress bar on mobile — saves space */
.usage-bar-wrap{flex:1;max-width:180px}
@media(max-width:768px){.usage-bar-wrap{display:none}}
.usage-bar-bg{background:var(--bg2);border-radius:99px;height:7px;overflow:hidden}
.usage-bar-fill{height:100%;border-radius:99px}
.usage-validity{font-size:11px;color:var(--muted);margin-top:3px}
.upgrade-btn{display:inline-flex;align-items:center;gap:5px;
  background:linear-gradient(135deg,var(--accent),var(--accent-d));
  color:#fff;padding:8px 14px;border-radius:99px;
  font-size:12px;font-weight:700;text-decoration:none;white-space:nowrap;flex-shrink:0;
  transition:opacity .18s,transform .15s,box-shadow .18s;
  box-shadow:0 3px 14px rgba(245,158,11,.38)}
@media(min-width:769px){.upgrade-btn{padding:9px 22px;font-size:12.5px}}
.upgrade-btn:hover{opacity:.93;transform:translateY(-2px);box-shadow:0 6px 22px rgba(245,158,11,.48)}

/* ── SECTION HEADER ─────────────────────────────────────────────── */
.section-wrap{max-width:1320px;margin:0 auto;padding:40px 24px 0}
.section-hd{display:flex;align-items:center;gap:12px;margin-bottom:22px}
.section-hd h2{font-family:var(--font-head);font-size:18px;font-weight:800;
  color:var(--ink);letter-spacing:-.3px}
.section-hd-badge{display:inline-flex;align-items:center;gap:5px;
  background:var(--brand-l);color:var(--brand-d);
  padding:4px 13px;border-radius:99px;font-size:11px;font-weight:700;
  border:1px solid var(--brand-m)}

/* ── TOOL CARDS ─────────────────────────────────────────────────── */
.tools-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-bottom:48px}
@media(max-width:1100px){.tools-grid{grid-template-columns:repeat(3,1fr)}}
@media(max-width:768px){.tools-grid{grid-template-columns:repeat(2,1fr)}}
@media(max-width:480px){.tools-grid{grid-template-columns:1fr}}
.tools-grid-4{grid-template-columns:repeat(4,1fr)}
@media(max-width:1100px){.tools-grid-4{grid-template-columns:repeat(3,1fr)}}
@media(max-width:768px){.tools-grid-4{grid-template-columns:repeat(2,1fr)}}
@media(max-width:480px){.tools-grid-4{grid-template-columns:1fr}}

.tool-card{background:var(--card);border:1.5px solid var(--border);
  border-radius:var(--radius);padding:24px 22px 20px;
  text-decoration:none;color:var(--ink);
  transition:border-color .22s,box-shadow .25s,transform .22s;
  position:relative;overflow:hidden;display:flex;flex-direction:column}
.tool-card:hover{border-color:var(--brand);
  box-shadow:0 0 0 3px rgba(20,184,166,.13),0 18px 52px rgba(15,118,110,.24);
  transform:translateY(-6px) scale(1.012)}
.tool-card.disabled{cursor:default;opacity:.6}
.tool-card.disabled:hover{border-color:var(--border);box-shadow:none;transform:none}
/* Accent top stripe — brightens on hover */
.tool-card.premium-card::before{content:'';position:absolute;top:0;left:0;right:0;
  height:3.5px;background:linear-gradient(90deg,var(--brand),#0FADA0,var(--accent));
  transition:height .22s,opacity .22s}
.tool-card.premium-card:hover::before{height:4.5px}
.tool-card.free-card::before{content:'';position:absolute;top:0;left:0;right:0;
  height:3.5px;background:linear-gradient(90deg,var(--green),#34D399);
  transition:height .22s}
.tool-card.free-card:hover::before{height:4.5px}
/* Shimmer on hover */
.tool-card:not(.disabled)::after{content:'';position:absolute;inset:0;
  background:linear-gradient(135deg,rgba(15,118,110,.04) 0%,transparent 60%);
  opacity:0;transition:opacity .25s;pointer-events:none}
.tool-card:not(.disabled):hover::after{opacity:1}

.tool-icon{width:48px;height:48px;border-radius:13px;display:flex;
  align-items:center;justify-content:center;font-size:23px;margin-bottom:16px;flex-shrink:0;
  box-shadow:0 2px 8px rgba(0,0,0,.07);transition:transform .22s,box-shadow .22s}
.tool-card:hover .tool-icon{transform:scale(1.08);box-shadow:0 4px 14px rgba(0,0,0,.12)}
.tool-card h2{font-family:var(--font-head);font-size:14.5px;font-weight:700;
  margin-bottom:7px;color:var(--ink);line-height:1.3}
.tool-card p{font-size:12px;color:var(--muted);line-height:1.7;
  margin-bottom:18px;flex:1}
.tool-footer{display:flex;align-items:center;justify-content:space-between;margin-top:auto}
.tool-tag{display:inline-flex;align-items:center;gap:4px;
  font-size:10.5px;font-weight:700;padding:4px 10px;border-radius:99px;letter-spacing:.02em}
.tag-live-prem{background:var(--brand-l);color:var(--brand-d);border:1px solid var(--brand-m)}
.tag-live-free{background:var(--green-l);color:#065F46;border:1px solid #A7F3D0}
.tag-login{background:var(--accent-vl);color:#92400E;border:1px solid #FDE68A}
.tag-soon{background:var(--bg2);color:var(--muted)}
.tool-arrow{width:30px;height:30px;background:var(--bg2);border-radius:9px;
  display:flex;align-items:center;justify-content:center;
  font-size:14px;color:var(--muted);
  transition:background .2s,color .2s,transform .22s,box-shadow .22s}
.tool-card:not(.disabled):hover .tool-arrow{background:var(--brand-d);color:#fff;
  transform:translateX(5px);box-shadow:0 2px 8px rgba(15,118,110,.35)}

/* Corner badge — uniform for all 3 premium cards */
.corner-badge{position:absolute;top:15px;right:15px;
  font-size:9.5px;font-weight:700;padding:3px 9px;border-radius:7px;letter-spacing:.04em}
.cb-prem{background:linear-gradient(135deg,#F0FDFA,#CCFBF1);color:var(--brand-d);border:1px solid var(--brand-m)}
.cb-free{background:var(--green-l);color:#065F46;border:1px solid #A7F3D0}
.cb-lock{background:var(--accent-vl);color:#92400E;border:1px solid #FDE68A}

/* ── FREE TOOLS SECTION ─────────────────────────────────────────── */
.free-section-wrap{background:linear-gradient(180deg,#F0FDF9 0%,#F8FAFC 100%);
  padding:32px 24px 48px;margin-top:8px;border-top:1px solid #C6F0E8;
  border-bottom:1px solid #C6F0E8}
.free-section-inner{max-width:1320px;margin:0 auto}
.section-hd-free{display:flex;align-items:center;gap:12px;margin-bottom:10px}
.section-hd-free h2{font-family:var(--font-head);font-size:20px;font-weight:800;
  color:#065F46;letter-spacing:-.3px}
.section-sub-free{font-size:13px;color:var(--muted);margin-bottom:22px;line-height:1.6}

/* ── COMING SOON CARD ───────────────────────────────────────────── */
.tool-card.coming{border-style:dashed;border-color:#C6F0E8}

/* — STATS ROW ——————————————————————————— */
.stats-row{background:linear-gradient(135deg,#042F2E 0%,#0D9488 60%,#134E4A 100%);padding:28px 24px;margin:0;width:100vw;position:relative;left:50%;margin-left:-50vw}
footer{width:100vw;position:relative;left:50%;margin-left:-50vw}
.stats-inner{max-width:960px;margin:0 auto;display:grid;grid-template-columns:repeat(4,1fr);gap:0;text-align:center}
.stat-item{padding:10px 0;border-right:1px solid rgba(255,255,255,.12)}
.stat-item:last-child{border:none}
.stat-icon{font-size:20px;margin-bottom:6px;display:block}
.stat-n{font-family:var(--font-head);font-size:26px;font-weight:800;color:#fff;margin-bottom:3px;
  animation:countUp .5s ease-out both}
.stat-n em{font-style:normal;color:#6EE7B7}
.stat-l{font-size:11.5px;color:rgba(255,255,255,.6);letter-spacing:.02em}
@media(max-width:640px){.stats-inner{grid-template-columns:repeat(2,1fr)}.stat-item:nth-child(2){border-right:none}.stat-item{border-bottom:1px solid rgba(255,255,255,.1);padding:14px 0}}

/* ── ABOUT / HOW IT WORKS SECTION ───────────────────────────────── */
.about-section{background:var(--white);padding:60px 24px;border-top:1px solid var(--border)}
.about-inner{max-width:1100px;margin:0 auto}
.about-eyebrow{display:inline-flex;align-items:center;gap:6px;
  background:var(--brand-l);color:var(--brand-d);border:1px solid var(--brand-m);
  padding:5px 14px;border-radius:99px;font-size:11px;font-weight:700;
  letter-spacing:.06em;text-transform:uppercase;margin-bottom:14px}
.about-title{font-family:var(--font-head);font-size:clamp(22px,3.5vw,34px);font-weight:800;
  color:var(--ink);letter-spacing:-.5px;line-height:1.2;margin-bottom:10px}
.about-title em{font-style:italic;color:var(--brand)}
.about-sub{font-size:15px;color:var(--muted);line-height:1.75;max-width:620px;margin-bottom:52px}

/* Story strip */
.story-strip{display:grid;grid-template-columns:1fr 1fr;gap:48px;align-items:center;margin-bottom:60px}
@media(max-width:768px){.story-strip{grid-template-columns:1fr;gap:28px}}
.story-text h3{font-family:var(--font-head);font-size:20px;font-weight:800;color:var(--ink);
  margin-bottom:12px;letter-spacing:-.3px}
.story-text p{font-size:13.5px;color:var(--muted);line-height:1.85;margin-bottom:12px}
.story-text p strong{color:var(--ink);font-weight:600}
.story-quote{background:linear-gradient(135deg,var(--brand-l),#E0F2FE);
  border-left:4px solid var(--brand);border-radius:0 12px 12px 0;
  padding:18px 22px;font-size:14px;font-style:italic;color:var(--ink2);line-height:1.7;
  margin-top:16px}
.story-quote cite{display:block;margin-top:8px;font-size:12px;font-style:normal;
  color:var(--muted);font-weight:600}
.story-visual{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.sv-card{background:var(--bg);border:1.5px solid var(--border);border-radius:14px;
  padding:18px 16px;text-align:center}
.sv-card .sv-icon{font-size:28px;margin-bottom:8px}
.sv-card .sv-num{font-family:var(--font-head);font-size:22px;font-weight:800;color:var(--brand);margin-bottom:3px}
.sv-card .sv-lbl{font-size:11px;color:var(--muted);line-height:1.4}

/* Tool deep-dives */
.tool-deep-wrap{display:grid;grid-template-columns:1fr 1fr 1fr;gap:24px;margin-bottom:60px}
@media(max-width:900px){.tool-deep-wrap{grid-template-columns:1fr 1fr}}
@media(max-width:560px){.tool-deep-wrap{grid-template-columns:1fr}}
.tool-deep{background:var(--bg);border:1.5px solid var(--border);border-radius:16px;
  padding:24px 22px;position:relative;overflow:hidden}
.tool-deep::before{content:'';position:absolute;top:0;left:0;right:0;height:3px;
  background:var(--td-color,var(--brand))}
.tool-deep-icon{font-size:30px;margin-bottom:14px}
.tool-deep h3{font-family:var(--font-head);font-size:16px;font-weight:800;color:var(--ink);
  margin-bottom:8px;letter-spacing:-.2px}
.tool-deep-tag{display:inline-flex;align-items:center;font-size:10px;font-weight:700;
  padding:2px 9px;border-radius:99px;margin-bottom:12px;letter-spacing:.04em;
  background:var(--td-bg,var(--brand-l));color:var(--td-c,var(--brand-d))}
.tool-deep p{font-size:12.5px;color:var(--muted);line-height:1.75;margin-bottom:14px}
.tool-deep-steps{list-style:none;padding:0;counter-reset:step}
.tool-deep-steps li{display:flex;gap:9px;align-items:flex-start;
  font-size:12px;color:var(--ink2);margin-bottom:8px;line-height:1.5}
.tool-deep-steps li::before{counter-increment:step;content:counter(step);
  min-width:20px;height:20px;background:var(--td-color,var(--brand));color:#fff;
  border-radius:50%;display:flex;align-items:center;justify-content:center;
  font-size:10px;font-weight:700;flex-shrink:0;margin-top:1px}
.tool-deep-link{display:inline-flex;align-items:center;gap:6px;
  font-size:12.5px;font-weight:700;color:var(--brand-d);text-decoration:none;
  padding:8px 16px;border-radius:99px;border:1.5px solid var(--brand-m);
  background:var(--brand-l);transition:background .18s,border-color .18s}
.tool-deep-link:hover{background:var(--brand-m);border-color:var(--brand)}

/* How to use steps */
.howto-section{background:linear-gradient(135deg,#042F2E,#0D4F47);
  padding:56px 24px;border-radius:20px;margin-bottom:48px;position:relative;overflow:hidden}
.howto-section::before{content:'';position:absolute;inset:0;
  background:radial-gradient(ellipse 60% 50% at 80% 50%,rgba(245,158,11,.12),transparent);
  pointer-events:none}
.howto-inner{max-width:900px;margin:0 auto;position:relative}
.howto-title{font-family:var(--font-head);font-size:clamp(20px,3vw,28px);font-weight:800;
  color:#fff;letter-spacing:-.4px;margin-bottom:8px}
.howto-sub{font-size:13.5px;color:rgba(255,255,255,.65);margin-bottom:36px;line-height:1.7}
.howto-steps{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}
@media(max-width:768px){.howto-steps{grid-template-columns:repeat(2,1fr)}}
@media(max-width:420px){.howto-steps{grid-template-columns:1fr}}
.hs-item{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.12);
  border-radius:14px;padding:20px 16px;position:relative}
.hs-num{width:32px;height:32px;background:linear-gradient(135deg,var(--accent),var(--accent-d));
  border-radius:10px;display:flex;align-items:center;justify-content:center;
  font-size:13px;font-weight:800;color:#fff;margin-bottom:12px;
  box-shadow:0 3px 10px rgba(245,158,11,.4)}
.hs-title{font-size:13px;font-weight:700;color:#fff;margin-bottom:5px}
.hs-desc{font-size:11.5px;color:rgba(255,255,255,.6);line-height:1.6}
</style></head><body>

<!-- ── NAV ─────────────────────────────────────────────────────── -->
<nav style="position:relative">
  <a href="/" class="logo logo-lg">CA<span class="logo-dot"></span><span>Toolkit</span></a>
  <!-- Centre nav links (desktop only) -->
  <div class="nav-links-center">
    <a href="/#premium" class="nav-link-item active">Tools</a>
    <a href="/how-to-use" class="nav-link-item">How to Use</a>
    <a href="/story" class="nav-link-item">About</a>
    <a href="/ca-tools-hub" class="nav-link-item">CA Tools Hub</a>
    <a href="/pricing" class="nav-link-item">Pricing</a>
  </div>
  <div class="nav-right">
    {% if username %}
    <div class="nav-user">
      <span class="nav-avatar">{{ username[0].upper() }}</span>
      <strong>{{ username }}</strong>
      <span class="badge b-{{ plan }}">{{ plan_label }}</span>
      {% if is_admin %}<span class="badge" style="background:#EDE9FE;color:#5B21B6">Admin</span>{% endif %}
    </div>
    <div class="nav-sep"></div>
    {% if is_admin %}<a href="/admin" class="nav-btn ghost">⚙ Admin</a>{% endif %}
    <a href="/logout" class="nav-link">Sign out</a>
    {% else %}
    <a href="/login" class="nav-btn nav-btn-amber">Sign In →</a>
    {% endif %}
    <!-- Hamburger for mobile -->
    <button class="hamburger" id="hamburgerBtn" onclick="toggleMobileMenu()" aria-label="Open menu">
      <span></span><span></span><span></span>
    </button>
  </div>
</nav>
<!-- Mobile nav drawer -->
<div id="mobileMenu">
  <a href="/#premium" class="active">⚡ Tools</a>
  <a href="/how-to-use">📖 How to Use</a>
  <a href="/story">✦ About</a>
  <a href="/ca-tools-hub">🧰 CA Tools Hub</a>
  <a href="/pricing">💳 Pricing</a>
  <div class="mob-divider"></div>
  {% if username %}
  <a href="/logout" style="color:var(--muted)">Sign out ({{ username }})</a>
  {% if is_admin %}<a href="/admin">⚙ Admin Panel</a>{% endif %}
  {% else %}
  <a href="/login" style="color:var(--brand-d);font-weight:700">Sign In →</a>
  {% endif %}
</div>

<!-- ── TRUST STRIP ────────────────────────────────────────────── -->
<div class="trust-strip">
  <div class="trust-inner">
    <span class="trust-item"><span class="ti-check">✓</span> Built for Indian CAs</span>
    <span class="trust-item"><span class="ti-check">✓</span> Excel Compatible</span>
    <span class="trust-item"><span class="ti-check">✓</span> Formatting Always Preserved</span>
    <span class="trust-item"><span class="ti-check">✓</span> 🔒 Files Auto-Deleted After Processing</span>
    <span class="trust-item"><span class="ti-check">✓</span> 🔐 No Data Stored Permanently</span>
    <span class="trust-item"><span class="ti-check">✓</span> No Software Installation</span>
  </div>
</div>

<!-- ── HERO ─────────────────────────────────────────────────────── -->
<div class="dash-hero">
  <div class="dash-hero-inner anim-up">
    <div class="dash-hero-badge">🇮🇳 Made for Indian CAs &amp; Accountants</div>
    <h1>Your Complete <em>CA Toolkit</em></h1>
    <p>Professional automation tools built by a CA Article — saving hours of manual work every year.</p>
    <div class="hero-cta-row">
      {% if not username %}
      <a href="/login" class="hero-cta primary">Sign In &amp; Get Started →</a>
      <a href="#premium" class="hero-cta secondary">Explore All Tools ↓</a>
      {% else %}
      <a href="#premium" class="hero-cta primary">Explore All Tools ↓</a>
      <a href="/how-to-use" class="hero-cta secondary">How to Use</a>
      {% endif %}
    </div>
    <div class="hero-link-row">
      <a href="/story" class="hero-link">✦ Our Story</a>
      <a href="/how-to-use" class="hero-link">📖 Tool Guide</a>
      <a href="/privacy" class="hero-link">🔒 Privacy Policy</a>
    </div>
  </div>
</div>

<!-- ── USAGE STRIP ────────────────────────────────────────────── -->
{% if username %}
<div class="usage-strip">
  <div class="usage-box">
    <div class="usage-left">
      <div class="usage-icon">⚡</div>
      <div class="usage-text">
        <strong>{{ uploads_remaining }} uploads remaining</strong>
        <span>{{ uploads_used }} / {{ uploads_total }} used
          {% if validity_end %}&nbsp;· Valid till {{ validity_end[:10] }}{% endif %}
        </span>
      </div>
    </div>
    <div class="usage-bar-wrap">
      <div class="usage-bar-bg">
        <div class="usage-bar-fill"
             style="width:{{ bar_pct }}%;background:{{ '#DC2626' if uploads_remaining==0 else '#D97706' if uploads_remaining<=3 else '#059669' }}">
        </div>
      </div>
    </div>
    <a href="/pricing" class="upgrade-btn">⬆ Upgrade Plan</a>
  </div>
</div>
{% endif %}

<!-- ── PREMIUM TOOLS ───────────────────────────────────────────── -->
<div class="section-wrap" id="premium">
  <div class="section-hd">
    <h2>⚡ Premium Tools</h2>
    <span class="section-hd-badge">{% if username %}✓ {{ uploads_remaining }} uploads left{% else %}Login required{% endif %}</span>
  </div>
  <div class="tools-grid">

    {% if username %}
    <a href="/tool/converter" class="tool-card premium-card anim-up anim-d1">
      <span class="corner-badge cb-prem">⭐ Premium</span>
    {% else %}
    <a href="/login?next=/tool/converter" class="tool-card premium-card anim-up anim-d1">
      <span class="corner-badge cb-lock">🔒 Sign In</span>
    {% endif %}
      <div class="tool-icon" style="background:linear-gradient(135deg,#E0F2FE,#BAE6FD)">📊</div>
      <h2>Balance Sheet Year-Shift</h2>
      <p>Roll over your comparative Excel balance sheet to any financial year. Shifts CY→PY, clears CY, restores formulas and updates every date — in seconds.</p>
      <div class="tool-footer">
        {% if username %}<span class="tool-tag tag-live-prem">✓ Live · Premium</span>
        {% else %}<span class="tool-tag tag-login">🔒 Login to Use</span>{% endif %}
        <span class="tool-arrow">→</span>
      </div>
    </a>

    {% if username %}
    <a href="/tool/gst-reconciliation" class="tool-card premium-card anim-up anim-d2">
      <span class="corner-badge cb-prem">⭐ Premium</span>
    {% else %}
    <a href="/login?next=/tool/gst-reconciliation" class="tool-card premium-card anim-up anim-d2">
      <span class="corner-badge cb-lock">🔒 Sign In</span>
    {% endif %}
      <div class="tool-icon" style="background:linear-gradient(135deg,#FEF9C3,#FDE68A)">📋</div>
      <h2>GST Reconciliation</h2>
      <p>Compare Sales as per Books vs GSTR 3B returns. Upload your sales summary and GSTR 3B PDFs (ZIP) — month-wise, state-wise difference report instantly.</p>
      <div class="tool-footer">
        {% if username %}<span class="tool-tag tag-live-prem">✓ Live · Premium</span>
        {% else %}<span class="tool-tag tag-login">🔒 Login to Use</span>{% endif %}
        <span class="tool-arrow">→</span>
      </div>
    </a>

    {% if username %}
    <a href="/tool/tb-to-bs" class="tool-card premium-card anim-up anim-d3">
      <span class="corner-badge cb-prem">⭐ Premium</span>
    {% else %}
    <a href="/login?next=/tool/tb-to-bs" class="tool-card premium-card anim-up anim-d3">
      <span class="corner-badge cb-lock">🔒 Sign In</span>
    {% endif %}
      <div class="tool-icon" style="background:linear-gradient(135deg,#DCFCE7,#A7F3D0)">🗂️</div>
      <h2>Balance Sheet from Trial Balance</h2>
      <p>Upload your trial balance and BS template — auto-maps accounts and fills CY figures. Zero formatting change in your template.</p>
      <div class="tool-footer">
        {% if username %}<span class="tool-tag tag-live-prem">✓ Live · Premium</span>
        {% else %}<span class="tool-tag tag-login">🔒 Login to Use</span>{% endif %}
        <span class="tool-arrow">→</span>
      </div>
    </a>

    {% if username %}
    <a href="/tool/tshape" class="tool-card premium-card anim-up anim-d4">
      <span class="corner-badge cb-prem">&#11088; Premium</span>
    {% else %}
    <a href="/login?next=/tool/tshape" class="tool-card premium-card anim-up anim-d4">
      <span class="corner-badge cb-lock">&#128274; Sign In</span>
    {% endif %}
      <div class="tool-icon" style="background:linear-gradient(135deg,#F0FDFB,#CCFBF1)">&#128209;</div>
      <h2>T-Shape BS Converter</h2>
      <p>Convert a T-shaped balance sheet (.xls or .xlsx) into the standard comparative format. Auto-fills PY column — creditors, debtors, capital, fixed assets, loans and more.</p>
      <div class="tool-footer">
        {% if username %}<span class="tool-tag tag-live-prem">&#10003; Live &middot; Premium</span>
        {% else %}<span class="tool-tag tag-login">&#128274; Login to Use</span>{% endif %}
        <span class="tool-arrow">&#8594;</span>
      </div>
    </a>

     <!-- ── FREE TOOLS ──────────────────────────────────────────────── -->
</div><!-- close section-wrap -->

<div class="free-section-wrap">
  <div class="free-section-inner">
    <div class="section-hd-free">
      <h2>🆓 Free Tools</h2>
      <span class="section-hd-badge" style="background:#DCFCE7;color:#065F46;border-color:#A7F3D0">No login needed</span>
    </div>
    <p class="section-sub-free">Four calculators built for everyday CA work — no account required, no uploads counted.</p>
  <div class="tools-grid tools-grid-4">

    <a href="/tool/pdf-to-tb" class="tool-card free-card anim-up anim-d1">
      <span class="corner-badge cb-free">Free</span>
      <div class="tool-icon" style="background:linear-gradient(135deg,#ECFDF5,#A7F3D0)">📄</div>
      <h2>Trial Balance PDF → Excel</h2>
      <p>Convert any Tally / Busy / Marg Trial Balance PDF into a clean editable Excel — proper Debit/Credit columns, live SUM totals, no merged cells.</p>
      <div class="tool-footer">
        <span class="tool-tag tag-live-free">✓ Live · Free</span>
        <span class="tool-arrow">→</span>
      </div>
    </a>

    <a href="/tool/tax-calculator" class="tool-card free-card anim-up anim-d2">
      <span class="corner-badge cb-free">Free</span>
      <div class="tool-icon" style="background:linear-gradient(135deg,#ECFDF5,#A7F3D0)">🧮</div>
      <h2>Income Tax Calculator</h2>
      <p>Old &amp; new regime for PY 2025-26. Income under 5 heads, TDS/TCS, surcharge &amp; cess — all built in.</p>
      <div class="tool-footer">
        <span class="tool-tag tag-live-free">✓ Live · Free</span>
        <span class="tool-arrow">→</span>
      </div>
    </a>

    <a href="/tool/tds-calculator" class="tool-card free-card anim-up anim-d3">
      <span class="corner-badge cb-free">Free</span>
      <div class="tool-icon" style="background:linear-gradient(135deg,#F0FDFA,#CCFBF1)">📑</div>
      <h2>TDS / TCS Calculator</h2>
      <p>TDS or TCS as per IT Act 2025 (Sec 393/394). New payment codes, rates, late deposit interest.</p>
      <div class="tool-footer">
        <span class="tool-tag tag-live-free">✓ Live · Free</span>
        <span class="tool-arrow">→</span>
      </div>
    </a>

    <a href="/tool/capital-gains-calculator" class="tool-card free-card anim-up anim-d6">
      <span class="corner-badge cb-free">Free</span>
      <div class="tool-icon" style="background:linear-gradient(135deg,#DCFCE7,#A7F3D0)">💰</div>
      <h2>Capital Gains Calculator</h2>
      <p>LTCG/STCG on property, shares, MF. Old vs new regime, indexation, zero-tax sale price.</p>
      <div class="tool-footer">
        <span class="tool-tag tag-live-free">✓ Live · Free</span>
        <span class="tool-arrow">→</span>
      </div>
    </a>

    <div class="tool-card coming disabled anim-up anim-d7">
      <div class="tool-icon" style="background:linear-gradient(135deg,#F0FDFA,#CCFBF1)">🚀</div>
      <h2>More Tools Coming</h2>
      <p>New utilities added regularly based on your feedback. Stay tuned!</p>
      <div class="tool-footer">
        <span class="tool-tag tag-soon">Coming Soon</span>
        <span></span>
      </div>
    </div>

  </div>
  </div>
</div>

<!-- ── STATS BAR ──────────────────────────────────────────────── -->
<div class="stats-row">
  <div class="stats-inner">
    <div class="stat-item anim-up anim-d1"><span class="stat-icon">🧰</span><div class="stat-n"><em>8</em>+</div><div class="stat-l">CA Tools Live</div></div>
    <div class="stat-item anim-up anim-d2"><span class="stat-icon">✔️</span><div class="stat-n">100%</div><div class="stat-l">Formatting Preserved</div></div>
    <div class="stat-item anim-up anim-d3"><span class="stat-icon">⚡</span><div class="stat-n">&lt;<em>10s</em></div><div class="stat-l">Processing Time</div></div>
    <div class="stat-item anim-up anim-d4"><span class="stat-icon">📄</span><div class="stat-n"><em>∞</em></div><div class="stat-l">Templates Supported</div></div>
  </div>
</div>

<footer>
  <div class="ft-main">
    <div>
      <div class="ft-brand-name">CA<span>Toolkit</span></div>
      <p class="ft-brand-desc">Automation tools for Indian Chartered Accountants — built by a CA Article from Ludhiana, Punjab. Saving hours of manual work every year-end.</p>
      <div style="margin-top:12px;display:flex;flex-direction:column;gap:5px">
        <span style="font-size:11.5px;color:#6EE7B7">🔒 Files deleted automatically after processing</span>
        <span style="font-size:11.5px;color:#6EE7B7">🔐 No financial data stored permanently</span>
        <span style="font-size:11.5px;color:#6EE7B7">🇮🇳 Built &amp; operated in India</span>
      </div>
      <div class="ft-socials">
        <a href="https://wa.me/918427651580" target="_blank" title="WhatsApp"><svg viewBox="0 0 24 24"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413z"/></svg></a>
      </div>
    </div>
    <div>
      <div class="ft-col-title">Tools & Pages</div>
      <ul class="ft-links">
        <li><a href="/tool/converter">BS Year-Shift</a></li>
        <li><a href="/tool/tb-to-bs">TB → Balance Sheet</a></li>
        <li><a href="/tool/gst-reconciliation">GST Reconciliation</a></li>
        <li><a href="/tool/tshape">T-Shape BS Converter</a></li>
        <li><a href="/tool/tax-calculator">Tax Calculator</a></li>
        <li><a href="/tool/tds-calculator">TDS / TCS Calculator</a></li>
        <li><a href="/story">Our Story</a></li>
        <li><a href="/how-to-use">How to Use</a></li>
        <li><a href="/privacy">Privacy Policy</a></li>
      </ul>
    </div>
    <div>
      <div class="ft-col-title">Contact &amp; Support</div>
      <div class="ft-contact-name">Sumit Verma</div>
      <div class="ft-contact-addr">CA Article · Ludhiana, Punjab<br/>Creator of CA Toolkit</div>
      <div class="ft-contact-line">📧 <a href="mailto:sumitverma2880@gmail.com">sumitverma2880@gmail.com</a></div>
      <div class="ft-contact-line">💬 <a href="https://wa.me/918427651580">WhatsApp · +91 84276 51580</a></div>
      <div class="ft-contact-line" style="margin-top:10px;font-size:11px;color:#64748B">Accounts created by admin only.<br/>Contact to get access.</div>
    </div>
  </div>
  <div class="ft-bottom">
    <span class="ft-bottom-left">©2026 CA Toolkit · All Rights Reserved ·
      <a href="/privacy" style="color:#475569;text-decoration:none">Privacy</a> ·
      <a href="/story" style="color:#475569;text-decoration:none">Our Story</a> ·
      <a href="/how-to-use" style="color:#475569;text-decoration:none">How to Use</a> ·
      <span style="color:#F87171">No refund after first upload is used</span></span>
    <span class="ft-bottom-right">Built for Indian CAs · Ludhiana, Punjab</span>
  </div>
</footer>
<a href="https://wa.me/918427651580" target="_blank" class="wa-float" title="WhatsApp Support">
  <svg viewBox="0 0 24 24"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413z"/></svg>
</a>
</a>

<!-- ── SCROLL TO TOP ──────────────────────────────────────────────── -->
<button id="scrollTopBtn" onclick="window.scrollTo({top:0,behavior:'smooth'})" title="Back to top" aria-label="Scroll to top" style="position:fixed;bottom:82px;right:24px;width:42px;height:42px;background:var(--white);border:1.5px solid var(--border2);border-radius:50%;display:flex;align-items:center;justify-content:center;cursor:pointer;font-size:18px;color:var(--brand-d);box-shadow:var(--shadow-md);opacity:0;transform:translateY(12px);transition:opacity .28s,transform .28s;z-index:997;pointer-events:none">↑</button>

<script>
// Scroll-to-top
(function(){var b=document.getElementById('scrollTopBtn');window.addEventListener('scroll',function(){b.style.opacity=window.scrollY>400?'1':'0';b.style.transform=window.scrollY>400?'translateY(0)':' translateY(12px)';b.style.pointerEvents=window.scrollY>400?'auto':'none';},{passive:true});})();
// IntersectionObserver scroll-reveal
(function(){var els=document.querySelectorAll('.reveal');if(!els.length)return;var obs=new IntersectionObserver(function(entries){entries.forEach(function(e,i){if(e.isIntersecting){setTimeout(function(){e.target.style.opacity='1';e.target.style.transform='translateY(0)';},i*60);obs.unobserve(e.target);}});},{threshold:0.1});els.forEach(function(el){el.style.opacity='0';el.style.transform='translateY(22px)';el.style.transition='opacity .48s cubic-bezier(.22,.68,0,1.2),transform .48s cubic-bezier(.22,.68,0,1.2)';obs.observe(el);});})();
// Mobile hamburger
function toggleMobileMenu(){var m=document.getElementById('mobileMenu');var b=document.getElementById('hamburgerBtn');m.classList.toggle('open');b.classList.toggle('open');}
document.addEventListener('click',function(e){var m=document.getElementById('mobileMenu');if(m&&m.classList.contains('open')&&!m.contains(e.target)&&!document.getElementById('hamburgerBtn').contains(e.target)){m.classList.remove('open');}});
</script>
</body></html>"""

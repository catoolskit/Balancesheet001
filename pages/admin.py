# Split out of app.py on 03-Dec-2026. Code moved unchanged.
# 05-Dec-2026: shared layout (TOOL_NAV / TOOL_FOOTER / tk- cards) + plan validity:
#   Expired badge, unused count, DD/MM/YYYY, +90 days button, Add defaults to
#   the user's current plan, summary chips. Form names / routes unchanged.
# 05-Dec-2026: Reset password, Suspend/Unsuspend, Remove; SUSPENDED_T page.
#   NOTE: never write "{" directly followed by "#" in this file (Jinja comment).
from pages.common import BASE_CSS, TOOL_CSS, TOOL_FOOTER, TOOL_NAV


ADMIN_T = """<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Admin – CA Toolkit</title>
<style>
""" + BASE_CSS + TOOL_CSS + """
.ad-stats{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}
.ad-chip{display:inline-flex;align-items:center;gap:6px;background:#fff;border:1px solid var(--border);
  border-radius:10px;padding:6px 12px;font-size:12px;color:var(--ink2)}
.ad-chip b{font-family:var(--font-head);font-size:13px;color:var(--brand-d)}
.ad-chip.red b{color:var(--red)}
.ad-wrap{max-width:var(--tk-max);margin:0 auto;padding:6px 24px 36px;display:flex;flex-direction:column;gap:20px}
.ad-alert{padding:10px 14px;border-radius:10px;font-size:13px}
.ad-alert.ok{background:#ECFDF5;border:1px solid #A7F3D0;color:#065F46}
.ad-alert.err{background:#FEF2F2;border:1px solid #FECACA;color:#991B1B}
.ad-form{display:grid;grid-template-columns:1fr 1fr 1.2fr auto;gap:12px;align-items:end}
@media(max-width:760px){.ad-form{grid-template-columns:1fr}}
.ad-form label{display:block;font-size:11px;font-weight:600;text-transform:uppercase;letter-spacing:.04em;
  color:var(--muted);margin-bottom:5px}
.ad-form input,.ad-form select{width:100%;border:1.5px solid var(--border);border-radius:9px;padding:9px 11px;
  font-family:inherit;font-size:13px;color:var(--ink);background:#fff;outline:none;transition:border-color .2s}
.ad-form input:focus,.ad-form select:focus{border-color:var(--brand)}
.ad-btn{background:var(--brand-d);color:#fff;border:none;border-radius:9px;padding:10px 18px;font-family:inherit;
  font-size:13px;font-weight:700;cursor:pointer;transition:background .2s;white-space:nowrap}
.ad-btn:hover{background:var(--brand-dk)}
.ad-table-wrap{overflow-x:auto}
.ad-table{width:100%;min-width:980px;border-collapse:collapse;font-size:12.5px}
.ad-table th{text-align:left;font-size:10px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);
  border-bottom:1.5px solid var(--border);padding:9px 12px;background:#FAFCFB;white-space:nowrap}
.ad-table td{white-space:nowrap;padding:11px 12px;border-bottom:1px solid var(--border);vertical-align:middle}
.ad-table tr:last-child td{border-bottom:none}
.ad-table tbody tr:hover td{background:#F9FBFA}
.ad-table tr.ad-expired td{background:#FFFBFB}
.ad-table tr.ad-susp td{background:#F6F7F8;color:#6B7280}
.ad-muted{color:var(--muted);font-size:11.5px}
.ad-bdg{display:inline-block;white-space:nowrap;font-size:10px;font-weight:700;padding:2px 8px;border-radius:99px;
  text-transform:uppercase;letter-spacing:.04em;vertical-align:middle}
.ad-admin{background:#EDE9FE;color:#5B21B6;margin-left:6px}
.ad-exp{background:#FEF2F2;color:#B91C1C;margin-left:6px}
.ad-act{background:#ECFDF5;color:#065F46;margin-left:6px}
.ad-sus{background:#FEE2E2;color:#991B1B;margin-left:6px}
.ad-warn{color:var(--red);font-weight:700}
.ad-ok{color:var(--green);font-weight:700}
.ad-note{font-size:11px;color:#B45309;margin-top:2px}
.ad-prog{display:flex;align-items:center;gap:8px;min-width:130px}
.ad-prog-bg{flex:1;background:#F1F5F4;border-radius:99px;height:5px;overflow:hidden}
.ad-prog-fill{height:100%;border-radius:99px}
.ad-actions{display:flex;gap:6px;flex-wrap:wrap;align-items:center;max-width:380px}
.ad-actions form{display:flex;gap:4px;align-items:center;margin:0}
.ad-actions select{padding:5px 6px;font-size:11.5px;border-radius:7px;border:1px solid var(--border2);
  background:#fff;font-family:inherit;color:var(--ink)}
.ad-sm{padding:6px 10px;font-size:11.5px;border-radius:7px;border:none;cursor:pointer;font-family:inherit;font-weight:700;white-space:nowrap}
.ad-add{background:var(--brand-l);color:var(--brand-d)}.ad-add:hover{background:var(--brand-m)}
.ad-ext{background:var(--accent-vl);color:#92400E}.ad-ext:hover{background:#FDE68A}
.ad-pw{background:#EEF2F7;color:#334155}.ad-pw:hover{background:#E2E8F0}
.ad-sp{background:#EEF2F7;color:#334155}.ad-sp:hover{background:#E2E8F0}
.ad-unsp{background:#ECFDF5;color:#065F46}.ad-unsp:hover{background:#A7F3D0}
.ad-del{background:#FEF2F2;color:#991B1B}.ad-del:hover{background:#FECACA}
</style></head><body>
""" + TOOL_NAV + """

<header class="tk-head">
  <span class="tk-badge" style="background:#EDE9FE;color:#5B21B6">⚙ Admin</span>
  <h1 class="tk-title">Admin <em>Panel</em></h1>
  <p class="tk-sub">Create accounts, add plans, extend validity, reset passwords and manage access.</p>
  <div class="ad-stats">
    <span class="ad-chip"><b>{{ stats.total }}</b> users</span>
    <span class="ad-chip"><b>{{ stats.active }}</b> active paid plans</span>
    <span class="ad-chip {{ 'red' if stats.expired else '' }}"><b>{{ stats.expired }}</b> expired</span>
    <span class="ad-chip {{ 'red' if stats.suspended else '' }}"><b>{{ stats.suspended }}</b> suspended</span>
  </div>
</header>

<div class="ad-wrap">

  {% if msg %}<div class="ad-alert {{ 'ok' if msg.startswith('✓') else 'err' }}">{{ msg }}</div>{% endif %}

  <!-- CREATE USER -->
  <div class="tk-card">
    <div class="tk-card-head"><div><h2>➕ Create new user</h2><p>Paid plans get 90 days validity from today; Free has no expiry.</p></div></div>
    <div class="tk-card-body">
      <form method="POST" action="/admin/create" class="ad-form">
        <div><label>Username</label>
          <input type="text" name="username" placeholder="e.g. rahul_ca" required/></div>
        <div><label>Password</label>
          <input type="password" name="password" placeholder="Min 6 chars" required/></div>
        <div><label>Plan</label>
          <select name="plan">
            <option value="free">Free (2 uploads)</option>
            <option value="starter">Starter (10 uploads · ₹60)</option>
            <option value="standard" selected>Standard (25 uploads · ₹130)</option>
            <option value="pro">Professional (60 uploads · ₹270)</option>
            <option value="firm">Firm (150 uploads · ₹600)</option>
            <option value="ca">CA Firm (500 uploads · ₹1,000)</option>
          </select></div>
        <div><button class="ad-btn" type="submit">Create User</button></div>
      </form>
    </div>
  </div>

  <!-- USERS TABLE -->
  <div class="tk-card">
    <div class="tk-card-head">
      <div><h2>👥 All users ({{ users|length }})</h2>
        <p>Add = new pack + plan change + 90 days (unused uploads carry forward) · +90 days = extend only · Suspend = sign out and block until unsuspended</p></div>
    </div>
    <div class="ad-table-wrap">
      <table class="ad-table">
        <thead><tr>
          <th>ID</th><th>Username</th><th>Plan</th>
          <th>Uploads used</th><th>Remaining</th>
          <th>Valid till</th><th>Joined</th><th>Actions</th>
        </tr></thead>
        <tbody>
        {% for u in users %}
        <tr class="{{ 'ad-susp' if u.suspended else 'ad-expired' if u.expired else '' }}">
          <td class="ad-muted">{{ u.id }}</td>
          <td><strong>{{ u.username }}</strong>{% if u.is_admin %}<span class="ad-bdg ad-admin">Admin</span>{% endif %}{% if u.suspended %}<span class="ad-bdg ad-sus">Suspended</span>{% endif %}</td>
          <td><span class="ad-bdg b-{{ u.plan }}">{{ plan_labels.get(u.plan, u.plan) }}</span></td>
          <td>
            <div class="ad-prog">
              <div class="ad-prog-bg">
                <div class="ad-prog-fill" style="width:{{ u.bar_pct }}%;background:{{ '#EF4444' if u.remaining==0 else '#F59E0B' if u.remaining<=3 else '#10B981' }}"></div>
              </div>
              <span style="font-size:11px;white-space:nowrap">{{ u.uploads_used }} / {{ u.uploads_total }}</span>
            </div>
          </td>
          <td>
            <span class="{{ 'ad-warn' if u.remaining==0 else 'ad-ok' if u.remaining > 5 else '' }}">{{ u.remaining }}</span>
            {% if u.expired and u.unused %}<div class="ad-note">{{ u.unused }} unused — return on recharge</div>{% endif %}
          </td>
          <td>
            {% if u.valid_dmy %}
              <span style="font-size:12px">{{ u.valid_dmy }}</span>
              {% if u.expired %}<span class="ad-bdg ad-exp">Expired</span>{% else %}<span class="ad-bdg ad-act">Active</span>{% endif %}
            {% else %}<span class="ad-muted">No expiry</span>{% endif %}
          </td>
          <td class="ad-muted">{{ u.joined_dmy }}</td>
          <td>
            {% if not u.is_admin %}
            <div class="ad-actions">
              <form method="POST" action="/admin/addplan">
                <input type="hidden" name="uid" value="{{ u.id }}"/>
                <select name="plan" title="Add a pack — the plan changes to the one chosen">
                  {% set cur = u.plan if u.plan != 'free' else 'standard' %}
                  {% for key in ['starter','standard','pro','firm','ca'] %}
                  <option value="{{ key }}" {{ 'selected' if key == cur else '' }}>+{{ plans[key].uploads }} · {{ plans[key].label }}</option>
                  {% endfor %}
                </select>
                <button class="ad-sm ad-add" type="submit">Add</button>
              </form>
              {% if u.valid_dmy %}
              <form method="POST" action="/admin/extend" onsubmit="return confirm('Extend {{ u.username }} by 90 days? Plan and uploads stay the same.')">
                <input type="hidden" name="uid" value="{{ u.id }}"/>
                <button class="ad-sm ad-ext" type="submit">+90 days</button>
              </form>
              {% endif %}
              <form method="POST" action="/admin/resetpw"
                    onsubmit="var p=prompt('New password for {{ u.username }} (min 6 characters):');if(p===null)return false;if(p.length<6){alert('Password must be at least 6 characters.');return false;}this.pw.value=p;return true;">
                <input type="hidden" name="uid" value="{{ u.id }}"/>
                <input type="hidden" name="pw" value=""/>
                <button class="ad-sm ad-pw" type="submit">Reset password</button>
              </form>
              <form method="POST" action="/admin/suspend"
                    onsubmit="return confirm('{{ 'Unsuspend ' ~ u.username ~ '? Access will be restored.' if u.suspended else 'Suspend ' ~ u.username ~ '? They will be signed out and blocked until you unsuspend.' }}')">
                <input type="hidden" name="uid" value="{{ u.id }}"/>
                {% if u.suspended %}
                <button class="ad-sm ad-unsp" type="submit">Unsuspend</button>
                {% else %}
                <button class="ad-sm ad-sp" type="submit">Suspend</button>
                {% endif %}
              </form>
              <form method="POST" action="/admin/delete" onsubmit="return confirm('Remove {{ u.username }}? This deletes the account and its usage history. It cannot be undone.')">
                <input type="hidden" name="uid" value="{{ u.id }}"/>
                <button class="ad-sm ad-del" type="submit">Remove</button>
              </form>
            </div>
            {% else %}
            <span class="ad-muted">—</span>
            {% endif %}
          </td>
        </tr>
        {% endfor %}
        </tbody>
      </table>
    </div>
  </div>

</div>

""" + TOOL_FOOTER + """
</body></html>"""


# Shown to a suspended user on any page (see routes_admin._block_suspended_users)
SUSPENDED_T = """<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Account suspended – CA Toolkit</title>
<style>
""" + BASE_CSS + TOOL_CSS + """
.su-wrap{max-width:560px;margin:56px auto;padding:0 20px}
.su-body{text-align:center;padding:34px 26px 30px}
.su-ico{font-size:36px;margin-bottom:6px}
.su-btns{display:flex;gap:10px;justify-content:center;flex-wrap:wrap;margin-top:20px}
.su-btn{display:inline-flex;align-items:center;gap:6px;padding:10px 18px;border-radius:10px;font-size:13px;
  font-weight:700;text-decoration:none}
.su-wa{background:var(--brand-d);color:#fff}
.su-free{background:var(--brand-l);color:var(--brand-d)}
</style></head><body>
<nav><a href="/" class="logo">CA<span class="logo-dot"></span><span>Toolkit</span></a></nav>
<div class="su-wrap">
  <div class="tk-card"><div class="su-body">
    <div class="su-ico">⏸</div>
    <h1 class="tk-title">Account <em>suspended</em></h1>
    <p class="tk-sub" style="margin:8px auto 0">Your CA Toolkit account has been paused by the administrator, and you have been signed out. Please contact us to restore access. The free calculators still work without signing in.</p>
    <div class="su-btns">
      <a href="https://wa.me/918427651580" target="_blank" class="su-btn su-wa">💬 WhatsApp +91 84276 51580</a>
      <a href="/" class="su-btn su-free">Free calculators →</a>
    </div>
  </div></div>
</div>
""" + TOOL_FOOTER + """
</body></html>"""

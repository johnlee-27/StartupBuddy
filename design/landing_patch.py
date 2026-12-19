"""Turns the landing page design into the live landing page: real sign-up and log-in
(three account types), demo accounts, legal links and the contact email.
Reads the design from ../../venova/project (or design/landing/src) and writes design/landing/."""
import os, re, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'landing', 'src')
OUT = os.path.join(HERE, 'landing')
os.makedirs(SRC, exist_ok=True)
for f in ('Main.dc.html', 'Stage.dc.html'):
    if not os.path.exists(os.path.join(SRC, f)):
        shutil.copy(os.path.join(HERE, '..', '..', 'venova', 'project', f), os.path.join(SRC, f))
shutil.copy(os.path.join(SRC, 'Stage.dc.html'), os.path.join(OUT, 'Stage.dc.html'))
s = open(os.path.join(SRC, 'Main.dc.html')).read()


def rep(old, new, count=None, regex=False):
    global s
    n = len(re.findall(old, s)) if regex else s.count(old)
    if not n or (count is not None and n != count):
        raise SystemExit(f'patch failed ({n} matches): {old[:80]}')
    s = re.sub(old, new, s) if regex else s.replace(old, new)


# ---- form fields get names so the page can read them
rep(r'(Full name<input type="text" autocomplete="name")', r'\1 name="name" required maxlength="80"', 2, True)
rep(r'(Email<input type="email" autocomplete="email")', r'\1 name="email" required maxlength="200"', 4, True)
rep(r'(<input type="password" autocomplete="new-password")', r'\1 name="password" required minlength="8"', 2, True)
rep(r'(<input type="password" autocomplete="current-password")', r'\1 name="password" required', 2, True)
rep(r'(\{\{roleField\}\}<input type="text" placeholder="\{\{rolePlaceholder\}\}")', r'\1 name="org" maxlength="100"', 2, True)
rep(r'<input type="checkbox"( style="[^"]*")?><span>I agree to the <a href="#footer">Terms</a> and <a href="#footer">Privacy Policy</a>',
    r'<input type="checkbox" name="agree" required\1><span>I am 18 or older, and I agree to the <a href="/terms" target="_blank">Terms of Use</a> and <a href="/privacy" target="_blank">Privacy Policy</a>', 2, True)

# ---- the log-in forms also ask which kind of account
m = re.search(r'<div role="group" aria-label="I am joining as" class="vc-roles">.*?</div>', s)
roles_shell = m.group(0).replace('I am joining as', 'I am logging in as')
rep('<sc-if value="{{isLogin}}" hint-placeholder-val="{{false}}"><form onSubmit="{{submit}}" class="vc-form">',
    '<sc-if value="{{isLogin}}" hint-placeholder-val="{{false}}"><form onSubmit="{{submit}}" class="vc-form">' + roles_shell, 1)
m = re.search(r'<div role="group" aria-label="I am joining as">\n<p style="[^"]*">I\'m joining as</p>\n<div style="[^"]*">\n<sc-for list="\{\{rolePills\}\}".*?</sc-for>\n</div>\n</div>', s, re.S)
roles_flat = m.group(0).replace('I am joining as', 'I am logging in as').replace("I'm joining as", "I'm logging in as")
rep('<sc-if value="{{isLogin}}" hint-placeholder-val="{{false}}">\n<form onSubmit="{{submit}}" style="display: flex; flex-direction: column; gap: 16px">\n',
    '<sc-if value="{{isLogin}}" hint-placeholder-val="{{false}}">\n<form onSubmit="{{submit}}" style="display: flex; flex-direction: column; gap: 16px">\n' + roles_flat + '\n', 1)

# ---- forgot password, demo accounts instead of the Google button, real status notes
rep('<a href="#join" style="align-self: center; font-size: 13px; font-weight: 600; color: #2E2315">Forgot password?</a>',
    '<a href="#join" onClick="{{forgot}}" style="align-self: center; font-size: 13px; font-weight: 600; color: #2E2315">Forgot password?</a>', 1)
rep('<a href="#join" style="align-self: flex-end; display: inline-flex; align-items: center; min-height: 44px; font-size: 14px; font-weight: 600">Forgot password?</a>',
    '<a href="#join" onClick="{{forgot}}" style="align-self: flex-end; display: inline-flex; align-items: center; min-height: 44px; font-size: 14px; font-weight: 600">Forgot password?</a>', 1)
DEMO_BTN = 'min-height: 44px; padding: 0 14px; border-radius: 999px; border: 1.5px solid #9C8A6B; background: #FFFDF8; color: #2E2315; font-family: \'Plus Jakarta Sans\', system-ui, sans-serif; font-weight: 600; font-size: 14px; cursor: pointer'
demo_flat = ('<p style="margin: 0 0 10px; font-size: 14px; font-weight: 600">Just looking? Open a demo account</p>'
             '<div style="display: flex; flex-wrap: wrap; gap: 8px">'
             f'<button type="button" onClick="{{{{demoFounder}}}}" style="{DEMO_BTN}">Founder demo</button>'
             f'<button type="button" onClick="{{{{demoInvestor}}}}" style="{DEMO_BTN}">Investor demo</button>'
             f'<button type="button" onClick="{{{{demoHub}}}}" style="{DEMO_BTN}">E-Cell demo</button></div>')
rep(r'<button type="button" onClick="\{\{submit\}\}" style="[^"]*">Continue with Google</button>', demo_flat, 1, True)
rep('<p role="status" style="margin: 16px 0 0; padding: 12px 16px; border-radius: 12px; background: #F3DC85; font-size: 14px; line-height: 1.5">This is a design preview. Accounts open when the pilot launches.</p>',
    '<p role="status" style="margin: 16px 0 0; padding: 12px 16px; border-radius: 12px; background: {{noteBg}}; font-size: 14px; line-height: 1.5">{{note}}</p>', 1)
rep('<p role="status" class="vc-note">This is a design preview. Accounts open when the pilot launches.</p>',
    '<p role="status" class="vc-note" style="background: {{noteBg}}">{{note}}</p>', 1)
demo_shell = ('<p style="margin: 2px 0 0; text-align: center; font-size: 12.5px; color: #6B5A43">Just looking? Try the '
              '<a href="#join" onClick="{{demoFounder}}" style="color: #2E2315; font-weight: 700">founder</a>, '
              '<a href="#join" onClick="{{demoInvestor}}" style="color: #2E2315; font-weight: 700">investor</a> or '
              '<a href="#join" onClick="{{demoHub}}" style="color: #2E2315; font-weight: 700">E-Cell</a> demo.</p>')
rep('<button type="submit" class="vc-press vc-submit">Log in</button></form></sc-if>',
    '<button type="submit" class="vc-press vc-submit">Log in</button>' + demo_shell + '</form></sc-if>', 1)

# ---- signed in already: show the way to the dashboard instead of the forms
signed_shell = ('<sc-if value="{{signedIn}}" hint-placeholder-val="{{false}}"><div class="vc-form" style="text-align: center; padding: 18px 0">'
                '<p style="margin: 0 0 6px; font-family: Fraunces, Georgia, serif; font-weight: 600; font-size: 24px">Welcome back, {{sessionFirst}}.</p>'
                '<p style="margin: 0 0 18px; font-size: 15px; color: #6B5A43">You are logged in.</p>'
                '<a href="{{sessionTo}}" class="vc-press vc-submit" style="display: inline-flex; align-items: center; justify-content: center; text-decoration: none">Open your dashboard</a>'
                '<button type="button" onClick="{{logoutNow}}" style="margin-top: 12px; border: 0; background: transparent; color: #6B5A43; font: inherit; font-size: 13px; text-decoration: underline; cursor: pointer">Log out</button></div></sc-if>')
rep('<div class="vc-a vc-panel vc-formp" style="left: 470px; top: 326px; width: 500px"><div class="vc-tabs">',
    '<div class="vc-a vc-panel vc-formp" style="left: 470px; top: 326px; width: 500px">' + signed_shell + '<sc-if value="{{notSignedIn}}" hint-placeholder-val="{{true}}"><div class="vc-tabs">', 1)
rep('<p role="status" class="vc-note" style="background: {{noteBg}}">{{note}}</p></sc-if></div>',
    '<p role="status" class="vc-note" style="background: {{noteBg}}">{{note}}</p></sc-if></sc-if></div>', 1)
signed_flat = ('<sc-if value="{{signedIn}}" hint-placeholder-val="{{false}}"><div style="text-align: center; padding: 12px 0">'
               '<p style="margin: 0 0 6px; font-family: Fraunces, Georgia, serif; font-weight: 600; font-size: 26px">Welcome back, {{sessionFirst}}.</p>'
               '<p style="margin: 0 0 20px; font-size: 15px; color: #6B5A43">You are logged in.</p>'
               '<a href="{{sessionTo}}" style="display: inline-flex; align-items: center; justify-content: center; min-height: 48px; padding: 0 26px; border-radius: 999px; background: #2E2315; color: #FFFDF8; font-weight: 600; font-size: 15px; text-decoration: none">Open your dashboard</a>'
               '<p style="margin: 14px 0 0"><button type="button" onClick="{{logoutNow}}" style="border: 0; background: transparent; color: #6B5A43; font: inherit; font-size: 13px; text-decoration: underline; cursor: pointer">Log out</button></p></div></sc-if>\n')
m = re.search(r'(<div style="flex: 1 1 420px; max-width: 500px; min-width: 0; background: #FFFDF8; border: 1px solid #EFE6B8;[^"]*">\n)(<div style="display: flex; background: #F6EFE3;.*?</sc-if>\n)(</div>\n</div>\n</section>)', s, re.S)
s = s[:m.start()] + m.group(1) + signed_flat + '<sc-if value="{{notSignedIn}}" hint-placeholder-val="{{true}}">\n' + m.group(2) + '</sc-if>\n' + m.group(3) + s[m.end():]

# ---- header: log in becomes "Dashboard" once signed in
rep('<a href="#join" onClick="{{goLogin}}" class="vn-login" style="align-items: center; min-height: 44px; padding: 0 12px; font-weight: 600; font-size: 15px; text-decoration: none">Log in</a>',
    '<a href="#join" onClick="{{goLogin}}" class="vn-login" style="align-items: center; min-height: 44px; padding: 0 12px; font-weight: 600; font-size: 15px; text-decoration: none">{{loginLabel}}</a>', 1)
rep('<a href="#join" onClick="{{goLoginMenu}}" style="display: flex; align-items: center; min-height: 48px; text-decoration: none">Log in</a>',
    '<a href="#join" onClick="{{goLoginMenu}}" style="display: flex; align-items: center; min-height: 48px; text-decoration: none">{{loginLabel}}</a>', 1)
m = re.search(r'(<a href="#join" onClick="\{\{goSignup\}\}" style="display: inline-flex; align-items: center; min-height: 40px;[^"]*">)Get started(</a>)', s)
s = s[:m.start()] + m.group(1) + '{{startLabel}}' + m.group(2) + s[m.end():]

# ---- footer: contact and legal pages
rep('<span style="display: inline-flex; align-items: center; min-height: 36px">[YOUR CONTACT EMAIL]</span>',
    '<a href="mailto:venova.org@gmail.com" style="display: inline-flex; align-items: center; min-height: 36px; text-decoration: none">venova.org@gmail.com</a>', 1)
rep('<a href="#footer" style="display: inline-flex; align-items: center; min-height: 36px; text-decoration: none">Privacy Policy</a>',
    '<a href="/privacy" style="display: inline-flex; align-items: center; min-height: 36px; text-decoration: none">Privacy Policy</a>', 1)
rep('<a href="#footer" style="display: inline-flex; align-items: center; min-height: 36px; text-decoration: none">Terms of Use</a>',
    '<a href="/terms" style="display: inline-flex; align-items: center; min-height: 36px; text-decoration: none">Terms of Use</a>', 1)

# ---- the sign-up logic
a = s.index('  authVals() {')
b = s.index('  goHero(k) {', a)
s = s[:a] + r'''  authVals() {
    var self = this;
    var st = this.state || {};
    var session = this.props.session || null;
    var tab = st.tab || 'signup';
    var role = st.role || 'founder';
    var ROLES = [
      { id: 'founder', label: 'Founder', field: 'Startup name', ph: 'What your startup is called' },
      { id: 'investor', label: 'Investor', field: 'LinkedIn profile (optional)', ph: 'linkedin.com/in/your-name' },
      { id: 'institution', label: 'E-Cell or incubator', field: 'E-Cell or incubator name', ph: 'For example, the E-Cell at your college' }
    ];
    var cur = ROLES.filter(function (r) { return r.id === role; })[0];
    var say = function (msg, bad) { self.setState({ noteOn: !!msg, note: msg || '', noteBad: !!bad }); };
    var post = function (url, body) {
      return fetch(url, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body || {}) })
        .then(function (r) { return r.json().catch(function () { return {}; }); });
    };
    var go = function (to) { try { window.location.href = to; } catch (e) {} };
    var toDash = function (e) { if (!session) return false; if (e && e.preventDefault) e.preventDefault(); go(session.to); return true; };
    var submit = function (e) {
      if (e && e.preventDefault) e.preventDefault();
      var form = e && e.currentTarget && e.currentTarget.tagName === 'FORM' ? e.currentTarget : (e && e.target && e.target.closest ? e.target.closest('form') : null);
      if (!form || (self.state || {}).busy) return;
      var fd = new FormData(form);
      var t = (self.state || {}).tab || 'signup', r = (self.state || {}).role || 'founder';
      var body = { role: r, email: fd.get('email'), password: fd.get('password') };
      if (t === 'signup') { body.name = fd.get('name'); body.org = fd.get('org'); body.agree = !!fd.get('agree'); if (r === 'founder') { try { body.code = new URLSearchParams(window.location.search).get('code') || ''; } catch (e2) {} } }
      self.setState({ busy: true });
      say(t === 'signup' ? 'Creating your account…' : 'Logging you in…');
      post(t === 'signup' ? '/api/auth/signup' : '/api/auth/login', body).then(function (j) {
        self.setState({ busy: false });
        if (j.ok) { say(t === 'signup' ? 'Welcome to Venova. Opening your dashboard…' : 'Welcome back. Opening your dashboard…'); go(j.to); return; }
        if (j.role) self.setState({ role: j.role === 'hub' ? 'institution' : j.role });
        say(j.error || 'Something went wrong. Please try again.', true);
      }).catch(function () { self.setState({ busy: false }); say('Could not reach Venova. Check your connection and try again.', true); });
    };
    var demo = function (r) {
      return function (e) {
        if (e && e.preventDefault) e.preventDefault();
        say('Opening the ' + (r === 'hub' ? 'E-Cell' : r) + ' demo…');
        post('/api/auth/demo', { role: r }).then(function (j) { if (j.ok) go(j.to); else say(j.error || 'The demo is not available right now.', true); })
          .catch(function () { say('Could not reach Venova. Check your connection and try again.', true); });
      };
    };
    return {
      signedIn: !!session, notSignedIn: !session,
      sessionFirst: session ? String(session.name || '').split(/\s+/)[0] : '', sessionTo: session ? session.to : '/',
      loginLabel: session ? 'Dashboard' : 'Log in', startLabel: session ? 'Open dashboard' : 'Get started',
      logoutNow: function () { post('/api/auth/logout', {}).then(function () { go('/'); }); },
      isSignup: tab === 'signup',
      isLogin: tab === 'login',
      signupPressed: tab === 'signup' ? 'true' : 'false',
      loginPressed: tab === 'login' ? 'true' : 'false',
      signupTabBg: tab === 'signup' ? '#FFFDF8' : 'transparent',
      loginTabBg: tab === 'login' ? '#FFFDF8' : 'transparent',
      showSignup: function () { self.setState({ tab: 'signup', noteOn: false }); },
      showLogin: function () { self.setState({ tab: 'login', noteOn: false }); },
      goSignup: function (e) { if (toDash(e)) return; self.setState({ tab: 'signup', noteOn: false }); },
      goLogin: function (e) { if (toDash(e)) return; self.setState({ tab: 'login', noteOn: false }); },
      goInstitution: function () { self.setState({ tab: 'signup', role: 'institution', noteOn: false }); },
      rolePills: ROLES.map(function (r) {
        var on = r.id === role;
        return { label: r.label, pressed: on ? 'true' : 'false', bg: on ? '#F2A33A' : '#FFFDF8', bd: on ? '#B35A00' : '#D9C7A8', pick: function () { self.setState({ role: r.id, noteOn: false }); } };
      }),
      roleField: cur.field,
      rolePlaceholder: cur.ph,
      noteOn: !!st.noteOn,
      note: st.note || '',
      noteBg: st.noteBad ? '#F6D3C2' : '#F3DC85',
      submit: submit,
      forgot: function (e) { if (e && e.preventDefault) e.preventDefault(); say('Write to venova.org@gmail.com from the email on your account, and we will help you reset your password.'); },
      demoFounder: demo('founder'), demoInvestor: demo('investor'), demoHub: demo('hub')
    };
  }
''' + s[b:]
rep("      goLoginMenu: function () { self.setState({ menuOpen: false, tab: 'login', noteOn: false }); }",
    "      goLoginMenu: function (e) { var ss = self.props.session; if (ss) { if (e && e.preventDefault) e.preventDefault(); window.location.href = ss.to; return; } self.setState({ menuOpen: false, tab: 'login', noteOn: false }); }", 1)
exec(open(os.path.join(HERE, 'landing_mobile.py')).read())  # the phone version of the shell journey
open(os.path.join(OUT, 'Main.dc.html'), 'w').write(s)
print('landing patched', len(s))

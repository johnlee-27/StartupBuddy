"""Phone version of the shell journey. Run by landing_patch.py on the patched landing page.

On phones (and portrait tablets) the camera turns a quarter so each chamber stands upright,
and every chamber gets a phone layout with the same content and controls (class vc-m).
Sign-up and log-in open in a full-screen sheet, so the keyboard cannot scroll the journey.
Uses `s` and `rep` from landing_patch.py."""

# ---------------------------------------------------------------- styles
CSS = r'''
.vc-m{display:none;position:absolute;left:0;top:0;z-index:0;box-sizing:border-box;flex-direction:column;align-items:stretch;justify-content:center;gap:12px;padding:4px 2px;color:#2E2315;font-family:'Plus Jakarta Sans',system-ui,sans-serif;text-align:center;pointer-events:none}
[data-ph="1"] .vc-ch>*:not(.vc-m){display:none !important}
[data-ph="1"] .vc-m{display:flex}
.vc-ch[data-on]>.vc-m{pointer-events:auto}
.vm-veil{position:absolute;inset:-34px -26px;z-index:-1;border-radius:40px;background:radial-gradient(ellipse 72% 62% at 50% 50%,rgba(255,253,248,.9) 0%,rgba(255,253,248,.72) 58%,rgba(255,253,248,0) 100%);pointer-events:none}
.vm-eb{margin:0;font-size:11.5px;font-weight:700;letter-spacing:.2em;text-transform:uppercase;color:#B35A00}
.vm-h{margin:0;font-family:Fraunces,Georgia,serif;font-weight:600;font-size:27px;line-height:1.1;letter-spacing:-.02em;text-wrap:balance}
.vm-sub{margin:0;font-size:14px;line-height:1.5;color:#6B5A43;text-wrap:balance}
.vm-head{display:flex;flex-direction:column;gap:8px}
.vm-stack{display:flex;flex-direction:column;gap:10px}
.vm-card{display:flex;gap:12px;align-items:flex-start;text-align:left;padding:12px 14px;border-radius:18px;background:rgba(255,253,248,.78);border:1px solid rgba(201,164,114,.45)}
.vm-card:focus-visible{outline:2px solid #F2A33A;outline-offset:2px}
.vm-t{margin:0 0 4px;font-size:15.5px;font-weight:700;transition:color .2s}
.vm-card:hover .vm-t,.vm-card:active .vm-t{color:#B35A00}
.vm-list{margin:0;padding:0 0 0 16px;font-size:13px;line-height:1.45;color:#6B5A43}
.vm-list li+li{margin-top:2px}
.vm-seg2{display:grid;grid-template-columns:1fr 1fr;gap:4px;padding:4px;border-radius:999px;background:rgba(239,224,194,.9)}
.vm-seg2 button{min-height:36px;border:0;border-radius:999px;background:transparent;color:#2E2315;font-family:inherit;font-weight:600;font-size:13.5px;cursor:pointer}
.vm-seg2 button[aria-pressed="true"]{background:#FFFDF8;box-shadow:0 4px 10px -6px rgba(107,90,67,.6)}
.vm-invs{display:flex;gap:6px;overflow-x:auto;padding:2px 2px 4px;scrollbar-width:none}
.vm-invs::-webkit-scrollbar{display:none}
.vm-inv{flex:1 0 auto;min-width:58px;display:flex;flex-direction:column;align-items:center;gap:1px;padding:6px 8px;border-radius:14px;border:1.5px solid;font-family:inherit;color:#2E2315;cursor:pointer}
.vm-inv b{font-family:Fraunces,Georgia,serif;font-weight:600;font-size:17px;line-height:1.1}
.vm-inv span{font-size:11px;font-weight:600;white-space:nowrap;max-width:84px;overflow:hidden;text-overflow:ellipsis}
.vm-ring{display:flex;align-items:center;gap:14px;text-align:left}
.vm-ringsvg{position:relative;flex-shrink:0;width:136px;height:136px}
.vm-ringsvg svg{display:block;width:100%;height:100%}
.vm-ringc{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;pointer-events:none}
.vm-ringc b{font-family:Fraunces,Georgia,serif;font-weight:600;font-size:38px;line-height:1}
.vm-legend{display:flex;flex-wrap:wrap;justify-content:center;gap:4px}
.vm-panel{padding:14px 16px;border-radius:22px;background:rgba(255,253,248,.82);border:1px solid rgba(201,164,114,.45);box-shadow:0 20px 40px -32px rgba(107,90,67,.6);text-align:left}
.vm-steps{margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:8px}
.vm-stepb{width:100%;display:flex;align-items:flex-start;gap:12px;padding:10px 12px;border-radius:18px;border:1.5px solid rgba(201,164,114,.45);background:rgba(255,253,248,.72);font-family:inherit;color:#2E2315;text-align:left;cursor:pointer;transition:border-color .2s,background-color .2s}
.vm-stepb[aria-pressed="true"]{border-color:#F2A33A;background:#FFF3C4}
.vm-stepb b{display:block;font-size:15px;line-height:1.3}
.vm-stepb span.vm-stepd{display:block;margin-top:3px;font-size:13px;line-height:1.45;color:#6B5A43;transition:opacity .3s}
.vm-qs{display:grid;grid-template-columns:1fr 1fr;gap:6px}
.vm-q{display:flex;align-items:flex-start;gap:8px;min-height:58px;padding:8px 10px;border-radius:14px;border:1.5px solid;font-family:inherit;text-align:left;color:#2E2315;cursor:pointer;transition:background-color .2s,border-color .2s}
.vm-q .vc-qn{font-size:14px}
.vm-q .vm-qt{font-weight:600;font-size:12.5px;line-height:1.3}
.vm-ans{padding:14px 16px;border-radius:18px;background:rgba(255,253,248,.82);border:1px solid rgba(201,164,114,.45);text-align:left}
.vm-body{margin:0;font-size:14px;line-height:1.6;color:#6B5A43;text-align:left}
.vm-vals{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}
.vm-val{padding:10px 6px;border-radius:16px;background:rgba(255,253,248,.72);border:1px solid rgba(201,164,114,.35)}
.vm-val h3{margin:6px 0 3px;font-size:12.5px;font-weight:700;line-height:1.3}
.vm-val p{margin:0;font-size:11px;line-height:1.4;color:#6B5A43}
.vm-ticks{margin:0;padding:0;list-style:none;display:flex;flex-direction:column;align-items:center;gap:6px}
.vm-ghost{min-height:46px;border-radius:999px;border:1.5px solid #2E2315;background:transparent;color:#2E2315;font-family:inherit;font-weight:600;font-size:14.5px;cursor:pointer}
.vm-col{display:flex;flex-direction:column;gap:10px}
.vm-sheet{position:fixed;inset:0;z-index:60;display:flex;flex-direction:column;background:#FFFDF8;color:#2E2315;font-family:'Plus Jakarta Sans',system-ui,sans-serif;overflow-y:auto;overscroll-behavior:contain;-webkit-overflow-scrolling:touch}
.vm-sheethead{position:sticky;top:0;z-index:1;display:flex;align-items:center;justify-content:space-between;gap:12px;padding:calc(10px + env(safe-area-inset-top)) 16px 10px;background:rgba(255,253,248,.96);border-bottom:1px solid #EFE6B8}
.vm-x{width:44px;height:44px;border-radius:12px;border:1.5px solid #D9C7A8;background:#FFFDF8;color:#2E2315;font-size:22px;line-height:1;cursor:pointer}
.vm-sheetbody{width:100%;max-width:480px;margin:0 auto;box-sizing:border-box;padding:22px 18px calc(28px + env(safe-area-inset-bottom))}
.vm-sheet .vc-grid2{grid-template-columns:1fr}
.vm-sheet .vc-inp{min-height:48px;font-size:16px}
.vm-sheet .vc-fl{font-size:13.5px}
.vm-sheet .vc-roles{flex-wrap:wrap}
.vm-sheet .vc-role{min-height:40px;font-size:14px}
.vm-sheet .vc-tab{min-height:44px;font-size:15px}
.vm-sheet .vc-submit{min-height:50px;font-size:16px}
.vm-sheet .vc-agree{font-size:13px}
.vm-sheet .vc-agree input{width:20px;height:20px}
@media (prefers-reduced-motion: reduce){.vm-stepb,.vm-q{transition:none}}
@media (hover: none){.vc-dot::after{display:none}}
'''
rep('</style>\n</helmet>', CSS.strip() + '\n</style>\n</helmet>', count=1)

# the chamber rail sits above the browser's own bottom bar on phones
rep('.vc-nav{position:absolute;left:50%;bottom:20px;', '.vc-nav{position:absolute;left:50%;bottom:20px;bottom:max(16px, calc(16px + 100lvh - 100svh));', count=1)
rep('<div ref="{{layerRef}}" onMouseMove="{{shellMove}}"', '<div ref="{{layerRef}}" data-ph="{{phFlag}}" onMouseMove="{{shellMove}}"', count=1)

# ---------------------------------------------------------------- phone layouts for the six chambers
def m(inner):
    return '<div class="vc-m" style="width: {{mW}}px; height: {{mH}}px"><span class="vm-veil" aria-hidden="true"></span>' + inner + '</div>'


def head(eb, h, sub=''):
    return ('<div class="vm-head"><p class="vm-eb">' + eb + '</p><h2 class="vm-h">' + h + '</h2>' +
            ('<p class="vm-sub">' + sub + '</p>' if sub else '') + '</div>')


PEARL = lambda size, extra='': f'<span class="vc-pl{extra}" aria-hidden="true" style="width: {size}px; height: {size}px; flex-shrink: 0"></span>'
TICK = '<span class="vc-pl vc-tick" aria-hidden="true"><svg width="10" height="10" viewBox="0 0 20 20" fill="none" stroke="#2E2315" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 10.5 8 14.5 16 6"></path></svg></span>'


def who_card(title, items):
    lis = ''.join('<li>' + x + '</li>' for x in items)
    return (f'<div class="vm-card" tabindex="0" style="margin-top: 0">{PEARL(30)}<div style="min-width: 0">'
            f'<h3 class="vm-t">{title}</h3><ul class="vm-list">{lis}</ul></div></div>')


M_WHO = m(head("01 · Who it's for", 'Built for every side of a first cheque', 'Founders, investors and the institutions that back them each get something different from a match.') +
          '<div class="vm-stack">' +
          who_card('Founders', ['Investors for your stage and sector', 'A readiness score with what to fix', "Honest reasons when it's not a fit"]) +
          who_card('Investors', ['Fewer requests, each with a note', 'Founders verified by their E-Cell', 'The match reasons on every request']) +
          who_card('E-Cells and incubators', ['Verify startups, invite your investors', 'Requests and meetings in one place', 'Demo days without spreadsheets']) +
          '</div>')

# the desktop "Your startup" controls are already 340px wide: reuse them on the phone
i0 = s.index('<div class="vc-a vc-panel" style="left: 130px; top: 284px; width: 340px"><p class="vc-ptitle">Your startup</p>')
i1 = s.index('<div class="vc-a vc-panel" style="left: 970px; top: 284px; width: 340px">')
startup_panel = s[i0:i1].strip()
assert startup_panel.endswith('</div>')
startup_inner = startup_panel[len('<div class="vc-a vc-panel" style="left: 130px; top: 284px; width: 340px"><p class="vc-ptitle">Your startup</p>'):-len('</div>')]

RING = ('<svg viewBox="578 319 284 284" aria-hidden="false"><sc-for list="{{ring}}" as="z" hint-placeholder-count="5">'
        '<path d="{{z.d}}" fill="none" stroke="#2E2315" stroke-width="27" stroke-opacity="{{z.on}}" style="pointer-events: none; transition: stroke-opacity .2s"></path>'
        '<path d="{{z.d}}" fill="none" stroke="#EFE0C2" stroke-width="22" style="pointer-events: none"></path>'
        '<path d="{{z.d}}" fill="none" stroke="{{z.color}}" stroke-width="22" pathLength="100" stroke-dasharray="{{z.dash}}" style="pointer-events: none; transition: stroke-dasharray .5s cubic-bezier(.3,1.3,.5,1)"></path>'
        '<path d="{{z.d}}" fill="none" stroke="transparent" stroke-width="44" onClick="{{z.pick}}" style="cursor: pointer"><title>{{z.short}}</title></path></sc-for></svg>')
M_DEMO = m(head('02 · Try a match', 'Tweak your startup. Watch the scores move.') +
           '<div class="vm-seg2" role="group" aria-label="Show"><button type="button" aria-pressed="{{mScoreP}}" onClick="{{mShowScore}}">The scores</button><button type="button" aria-pressed="{{mStartP}}" onClick="{{mShowStart}}">Your startup</button></div>'
           '<sc-if value="{{mScore}}" hint-placeholder-val="{{true}}"><div class="vm-col">'
           '<div class="vm-invs" role="group" aria-label="Sample investors"><sc-for list="{{mInvs}}" as="v" hint-placeholder-count="5"><button type="button" class="vc-press vm-inv" aria-pressed="{{v.pressed}}" onClick="{{v.pick}}" style="border-color: {{v.bd}}; background: {{v.bg}}"><b style="color: {{v.scoreC}}">{{v.score}}</b><span>{{v.short}}</span></button></sc-for></div>'
           '<div class="vm-ring"><div class="vm-ringsvg">' + RING + '<div class="vm-ringc"><b style="color: {{sel.scoreC}}">{{sel.score}}</b><span class="vc-chip" style="margin-top: 6px; background: {{sel.chipBg}}">{{sel.status}}</span></div></div>'
           '<div style="min-width: 0; flex: 1"><p style="margin: 0; font-family: Fraunces, Georgia, serif; font-weight: 600; font-size: 18px; line-height: 1.2">{{sel.name}}</p><p style="margin: 4px 0 0; font-size: 12.5px; line-height: 1.45; color: #6B5A43">{{sel.line}}</p></div></div>'
           '<div class="vm-legend"><sc-for list="{{ring}}" as="z" hint-placeholder-count="5"><button type="button" class="vc-press vc-leg" aria-pressed="{{z.pressed}}" onClick="{{z.pick}}"><span class="vc-legdot" style="background: {{z.color}}"></span>{{z.short}} <span style="color: #6B5A43; font-weight: 500">{{z.pts}}</span></button></sc-for></div>'
           '<p role="status" style="margin: 0; font-size: 13px; line-height: 1.5; color: #4A3B26"><strong>{{focus.title}}</strong> · {{focus.text}}</p>'
           '<button type="button" class="vc-press vc-send" onClick="{{sendRequest}}" disabled="{{reqDisabled}}" style="margin-top: 0; background: {{reqBg}}">{{reqLabel}}</button>'
           '</div></sc-if>'
           '<sc-if value="{{mStart}}" hint-placeholder-val="{{false}}"><div class="vm-panel">' + startup_inner +
           '<p role="status" style="margin: 12px 0 0; padding-top: 10px; border-top: 1px solid rgba(201,164,114,.4); font-size: 13px; text-align: center"><strong>{{sel.name}}</strong> scores <strong style="color: {{sel.scoreC}}">{{sel.score}}</strong> · {{sel.status}}</p></div></sc-if>')

M_PILOT = m(head('03 · For institutions', 'Bring Venova to your E-Cell', 'Free for one semester. We set up your startups; you invite the investors who already come to your pitch nights.') +
            '<ol class="vm-steps"><sc-for list="{{pSteps}}" as="q" hint-placeholder-count="3"><li><button type="button" class="vc-press vm-stepb" aria-pressed="{{q.pressed}}" onClick="{{q.pick}}">'
            '<span class="vc-pl vc-num" style="width: 44px; height: 44px; flex-shrink: 0; font-size: 16px; box-shadow: {{q.glow}}">{{q.n}}</span>'
            '<span style="min-width: 0"><b style="color: {{q.tc}}">{{q.t}}</b><span class="vm-stepd" style="opacity: {{q.dO}}">{{q.d}}</span></span></button></li></sc-for></ol>'
            '<div><a href="#join" onClick="{{goInstitution}}" class="vc-cta">Join the pilot <span aria-hidden="true">→</span></a><p style="margin: 10px 0 0; font-size: 13px; color: #6B5A43">No card needed.</p></div>')

M_FAQ = m(head('04 · Questions', 'Questions, answered', 'Tap a question. Its answer opens below.') +
          '<div class="vm-qs"><sc-for list="{{faqs}}" as="q" hint-placeholder-count="6"><button type="button" class="vc-press vm-q" aria-pressed="{{q.pressed}}" onClick="{{q.pick}}" style="border-color: {{q.bd}}; background: {{q.bg}}"><span class="vc-qn" style="color: {{q.nc}}">{{q.n}}</span><span class="vm-qt">{{q.q}}</span></button></sc-for></div>'
          '<div class="vm-ans" role="status"><p style="margin: 0; font-family: Fraunces, Georgia, serif; font-weight: 600; font-size: 18px; line-height: 1.25">{{faqA.q}}</p><p style="margin: 8px 0 0; font-size: 14px; line-height: 1.6; color: #4A3B26">{{faqA.a}}</p></div>')

VAL = lambda t, d: f'<div class="vm-val">{PEARL(14)}<h3>{t}</h3><p>{d}</p></div>'
M_ABOUT = m(head('05 · About Venova', 'Started at a hackathon. Built for the founders around us.') +
            '<div class="vm-seg2" role="group" aria-label="Show"><button type="button" aria-pressed="{{mStoryP}}" onClick="{{mShowStory}}">Our story</button><button type="button" aria-pressed="{{mNameP}}" onClick="{{mShowName}}">Why “Venova”</button></div>'
            '<sc-if value="{{mStory}}" hint-placeholder-val="{{true}}"><div class="vm-panel vm-col"><p class="vm-body">Venova began as our entry to <strong style="color: #2E2315">Hackatopia 2K26</strong>, a 24-hour national-level hackathon, where it was shortlisted in the online round. We kept building it for the founders, investors and E-Cells around us, starting in Mumbai.</p>'
            '<p class="vm-body">Investor lists are easy to find. Knowing which investors fit your startup, and why the others keep saying no, is not. That gap is the whole product.</p></div></sc-if>'
            '<sc-if value="{{mName}}" hint-placeholder-val="{{false}}"><div class="vm-panel vm-col"><div style="display: flex; align-items: center; gap: 14px">' + PEARL(44, ' vc-nova') +
            '<p style="margin: 0; font-family: Fraunces, Georgia, serif; font-weight: 600; font-size: 26px; line-height: 1.05; letter-spacing: -0.02em">Venture <span style="color: #E9800E">+</span> nova</p></div>'
            '<p class="vm-body">In astronomy, a nova is a star that suddenly flares many times brighter than before. We named Venova after that moment: when a new venture finally gets seen by the right people.</p></div></sc-if>'
            '<div class="vm-vals">' + VAL('Every match is explained', 'The score, the reasons, the one fix.') + VAL('Fewer, better requests', 'Three a week, each with a note.') + VAL('Never a cut of your raise', 'No fees on capital, ever.') + '</div>')

M_JOIN = m(head('06 · Get started', 'Your first match is one profile away.', 'Pilot institutions verify their members, so everyone you meet is who they say they are.') +
           '<ul class="vm-ticks">' + ''.join(f'<li class="vc-ckitem">{TICK}{t}</li>' for t in ('Free for founders and investors', 'Your deck stays private', 'Never a cut of your raise')) + '</ul>'
           '<div class="vm-panel">'
           '<sc-if value="{{signedIn}}" hint-placeholder-val="{{false}}"><div class="vm-col" style="text-align: center"><p style="margin: 0; font-family: Fraunces, Georgia, serif; font-weight: 600; font-size: 22px">Welcome back, {{sessionFirst}}.</p><p style="margin: 0; font-size: 14px; color: #6B5A43">You are logged in.</p>'
           '<a href="{{sessionTo}}" class="vc-press vc-submit" style="display: inline-flex; align-items: center; justify-content: center; text-decoration: none">Open your dashboard</a>'
           '<button type="button" onClick="{{logoutNow}}" style="min-height: 40px; border: 0; background: transparent; color: #6B5A43; font: inherit; font-size: 13px; text-decoration: underline; cursor: pointer">Log out</button></div></sc-if>'
           '<sc-if value="{{notSignedIn}}" hint-placeholder-val="{{true}}"><div class="vm-col">'
           '<p class="vc-lab" style="margin: 0; text-align: center">I am joining as</p>'
           '<div role="group" aria-label="I am joining as" class="vc-roles" style="flex-wrap: wrap"><sc-for list="{{rolePills}}" as="o" hint-placeholder-count="3"><button type="button" aria-pressed="{{o.pressed}}" onClick="{{o.pick}}" class="vc-role" style="min-height: 40px; border-color: {{o.bd}}; background: {{o.bg}}">{{o.label}}</button></sc-for></div>'
           '<button type="button" class="vc-press vc-submit" onClick="{{openSignupSheet}}" style="min-height: 48px; font-size: 15px">Create your account</button>'
           '<button type="button" class="vc-press vm-ghost" onClick="{{openLoginSheet}}">I already have an account</button>'
           '<p style="margin: 0; text-align: center; font-size: 12.5px; line-height: 1.5; color: #6B5A43">Just looking? Try the <a href="#join" onClick="{{demoFounder}}" style="color: #2E2315; font-weight: 700">founder</a>, <a href="#join" onClick="{{demoInvestor}}" style="color: #2E2315; font-weight: 700">investor</a> or <a href="#join" onClick="{{demoHub}}" style="color: #2E2315; font-weight: 700">E-Cell</a> demo.</p>'
           '<sc-if value="{{noteOn}}" hint-placeholder-val="{{false}}"><p role="status" class="vc-note" style="margin: 0; background: {{noteBg}}">{{note}}</p></sc-if>'
           '</div></sc-if></div>')

for ch_id, k, label, markup in (('who', 0, "Who it's for", M_WHO), ('demo', 1, 'Try a match', M_DEMO), ('pilot', 2, 'For institutions', M_PILOT),
                                ('faq', 3, 'Questions', M_FAQ), ('about', 4, 'About Venova', M_ABOUT), ('join', 5, 'Get started', M_JOIN)):
    tag = f'<div class="vc-ch" id="{ch_id}" data-k="{k}" role="region" aria-label="{label}">'
    rep(tag, tag + '\n' + markup, count=1)

# ---------------------------------------------------------------- the sign-up / log-in sheet (outside the moving layer)
j0 = s.index('<div class="vc-a vc-panel vc-formp" style="left: 470px; top: 326px; width: 500px">')
j1 = s.index('</sc-if></div>\n</div>\n</sc-if>', j0)
join_inner = s[j0 + len('<div class="vc-a vc-panel vc-formp" style="left: 470px; top: 326px; width: 500px">'):j1 + len('</sc-if>')]
SHEET = ('<sc-if value="{{sheetOn}}" hint-placeholder-val="{{false}}">\n'
         '<div class="vm-sheet" role="dialog" aria-modal="true" aria-label="{{sheetTitle}}" onKeyDown="{{sheetKey}}">'
         '<div class="vm-sheethead"><span style="display: flex; align-items: center; gap: 10px"><span aria-hidden="true" style="width: 22px; height: 22px; border-radius: 50%; background: radial-gradient(circle at 36% 34%, #F6C453 0%, #E9800E 70%); box-shadow: 0 0 0 4px #F3DC85"></span>'
         '<span style="font-family: Fraunces, Georgia, serif; font-weight: 600; font-size: 22px; letter-spacing: -0.02em">Venova</span></span>'
         '<button type="button" class="vm-x" aria-label="Close" onClick="{{closeSheet}}">×</button></div>'
         '<div class="vm-sheetbody"><p class="vm-eb" style="text-align: center">06 · Get started</p>'
         '<h2 class="vm-h" style="margin: 8px 0 18px; text-align: center">{{sheetTitle}}</h2>' + join_inner + '</div></div>\n</sc-if>\n')
rep('</footer>\n', '</footer>\n' + SHEET, count=1)

# ---------------------------------------------------------------- logic
# measure: phone mode, steady heights while the browser bars slide
rep('''    var vw = window.innerWidth, vh = window.innerHeight;
    var calm = !!(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches);
    var on = vw >= 760 && vh >= 520 && vh <= 1600 && !calm;
    if (on !== !!st.shellOn) upd.shellOn = on;''', '''    var vw = window.innerWidth, vh = window.innerHeight;
    var calm = !!(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches);
    // phones and portrait tablets: the chambers turn upright and use phone layouts
    var ph = vw < 760 || (vw < 1100 && vw < vh * 0.75);
    var svh = vh;
    if (ph) {
      var heroEl = el.querySelector('.vn-hero');
      var lvh = heroEl ? heroEl.offsetHeight : 0;
      if (lvh > 0 && lvh < 980) vh = lvh;
      if (!this._probe && document.body) {
        var pb = document.createElement('div');
        pb.setAttribute('aria-hidden', 'true');
        pb.style.cssText = 'position:fixed;left:0;top:0;width:0;height:100vh;height:100svh;visibility:hidden;pointer-events:none';
        document.body.appendChild(pb);
        this._probe = pb;
      }
      svh = Math.min(vh, (this._probe && this._probe.offsetHeight) || vh);
    }
    this._vh = vh;
    var on = !calm && (ph ? (vw >= 300 && svh >= 500) : (vw >= 760 && vh >= 520 && vh <= 1600));
    if (on !== !!st.shellOn) upd.shellOn = on;
    if (ph !== !!st.ph) upd.ph = ph;
    if (ph) {
      var mW = Math.max(296, Math.min(520, vw - 24)), mH = Math.max(500, Math.min(860, svh - 84 - 72));
      if (mW !== st.mW || mH !== st.mH || svh !== st.svh) { upd.mW = mW; upd.mH = mH; upd.svh = svh; }
    }''', count=1)

# camera: fit the upright chamber to the phone, turn it a quarter
rep('''    var sd = Math.min(1.2, H / 800, Math.max(W / 1440, W / 1200));
    var V = sd * KD;
    var Ac = [W / 2, H / 2];''', '''    var sd = Math.min(1.2, H / 800, Math.max(W / 1440, W / 1200));
    var V = sd * KD;
    var Ac = [W / 2, H / 2];
    var PH = !!st.ph && !!st.mW, mW = st.mW || 360, mH = st.mH || 640, svh = st.svh || H, fM = 1;
    if (PH) {
      fM = Math.min(1240 / mH, 600 / mW);
      var sM = Math.min(1, (W - 16) / mW, (svh - 84 - 70) / mH);
      sd = sM / fM; V = sd * KD;
      Ac = [W / 2, 84 + mH * sM / 2];
    }''', count=1)
rep('    var base = { sd: sd, KD: KD, T0: T0, RX: RX, W: W, H: H, ki: ki };',
    '    var base = { sd: sd, KD: KD, T0: T0, RX: RX, W: W, H: H, ki: ki, ph: PH, fM: fM, mW: mW, mH: mH };', count=1)
rep('rho: -90 * kap + RX, tgt: [tg[0] * w, tg[1] * w]', 'rho: -90 * kap + RX + (PH ? 90 * w : 0), tgt: [tg[0] * w, tg[1] * w]', count=1)
rep('rho: -90 * k2 + RX, tgt: ss(k2)', 'rho: -90 * k2 + RX + (PH ? 90 : 0), tgt: ss(k2)', count=1)
rep('rho: -90 * last + RX * (1 - e2),', 'rho: -90 * last + RX * (1 - e2) + (PH ? 90 * (1 - e2) : 0),', count=1)
rep('''      var N = mul(M, mul([ca, sa, -sa, ca, 0, 0], Dm));''', '''      var N = mul(M, mul([ca, sa, -sa, ca, 0, 0], Dm));
      if (cam.ph) N = mul(N, [0, -cam.fM, cam.fM, 0, 720 - cam.fM * cam.mH / 2, 400 + cam.fM * cam.mW / 2]);''', count=1)
rep('    var dpr = Math.min(2, window.devicePixelRatio || 1);', '    var dpr = Math.min(cam.ph ? 1.5 : 2, window.devicePixelRatio || 1);', count=1)
rep('''    var vh = window.innerHeight;
    var heroLen = 5200 - Math.min(vh, 980);
    var u = T.intro''', '''    var vh = this._vh || window.innerHeight;
    var heroLen = 5200 - Math.min(vh, 980);
    var u = T.intro''', count=1)
rep('    var heroLen = 5200 - Math.min(window.innerHeight, 980);', '    var heroLen = 5200 - Math.min(this._vh || window.innerHeight, 980);', count=1)
rep("      var overUi = t && t.closest && t.closest('.vc-ch[data-on] .vc-a, .vc-ch[data-on] button, .vc-ch[data-on] a, .vc-nav');",
    "      var overUi = t && t.closest && t.closest('.vc-ch[data-on] .vc-a, .vc-ch[data-on] .vc-m, .vc-ch[data-on] button, .vc-ch[data-on] a, .vc-nav');", count=1)
rep("    out.shellClick = function () { var k = self._hov; if (k >= 0) { self.setHover(-1); self.goChamber(k); } };", '''    out.shellClick = function (e) {
      var k = self._hov;
      // a tap has no hover first: find the chamber under the finger
      if (k < 0 && e && e.clientX != null && self._layer) {
        var t = e.target;
        if (!(t && t.closest && t.closest('.vc-ch[data-on] .vc-a, .vc-ch[data-on] .vc-m, .vc-ch[data-on] button, .vc-ch[data-on] a, .vc-nav'))) {
          var b = self._layer.getBoundingClientRect();
          k = self.hitChamber(e.clientX - b.left, e.clientY - b.top);
        }
      }
      if (k >= 0) { self.setHover(-1); self.goChamber(k); }
    };''', count=1)
rep('''  componentWillUnmount() {''', '''  componentWillUnmount() {
    if (this._probe && this._probe.parentNode) this._probe.parentNode.removeChild(this._probe);
    if ((this.state || {}).sheet) this.unlockScroll();''', count=1)

# phone values: layouts, tabs inside chambers, the sheet
rep('''    out.shStarsO = 1;''', '''    out.shStarsO = 1;
    out.phFlag = st.ph ? '1' : '0';
    out.mW = st.mW || 360; out.mH = st.mH || 640;
    var mt = st.mtab || 'score', ma = st.mabout || 'story';
    out.mScore = mt === 'score'; out.mStart = mt === 'start';
    out.mScoreP = mt === 'score' ? 'true' : 'false'; out.mStartP = mt === 'start' ? 'true' : 'false';
    out.mShowScore = function () { self.setState({ mtab: 'score' }); };
    out.mShowStart = function () { self.setState({ mtab: 'start' }); };
    out.mStory = ma === 'story'; out.mName = ma === 'name';
    out.mStoryP = ma === 'story' ? 'true' : 'false'; out.mNameP = ma === 'name' ? 'true' : 'false';
    out.mShowStory = function () { self.setState({ mabout: 'story' }); };
    out.mShowName = function () { self.setState({ mabout: 'name' }); };
    out.sheetOn = !!st.sheet;
    out.sheetTitle = (st.tab || 'signup') === 'login' ? 'Welcome back' : 'Create your account';
    out.openSignupSheet = function () { self.openSheet('signup'); };
    out.openLoginSheet = function () { self.openSheet('login'); };
    out.closeSheet = function () { self.closeSheet(); };
    out.sheetKey = function (e) { if (e.key === 'Escape') self.closeSheet(); };''', count=1)
rep('''    out.investors2 = dv.investors.map(function (v, i) {''', '''    out.mInvs = dv.investors.map(function (v) {
      var y = v.pressed === 'true';
      return Object.assign({}, v, { short: String(v.name).split(',')[0], bd: y ? '#F2A33A' : 'rgba(217,199,168,0.75)', bg: y ? '#FFF3C4' : 'rgba(255,253,248,0.85)' });
    });
    out.investors2 = dv.investors.map(function (v, i) {''', count=1)

# the header, hero, outro and pilot buttons open the sheet on phones
rep("      goSignup: function (e) { if (toDash(e)) return; self.setState({ tab: 'signup', noteOn: false }); },",
    "      goSignup: function (e) { if (toDash(e)) return; if ((self.state || {}).ph && (self.state || {}).shellOn) { if (e && e.preventDefault) e.preventDefault(); self.openSheet('signup'); return; } self.setState({ tab: 'signup', noteOn: false }); },", count=1)
rep("      goLogin: function (e) { if (toDash(e)) return; self.setState({ tab: 'login', noteOn: false }); },",
    "      goLogin: function (e) { if (toDash(e)) return; if ((self.state || {}).ph && (self.state || {}).shellOn) { if (e && e.preventDefault) e.preventDefault(); self.openSheet('login'); return; } self.setState({ tab: 'login', noteOn: false }); },", count=1)
rep("      goInstitution: function () { self.setState({ tab: 'signup', role: 'institution', noteOn: false }); },",
    "      goInstitution: function (e) { if ((self.state || {}).ph && (self.state || {}).shellOn) { if (e && e.preventDefault) e.preventDefault(); self.setState({ role: 'institution' }); self.openSheet('signup'); return; } self.setState({ tab: 'signup', role: 'institution', noteOn: false }); },", count=1)
rep("self.setState({ menuOpen: false, tab: 'login', noteOn: false }); }",
    "if ((self.state || {}).ph && (self.state || {}).shellOn) { if (e && e.preventDefault) e.preventDefault(); self.openSheet('login'); return; } self.setState({ menuOpen: false, tab: 'login', noteOn: false }); }", count=1)
rep('''  goHero(k) {''', '''  openSheet(tab) {
    if (!(this.state || {}).sheet) {
      var y = window.scrollY || window.pageYOffset || 0;
      this._sheetY = y;
      var b = document.body.style;
      b.position = 'fixed'; b.top = (-y) + 'px'; b.left = '0'; b.right = '0'; b.width = '100%';
      document.documentElement.style.overflow = 'hidden';
    }
    this.setState({ sheet: true, tab: tab || (this.state || {}).tab || 'signup', noteOn: false, menuOpen: false });
    var self = this;
    setTimeout(function () { var x = document.querySelector('.vm-sheet .vm-x'); if (x) x.focus(); }, 60);
  }
  unlockScroll() {
    var b = document.body.style;
    b.position = ''; b.top = ''; b.left = ''; b.right = ''; b.width = '';
    document.documentElement.style.overflow = '';
    window.scrollTo(0, this._sheetY || 0);
  }
  closeSheet() {
    if (!(this.state || {}).sheet) return;
    this.unlockScroll();
    this.setState({ sheet: false });
  }
  goHero(k) {''', count=1)

# words that work for a finger as well as a mouse
rep('Click any chamber to step back into it, or start growing your own.', 'Tap or click any chamber to step back into it, or start growing your own.', count=1)

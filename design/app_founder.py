"""Founder app. Data comes from this.props.data (see lib/state.js), changes go through this.run()."""
import json, os
from icons import *
from vx import *

HERE = os.path.dirname(os.path.abspath(__file__))
G = json.load(open(os.path.join(HERE, 'shell.json')))


def shell_svg():
    out = ['<svg viewBox="0 0 460 380" style="display: block; width: 100%; max-width: 520px; height: auto; margin: 0 auto; overflow: visible" role="group" aria-label="Your shell, six chambers. Choose one to see what it holds.">'
           '<defs><radialGradient id="fsN" cx="40%" cy="35%" r="75%"><stop offset="0" style="stop-color: var(--pearl1)"></stop><stop offset=".6" style="stop-color: var(--pearl2)"></stop><stop offset="1" style="stop-color: var(--pearl3)"></stop></radialGradient>'
           '<radialGradient id="fsY" cx="40%" cy="35%" r="75%"><stop offset="0" stop-color="#FFF3C4"></stop><stop offset=".55" stop-color="#F6C453"></stop><stop offset="1" stop-color="#F2A33A"></stop></radialGradient></defs>']
    for d in G['core']:
        out.append(f'<path d="{d}" style="fill: var(--soft); stroke: var(--line)" stroke-width="1"></path>')
    for d in G['inner']:
        out.append(f'<path d="{d}" style="fill: var(--soft); stroke: var(--line)" stroke-width="1.2"></path>')
    for i, d in enumerate(G['rooms']):
        x, y = G['cent'][i]
        c = f'chs.c{i}'
        out.append(f'<g class="vx-ch" role="button" tabindex="0" aria-label="Chamber 0{i + 1}, {{{{{c}.label}}}}" aria-pressed="{{{{{c}.pressed}}}}" onClick="{{{{{c}.pick}}}}" onKeyDown="{{{{{c}.key}}}}">'
                   f'<path d="{d}" style="fill: {{{{{c}.fill}}}}; stroke: {{{{{c}.stroke}}}}" stroke-width="{{{{{c}.sw}}}}" stroke-dasharray="{{{{{c}.dash}}}}"></path>'
                   f'<text x="{x}" y="{y + 6}" text-anchor="middle" style="{SERIF}; font-size: 18px; fill: {{{{{c}.tc}}}}; pointer-events: none">0{i + 1}</text></g>')
    for i, d in enumerate(G['rooms']):
        out.append(f'<path d="{d}" fill="none" stroke-width="3.5" stroke-linejoin="round" pointer-events="none" style="stroke: var(--acc-ink); opacity: {{{{chs.c{i}.ring}}}}; filter: drop-shadow(0 0 7px rgba(242,163,58,0.75)); transition: opacity .25s"></path>')
    out.append('</svg>')
    return ''.join(out)


MINI = ('<svg aria-hidden="true" viewBox="0 0 460 380" style="position: absolute; right: -26px; bottom: -30px; width: 132px; opacity: 0.22; pointer-events: none">'
        + ''.join(f'<path d="{d}" fill="none" stroke="#B58A55" stroke-width="9"></path>' for d in G['rooms']) + '</svg>')
BIG_MINI = MINI.replace('right: -26px; bottom: -30px; width: 132px; opacity: 0.22', 'right: -40px; bottom: -70px; width: 330px; opacity: 0.2')

NAV = '\n'.join([
    nav_button('home', SHELL, 'Your shell'),
    nav_button('ready', GAUGE, 'Readiness'),
    nav_button('ecell', SHIELD, 'Your E-Cell', 'ecellBadge'),
    nav_button('matches', STAR, 'Matches', 'matchBadge'),
    nav_button('requests', SEND, 'Requests'),
    nav_button('messages', CHAT, 'Messages', 'msgBadge'),
    nav_button('profile', USER, 'Profile'),
    nav_button('settings', GEAR, 'Settings'),
])

AVATAR = lambda size, fs: (f'<span aria-hidden="true" style="width: {size}px; height: {size}px; border-radius: 50%; flex-shrink: 0; display: flex; align-items: center; justify-content: center; {PEARL}; '
                           f'box-shadow: 0 0 0 3px var(--panel), 0 0 0 4px #D9B98A; color: #2E2315; {SERIF}; font-size: {fs}px">{{{{me.ini}}}}</span>')
IDCARD = ('<button type="button" class="vx-id" onClick="{{go.profile}}" aria-current="{{cur.profile}}" aria-label="Your profile: {{me.name}}, founder of {{su.name}}" style="background: var(--sigF)">'
          '<span style="display: flex; align-items: center; gap: 12px">' + AVATAR(44, 15) +
          '<span style="min-width: 0"><span style="display: block; font-size: 15px; font-weight: 700; overflow-wrap: anywhere">{{me.name}}</span>'
          '<span style="display: block; margin-top: 1px; font-size: 12.5px; color: var(--sub); overflow-wrap: anywhere">Founder · {{su.name}}</span></span></span>'
          '<span style="display: flex; gap: 8px">' + stat('Readiness', '{{score}} / 100') + stat('Chamber', '{{nowN}} of 6') + '</span>'
          '<span style="display: flex; align-items: flex-start; gap: 6px; font-size: 12px; font-weight: 600; line-height: 1.4; color: var(--sub)">' + SHIELD.replace('width="18" height="18"', 'width="15" height="15"') +
          '<span>{{verifyLine}}</span></span>' + MINI + '</button>')

EGG_BIG = EGG.replace('width="18" height="18"', 'width="26" height="26"')
EMPTY = lambda text: f'<p class="vx-empty" style="margin: 0">{text}</p>'

# ------------------------------------------------------------------ startup editor pieces (setup steps and profile)
def fld(label_, control, hint=''):
    h = f'<p class="vx-hint">{hint}</p>' if hint else ''
    return f'<div style="display: flex; flex-direction: column; gap: 8px"><p class="vx-lbl">{label_}</p>{control}{h}</div>'


def chiprow(hole, extra_attrs=''):
    return (f'<div style="display: flex; flex-wrap: wrap; gap: 6px"><sc-for list="{{{{{hole}}}}}" as="o" hint-placeholder-count="5">'
            f'<button type="button" class="vx-chip" aria-pressed="{{{{o.pressed}}}}" onClick="{{{{o.pick}}}}"{extra_attrs}>{{{{o.t}}}}</button></sc-for></div>')


F_NAME = fld('Startup name', '<input class="vx-in" aria-label="Startup name" value="{{ed.name}}" onChange="{{ed.onName}}" maxlength="80" placeholder="What your startup is called">')
F_PITCH = fld('What you do, in one line',
              '<textarea class="vx-in" aria-label="One-line pitch" value="{{ed.pitch}}" onChange="{{ed.onPitch}}" maxlength="160" style="min-height: 80px" placeholder="For example: soil sensors that farmers rent by the season"></textarea>',
              '{{ed.pitchHint}}')
F_CITY = fld('City', '<input class="vx-in" aria-label="City" value="{{ed.city}}" onChange="{{ed.onCity}}" maxlength="60" placeholder="Where your team works">' + chiprow('ed.cityChips'),
             'Some investors only back startups in certain cities.')
F_SECTOR = fld('Main sector',
               '<div role="group" aria-label="Main sector" style="display: grid; grid-template-columns: repeat(auto-fill, minmax(140px, 1fr)); gap: 8px"><sc-for list="{{ed.secCards}}" as="o" hint-placeholder-count="8">'
               '<button type="button" class="vx-opt" aria-pressed="{{o.pressed}}" onClick="{{o.pick}}"><span style="font-size: 14.5px; font-weight: 700">{{o.k}}</span><span style="font-size: 12px; line-height: 1.4; color: var(--sub)">{{o.hint}}</span></button></sc-for></div>',
               'Pick the one that describes you best. Investors who back it see you first.')
F_EXTRA = ('<sc-if value="{{ed.hasMain}}" hint-placeholder-val="{{true}}">' +
           fld('Also works in <span style="font-weight: 600; color: var(--sub)">· optional, up to 2</span>',
               '<div role="group" aria-label="Other sectors" style="display: flex; flex-wrap: wrap; gap: 6px"><sc-for list="{{ed.extraChips}}" as="o" hint-placeholder-count="6">'
               '<button type="button" class="vx-chip" aria-pressed="{{o.pressed}}" disabled="{{o.dis}}" onClick="{{o.pick}}">{{o.t}}</button></sc-for></div>',
               '{{ed.extraHint}}') + '</sc-if>')
F_STAGE = fld('Stage',
              '<div role="group" aria-label="Stage" style="display: grid; grid-template-columns: repeat(auto-fill, minmax(210px, 1fr)); gap: 8px"><sc-for list="{{ed.stageCards}}" as="o" hint-placeholder-count="4">'
              '<button type="button" class="vx-opt" aria-pressed="{{o.pressed}}" onClick="{{o.pick}}"><span style="font-size: 15px; font-weight: 700">{{o.k}}</span><span style="font-size: 12.5px; line-height: 1.45; color: var(--sub)">{{o.hint}}</span></button></sc-for></div>',
              'Investors say which stages they back. Be honest: a near-miss tells you what to fix.')
F_RAISE = fld('How much you are raising',
              '<div style="display: flex; align-items: center; gap: 10px; max-width: 340px"><span style="' + SERIF + '; font-size: 24px">₹</span>'
              '<input class="vx-in" type="number" min="1" aria-label="Amount in lakh" value="{{ed.raise}}" onChange="{{ed.onRaise}}" placeholder="40" style="font-size: 18px; font-weight: 700">'
              '<span style="font-size: 15px; font-weight: 700; color: var(--sub)">lakh</span></div>' + chiprow('ed.raiseChips'),
              '{{ed.raiseHint}}')

# matching detail, all taps: focus, who pays, model, traction, help wanted
F_FOCUS = ('<sc-if value="{{ed.hasMain}}" hint-placeholder-val="{{true}}">' +
           fld('Your focus <span style="font-weight: 600; color: var(--sub)">· up to 3</span>', chiprow('ed.focusChips', ' disabled="{{o.dis}}"'), '{{ed.focusHint}}') + '</sc-if>')
F_BIZ = (fld('Who pays you <span style="font-weight: 600; color: var(--sub)">· up to 2</span>', chiprow('ed.custChips', ' disabled="{{o.dis}}"')) +
         fld('How you make money', chiprow('ed.modelChips'), 'Investors who back your kind of business rank higher.'))
F_TRAC = fld('Traction today',
             '<div role="group" aria-label="Traction" style="display: grid; grid-template-columns: repeat(auto-fill, minmax(170px, 1fr)); gap: 8px"><sc-for list="{{ed.tracCards}}" as="o" hint-placeholder-count="5">'
             '<button type="button" class="vx-opt" aria-pressed="{{o.pressed}}" onClick="{{o.pick}}"><span style="font-size: 14.5px; font-weight: 700">{{o.k}}</span><span style="font-size: 12px; line-height: 1.4; color: var(--sub)">{{o.hint}}</span></button></sc-for></div>',
             'Some investors only back startups past a certain point. Pick what is true today.')
F_HELP = fld('Help you want besides money <span style="font-weight: 600; color: var(--sub)">· up to 3</span>', chiprow('ed.helpChips', ' disabled="{{o.dis}}"'), 'Investors who offer it rank higher for you.')

# live preview: how investors see you
PREVIEW = (f'<div style="display: flex; align-items: center; gap: 12px"><span aria-hidden="true" style="width: 46px; height: 46px; border-radius: 50%; flex-shrink: 0; {PEARL}"></span>'
           f'<div style="min-width: 0"><p style="margin: 0; {SERIF}; font-size: 21px; overflow-wrap: anywhere">{{{{pv.name}}}}</p>'
           '<p style="margin: 2px 0 0; font-size: 13.5px; line-height: 1.45; color: {{pv.pitchCol}}">{{pv.pitch}}</p></div></div>'
           '<div style="display: flex; flex-wrap: wrap; gap: 6px; margin-top: 14px"><sc-for list="{{pv.chips}}" as="c" hint-placeholder-count="3">'
           '<span style="padding: 4px 11px; border-radius: 999px; background: {{c.bg}}; border: 1px solid {{c.bd}}; color: var(--ink); font-size: 12px; font-weight: 700">{{c.t}}</span></sc-for></div>'
           '<p style="margin: 12px 0 0; font-size: 13.5px; line-height: 1.5">{{pv.meta}}</p>'
           f'<p style="margin: 10px 0 0; display: inline-flex; align-items: center; gap: 6px; font-size: 12.5px; font-weight: 700">{SHIELD} {{{{verifyLine}}}}</p>'
           '<div style="margin-top: 12px"><div style="display: flex; justify-content: space-between; font-size: 12.5px; font-weight: 700; margin-bottom: 6px"><span>Readiness</span><span>{{score}} · {{wordShort}}</span></div>' + bar('{{score}}', 'var(--acc)', 7) + '</div>')

# joining an E-Cell or incubator with its code
JOIN = ('<sc-if value="{{jn.noFound}}" hint-placeholder-val="{{true}}">'
        '<div style="display: flex; flex-wrap: wrap; gap: 10px">'
        '<input class="vx-in vx-code" aria-label="E-Cell code" value="{{jn.code}}" onChange="{{jn.onCode}}" onKeyDown="{{jn.codeKey}}" maxlength="12" spellcheck="false" autocomplete="off" placeholder="Enter code" style="flex: 1 1 220px; min-height: 58px">'
        '<button type="button" class="vx-b vx-p" onClick="{{jn.find}}" disabled="{{jn.findDis}}" style="min-height: 58px; padding: 0 26px">{{jn.findLabel}}</button></div>'
        '<p class="vx-hint" style="margin-top: 10px">Ask your E-Cell or incubator for their Venova code. Their team sees it on their dashboard.</p></sc-if>'
        '<sc-if value="{{jn.hasFound}}" hint-placeholder-val="{{false}}">'
        '<div style="display: flex; align-items: center; gap: 14px; padding: 16px 18px; border-radius: 18px; background: var(--soft); border: 1.5px solid var(--acc)">'
        f'<span aria-hidden="true" style="width: 46px; height: 46px; border-radius: 50%; flex-shrink: 0; display: flex; align-items: center; justify-content: center; background: var(--panel); color: var(--acc-ink)">{EGG_BIG}</span>'
        f'<div style="flex: 1; min-width: 0"><p style="margin: 0; {SERIF}; font-size: 19px">{{{{jn.found.name}}}}</p><p style="margin: 2px 0 0; font-size: 13px; color: var(--sub)">{{{{jn.found.sub}}}}</p>'
        '<p style="margin: 4px 0 0; font-size: 12px; font-weight: 700; letter-spacing: 0.12em; color: var(--acc-ink)">CODE {{jn.found.code}}</p></div>'
        '<button type="button" class="vx-b vx-g vx-s" onClick="{{jn.reset}}">Change</button></div>'
        '<div style="margin-top: 14px">' + fld('A note for them <span style="font-weight: 600; color: var(--sub)">· optional</span>',
            '<textarea class="vx-in" aria-label="Note for the E-Cell" value="{{jn.note}}" onChange="{{jn.onNote}}" maxlength="300" style="min-height: 84px" placeholder="Your course and year, roll number, or how they know you. It helps them say yes."></textarea>') + '</div>'
        f'<div style="display: flex; flex-wrap: wrap; gap: 10px; margin-top: 14px"><button type="button" class="vx-b vx-p" onClick="{{{{jn.send}}}}" disabled="{{{{jn.sendDis}}}}">Send join request {ARROW}</button></div>'
        '</sc-if>')

# ------------------------------------------------------------------ home
task_li = ('<li style="display: flex; align-items: center; gap: 10px; padding: 6px 0; font-size: 14px">'
           '<span aria-hidden="true" style="width: 20px; height: 20px; box-sizing: border-box; border-radius: 50%; flex-shrink: 0; display: flex; align-items: center; justify-content: center; background: {{t.bg}}; border: {{t.bd}}; color: #2E2315">'
           '<sc-if value="{{t.ok}}" hint-placeholder-val="{{true}}">' + CHECK + '</sc-if></span>{{t.t}}</li>')
yolk_small = ('<div aria-hidden="true" style="position: relative; width: 64px; height: 64px; border-radius: 50%; background: {{yolkBg}}; box-shadow: inset -6px -8px 0 rgba(46,35,21,0.12), 0 0 0 7px rgba(246,196,83,0.2); flex-shrink: 0">'
              '<span style="position: absolute; left: 13px; top: 11px; width: 14px; height: 8px; border-radius: 50%; background: rgba(255,255,255,0.7); transform: rotate(-30deg)"></span></div>')
home = page('home', f'''
<section class="vx-hero" aria-label="Your shell" style="position: relative; display: flex; flex-wrap: wrap; align-items: center; gap: 28px 48px; min-height: 560px; margin: -10px -12px 0; padding: 10px 12px 18px; border-radius: 32px; background: var(--hero)">
<div style="flex: 1 1 340px; min-width: 0; max-width: 520px">
{eyebrow('{{today}}')}
<h1 style="margin: 10px 0 12px; {SERIF}; font-size: 48px; line-height: 1.04; letter-spacing: -0.03em">{{{{greeting}}}}, {{{{me.first}}}}.</h1>
<p style="margin: 0 0 24px; font-size: 16.5px; line-height: 1.6; color: var(--sub)">{{{{heroLine}}}}</p>
<div style="padding: 20px 22px; border-radius: 22px; background: var(--panel); border: 1px solid var(--line)">
<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 8px"><span style="padding: 4px 11px; border-radius: 999px; background: {{{{chd.pillBg}}}}; color: {{{{chd.pillFg}}}}; font-size: 12px; font-weight: 700">{{{{chd.status}}}}</span><span style="font-size: 12.5px; font-weight: 600; color: var(--sub)">Chamber {{{{chd.n}}}} of 06</span></div>
<h2 style="margin: 10px 0 6px; {SERIF}; font-size: 25px; letter-spacing: -0.01em">{{{{chd.t}}}}</h2>
<p style="margin: 0 0 8px; font-size: 14.5px; line-height: 1.55; color: var(--sub)">{{{{chd.d}}}}</p>
<ul style="margin: 0 0 14px; padding: 0; list-style: none"><sc-for list="{{{{chd.tasks}}}}" as="t" hint-placeholder-count="3">{task_li}</sc-for></ul>
<div style="display: flex; flex-wrap: wrap; gap: 10px"><button type="button" class="vx-b vx-p vx-s" onClick="{{{{chd.go}}}}">{{{{chd.cta}}}} {ARROW}</button>
<sc-if value="{{{{chd.notNow}}}}" hint-placeholder-val="{{{{false}}}}"><button type="button" class="vx-b vx-g vx-s" onClick="{{{{backToNow}}}}">Back to chamber {{{{nowN}}}}</button></sc-if></div>
</div>
</div>
<div style="flex: 1 1 340px; min-width: 0">
{shell_svg()}
<p style="margin: 10px 0 0; display: flex; flex-wrap: wrap; justify-content: center; gap: 18px; font-size: 12.5px; color: var(--sub)"><span style="display: flex; align-items: center; gap: 6px"><span style="width: 11px; height: 11px; border-radius: 50%; background: var(--pearl2); border: 1px solid #B58A55"></span>Done</span><span style="display: flex; align-items: center; gap: 6px"><span style="width: 11px; height: 11px; border-radius: 50%; background: #F6C453"></span>You are here</span><span style="display: flex; align-items: center; gap: 6px"><span style="width: 11px; height: 11px; box-sizing: border-box; border-radius: 50%; border: 1.5px dashed var(--sub)"></span>Ahead</span></p>
</div>
</section>
<button type="button" onClick="{{{{toWork}}}}" style="display: flex; align-items: center; gap: 14px; width: 100%; padding: 0; border: 0; background: transparent; color: var(--ink); font: inherit; text-align: left; cursor: pointer">
{eyebrow('This week')}<span aria-hidden="true" style="flex: 1; height: 1px; background: var(--line)"></span><span class="vx-hide-sm" style="font-size: 13px; color: var(--sub)">Your requests, matches and messages ↓</span></button>
<div id="vx-work" style="display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 18px; scroll-margin-top: 20px">
{card(f"""<div style="display: flex; align-items: center; gap: 16px">{yolk_small}<div>{label('Readiness')}<p style="margin: 2px 0 0; {SERIF}; font-size: 32px; line-height: 1">{{{{score}}}}<span style="{SANS}; font-weight: 500; font-size: 14px; color: var(--sub)"> / 100</span></p><p style="margin: 4px 0 0; font-size: 13px; font-weight: 600; color: var(--acc-ink)">{{{{word}}}}</p></div></div>
<p style="margin: 14px 0 14px; font-size: 13.5px; line-height: 1.55; color: var(--sub)">{{{{nextTip}}}}</p>
<button type="button" class="vx-b vx-g vx-s" onClick="{{{{go.ready}}}}">Open the checklist</button>""")}
{card(head('Top matches', 'All', 'go.matches') + """<ul style="margin: 0; padding: 0; list-style: none"><sc-for list="{{top3}}" as="m" hint-placeholder-count="3"><li style="display: flex; align-items: center; gap: 12px; padding: 10px 0; border-top: 1px solid var(--line2)">""" + ring('{{m.score}}', size=42) + """<div style="min-width: 0"><p style="margin: 0; font-size: 14px; font-weight: 700">{{m.name}}</p><p style="margin: 2px 0 0; font-size: 12.5px; color: var(--sub)">{{m.line}}</p></div></li></sc-for></ul>
<sc-if value="{{noTop}}" hint-placeholder-val="{{false}}">""" + EMPTY('{{noTopText}}') + """</sc-if>""")}
{card(head('Your requests', 'Open', 'go.requests') + """<ul style="margin: 0; padding: 0; list-style: none"><sc-for list="{{sent3}}" as="r" hint-placeholder-count="2"><li style="display: flex; align-items: center; gap: 12px; padding: 11px 0; border-top: 1px solid var(--line2)"><div style="flex: 1; min-width: 0"><p style="margin: 0; font-size: 14px; font-weight: 700">{{r.name}}</p><p style="margin: 2px 0 0; font-size: 12.5px; color: var(--sub)">{{r.when}}</p></div><span style="padding: 4px 10px; border-radius: 999px; background: {{r.bg}}; color: {{r.fg}}; font-size: 11.5px; font-weight: 700">{{r.status}}</span></li></sc-for></ul>
<sc-if value="{{noSent}}" hint-placeholder-val="{{false}}">""" + EMPTY('No requests yet. Pick an investor from your matches.') + """</sc-if>
<p style="margin: 10px 0 0; font-size: 13px; color: var(--sub)">{{leftText}}</p>""")}
{card(head('Messages', 'Open', 'go.messages') + """<sc-if value="{{hasLatest}}" hint-placeholder-val="{{true}}"><div style="display: flex; align-items: center; gap: 12px; padding: 10px 0; border-top: 1px solid var(--line2)"><span aria-hidden="true" style="width: 38px; height: 38px; border-radius: 50%; background: var(--chip); color: var(--chip-ink); display: flex; align-items: center; justify-content: center; """ + SERIF + """; font-size: 13px; flex-shrink: 0">{{latest.ini}}</span><div style="min-width: 0"><p style="margin: 0; font-size: 14px; font-weight: 700">{{latest.name}}</p><p style="margin: 2px 0 0; font-size: 12.5px; color: var(--sub)">{{latest.when}}</p></div></div>
<p style="margin: 6px 0 14px; padding: 12px 14px; border-radius: 14px; background: var(--soft); font-size: 13.5px; line-height: 1.5">{{latest.text}}</p>
<button type="button" class="vx-b vx-g vx-s" onClick="{{go.messages}}">Reply</button></sc-if>
<sc-if value="{{noLatest}}" hint-placeholder-val="{{false}}">""" + EMPTY('A chat opens here when an investor accepts your request.') + """</sc-if>""")}
{card(head('Your E-Cell', 'Open', 'go.ecell') + '<div style="display: flex; align-items: center; gap: 12px; padding: 10px 0; border-top: 1px solid var(--line2)"><span aria-hidden="true" style="width: 38px; height: 38px; border-radius: 50%; flex-shrink: 0; display: flex; align-items: center; justify-content: center; background: var(--soft); color: var(--acc-ink)">' + EGG + '</span><div style="min-width: 0"><p style="margin: 0; font-size: 14px; font-weight: 700">{{hb.title}}</p><p style="margin: 2px 0 0; font-size: 12.5px; color: var(--sub)">{{hb.pill}}</p></div></div><p style="margin: 6px 0 14px; font-size: 13.5px; line-height: 1.5; color: var(--sub)">{{hb.short}}</p><button type="button" class="vx-b vx-g vx-s" onClick="{{go.ecell}}">{{hb.cta}}</button>')}
{updates_card()}
</div>''')

# ------------------------------------------------------------------ readiness
yolk_big = ('<div aria-hidden="true" style="position: relative; width: 170px; height: 170px; border-radius: 50%; background: {{yolkBg}}; box-shadow: inset -14px -18px 0 rgba(46,35,21,0.12), 0 0 0 14px rgba(246,196,83,0.18), 0 0 60px rgba(242,163,58,0.35); transition: background .4s">'
            '<span style="position: absolute; left: 36px; top: 30px; width: 36px; height: 20px; border-radius: 50%; background: rgba(255,255,255,0.7); transform: rotate(-30deg)"></span></div>')
checklist = ('<ul style="margin: 0; padding: 0; list-style: none"><sc-for list="{{checks}}" as="c" hint-placeholder-count="6">'
             '<li style="display: flex; flex-wrap: wrap; align-items: center; gap: 10px 14px; padding: 14px 0; border-top: 1px solid var(--line2)">'
             '<span aria-hidden="true" style="width: 26px; height: 26px; box-sizing: border-box; border-radius: 50%; flex-shrink: 0; display: flex; align-items: center; justify-content: center; background: {{c.dotBg}}; border: {{c.dotBd}}; color: #2E2315">'
             '<sc-if value="{{c.on}}" hint-placeholder-val="{{true}}">' + CHECK + '</sc-if></span>'
             '<div style="flex: 1 1 200px; min-width: 0"><p style="margin: 0; font-size: 15px; font-weight: 700">{{c.t}} <span style="font-weight: 600; color: var(--acc-ink)">+{{c.pts}}</span></p><p style="margin: 2px 0 0; font-size: 13px; line-height: 1.5; color: var(--sub)">{{c.d}}</p></div>'
             '<button type="button" class="vx-b vx-s {{c.cls}}" onClick="{{c.act}}" disabled="{{c.on}}">{{c.btn}}</button></li></sc-for></ul>')
STAGES = ''.join(f'<li style="display: flex; align-items: center; gap: 12px; padding: 8px 0"><span aria-hidden="true" style="width: 22px; height: 22px; border-radius: 50%; background: {col}; box-shadow: inset -3px -4px 0 rgba(46,35,21,0.12)"></span><span style="font-weight: 700; font-size: 14px; width: 70px">{n}</span><span style="font-size: 13px; color: var(--sub)">{r}</span></li>'
                 for n, r, col in (('Raw', '0 to 39', '#F8E7A8'), ('Setting', '40 to 64', '#F6C453'), ('Jammy', '65 to 84', '#F2A33A'), ('Set', '85 and up', '#E9800E')))
ready = page('ready', f'''
<div style="display: flex; flex-wrap: wrap; gap: 22px; align-items: flex-start">
<section class="vx-card" style="flex: 1 1 280px; padding: 30px; display: flex; flex-direction: column; align-items: center; text-align: center; gap: 16px">
{yolk_big}
<p style="margin: 8px 0 0; {SERIF}; font-size: 56px; line-height: 1">{{{{score}}}}<span style="{SANS}; font-weight: 500; font-size: 18px; color: var(--sub)"> / 100</span></p>
<p style="margin: 0; font-size: 16px; font-weight: 700; color: var(--acc-ink)">{{{{word}}}}</p>
<div style="width: 100%; max-width: 260px">{bar('{{score}}', 'var(--acc)', 9)}</div>
<p style="margin: 0; max-width: 300px; font-size: 13.5px; line-height: 1.55; color: var(--sub)">Readiness is worth up to 10 points in every match. Investors see it on your profile.</p>
</section>
<section class="vx-card" style="flex: 2 1 420px; min-width: 0; padding: 22px 26px 10px">
{h2('Your checklist')}
<p style="margin: 6px 0 8px; font-size: 13.5px; color: var(--sub)">Each item opens the place to add it. Your score updates as soon as you save.</p>
{checklist}
</section>
</div>
{card(h2('What the yolk means', 19) + f'<ul style="margin: 10px 0 0; padding: 0; list-style: none; display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 0 20px">{STAGES}</ul>')}''')

# ------------------------------------------------------------------ matches
# How reliably they answer, and why to trust them: shown on every investor card.
TRUST_ROW = ('<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 6px"><span style="font-size: 12.5px; font-weight: 700; color: {{m.replyCol}}">{{m.reply}}</span>'
             '<sc-for list="{{m.tags}}" as="g" hint-placeholder-count="2"><span class="vx-tag" style="background: {{g.bg}}; color: {{g.fg}}">{{g.t}}</span></sc-for></div>')
ASK_REPLY = ('<sc-if value="{{m.hasAskReply}}" hint-placeholder-val="{{false}}"><p style="margin: 0; padding: 10px 12px; border-radius: 12px; background: var(--soft); font-size: 13px; line-height: 1.5">'
             '<strong>{{m.hubShort}} said not yet:</strong> {{m.askReply}}</p></sc-if>')
# A direct request, an intro through the founder's E-Cell, or both, depending on what the investor takes.
WAYS_IN = ('<sc-if value="{{m.askShow}}" hint-placeholder-val="{{true}}"><button type="button" class="vx-b {{m.askCls}} vx-s" onClick="{{m.ask}}" disabled="{{m.askDis}}">{{m.askLabel}}</button></sc-if>'
           '<sc-if value="{{m.introShow}}" hint-placeholder-val="{{false}}"><button type="button" class="vx-b {{m.introCls}} vx-s" onClick="{{m.intro}}" disabled="{{m.introDis}}">{{m.introLabel}}</button></sc-if>')
tabs = ('<div role="group" aria-label="Show" style="display: flex; flex-wrap: wrap; gap: 4px; padding: 4px; border-radius: 999px; background: var(--soft); align-self: flex-start">'
        '<sc-for list="{{tabs}}" as="t" hint-placeholder-count="3"><button type="button" class="vx-tab" aria-pressed="{{t.pressed}}" onClick="{{t.pick}}">{{t.label}}</button></sc-for></div>')
match_card = ('<article class="vx-card" style="padding: 20px 22px; display: flex; flex-direction: column; gap: 14px">'
              '<div style="display: flex; align-items: center; gap: 14px">' + ring('{{m.score}}', size=52) +
              '<div style="min-width: 0"><h3 style="margin: 0; font-size: 16px; font-weight: 700">{{m.name}}</h3><p style="margin: 3px 0 0; font-size: 13px; color: var(--sub)">{{m.line}}</p></div></div>'
              '<div style="display: flex; flex-wrap: wrap; gap: 6px"><sc-if value="{{m.invited}}" hint-placeholder-val="{{false}}"><span style="padding: 4px 10px; border-radius: 999px; background: var(--btn); color: var(--btn-ink); font-size: 12px; font-weight: 700">Invited you</span></sc-if>'
              '<sc-for list="{{m.reasons}}" as="r" hint-placeholder-count="3"><span style="display: inline-flex; align-items: center; gap: 5px; padding: 4px 10px; border-radius: 999px; background: {{r.bg}}; color: var(--ink); font-size: 12px; font-weight: 600">{{r.t}}</span></sc-for></div>'
              '<p style="margin: 0; font-size: 13.5px; line-height: 1.5; color: var(--sub)">{{m.why}}</p>'
              + TRUST_ROW + ASK_REPLY +
              '<div style="display: flex; flex-wrap: wrap; gap: 8px; margin-top: auto">' + WAYS_IN +
              '<button type="button" class="vx-b vx-g vx-s" aria-pressed="{{m.savedP}}" onClick="{{m.save}}">{{m.saveLabel}}</button></div></article>')
near_card = ('<article class="vx-card" style="padding: 20px 22px; display: flex; flex-direction: column; gap: 12px">'
             '<div style="display: flex; align-items: center; gap: 14px">' + ring('{{m.score}}', size=52) +
             '<div style="min-width: 0"><h3 style="margin: 0; font-size: 16px; font-weight: 700">{{m.name}}</h3><p style="margin: 3px 0 0; font-size: 13px; color: var(--sub)">{{m.line}}</p></div></div>'
             '<p style="margin: 0; padding: 12px 14px; border-radius: 14px; background: var(--soft); font-size: 13.5px; line-height: 1.5"><strong>To match:</strong> {{m.fix}}</p>'
             + TRUST_ROW +
             '<div style="display: flex; flex-wrap: wrap; gap: 8px"><button type="button" class="vx-b vx-g vx-s" onClick="{{go.profile}}">Open profile</button>' + WAYS_IN.replace('{{m.askCls}}', 'vx-g') + '</div></article>')
hid_card = ('<article class="vx-card" style="padding: 18px 22px; display: flex; align-items: center; gap: 14px">'
            '<span aria-hidden="true" style="width: 40px; height: 40px; border-radius: 50%; background: var(--soft); flex-shrink: 0"></span>'
            '<div style="min-width: 0"><h3 style="margin: 0; font-size: 15px; font-weight: 700">{{m.name}}</h3><p style="margin: 3px 0 0; font-size: 13px; color: var(--sub)">{{m.why}}</p></div></article>')
grid = 'display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 18px'
shell_mini = MINI.replace('position: absolute; right: -26px; bottom: -30px; width: 132px; opacity: 0.22', 'display: block; width: 100%; opacity: 0.55')
matches = page('matches', f'''<sc-if value="{{{{needSetup}}}}" hint-placeholder-val="{{{{false}}}}">
<section class="vx-card" style="padding: 30px; display: flex; flex-wrap: wrap; align-items: center; gap: 24px 36px">
<div style="flex: 0 0 auto; width: 150px">{shell_mini}</div>
<div style="flex: 1 1 320px; min-width: 0">{eyebrow('Before your matches')}<h2 style="margin: 8px 0 8px; {SERIF}; font-size: 28px; letter-spacing: -0.02em">Tell Venova what you build</h2>
<p style="margin: 0 0 12px; font-size: 14.5px; line-height: 1.6; color: var(--sub)">Matches come from your sector, stage, ask and city. Still missing: {{{{missingBasics}}}}.</p>
<button type="button" class="vx-b vx-p" onClick="{{{{go.setup}}}}">Set up your startup {ARROW}</button></div>
</section></sc-if>
<sc-if value="{{{{sharpen.on}}}}" hint-placeholder-val="{{{{false}}}}"><section class="vx-card" style="padding: 20px 24px; display: flex; flex-wrap: wrap; align-items: center; gap: 12px 24px">
<div style="flex: 1 1 320px; min-width: 0">{eyebrow('Sharpen your matches')}<p style="margin: 8px 0 0; font-size: 14.5px; line-height: 1.55">{{{{sharpen.text}}}}</p></div>
<button type="button" class="vx-b vx-p" onClick="{{{{sharpen.go}}}}">Add them, no typing {ARROW}</button></section></sc-if>
<sc-if value="{{{{setupDone}}}}" hint-placeholder-val="{{{{true}}}}">{tabs}
<sc-if value="{{{{tabIs.all}}}}" hint-placeholder-val="{{{{true}}}}"><div style="{grid}"><sc-for list="{{{{matchList}}}}" as="m" hint-placeholder-count="6">{match_card}</sc-for></div>
<sc-if value="{{{{noMatches}}}}" hint-placeholder-val="{{{{false}}}}">{EMPTY('{{noMatchText}}')}</sc-if></sc-if>
<sc-if value="{{{{tabIs.near}}}}" hint-placeholder-val="{{{{false}}}}"><p style="margin: 0; font-size: 14px; color: var(--sub)">These investors back your sector. One change would make them a match.</p><div style="{grid}"><sc-for list="{{{{nearList}}}}" as="m" hint-placeholder-count="2">{near_card}</sc-for></div>
<sc-if value="{{{{noNear}}}}" hint-placeholder-val="{{{{false}}}}">{EMPTY('No near-misses right now.')}</sc-if></sc-if>
<sc-if value="{{{{tabIs.hidden}}}}" hint-placeholder-val="{{{{false}}}}"><p style="margin: 0; font-size: 14px; color: var(--sub)">Investors outside your sector, with the reason, so you never wonder why.</p><div style="{grid}"><sc-for list="{{{{hidList}}}}" as="m" hint-placeholder-count="3">{hid_card}</sc-for></div>
<sc-if value="{{{{noHid}}}}" hint-placeholder-val="{{{{false}}}}">{EMPTY('Nobody is hidden from you.')}</sc-if></sc-if>
</sc-if>''')

# ------------------------------------------------------------------ requests
pearls = ('<span aria-hidden="true" style="display: flex; gap: 6px"><sc-for list="{{pearls}}" as="p" hint-placeholder-count="3"><span style="width: 16px; height: 16px; box-sizing: border-box; border-radius: 50%; background: {{p.bg}}; border: {{p.bd}}"></span></sc-for></span>')
composer = f'''<sc-if value="{{{{composeOn}}}}" hint-placeholder-val="{{{{false}}}}">
<section class="vx-card" aria-label="New request" style="padding: 22px 26px; border-color: var(--acc)">
{eyebrow('{{comp.eyebrow}}')}
<h2 style="margin: 6px 0 4px; {SERIF}; font-size: 22px">{{{{comp.title}}}}</h2>
<p style="margin: 0 0 14px; font-size: 13.5px; color: var(--sub)">Match {{{{comp.score}}}} · {{{{comp.why}}}}</p>
<sc-if value="{{{{comp.isIntro}}}}" hint-placeholder-val="{{{{false}}}}"><p class="vx-safe" style="margin: 0 0 14px">{SHIELD_SM}<span>{{{{comp.introText}}}}</span></p></sc-if>
<label style="display: flex; flex-direction: column; gap: 6px; font-size: 13px; font-weight: 700">{{{{comp.noteLabel}}}}
<textarea class="vx-in" value="{{{{note}}}}" onChange="{{{{onNote}}}}" maxlength="600" placeholder="{{{{comp.ph}}}}"></textarea></label>
<div style="display: flex; flex-wrap: wrap; gap: 10px; margin-top: 14px">
<button type="button" class="vx-b vx-p" onClick="{{{{sendReq}}}}" disabled="{{{{sendDis}}}}">{{{{comp.sendLabel}}}} {ARROW}</button>
<button type="button" class="vx-b vx-g" onClick="{{{{cancelReq}}}}">Cancel</button>
</div>
</section>
</sc-if>'''
req_row = ('<li class="vx-row vx-rq" style="display: grid; grid-template-columns: minmax(0, 1.4fr) minmax(0, 1.6fr) auto; align-items: center; gap: 10px 16px; padding: 16px 12px; border-top: 1px solid var(--line2); border-radius: 12px">'
           '<div style="min-width: 0"><p style="margin: 0; display: flex; flex-wrap: wrap; align-items: center; gap: 6px 8px; font-size: 15px; font-weight: 700">{{r.name}}<sc-if value="{{r.isIntro}}" hint-placeholder-val="{{false}}"><span class="vx-tag" style="background: var(--chip); color: var(--chip-ink)">Intro · {{r.via}}</span></sc-if></p><p style="margin: 3px 0 0; font-size: 12.5px; color: var(--sub)">{{r.when}}</p>'
           '<sc-if value="{{r.hasReason}}" hint-placeholder-val="{{false}}"><p style="margin: 6px 0 0; font-size: 13px">Their reason: {{r.reason}}</p></sc-if>'
           '<sc-if value="{{r.hasNote}}" hint-placeholder-val="{{false}}"><p style="margin: 6px 0 0; font-size: 13px; line-height: 1.5; color: var(--sub)">{{r.extra}}</p></sc-if></div>'
           '<ol aria-label="Progress" style="margin: 0; padding: 0; list-style: none; display: flex; flex-wrap: wrap; align-items: center; gap: 6px"><sc-for list="{{r.steps}}" as="s" hint-placeholder-count="3">'
           '<li style="display: flex; align-items: center; gap: 6px; font-size: 12.5px; font-weight: 600; color: {{s.col}}"><span aria-hidden="true" style="width: 10px; height: 10px; border-radius: 50%; background: {{s.dot}}"></span>{{s.t}}<span aria-hidden="true" style="width: 18px; height: 2px; background: var(--line); display: {{s.line}}"></span></li></sc-for></ol>'
           '<span style="justify-self: start; padding: 4px 11px; border-radius: 999px; background: {{r.bg}}; color: {{r.fg}}; font-size: 12px; font-weight: 700">{{r.status}}</span></li>')
ask_row = ('<li class="vx-row" style="display: flex; flex-wrap: wrap; align-items: center; gap: 8px 16px; padding: 14px 12px; border-top: 1px solid var(--line2); border-radius: 12px">'
           '<div style="flex: 1 1 260px; min-width: 0"><p style="margin: 0; font-size: 15px; font-weight: 700">{{a.name}}</p><p style="margin: 3px 0 0; font-size: 12.5px; color: var(--sub)">{{a.when}}</p>'
           '<sc-if value="{{a.hasReply}}" hint-placeholder-val="{{false}}"><p style="margin: 6px 0 0; font-size: 13px; line-height: 1.5">Their reason: {{a.reply}}</p></sc-if></div>'
           '<span class="vx-tag" style="background: {{a.bg}}; color: {{a.fg}}">{{a.status}}</span>'
           '<sc-if value="{{a.waiting}}" hint-placeholder-val="{{false}}"><button type="button" class="vx-link" onClick="{{a.withdraw}}">Withdraw</button></sc-if></li>')
requests = page('requests', f'''
<div style="display: flex; flex-wrap: wrap; gap: 18px">
{card(f'<div style="display: flex; align-items: center; gap: 14px">{pearls}<p style="margin: 0; font-size: 15px; font-weight: 700">{{{{leftText}}}}</p></div><p style="margin: 8px 0 0; font-size: 13.5px; line-height: 1.5; color: var(--sub)">Three a week keeps every request considered. They reset on Monday. Intros from your E-Cell do not count.</p>', extra='; flex: 1 1 300px')}
{card(f'<p style="margin: 0; font-size: 15px; font-weight: 700">Every request ends in an answer</p><p style="margin: 8px 0 12px; font-size: 13.5px; line-height: 1.5; color: var(--sub)">Investors accept, or pass with a reason, within {{{{reqDays}}}} days. If they stay silent, the request closes and counts against their reply rate, not against you.</p><button type="button" class="vx-b vx-g vx-s" onClick="{{{{go.matches}}}}">Pick from matches</button>', extra='; flex: 1 1 300px')}
</div>
{composer}
<sc-if value="{{{{hasAsks}}}}" hint-placeholder-val="{{{{false}}}}">{card(h2('Intro asks to {{hubShort}}', 19) + f'<p style="margin: 6px 0 0; font-size: 13.5px; line-height: 1.5; color: var(--sub)">Your E-Cell introduces you with a note of their own, or tells you what to work on first. Up to {{{{asksOpen}}}} can wait at once.</p><ul style="margin: 8px 0 0; padding: 0; list-style: none"><sc-for list="{{{{askList}}}}" as="a" hint-placeholder-count="2">{ask_row}</sc-for></ul>', pad='20px 14px 10px')}</sc-if>
{card(h2('Sent requests', 19) + f'<ul style="margin: 10px 0 0; padding: 0; list-style: none"><sc-for list="{{{{sentList}}}}" as="r" hint-placeholder-count="2">{req_row}</sc-for></ul><sc-if value="{{{{noSent}}}}" hint-placeholder-val="{{{{false}}}}">' + EMPTY('Nothing sent yet.') + '</sc-if>', pad='20px 14px 10px')}''')

messages = messages_page()

# ------------------------------------------------------------------ setup: five short steps
step_nav = ('<ol aria-label="Steps" style="margin: 0; padding: 0; list-style: none; display: flex; flex-wrap: wrap; gap: 6px 16px"><sc-for list="{{su5.steps}}" as="t" hint-placeholder-count="5">'
            '<li><button type="button" class="vx-step" aria-current="{{t.cur}}" onClick="{{t.pick}}" disabled="{{t.dis}}">'
            '<span aria-hidden="true" style="width: 22px; height: 22px; box-sizing: border-box; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-size: 11.5px; background: {{t.bg}}; border: {{t.bd}}; color: #2E2315">{{t.mark}}</span>{{t.t}}</button></li></sc-for></ol>')
setup = page('setup', f'''
<div style="display: flex; flex-wrap: wrap; gap: 22px; align-items: flex-start">
<section class="vx-card" aria-label="Set up your startup" style="flex: 3 1 460px; min-width: 0; padding: 26px 28px 24px; display: flex; flex-direction: column; gap: 20px">
<sc-if value="{{{{su5.notDone}}}}" hint-placeholder-val="{{{{true}}}}">
<div style="display: flex; flex-direction: column; gap: 14px">
<div style="display: flex; flex-wrap: wrap; align-items: baseline; justify-content: space-between; gap: 8px">{eyebrow('Step {{su5.n}} of 5')}<span style="font-size: 12.5px; font-weight: 600; color: var(--sub)">About two minutes in all</span></div>
{bar('{{su5.pct}}', 'var(--acc)', 6)}
{step_nav}
</div>
<div><h2 style="margin: 0; {SERIF}; font-size: 30px; letter-spacing: -0.02em">{{{{su5.title}}}}</h2><p style="margin: 6px 0 0; font-size: 14.5px; line-height: 1.55; color: var(--sub)">{{{{su5.sub}}}}</p></div>
<sc-if value="{{{{su5.is0}}}}" hint-placeholder-val="{{{{true}}}}"><div style="display: flex; flex-direction: column; gap: 18px">{F_NAME}{F_PITCH}{F_CITY}</div></sc-if>
<sc-if value="{{{{su5.is1}}}}" hint-placeholder-val="{{{{false}}}}"><div style="display: flex; flex-direction: column; gap: 22px">{F_SECTOR}{F_FOCUS}{F_EXTRA}{F_BIZ}</div></sc-if>
<sc-if value="{{{{su5.is2}}}}" hint-placeholder-val="{{{{false}}}}"><div style="display: flex; flex-direction: column; gap: 22px">{F_STAGE}{F_TRAC}</div></sc-if>
<sc-if value="{{{{su5.is3}}}}" hint-placeholder-val="{{{{false}}}}"><div style="display: flex; flex-direction: column; gap: 22px">{F_RAISE}{F_HELP}</div></sc-if>
<sc-if value="{{{{su5.is4}}}}" hint-placeholder-val="{{{{false}}}}"><div>
<sc-if value="{{{{jn.inHub}}}}" hint-placeholder-val="{{{{false}}}}"><p style="margin: 0; padding: 16px 18px; border-radius: 16px; background: var(--soft); font-size: 14.5px; line-height: 1.55">{{{{jn.inHubText}}}}</p></sc-if>
<sc-if value="{{{{jn.notInHub}}}}" hint-placeholder-val="{{{{true}}}}">{JOIN}</sc-if></div></sc-if>
<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 10px; padding-top: 16px; border-top: 1px solid var(--line2)">
<sc-if value="{{{{su5.canBack}}}}" hint-placeholder-val="{{{{false}}}}"><button type="button" class="vx-b vx-g" onClick="{{{{su5.back}}}}">Back</button></sc-if>
<span style="flex: 1"></span>
<sc-if value="{{{{su5.canSkip}}}}" hint-placeholder-val="{{{{false}}}}"><button type="button" class="vx-b vx-g" onClick="{{{{su5.skip}}}}">{{{{su5.skipLabel}}}}</button></sc-if>
<sc-if value="{{{{su5.showNext}}}}" hint-placeholder-val="{{{{true}}}}"><button type="button" class="vx-b vx-p" onClick="{{{{su5.next}}}}" disabled="{{{{su5.nextDis}}}}">{{{{su5.nextLabel}}}} {ARROW}</button></sc-if>
</div>
<sc-if value="{{{{su5.hasWhy}}}}" hint-placeholder-val="{{{{false}}}}"><p class="vx-hint" style="margin-top: -8px; text-align: right">{{{{su5.why}}}}</p></sc-if>
</sc-if>
<sc-if value="{{{{su5.done}}}}" hint-placeholder-val="{{{{false}}}}">
<div style="display: flex; flex-direction: column; align-items: flex-start; gap: 14px; padding: 10px 0">
<span aria-hidden="true" style="width: 74px; height: 74px; border-radius: 50%; {PEARL}; box-shadow: 0 0 0 10px rgba(246,196,83,0.2), 0 0 40px rgba(242,163,58,0.35)"></span>
{eyebrow('All set')}
<h2 style="margin: 0; {SERIF}; font-size: 32px; letter-spacing: -0.02em">{{{{su.name}}}} is out of its shell.</h2>
<p style="margin: 0; max-width: 520px; font-size: 15px; line-height: 1.6; color: var(--sub)">{{{{su5.doneLine}}}}</p>
<div style="display: flex; flex-wrap: wrap; gap: 10px; margin-top: 6px"><button type="button" class="vx-b vx-p" onClick="{{{{go.matches}}}}">See your matches {ARROW}</button><button type="button" class="vx-b vx-g" onClick="{{{{go.ready}}}}">Raise your readiness</button></div>
</div>
</sc-if>
</section>
<aside style="flex: 2 1 300px; min-width: 0; display: flex; flex-direction: column; gap: 18px; position: sticky; top: 20px">
{card(label('Investors will see') + '<div style="margin-top: 14px">' + PREVIEW + '</div>')}
<p class="vx-hint" style="padding: 0 6px">Everything here can be changed later on your profile.</p>
</aside>
</div>''')

# ------------------------------------------------------------------ your E-Cell or incubator
HOW = ''.join(f'<li style="display: flex; gap: 12px; padding: 10px 0; border-top: 1px solid var(--line2)"><span aria-hidden="true" style="width: 26px; height: 26px; border-radius: 50%; flex-shrink: 0; display: flex; align-items: center; justify-content: center; background: var(--chip); color: var(--chip-ink); font-size: 12.5px; font-weight: 700">{n}</span><span style="font-size: 14px; line-height: 1.5">{t}</span></li>'
              for n, t in ((1, 'Get your E-Cell or incubator\'s code from their team.'), (2, 'Enter it here, with a short note about who you are.'), (3, 'They check you belong to their institution and accept.')))
GETS = ''.join(f'<li style="display: flex; gap: 10px; padding: 7px 0; font-size: 14px; line-height: 1.5"><span aria-hidden="true" style="color: var(--acc-ink); flex-shrink: 0">{CHECK}</span>{t}</li>'
               for t in ('A verified badge with their name on your profile', '+15 readiness, which lifts every match score', 'A place in their demo-day line-ups', 'Introductions to investors who follow them'))
hub_ident = (f'<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 16px"><span aria-hidden="true" style="width: 60px; height: 60px; border-radius: 50%; flex-shrink: 0; display: flex; align-items: center; justify-content: center; background: var(--soft); border: 1.5px solid var(--line); color: var(--acc-ink)">{EGG_BIG}</span>'
             f'<div style="flex: 1 1 220px; min-width: 0"><p style="margin: 0; {SERIF}; font-size: 24px; letter-spacing: -0.01em">{{{{su.hubName}}}}</p><p style="margin: 3px 0 0; font-size: 13.5px; color: var(--sub)">{{{{su.hubSub}}}}</p></div>'
             '<span style="padding: 6px 13px; border-radius: 999px; background: {{hb.pillBg}}; color: {{hb.pillFg}}; font-size: 12.5px; font-weight: 700">{{hb.pill}}</span></div>')
hub_steps = ('<ol aria-label="Progress" style="margin: 0; padding: 0; list-style: none; display: flex; flex-wrap: wrap; align-items: center; gap: 8px"><sc-for list="{{hb.steps}}" as="s" hint-placeholder-count="3">'
             '<li style="display: flex; align-items: center; gap: 8px; font-size: 13px; font-weight: 700; color: {{s.col}}"><span aria-hidden="true" style="width: 12px; height: 12px; border-radius: 50%; background: {{s.dot}}"></span>{{s.t}}<span aria-hidden="true" style="width: 28px; height: 2px; background: var(--line); display: {{s.line}}"></span></li></sc-for></ol>')
ecell = page('ecell', f'''
<p style="margin: -8px 0 0; max-width: 720px; font-size: 15px; line-height: 1.6; color: var(--sub)">Your E-Cell or incubator vouches that you are real. Investors see their name on your profile, and it adds 15 to your readiness.</p>
<div style="display: flex; flex-wrap: wrap; gap: 22px; align-items: flex-start">
<div style="flex: 3 1 460px; min-width: 0; display: flex; flex-direction: column; gap: 22px">
<sc-if value="{{{{hb.declined}}}}" hint-placeholder-val="{{{{false}}}}"><p role="status" style="margin: 0; padding: 14px 18px; border-radius: 16px; background: var(--soft); border: 1px solid var(--line); font-size: 14px; line-height: 1.55">{{{{hb.declinedText}}}}</p></sc-if>
<sc-if value="{{{{hb.none}}}}" hint-placeholder-val="{{{{true}}}}">
{card(eyebrow('Join with a code') + f'<h2 style="margin: 8px 0 6px; {SERIF}; font-size: 28px; letter-spacing: -0.02em">Join your E-Cell or incubator</h2><p style="margin: 0 0 18px; font-size: 14.5px; line-height: 1.55; color: var(--sub)">Every E-Cell and incubator on Venova has its own code. Enter yours, and they decide whether to accept you.</p>' + JOIN, pad='26px 28px')}
</sc-if>
<sc-if value="{{{{hb.has}}}}" hint-placeholder-val="{{{{false}}}}">
<section class="vx-card" aria-label="Your E-Cell or incubator" style="padding: 26px 28px; display: flex; flex-direction: column; gap: 18px">
{hub_ident}
{hub_steps}
<sc-if value="{{{{hb.waiting}}}}" hint-placeholder-val="{{{{true}}}}"><p style="margin: 0; font-size: 14.5px; line-height: 1.6">{{{{hb.waitText}}}}</p></sc-if>
<sc-if value="{{{{hb.hasNote}}}}" hint-placeholder-val="{{{{true}}}}"><div style="padding: 14px 16px; border-radius: 16px; background: var(--soft)"><p style="margin: 0; font-size: 12px; font-weight: 700; letter-spacing: 0.1em; text-transform: uppercase; color: var(--sub)">Your note</p><p style="margin: 6px 0 0; font-size: 14px; line-height: 1.55; white-space: pre-wrap">{{{{su.joinNote}}}}</p></div></sc-if>
<sc-if value="{{{{hb.asked}}}}" hint-placeholder-val="{{{{false}}}}">
<div style="padding: 16px 18px; border-radius: 16px; background: var(--chip); color: var(--chip-ink)"><p style="margin: 0; font-size: 12px; font-weight: 700; letter-spacing: 0.1em; text-transform: uppercase">They asked</p><p style="margin: 6px 0 0; font-size: 15px; line-height: 1.55; font-weight: 600">{{{{su.verifyNote}}}}</p></div>
{fld('Your reply', '<textarea class="vx-in" aria-label="Your reply" value="{{hb.reply}}" onChange="{{hb.onReply}}" maxlength="300" placeholder="Answer their question. You can also email them at {{su.hubEmail}}."></textarea>')}
<div><button type="button" class="vx-b vx-p" onClick="{{{{hb.sendReply}}}}" disabled="{{{{hb.replyDis}}}}">Send reply {ARROW}</button></div>
</sc-if>
<sc-if value="{{{{hb.verified}}}}" hint-placeholder-val="{{{{false}}}}">
<p style="margin: 0; font-size: 14.5px; line-height: 1.6">{{{{hb.verifiedText}}}}</p>
</sc-if>
<sc-if value="{{{{hb.hasEmail}}}}" hint-placeholder-val="{{{{true}}}}"><p class="vx-hint">Contact: <a href="mailto:{{{{su.hubEmail}}}}">{{{{su.hubEmail}}}}</a></p></sc-if>
<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 10px; padding-top: 14px; border-top: 1px solid var(--line2)">
<sc-if value="{{{{hb.leaveClosed}}}}" hint-placeholder-val="{{{{true}}}}"><button type="button" class="vx-b vx-g vx-s" onClick="{{{{hb.openLeave}}}}">{{{{hb.leaveLabel}}}}</button></sc-if>
<sc-if value="{{{{hb.leaveOpen}}}}" hint-placeholder-val="{{{{false}}}}"><span style="font-size: 14px; font-weight: 700">{{{{hb.leaveAsk}}}}</span><button type="button" class="vx-b vx-s" onClick="{{{{hb.leave}}}}" style="background: #8A2E12; color: #FFFDF8">{{{{hb.leaveYes}}}}</button><button type="button" class="vx-b vx-g vx-s" onClick="{{{{hb.closeLeave}}}}">Keep it</button></sc-if>
</div>
</section>
</sc-if>
</div>
<aside style="flex: 2 1 300px; min-width: 0; display: flex; flex-direction: column; gap: 22px">
{card(h2('How it works', 19) + f'<ol style="margin: 12px 0 0; padding: 0; list-style: none">{HOW}</ol>')}
{card(h2('What you get', 19) + f'<ul style="margin: 10px 0 0; padding: 0; list-style: none">{GETS}</ul>')}
</aside>
</div>''')

# ------------------------------------------------------------------ profile
def bstat(lab, val):
    return (f'<div style="min-width: 0; padding: 12px 14px; border-radius: 16px; background: var(--tile)"><p style="margin: 0; font-size: 11.5px; font-weight: 700; letter-spacing: 0.06em; text-transform: uppercase; color: var(--sub)">{lab}</p>'
            f'<p style="margin: 4px 0 0; {SERIF}; font-size: 20px">{val}</p></div>')


banner = f'''<section aria-label="Your profile" style="position: relative; overflow: hidden; display: flex; flex-wrap: wrap; align-items: center; gap: 22px 30px; padding: 28px 30px; border-radius: 28px; border: 1px solid var(--line); background: var(--sigF)">
{AVATAR(88, 30)}
<div style="flex: 1 1 240px; min-width: 0; position: relative">
{eyebrow('Founder')}
<h2 style="margin: 6px 0 4px; {SERIF}; font-size: 32px; letter-spacing: -0.02em; overflow-wrap: anywhere">{{{{me.name}}}}</h2>
<p style="margin: 0; font-size: 15px; color: var(--sub)">{{{{su.role}}}}, {{{{su.name}}}}</p>
<p style="margin: 10px 0 0; display: inline-flex; align-items: center; gap: 6px; font-size: 13px; font-weight: 700">{SHIELD} {{{{verifyLine}}}}</p>
</div>
<div style="flex: 1 1 320px; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px; position: relative">{bstat('Readiness', '{{score}} · {{wordShort}}')}{bstat('Matches', '{{matchCount}}')}{bstat('Requests sent', '{{sentCount}}')}{bstat('Talking to', '{{talking}}')}</div>
{BIG_MINI}
</section>'''
sw = lambda hole, lab, onclick: f'<button type="button" class="vx-sw" role="switch" aria-checked="{{{{{hole}}}}}" aria-label="{lab}" onClick="{{{{{onclick}}}}}"></button>'
dl_row = ('<sc-for list="{{basicsView}}" as="b" hint-placeholder-count="5"><div style="display: grid; grid-template-columns: minmax(110px, 160px) minmax(0, 1fr); gap: 4px 14px; padding: 12px 0; border-top: 1px solid var(--line2)">'
          '<span style="font-size: 13px; font-weight: 700; color: var(--sub)">{{b.k}}</span>'
          '<span style="min-width: 0; font-size: 14.5px; line-height: 1.5; overflow-wrap: anywhere; color: {{b.col}}">{{b.v}}</span></div></sc-for>')
sec_chips = ('<div style="display: flex; flex-wrap: wrap; gap: 6px"><sc-for list="{{pv.chips}}" as="c" hint-placeholder-count="2"><span style="padding: 4px 11px; border-radius: 999px; background: {{c.bg}}; border: 1px solid {{c.bd}}; font-size: 12px; font-weight: 700">{{c.t}}</span></sc-for></div>')
edit_head = lambda title, sub, open_hole, view_hole: (
    f'<div style="display: flex; flex-wrap: wrap; align-items: flex-start; justify-content: space-between; gap: 10px">'
    f'<div style="min-width: 0">{h2(title, 20)}<p style="margin: 5px 0 0; font-size: 13.5px; color: var(--sub)">{sub}</p></div>'
    f'<sc-if value="{{{{{view_hole}}}}}" hint-placeholder-val="{{{{true}}}}"><button type="button" class="vx-b vx-g vx-s" onClick="{{{{{open_hole}}}}}">Edit</button></sc-if></div>')
save_row = lambda save, cancel, dis='': (f'<div style="display: flex; flex-wrap: wrap; gap: 10px; padding-top: 14px; border-top: 1px solid var(--line2)">'
                                       f'<button type="button" class="vx-b vx-p" onClick="{{{{{save}}}}}"{(" disabled=" + chr(34) + "{{" + dis + "}}" + chr(34)) if dis else ""}>Save</button>'
                                       f'<button type="button" class="vx-b vx-g" onClick="{{{{{cancel}}}}}">Cancel</button></div>')
basics_card = card(
    edit_head('Your startup', 'Sector, stage, city and your ask decide who you match.', 'pf.editBasics', 'pf.basicsView') +
    '<sc-if value="{{pf.basicsView}}" hint-placeholder-val="{{true}}"><div style="margin-top: 12px">' + dl_row + '</div>'
    '<div style="display: grid; grid-template-columns: minmax(110px, 160px) minmax(0, 1fr); gap: 4px 14px; padding: 12px 0; border-top: 1px solid var(--line2)"><span style="font-size: 13px; font-weight: 700; color: var(--sub)">Sectors</span>' + sec_chips + '</div></sc-if>'
    '<sc-if value="{{pf.basicsEdit}}" hint-placeholder-val="{{false}}"><div style="display: flex; flex-direction: column; gap: 20px; margin-top: 18px">' + F_NAME + F_PITCH + F_SECTOR + F_FOCUS + F_EXTRA + F_BIZ + F_STAGE + F_TRAC + F_CITY + F_RAISE + F_HELP + save_row('pf.saveBasics', 'pf.cancel', 'pf.basicsDis') + '</div></sc-if>',
    pad='22px 24px 12px')
story_card = card(
    edit_head('Team and traction', 'The two things investors read first, after your one line.', 'pf.editStory', 'pf.storyView') +
    '<sc-if value="{{pf.storyView}}" hint-placeholder-val="{{true}}"><div style="margin-top: 12px"><sc-for list="{{storyView}}" as="b" hint-placeholder-count="2">'
    '<div style="padding: 12px 0; border-top: 1px solid var(--line2)"><p style="margin: 0; font-size: 13px; font-weight: 700; color: var(--sub)">{{b.k}} <span style="color: var(--acc-ink)">{{b.pts}}</span></p><p style="margin: 5px 0 0; font-size: 14.5px; line-height: 1.55; white-space: pre-wrap; color: {{b.col}}">{{b.v}}</p></div></sc-for></div></sc-if>'
    '<sc-if value="{{pf.storyEdit}}" hint-placeholder-val="{{false}}"><div style="display: flex; flex-direction: column; gap: 18px; margin-top: 18px">' +
    fld('Team', '<textarea class="vx-in" aria-label="Team" value="{{pf.team}}" onChange="{{pf.onTeam}}" maxlength="400" placeholder="Who the founders are and what each does. For example: Asha (CEO, ex-Zomato ops), Dev (CTO, IIT Bombay)"></textarea>', 'Worth +15 readiness.') +
    fld('Traction', '<textarea class="vx-in" aria-label="Traction" value="{{pf.traction}}" onChange="{{pf.onTraction}}" maxlength="600" placeholder="Users, customers or revenue, with dates. For example: 40 farms paying since June; ₹1.2L revenue in October"></textarea>', 'Worth +20 readiness. Numbers with dates are the most convincing.') +
    save_row('pf.saveStory', 'pf.cancel') + '</div></sc-if>',
    pad='22px 24px 12px')
deck_card = card(h2('Pitch deck and company', 20) + '<p style="margin: 5px 0 14px; font-size: 13.5px; color: var(--sub)">A deck link adds 20 to your readiness, a registered company 15.</p>' +
    fld('Deck link', '<div style="display: flex; flex-wrap: wrap; gap: 8px"><input class="vx-in" type="url" aria-label="Deck link" value="{{pf.deck}}" onChange="{{pf.onDeck}}" onKeyDown="{{pf.deckKey}}" placeholder="https://drive.google.com/…" style="flex: 1 1 240px">'
        '<button type="button" class="vx-b vx-p vx-s" onClick="{{pf.saveDeck}}" disabled="{{pf.deckDis}}" style="min-height: 44px">{{pf.deckBtn}}</button></div>', 'Google Drive, Dropbox or DocSend. Set it so anyone with the link can view.') +
    srow('Private until you send a request', '{{deckText}}', sw('deckPrivate', 'Keep deck private', 'toggleDeck')) +
    srow('Registered company', 'Turn on once your company is incorporated.', sw('regOn', 'Registered company', 'toggleReg')) +
    '<div style="padding: 16px 0 14px; border-top: 1px solid var(--line2)">' +
    fld('DPIIT recognition number', '<div style="display: flex; flex-wrap: wrap; gap: 8px"><input class="vx-in" aria-label="DPIIT recognition number" value="{{pf.dpiit}}" onChange="{{pf.onDpiit}}" onKeyDown="{{pf.dpiitKey}}" maxlength="14" placeholder="DIPP123456" style="flex: 1 1 200px">'
        '<button type="button" class="vx-b vx-p vx-s" onClick="{{pf.saveDpiit}}" disabled="{{pf.dpiitDis}}" style="min-height: 44px">{{pf.dpiitBtn}}</button></div>', '{{pf.dpiitHint}}') +
    '<sc-if value="{{su.dpiitOk}}" hint-placeholder-val="{{false}}"><p style="margin: 10px 0 0"><span class="vx-tag" style="background: var(--chip); color: var(--chip-ink)">' + SHIELD_SM + ' DPIIT recognised · checked by {{su.hubName}} on {{su.dpiitOn}}</span></p></sc-if></div>',
    pad='22px 24px 8px')
hub_mini = card(f'<div style="display: flex; align-items: baseline; justify-content: space-between; gap: 10px">{h2("Your E-Cell", 19)}<button type="button" onClick="{{{{go.ecell}}}}" style="border: 0; background: transparent; padding: 6px 0; color: var(--acc-ink); font: inherit; font-size: 13px; font-weight: 700; cursor: pointer">Open</button></div>'
                '<p style="margin: 8px 0 0; font-size: 14px; line-height: 1.55">{{hb.short}}</p>'
                '<sc-if value="{{hb.none}}" hint-placeholder-val="{{false}}"><button type="button" class="vx-b vx-g vx-s" onClick="{{go.ecell}}" style="margin-top: 12px">Join with a code</button></sc-if>')
profile = page('profile', banner + f'''
<div style="display: flex; flex-wrap: wrap; gap: 22px; align-items: flex-start">
<div style="flex: 3 1 460px; min-width: 0; display: flex; flex-direction: column; gap: 22px">
{basics_card}
{story_card}
{deck_card}
{card(h2('About you', 20) + '<p style="margin: 5px 0 8px; font-size: 13.5px; color: var(--sub)">Investors see this next to your startup.</p>' + prof_rows('meRows'), pad='22px 18px 10px')}
</div>
<div style="flex: 2 1 300px; min-width: 0; display: flex; flex-direction: column; gap: 22px">
{card(label('How investors see you') + '<div style="margin-top: 14px">' + PREVIEW + '</div>')}
{hub_mini}
</div>
</div>''')

settings = page('settings', f'''
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(340px, 1fr)); gap: 22px; align-items: start">
{theme_card()}
{account_card()}
{legal_card()}
</div>''')

MAIN = '\n'.join([home, setup, ready, ecell, matches, requests, messages, profile, settings])

SCRIPT = r'''class Component extends DCLogic {
''' + JS_COMMON + r'''
  renderVals() {
    var self = this, st = this.state || {}, d = this.props.data || {};
    var v = this.nav([['home', ''], ['setup', 'Set up your startup'], ['ready', 'Readiness'], ['ecell', 'Your E-Cell'], ['matches', 'Matches'], ['requests', 'Requests'], ['messages', 'Messages'], ['profile', 'Profile'], ['settings', 'Settings']]);
    Object.assign(v, this.accountVals(), this.noticeVals({ home: v.go.home, ready: v.go.ready, ecell: v.go.ecell, matches: v.go.matches, requests: v.go.requests, messages: v.go.messages, profile: v.go.profile }));
    var me = d.me || {}, S = d.startup || {}, R = d.readiness || { score: 0, items: [] };
    var INV = d.investors || [], REQ = d.requests || [], TH = d.threads || [], MEET = d.meetings || [];
    v.me = me;
    var hour = Number(new Intl.DateTimeFormat('en-IN', { hour: 'numeric', hour12: false, timeZone: 'Asia/Kolkata' }).format(new Date()));
    v.greeting = hour < 12 ? 'Good morning' : hour < 17 ? 'Good afternoon' : 'Good evening';
    v.today = new Intl.DateTimeFormat('en-IN', { weekday: 'long', day: 'numeric', month: 'long', timeZone: 'Asia/Kolkata' }).format(new Date());

    // readiness
    var score = R.score || 0;
    var stage = score >= 85 ? ['Set · investor-ready', '#E9800E', 'Set'] : score >= 65 ? ['Jammy · almost investor-ready', '#F2A33A', 'Jammy'] : score >= 40 ? ['Setting · a few gaps left', '#F6C453', 'Setting'] : ['Raw · just getting started', '#F8E7A8', 'Raw'];
    v.score = score; v.word = stage[0]; v.wordShort = stage[2];
    v.yolkBg = 'radial-gradient(circle at 38% 34%, #FFF3C4 0%, ' + stage[1] + ' 62%, ' + stage[1] + ' 100%)';
    var items = R.items || [];
    var missing = items.filter(function (c) { return !c.on; });
    v.nextTip = missing.length ? 'Next: ' + missing[0].t.toLowerCase() + ' for +' + missing[0].pts + '.' + (missing.length > 1 ? ' ' + (missing.length - 1) + ' more after that.' : '') : 'Everything is in. Your yolk is set.';
    v.checks = items.map(function (c) {
      var act = function () {
        if (c.k === 'reg') { self.run('setFlag', { field: 'registered', value: true }, 'Marked as registered.'); return; }
        if (c.k === 'verified') { v.go.ecell(); return; }
        var nx = { page: 'profile', menu: false, pe: null, sd: null };
        if (c.k === 'team' || c.k === 'traction') nx.pe = 'story';
        if (c.k === 'ask') nx.pe = 'basics';
        self.setState(nx); try { window.scrollTo(0, 0); } catch (e) {}
      };
      return { t: c.t, pts: c.pts, d: c.d, on: !!c.on, btn: c.on ? 'Done' : (c.k === 'reg' ? 'It is registered' : c.k === 'verified' ? 'Join with a code' : 'Add it'), cls: c.on ? 'vx-g' : 'vx-p',
        dotBg: c.on ? '#F6C453' : 'transparent', dotBd: c.on ? '0' : '1.5px solid var(--sub)', act: act };
    });

    // investors
    var REQ_BY = {}; REQ.forEach(function (r) { REQ_BY[r.investorId] = r; });
    var left = d.weekLeft == null ? 0 : d.weekLeft, per = d.perWeek || 3;
    var WORD = { sent: 'Sent', opened: 'Opened', accepted: 'Accepted', passed: 'Passed', expired: 'No answer', closed: 'Closed' };
    var RL = [['sec', 'Sector'], ['stg', 'Stage'], ['chq', 'Cheque']];
    var canIntro = !!d.canIntro, hubShort = S.hubName || 'your E-Cell';
    var compose = function (id, mode) { self.setState({ compose: id, composeMode: mode, note: '', page: 'requests' }); try { window.scrollTo(0, 0); } catch (e) {} };
    var card = function (m) {
      var req = m.requested, live = req && req !== 'expired', only = m.contactPref === 'intros', ask = m.askStatus;
      var tags = [];
      if (only) tags.push({ t: 'Intros only', bg: 'var(--btn)', fg: 'var(--btn-ink)' });
      if (m.inHub) tags.push({ t: 'In ' + hubShort + '’s network', bg: 'var(--chip)', fg: 'var(--chip-ink)' });
      if (m.fundVerified) tags.push({ t: '✓ Verified fund · ' + (m.fundName || m.workDomain), bg: 'var(--chip)', fg: 'var(--chip-ink)' });
      else if (m.workDomain) tags.push({ t: '✓ @' + m.workDomain, bg: 'var(--soft)', fg: 'var(--ink)' });
      if (!only && !live && !m.invited && m.slotsLeft <= 3) tags.push({ t: m.slotsLeft ? m.slotsLeft + ' direct slots left this week' : 'Full this week', bg: 'var(--soft)', fg: 'var(--sub)' });
      var directLabel = live ? 'Requested · ' + WORD[req] : req === 'expired' ? 'Closed · no answer' : left <= 0 ? 'No requests left this week' : (!m.invited && m.slotsLeft <= 0) ? 'Full this week' : 'Send request';
      var introLabel = ask === 'waiting' ? 'Intro asked · waiting' : !canIntro ? (only ? 'Intros only · join an E-Cell' : 'Ask for an intro') : (only ? 'Ask ' + hubShort + ' for an intro' : 'Ask for an intro');
      return { id: m.id, name: m.name, line: m.line, score: m.score, why: m.why, fix: m.fix, invited: m.invited,
        reasons: (m.factors || []).map(function (f) { return { t: (f.ok ? '✓ ' : '~ ') + f.t, bg: f.ok ? 'var(--chip)' : 'var(--soft)' }; }),
        reply: m.reply, replyCol: m.replyKnown && m.replyRate < 60 ? 'var(--acc-ink)' : 'var(--sub)', tags: tags,
        hasAskReply: ask === 'declined' && !!m.askReply, askReply: m.askReply, hubShort: hubShort,
        askShow: !only || live || m.invited, askCls: 'vx-p', askLabel: directLabel,
        askDis: !!req || left <= 0 || (!m.invited && m.slotsLeft <= 0),
        ask: function () { compose(m.id, 'direct'); },
        introShow: !live && (only || canIntro) && !m.invited, introCls: only ? 'vx-p' : 'vx-g', introLabel: introLabel,
        introDis: ask === 'waiting',
        intro: function () { if (!canIntro) { v.go.ecell(); return; } compose(m.id, 'intro'); },
        saveLabel: m.saved ? 'Saved' : 'Save', savedP: m.saved ? 'true' : 'false',
        save: function () { self.run('toggleSave', { investorId: m.id }, ''); } };
    };
    var MATCH = INV.filter(function (m) { return m.cls === 'match'; }), NEAR = INV.filter(function (m) { return m.cls === 'near'; }), HID = INV.filter(function (m) { return m.cls === 'hidden'; });
    v.matchList = MATCH.map(card); v.nearList = NEAR.map(card); v.hidList = HID.map(card);
    v.noMatches = !MATCH.length; v.noNear = !NEAR.length; v.noHid = !HID.length;
    var basicsDone = !!(S.pitch && S.sector && S.stage && S.city);
    var missB = [[!S.pitch, 'your one line'], [!S.sector, 'sector'], [!S.stage, 'stage'], [!S.city, 'city']].filter(function (x) { return x[0]; }).map(function (x) { return x[1]; });
    v.needSetup = !basicsDone; v.setupDone = basicsDone;
    v.missingBasics = missB.length > 1 ? missB.slice(0, -1).join(', ') + ' and ' + missB[missB.length - 1] : (missB[0] || '');
    v.noMatchText = !basicsDone ? 'Set up your startup so Venova can match you.' : (INV.length ? 'Nobody fits all of it yet. Look at your near-misses: one change can make a match.' : 'No investors in your sectors have joined yet. New ones arrive every week.');
    v.matchCount = MATCH.length; v.matchBadge = MATCH.length || '';
    v.top3 = MATCH.slice(0, 3).map(card); v.noTop = !MATCH.length; v.noTopText = v.noMatchText;
    var tab = st.tab || 'all';
    v.tabIs = { all: tab === 'all', near: tab === 'near', hidden: tab === 'hidden' };
    v.tabs = [['all', 'Matches · ' + MATCH.length], ['near', 'Near-misses · ' + NEAR.length], ['hidden', 'Hidden · ' + HID.length]].map(function (t) {
      return { label: t[1], pressed: tab === t[0] ? 'true' : 'false', pick: function () { self.setState({ tab: t[0] }); } };
    });

    // requests
    var STYLE = { sent: ['var(--soft)', 'var(--ink)'], opened: ['var(--chip)', 'var(--chip-ink)'], accepted: ['#F2A33A', '#2E2315'], passed: ['var(--soft)', 'var(--sub)'], expired: ['var(--soft)', 'var(--sub)'], closed: ['var(--soft)', 'var(--sub)'] };
    var ORDER = ['sent', 'opened', 'accepted'];
    var END = { passed: 'Passed', expired: 'Closed', closed: 'Closed' };
    var reqDays = d.requestDays || 14;
    var reqView = function (r) {
      var ended = !!END[r.status], k = r.status === 'expired' ? 0 : ended ? 1 : ORDER.indexOf(r.status), last = END[r.status] || 'Accepted';
      var live = r.status === 'sent' || r.status === 'opened';
      var when = (r.viaHub ? 'Introduced ' : 'Sent ') + r.ago + (live ? ' · answer due in ' + r.daysLeft + (r.daysLeft === 1 ? ' day' : ' days') : '')
        + (r.decidedAgo && !live ? ' · ' + ({ passed: 'passed ', accepted: 'accepted ', expired: 'closed ', closed: 'closed ' })[r.status] + r.decidedAgo : '');
      var extra = r.status === 'expired' ? 'No answer in ' + reqDays + ' days. This counts against their reply rate. Your E-Cell can still introduce you.'
        : r.status === 'closed' ? 'Closed after a report.' : r.endorsement ? r.viaHub + ' wrote: “' + r.endorsement + '”' : '';
      return { name: r.name, when: when, status: WORD[r.status], isIntro: !!r.viaHub, via: r.viaHub,
        bg: STYLE[r.status][0], fg: STYLE[r.status][1], hasReason: r.status === 'passed' && !!r.passReason, reason: r.passReason,
        hasNote: !!extra, extra: extra,
        steps: ['Sent', 'Opened', last].map(function (s, i) { return { t: s, dot: i <= k ? (ended && i === 2 ? 'var(--sub)' : 'var(--acc)') : 'var(--track)', col: i <= k ? 'var(--ink)' : 'var(--sub)', line: i < 2 ? 'block' : 'none' }; }) };
    };
    var ASKS = d.introAsks || [];
    var ASTY = { waiting: ['var(--chip)', 'var(--chip-ink)', 'Waiting with ' + hubShort], done: ['#F2A33A', '#2E2315', 'Introduced'], declined: ['var(--soft)', 'var(--sub)', 'Not yet'] };
    v.askList = ASKS.map(function (a) {
      return { name: a.name, when: 'Asked ' + a.ago + (a.decidedAgo ? ' · answered ' + a.decidedAgo : ''), status: ASTY[a.status][2], bg: ASTY[a.status][0], fg: ASTY[a.status][1],
        hasReply: a.status === 'declined' && !!a.reply, reply: a.reply, waiting: a.status === 'waiting',
        withdraw: function () { self.run('withdrawIntro', { investorId: a.investorId }); } };
    });
    v.hasAsks = ASKS.length > 0; v.hubShort = hubShort; v.asksOpen = d.introAsksOpen || 3; v.reqDays = reqDays;
    v.sentList = REQ.map(reqView); v.sent3 = v.sentList.slice(0, 3); v.noSent = !REQ.length;
    v.sentCount = REQ.length;
    v.talking = REQ.filter(function (r) { return r.status === 'accepted'; }).length;
    v.leftText = left + ' of ' + per + ' requests left this week';
    v.pearls = [0, 1, 2].map(function (i) { var used = i < per - left; return { bg: used ? 'var(--acc)' : 'transparent', bd: used ? '0' : '1.5px solid var(--sub)' }; });
    var comp = INV.filter(function (m) { return m.id === st.compose; })[0];
    v.composeOn = !!comp;
    var isIntro = st.composeMode === 'intro';
    v.comp = comp ? { name: comp.name, score: comp.score, why: comp.why, isIntro: isIntro,
      eyebrow: isIntro ? 'Ask for an intro' : 'New request',
      title: isIntro ? 'Ask ' + hubShort + ' to introduce you to ' + comp.name : 'To ' + comp.name,
      introText: hubShort + ' reads this first. If they back you, they introduce you with a note of their own, so ' + comp.name + ' sees it ahead of direct requests. Intros do not use your weekly requests.',
      noteLabel: isIntro ? 'Your note to ' + hubShort : 'Your note',
      ph: isIntro ? 'Why this investor fits you, and what you would raise for. Your E-Cell passes it on with their intro.' : 'Why this investor, and what the money is for. Two or three lines.',
      sendLabel: isIntro ? 'Ask for the intro' : 'Send request' } : {};
    v.note = st.note || '';
    v.onNote = function (e) { self.setState({ note: e.target.value }); };
    v.sendDis = (!isIntro && left <= 0) || !!st.sending || (isIntro && (st.note || '').trim().length < 10);
    v.sendReq = function () {
      var s = self.state || {}; if (!s.compose) return;
      self.setState({ sending: true });
      self.run(s.composeMode === 'intro' ? 'askIntro' : 'sendRequest', { investorId: s.compose, note: s.note || '' }).then(function (r) { self.setState(r.ok ? { sending: false, compose: null, composeMode: null, note: '' } : { sending: false }); });
    };
    v.cancelReq = function () { self.setState({ compose: null, note: '' }); };

    // messages
    Object.assign(v, this.messageVals(TH, 'A chat opens here when an investor accepts your request.', null,
      'Investors on Venova never charge founders, not for diligence, a listing or a term sheet. If anyone asks you to pay, report them.'));
    var unread = (d.notices || []).filter(function (n) { return n.unread && n.page === 'messages'; }).length;
    v.msgBadge = unread || '';
    var lt = TH[0], lm = lt && lt.messages[lt.messages.length - 1];
    v.hasLatest = !!lm; v.noLatest = !lm;
    v.latest = lm ? { name: lt.name, ini: lt.ini, when: lm.ago, text: lm.body } : {};

    // the shell: six chambers worked out from your real progress
    var basics = !!(S.pitch && S.sector && S.stage && S.city);
    var verified = S.verifyStatus === 'verified';
    var accepted = REQ.filter(function (r) { return r.status === 'accepted'; });
    var C = [
      { t: 'Hatch your profile', done: basics, d: basics ? 'Investors know what ' + S.name + ' builds, its stage and where it is. Keep it fresh as you grow.' : 'Your one line, sector, stage and city, so investors know what you build. Five short steps, about two minutes.',
        tasks: [['One-line pitch and city', !!(S.pitch && S.city)], ['Sector', !!S.sector], ['Stage', !!S.stage]], cta: basics ? 'Edit your startup' : 'Set up your startup', go: basics ? 'profile' : 'setup' },
      { t: 'Get verified by your E-Cell or incubator', done: verified,
        d: verified ? S.hubName + ' vouched for ' + S.name + '. Investors see their name on your profile.' : S.verifyStatus === 'asked' ? S.hubName + ' asked: ' + S.verifyNote : S.verifyStatus === 'waiting' ? 'Your request is with ' + S.hubName + '. They check that you belong to their institution.' : 'Enter your E-Cell or incubator\'s code and ask them to accept you. It adds 15 to your readiness.',
        tasks: [['Sent a join request', !!S.hubId && S.verifyStatus !== 'declined' && S.verifyStatus !== 'none'], ['Accepted and verified', verified]], cta: verified || S.verifyStatus === 'waiting' ? 'See your status' : S.verifyStatus === 'asked' ? 'Reply to them' : 'Join with a code', go: 'ecell' },
      { t: 'Find your matches', done: MATCH.length > 0, d: MATCH.length ? MATCH.length + (MATCH.length === 1 ? ' investor fits ' : ' investors fit ') + S.name + '. ' + (NEAR.length ? NEAR.length + ' more almost fit.' : '') : v.noMatchText,
        tasks: [['Matches · ' + MATCH.length, MATCH.length > 0], ['Near-misses · ' + NEAR.length, NEAR.length === 0 && MATCH.length > 0]], cta: 'Open matches', go: 'matches' },
      { t: 'Send your first requests', done: REQ.length > 0, d: 'Pick up to three investors a week and add a short note, so each one knows why you chose them.',
        tasks: [['Requests sent · ' + REQ.length, REQ.length > 0], ['Left this week · ' + left, left < per]], cta: 'Choose investors', go: 'matches' },
      { t: 'Meet investors', done: MEET.length > 0, d: accepted.length ? accepted.length + (accepted.length === 1 ? ' investor said yes.' : ' investors said yes.') + ' Talk in Messages and book a call.' : 'When an investor accepts, a chat opens and you book a first call.',
        tasks: [['Investors who said yes · ' + accepted.length, accepted.length > 0], ['Calls booked · ' + MEET.length, MEET.length > 0]], cta: 'Open messages', go: 'messages' },
      { t: 'First cheque', done: !!d.invested, d: d.invested ? 'An investor marked ' + S.name + ' as invested. Congratulations!' : 'Diligence, a term sheet, then money in the bank. Venova makes the introduction and never takes a cut.',
        tasks: [['An investor in diligence', false], ['Money in', !!d.invested]], cta: 'Raise your readiness', go: 'ready' }];
    var nowI = 0; while (nowI < C.length && C[nowI].done) nowI++;
    if (nowI >= C.length) nowI = C.length - 1;
    v.nowN = '0' + (nowI + 1);
    var sel = st.chamber == null ? nowI : st.chamber;
    var PAINT = { done: ['url(#fsN)', '#B58A55', 2, 'none', '#2E2315'], now: ['url(#fsY)', '#B58A55', 2, 'none', '#2E2315'], ahead: ['var(--panel)', 'var(--sub)', 1.6, '5 5', 'var(--sub)'] };
    v.chs = {};
    C.forEach(function (c, i) {
      var kind = c.done ? 'done' : (i === nowI ? 'now' : 'ahead');
      var p = PAINT[kind];
      var pick = function () { self.setState({ chamber: i }); };
      c.status = kind === 'done' ? 'Done' : kind === 'now' ? 'You are here' : 'Ahead';
      v.chs['c' + i] = { label: c.t + ', ' + c.status.toLowerCase(), pressed: i === sel ? 'true' : 'false', ring: i === sel ? 1 : 0, pick: pick,
        fill: p[0], stroke: p[1], sw: p[2], dash: p[3], tc: p[4],
        key: function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); pick(); } } };
    });
    var cs = C[sel], PILL = { 'Done': ['var(--track)', 'var(--ink)'], 'You are here': ['#F6C453', '#2E2315'], 'Ahead': ['var(--soft)', 'var(--sub)'] };
    v.chd = { n: '0' + (sel + 1), t: cs.t, status: cs.status, d: cs.d, cta: cs.cta, go: function () { v.go[cs.go](); }, notNow: sel !== nowI, pillBg: PILL[cs.status][0], pillFg: PILL[cs.status][1],
      tasks: cs.tasks.map(function (t) { return { t: t[0], ok: !!t[1], bg: t[1] ? '#F6C453' : 'transparent', bd: t[1] ? '0' : '1.5px solid var(--sub)' }; }) };
    v.backToNow = function () { self.setState({ chamber: null }); };
    v.heroLine = S.name + (nowI === 5 && C[5].done ? ' has reached the last chamber.' : ' is in chamber ' + ['one', 'two', 'three', 'four', 'five', 'six'][nowI] + ' of six.') + ' Tap any chamber of your shell to see what it holds.';

    // ---------------------------------------------------------------- your E-Cell or incubator
    var VS = S.verifyStatus;
    var inHub = !!S.hubId && (VS === 'waiting' || VS === 'asked' || VS === 'verified');
    v.verifyLine = VS === 'verified' ? 'Verified by ' + S.hubName : VS === 'waiting' ? 'Waiting on ' + S.hubName : VS === 'asked' ? S.hubName + ' asked a question' : 'Not verified yet';
    var leaveOpen = !!st.leaveOpen, reply = st.reply || '';
    var HSTEP = VS === 'verified' ? 2 : 1;
    v.hb = {
      has: inHub, none: !inHub, waiting: VS === 'waiting', asked: VS === 'asked', verified: VS === 'verified',
      declined: VS === 'declined' && !!S.hubName,
      declinedText: S.hubName + ' did not accept your last request. Check the code with them, or join another E-Cell or incubator.',
      pill: VS === 'verified' ? 'Verified member' : VS === 'asked' ? 'They asked a question' : VS === 'waiting' ? 'Waiting for them' : 'Not connected',
      pillBg: VS === 'verified' ? '#F2A33A' : VS === 'asked' ? 'var(--chip)' : 'var(--soft)', pillFg: VS === 'verified' ? '#2E2315' : 'var(--ink)',
      steps: ['Request sent', VS === 'asked' ? 'They asked a question' : 'Reviewing', 'Accepted'].map(function (t, i) {
        return { t: t, dot: i <= HSTEP ? (i === HSTEP && VS !== 'verified' ? 'var(--yolk)' : 'var(--acc)') : 'var(--track)', col: i <= HSTEP ? 'var(--ink)' : 'var(--sub)', line: i < 2 ? 'block' : 'none' };
      }),
      waitText: 'Sent ' + (S.joinAgo || 'recently') + '. ' + S.hubName + ' checks that your team belongs to their institution, then accepts you. You will see the answer here and in Updates.',
      hasNote: inHub && VS !== 'verified' && !!S.joinNote,
      verifiedText: S.hubName + ' accepted ' + S.name + (S.verifiedOn ? ' on ' + S.verifiedOn : '') + '. Investors see "Verified by ' + S.hubName + '" on your profile.',
      hasEmail: inHub && !!S.hubEmail,
      reply: reply, onReply: function (e) { self.setState({ reply: e.target.value }); }, replyDis: !reply.trim(),
      sendReply: function () { self.run('replyHub', { note: (self.state || {}).reply || '' }).then(function (r) { if (r.ok) self.setState({ reply: '' }); }); },
      leaveOpen: leaveOpen, leaveClosed: !leaveOpen,
      leaveLabel: VS === 'verified' ? 'Leave this E-Cell' : 'Withdraw request', leaveAsk: VS === 'verified' ? 'Leave and lose your verified badge?' : 'Withdraw your request?',
      leaveYes: VS === 'verified' ? 'Leave' : 'Withdraw',
      openLeave: function () { self.setState({ leaveOpen: true }); }, closeLeave: function () { self.setState({ leaveOpen: false }); },
      leave: function () { self.setState({ leaveOpen: false }); self.run('leaveHub', {}); },
      title: inHub ? S.hubName : 'No E-Cell yet',
      short: VS === 'verified' ? 'Verified by ' + S.hubName + (S.verifiedOn ? ' since ' + S.verifiedOn : '') + '. Investors see their name on your profile.'
        : VS === 'asked' ? S.hubName + ' asked: ' + S.verifyNote
        : VS === 'waiting' ? 'Request sent ' + (S.joinAgo || '') + '. Waiting for ' + S.hubName + ' to accept.'
        : 'Join your E-Cell or incubator with their code for a verified badge and +15 readiness.',
      cta: !inHub ? 'Join with a code' : VS === 'asked' ? 'Reply to them' : 'See status'
    };
    v.ecellBadge = VS === 'asked' ? 1 : '';
    var code = st.code || '', found = st.found || null, jnote = st.jnote || '';
    var findHub = function () {
      var c = ((self.state || {}).code || '').toUpperCase().replace(/[^A-Z0-9]/g, '');
      if (c.length < 4) return;
      self.setState({ finding: true });
      self.run('findHub', { code: c }, '').then(function (r) { self.setState(r.ok && r.hub ? { finding: false, found: r.hub } : { finding: false }); });
    };
    v.jn = {
      inHub: inHub, notInHub: !inHub,
      inHubText: VS === 'verified' ? 'You are already a verified member of ' + S.hubName + '. Nothing to do here.' : 'Your request to join ' + S.hubName + ' is on its way. You can follow it on the Your E-Cell page.',
      code: code, onCode: function (e) { self.setState({ code: e.target.value.toUpperCase().replace(/[^A-Z0-9]/g, '').slice(0, 12) }); },
      codeKey: function (e) { if (e.key === 'Enter') { e.preventDefault(); findHub(); } },
      find: findHub, findDis: code.length < 4 || !!st.finding, findLabel: st.finding ? 'Finding…' : 'Find',
      found: found || {}, hasFound: !!found, noFound: !found,
      reset: function () { self.setState({ found: null }); },
      note: jnote, onNote: function (e) { self.setState({ jnote: e.target.value }); },
      sendDis: !!st.joining,
      send: function () {
        var s2 = self.state || {}; if (!s2.found) return;
        self.setState({ joining: true });
        self.run('joinHub', { code: s2.found.code, note: s2.jnote || '' }).then(function (r) {
          var nx = { joining: false };
          if (r.ok) { nx.found = null; nx.code = ''; nx.jnote = ''; if ((self.state || {}).page === 'setup') nx.step = 5; }
          self.setState(nx);
        });
      }
    };

    // ---------------------------------------------------------------- the startup editor (setup steps and profile)
    var SEC = (d.options && d.options.sectors) || [], STG = (d.options && d.options.stages) || [], CITIES = (d.options && d.options.cities) || [];
    var CHQ = (d.options && d.options.cheques) || [], MAXX = (d.options && d.options.maxExtra) || 2;
    var fromS = function () { return { name: S.name || '', pitch: S.pitch || '', city: S.city || '', sector: S.sector || '', extra: (S.sectorsExtra || []).slice(), stage: S.stage || '', raise: S.raise == null ? '' : String(S.raise),
      focus: (S.focus || []).slice(), cust: (S.customers || []).slice(), model: S.model || '', trac: S.tractionStage || '', help: (S.help || []).slice() }; };
    var OP = d.options || {}, FOC = OP.focus || {}, MAXF = OP.maxFocus || 3;
    var D = st.sd || fromS();
    var setD = function (patch) { self.setState({ sd: Object.assign({}, (self.state || {}).sd || fromS(), patch) }); };
    var raiseN = Number(D.raise) || 0;
    var bands = CHQ.filter(function (c) { return raiseN >= c.min && raiseN <= c.max; });
    var band = bands[0];
    var lakh = function (n) { return n >= 100 ? '₹' + (Math.round(n / 10) / 10) + 'Cr' : '₹' + n + 'L'; };
    var pitchLeft = 160 - (D.pitch || '').length;
    v.ed = {
      name: D.name, onName: function (e) { setD({ name: e.target.value }); },
      pitch: D.pitch, onPitch: function (e) { setD({ pitch: e.target.value }); },
      pitchHint: pitchLeft < 160 ? pitchLeft + ' characters left. Say what you do and for whom.' : 'Up to 160 characters. Say what you do and for whom.',
      city: D.city, onCity: function (e) { setD({ city: e.target.value }); },
      cityChips: CITIES.map(function (c) { return { t: c, pressed: D.city === c ? 'true' : 'false', pick: function () { setD({ city: c }); } }; }),
      hasMain: !!D.sector,
      secCards: SEC.map(function (x) { return { k: x.k, hint: x.hint, pressed: D.sector === x.k ? 'true' : 'false',
        pick: function () { var cur = (self.state || {}).sd || fromS(); setD({ sector: x.k, extra: (cur.extra || []).filter(function (y) { return y !== x.k; }) }); } }; }),
      extraChips: SEC.filter(function (x) { return x.k !== D.sector; }).map(function (x) {
        var on = (D.extra || []).indexOf(x.k) >= 0;
        return { t: x.k, pressed: on ? 'true' : 'false', dis: !on && (D.extra || []).length >= MAXX,
          pick: function () { var cur = (self.state || {}).sd || fromS(); var ex = (cur.extra || []).slice(); var i = ex.indexOf(x.k); if (i >= 0) ex.splice(i, 1); else if (ex.length < MAXX) ex.push(x.k); setD({ extra: ex }); } };
      }),
      extraHint: (D.extra || []).length ? 'Investors who back ' + D.extra.join(' or ') + ' also see you, as a close fit.' : 'Add one or two if you really work across sectors, like a climate startup for farmers.',
      focusChips: (function () {
        var avail = [];
        [D.sector].concat(D.extra || []).forEach(function (sec) { (FOC[sec] || []).forEach(function (t) { if (avail.indexOf(t) < 0) avail.push(t); }); });
        var cur = (D.focus || []).filter(function (t) { return avail.indexOf(t) >= 0; });
        return avail.map(function (t) { var on = cur.indexOf(t) >= 0;
          return { t: t, pressed: on ? 'true' : 'false', dis: !on && cur.length >= MAXF,
            pick: function () { var x = ((self.state || {}).sd || fromS()).focus || []; x = x.filter(function (y) { return avail.indexOf(y) >= 0; }); var i = x.indexOf(t); if (i >= 0) x.splice(i, 1); else if (x.length < MAXF) x.push(t); setD({ focus: x }); } }; });
      })(),
      focusHint: (D.focus || []).length ? 'Investors who name ' + D.focus.join(' or ') + ' see you as a sharper fit.' : 'The narrower areas you work in. Investors who focus on them rank you higher.',
      custChips: (OP.customers || []).map(function (t) { var on = (D.cust || []).indexOf(t) >= 0;
        return { t: t, pressed: on ? 'true' : 'false', dis: !on && (D.cust || []).length >= 2,
          pick: function () { var x = (((self.state || {}).sd || fromS()).cust || []).slice(); var i = x.indexOf(t); if (i >= 0) x.splice(i, 1); else if (x.length < 2) x.push(t); setD({ cust: x }); } }; }),
      modelChips: (OP.models || []).map(function (t) { return { t: t, pressed: D.model === t ? 'true' : 'false', pick: function () { setD({ model: (((self.state || {}).sd || fromS()).model === t) ? '' : t }); } }; }),
      tracCards: (OP.traction || []).map(function (x) { return { k: x.k, hint: x.hint, pressed: D.trac === x.k ? 'true' : 'false', pick: function () { setD({ trac: x.k }); } }; }),
      helpChips: (OP.help || []).map(function (t) { var on = (D.help || []).indexOf(t) >= 0;
        return { t: t, pressed: on ? 'true' : 'false', dis: !on && (D.help || []).length >= 3,
          pick: function () { var x = (((self.state || {}).sd || fromS()).help || []).slice(); var i = x.indexOf(t); if (i >= 0) x.splice(i, 1); else if (x.length < 3) x.push(t); setD({ help: x }); } }; }),
      stageCards: STG.map(function (x) { return { k: x.k, hint: x.hint, pressed: D.stage === x.k ? 'true' : 'false', pick: function () { setD({ stage: x.k }); } }; }),
      raise: D.raise, onRaise: function (e) { setD({ raise: e.target.value.replace(/[^\d]/g, '').slice(0, 6) }); },
      raiseChips: [10, 25, 50, 75, 100, 200].map(function (n) { return { t: lakh(n), pressed: raiseN === n ? 'true' : 'false', pick: function () { setD({ raise: String(n) }); } }; }),
      raiseHint: raiseN > 0 ? (bands.length ? 'Investors who write ' + bands.map(function (b) { return b.label; }).join(' or ') + ' cheques will see you.' : 'That is outside the usual cheque ranges on Venova.') + ' ₹1 crore is 100 lakh.' : 'In lakh. ₹1 crore is 100 lakh. Leave it empty if you are not sure yet.'
    };
    var basicsOf = function (x) { return !!(x.pitch && x.pitch.trim() && x.sector && x.stage && x.city && x.city.trim()); };
    var allVals = function (x) { return { name: x.name, pitch: x.pitch, city: x.city, sector: x.sector || undefined, sectors_extra: x.extra || [], stage: x.stage || undefined, raise_lakh: x.raise,
      focus: x.focus || [], customers: x.cust || [], model: x.model || '', traction_stage: x.trac || '', help: x.help || [] }; };
    var clean = function (o) { var r = {}; Object.keys(o).forEach(function (k) { if (o[k] !== undefined) r[k] = o[k]; }); return r; };

    // live preview
    var PV = (st.page === 'setup' || st.pe === 'basics') ? D : fromS();
    var pvRaise = Number(PV.raise) || 0;
    v.pv = { name: PV.name || 'Your startup', pitch: PV.pitch || 'Your one line shows here.', pitchCol: PV.pitch ? 'var(--sub)' : 'var(--sub)',
      chips: (PV.sector ? [{ t: PV.sector, bg: 'var(--chip)', bd: 'var(--acc)' }] : [{ t: 'Sector', bg: 'transparent', bd: 'var(--line)' }])
        .concat((PV.extra || []).map(function (x) { return { t: x, bg: 'transparent', bd: 'var(--line)' }; })),
      meta: [PV.stage || 'Stage', PV.city || 'City', pvRaise ? 'Raising ' + lakh(pvRaise) : 'Ask not set'].join(' · ') };

    // setup steps
    var STEPS = [
      ['Basics', 'What are you building?', 'Your name, your one line and your city. This is the first thing every investor reads.'],
      ['Sector', 'Which sector are you in?', 'Investors say which sectors they back. Your main sector counts most.'],
      ['Stage', 'How far along are you?', 'Pick the stage that is true today, not the one you hope to reach.'],
      ['Raise', 'How much are you raising?', 'Investors write cheques in set ranges. Your ask shows who fits.'],
      ['E-Cell', 'Join your E-Cell or incubator', 'Their code connects you. Once they accept, investors see you are verified.']];
    var stepOk = [!!(D.name && D.name.trim().length >= 2 && D.pitch && D.pitch.trim() && D.city && D.city.trim()), !!D.sector, !!D.stage, true, true];
    var firstOpen = !(S.pitch && S.city) ? 0 : !S.sector ? 1 : !S.stage ? 2 : S.raise == null ? 3 : !inHub ? 4 : 0;
    var step = st.step == null ? firstOpen : st.step;
    var saveStep = function (i, then) {
      var x = (self.state || {}).sd || fromS();
      var vals = i === 0 ? { name: x.name, pitch: x.pitch, city: x.city }
        : i === 1 ? { sector: x.sector, sectors_extra: x.extra || [], focus: x.focus || [], customers: x.cust || [], model: x.model || '' }
        : i === 2 ? { stage: x.stage, traction_stage: x.trac || '' } : i === 3 ? { raise_lakh: x.raise, help: x.help || [] } : null;
      if (!vals) { then(); return; }
      self.setState({ saving: true });
      self.run('saveStartup', { values: vals }, '').then(function (r) { self.setState({ saving: false }); if (r.ok) then(); });
    };
    var goStep = function (n) { self.setState({ step: n }); try { window.scrollTo(0, 0); } catch (e) {} };
    var why = ['Add your startup name, one line and city to continue.', 'Pick your main sector to continue.', 'Pick your stage to continue.', '', ''][step] || '';
    v.su5 = {
      n: Math.min(step, 4) + 1, pct: Math.round(Math.min(step, 5) / 5 * 100), title: (STEPS[step] || STEPS[0])[1], sub: (STEPS[step] || STEPS[0])[2],
      is0: step === 0, is1: step === 1, is2: step === 2, is3: step === 3, is4: step === 4, done: step >= 5, notDone: step < 5,
      steps: STEPS.map(function (t, i) { var ok = i < step; return { t: t[0], cur: i === step ? 'step' : 'false', dis: i > step, mark: ok ? '✓' : String(i + 1),
        bg: i === step ? '#F6C453' : ok ? 'var(--chip)' : 'transparent', bd: i === step || ok ? '0' : '1.5px solid var(--sub)', pick: function () { if (i <= step) goStep(i); } }; }),
      canBack: step > 0 && step < 5, back: function () { goStep(step - 1); },
      canSkip: step === 3 || (step === 4 && !inHub), skipLabel: step === 3 ? 'Skip for now' : 'I will do this later',
      skip: function () { goStep(step + 1); },
      nextDis: !stepOk[step] || !!st.saving, showNext: !(step === 4 && !inHub && !!found),
      nextLabel: step === 4 ? (inHub ? 'Finish' : 'Finish without joining') : st.saving ? 'Saving…' : 'Continue',
      next: function () { saveStep(step, function () { goStep(step + 1); }); },
      hasWhy: !stepOk[step] && !!why, why: why,
      doneLine: S.name + ' now has its sector, stage and ask, so Venova can match it. ' + (MATCH.length ? MATCH.length + (MATCH.length === 1 ? ' investor already fits.' : ' investors already fit.') : 'Check your matches and near-misses next.')
    };
    if (step === 4 && !inHub) { v.su5.canSkip = false; v.su5.nextLabel = 'Finish without joining'; }
    v.go.setup = function () { self.setState({ page: 'setup', step: firstOpen, sd: null, menu: false }); try { window.scrollTo(0, 0); } catch (e) {} };
    var missD = [!(S.focus || []).length && 'your focus', !S.model && 'how you make money', !S.tractionStage && 'your traction', !(S.help || []).length && 'the help you want'].filter(Boolean);
    v.sharpen = { on: !!(S.sector && S.stage) && missD.length >= 2,
      text: 'Add ' + missD.join(', ').replace(/, ([^,]*)$/, ' and $1') + '. It takes a few taps, and investors who fit you closely move to the top.',
      go: function () { self.setState({ page: 'setup', step: 1, sd: null, menu: false }); try { window.scrollTo(0, 0); } catch (e) {} } };

    // ---------------------------------------------------------------- profile
    var up = function (field) { return function (val) { self.run('updateStartup', { field: field, value: val }); }; };
    var pe = st.pe || null;
    var ts = st.ts || { team: S.team || '', traction: S.traction || '' };
    var deck = st.deck != null ? st.deck : (S.deckUrl || '');
    v.pf = {
      basicsView: pe !== 'basics', basicsEdit: pe === 'basics',
      editBasics: function () { self.setState({ pe: 'basics', sd: fromS() }); },
      basicsDis: !(D.name && D.name.trim().length >= 2) || !!st.saving,
      saveBasics: function () {
        var x = (self.state || {}).sd || fromS();
        self.setState({ saving: true });
        self.run('saveStartup', { values: clean(allVals(x)) }).then(function (r) { self.setState(r.ok ? { saving: false, pe: null, sd: null } : { saving: false }); });
      },
      cancel: function () { self.setState({ pe: null, sd: null, ts: null }); },
      storyView: pe !== 'story', storyEdit: pe === 'story',
      editStory: function () { self.setState({ pe: 'story', ts: { team: S.team || '', traction: S.traction || '' } }); },
      team: ts.team, traction: ts.traction,
      onTeam: function (e) { self.setState({ ts: Object.assign({}, (self.state || {}).ts || ts, { team: e.target.value }) }); },
      onTraction: function (e) { self.setState({ ts: Object.assign({}, (self.state || {}).ts || ts, { traction: e.target.value }) }); },
      saveStory: function () {
        var t = (self.state || {}).ts || ts;
        self.run('saveStartup', { values: { team: t.team, traction: t.traction } }).then(function (r) { if (r.ok) self.setState({ pe: null, ts: null }); });
      },
      deck: deck, onDeck: function (e) { self.setState({ deck: e.target.value }); },
      deckDis: deck.trim() === (S.deckUrl || ''), deckBtn: S.deckUrl && !deck.trim() ? 'Remove' : 'Save',
      saveDeck: function () { var x = ((self.state || {}).deck != null ? self.state.deck : deck).trim(); self.run('saveStartup', { values: { deck_url: x } }, x ? 'Deck link saved.' : 'Deck link removed.').then(function (r) { if (r.ok) self.setState({ deck: null }); }); },
      deckKey: function (e) { if (e.key === 'Enter') { e.preventDefault(); v.pf.saveDeck(); } },
      dpiit: st.dpiit != null ? st.dpiit : (S.dpiit || ''), onDpiit: function (e) { self.setState({ dpiit: e.target.value }); },
      dpiitDis: (st.dpiit == null ? (S.dpiit || '') : st.dpiit).trim().toUpperCase() === (S.dpiit || ''),
      dpiitBtn: S.dpiit && st.dpiit != null && !st.dpiit.trim() ? 'Remove' : 'Save',
      dpiitHint: !S.dpiit ? 'From your Startup India recognition certificate. Your E-Cell checks it on Startup India’s site, then investors see a DPIIT badge.'
        : S.dpiitOk ? 'Changing it removes the check until your E-Cell looks again.' : (S.hubName && S.verifyStatus === 'verified' ? S.hubName + ' checks it on Startup India’s site next.' : 'Join your E-Cell so they can check it.'),
      saveDpiit: function () { var x = ((self.state || {}).dpiit || '').trim(); self.run('saveStartup', { values: { dpiit: x } }, x ? 'DPIIT number saved.' : 'DPIIT number removed.').then(function (r) { if (r.ok) self.setState({ dpiit: null }); }); },
      dpiitKey: function (e) { if (e.key === 'Enter') { e.preventDefault(); v.pf.saveDpiit(); } }
    };
    v.su = { dpiitOk: !!S.dpiitOk, dpiitOn: S.dpiitOn || '', name: S.name || '', role: S.founderRole || 'Founder', hubName: S.hubName || '', hubSub: S.hubSub || '', hubEmail: S.hubEmail || '', joinNote: S.joinNote || '', verifyNote: S.verifyNote || '' };
    var shown = function (x, empty) { return { v: x || empty || 'Not added yet', col: x ? 'var(--ink)' : 'var(--sub)' }; };
    v.basicsView = [['Name', S.name], ['One line', S.pitch], ['Focus', (S.focus || []).join(', ')], ['Who pays', (S.customers || []).join(', ')], ['Model', S.model],
      ['Stage', S.stage], ['Traction', S.tractionStage], ['City', S.city], ['Help wanted', (S.help || []).join(', ')], ['Raising', S.raise ? lakh(Number(S.raise)) + (band && Number(S.raise) === raiseN ? '' : '') : '']]
      .map(function (r) { return Object.assign({ k: r[0] }, shown(r[1])); });
    v.storyView = [['Team', S.team, '+15'], ['Traction', S.traction, '+20']].map(function (r) { return Object.assign({ k: r[0], pts: r[1] ? '' : r[2] }, shown(r[1], 'Not added yet.')); });
    v.meRows = this.rows([
      { id: 'pname', label: 'Name', value: me.name, save: function (x) { self.run('setName', { value: x }); } },
      { id: 'founder_role', label: 'Role', value: S.founderRole, ph: 'Founder and CEO', save: up('founder_role') },
      { id: 'email', label: 'Email', value: me.email, type: 'email', save: function (x) { self.run('setEmail', { value: x }); } },
      { id: 'linkedin', label: 'LinkedIn', value: S.linkedin, ph: 'linkedin.com/in/your-name', save: up('linkedin') },
      { id: 'bio', label: 'Short bio', value: S.bio, long: true, ph: 'Who you are and why you are building this', save: up('bio') }]);
    v.regOn = S.registered ? 'true' : 'false';
    v.toggleReg = function () { self.run('setFlag', { field: 'registered', value: !S.registered }, ''); };
    v.deckPrivate = S.deckPrivate ? 'true' : 'false';
    v.deckText = S.deckPrivate ? 'Only investors you send a request to can open it.' : 'Any investor on Venova can open it from your profile.';
    v.toggleDeck = function () { self.run('setFlag', { field: 'deck_private', value: !S.deckPrivate }, ''); };
    return v;
  }
}'''


body = shell(IDCARD, NAV, MAIN, 'Founder')
html = doc('Venova founder app', body, SCRIPT)
os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
open(os.path.join(HERE, 'out', 'Founder.dc.html'), 'w').write(html)
print('founder', len(html))

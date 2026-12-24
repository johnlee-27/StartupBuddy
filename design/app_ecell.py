"""E-Cell or incubator app. Data comes from this.props.data (see lib/state.js), changes go through this.run()."""
import os
from icons import *
from vx import *

HERE = os.path.dirname(os.path.abspath(__file__))
EMPTY = lambda text: f'<p class="vx-empty" style="margin: 0">{text}</p>'
EGGD = "M20 2C9.5 2 3 18 3 29a17 17 0 0 0 34 0C37 18 30.5 2 20 2z"

NAV = '\n'.join([
    nav_button('home', EGG, 'Hatchery'),
    nav_button('verify', SHIELD, 'Join requests', 'waitBadge'),
    nav_button('intros', SEND, 'Introductions', 'introBadge'),
    nav_button('network', NET, 'Investor network'),
    nav_button('demo', STAGE, 'Demo days'),
    nav_button('insights', CHART, 'Insights'),
    nav_button('profile', USER, 'Profile'),
    nav_button('team', TEAM, 'Team and settings'),
])

TRIO = ('<svg aria-hidden="true" viewBox="0 0 64 30" style="position: absolute; right: 12px; top: 12px; width: 58px; pointer-events: none">'
        + ''.join(f'<g transform="translate({x} {y}) scale({k})"><path d="{EGGD}" style="fill: var(--pearl1)" stroke="#C9A46B" stroke-width="2.4"></path><circle cx="20" cy="30" r="9" fill="{c}"></circle></g>'
                  for x, y, k, c in ((0, 6, 0.5, '#F6C453'), (21, 0, 0.62, '#F2A33A'), (45, 7, 0.48, '#F8E7A8'))) + '</svg>')
EMBLEM = lambda size: (f'<span aria-hidden="true" style="width: {size}px; height: {size}px; border-radius: 50%; flex-shrink: 0; display: flex; align-items: center; justify-content: center; background: var(--panel); box-shadow: 0 0 0 2px #C9A46B">'
                       f'<svg viewBox="0 0 40 48" width="{size * 0.46:.0f}" height="{size * 0.55:.0f}"><path d="{EGGD}" style="fill: var(--pearl1)" stroke="#C9A46B" stroke-width="2.4"></path><circle cx="20" cy="30" r="9.5" fill="#F2A33A"></circle></svg></span>')
IDCARD = ('<button type="button" class="vx-id" onClick="{{go.profile}}" aria-current="{{cur.profile}}" aria-label="Your hub profile: {{hub.name}}" style="background: var(--sigE)">' + TRIO +
          '<span style="display: flex; align-items: center; gap: 12px; padding-right: 54px">' + EMBLEM(44) +
          '<span style="min-width: 0"><span style="display: block; font-size: 12px; font-weight: 700; color: var(--sub); overflow-wrap: anywhere">{{me.name}} · {{me.memberRole}}</span></span></span>'
          '<span style="display: block"><span style="display: block; ' + SERIF + '; font-size: 16px; line-height: 1.25; overflow-wrap: anywhere">{{hub.name}}</span>'
          '<span style="display: block; margin-top: 3px; font-size: 12.5px; color: var(--sub)">{{hub.kindLine}}</span></span>'
          '<span style="display: flex; gap: 8px">' + stat('In the nest', '{{cohortCount}}') + stat('Waiting', '{{waitCount}}') + '</span>'
          '<span style="display: flex; align-items: center; gap: 6px; font-size: 12px; font-weight: 600; color: var(--sub)">' + STAGE.replace('width="18" height="18"', 'width="15" height="15"') + '{{nextDemoLine}}</span></button>')


def egg(prefix, w=30):
    h = round(w * 1.2)
    return (f'<svg aria-hidden="true" width="{w}" height="{h}" viewBox="0 0 40 48" style="flex-shrink: 0">'
            f'<path d="{EGGD}" style="fill: var(--pearl1)" stroke="#D9C7A8" stroke-width="1.6"></path>'
            f'<g style="transform-origin: 20px 30px; transform: scale({{{{{prefix}.ys}}}})"><circle cx="20" cy="30" r="10" style="fill: {{{{{prefix}.col}}}}"></circle>'
            '<ellipse cx="16.5" cy="26" rx="2.8" ry="1.8" fill="#FFFFFF" fill-opacity="0.65"></ellipse></g></svg>')


def kpi(v, l):
    return (f'<div class="vx-card" style="flex: 1 1 180px; padding: 18px 20px; border-radius: 20px">'
            f'<p style="margin: 0; {SERIF}; font-size: 32px; line-height: 1">{v}</p><p style="margin: 6px 0 0; font-size: 13px; color: var(--sub)">{l}</p></div>')


# ------------------------------------------------------------------ the nest of eggs
NEST = ['<svg viewBox="0 0 480 320" style="display: block; width: 100%; max-width: 500px; height: auto; margin: 0 auto; overflow: visible" role="group" aria-label="Your nest: every startup in the cohort as an egg. Choose one to open it.">',
        '<ellipse cx="240" cy="204" rx="214" ry="46" fill="#B89058"></ellipse><ellipse cx="240" cy="206" rx="196" ry="36" fill="#7E5E37"></ellipse>']
slots = [(240 + (i - 3.5) * 48, 202 - 52) for i in range(8)] + [(240 + (i - 2.5) * 54, 236 - 52) for i in range(6)]
# fill from the middle out: front row centre first, so one egg sits in the middle of the nest
FILL = [10, 11, 3, 4, 9, 12, 2, 5, 8, 13, 1, 6, 0, 7]
for k, (cx, top) in enumerate(slots):
    i = FILL.index(k)
    x = cx - 21
    NEST.append(f'<g class="vx-egg" role="button" tabindex="0" aria-label="{{{{eg.e{i}.label}}}}" aria-pressed="{{{{eg.e{i}.pressed}}}}" onClick="{{{{eg.e{i}.pick}}}}" onKeyDown="{{{{eg.e{i}.key}}}}" style="display: {{{{eg.e{i}.disp}}}}; transform: translate({x:.0f}px, {top:.0f}px) scale(1.05)">'
                '<g class="lift">'
                f'<g style="opacity: {{{{eg.e{i}.ringOp}}}}"><path class="vx-pulse" d="{EGGD}" fill="none" stroke="#F2A33A" stroke-width="5" style="transform-origin: 20px 26px; transform: scale(1.18)"></path></g>'
                f'<path class="shellp" d="{EGGD}" style="fill: #FFFDF6" stroke="#C9A46B" stroke-width="1.8"></path>'
                f'<g style="transform-origin: 20px 30px; transform: scale({{{{eg.e{i}.ys}}}})"><circle cx="20" cy="30" r="10" style="fill: {{{{eg.e{i}.col}}}}"></circle><ellipse cx="16.5" cy="26" rx="2.8" ry="1.8" fill="#FFFFFF" fill-opacity="0.65"></ellipse></g>'
                f'<path d="{EGGD}" fill="none" stroke-width="3" style="stroke: var(--acc-ink); opacity: {{{{eg.e{i}.selOp}}}}"></path>'
                '</g></g>')
NEST.append('<path d="M26 204 Q240 252 454 204 Q446 262 392 288 Q240 344 88 288 Q34 262 26 204 Z" fill="#D7B47A" stroke="#A9824E" stroke-width="2" pointer-events="none"></path>')
for k in range(6):
    yy = 222 + k * 13
    NEST.append(f'<path d="M{42 + k * 9} {yy} Q240 {yy + 44 - k * 3} {438 - k * 9} {yy}" fill="none" stroke="{"#A9824E" if k % 2 else "#EBD3A3"}" stroke-width="{2.6 if k % 2 else 2}" stroke-linecap="round" opacity="0.85" pointer-events="none"></path>')
for x0, y0, x1, y1 in ((60, 214, 104, 268), (128, 230, 170, 300), (206, 240, 236, 312), (270, 242, 300, 306), (330, 236, 366, 294), (392, 222, 424, 262), (90, 250, 70, 232), (410, 250, 444, 222)):
    NEST.append(f'<path d="M{x0} {y0} L{x1} {y1}" stroke="#9C7A4C" stroke-width="2" stroke-linecap="round" opacity="0.55" pointer-events="none"></path>')
NEST.append('<path d="M30 204 Q240 250 450 204" fill="none" stroke="#EBD3A3" stroke-width="4" stroke-linecap="round" pointer-events="none"></path></svg>')
NEST = ''.join(NEST)
LEGEND = ''.join(f'<span style="display: flex; align-items: center; gap: 6px"><span style="width: 11px; height: 11px; border-radius: 50%; background: {c}"></span>{n}</span>' for n, c in (('Raw', '#F8E7A8'), ('Setting', '#F6C453'), ('Jammy', '#F2A33A'), ('Set', '#E9800E')))

egg_btn = ('<li><button type="button" class="vx-row" aria-pressed="{{c.pressed}}" onClick="{{c.pick}}" style="display: flex; align-items: center; gap: 12px; width: 100%; box-sizing: border-box; padding: 10px 14px; border: 1.5px solid {{c.bd}}; border-radius: 18px; background: var(--panel); color: var(--ink); font: inherit; text-align: left; cursor: pointer">'
           + egg('c') +
           '<span style="flex: 1; min-width: 0"><span style="display: block; font-size: 14.5px; font-weight: 700; white-space: nowrap; overflow: hidden; text-overflow: ellipsis">{{c.name}}</span>'
           '<span style="display: block; margin-top: 2px; font-size: 12.5px; color: var(--sub)">{{c.sector}} · <span style="font-weight: 700; color: {{c.vcol}}">{{c.vword}}</span></span></span>'
           '<span style="' + SERIF + '; font-size: 19px">{{c.score}}</span></button></li>')
detail = '''<sc-if value="{{hasSel}}" hint-placeholder-val="{{true}}">
<section id="vx-detail" class="vx-card" aria-label="Selected startup" style="padding: 22px 26px; display: flex; flex-wrap: wrap; gap: 20px 34px; align-items: flex-start; scroll-margin-top: 20px">
<div style="flex: 1 1 260px; min-width: 0; display: flex; align-items: center; gap: 16px">''' + egg('d', 52) + '''
<div style="min-width: 0"><h2 style="margin: 0; ''' + SERIF + '''; font-size: 24px; overflow-wrap: anywhere">{{d.name}}</h2><p style="margin: 3px 0 0; font-size: 14px; color: var(--sub)">{{d.sector}} · {{d.founderName}}</p>
<p style="margin: 6px 0 0; font-size: 13.5px; font-weight: 700; color: var(--acc-ink)">Readiness {{d.score}} · {{d.word}}</p></div></div>
<div style="flex: 1 1 220px; min-width: 0">''' + label('Still missing') + '''<ul style="margin: 8px 0 0; padding: 0; list-style: none; display: flex; flex-wrap: wrap; gap: 6px"><sc-for list="{{d.missing}}" as="m" hint-placeholder-count="2"><li style="padding: 4px 10px; border-radius: 999px; background: var(--soft); font-size: 12.5px; font-weight: 600">{{m}}</li></sc-for></ul>
<sc-if value="{{d.complete}}" hint-placeholder-val="{{false}}"><p style="margin: 8px 0 0; font-size: 13.5px; color: var(--sub)">Nothing. This egg is set.</p></sc-if></div>
<div style="flex: 0 1 200px; min-width: 0">''' + label('On Venova') + '''<p style="margin: 8px 0 0; font-size: 13.5px; line-height: 1.6">{{d.reqText}}<br>{{d.meetText}}</p></div>
<div style="flex: 1 1 100%; display: flex; flex-wrap: wrap; gap: 10px; padding-top: 16px; border-top: 1px solid var(--line2)">
<sc-if value="{{d.waiting}}" hint-placeholder-val="{{false}}"><button type="button" class="vx-b vx-p vx-s" onClick="{{d.verify}}">Accept and verify</button></sc-if>
<button type="button" class="vx-b vx-s {{d.lineCls}}" onClick="{{d.toggleLine}}" disabled="{{d.lineDis}}">{{d.lineLabel}}</button>
<button type="button" class="vx-b vx-g vx-s" onClick="{{d.nudge}}" disabled="{{d.nudgeDis}}">Nudge the founder</button>
</div>
</section>
</sc-if>'''
home = page('home', '''
<section class="vx-hero" aria-label="Your nest" style="display: flex; flex-wrap: wrap; align-items: center; gap: 28px 40px; min-height: 560px; margin: -10px -12px 0; padding: 10px 12px 18px; border-radius: 32px; background: var(--hero)">
<div style="flex: 1 1 320px; min-width: 0; max-width: 500px">
''' + eyebrow('{{today}}') + '''
<h1 style="margin: 10px 0 12px; ''' + SERIF + '''; font-size: 48px; line-height: 1.04; letter-spacing: -0.03em">{{greeting}}, {{me.first}}.</h1>
<p style="margin: 0 0 22px; font-size: 16.5px; line-height: 1.6; color: var(--sub)">{{heroLine}}</p>
<div style="display: flex; gap: 10px; margin-bottom: 24px">''' + stat('Verified', '{{verCount}}') + stat('Requests sent', '{{sentMonth}} this month') + stat('Calls', '{{meetCount}} booked') + '''</div>
<div style="display: flex; flex-wrap: wrap; gap: 10px"><button type="button" class="vx-b vx-p" onClick="{{heroCta}}">{{heroCtaLabel}} ''' + ARROW + '''</button><button type="button" class="vx-b vx-g" onClick="{{toWork}}">Open the hatchery ↓</button></div>
</div>
<div style="flex: 1 1 380px; min-width: 0; display: flex; flex-direction: column; align-items: center; gap: 10px">
''' + NEST + '''
<sc-if value="{{hasSel}}" hint-placeholder-val="{{true}}"><p style="margin: 4px 0 0; font-size: 14px; font-weight: 700; text-align: center">{{d.name}} <span style="font-weight: 500; color: var(--sub)">· readiness {{d.score}} · {{d.word}}</span></p></sc-if>
<sc-if value="{{emptyNest}}" hint-placeholder-val="{{false}}"><p style="margin: 4px 0 0; max-width: 380px; font-size: 14px; line-height: 1.55; text-align: center; color: var(--sub)">Your nest is empty. Founders appear here when they join with your code, {{code.value}}.</p></sc-if>
<div style="display: flex; flex-wrap: wrap; justify-content: center; align-items: center; gap: 8px 16px; font-size: 12.5px; color: var(--sub)">''' + LEGEND + '''<span style="display: flex; align-items: center; gap: 6px"><span style="width: 11px; height: 11px; box-sizing: border-box; border-radius: 50%; border: 2px solid #F2A33A"></span>Waiting on you</span></div>
<sc-if value="{{moreEggs}}" hint-placeholder-val="{{false}}"><p style="margin: 0; font-size: 12.5px; color: var(--sub)">{{moreEggsText}}</p></sc-if>
</div>
</section>
<button type="button" onClick="{{toWork}}" style="display: flex; align-items: center; gap: 14px; width: 100%; padding: 0; border: 0; background: transparent; color: var(--ink); font: inherit; text-align: left; cursor: pointer">''' + eyebrow('The hatchery') + '''<span aria-hidden="true" style="flex: 1; height: 1px; background: var(--line)"></span><span class="vx-hide-sm" style="font-size: 13px; color: var(--sub)">Every startup by readiness ↓</span></button>
<div id="vx-work" style="display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 14px; align-items: start; scroll-margin-top: 20px">
<sc-for list="{{cols}}" as="col" hint-placeholder-count="4">
<section aria-label="{{col.name}}" style="min-width: 0; display: flex; flex-direction: column; gap: 10px">
<div style="display: flex; align-items: center; gap: 8px; padding: 0 4px"><span aria-hidden="true" style="width: 12px; height: 12px; border-radius: 50%; background: {{col.col}}"></span>
<h2 style="margin: 0; font-size: 15px; font-weight: 700">{{col.name}}</h2><span style="font-size: 12.5px; color: var(--sub)">{{col.range}}</span><span style="margin-left: auto; ''' + SERIF + '''; font-size: 15px; color: var(--sub)">{{col.count}}</span></div>
<ul style="margin: 0; padding: 0; list-style: none; display: flex; flex-direction: column; gap: 8px"><sc-for list="{{col.items}}" as="c" hint-placeholder-count="3">''' + egg_btn + '''</sc-for></ul>
<sc-if value="{{col.empty}}" hint-placeholder-val="{{false}}"><p style="margin: 0; padding: 8px 4px; font-size: 13px; color: var(--sub)">None yet.</p></sc-if>
</section>
</sc-for>
</div>
''' + detail + '''
''' + updates_card())

# ------------------------------------------------------------------ verification
DPIIT_ROW = '<sc-if value="{{w.hasDpiit}}" hint-placeholder-val="{{false}}"><div style="display: flex; flex-wrap: wrap; align-items: center; gap: 8px 12px; padding: 10px 12px; border-radius: 12px; background: var(--soft)"><span style="font-size: 13px; font-weight: 700">DPIIT {{w.dpiit}}</span><a href="{{w.dpiitLink}}" target="_blank" rel="noopener noreferrer" style="font-size: 13px; font-weight: 700">Check on Startup India ↗</a><button type="button" class="vx-b {{w.dpiitCls}} vx-s" onClick="{{w.dpiitAct}}" aria-pressed="{{w.dpiitP}}" style="margin-left: auto">{{w.dpiitBtn}}</button></div></sc-if>'
vtabs = ('<div role="group" aria-label="Show" style="display: flex; flex-wrap: wrap; gap: 4px; padding: 4px; border-radius: 999px; background: var(--soft); align-self: flex-start">'
         '<sc-for list="{{vtabs}}" as="t" hint-placeholder-count="3"><button type="button" class="vx-tab" aria-pressed="{{t.pressed}}" onClick="{{t.pick}}">{{t.label}}</button></sc-for></div>')
info = lambda k, v: f'<li style="display: flex; gap: 10px; padding: 7px 0; font-size: 13.5px; line-height: 1.5"><span style="flex: 0 0 74px; font-weight: 700; color: var(--sub)">{k}</span><span style="flex: 1; min-width: 0; overflow-wrap: anywhere">{v}</span></li>'
wait_card = ('<article class="vx-card" style="padding: 20px 22px; display: flex; flex-direction: column; gap: 12px">'
             '<div style="display: flex; align-items: center; gap: 14px">' + egg('w', 40) +
             '<div style="flex: 1; min-width: 0"><h3 style="margin: 0; font-size: 16px; font-weight: 700">{{w.name}}</h3><p style="margin: 3px 0 0; font-size: 13px; color: var(--sub)">{{w.sector}} · asked {{w.applied}}</p></div></div>'
             '<sc-if value="{{w.hasJoinNote}}" hint-placeholder-val="{{true}}"><div style="padding: 12px 14px; border-radius: 14px; background: var(--chip); color: var(--chip-ink)"><p style="margin: 0; font-size: 11.5px; font-weight: 700; letter-spacing: 0.1em; text-transform: uppercase">Their note</p><p style="margin: 5px 0 0; font-size: 14px; line-height: 1.5; white-space: pre-wrap">{{w.joinNote}}</p></div></sc-if>'
             '<ul style="margin: 0; padding: 0; list-style: none">' + info('Founder', '{{w.founderName}}') + info('Email', '{{w.founderEmail}}') + info('Team', '{{w.teamShown}}') + info('Pitch', '{{w.pitchShown}}') + '</ul>' + DPIIT_ROW +
             '<sc-if value="{{w.asked}}" hint-placeholder-val="{{false}}"><p style="margin: 0; padding: 10px 14px; border-radius: 12px; background: var(--soft); font-size: 13px; line-height: 1.5">You asked: {{w.note}} Waiting for their reply.</p></sc-if>'
             '<sc-if value="{{w.qOpen}}" hint-placeholder-val="{{false}}"><div style="display: flex; flex-direction: column; gap: 8px"><input class="vx-in" aria-label="Your question" value="{{w.q}}" onChange="{{w.onQ}}" onKeyDown="{{w.qKey}}" maxlength="200" placeholder="For example: Please send your college ID card">'
             '<div style="display: flex; gap: 8px"><button type="button" class="vx-b vx-p vx-s" onClick="{{w.sendQ}}" disabled="{{w.qDis}}">Send question</button><button type="button" class="vx-b vx-g vx-s" onClick="{{w.closeQ}}">Cancel</button></div></div></sc-if>'
             '<sc-if value="{{w.qClosed}}" hint-placeholder-val="{{true}}"><div style="display: flex; flex-wrap: wrap; gap: 8px; margin-top: auto"><button type="button" class="vx-b vx-p vx-s" onClick="{{w.verify}}">Accept and verify</button>'
             '<button type="button" class="vx-b vx-g vx-s" onClick="{{w.ask}}" disabled="{{w.asked}}">{{w.askLabel}}</button>'
             '<button type="button" class="vx-b vx-g vx-s" onClick="{{w.decline}}">Decline</button></div></sc-if></article>')
done_row = ('<li class="vx-row" style="display: flex; flex-wrap: wrap; align-items: center; gap: 10px 14px; padding: 14px 10px; border-top: 1px solid var(--line2); border-radius: 12px">' + egg('w', 30) +
            '<div style="flex: 1 1 200px; min-width: 0"><p style="margin: 0; font-size: 15px; font-weight: 700">{{w.name}}</p><p style="margin: 2px 0 0; font-size: 13px; color: var(--sub)">{{w.sector}} · {{w.founderName}}</p></div>'
            '<sc-if value="{{w.hasDpiit}}" hint-placeholder-val="{{false}}"><a href="{{w.dpiitLink}}" target="_blank" rel="noopener noreferrer" style="font-size: 12.5px; font-weight: 700">{{w.dpiit}} ↗</a>'
            '<button type="button" class="vx-b {{w.dpiitCls}} vx-s" onClick="{{w.dpiitAct}}" aria-pressed="{{w.dpiitP}}">{{w.dpiitBtn}}</button></sc-if>'
            '<button type="button" class="vx-b vx-g vx-s" onClick="{{w.act}}">{{w.actLabel}}</button></li>')
linkbox = lambda hole, key: ('<div style="display: flex; flex-wrap: wrap; gap: 10px; align-items: center"><code style="flex: 1 1 220px; min-width: 0; padding: 12px 14px; border-radius: 12px; background: var(--soft); font-size: 12.5px; overflow-wrap: anywhere">{{' + hole + '}}</code>'
                             '<button type="button" class="vx-b vx-g" onClick="{{copy.' + key + '}}" aria-live="polite">{{copyLabel.' + key + '}}</button></div>')
CODE_CARD = card(
    '<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 18px 28px">'
    '<div style="flex: 1 1 260px; min-width: 0">' + eyebrow('Your join code') +
    '<p style="margin: 10px 0 6px; font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 40px; font-weight: 700; letter-spacing: 0.22em; overflow-wrap: anywhere">{{code.value}}</p>'
    '<p style="margin: 0; font-size: 13.5px; line-height: 1.55; color: var(--sub)">Founders at your institution enter this code on Venova to ask to join. You accept or decline each request here. Share it in your group, on a poster or at your next pitch night.</p></div>'
    '<div style="display: flex; flex-wrap: wrap; gap: 8px">'
    '<button type="button" class="vx-b vx-p vx-s" onClick="{{code.copy}}" aria-live="polite">{{code.copyLabel}}</button>'
    '<button type="button" class="vx-b vx-g vx-s" onClick="{{copy.founders}}">{{code.linkLabel}}</button></div></div>'
    '<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 8px 10px; margin-top: 16px; padding-top: 14px; border-top: 1px solid var(--line2)">'
    '<sc-if value="{{code.editClosed}}" hint-placeholder-val="{{true}}"><button type="button" class="vx-b vx-g vx-s" onClick="{{code.openEdit}}">Choose your own code</button>'
    '<sc-if value="{{code.regenClosed}}" hint-placeholder-val="{{true}}"><button type="button" class="vx-b vx-g vx-s" onClick="{{code.openRegen}}">Make a new code</button></sc-if>'
    '<sc-if value="{{code.regenOpen}}" hint-placeholder-val="{{false}}"><span style="font-size: 13.5px; font-weight: 700">The old code stops working. Sure?</span><button type="button" class="vx-b vx-p vx-s" onClick="{{code.regen}}">Make a new code</button><button type="button" class="vx-b vx-g vx-s" onClick="{{code.closeRegen}}">Cancel</button></sc-if></sc-if>'
    '<sc-if value="{{code.editOpen}}" hint-placeholder-val="{{false}}"><input class="vx-in vx-code" aria-label="Your own code" value="{{code.draft}}" onChange="{{code.onDraft}}" onKeyDown="{{code.key}}" maxlength="12" spellcheck="false" placeholder="ECELLVIT" style="flex: 1 1 200px; max-width: 280px; min-height: 44px; font-size: 18px !important">'
    '<button type="button" class="vx-b vx-p vx-s" onClick="{{code.save}}" disabled="{{code.saveDis}}">Save code</button><button type="button" class="vx-b vx-g vx-s" onClick="{{code.closeEdit}}">Cancel</button>'
    '<p class="vx-hint" style="flex-basis: 100%">4 to 12 letters or numbers, like your E-Cell\'s short name. The old code stops working.</p></sc-if>'
    '</div>', pad='24px 26px')
grid = 'display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 18px'
verify = page('verify', CODE_CARD + vtabs + '''
<sc-if value="{{vIs.waiting}}" hint-placeholder-val="{{true}}">
<p style="margin: 0; max-width: 720px; font-size: 14px; line-height: 1.55; color: var(--sub)">Accept a startup when its founders really study or work at your institution and the startup is real. Accepting verifies it: investors see your name on its profile, and it adds 15 to its readiness.</p>
<div style="''' + grid + '''"><sc-for list="{{waitList}}" as="w" hint-placeholder-count="3">''' + wait_card + '''</sc-for></div>
<sc-if value="{{waitEmpty}}" hint-placeholder-val="{{false}}">''' + card('<p style="margin: 0 0 6px; font-size: 15px; font-weight: 700">No requests right now</p><p style="margin: 0; font-size: 13.5px; line-height: 1.55; color: var(--sub)">When a founder enters your code {{code.value}}, their request shows up here, and you get an update.</p>') + '''</sc-if>
</sc-if>
<sc-if value="{{vIs.verified}}" hint-placeholder-val="{{false}}">''' + card('<ul style="margin: 0; padding: 0; list-style: none"><sc-for list="{{verList}}" as="w" hint-placeholder-count="5">' + done_row + '</sc-for></ul><sc-if value="{{noVer}}" hint-placeholder-val="{{false}}">' + EMPTY('Nobody verified yet.') + '</sc-if>', pad='10px 14px') + '''</sc-if>
<sc-if value="{{vIs.declined}}" hint-placeholder-val="{{false}}">''' + card('<ul style="margin: 0; padding: 0; list-style: none"><sc-for list="{{decList}}" as="w" hint-placeholder-count="1">' + done_row + '</sc-for></ul><sc-if value="{{noDec}}" hint-placeholder-val="{{false}}">' + EMPTY('Nobody declined.') + '</sc-if>', pad='10px 14px') + '''</sc-if>''')

# ------------------------------------------------------------------ introductions
chip_btn = '<button type="button" class="vx-chip" aria-pressed="{{c.pressed}}" onClick="{{c.pick}}">{{c.t}}</button>'
ask_card = ('<article class="vx-card" style="padding: 20px 22px; display: flex; flex-direction: column; gap: 12px">'
            '<div style="display: flex; align-items: center; gap: 14px">' + ring('{{a.score}}', size=46) +
            '<div style="min-width: 0"><h3 style="margin: 0; font-size: 16px; font-weight: 700; overflow-wrap: anywhere">{{a.startup}} → {{a.investor}}</h3><p style="margin: 3px 0 0; font-size: 13px; color: var(--sub)">{{a.line}} · asked {{a.ago}}</p></div></div>'
            '<div style="padding: 12px 14px; border-radius: 14px; background: var(--chip); color: var(--chip-ink)"><p style="margin: 0; font-size: 11.5px; font-weight: 700; letter-spacing: 0.1em; text-transform: uppercase">Their note</p><p style="margin: 5px 0 0; font-size: 14px; line-height: 1.5; white-space: pre-wrap">{{a.note}}</p></div>'
            '<sc-if value="{{a.writing}}" hint-placeholder-val="{{true}}"><label style="display: flex; flex-direction: column; gap: 6px; font-size: 13px; font-weight: 700">Your note to {{a.investor}}'
            '<textarea class="vx-in" value="{{a.draft}}" onChange="{{a.onDraft}}" maxlength="400" placeholder="Why you back this team, in a line or two. The investor reads this before anything else." style="min-height: 80px"></textarea></label>'
            '<div style="display: flex; flex-wrap: wrap; gap: 8px"><button type="button" class="vx-b vx-p vx-s" onClick="{{a.introduce}}" disabled="{{a.introDis}}">Introduce</button><button type="button" class="vx-b vx-g vx-s" onClick="{{a.startNo}}">Not now</button></div></sc-if>'
            '<sc-if value="{{a.saying}}" hint-placeholder-val="{{false}}"><p style="margin: 0; font-size: 14px; font-weight: 700">Tell them what to work on. They see this, never a silent no.</p>'
            '<div style="display: flex; flex-wrap: wrap; gap: 8px"><sc-for list="{{a.reasons}}" as="c" hint-placeholder-count="4">' + chip_btn + '</sc-for></div>'
            '<div style="display: flex; flex-wrap: wrap; gap: 8px"><button type="button" class="vx-b vx-p vx-s" onClick="{{a.sendNo}}" disabled="{{a.noDis}}">Send</button><button type="button" class="vx-b vx-g vx-s" onClick="{{a.cancelNo}}">Back</button></div></sc-if></article>')
fit_row = ('<li><button type="button" class="vx-row" aria-pressed="{{i.pressed}}" onClick="{{i.pick}}" style="display: flex; flex-wrap: wrap; align-items: center; gap: 10px 14px; width: 100%; padding: 12px; border: 0; border-radius: 14px; background: {{i.bg}}; color: var(--ink); font: inherit; text-align: left; cursor: pointer">'
           + ring('{{i.score}}', size=40) +
           '<span style="flex: 1 1 180px; min-width: 0"><span style="display: block; font-size: 14.5px; font-weight: 700">{{i.name}}</span><span style="display: block; margin-top: 2px; font-size: 12.5px; color: var(--sub)">{{i.line}}</span></span>'
           '<sc-for list="{{i.tags}}" as="g" hint-placeholder-count="1"><span class="vx-tag" style="background: var(--chip); color: var(--chip-ink)">{{g}}</span></sc-for></button></li>')
made_row = ('<li style="display: flex; flex-wrap: wrap; align-items: center; gap: 8px 14px; padding: 12px 0; border-top: 1px solid var(--line2)">'
            '<div style="flex: 1 1 220px; min-width: 0"><p style="margin: 0; font-size: 14.5px; font-weight: 700; overflow-wrap: anywhere">{{m.startup}} → {{m.investor}}</p><p style="margin: 2px 0 0; font-size: 12.5px; color: var(--sub)">Introduced {{m.ago}}</p></div>'
            '<span class="vx-tag" style="background: {{m.bg}}; color: {{m.fg}}">{{m.status}}</span></li>')
intros = page('intros', '''
''' + card('<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 16px 28px"><div style="flex: 1 1 320px; min-width: 0">' + eyebrow('Introductions') +
           '<h2 style="margin: 8px 0 6px; ' + SERIF + '; font-size: 26px; letter-spacing: -0.02em">Vouch for your founders</h2>'
           '<p style="margin: 0; font-size: 14px; line-height: 1.6; color: var(--sub)">An intro from you puts a verified startup at the top of an investor’s requests, with your note above the founder’s. Investors who only take intros can be reached no other way. Keep them rare and meant.</p></div>'
           '<div style="display: flex; gap: 10px">' + kpi('{{introsLeft}}', 'intros left this week') + kpi('{{askCount}}', 'founders asking') + '</div></div>', pad='24px 26px') + '''
''' + h2('Asked by your founders', 19) + '''
<div style="''' + 'display: grid; grid-template-columns: repeat(auto-fill, minmax(320px, 1fr)); gap: 18px' + '''"><sc-for list="{{askCards}}" as="a" hint-placeholder-count="2">''' + ask_card + '''</sc-for></div>
<sc-if value="{{noAsks}}" hint-placeholder-val="{{false}}">''' + EMPTY('No asks right now. Verified founders ask you from an investor’s card in their matches.') + '''</sc-if>
<div style="display: flex; flex-wrap: wrap; gap: 22px; align-items: flex-start">
''' + card(h2('Introduce on your own', 19) + '<p style="margin: 6px 0 12px; font-size: 13.5px; line-height: 1.5; color: var(--sub)">Pick a verified startup to see the investors it fits best and has not reached yet. Your network comes first.</p>'
           '<div role="group" aria-label="Startup" style="display: flex; flex-wrap: wrap; gap: 8px"><sc-for list="{{ownStartups}}" as="c" hint-placeholder-count="4">' + chip_btn + '</sc-for></div>'
           '<sc-if value="{{noOwn}}" hint-placeholder-val="{{false}}"><p class="vx-hint" style="margin-top: 10px">Verify a startup on Join requests first.</p></sc-if>'
           '<sc-if value="{{own.on}}" hint-placeholder-val="{{false}}"><ul style="margin: 14px 0 0; padding: 0; list-style: none; display: flex; flex-direction: column; gap: 4px"><sc-for list="{{own.fits}}" as="i" hint-placeholder-count="3">' + fit_row + '</sc-for></ul>'
           '<sc-if value="{{own.noFits}}" hint-placeholder-val="{{false}}"><p class="vx-hint" style="margin-top: 10px">{{own.name}} has reached every investor it fits, or none fit yet.</p></sc-if>'
           '<sc-if value="{{own.picked}}" hint-placeholder-val="{{false}}"><label style="display: flex; flex-direction: column; gap: 6px; margin-top: 14px; font-size: 13px; font-weight: 700">Your note to {{own.invName}}'
           '<textarea class="vx-in" value="{{own.draft}}" onChange="{{own.onDraft}}" maxlength="400" placeholder="Why you back {{own.name}}, in a line or two." style="min-height: 80px"></textarea></label>'
           '<button type="button" class="vx-b vx-p" onClick="{{own.send}}" disabled="{{own.dis}}" style="margin-top: 12px">Introduce {{own.name}}</button></sc-if></sc-if>', extra='; flex: 3 1 420px; min-width: 0') + '''
''' + card(h2('Your recent intros', 19) + '<ul style="margin: 8px 0 0; padding: 0; list-style: none"><sc-for list="{{madeList}}" as="m" hint-placeholder-count="3">' + made_row + '</sc-for></ul>'
           '<sc-if value="{{noMade}}" hint-placeholder-val="{{false}}">' + EMPTY('Your intros and how investors answered show up here.') + '</sc-if>', extra='; flex: 2 1 280px; min-width: 0') + '''
</div>''')

# ------------------------------------------------------------------ investor network
inv_row = ('<li style="display: flex; flex-wrap: wrap; align-items: center; gap: 10px 14px; padding: 14px 0; border-top: 1px solid var(--line2)">'
           '<span aria-hidden="true" style="width: 40px; height: 40px; border-radius: 50%; background: var(--chip); color: var(--chip-ink); display: flex; align-items: center; justify-content: center; ' + SERIF + '; font-size: 14px; flex-shrink: 0">{{i.ini}}</span>'
           '<div style="flex: 1 1 200px; min-width: 0"><p style="margin: 0; font-size: 15px; font-weight: 700; overflow-wrap: anywhere">{{i.name}}</p><p style="margin: 2px 0 0; font-size: 13px; color: var(--sub)">{{i.sub}}</p></div>'
           '<span style="padding: 4px 11px; border-radius: 999px; background: {{i.bg}}; color: {{i.fg}}; font-size: 12px; font-weight: 700">{{i.status}}</span></li>')
network = page('network', '''
<div style="display: flex; flex-wrap: wrap; gap: 22px; align-items: flex-start">
<div style="flex: 2 1 320px; min-width: 0; display: flex; flex-direction: column; gap: 22px">
''' + card(h2('Share your investor link', 19) + '<p style="margin: 6px 0 12px; font-size: 13.5px; line-height: 1.5; color: var(--sub)">Angels, alumni and funds who join through it follow you straight away and get your demo days.</p>' + linkbox('investorLink', 'investors')) + '''
''' + card(h2('Add an investor by email', 19) + '<p style="margin: 6px 0 14px; font-size: 13.5px; line-height: 1.5; color: var(--sub)">If they are already on Venova, they follow you now. If not, they follow you as soon as they sign up with this email. Venova does not email them, so send them your link too.</p>'
           '<label style="display: flex; flex-direction: column; gap: 6px; font-size: 13px; font-weight: 700">Their email<input class="vx-in" type="email" value="{{email}}" onChange="{{onEmail}}" placeholder="name@example.com"></label>'
           '<button type="button" class="vx-b vx-p" onClick="{{sendInvite}}" disabled="{{inviteDis}}" style="margin-top: 14px">Add to my network</button>') + '''
</div>
''' + card(head('Your network · {{netCount}}') + '<ul style="margin: 0; padding: 0; list-style: none"><sc-for list="{{netList}}" as="i" hint-placeholder-count="4">' + inv_row + '</sc-for></ul>'
           '<sc-if value="{{noNet}}" hint-placeholder-val="{{false}}">' + EMPTY('No investors yet. Share your link with the angels and alumni who come to your events.') + '</sc-if>', extra='; flex: 3 1 400px; min-width: 0') + '''
</div>''')

# ------------------------------------------------------------------ demo days
line_li = ('<li style="display: flex; align-items: center; gap: 12px; padding: 12px 0; border-top: 1px solid var(--line2)">'
           '<span style="width: 28px; ' + SERIF + '; font-size: 15px; color: var(--acc-ink)">{{l.n}}</span>' + egg('l', 26) +
           '<div style="flex: 1; min-width: 0"><p style="margin: 0; font-size: 14.5px; font-weight: 700">{{l.name}}</p><p style="margin: 2px 0 0; font-size: 12.5px; color: var(--sub)">{{l.sector}} · readiness {{l.score}}</p></div>'
           '<button type="button" class="vx-b vx-g vx-s" onClick="{{l.remove}}" aria-label="Remove {{l.name}}">Remove</button></li>')
add_chip = '<button type="button" class="vx-chip" onClick="{{a.add}}" disabled="{{a.dis}}">+ {{a.name}} · {{a.score}}</button>'
rsvp_li = ('<li style="display: flex; align-items: center; gap: 12px; padding: 12px 0; border-top: 1px solid var(--line2)">'
           '<span style="flex: 1; min-width: 0; font-size: 14px; font-weight: 600">{{r.name}}</span><span style="padding: 4px 11px; border-radius: 999px; background: {{r.bg}}; color: {{r.fg}}; font-size: 12px; font-weight: 700">{{r.status}}</span></li>')
dtab = '<button type="button" class="vx-tab" aria-pressed="{{t.pressed}}" onClick="{{t.pick}}">{{t.label}}</button>'
plan_form = card(h2('{{planTitle}}', 19) + '<p style="margin: 6px 0 14px; font-size: 13.5px; line-height: 1.5; color: var(--sub)">Pick a date, build the line-up from your verified startups, then send it to the investors who follow you.</p>'
                 '<div style="display: flex; flex-wrap: wrap; gap: 8px"><input class="vx-in" type="text" maxlength="80" placeholder="Winter demo day" aria-label="Title" value="{{nTitle}}" onChange="{{onNTitle}}" style="flex: 2 1 200px">'
                 '<input class="vx-in" type="text" maxlength="120" placeholder="Where (optional)" aria-label="Where" value="{{nVenue}}" onChange="{{onNVenue}}" style="flex: 2 1 200px">'
                 '<input class="vx-in" type="date" aria-label="Date" value="{{nDate}}" onChange="{{onNDate}}" style="flex: 1 1 150px"><input class="vx-in" type="time" aria-label="Time" value="{{nTime}}" onChange="{{onNTime}}" style="flex: 1 1 120px"></div>'
                 '<div style="display: flex; flex-wrap: wrap; gap: 10px; margin-top: 14px"><button type="button" class="vx-b vx-p" onClick="{{createDay}}" disabled="{{createDis}}">Plan it</button>'
                 '<sc-if value="{{hasDays}}" hint-placeholder-val="{{false}}"><button type="button" class="vx-b vx-g" onClick="{{closePlan}}">Cancel</button></sc-if></div>')
demo = page('demo', '''
<sc-if value="{{showPlan}}" hint-placeholder-val="{{false}}">''' + plan_form + '''</sc-if>
<sc-if value="{{hasDays}}" hint-placeholder-val="{{true}}">
<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 10px"><div role="group" aria-label="Demo days" style="display: flex; flex-wrap: wrap; gap: 4px; padding: 4px; border-radius: 999px; background: var(--soft)"><sc-for list="{{dayTabs}}" as="t" hint-placeholder-count="2">''' + dtab + '''</sc-for></div>
<sc-if value="{{notPlanning}}" hint-placeholder-val="{{true}}"><button type="button" class="vx-b vx-g vx-s" onClick="{{openPlan}}">Plan another</button></sc-if></div>
<div style="display: flex; flex-wrap: wrap; gap: 22px; align-items: flex-start">
<section class="vx-card" style="flex: 3 1 440px; min-width: 0; padding: 24px 26px">
<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 16px">
<div style="width: 64px; padding: 10px 0; border-radius: 16px; background: var(--chip); color: var(--chip-ink); text-align: center"><span style="display: block; font-size: 12px; font-weight: 700">{{dd.mon}}</span><span style="display: block; ''' + SERIF + '''; font-size: 26px">{{dd.n}}</span></div>
<div style="flex: 1 1 200px; min-width: 0"><h2 style="margin: 0; ''' + SERIF + '''; font-size: 24px">{{dd.title}}</h2><p style="margin: 3px 0 0; font-size: 14px; color: var(--sub)">{{dd.when}}{{dd.venueShown}}</p></div>
<button type="button" class="vx-b vx-p vx-s" onClick="{{share}}" disabled="{{dd.shared}}">{{shareLabel}}</button></div>
<h3 style="margin: 22px 0 4px; font-size: 15px; font-weight: 700">Line-up · {{lineupCount}} of 10</h3>
<ol style="margin: 0; padding: 0; list-style: none"><sc-for list="{{lineup}}" as="l" hint-placeholder-count="6">''' + line_li + '''</sc-for></ol>
<sc-if value="{{noLineup}}" hint-placeholder-val="{{false}}"><p style="margin: 8px 0 0; font-size: 13.5px; color: var(--sub)">Nobody in the line-up yet.</p></sc-if>
<div style="margin-top: 16px; padding-top: 16px; border-top: 1px solid var(--line2)"><p style="margin: 0 0 10px; font-size: 13.5px; font-weight: 700">Add a verified startup</p>
<div style="display: flex; flex-wrap: wrap; gap: 8px"><sc-for list="{{addable}}" as="a" hint-placeholder-count="3">''' + add_chip + '''</sc-for></div>
<sc-if value="{{addEmpty}}" hint-placeholder-val="{{false}}"><p style="margin: 0; font-size: 13px; color: var(--sub)">Every verified startup is already in, or nobody is verified yet.</p></sc-if></div>
<button type="button" onClick="{{delDay}}" style="margin-top: 18px; padding: 0; border: 0; background: transparent; color: var(--sub); font: inherit; font-size: 13px; text-decoration: underline; cursor: pointer">Remove this demo day</button>
</section>
''' + card(h2('Investors coming', 19) + '<div style="display: flex; gap: 10px; margin: 14px 0 6px"><div style="flex: 1; padding: 12px 14px; border-radius: 14px; background: var(--soft)"><p style="margin: 0; ' + SERIF + '; font-size: 26px">{{goingN}}</p><p style="margin: 2px 0 0; font-size: 12.5px; color: var(--sub)">Going</p></div>'
           '<div style="flex: 1; padding: 12px 14px; border-radius: 14px; background: var(--soft)"><p style="margin: 0; ' + SERIF + '; font-size: 26px">{{maybeN}}</p><p style="margin: 2px 0 0; font-size: 12.5px; color: var(--sub)">Maybe</p></div></div>'
           '<ul style="margin: 0; padding: 0; list-style: none"><sc-for list="{{rsvps}}" as="r" hint-placeholder-count="4">' + rsvp_li + '</sc-for></ul>'
           '<sc-if value="{{noRsvp}}" hint-placeholder-val="{{false}}"><p style="margin: 8px 0 0; font-size: 13.5px; color: var(--sub)">No answers yet. Investors who follow you RSVP from their own Venova login once you send the line-up.</p></sc-if>', extra='; flex: 2 1 280px; min-width: 0') + '''
</div>
</sc-if>''')

# ------------------------------------------------------------------ insights
vbar = ('<div style="flex: 1; min-width: 0; height: 100%; display: flex; flex-direction: column; justify-content: flex-end; align-items: center; gap: 6px" onMouseEnter="{{b.hover}}" onMouseLeave="{{clearHover}}">'
        '<span style="font-size: 12.5px; font-weight: 700; color: var(--ink)">{{b.v}}</span>'
        '<span style="display: block; width: 100%; max-width: 44px; height: {{b.h}}%; min-height: 2px; border-radius: 4px 4px 0 0; background: {{b.col}}; transition: background .15s"></span></div>')
hbar = ('<li style="display: grid; grid-template-columns: 96px minmax(0, 1fr) 28px; align-items: center; gap: 12px; padding: 7px 0">'
        '<span style="font-size: 13.5px; font-weight: 600">{{b.k}}</span><span style="display: block; height: 14px; border-radius: 0 4px 4px 0; background: var(--track)"><span style="display: block; width: {{b.w}}%; height: 100%; border-radius: 0 4px 4px 0; background: {{b.col}}"></span></span>'
        '<span style="font-size: 13px; font-weight: 700; text-align: right">{{b.v}}</span></li>')
insights = page('insights', '''
<div style="display: flex; flex-wrap: wrap; gap: 22px; align-items: stretch">
<section class="vx-card" aria-label="Requests sent by month" style="flex: 3 1 420px; min-width: 0; padding: 22px 26px">
''' + h2('Requests your startups sent', 19) + '''
<p style="margin: 6px 0 0; min-height: 20px; font-size: 13.5px; color: var(--sub)" aria-live="polite">{{hoverText}}</p>
<div style="display: flex; align-items: flex-end; gap: 14px; height: 220px; margin-top: 12px; padding-bottom: 8px; border-bottom: 1px solid var(--line)"><sc-for list="{{months}}" as="b" hint-placeholder-count="6">''' + vbar + '''</sc-for></div>
<div style="display: flex; gap: 14px; margin-top: 8px"><sc-for list="{{months}}" as="b" hint-placeholder-count="6"><span style="flex: 1; text-align: center; font-size: 12.5px; color: var(--sub)">{{b.k}}</span></sc-for></div>
</section>
<div style="flex: 2 1 300px; min-width: 0; display: flex; flex-direction: column; gap: 22px">
''' + card(h2('Readiness across the cohort', 19) + '<ul style="margin: 12px 0 0; padding: 0; list-style: none"><sc-for list="{{stageBars}}" as="b" hint-placeholder-count="4">' + hbar + '</sc-for></ul>') + '''
''' + card(h2('Sectors', 19) + '<ul style="margin: 12px 0 0; padding: 0; list-style: none"><sc-for list="{{sectorBars}}" as="b" hint-placeholder-count="6">' + hbar + '</sc-for></ul><sc-if value="{{noSectors}}" hint-placeholder-val="{{false}}"><p style="margin: 10px 0 0; font-size: 13.5px; color: var(--sub)">No startups yet.</p></sc-if>') + '''
</div>
</div>
<div style="display: flex; flex-wrap: wrap; gap: 14px">''' + kpi('{{acceptRate}}', 'Requests accepted by investors') + kpi('{{replyDays}}', 'Average time to an investor reply') + kpi('{{meetCount}}', 'Investor calls booked') + '''</div>''')

# ------------------------------------------------------------------ profile
def bstat(lab, val):
    return (f'<div style="min-width: 0; padding: 12px 14px; border-radius: 16px; background: var(--tile)"><p style="margin: 0; font-size: 11.5px; font-weight: 700; letter-spacing: 0.06em; text-transform: uppercase; color: var(--sub)">{lab}</p>'
            f'<p style="margin: 4px 0 0; {SERIF}; font-size: 20px">{val}</p></div>')


seg = lambda hole: (f'<div role="group" style="display: flex; flex-wrap: wrap; gap: 8px; margin-top: 10px"><sc-for list="{{{{{hole}}}}}" as="c" hint-placeholder-count="4">'
                    '<button type="button" class="vx-chip" aria-pressed="{{c.pressed}}" onClick="{{c.pick}}">{{c.t}}</button></sc-for></div>')
profile = page('profile', '''
<section aria-label="Your hub" style="position: relative; overflow: hidden; display: flex; flex-wrap: wrap; align-items: center; gap: 22px 30px; padding: 28px 30px; border-radius: 28px; border: 1px solid var(--line); background: var(--sigE)">
''' + EMBLEM(88) + '''
<div style="flex: 1 1 240px; min-width: 0">''' + eyebrow('E-Cell or incubator') + '''
<h2 style="margin: 6px 0 4px; ''' + SERIF + '''; font-size: 30px; letter-spacing: -0.02em; overflow-wrap: anywhere">{{hub.name}}</h2>
<p style="margin: 0; font-size: 15px; color: var(--sub)">{{hub.longLine}}</p>
<p style="margin: 10px 0 0; display: inline-flex; align-items: center; gap: 6px; font-size: 13px; font-weight: 700">''' + SHIELD + ''' On Venova since {{hub.since}}</p></div>
<div style="flex: 1 1 320px; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px">''' + bstat('Startups', '{{cohortCount}}') + bstat('Verified', '{{verCount}}') + bstat('Investors', '{{netCount}}') + bstat('Next demo day', '{{nextDemoShort}}') + '''</div>
</section>
<div style="display: flex; flex-wrap: wrap; gap: 22px; align-items: flex-start">
<div style="flex: 3 1 440px; min-width: 0; display: flex; flex-direction: column; gap: 22px">
''' + card(h2('What you are', 19) + '<p style="margin: 6px 0 0; font-size: 13.5px; line-height: 1.5; color: var(--sub)">Venova works for any E-Cell or incubator, big or small, at a college, school, university or institute.</p>'
           '<p style="margin: 16px 0 0; font-size: 14px; font-weight: 700">Your hub is</p>' + seg('kindChips') + '<p style="margin: 16px 0 0; font-size: 14px; font-weight: 700">It belongs to a</p>' + seg('instChips')) + '''
''' + card(h2('About your hub', 19) + '<p style="margin: 6px 0 8px; font-size: 13.5px; color: var(--sub)">Founders and investors see this on your public page.</p>' + prof_rows('hubRows'), pad='20px 18px 10px') + '''
</div>
<div style="flex: 2 1 280px; min-width: 0; display: flex; flex-direction: column; gap: 22px">
''' + card(label('Your public page') + '<div style="margin-top: 12px; padding: 18px; border-radius: 18px; background: var(--sigE); border: 1px solid var(--line)">'
           '<div style="display: flex; align-items: center; gap: 12px">' + EMBLEM(44) + '<div style="min-width: 0"><p style="margin: 0; ' + SERIF + '; font-size: 18px; overflow-wrap: anywhere">{{hub.name}}</p><p style="margin: 2px 0 0; font-size: 12.5px; color: var(--sub)">{{hub.shortLine}}</p></div></div>'
           '<p style="margin: 12px 0 0; font-size: 13.5px; line-height: 1.5">{{hub.aboutShown}}</p></div>'
           '<div style="display: flex; align-items: center; gap: 14px; margin-top: 16px"><div style="flex: 1; min-width: 0"><p style="margin: 0; font-size: 14.5px; font-weight: 700">{{pubTitle}}</p><p style="margin: 3px 0 0; font-size: 13px; line-height: 1.45; color: var(--sub)">{{pubText}}</p></div>'
           '<button type="button" class="vx-sw" role="switch" aria-checked="{{pubOn}}" aria-label="Public page" onClick="{{togglePub}}"></button></div>') + '''
''' + email_card('Verify your institute email', 'Founders and investors see a verified badge with your institution’s domain, so they know this E-Cell is real.', 'Institute') + '''
''' + card(h2('You', 19) + prof_rows('meRows', 90) + '<button type="button" class="vx-b vx-g vx-s" onClick="{{go.team}}" style="margin-top: 12px">Manage your team</button>', pad='20px 18px 14px') + '''
</div>
</div>''')

# ------------------------------------------------------------------ team and settings
team_li = ('<li style="display: flex; align-items: center; gap: 12px; padding: 12px 0; border-top: 1px solid var(--line2)">'
           '<span aria-hidden="true" style="width: 38px; height: 38px; border-radius: 50%; background: var(--chip); color: var(--chip-ink); display: flex; align-items: center; justify-content: center; ' + SERIF + '; font-size: 13px; flex-shrink: 0">{{m.ini}}</span>'
           '<div style="flex: 1; min-width: 0"><p style="margin: 0; font-size: 14.5px; font-weight: 700; overflow-wrap: anywhere">{{m.name}}</p><p style="margin: 2px 0 0; font-size: 12.5px; color: var(--sub); overflow-wrap: anywhere">{{m.sub}}</p></div></li>')
team = page('team', '''
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(340px, 1fr)); gap: 22px; align-items: start">
''' + card(h2('Your team', 19) + '<ul style="margin: 10px 0 0; padding: 0; list-style: none"><sc-for list="{{teamList}}" as="m" hint-placeholder-count="3">' + team_li + '</sc-for></ul>'
           '<div style="margin-top: 14px; padding-top: 14px; border-top: 1px solid var(--line2)"><p style="margin: 0 0 10px; font-size: 14px; font-weight: 700">Add a teammate</p><div style="display: flex; flex-wrap: wrap; gap: 10px"><label style="flex: 1 1 200px"><span style="position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0)">Teammate email</span>'
           '<input class="vx-in" type="email" value="{{mate}}" onChange="{{onMate}}" placeholder="Teammate’s email"></label><button type="button" class="vx-b vx-p" onClick="{{addMate}}" disabled="{{mateDis}}">Add</button></div>'
           '<p style="margin: 12px 0 8px; font-size: 13px; line-height: 1.5; color: var(--sub)">Then send them this link. They sign up with the same email and join your team.</p>' + linkbox('teamLink', 'team') + '</div>') + '''
<div style="display: flex; flex-direction: column; gap: 22px">
''' + theme_card() + '''
''' + account_card() + '''
''' + legal_card() + '''
</div>
</div>''')

MAIN = '\n'.join([home, verify, intros, network, demo, insights, profile, team])

SCRIPT = r'''class Component extends DCLogic {
''' + JS_COMMON + r'''
  copyVals(links) {
    var self = this, st = this.state || {}, copied = st.copied || '';
    var origin = ''; try { origin = window.location.origin; } catch (e) {}
    var full = {}; Object.keys(links || {}).forEach(function (k) { full[k] = origin + links[k]; });
    var copy = {}, lab = {};
    Object.keys(full).forEach(function (k) {
      lab[k] = copied === k ? 'Copied' : 'Copy link';
      copy[k] = function () {
        try { navigator.clipboard.writeText(full[k]).catch(function () {}); } catch (e) {}
        self.setState({ copied: k }); clearTimeout(self._ct); self._ct = setTimeout(function () { self.setState({ copied: '' }); }, 2500);
      };
    });
    return { copy: copy, copyLabel: lab, founderLink: full.founders, investorLink: full.investors, teamLink: full.team };
  }
  renderVals() {
    var self = this, st = this.state || {}, d = this.props.data || {};
    var v = this.nav([['home', ''], ['verify', 'Join requests'], ['intros', 'Introductions'], ['network', 'Investor network'], ['demo', 'Demo days'], ['insights', 'Insights'], ['profile', 'Profile'], ['team', 'Team and settings']]);
    Object.assign(v, this.accountVals(), this.copyVals(d.links), this.noticeVals({ home: v.go.home, verify: v.go.verify, intros: v.go.intros, demo: v.go.demo, network: v.go.network }));
    var me = d.me || {}, H = d.hub || {}, C = d.cohort || [], DEC = d.declined || [], I = d.insights || {};
    v.me = me;
    var hour = Number(new Intl.DateTimeFormat('en-IN', { hour: 'numeric', hour12: false, timeZone: 'Asia/Kolkata' }).format(new Date()));
    v.greeting = hour < 12 ? 'Good morning' : hour < 17 ? 'Good afternoon' : 'Good evening';
    v.today = new Intl.DateTimeFormat('en-IN', { weekday: 'long', day: 'numeric', month: 'long', timeZone: 'Asia/Kolkata' }).format(new Date());
    var inst = [H.instType, H.institution].filter(Boolean).join(' · ');
    v.hub = { name: H.name, since: H.since,
      kindLine: [H.kind, [H.instType ? H.instType.toLowerCase() : '', H.city].filter(Boolean).join(', ')].filter(Boolean).join(' · '),
      longLine: [H.kind + (H.institution ? ' at ' + H.institution : ''), H.city].filter(Boolean).join(' · '),
      shortLine: [H.kind, H.institution || H.instType].filter(Boolean).join(' · '),
      aboutShown: H.about || 'Add a line about what you do for founders.' };

    var STAGES = [['Raw', '0 to 39', '#F8E7A8', 6.5], ['Setting', '40 to 64', '#F6C453', 8], ['Jammy', '65 to 84', '#F2A33A', 9.5], ['Set', '85 and up', '#E9800E', 10.5]];
    var stageOf = function (s) { return s >= 85 ? 3 : s >= 65 ? 2 : s >= 40 ? 1 : 0; };
    var eggOf = function (s) { var g = STAGES[stageOf(s)]; return { col: g[2], ys: (g[3] / 10).toFixed(2) }; };
    var waiting = C.filter(function (c) { return c.status === 'waiting' || c.status === 'asked'; });
    var verified = C.filter(function (c) { return c.status === 'verified'; });
    v.cohortCount = C.length; v.verCount = verified.length; v.waitCount = waiting.length; v.waitBadge = waiting.length || '';
    v.sentMonth = I.sentMonth || 0; v.meetCount = I.meetings || 0;
    var sel = (C.filter(function (c) { return c.id === st.sel; })[0] || waiting[0] || C[0]) || null;

    // demo days
    var DAYS = d.demoDays || [], UP = DAYS.filter(function (x) { return x.upcoming; });
    var next = UP[0];
    v.nextDemoLine = next ? 'Next demo day · ' + next.when.split(',')[0] + ', ' + next.n + ' ' + next.mon.charAt(0) + next.mon.slice(1).toLowerCase() : 'No demo day planned';
    v.nextDemoShort = next ? next.n + ' ' + next.mon.charAt(0) + next.mon.slice(1).toLowerCase() : 'None yet';

    // hatchery
    v.cols = STAGES.map(function (g, gi) {
      var items = C.filter(function (c) { return stageOf(c.score) === gi; }).sort(function (a, b) { return a.score - b.score; }).map(function (c) {
        var w = c.status !== 'verified';
        return Object.assign(eggOf(c.score), { name: c.name, sector: c.sector, score: c.score, vword: w ? (c.status === 'asked' ? 'Asked for more' : 'Waiting on you') : 'Verified', vcol: w ? 'var(--acc-ink)' : 'var(--sub)',
          pressed: sel && c.id === sel.id ? 'true' : 'false', bd: sel && c.id === sel.id ? 'var(--acc)' : 'var(--line)', pick: function () { self.setState({ sel: c.id }); } });
      });
      return { name: g[0], range: g[1], col: g[2], count: items.length, items: items, empty: items.length === 0 };
    });
    var toDetail = function () { try { var el = document.getElementById('vx-detail'); if (el) el.scrollIntoView({ behavior: 'smooth', block: 'start' }); } catch (e) {} };
    v.eg = {};
    for (var ei = 0; ei < 14; ei++) {
      (function (i) {
        var c = C[i];
        if (!c) { v.eg['e' + i] = { disp: 'none', label: '', pressed: 'false', pick: function () {}, key: function () {}, ringOp: 0, ys: 1, col: '#F6C453', selOp: 0 }; return; }
        var w = c.status !== 'verified', pick = function () { self.setState({ sel: c.id }); setTimeout(toDetail, 60); };
        v.eg['e' + i] = Object.assign(eggOf(c.score), { disp: 'inline', label: c.name + ', readiness ' + c.score + (w ? ', waiting on you' : ''), pressed: sel && c.id === sel.id ? 'true' : 'false',
          pick: pick, key: function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); pick(); } }, ringOp: w ? 1 : 0, selOp: sel && c.id === sel.id ? 1 : 0 });
      })(ei);
    }
    v.emptyNest = C.length === 0; v.moreEggs = C.length > 14; v.moreEggsText = '+' + (C.length - 14) + ' more in the hatchery below';
    v.hasSel = !!sel;
    if (sel) {
      var inLine = next && next.lineup.indexOf(sel.id) >= 0;
      v.d = Object.assign(eggOf(sel.score), { name: sel.name, sector: sel.sector, founderName: sel.founderName, score: sel.score, word: sel.word,
        missing: sel.missing, complete: !sel.missing.length,
        reqText: sel.req + (sel.req === 1 ? ' request sent' : ' requests sent'), meetText: sel.meet + (sel.meet === 1 ? ' investor call' : ' investor calls'),
        waiting: sel.status !== 'verified', verify: function () { self.run('verify', { startupId: sel.id }); },
        lineLabel: !next ? 'Plan a demo day first' : inLine ? 'In the line-up · remove' : sel.status !== 'verified' ? 'Accept them first to add to demo day' : 'Add to ' + next.title,
        lineCls: inLine ? 'vx-g' : 'vx-p', lineDis: !!next && !inLine && sel.status !== 'verified',
        toggleLine: function () { if (!next) { v.go.demo(); return; } self.run('lineupToggle', { demoDayId: next.id, startupId: sel.id }, ''); },
        nudgeDis: sel.missing.filter(function (m) { return m !== 'Your verification'; }).length === 0,
        nudge: function () { self.run('nudge', { startupId: sel.id }); } });
    } else v.d = {};
    var words = ['No', 'One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine', 'Ten', 'Eleven', 'Twelve', 'Thirteen', 'Fourteen'];
    var nW = waiting.length;
    v.heroLine = C.length ? (words[C.length] || C.length) + (C.length === 1 ? ' startup is' : ' startups are') + ' in your nest. ' + (nW ? nW + (nW === 1 ? ' is' : ' are') + ' waiting for you to verify ' + (nW === 1 ? 'it' : 'them') + '.' : 'Every one of them is verified.')
      : 'Your nest is ready. Share your join code, ' + ((d.hub || {}).code || '') + ', and startups from your institution appear here as eggs.';
    v.heroCtaLabel = nW ? 'Review ' + nW + (nW === 1 ? ' join request' : ' join requests') : C.length ? 'Plan a demo day' : 'Share your join code';
    v.heroCta = nW || !C.length ? v.go.verify : v.go.demo;

    // verification
    var vt = st.vtab || 'waiting';
    v.vIs = { waiting: vt === 'waiting', verified: vt === 'verified', declined: vt === 'declined' };
    v.vtabs = [['waiting', 'Join requests · ' + waiting.length], ['verified', 'Verified · ' + verified.length], ['declined', 'Declined · ' + DEC.length]].map(function (t) {
      return { label: t[1], pressed: vt === t[0] ? 'true' : 'false', pick: function () { self.setState({ vtab: t[0] }); } };
    });
    var dpiitOf = function (c) {
      return { hasDpiit: !!c.dpiit, dpiit: c.dpiit, dpiitLink: c.dpiitLink, dpiitP: c.dpiitOk ? 'true' : 'false', dpiitCls: c.dpiitOk ? 'vx-g' : 'vx-p',
        dpiitBtn: c.dpiitOk ? '✓ DPIIT checked' : 'Mark DPIIT checked', dpiitAct: function () { self.run('dpiitCheck', { startupId: c.id, on: !c.dpiitOk }); } };
    };
    v.waitList = waiting.map(function (c) {
      var qOpen = st.qFor === c.id, qv = st.qText || '';
      var sendQ = function () { var t = ((self.state || {}).qText || '').trim(); if (!t) return; self.setState({ qFor: null, qText: '' }); self.run('askMore', { startupId: c.id, note: t }); };
      return Object.assign(eggOf(c.score), { name: c.name, sector: c.sector + ((c.sectorsExtra || []).length ? ' · also ' + c.sectorsExtra.join(', ') : ''), founderName: c.founderName, founderEmail: c.founderEmail, applied: c.applied,
        teamShown: c.team || 'Not added yet', pitchShown: c.pitch || 'Not added yet', asked: c.status === 'asked', note: /[.?!]$/.test(c.note || '') ? c.note : (c.note || '') + '.',
        hasJoinNote: !!c.joinNote, joinNote: c.joinNote,
        askLabel: c.status === 'asked' ? 'Question sent' : 'Ask a question',
        qOpen: qOpen, qClosed: !qOpen, q: qOpen ? qv : '', qDis: !qv.trim(),
        onQ: function (e) { self.setState({ qText: e.target.value }); },
        qKey: function (e) { if (e.key === 'Enter') { e.preventDefault(); sendQ(); } },
        sendQ: sendQ, closeQ: function () { self.setState({ qFor: null, qText: '' }); },
        verify: function () { self.run('verify', { startupId: c.id }); },
        ask: function () { self.setState({ qFor: c.id, qText: '' }); },
        decline: function () { self.run('decline', { startupId: c.id }); } }, dpiitOf(c));
    });
    var H0 = d.hub || {}, cd = st.codeDraft == null ? '' : st.codeDraft;
    var saveCode = function () { var c2 = ((self.state || {}).codeDraft || '').trim(); if (c2.length < 4) return; self.run('setCode', { code: c2 }).then(function (r) { if (r.ok) self.setState({ codeEdit: false, codeDraft: null }); }); };
    v.code = { value: H0.code || '······',
      copyLabel: st.copied === 'code' ? 'Copied' : 'Copy code', linkLabel: st.copied === 'founders' ? 'Copied' : 'Copy sign-up link',
      copy: function () { try { navigator.clipboard.writeText(H0.code || '').catch(function () {}); } catch (e) {} self.setState({ copied: 'code' }); clearTimeout(self._ct); self._ct = setTimeout(function () { self.setState({ copied: '' }); }, 2500); },
      editOpen: !!st.codeEdit, editClosed: !st.codeEdit, openEdit: function () { self.setState({ codeEdit: true, codeDraft: '', regenOpen: false }); }, closeEdit: function () { self.setState({ codeEdit: false, codeDraft: null }); },
      draft: cd, onDraft: function (e) { self.setState({ codeDraft: e.target.value.toUpperCase().replace(/[^A-Z0-9]/g, '').slice(0, 12) }); },
      key: function (e) { if (e.key === 'Enter') { e.preventDefault(); saveCode(); } }, save: saveCode, saveDis: cd.length < 4,
      regenOpen: !!st.regenOpen, regenClosed: !st.regenOpen, openRegen: function () { self.setState({ regenOpen: true }); }, closeRegen: function () { self.setState({ regenOpen: false }); },
      regen: function () { self.setState({ regenOpen: false }); self.run('regenCode', {}); } };
    v.waitEmpty = waiting.length === 0;
    v.verList = verified.map(function (c) { return Object.assign(eggOf(c.score), { name: c.name, sector: c.sector, founderName: c.founderName, actLabel: 'Open in hatchery', act: function () { self.setState({ sel: c.id, page: 'home' }); setTimeout(toDetail, 80); } }, dpiitOf(c)); });

    // introductions
    var ASK = d.introAsks || [], MADE = d.intros || [], left = d.introsLeft == null ? 0 : d.introsLeft;
    var drafts = st.endo || {};
    var setDraft = function (k, val) { var e2 = Object.assign({}, (self.state || {}).endo || {}); e2[k] = val; self.setState({ endo: e2 }); };
    var NO = ['Fill in your profile first', 'Get more traction first', 'Not the right investor for you', 'We do not know them well enough'];
    v.introsLeft = left; v.askCount = ASK.length; v.introBadge = ASK.length || '';
    v.askCards = ASK.map(function (a) {
      var dr = drafts[a.id] || '', saying = st.noFor === a.id;
      return { startup: a.startup, investor: a.investor, line: a.line, ago: a.ago, score: a.score, note: a.note || 'No note.',
        writing: !saying, saying: saying, draft: dr, onDraft: function (e) { setDraft(a.id, e.target.value); },
        introDis: dr.trim().length < 10 || left <= 0,
        introduce: function () { self.run('introduce', { startupId: a.startupId, investorId: a.investorId, note: dr }).then(function (r) { if (r.ok) setDraft(a.id, ''); }); },
        startNo: function () { self.setState({ noFor: a.id, noWhy: null }); }, cancelNo: function () { self.setState({ noFor: null, noWhy: null }); },
        reasons: NO.map(function (t) { return { t: t, pressed: st.noWhy === t ? 'true' : 'false', pick: function () { self.setState({ noWhy: t }); } }; }),
        noDis: !st.noWhy, sendNo: function () { var w = (self.state || {}).noWhy; if (!w) return; self.setState({ noFor: null, noWhy: null }); self.run('declineIntro', { askId: a.id, reason: w }); } };
    });
    v.noAsks = !ASK.length;
    var OWN = verified, ownSel = OWN.filter(function (c) { return c.id === st.ownSid; })[0] || null;
    v.ownStartups = OWN.map(function (c) { return { t: c.name, pressed: ownSel && ownSel.id === c.id ? 'true' : 'false', pick: function () { self.setState({ ownSid: c.id, ownIid: null }); } }; });
    v.noOwn = !OWN.length;
    var fits = ownSel ? (ownSel.fits || []) : [], ownInv = fits.filter(function (i) { return i.id === st.ownIid; })[0] || null;
    var ownDraft = drafts.own || '';
    v.own = { on: !!ownSel, name: ownSel ? ownSel.name : '', noFits: !!ownSel && !fits.length, picked: !!ownInv, invName: ownInv ? ownInv.name : '',
      fits: fits.map(function (i) { var on = ownInv && ownInv.id === i.id;
        return { name: i.name, line: i.line, score: i.score, tags: [i.inNet && 'In your network', i.introsOnly && 'Intros only'].filter(Boolean),
          pressed: on ? 'true' : 'false', bg: on ? 'var(--soft)' : 'transparent', pick: function () { self.setState({ ownIid: i.id }); } }; }),
      draft: ownDraft, onDraft: function (e) { setDraft('own', e.target.value); }, dis: ownDraft.trim().length < 10 || left <= 0,
      send: function () { if (!ownSel || !ownInv) return; self.run('introduce', { startupId: ownSel.id, investorId: ownInv.id, note: ownDraft }).then(function (r) { if (r.ok) { setDraft('own', ''); self.setState({ ownIid: null }); } }); } };
    var MST = { sent: ['var(--chip)', 'var(--chip-ink)', 'New'], opened: ['var(--chip)', 'var(--chip-ink)', 'Opened'], accepted: ['#F2A33A', '#2E2315', 'Accepted'], passed: ['var(--soft)', 'var(--sub)', 'Passed'], expired: ['var(--soft)', 'var(--sub)', 'No answer'], closed: ['var(--soft)', 'var(--sub)', 'Closed'] };
    v.madeList = MADE.map(function (m) { var k = MST[m.status] || MST.sent; return { startup: m.startup, investor: m.investor, ago: m.ago, status: k[2], bg: k[0], fg: k[1] }; });
    v.noMade = !MADE.length;
    v.decList = DEC.map(function (c) { return Object.assign(eggOf(c.score), { name: c.name, sector: c.sector, founderName: c.founderName, actLabel: 'Reopen', act: function () { self.run('reopen', { startupId: c.id }); } }); });
    v.noVer = !verified.length; v.noDec = !DEC.length;

    // network
    var NET = d.network || [];
    v.netCount = NET.filter(function (n) { return n.status === 'Following'; }).length;
    v.netList = NET.map(function (n) { var j = n.status === 'Following'; return { ini: (n.name || '?').split(/\s+/).map(function (w) { return w[0]; }).join('').slice(0, 2).toUpperCase(), name: n.name, sub: n.sub, status: n.status, bg: j ? '#F2A33A' : 'var(--soft)', fg: j ? '#2E2315' : 'var(--ink)' }; });
    v.noNet = !NET.length;
    var f = st.f || {};
    var setF = function (k) { return function (e) { var f2 = Object.assign({}, (self.state || {}).f || {}); f2[k] = e.target.value; self.setState({ f: f2 }); }; };
    v.email = f.email || ''; v.onEmail = setF('email');
    v.inviteDis = !(f.email || '').trim();
    v.sendInvite = function () { self.run('hubInvite', { email: f.email }).then(function (r) { if (r.ok) self.clearFields(['email']); }); };

    // demo days
    var planning = !!st.planning || !UP.length && !DAYS.length;
    v.hasDays = DAYS.length > 0; v.showPlan = planning; v.notPlanning = !planning;
    v.planTitle = DAYS.length ? 'Plan another demo day' : 'Plan your first demo day';
    v.openPlan = function () { self.setState({ planning: true }); }; v.closePlan = function () { self.setState({ planning: false }); };
    v.nTitle = f.nTitle || ''; v.nVenue = f.nVenue || ''; v.nDate = f.nDate || ''; v.nTime = f.nTime || '';
    v.onNTitle = setF('nTitle'); v.onNVenue = setF('nVenue'); v.onNDate = setF('nDate'); v.onNTime = setF('nTime');
    v.createDis = !(f.nDate && f.nTime);
    v.createDay = function () { self.run('createDemoDay', { title: f.nTitle, venue: f.nVenue, date: f.nDate, time: f.nTime }).then(function (r) { if (r.ok) { self.clearFields(['nTitle', 'nVenue', 'nDate', 'nTime']); self.setState({ planning: false, daySel: null }); } }); };
    var cur = DAYS.filter(function (x) { return x.id === st.daySel; })[0] || next || DAYS[DAYS.length - 1];
    v.dayTabs = DAYS.map(function (x) { return { label: x.title + ' · ' + x.n + ' ' + x.mon.charAt(0) + x.mon.slice(1).toLowerCase(), pressed: cur && x.id === cur.id ? 'true' : 'false', pick: function () { self.setState({ daySel: x.id }); } }; });
    var byId = {}; C.forEach(function (c) { byId[c.id] = c; });
    if (cur) {
      v.dd = { mon: cur.mon, n: cur.n, title: cur.title, when: cur.when, venueShown: cur.venue ? ' · ' + cur.venue : '', shared: !!cur.shared };
      v.shareLabel = cur.shared ? 'Line-up sent' : 'Send line-up to investors';
      v.share = function () { self.run('shareDemoDay', { demoDayId: cur.id }); };
      v.lineup = cur.lineup.filter(function (id) { return byId[id]; }).map(function (id, i) { var c = byId[id];
        return Object.assign(eggOf(c.score), { n: i + 1, name: c.name, sector: c.sector, score: c.score, remove: function () { self.run('lineupToggle', { demoDayId: cur.id, startupId: id }, ''); } }); });
      v.lineupCount = v.lineup.length; v.noLineup = !v.lineup.length;
      v.addable = verified.filter(function (c) { return cur.lineup.indexOf(c.id) < 0; }).sort(function (a, b) { return b.score - a.score; }).map(function (c) {
        return { name: c.name, score: c.score, dis: cur.lineup.length >= 10, add: function () { self.run('lineupToggle', { demoDayId: cur.id, startupId: c.id }, ''); } }; });
      v.addEmpty = !v.addable.length;
      v.rsvps = cur.rsvps.map(function (r) { return { name: r.name, status: r.status, bg: r.status === 'Going' ? '#F2A33A' : 'var(--soft)', fg: r.status === 'Going' ? '#2E2315' : 'var(--ink)' }; });
      v.noRsvp = !cur.rsvps.length;
      v.goingN = cur.rsvps.filter(function (r) { return r.status === 'Going'; }).length;
      v.maybeN = cur.rsvps.filter(function (r) { return r.status === 'Maybe'; }).length;
      v.delDay = function () { if (window.confirm('Remove ' + cur.title + '? Its line-up and RSVPs go too.')) self.run('deleteDemoDay', { demoDayId: cur.id }); };
    } else { v.dd = {}; v.lineup = []; v.addable = []; v.rsvps = []; }

    // insights
    var MO = I.months || [];
    var maxM = Math.max.apply(null, MO.map(function (m) { return m.sent; }).concat([1]));
    var hb = st.hb;
    v.months = MO.map(function (m, i) { return { k: m.k, v: m.sent, h: Math.round(m.sent / maxM * 86), col: hb === i ? 'var(--acc-ink)' : 'var(--acc)', hover: function () { self.setState({ hb: i }); } }; });
    v.clearHover = function () { self.setState({ hb: null }); };
    v.hoverText = hb == null || !MO[hb] ? (I.requests ? 'Point at a month to see how many were accepted.' : 'Requests appear here once your startups start sending them.') : MO[hb].k + ': ' + MO[hb].sent + ' sent, ' + MO[hb].accepted + ' accepted';
    var maxS = Math.max.apply(null, v.cols.map(function (c) { return c.count; }).concat([1]));
    v.stageBars = v.cols.map(function (c) { return { k: c.name, v: c.count, w: Math.round(c.count / maxS * 100), col: c.col }; });
    var secs = {}; C.forEach(function (c) { secs[c.sector] = (secs[c.sector] || 0) + 1; });
    var sk = Object.keys(secs).sort(function (a, b) { return secs[b] - secs[a] || (a < b ? -1 : 1); }), maxSec = secs[sk[0]] || 1;
    v.sectorBars = sk.map(function (k) { return { k: k, v: secs[k], w: Math.round(secs[k] / maxSec * 100), col: 'var(--acc)' }; });
    v.noSectors = !sk.length;
    v.acceptRate = I.acceptRate || '–'; v.replyDays = I.replyDays || '–';

    // profile
    var O = d.options || {};
    v.kindChips = (O.kinds || []).map(function (k) { return { t: k, pressed: k === H.kind ? 'true' : 'false', pick: function () { self.run('updateHub', { field: 'kind', value: k }, ''); } }; });
    v.instChips = (O.instTypes || []).map(function (k) { return { t: k, pressed: k === H.instType ? 'true' : 'false', pick: function () { self.run('updateHub', { field: 'inst_type', value: k }, ''); } }; });
    var up = function (field) { return function (val) { self.run('updateHub', { field: field, value: val }); }; };
    v.hubRows = this.rows([
      { id: 'hname', label: 'Name', value: H.name, save: up('name') },
      { id: 'institution', label: 'Institution', value: H.institution, ph: 'Your college, school or institute', save: up('institution') },
      { id: 'hcity', label: 'City', value: H.city, save: up('city') },
      { id: 'website', label: 'Website', value: H.website, type: 'url', ph: 'https://…', save: up('website') },
      { id: 'about', label: 'About', value: H.about, long: true, ph: 'What you do for founders', save: up('about') },
      { id: 'contact_email', label: 'Contact email', value: H.contactEmail, type: 'email', save: up('contact_email') }]);
    v.meRows = this.rows([
      { id: 'mname', label: 'Name', value: me.name, save: function (x) { self.run('setName', { value: x }); } },
      { id: 'memail', label: 'Email', value: me.email, type: 'email', save: function (x) { self.run('setEmail', { value: x }); } }]);
    v.pubOn = H.public ? 'true' : 'false';
    v.pubTitle = H.public ? 'Public page is on' : 'Public page is off';
    v.pubText = H.public ? 'Founders can pick you on Venova and ask you to verify them. Investors can follow you.' : 'Only founders and investors with your links can find you.';
    v.togglePub = function () { self.run('updateHub', { field: 'public', value: !H.public }, ''); };
    v.ev = this.emailVals({ verified: !!H.instVerified, domain: H.instDomain, email: H.instEmail }, !!d.mailReady);

    // team
    v.teamList = d.team || [];
    v.mate = f.mate || ''; v.onMate = setF('mate'); v.mateDis = !(f.mate || '').trim();
    v.addMate = function () { self.run('teamInvite', { email: f.mate }).then(function (r) { if (r.ok) self.clearFields(['mate']); }); };
    return v;
  }
}'''

body = shell(IDCARD, NAV, MAIN, 'E-Cell or incubator')
html = doc('Venova E-Cell and incubator app', body, SCRIPT)
os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
open(os.path.join(HERE, 'out', 'Hub.dc.html'), 'w').write(html)
print('hub', len(html))

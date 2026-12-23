"""Investor app. Data comes from this.props.data (see lib/state.js), changes go through this.run()."""
import os
from icons import *
from vx import *

HERE = os.path.dirname(os.path.abspath(__file__))
EMPTY = lambda text: f'<p class="vx-empty" style="margin: 0">{text}</p>'

NAV = '\n'.join([
    nav_button('home', SKY, 'Brightest'),
    nav_button('requests', INBOX, 'Requests', 'newBadge'),
    nav_button('messages', CHAT, 'Messages', 'msgBadge'),
    nav_button('pipeline', FLOW, 'Pipeline'),
    nav_button('thesis', LENS, 'Your thesis'),
    nav_button('meetings', CAL, 'Meetings'),
    nav_button('ecells', NET, 'E-Cells and incubators'),
    nav_button('profile', USER, 'Profile'),
    nav_button('settings', GEAR, 'Settings'),
])

ORB = lambda size, extra='': (f'<span aria-hidden="true" style="position: absolute; width: {size}px; height: {size}px; border-radius: 50%; {PEARL}; box-shadow: 0 0 {size // 2}px rgba(242,163,58,0.65); pointer-events: none{extra}"></span>')
INI = lambda size, fs: (f'<span aria-hidden="true" style="width: {size}px; height: {size}px; border-radius: 50%; flex-shrink: 0; display: flex; align-items: center; justify-content: center; background: var(--panel); '
                        f'box-shadow: 0 0 0 2px #F6C453, 0 0 18px rgba(246,196,83,0.55); color: var(--ink); {SERIF}; font-size: {fs}px">{{{{me.ini}}}}</span>')
IDCARD = ('<button type="button" class="vx-id" onClick="{{go.profile}}" aria-current="{{cur.profile}}" aria-label="Your profile: {{me.name}}, investor" style="background: var(--sigI)">'
          + ORB(26, '; right: 14px; top: 14px') +
          '<span style="display: flex; align-items: center; gap: 12px; padding-right: 34px">' + INI(44, 15) +
          '<span style="min-width: 0"><span style="display: block; font-size: 15px; font-weight: 700; overflow-wrap: anywhere">{{me.name}}</span>'
          '<span style="display: block; margin-top: 1px; font-size: 12.5px; color: var(--sub)">{{pf.headlineCity}}</span></span></span>'
          '<span style="display: flex; gap: 8px">' + stat('Cheques', '{{chequeLabel}}') + stat('Backed', '{{backedCount}}') + '</span>'
          '<span style="display: block"><span style="display: flex; justify-content: space-between; font-size: 12px; font-weight: 600; color: var(--sub); margin-bottom: 6px"><span>Conversations this month</span><span style="color: var(--ink); font-weight: 700">{{capShort}}</span></span>'
          + bar('{{capPct}}', 'var(--acc)', 6) + '</span>'
          '<span style="display: flex; align-items: center; gap: 6px; font-size: 12px; font-weight: 600; color: var(--sub)">' + SHIELD.replace('width="18" height="18"', 'width="15" height="15"') + '{{visLine}}</span></button>')

PEARL_BIG = ('<span aria-hidden="true" style="width: {{s.size}}px; height: {{s.size}}px; border-radius: 50%; flex-shrink: 0; display: flex; align-items: center; justify-content: center; '
             'background: radial-gradient(circle at 36% 32%, #FFF6DA 0%, #F6C453 46%, #E9800E 100%); box-shadow: 0 0 0 8px rgba(246,196,83,0.16), 0 0 {{s.glow}}px rgba(242,163,58,0.55); '
             'color: #2E2315; ' + SERIF + '; font-size: 20px">{{s.score}}</span>')

# ------------------------------------------------------------------ home
pearl_btn = ('<button type="button" class="vx-pb" onClick="{{p.open}}" aria-label="{{p.name}}, match {{p.score}}" style="margin-top: {{p.mt}}px">'
             '<span style="width: {{p.size}}px; height: {{p.size}}px; border-radius: 50%; display: flex; align-items: center; justify-content: center; '
             'background: radial-gradient(circle at 34% 30%, #FFF8E2 0%, #F6C453 44%, #E9800E 100%); box-shadow: inset -10px -14px 0 rgba(46,35,21,0.1), 0 0 0 10px rgba(246,196,83,0.14), 0 0 {{p.glow}}px rgba(242,163,58,0.55); '
             'color: #2E2315; ' + SERIF + '; font-size: {{p.fs}}px">{{p.score}}</span>'
             '<span style="display: block; max-width: 170px; text-align: center"><span style="display: block; ' + SERIF + '; font-size: 18px">{{p.name}}</span><span style="display: block; margin-top: 2px; font-size: 12.5px; color: var(--sub)">{{p.sector}} · {{p.stage}} · {{p.ask}}</span></span></button>')
filter_chips = ('<div role="group" aria-label="Filter by sector" style="display: flex; flex-wrap: wrap; gap: 6px"><sc-for list="{{filters}}" as="f" hint-placeholder-count="4">'
                '<button type="button" class="vx-chip" aria-pressed="{{f.pressed}}" onClick="{{f.pick}}">{{f.label}}</button></sc-for></div>')
list_row = ('<li class="vx-row" style="display: flex; flex-wrap: wrap; align-items: center; gap: 12px 16px; padding: 14px 10px; border-top: 1px solid var(--line2); border-radius: 12px">'
            + ring('{{s.score}}') +
            '<div style="flex: 1 1 180px; min-width: 0"><p style="margin: 0; font-size: 15px; font-weight: 700">{{s.name}} <sc-if value="{{s.verified}}" hint-placeholder-val="{{true}}"><span title="Verified" style="color: var(--acc-ink)">✓</span></sc-if></p><p style="margin: 2px 0 0; font-size: 13px; color: var(--sub)">{{s.pitch}}</p></div>'
            '<span style="flex: 0 0 124px; font-size: 12px; line-height: 1.45; color: var(--sub)">{{s.sectorShown}} · {{s.stage}}<br>{{s.city}} · {{s.ask}}</span>'
            '<div style="display: flex; gap: 8px"><button type="button" class="vx-b vx-g vx-s" onClick="{{s.open}}">View</button>'
            '<button type="button" class="vx-b vx-g vx-s" onClick="{{s.save}}" disabled="{{s.saveDis}}">{{s.saveLabel}}</button></div></li>')
req_mini = ('<li style="display: flex; align-items: center; gap: 12px; padding: 11px 0; border-top: 1px solid var(--line2)">' + ring('{{r.score}}', size=40) +
            '<div style="flex: 1; min-width: 0"><p style="margin: 0; font-size: 14px; font-weight: 700">{{r.name}}</p><p style="margin: 2px 0 0; font-size: 12.5px; color: var(--sub)">{{r.sector}} · {{r.ask}} · {{r.ago}}</p></div>'
            '<button type="button" class="vx-b vx-g vx-s" onClick="{{r.openReq}}">Read note</button></li>')
home = page('home', '''
<section class="vx-hero" aria-label="This week" style="display: flex; flex-wrap: wrap; align-items: center; gap: 28px 40px; min-height: 560px; margin: -10px -12px 0; padding: 10px 12px 18px; border-radius: 32px; background: var(--hero)">
<div style="flex: 1 1 320px; min-width: 0; max-width: 500px">
''' + eyebrow('{{today}}') + '''
<h1 style="margin: 10px 0 12px; ''' + SERIF + '''; font-size: 48px; line-height: 1.04; letter-spacing: -0.03em">{{greeting}}, {{me.first}}.</h1>
<p style="margin: 0 0 22px; font-size: 16.5px; line-height: 1.6; color: var(--sub)">{{heroLine}}</p>
<div style="display: flex; gap: 10px; margin-bottom: 24px">''' + stat('New requests', '{{newReq}}') + stat('Conversations', '{{capShort}}') + stat('Next 7 days', '{{weekCount}}') + '''</div>
<div style="display: flex; flex-wrap: wrap; gap: 10px"><button type="button" class="vx-b vx-p" onClick="{{go.requests}}">Review requests ''' + ARROW + '''</button><button type="button" class="vx-b vx-g" onClick="{{toWork}}">See every match ↓</button></div>
</div>
<div style="flex: 1 1 380px; min-width: 0; display: flex; flex-direction: column; align-items: center; gap: 14px">
''' + label('Brightest this week') + '''
<sc-if value="{{hasTrio}}" hint-placeholder-val="{{true}}"><div style="display: flex; justify-content: center; align-items: flex-start; gap: 28px; flex-wrap: wrap"><sc-for list="{{trio}}" as="p" hint-placeholder-count="3">''' + pearl_btn + '''</sc-for></div>
<p style="margin: 6px 0 0; font-size: 12.5px; color: var(--sub)">Closest fits to your thesis. Tap one to open it.</p></sc-if>
<sc-if value="{{noTrio}}" hint-placeholder-val="{{false}}"><div style="max-width: 360px; text-align: center"><p style="margin: 0 0 14px; font-size: 15px; line-height: 1.6; color: var(--sub)">{{noTrioText}}</p><button type="button" class="vx-b vx-g vx-s" onClick="{{go.thesis}}">Set your thesis</button></div></sc-if>
</div>
</section>
<button type="button" onClick="{{toWork}}" style="display: flex; align-items: center; gap: 14px; width: 100%; padding: 0; border: 0; background: transparent; color: var(--ink); font: inherit; text-align: left; cursor: pointer">''' + eyebrow('Your week') + '''<span aria-hidden="true" style="flex: 1; height: 1px; background: var(--line)"></span><span class="vx-hide-sm" style="font-size: 13px; color: var(--sub)">Matches, requests and meetings ↓</span></button>
<div id="vx-work" style="display: flex; flex-wrap: wrap; gap: 20px; align-items: flex-start; scroll-margin-top: 20px">
<section class="vx-card" aria-label="All your matches" style="flex: 3 1 520px; min-width: 0; padding: 20px 16px 10px">
<div style="display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 12px; padding: 0 8px 12px">''' + h2('All your matches · {{matchTotal}}', 19) + filter_chips + '''</div>
<ul style="margin: 0; padding: 0; list-style: none"><sc-for list="{{ranked}}" as="s" hint-placeholder-count="6">''' + list_row + '''</sc-for></ul>
<sc-if value="{{rankedEmpty}}" hint-placeholder-val="{{false}}"><div style="padding: 6px 8px 14px">''' + EMPTY('{{rankedEmptyText}}') + '''</div></sc-if>
</section>
<div style="flex: 1 1 300px; min-width: 0; display: flex; flex-direction: column; gap: 20px">
''' + card(head('Waiting on you', 'All', 'go.requests') + '<ul style="margin: 0; padding: 0; list-style: none"><sc-for list="{{newList}}" as="r" hint-placeholder-count="3">' + req_mini + '</sc-for></ul>'
           '<sc-if value="{{noNew}}" hint-placeholder-val="{{false}}">' + EMPTY('Every founder has an answer.') + '</sc-if>') + '''
''' + card(head('Coming up', 'Calendar', 'go.meetings') + '<ul style="margin: 0; padding: 0; list-style: none"><sc-for list="{{weekItems}}" as="m" hint-placeholder-count="2"><li style="display: flex; gap: 12px; padding: 10px 0; border-top: 1px solid var(--line2)">'
           '<span style="width: 70px; flex-shrink: 0; font-size: 13px; font-weight: 700; color: var(--acc-ink)">{{m.day}}</span><span style="font-size: 13.5px">{{m.title}}<br><span style="color: var(--sub)">{{m.time}}</span></span></li></sc-for></ul>'
           '<sc-if value="{{noWeek}}" hint-placeholder-val="{{false}}">' + EMPTY('No calls or demo days in the next seven days.') + '</sc-if>') + '''
''' + updates_card() + '''
</div>
</div>''')

# ------------------------------------------------------------------ one startup
reason_li = ('<li style="display: flex; align-items: center; gap: 10px; padding: 10px 0; border-top: 1px solid var(--line2)">'
             '<span aria-hidden="true" style="width: 22px; height: 22px; border-radius: 50%; display: flex; align-items: center; justify-content: center; background: {{r.bg}}; color: #2E2315">' + CHECK + '</span>'
             '<span style="font-size: 14px"><strong>{{r.k}}</strong> · {{r.v}}</span></li>')
tile = lambda k, v: f'<div style="flex: 1 1 130px; box-sizing: border-box; padding: 14px 16px; border-radius: 16px; background: var(--soft)"><p style="margin: 0; font-size: 12px; font-weight: 700; color: var(--sub)">{k}</p><p style="margin: 4px 0 0; {SERIF}; font-size: 20px">{v}</p></div>'
startup = page('startup', '''
<button type="button" class="vx-b vx-g vx-s" onClick="{{goBack}}" style="align-self: flex-start">← Back</button>
<div style="display: flex; flex-wrap: wrap; gap: 22px; align-items: flex-start">
<section class="vx-card" style="flex: 3 1 440px; min-width: 0; padding: 26px 28px; display: flex; flex-direction: column; gap: 18px">
<div style="display: flex; align-items: center; gap: 18px">''' + PEARL_BIG.replace('{{s.', '{{x.') + '''
<div style="min-width: 0"><h2 style="margin: 0; ''' + SERIF + '''; font-size: 28px; overflow-wrap: anywhere">{{x.name}}</h2><p style="margin: 4px 0 0; font-size: 15px; color: var(--sub)">{{x.pitch}}</p>
<p style="margin: 8px 0 0; display: inline-flex; align-items: center; gap: 6px; font-size: 12.5px; font-weight: 700">''' + SHIELD + ''' {{x.verifyLine}}</p>
<sc-if value="{{x.dpiitOk}}" hint-placeholder-val="{{false}}"><p style="margin: 6px 0 0; display: flex; align-items: center; gap: 6px; font-size: 12.5px; font-weight: 700">''' + SHIELD + ''' DPIIT recognised · checked by {{x.dpiitBy}}</p></sc-if></div></div>
<div style="display: flex; flex-wrap: wrap; gap: 10px">''' + tile('Raising', '{{x.askShown}}') + tile('Stage', '{{x.stageShown}}') + tile('City', '{{x.cityShown}}') + tile('Readiness', '{{x.readiness}} · {{x.word}}') + '''</div>
<div>''' + label('Founder') + '''<p style="margin: 6px 0 0; font-size: 14.5px; line-height: 1.6">{{x.founderName}}</p></div>
<div>''' + label('Traction') + '''<p style="margin: 6px 0 0; font-size: 14.5px; line-height: 1.6; white-space: pre-wrap">{{x.tractionShown}}</p></div>
<div>''' + label('Team') + '''<p style="margin: 6px 0 0; font-size: 14.5px; line-height: 1.6; white-space: pre-wrap">{{x.teamShown}}</p></div>
</section>
<div style="flex: 2 1 280px; min-width: 0; display: flex; flex-direction: column; gap: 20px">
''' + card(h2('Why it matches', 19) + '<ul style="margin: 10px 0 0; padding: 0; list-style: none"><sc-for list="{{x.reasons}}" as="r" hint-placeholder-count="3">' + reason_li + '</sc-for></ul>') + '''
''' + card(h2('Deck', 19) + '<p style="margin: 8px 0 14px; font-size: 13.5px; line-height: 1.5; color: var(--sub)">{{x.deckText}}</p>'
           '<sc-if value="{{x.hasDeckLink}}" hint-placeholder-val="{{false}}"><a class="vx-b vx-g vx-s" href="{{x.deckUrl}}" target="_blank" rel="noopener noreferrer" style="margin-bottom: 14px">Open the deck</a></sc-if>'
           '<div style="display: flex; flex-wrap: wrap; gap: 8px"><button type="button" class="vx-b vx-p vx-s" onClick="{{x.save}}" disabled="{{x.saveDis}}">{{x.saveLabel}}</button>'
           '<button type="button" class="vx-b vx-g vx-s" onClick="{{x.invite}}" disabled="{{x.inviteDis}}">{{x.inviteLabel}}</button></div>'
           '<p style="margin: 12px 0 0; font-size: 12.5px; line-height: 1.5; color: var(--sub)">Founders start conversations. An invite tells them you would welcome a request.</p>') + '''
</div>
</div>''')

# ------------------------------------------------------------------ requests
req_btn = ('<button type="button" class="vx-row" aria-pressed="{{r.pressed}}" onClick="{{r.pick}}" style="display: flex; align-items: center; gap: 12px; width: 100%; padding: 14px; border: 0; border-radius: 16px; background: {{r.bg}}; color: var(--ink); font: inherit; text-align: left; cursor: pointer">'
           + ring('{{r.score}}', size=42) +
           '<span style="flex: 1; min-width: 0"><span style="display: block; font-size: 14.5px; font-weight: 700">{{r.name}}</span><span style="display: block; margin-top: 2px; font-size: 12.5px; color: var(--sub)">{{r.sector}} · {{r.ask}} · {{r.ago}}</span>'
           '<sc-if value="{{r.isIntro}}" hint-placeholder-val="{{false}}"><span class="vx-tag" style="margin-top: 6px; background: var(--chip); color: var(--chip-ink)">Intro · {{r.via}}</span></sc-if></span>'
           '<span style="padding: 4px 10px; border-radius: 999px; background: {{r.sbg}}; color: {{r.sfg}}; font-size: 11.5px; font-weight: 700">{{r.statusWord}}</span></button>')
chip = '<button type="button" class="vx-chip" aria-pressed="{{c.pressed}}" onClick="{{c.pick}}">{{c.t}}</button>'
requests = page('requests', '''
<sc-if value="{{noReqs}}" hint-placeholder-val="{{false}}">''' + EMPTY('No requests yet. Founders who fit your thesis can send you up to three a week each; they appear here with their note.') + '''</sc-if>
<sc-if value="{{hasReqs}}" hint-placeholder-val="{{true}}">
<div class="vx-card" style="display: flex; flex-wrap: wrap; align-items: center; gap: 12px 26px; padding: 16px 22px">
<div style="flex: 1 1 200px; min-width: 0">''' + label('Your reply rate') + '''<p style="margin: 4px 0 0; font-size: 15px; font-weight: 700">{{myReply}}</p></div>
<div style="flex: 1 1 200px; min-width: 0">''' + label('Direct requests this week') + '''<p style="margin: 4px 0 0; font-size: 15px; font-weight: 700">{{directLine}}</p></div>
<div style="flex: 2 1 260px; min-width: 0"><p style="margin: 0; font-size: 13px; line-height: 1.5; color: var(--sub)">Answer within {{reqDays}} days. Silent requests close by themselves and lower the rate founders see on your card. Intros from E-Cells come first.</p></div>
<button type="button" class="vx-b vx-g vx-s" onClick="{{go.thesis}}">How founders reach you</button></div>
<div style="display: flex; flex-wrap: wrap; gap: 20px; align-items: flex-start">
''' + card('<sc-for list="{{reqList}}" as="r" hint-placeholder-count="3">' + req_btn + '</sc-for>', pad='10px', extra='; flex: 2 1 300px; min-width: 0; display: flex; flex-direction: column; gap: 4px') + '''
<section class="vx-card" aria-label="Request" style="flex: 3 1 400px; min-width: 0; padding: 24px 26px; display: flex; flex-direction: column; gap: 16px">
<div style="display: flex; align-items: center; gap: 16px">''' + PEARL_BIG.replace('{{s.', '{{q.') + '''
<div style="min-width: 0"><h2 style="margin: 0; ''' + SERIF + '''; font-size: 24px; overflow-wrap: anywhere">{{q.name}}</h2><p style="margin: 3px 0 0; font-size: 14px; color: var(--sub)">{{q.pitch}}</p></div></div>
<sc-if value="{{q.isIntro}}" hint-placeholder-val="{{false}}"><div style="padding: 16px 18px; border-radius: 16px; background: var(--chip); color: var(--chip-ink)">
<p style="margin: 0; display: flex; align-items: center; gap: 6px; font-size: 11.5px; font-weight: 700; letter-spacing: 0.1em; text-transform: uppercase">''' + SHIELD_SM + ''' Introduced by {{q.via}}</p>
<p style="margin: 8px 0 0; font-size: 15px; line-height: 1.55; white-space: pre-wrap">“{{q.endorsement}}”</p>
<p style="margin: 6px 0 0; font-size: 12.5px; opacity: 0.8">They verified this startup and vouch for it.</p></div></sc-if>
<sc-if value="{{q.hasClock}}" hint-placeholder-val="{{true}}"><p style="margin: 0; font-size: 13px; font-weight: 700; color: {{q.clockCol}}">{{q.clock}}</p></sc-if>
<blockquote style="margin: 0; padding: 16px 18px; border-left: 3px solid var(--acc); border-radius: 0 14px 14px 0; background: var(--soft); font-size: 14.5px; line-height: 1.6; white-space: pre-wrap">{{q.noteShown}}<span style="display: block; margin-top: 6px; font-size: 12.5px; color: var(--sub)">{{q.founder}}</span></blockquote>
<div style="display: flex; flex-wrap: wrap; gap: 6px"><sc-for list="{{q.reasons}}" as="r" hint-placeholder-count="3"><span style="padding: 4px 10px; border-radius: 999px; background: var(--chip); color: var(--chip-ink); font-size: 12px; font-weight: 600">✓ {{r}}</span></sc-for>
<span style="padding: 4px 10px; border-radius: 999px; background: var(--soft); font-size: 12px; font-weight: 600">Readiness {{q.readiness}} · {{q.word}}</span>
<span style="padding: 4px 10px; border-radius: 999px; background: var(--soft); font-size: 12px; font-weight: 600">{{q.verifyShort}}</span>
<sc-if value="{{q.dpiitOk}}" hint-placeholder-val="{{false}}"><span style="padding: 4px 10px; border-radius: 999px; background: var(--soft); font-size: 12px; font-weight: 600">DPIIT recognised · checked by {{q.dpiitBy}}</span></sc-if></div>
<sc-if value="{{q.isNew}}" hint-placeholder-val="{{true}}">
<sc-if value="{{notPassing}}" hint-placeholder-val="{{true}}">
<div style="display: flex; flex-wrap: wrap; gap: 10px"><button type="button" class="vx-b vx-p" onClick="{{accept}}" disabled="{{acceptDis}}">Accept and open a chat</button>
<button type="button" class="vx-b vx-g" onClick="{{startPass}}">Pass</button>
<button type="button" class="vx-b vx-g" onClick="{{q.open}}">Full profile</button></div>
<sc-if value="{{acceptDis}}" hint-placeholder-val="{{false}}"><p style="margin: 0; font-size: 13px; color: var(--sub)">You are at your monthly limit. Raise it in Your thesis, or pass with a reason.</p></sc-if>
</sc-if>
<sc-if value="{{passing}}" hint-placeholder-val="{{false}}">
<div style="padding: 18px; border-radius: 16px; border: 1.5px solid var(--line)">
<p style="margin: 0 0 10px; font-size: 14px; font-weight: 700">Tell {{q.name}} why. They see this reason, never a silent no.</p>
<div style="display: flex; flex-wrap: wrap; gap: 8px"><sc-for list="{{passReasons}}" as="c" hint-placeholder-count="5">''' + chip + '''</sc-for></div>
<div style="display: flex; flex-wrap: wrap; gap: 10px; margin-top: 14px"><button type="button" class="vx-b vx-p vx-s" onClick="{{confirmPass}}" disabled="{{passDis}}">Send pass</button><button type="button" class="vx-b vx-g vx-s" onClick="{{cancelPass}}">Cancel</button></div>
</div>
</sc-if>
</sc-if>
<sc-if value="{{q.isAccepted}}" hint-placeholder-val="{{false}}">
<p style="margin: 0; padding: 14px 16px; border-radius: 14px; background: var(--soft); font-size: 14px; line-height: 1.5">Accepted. {{q.name}} is in Talking in your pipeline, and your chat is open.</p>
<div style="padding: 18px; border-radius: 16px; border: 1.5px solid var(--line)">
<p style="margin: 0 0 10px; font-size: 14px; font-weight: 700">{{q.meetTitle}}</p>
<div style="display: flex; flex-wrap: wrap; gap: 8px"><input class="vx-in" type="date" aria-label="Date" value="{{mDate}}" onChange="{{onMDate}}" style="flex: 1 1 150px"><input class="vx-in" type="time" aria-label="Time" value="{{mTime}}" onChange="{{onMTime}}" style="flex: 1 1 120px">
<button type="button" class="vx-b vx-p vx-s" onClick="{{bookCall}}" disabled="{{bookDis}}" style="min-height: 44px">Book the call</button></div>
<p style="margin: 8px 0 0; font-size: 12.5px; color: var(--sub)">India time. The founder sees it in your chat.</p></div>
<button type="button" class="vx-b vx-g" onClick="{{q.chat}}" style="align-self: flex-start">Open the chat</button>
</sc-if>
<sc-if value="{{q.isPassed}}" hint-placeholder-val="{{false}}"><p style="margin: 0; padding: 14px 16px; border-radius: 14px; background: var(--soft); font-size: 14px; line-height: 1.5">You passed. {{q.name}} was told: “{{q.passReason}}”</p></sc-if>
<sc-if value="{{q.isClosed}}" hint-placeholder-val="{{false}}"><p style="margin: 0; padding: 14px 16px; border-radius: 14px; background: var(--soft); font-size: 14px; line-height: 1.5">This conversation was closed after a report.</p></sc-if>
</section>
</div>
</sc-if>''')

# ------------------------------------------------------------------ messages
messages = messages_page('<sc-if value="{{th.canMove}}" hint-placeholder-val="{{false}}"><button type="button" class="vx-b vx-g vx-s" onClick="{{th.askMove}}">Ask to move the call</button></sc-if>')

# ------------------------------------------------------------------ pipeline
pipe_card = ('<li class="vx-card" style="padding: 14px; border-radius: 16px; box-shadow: none; display: flex; flex-direction: column; gap: 8px">'
             '<button type="button" onClick="{{c.open}}" style="padding: 0; border: 0; background: transparent; color: var(--ink); font: inherit; font-size: 14.5px; font-weight: 700; text-align: left; cursor: pointer">{{c.name}}</button>'
             '<span style="font-size: 12.5px; color: var(--sub)">{{c.meta}}</span>'
             '<sc-if value="{{c.canMove}}" hint-placeholder-val="{{true}}"><div style="display: flex; flex-wrap: wrap; gap: 6px; margin-top: 2px">'
             '<button type="button" class="vx-b vx-g vx-s" onClick="{{c.move}}" style="min-height: 34px; padding: 0 12px; font-size: 12.5px">{{c.moveLabel}}</button>'
             '<button type="button" class="vx-b vx-g vx-s" onClick="{{c.pass}}" style="min-height: 34px; padding: 0 12px; font-size: 12.5px">Pass</button></div></sc-if>'
             '<sc-if value="{{c.hasNote}}" hint-placeholder-val="{{false}}"><span style="font-size: 12.5px; font-weight: 600; color: var(--acc-ink)">{{c.note}}</span></sc-if></li>')
pipeline = page('pipeline', '''
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(190px, 1fr)); gap: 14px; align-items: start">
<sc-for list="{{cols}}" as="col" hint-placeholder-count="5">
<section aria-label="{{col.name}}" style="padding: 14px; border-radius: 20px; background: var(--soft); display: flex; flex-direction: column; gap: 10px; min-height: 160px">
<div style="display: flex; align-items: center; gap: 8px; padding: 2px 4px"><span aria-hidden="true" style="width: 12px; height: 12px; border-radius: 50%; background: {{col.dot}}"></span><h2 style="margin: 0; font-size: 14px; font-weight: 700">{{col.name}}</h2><span style="margin-left: auto; font-size: 13px; font-weight: 700; color: var(--sub)">{{col.count}}</span></div>
<ul style="margin: 0; padding: 0; list-style: none; display: flex; flex-direction: column; gap: 10px"><sc-for list="{{col.cards}}" as="c" hint-placeholder-count="2">''' + pipe_card + '''</sc-for></ul>
<sc-if value="{{col.empty}}" hint-placeholder-val="{{false}}"><p style="margin: 0; padding: 10px 4px; font-size: 13px; color: var(--sub)">{{col.hint}}</p></sc-if>
</section>
</sc-for>
</div>''')

# ------------------------------------------------------------------ thesis
def chipgroup(title, hole, sub=''):
    return ('<div style="padding: 16px 0; border-top: 1px solid var(--line2)">'
            f'<p style="margin: 0; font-size: 14.5px; font-weight: 700">{title}</p>'
            + (f'<p style="margin: 3px 0 0; font-size: 13px; color: var(--sub)">{sub}</p>' if sub else '') +
            f'<div role="group" aria-label="{title}" style="display: flex; flex-wrap: wrap; gap: 8px; margin-top: 10px"><sc-for list="{{{{{hole}}}}}" as="c" hint-placeholder-count="5">{chip}</sc-for></div></div>')


OPT = ('<button type="button" class="vx-opt" aria-pressed="{{o.pressed}}" onClick="{{o.pick}}"><span style="font-size: 14.5px; font-weight: 700">{{o.t}}</span>'
       '<span style="font-size: 12.5px; line-height: 1.45; color: var(--sub)">{{o.d}}</span></button>')
REACH = card(h2('How founders reach you', 19) + '<p style="margin: 6px 0 14px; font-size: 13.5px; line-height: 1.5; color: var(--sub)">Founders see this on your card before they write. Intros come from an E-Cell or incubator that has verified the startup and vouches for it.</p>'
             '<div role="group" aria-label="How founders reach you" style="display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 10px"><sc-for list="{{prefOpts}}" as="o" hint-placeholder-count="2">' + OPT + '</sc-for></div>'
             '<sc-if value="{{prefOpen}}" hint-placeholder-val="{{true}}"><div style="display: flex; flex-wrap: wrap; align-items: center; gap: 16px; margin-top: 16px; padding-top: 14px; border-top: 1px solid var(--line2)"><div style="flex: 1 1 220px"><p style="margin: 0; font-size: 14.5px; font-weight: 700">Direct requests a week</p><p style="margin: 3px 0 0; font-size: 13px; color: var(--sub)">After this many, founders see you as full until Monday. Intros never count.</p></div>'
             '<div style="display: flex; align-items: center; gap: 12px"><button type="button" class="vx-b vx-g" aria-label="Fewer" onClick="{{wcDown}}" disabled="{{wcMin}}" style="width: 44px; padding: 0">−</button>'
             '<span aria-live="polite" style="min-width: 28px; text-align: center; ' + SERIF + '; font-size: 26px">{{wc}}</span>'
             '<button type="button" class="vx-b vx-g" aria-label="More" onClick="{{wcUp}}" disabled="{{wcMax}}" style="width: 44px; padding: 0">+</button></div></div></sc-if>', pad='22px 26px 18px')
SITE = card(h2('Fill this in from your website', 19) + '<p style="margin: 6px 0 14px; font-size: 13.5px; line-height: 1.5; color: var(--sub)">Paste your fund or angel page. Venova reads its public pages, like About and Portfolio, and fills in your sectors, stages, cheque size and focus. You check everything below.</p>'
            '<sc-if value="{{site.done}}" hint-placeholder-val="{{false}}"><p style="margin: 0 0 12px"><span class="vx-tag" style="background: var(--chip); color: var(--chip-ink)">' + SHIELD_SM + ' {{site.doneText}}</span></p></sc-if>'
            '<sc-if value="{{site.urlMode}}" hint-placeholder-val="{{true}}"><div style="display: flex; flex-wrap: wrap; gap: 10px">'
            '<label style="flex: 1 1 240px"><span style="position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0)">Website</span><input class="vx-in" type="url" inputmode="url" value="{{site.url}}" onChange="{{site.onUrl}}" onKeyDown="{{site.urlKey}}" placeholder="yourfund.vc"></label>'
            '<button type="button" class="vx-b vx-p" onClick="{{site.read}}" disabled="{{site.dis}}">{{site.btn}}</button></div>'
            '<button type="button" class="vx-link" onClick="{{site.toText}}" style="margin-top: 10px">No website? Paste your thesis text instead</button></sc-if>'
            '<sc-if value="{{site.textMode}}" hint-placeholder-val="{{false}}"><textarea class="vx-in" value="{{site.text}}" onChange="{{site.onText}}" maxlength="8000" style="min-height: 110px" placeholder="What you invest in, at which stage, how much you usually put in, and how you help founders."></textarea>'
            '<div style="display: flex; flex-wrap: wrap; gap: 10px; margin-top: 10px"><button type="button" class="vx-b vx-p" onClick="{{site.readText}}" disabled="{{site.textDis}}">{{site.btn}}</button><button type="button" class="vx-b vx-g" onClick="{{site.toUrl}}">Use a website instead</button></div></sc-if>', pad='22px 26px 20px')
SHARP = card(h2('Sharpen your thesis', 19) + '<p style="margin: 6px 0 0; font-size: 13.5px; color: var(--sub)">Optional, all taps. Each one you add puts closer-fitting founders at the top.</p>'
             + chipgroup('Focus within your sectors', 'focusChips', '{{focusSub}}') + chipgroup('Who their customers are', 'custChips') + chipgroup('Business models you like', 'modelChips')
             + chipgroup('Least traction you need', 'tracChips', 'Startups below this rank lower.') + chipgroup('Help you give besides money', 'helpChips', 'Founders who want it see you first.'), pad='22px 26px 10px', extra='; flex: 3 1 480px; min-width: 0')
DEAL = card(h2('Dealbreakers', 19) + '<p style="margin: 6px 0 12px; font-size: 13.5px; line-height: 1.5; color: var(--sub)">Turn one on and startups outside that part of your thesis stop showing up for you, and you stop showing up for them.</p>'
            '<div role="group" aria-label="Dealbreakers" style="display: flex; flex-direction: column; gap: 8px"><sc-for list="{{strictChips}}" as="c" hint-placeholder-count="5">'
            '<button type="button" class="vx-opt" aria-pressed="{{c.pressed}}" onClick="{{c.pick}}"><span style="font-size: 14px; font-weight: 700">{{c.t}}</span><span style="font-size: 12.5px; color: var(--sub)">{{c.d}}</span></button></sc-for></div>', pad='22px 26px 22px', extra='; flex: 2 1 280px; min-width: 0')
thesis = page('thesis', '''
''' + SITE + '''
''' + REACH + '''
<div style="display: flex; flex-wrap: wrap; gap: 22px; align-items: flex-start">
''' + card(h2('What you back', 19) + '<p style="margin: 6px 0 4px; font-size: 13.5px; color: var(--sub)">Changes save straight away. Founders outside your thesis never see you in their matches.</p>'
           + chipgroup('Sectors', 'secChips') + chipgroup('Stages', 'stageChips') + chipgroup('Cheque size', 'chequeChips') + chipgroup('Where', 'geoChips', 'Pick cities, or anywhere in India.')
           + '<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 16px; padding: 16px 0 6px; border-top: 1px solid var(--line2)"><div style="flex: 1 1 220px"><p style="margin: 0; font-size: 14.5px; font-weight: 700">New conversations a month</p><p style="margin: 3px 0 0; font-size: 13px; color: var(--sub)">Accepting stops at this number, so every founder gets a real reply.</p></div>'
           '<div style="display: flex; align-items: center; gap: 12px"><button type="button" class="vx-b vx-g" aria-label="Fewer" onClick="{{capDown}}" disabled="{{capMin}}" style="width: 44px; padding: 0">−</button>'
           '<span aria-live="polite" style="min-width: 28px; text-align: center; ' + SERIF + '; font-size: 26px">{{cap}}</span>'
           '<button type="button" class="vx-b vx-g" aria-label="More" onClick="{{capUp}}" disabled="{{capMax}}" style="width: 44px; padding: 0">+</button></div></div>', pad='22px 26px 14px', extra='; flex: 3 1 480px; min-width: 0') + '''
<section class="vx-card" style="flex: 2 1 280px; min-width: 0; padding: 26px; display: flex; flex-direction: column; gap: 12px">
''' + label('Matching you right now') + '''
<p aria-live="polite" style="margin: 0; ''' + SERIF + '''; font-size: 64px; line-height: 1">{{matchTotal}}</p>
<p style="margin: 0; font-size: 14px; color: var(--sub)">{{matchWord}}</p>
<ul style="margin: 4px 0 0; padding: 0; list-style: none"><sc-for list="{{ranked5}}" as="s" hint-placeholder-count="5"><li style="display: flex; justify-content: space-between; gap: 10px; padding: 9px 0; border-top: 1px solid var(--line2); font-size: 13.5px"><span style="font-weight: 700">{{s.name}}</span><span style="color: var(--sub)">{{s.sector}} · {{s.ask}}</span></li></sc-for></ul>
<button type="button" class="vx-b vx-g vx-s" onClick="{{go.home}}" style="align-self: flex-start; margin-top: 6px">See them ranked</button>
</section>
</div>
<div style="display: flex; flex-wrap: wrap; gap: 22px; align-items: flex-start">''' + SHARP + DEAL + '''</div>''')

# ------------------------------------------------------------------ meetings
day_btn = ('<button type="button" class="vx-row" aria-pressed="{{d.pressed}}" onClick="{{d.pick}}" style="flex: 1 1 80px; display: flex; flex-direction: column; align-items: center; gap: 4px; padding: 14px 6px; border: 1.5px solid {{d.bd}}; border-radius: 18px; background: {{d.bg}}; color: var(--ink); font: inherit; cursor: pointer">'
           '<span style="font-size: 12.5px; font-weight: 700; color: var(--sub)">{{d.dow}}</span><span style="' + SERIF + '; font-size: 24px">{{d.n}}</span>'
           '<span aria-hidden="true" style="width: 7px; height: 7px; border-radius: 50%; background: {{d.dot}}"></span><span style="position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0)">{{d.sr}}</span></button>')
meet_li = ('<li style="display: flex; flex-wrap: wrap; align-items: center; gap: 12px 16px; padding: 16px 0; border-top: 1px solid var(--line2)">'
           '<span style="width: 88px; white-space: nowrap; ' + SERIF + '; font-size: 18px">{{m.time}}</span>'
           '<div style="flex: 1 1 200px; min-width: 0"><p style="margin: 0; font-size: 15px; font-weight: 700">{{m.title}}</p><p style="margin: 3px 0 0; font-size: 13px; color: var(--sub)">{{m.sub}}</p></div>'
           '<sc-if value="{{m.isCall}}" hint-placeholder-val="{{true}}"><div style="display: flex; gap: 8px"><button type="button" class="vx-b vx-g vx-s" onClick="{{m.chat}}">Chat</button><button type="button" class="vx-b vx-g vx-s" onClick="{{m.resch}}" disabled="{{m.reschDis}}">{{m.reschLabel}}</button></div></sc-if></li>')
meetings = page('meetings', '''
<div style="display: flex; gap: 10px; flex-wrap: wrap" role="group" aria-label="Pick a day"><sc-for list="{{days}}" as="d" hint-placeholder-count="7">''' + day_btn + '''</sc-for></div>
<div style="display: flex; flex-wrap: wrap; gap: 20px; align-items: flex-start">
''' + card(h2('{{dayTitle}}', 19) + '<ul style="margin: 10px 0 0; padding: 0; list-style: none"><sc-for list="{{dayMeet}}" as="m" hint-placeholder-count="1">' + meet_li + '</sc-for></ul>'
           '<sc-if value="{{dayEmpty}}" hint-placeholder-val="{{false}}"><p style="margin: 10px 0 6px; font-size: 14px; color: var(--sub)">Nothing that day. Book calls from an accepted request.</p></sc-if>', extra='; flex: 3 1 420px; min-width: 0') + '''
''' + card(h2('Coming up', 19) + '<ul style="margin: 10px 0 0; padding: 0; list-style: none"><sc-for list="{{allMeet}}" as="m" hint-placeholder-count="4"><li style="display: flex; gap: 12px; padding: 11px 0; border-top: 1px solid var(--line2)">'
           '<span style="width: 70px; flex-shrink: 0; font-size: 13px; font-weight: 700; color: var(--acc-ink)">{{m.day}}</span><span style="font-size: 13.5px"><strong>{{m.title}}</strong><br><span style="color: var(--sub)">{{m.time}} · {{m.sub}}</span></span></li></sc-for></ul>'
           '<sc-if value="{{noAll}}" hint-placeholder-val="{{false}}"><p style="margin: 10px 0 0; font-size: 14px; color: var(--sub)">Nothing booked yet.</p></sc-if>', extra='; flex: 2 1 280px; min-width: 0') + '''
</div>''')

# ------------------------------------------------------------------ E-Cells, incubators and demo days
ecell_li = ('<li style="display: flex; align-items: center; gap: 14px; padding: 14px 0; border-top: 1px solid var(--line2)">'
            '<span aria-hidden="true" style="width: 40px; height: 40px; border-radius: 50%; background: var(--chip); flex-shrink: 0; display: flex; align-items: center; justify-content: center; color: var(--chip-ink)">' + EGG + '</span>'
            '<div style="flex: 1; min-width: 0"><p style="margin: 0; font-size: 14.5px; font-weight: 700">{{e.name}}</p><p style="margin: 2px 0 0; font-size: 12.5px; color: var(--sub)">{{e.sub}}</p></div>'
            '<button type="button" class="vx-b vx-s {{e.cls}}" aria-pressed="{{e.pressed}}" onClick="{{e.toggle}}">{{e.label}}</button></li>')
rsvp_btn = '<button type="button" class="vx-tab" aria-pressed="{{o.pressed}}" onClick="{{o.pick}}" style="min-height: 36px; padding: 0 14px; font-size: 13px">{{o.t}}</button>'
demo_card = ('<article class="vx-card" style="padding: 20px 22px; display: flex; flex-direction: column; gap: 12px">'
             '<div style="display: flex; align-items: center; gap: 14px"><div style="width: 58px; padding: 8px 0; border-radius: 14px; background: var(--soft); text-align: center; flex-shrink: 0">'
             '<span style="display: block; font-size: 11.5px; font-weight: 700; color: var(--acc-ink)">{{d.mon}}</span><span style="display: block; ' + SERIF + '; font-size: 22px">{{d.n}}</span></div>'
             '<div style="min-width: 0"><h3 style="margin: 0; font-size: 15.5px; font-weight: 700">{{d.title}}</h3><p style="margin: 3px 0 0; font-size: 13px; color: var(--sub)">{{d.host}} · {{d.when}}{{d.venueShown}}</p></div></div>'
             '<div style="display: flex; flex-wrap: wrap; gap: 6px"><sc-for list="{{d.lineup}}" as="l" hint-placeholder-count="3"><span style="padding: 4px 10px; border-radius: 999px; background: var(--soft); font-size: 12px; font-weight: 600">{{l}}</span></sc-for></div>'
             '<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 10px; margin-top: auto"><span style="font-size: 13px; font-weight: 700">Going?</span>'
             '<div role="group" aria-label="RSVP" style="display: flex; gap: 4px; padding: 4px; border-radius: 999px; background: var(--soft)"><sc-for list="{{d.opts}}" as="o" hint-placeholder-count="3">' + rsvp_btn + '</sc-for></div></div></article>')
ecells = page('ecells', '''
<div style="display: flex; flex-wrap: wrap; gap: 22px; align-items: flex-start">
''' + card(h2('E-Cells and incubators', 19) + '<p style="margin: 6px 0 4px; font-size: 13.5px; line-height: 1.5; color: var(--sub)">At colleges, schools and institutes. Follow one to get its demo days.</p><ul style="margin: 0; padding: 0; list-style: none"><sc-for list="{{ecellList}}" as="e" hint-placeholder-count="4">' + ecell_li + '</sc-for></ul>'
           '<sc-if value="{{noHubs}}" hint-placeholder-val="{{false}}">' + EMPTY('No E-Cells or incubators have joined yet.') + '</sc-if>', extra='; flex: 2 1 320px; min-width: 0') + '''
<section aria-label="Demo days" style="flex: 3 1 420px; min-width: 0; display: flex; flex-direction: column; gap: 14px">
''' + h2('Demo days', 19) + '''
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 16px"><sc-for list="{{demoList}}" as="d" hint-placeholder-count="3">''' + demo_card + '''</sc-for></div>
<sc-if value="{{noDemo}}" hint-placeholder-val="{{false}}">''' + EMPTY('No demo days coming up. Follow an E-Cell or incubator to hear about theirs.') + '''</sc-if>
</section>
</div>''')

# ------------------------------------------------------------------ profile
def bstat(lab, val):
    return (f'<div style="min-width: 0; padding: 12px 14px; border-radius: 16px; background: var(--tile)"><p style="margin: 0; font-size: 11.5px; font-weight: 700; letter-spacing: 0.06em; text-transform: uppercase; color: var(--sub)">{lab}</p>'
            f'<p style="margin: 4px 0 0; {SERIF}; font-size: 20px">{val}</p></div>')


port_li = ('<li style="display: flex; align-items: center; gap: 12px; padding: 12px 0; border-top: 1px solid var(--line2)">'
           '<span aria-hidden="true" style="width: 34px; height: 34px; border-radius: 50%; flex-shrink: 0; background: radial-gradient(circle at 34% 30%, #FFF8E2 0%, #F6C453 44%, #E9800E 100%)"></span>'
           '<div style="flex: 1; min-width: 0"><p style="margin: 0; font-size: 14.5px; font-weight: 700">{{p.name}}</p><p style="margin: 2px 0 0; font-size: 12.5px; color: var(--sub)">{{p.sub}}</p></div>'
           '<button type="button" class="vx-b vx-g vx-s" onClick="{{p.remove}}" aria-label="Remove {{p.name}}">Remove</button></li>')
profile = page('profile', '''
<section aria-label="Your profile" style="position: relative; overflow: hidden; display: flex; flex-wrap: wrap; align-items: center; gap: 22px 30px; padding: 28px 30px; border-radius: 28px; border: 1px solid var(--line); background: var(--sigI)">
''' + ORB(150, '; right: -40px; top: -50px; opacity: 0.55') + INI(88, 30) + '''
<div style="flex: 1 1 240px; min-width: 0; position: relative">''' + eyebrow('Investor') + '''
<h2 style="margin: 6px 0 4px; ''' + SERIF + '''; font-size: 32px; letter-spacing: -0.02em; overflow-wrap: anywhere">{{me.name}}</h2>
<p style="margin: 0; font-size: 15px; color: var(--sub)">{{pf.headlineCity}}</p>
<p style="margin: 10px 0 0; display: inline-flex; align-items: center; gap: 6px; font-size: 13px; font-weight: 700">''' + SHIELD + ''' {{visLine}}</p></div>
<div style="flex: 1 1 320px; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px; position: relative">''' + bstat('Cheques', '{{chequeLabel}}') + bstat('Backed', '{{backedCount}}') + bstat('Conversations', '{{capShort}}') + bstat('Matches now', '{{matchTotal}}') + '''</div>
</section>
<div style="display: flex; flex-wrap: wrap; gap: 22px; align-items: flex-start">
<div style="flex: 3 1 440px; min-width: 0; display: flex; flex-direction: column; gap: 22px">
''' + card(h2('About you', 19) + '<p style="margin: 6px 0 8px; font-size: 13.5px; color: var(--sub)">Founders read this before they choose you.</p>' + prof_rows('meRows'), pad='20px 18px 10px') + '''
''' + card(head('Portfolio') + '<ul style="margin: 0; padding: 0; list-style: none"><sc-for list="{{portfolio}}" as="p" hint-placeholder-count="3">' + port_li + '</sc-for></ul>'
           '<sc-if value="{{noPort}}" hint-placeholder-val="{{false}}">' + EMPTY('Add companies you have backed. Founders like to see them.') + '</sc-if>'
           '<div style="display: flex; flex-wrap: wrap; gap: 8px; margin-top: 14px"><input class="vx-in" type="text" maxlength="80" placeholder="Company" aria-label="Company" value="{{pName}}" onChange="{{onPName}}" style="flex: 2 1 160px">'
           '<input class="vx-in" type="text" maxlength="120" placeholder="Sector · stage" aria-label="Sector and stage" value="{{pDetail}}" onChange="{{onPDetail}}" style="flex: 2 1 160px">'
           '<input class="vx-in" type="text" maxlength="10" placeholder="Year" aria-label="Year" value="{{pYear}}" onChange="{{onPYear}}" style="flex: 1 1 80px">'
           '<button type="button" class="vx-b vx-g vx-s" onClick="{{addPort}}" disabled="{{addPortDis}}" style="min-height: 44px">Add</button></div>') + '''
</div>
<div style="flex: 2 1 280px; min-width: 0; display: flex; flex-direction: column; gap: 22px">
''' + email_card('Verify your work email', 'Founders see a verified badge with your firm’s domain, so they know you are who you say. Venova never shows the address itself.', 'Work') + '''
''' + card(label('How founders see you') + '<div style="display: flex; align-items: center; gap: 12px; margin-top: 12px">' + INI(44, 15) +
           '<div style="min-width: 0"><p style="margin: 0; ' + SERIF + '; font-size: 20px; overflow-wrap: anywhere">{{me.name}}</p><p style="margin: 2px 0 0; font-size: 12.5px; color: var(--sub)">{{pf.line}}</p></div></div>'
           '<div style="display: flex; flex-wrap: wrap; gap: 6px; margin-top: 12px"><sc-for list="{{thesisSecs}}" as="t" hint-placeholder-count="3"><span style="padding: 4px 10px; border-radius: 999px; background: var(--chip); color: var(--chip-ink); font-size: 12px; font-weight: 600">{{t}}</span></sc-for></div>'
           '<p style="margin: 12px 0 0; font-size: 13.5px; line-height: 1.5; color: var(--sub)">Takes {{cap}} new conversations a month.</p>'
           '<button type="button" class="vx-b vx-g vx-s" onClick="{{go.thesis}}" style="margin-top: 14px">Edit your thesis</button>') + '''
''' + card(h2('Visibility', 19) + '<div style="display: flex; align-items: center; gap: 14px; margin-top: 12px"><div style="flex: 1; min-width: 0"><p style="margin: 0; font-size: 14.5px; font-weight: 700">{{visTitle}}</p><p style="margin: 3px 0 0; font-size: 13px; line-height: 1.45; color: var(--sub)">{{visText}}</p></div>'
           '<button type="button" class="vx-sw" role="switch" aria-checked="{{visible}}" aria-label="Visible to founders" onClick="{{toggleVis}}"></button></div>') + '''
</div>
</div>''')

settings = page('settings', f'''
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(340px, 1fr)); gap: 22px; align-items: start">
{theme_card()}
{account_card()}
{legal_card()}
</div>''')

MAIN = '\n'.join([home, startup, requests, messages, pipeline, thesis, meetings, ecells, profile, settings])

SCRIPT = r'''class Component extends DCLogic {
''' + JS_COMMON + r'''
  renderVals() {
    var self = this, st = this.state || {}, d = this.props.data || {};
    var S = d.startups || [], R = d.requests || [], T = d.thesis || { sec: [], stg: [], chq: [], geo: [] };
    var byId = {}; S.forEach(function (s) { byId[s.id] = s; });
    var vs = byId[st.view] || null;
    var v = this.nav([['home', ''], ['startup', vs ? vs.name : 'Startup'], ['requests', 'Requests'], ['messages', 'Messages'], ['pipeline', 'Pipeline'], ['thesis', 'Your thesis'],
      ['meetings', 'Meetings'], ['ecells', 'E-Cells, incubators and demo days'], ['profile', 'Profile'], ['settings', 'Settings']]);
    if ((st.page || 'home') === 'startup') v.cur[st.back || 'home'] = 'page';
    Object.assign(v, this.accountVals(), this.noticeVals({ home: v.go.home, requests: v.go.requests, messages: v.go.messages, ecells: v.go.ecells, pipeline: v.go.pipeline }));
    var me = d.me || {}, P = d.profile || {};
    v.me = me;
    var hour = Number(new Intl.DateTimeFormat('en-IN', { hour: 'numeric', hour12: false, timeZone: 'Asia/Kolkata' }).format(new Date()));
    v.greeting = hour < 12 ? 'Good morning' : hour < 17 ? 'Good afternoon' : 'Good evening';
    v.today = new Intl.DateTimeFormat('en-IN', { weekday: 'long', day: 'numeric', month: 'long', timeZone: 'Asia/Kolkata' }).format(new Date());
    v.chequeLabel = d.chequeLabel || 'Not set';
    v.pf = { headlineCity: [P.headline || 'Investor', P.city].filter(Boolean).join(' · '), line: [P.headline || 'Investor', (T.stg || []).join(', '), d.chequeLabel].filter(Boolean).join(' · ') };
    var cap = d.capacity || 4, used = d.used || 0;
    v.cap = cap; v.capShort = used + ' of ' + cap; v.capPct = Math.min(100, Math.round(used / cap * 100));
    v.capMin = cap <= 1; v.capMax = cap >= 12;
    var PF = d.profile || {}, wc = PF.weeklyCap || 10, prefNow = PF.contactPref || 'open';
    v.prefOpts = [['open', 'Direct requests and intros', 'Founders who match can write to you, up to your weekly number. Intros come first.'],
      ['intros', 'E-Cell intros only', 'Founders reach you only when their E-Cell or incubator vouches for them.']].map(function (o) {
      return { t: o[1], d: o[2], pressed: prefNow === o[0] ? 'true' : 'false', pick: function () { if (prefNow !== o[0]) self.run('setContact', { pref: o[0] }); } };
    });
    v.prefOpen = prefNow === 'open'; v.wc = wc; v.wcMin = wc <= 1; v.wcMax = wc >= (PF.capMax || 30);
    v.wcDown = function () { self.run('setContact', { cap: wc - 1 }, ''); };
    v.wcUp = function () { self.run('setContact', { cap: wc + 1 }, ''); };
    v.reqDays = d.requestDays || 14;
    v.myReply = (d.myReply || {}).text || '';
    v.directLine = prefNow === 'intros' ? 'Intros only' : (d.directWeek || 0) + ' of ' + wc;
    v.ev = this.emailVals({ verified: !!PF.workVerified, domain: PF.workDomain, email: PF.workEmail }, !!d.mailReady);
    v.capDown = function () { self.run('setCapacity', { value: cap - 1 }, ''); };
    v.capUp = function () { self.run('setCapacity', { value: cap + 1 }, ''); };
    v.backedCount = (d.portfolio || []).length;
    v.visible = P.visible ? 'true' : 'false';
    v.visLine = P.visible ? 'Visible to founders' : 'Paused · hidden from founders';
    v.visTitle = P.visible ? 'Visible to founders' : 'Paused';
    v.visText = P.visible ? 'Founders who fit your thesis can find you and send requests.' : 'Founders stop seeing you until you switch this back on.';
    v.toggleVis = function () { self.run('setVisible', { value: !P.visible }); };

    var open = function (id) { return function () { self.setState({ view: id, back: (self.state || {}).page || 'home', page: 'startup' }); try { window.scrollTo(0, 0); } catch (e) {} }; };
    var mk = function (s) {
      return Object.assign({}, s, { sectorShown: (s.sector || 'Sector not set') + ((s.sectorsExtra || []).length ? ' + ' + s.sectorsExtra.join(', ') : ''), size: 64, glow: Math.max(10, Math.round(10 + (s.score - 60) * 0.9)), open: open(s.id),
        save: function () { self.run('pipeSet', { startupId: s.id, stage: 'Saved' }); }, saveDis: !!s.pipe, saveLabel: s.pipe ? 'In pipeline · ' + s.pipe : 'Save to pipeline' });
    };
    var matches = S.filter(function (s) { return s.score >= 65 && !s.blocked; });
    v.matchTotal = matches.length;
    v.matchWord = matches.length === 1 ? 'startup on Venova fits this thesis.' : 'startups on Venova fit this thesis.';
    var t3 = matches.slice(0, 3).map(mk), SZ = [[128, 18, 58, 26], [164, 0, 90, 32], [112, 92, 46, 22]];
    var order = t3.length === 3 ? [t3[1], t3[0], t3[2]] : t3;
    v.trio = order.map(function (p, i) { var z = t3.length === 3 ? SZ[i] : SZ[1 + (i % 2)]; return Object.assign({}, p, { size: z[0], mt: t3.length === 3 ? z[1] : 0, glow: z[2], fs: z[3] }); });
    v.hasTrio = t3.length > 0; v.noTrio = !t3.length;
    v.noTrioText = (T.sec || []).length ? 'No startup fits your thesis yet. New founders join every week, or widen your thesis.' : 'Choose the sectors, stages and cheque size you back, and your brightest matches appear here.';
    var flt = st.filter || 'All';
    var fsecs = ['All'].concat((T.sec || []));
    if (fsecs.indexOf(flt) < 0) flt = 'All';
    v.filters = fsecs.map(function (k) { return { label: k, pressed: k === flt ? 'true' : 'false', pick: function () { self.setState({ filter: k }); } }; });
    v.ranked = matches.filter(function (s) { return flt === 'All' || s.sector === flt || (s.sectorsExtra || []).indexOf(flt) >= 0; }).map(mk);
    v.ranked5 = v.ranked.slice(0, 5);
    v.rankedEmpty = v.ranked.length === 0;
    v.rankedEmptyText = matches.length ? 'No matches in this sector yet.' : v.noTrioText;

    // one startup
    var x = vs ? mk(vs) : null;
    if (x) {
      var FX = {}; (x.factors || []).forEach(function (f) { FX[f.t] = f.ok; });
      var REASON = [['Sector', x.sectorShown, FX.Sector], ['Focus', (x.focus || []).join(', '), FX.Focus], ['Stage', x.stage, FX.Stage], ['Traction', x.tractionStage, FX.Traction],
        ['Cheque', x.ask || 'No ask yet', FX.Cheque], ['Model', [x.model].concat(x.customers || []).filter(Boolean).join(' · '), FX.Model]].filter(function (r) { return r[2] !== undefined; });
      Object.assign(x, { size: 76,
        verifyLine: x.verified ? 'Verified by ' + x.hubName : 'Not verified by an E-Cell or incubator yet', dpiitOk: !!x.dpiitOk, dpiitBy: x.dpiitBy,
        askShown: x.ask || '–', stageShown: x.stage || '–', cityShown: x.city || '–',
        tractionShown: x.traction || 'Not added yet', teamShown: x.team || 'Not added yet',
        reasons: REASON.map(function (r) { return { k: r[0], v: (r[1] || '–') + (r[2] ? ' fits your thesis' : ' is outside your thesis'), bg: r[2] ? '#F6C453' : 'var(--track)' }; }),
        hasDeckLink: !!x.deckUrl,
        deckText: x.deckUrl ? 'The founder shared their deck with you.' : x.hasDeck ? 'The deck opens once they send you a request.' : 'No deck added yet.',
        invite: function () { self.run('invite', { startupId: x.id }); },
        inviteDis: !!x.invited || !!x.requestStatus, inviteLabel: x.requestStatus ? 'Already sent you a request' : (x.invited ? 'Invited' : 'Invite to request') });
    }
    v.x = x || {};
    v.goBack = function () { self.setState({ page: (self.state || {}).back || 'home' }); };

    // requests
    var NEW = R.filter(function (r) { return r.status === 'sent' || r.status === 'opened'; });
    v.newReq = NEW.length; v.newBadge = NEW.length || '';
    v.newList = NEW.slice(0, 4).map(function (r) { return { name: r.name, sector: r.sector, ask: r.ask, score: r.score, ago: r.ago, openReq: function () { self.setState({ page: 'requests', reqSel: r.id, passing: false }); if (r.status === 'sent') self.run('openRequest', { id: r.id }, ''); } }; });
    v.noNew = NEW.length === 0;
    v.hasReqs = R.length > 0; v.noReqs = !R.length;
    var sel = R.filter(function (r) { return r.id === st.reqSel; })[0] || NEW[0] || R[0] || null;
    var SSTY = { sent: ['var(--btn)', 'var(--btn-ink)', 'New'], opened: ['var(--btn)', 'var(--btn-ink)', 'New'], accepted: ['#F2A33A', '#2E2315', 'Accepted'], passed: ['var(--soft)', 'var(--sub)', 'Passed'],
      expired: ['var(--soft)', 'var(--acc-ink)', 'No answer'], closed: ['var(--soft)', 'var(--sub)', 'Closed'] };
    v.reqList = R.map(function (r) { var on = sel && r.id === sel.id;
      return { name: r.name, sector: r.sector || 'Sector not set', ask: r.ask || 'No ask', score: r.score, ago: r.ago, statusWord: SSTY[r.status][2], sbg: SSTY[r.status][0], sfg: SSTY[r.status][1],
        isIntro: !!r.viaHub, via: r.viaHub,
        pressed: on ? 'true' : 'false', bg: on ? 'var(--soft)' : 'transparent',
        pick: function () { self.setState({ reqSel: r.id, passing: false, reason: null }); if (r.status === 'sent') self.run('openRequest', { id: r.id }, ''); } }; });
    if (sel) {
      v.q = { name: sel.name, pitch: sel.pitch || 'No pitch yet', noteShown: sel.note || 'No note.', founder: sel.founder ? '— ' + sel.founder + ', founder' : '', score: sel.score, size: 58, glow: 40,
        reasons: [sel.sec && 'Sector', sel.stg && 'Stage', sel.chq && 'Cheque'].filter(Boolean), readiness: sel.readiness, word: sel.word,
        verifyShort: sel.verified ? 'Verified by ' + sel.hubName : 'Not verified yet',
        isNew: sel.status === 'sent' || sel.status === 'opened' || sel.status === 'expired', isAccepted: sel.status === 'accepted', isPassed: sel.status === 'passed', passReason: sel.passReason,
        isClosed: sel.status === 'closed', isIntro: !!sel.viaHub, via: sel.viaHub, endorsement: sel.endorsement, dpiitOk: !!sel.dpiitOk, dpiitBy: sel.dpiitBy,
        hasClock: sel.status === 'sent' || sel.status === 'opened' || sel.status === 'expired',
        clock: sel.status === 'expired' ? 'Closed after ' + v.reqDays + ' days without an answer. You can still accept, or pass with a reason.' : 'Answer within ' + sel.daysLeft + (sel.daysLeft === 1 ? ' day' : ' days') + '. After that it closes by itself.',
        clockCol: sel.status === 'expired' || sel.daysLeft <= 3 ? 'var(--acc-ink)' : 'var(--sub)',
        open: open(sel.startupId), chat: function () { self.setState({ page: 'messages', thread: sel.id }); },
        meetTitle: 'Book a first call with ' + sel.name };
    } else v.q = {};
    var passing = !!st.passing;
    v.passing = passing; v.notPassing = !passing;
    v.acceptDis = used >= cap;
    v.accept = function () { if (sel) self.run('acceptRequest', { id: sel.id }); };
    v.startPass = function () { self.setState({ passing: true, reason: null }); };
    v.cancelPass = function () { self.setState({ passing: false, reason: null }); };
    var PR = ['Too early for me', 'Outside my sectors', 'Cheque size does not fit', 'No room this month', 'Not the right fit'];
    v.passReasons = PR.map(function (t) { return { t: t, pressed: st.reason === t ? 'true' : 'false', pick: function () { self.setState({ reason: t }); } }; });
    v.passDis = !st.reason;
    v.confirmPass = function () { var s = self.state || {}; if (!s.reason || !sel) return; self.setState({ passing: false }); self.run('passRequest', { id: sel.id, reason: s.reason }); };
    var mf = st.f || {};
    v.mDate = mf.mDate || ''; v.mTime = mf.mTime || '';
    var setF = function (k) { return function (e) { var f2 = Object.assign({}, (self.state || {}).f || {}); f2[k] = e.target.value; self.setState({ f: f2 }); }; };
    v.onMDate = setF('mDate'); v.onMTime = setF('mTime');
    v.bookDis = !(mf.mDate && mf.mTime);
    v.bookCall = function () { if (!sel) return; self.run('scheduleMeeting', { requestId: sel.id, date: mf.mDate, time: mf.mTime }).then(function (r) { if (r.ok) self.clearFields(['mDate', 'mTime']); }); };

    // messages
    var M = d.meetings || [];
    Object.assign(v, this.messageVals(d.threads || [], 'Accept a request and a chat with that founder opens here.', function (cur) {
      var meet = M.filter(function (m) { return m.requestId === cur.requestId && m.status === 'scheduled'; })[0];
      return { canMove: !!meet, askMove: function () { if (meet) self.run('askMove', { meetingId: meet.id }); } };
    }));
    var unreadMsg = (d.notices || []).filter(function (n) { return n.unread && n.page === 'messages'; }).length;
    v.msgBadge = unreadMsg || '';

    // pipeline
    var COLS = [['Saved', '#EFE0C2', 'Save startups from Brightest to keep them here.'], ['Talking', '#F6C453', 'Accept a request to start talking.'], ['Diligence', '#F2A33A', 'Move a startup here when you dig in.'], ['Invested', '#E9800E', 'Your cheques land here.'], ['Passed', 'var(--track)', 'Nothing passed yet.']];
    var NEXT = { Saved: 'Talking', Talking: 'Diligence', Diligence: 'Invested' };
    var PL = d.pipeline || [];
    v.cols = COLS.map(function (c) {
      var cards = PL.filter(function (p) { return p.stage === c[0] && byId[p.startupId]; }).map(function (p) {
        var s = byId[p.startupId];
        return { name: s.name, meta: [s.sector, s.ask, s.city].filter(Boolean).join(' · '), canMove: !!NEXT[c[0]], moveLabel: NEXT[c[0]] ? 'Move to ' + NEXT[c[0]] + ' →' : '',
          move: function () { self.run('pipeSet', { startupId: s.id, stage: NEXT[c[0]] }, ''); }, pass: function () { self.run('pipeSet', { startupId: s.id, stage: 'Passed', note: 'Passed from ' + c[0] }, ''); },
          hasNote: !!p.note, note: p.note, open: open(s.id) };
      });
      return { name: c[0], dot: c[1], count: cards.length, cards: cards, empty: cards.length === 0, hint: c[2] };
    });

    // thesis
    var O = d.options || {};
    var toggle = function (grp, key) { return function () { var t2 = JSON.parse(JSON.stringify(T)); var arr = t2[grp] || []; var i = arr.indexOf(key); if (i >= 0) arr.splice(i, 1); else arr.push(key); t2[grp] = arr; self.run('setThesis', { thesis: t2 }, ''); }; };
    var chips = function (grp, list) { return (list || []).map(function (k) { var key = typeof k === 'object' ? k.k : k, t = typeof k === 'object' ? k.label : k; return { t: t, pressed: (T[grp] || []).indexOf(key) >= 0 ? 'true' : 'false', pick: toggle(grp, key) }; }); };
    v.secChips = chips('sec', O.sectors); v.stageChips = chips('stg', O.stages); v.chequeChips = chips('chq', O.cheques); v.geoChips = chips('geo', O.geo);
    var save = function (patch) { self.run('setThesis', { thesis: Object.assign(JSON.parse(JSON.stringify(T)), patch) }, ''); };
    var availTags = []; (T.sec || []).forEach(function (sec) { ((O.focus || {})[sec] || []).forEach(function (t) { if (availTags.indexOf(t) < 0) availTags.push(t); }); });
    v.focusChips = chips('tags', availTags); v.focusSub = availTags.length ? 'Leave empty if you back the whole sector.' : 'Pick your sectors above first.';
    v.custChips = chips('cust', O.customers); v.modelChips = chips('model', O.models); v.helpChips = chips('help', O.help);
    v.tracChips = ['Any'].concat(O.traction || []).map(function (t) { var cur = T.trac || 'Any'; return { t: t, pressed: cur === t ? 'true' : 'false', pick: function () { save({ trac: t === 'Any' ? '' : t }); } }; });
    var STR = [['sec', 'Only my sectors', 'Hide startups in other sectors.'], ['stg', 'Only my stages', 'Hide startups at other stages.'], ['chq', 'Only my cheque size', 'Hide asks outside your cheque range.'],
      ['geo', 'Only my cities', 'Hide startups based elsewhere.'], ['trac', 'Only at my least traction or further', T.trac ? 'Hide startups before ' + T.trac + '.' : 'Set a least traction first.']];
    v.strictChips = STR.map(function (r) { var on = !!(T.strict || {})[r[0]];
      return { t: (on ? '✓ ' : '') + r[1], d: r[2], pressed: on ? 'true' : 'false', pick: function () { var st2 = Object.assign({}, T.strict || {}); if (on) delete st2[r[0]]; else st2[r[0]] = true; save({ strict: st2 }); } }; });
    var PF0 = d.profile || {}, SI = st.site || {};
    var setSite = function (patch) { self.setState({ site: Object.assign({}, (self.state || {}).site || {}, patch) }); };
    var siteUrl = SI.url == null ? (PF0.website || '') : SI.url;
    var readSite = function (payload) { setSite({ busy: true }); self.run('importThesis', payload).then(function (r) { setSite({ busy: false }); if (r.ok) setSite({ text: '' }); }); };
    v.site = { done: !!PF0.siteRead && !!PF0.website, doneText: 'Read from ' + (PF0.website || 'your text') + '. Check it below.',
      urlMode: !SI.textMode, textMode: !!SI.textMode, url: siteUrl, onUrl: function (e) { setSite({ url: e.target.value }); },
      urlKey: function (e) { if (e.key === 'Enter') { e.preventDefault(); v.site.read(); } },
      dis: !!SI.busy || siteUrl.trim().length < 4, btn: SI.busy ? 'Reading…' : (PF0.siteRead ? 'Read again' : 'Read my website'),
      read: function () { var u2 = (((self.state || {}).site || {}).url == null ? siteUrl : self.state.site.url).trim(); if (u2) readSite({ url: u2 }); },
      toText: function () { setSite({ textMode: true }); }, toUrl: function () { setSite({ textMode: false }); },
      text: SI.text || '', onText: function (e) { setSite({ text: e.target.value }); },
      textDis: !!SI.busy || (SI.text || '').trim().length < 80,
      readText: function () { readSite({ text: ((self.state || {}).site || {}).text || '' }); } };
    v.thesisSecs = T.sec || [];

    // meetings: a strip of seven days from today, India time
    var fmt = function (dt, o) { return new Intl.DateTimeFormat('en-IN', Object.assign({ timeZone: 'Asia/Kolkata' }, o)).format(new Date(dt)); };
    var dayKey = function (dt) { return fmt(dt, { year: 'numeric', month: '2-digit', day: '2-digit' }); };
    var items = M.map(function (m) { return { at: m.startsAt, title: m.title, sub: m.status === 'move_asked' ? 'You asked to move this call' : 'Video or phone call', isCall: true, id: m.id, requestId: m.requestId, status: m.status }; })
      .concat((d.demoDays || []).filter(function (x) { return x.rsvp === 'Going'; }).map(function (x) { return { at: x.startsAt, title: x.title, sub: x.host + (x.venue ? ' · ' + x.venue : ''), isCall: false }; }))
      .sort(function (a, b) { return new Date(a.at) - new Date(b.at); });
    var days = [];
    for (var k = 0; k < 7; k++) days.push(new Date(Date.now() + k * 86400000));
    var day = st.day || 0;
    v.days = days.map(function (dt, i) { var has = items.some(function (m) { return dayKey(m.at) === dayKey(dt); });
      return { dow: i === 0 ? 'Today' : fmt(dt, { weekday: 'short' }), n: fmt(dt, { day: 'numeric' }), pressed: i === day ? 'true' : 'false', bg: i === day ? 'var(--chip)' : 'var(--panel)', bd: i === day ? 'var(--acc)' : 'var(--line)',
        dot: has ? 'var(--acc)' : 'transparent', sr: has ? ', has plans' : '', pick: function () { self.setState({ day: i }); } }; });
    v.dayTitle = (day === 0 ? 'Today, ' : fmt(days[day], { weekday: 'long' }) + ', ') + fmt(days[day], { day: 'numeric', month: 'long' });
    v.dayMeet = items.filter(function (m) { return dayKey(m.at) === dayKey(days[day]); }).map(function (m) {
      return { time: fmt(m.at, { hour: 'numeric', minute: '2-digit' }), title: m.title, sub: m.sub, isCall: m.isCall,
        chat: function () { self.setState({ page: 'messages', thread: m.requestId }); },
        reschDis: m.status === 'move_asked', reschLabel: m.status === 'move_asked' ? 'New time asked' : 'Ask to move',
        resch: function () { self.run('askMove', { meetingId: m.id }); } };
    });
    v.dayEmpty = v.dayMeet.length === 0;
    v.allMeet = items.map(function (m) { return { day: dayKey(m.at) === dayKey(new Date()) ? 'Today' : fmt(m.at, { weekday: 'short', day: 'numeric' }), title: m.title, time: fmt(m.at, { hour: 'numeric', minute: '2-digit' }), sub: m.sub }; });
    v.noAll = !items.length;
    var weekEnd = Date.now() + 7 * 86400000;
    v.weekItems = v.allMeet.filter(function (m, i) { return new Date(items[i].at).getTime() < weekEnd; }).slice(0, 4);
    v.noWeek = !v.weekItems.length; v.weekCount = v.weekItems.length;

    // e-cells, incubators, demo days
    v.ecellList = (d.hubs || []).map(function (h) { return { name: h.name, sub: h.sub, label: h.following ? 'Following' : 'Follow', pressed: h.following ? 'true' : 'false', cls: h.following ? 'vx-g' : 'vx-p',
      toggle: function () { self.run('follow', { hubId: h.id, on: !h.following }, ''); } }; });
    v.noHubs = !(d.hubs || []).length;
    v.demoList = (d.demoDays || []).map(function (x) { return { title: x.title, host: x.host, mon: x.mon, n: x.n, when: x.when, venueShown: x.venue ? ' · ' + x.venue : '', lineup: x.lineup.length ? x.lineup : ['Line-up not shared yet'],
      opts: ['Going', 'Maybe', "Can't go"].map(function (o) { return { t: o, pressed: x.rsvp === o ? 'true' : 'false', pick: function () { self.run('rsvp', { demoDayId: x.id, status: o }, ''); } }; }) }; });
    v.noDemo = !(d.demoDays || []).length;

    // hero line
    v.heroLine = (t3.length ? t3.map(function (p) { return p.name; }).join(', ').replace(/, ([^,]*)$/, ' and $1') + (t3.length === 1 ? ' shines' : ' shine') + ' brightest this week. ' : '') +
      (NEW.length ? NEW.length + (NEW.length === 1 ? ' founder is' : ' founders are') + ' waiting on a reply.' : 'No founder is waiting on you.');

    // profile
    var up = function (field) { return function (val) { self.run('updateInvestor', { field: field, value: val }); }; };
    v.meRows = this.rows([
      { id: 'iname', label: 'Name', value: me.name, save: function (x2) { self.run('setName', { value: x2 }); } },
      { id: 'headline', label: 'Headline', value: P.headline, ph: 'Angel investor', save: up('headline') },
      { id: 'icity', label: 'City', value: P.city, save: up('city') },
      { id: 'background', label: 'Background', value: P.background, long: true, ph: 'What you did before investing', save: up('background') },
      { id: 'iemail', label: 'Email', value: me.email, type: 'email', save: function (x2) { self.run('setEmail', { value: x2 }); } },
      { id: 'ilinkedin', label: 'LinkedIn', value: P.linkedin, ph: 'linkedin.com/in/your-name', save: up('linkedin') }]);
    v.portfolio = (d.portfolio || []).map(function (p) { return { name: p.name, sub: [p.detail, p.year].filter(Boolean).join(' · '), remove: function () { self.run('removePortfolio', { id: p.id }, ''); } }; });
    v.noPort = !v.portfolio.length;
    v.pName = mf.pName || ''; v.pDetail = mf.pDetail || ''; v.pYear = mf.pYear || '';
    v.onPName = setF('pName'); v.onPDetail = setF('pDetail'); v.onPYear = setF('pYear');
    v.addPortDis = !(mf.pName || '').trim();
    v.addPort = function () { self.run('addPortfolio', { name: mf.pName, detail: mf.pDetail, year: mf.pYear }).then(function (r) { if (r.ok) self.clearFields(['pName', 'pDetail', 'pYear']); }); };
    return v;
  }
}'''

body = shell(IDCARD, NAV, MAIN, 'Investor')
html = doc('Venova investor app', body, SCRIPT)
os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
open(os.path.join(HERE, 'out', 'Investor.dc.html'), 'w').write(html)
print('investor', len(html))

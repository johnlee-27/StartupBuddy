import json
from icons import *
SERIF = "font-family: Fraunces, Georgia, serif; font-weight: 600"
g = json.load(open('shell.json'))
# tiny shell mark from the founder geometry (rooms only, scaled)
mini = '<svg aria-hidden="true" width="56" height="46" viewBox="0 0 460 380">' + ''.join(
    f'<path d="{d}" fill="{f}" stroke="#B58A55" stroke-width="10"></path>' for d, f in zip(g['rooms'], ['#FBEBD8'] * 3 + ['#F6C453'] + ['#FFFBF3'] * 2)) + '</svg>'
star = ('<svg aria-hidden="true" width="46" height="46" viewBox="0 0 46 46"><defs><radialGradient id="pl" cx="36%" cy="32%" r="70%"><stop offset="0" stop-color="#FFF6DA"></stop><stop offset="0.46" stop-color="#F6C453"></stop><stop offset="1" stop-color="#E9800E"></stop></radialGradient></defs>'
        '<circle cx="23" cy="23" r="21" fill="#F6C453" fill-opacity="0.18"></circle><circle cx="23" cy="23" r="14" fill="url(#pl)"></circle></svg>')
egg = ('<svg aria-hidden="true" width="40" height="48" viewBox="0 0 40 48"><path d="M20 2C9.5 2 3 18 3 29a17 17 0 0 0 34 0C37 18 30.5 2 20 2z" fill="#FFFDF8" stroke="#D9C7A8" stroke-width="1.6"></path>'
       '<circle cx="20" cy="30" r="9.5" fill="#F2A33A"></circle></svg>')
COLS = [
    ('Founders', 'Your shell', 'Your raise as a nautilus. Each chamber is a stage you finish, and the next one is always one clear step.', mini, '#FFFDF8', '#2E2315', '#6B5A43', [
        ('Your shell', 'Home. A calm start: tap any chamber of the shell to see what it holds. The week sits one scroll below.'),
        ('Readiness', 'The yolk score and the checklist that raises it.'),
        ('Matches', 'Every investor who fits, the score breakdown, and near-misses with what to fix.'),
        ('Requests', 'Three a week, each with a note. Sent, opened, accepted, or declined with a reason.'),
        ('Messages', 'Talk once an investor accepts, and book the first call.'),
        ('Profile', 'You and your startup, editable line by line, your private deck and how investors see you.')]),
    ('Investors', 'Brightest this week', 'A calm list, ranked by fit. The three closest matches glow as pearls at the top, so the day starts with a short list, not a crowd.', star, '#FFFDF8', '#2E2315', '#6B5A43', [
        ('Brightest', 'Home. The three brightest matches as pearls, then every match ranked one scroll below.'),
        ('Requests', 'Founder notes, the verified badge and the match reasons. Accept, or pass with a reason.'),
        ('Pipeline', 'Saved, talking, diligence, passed and invested, in one board.'),
        ('Your thesis', 'Sectors, stages, cheque range, geography and how many calls you can take a month.'),
        ('Meetings', 'Intro calls booked from the requests you accept.'),
        ('E-Cells and incubators', 'The hubs you follow, at any college, school or institute, and their demo days.'),
        ('Profile', 'Your background, portfolio and how founders see you. Pause your visibility any time.')]),
    ('E-Cells and incubators', 'The hatchery', 'For any E-Cell or incubator at a college, school, university or institute. The cohort is a nest of eggs; each yolk shows how ready a startup is.', egg, '#FFFDF8', '#2E2315', '#6B5A43', [
        ('Hatchery', 'Home. Your nest of eggs up top, every startup by readiness one scroll below.'),
        ('Verification', 'Vouch for founders. Investors see your badge on the ones you verify.'),
        ('Investor network', 'Invite the angels and funds who already come to your events.'),
        ('Demo days', 'Build the line-up, invite investors and track who is coming.'),
        ('Insights', 'Requests, replies, meetings and money raised across the cohort.'),
        ('Profile', 'What your hub is, the institution it belongs to, and its public page.'),
        ('Team and settings', 'Staff seats, theme and notifications.')]),
]
cols = ''
for who, motif, idea, mark, bg, fg, sub, pages in COLS:
    rows = ''.join(f'<li style="padding: 11px 0; border-top: 1px solid {"rgba(243,220,133,0.14)" if bg == "#1C140B" else "#F1E3C8"}"><p style="margin: 0; font-size: 15px; font-weight: 700">{t}</p><p style="margin: 3px 0 0; font-size: 13.5px; line-height: 1.5; color: {sub}">{d}</p></li>' for t, d in pages)
    border = 'rgba(243,220,133,0.2)' if bg == '#1C140B' else '#EADCC2'
    cols += (f'<section style="min-width: 0; padding: 24px 26px; border-radius: 26px; background: {bg}; color: {fg}; border: 1px solid {border}">'
             f'<div style="display: flex; align-items: center; gap: 14px">{mark}<div><p style="margin: 0; font-size: 12px; font-weight: 700; letter-spacing: 0.14em; text-transform: uppercase; color: {"#F6C453" if bg == "#1C140B" else "#B35A00"}">{who}</p>'
             f'<h2 style="margin: 2px 0 0; {SERIF}; font-size: 26px; letter-spacing: -0.02em">{motif}</h2></div></div>'
             f'<p style="margin: 12px 0 14px; font-size: 14.5px; line-height: 1.55; color: {sub}">{idea}</p>'
             f'<ul style="margin: 0; padding: 0; list-style: none">{rows}</ul></section>')
SHARED = [('One sign-in, three roles', 'People pick founder, investor, or E-Cell or incubator when they join; each lands on their own home.'),
          ('A chain of trust', 'E-Cells and incubators verify founders. Investors confirm who they are when they sign up.'),
          ('One match score', 'The same 100 points everywhere: sector 35, stage 25, cheque 25, geography 5, readiness 10.'),
          ('Requests with limits', 'Founders get three a week. Investors set how many calls they can take a month.'),
          ('Messages after a yes', 'A conversation opens only when an investor accepts a request.'),
          ('Never a cut of the raise', 'Venova introduces people. It never holds money or takes a share of what is raised.')]
shared = ''.join(f'<div style="min-width: 0"><p style="margin: 0; font-size: 15px; font-weight: 700">{t}</p><p style="margin: 4px 0 0; font-size: 13.5px; line-height: 1.5; color: #6B5A43">{d}</p></div>' for t, d in SHARED)
html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>What each login gets</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght,SOFT@9..144,500..700,100&amp;family=Plus+Jakarta+Sans:wght@400;500;600;700&amp;display=swap" rel="stylesheet">
<style>
body{{margin:0}}
a{{color:#B35A00}}a:hover{{color:#8A4500}}
</style>
</helmet>
<div style="width: 1440px; box-sizing: border-box; padding: 56px 64px 60px; background: #F6EFE3; color: #2E2315; font-family: 'Plus Jakarta Sans', system-ui, sans-serif">
<p style="margin: 0; font-size: 12.5px; font-weight: 700; letter-spacing: 0.16em; text-transform: uppercase; color: #B35A00">Venova app · for discussion</p>
<h1 style="margin: 8px 0 8px; {SERIF}; font-size: 44px; letter-spacing: -0.02em">What each login gets</h1>
<p style="margin: 0 0 32px; max-width: 760px; font-size: 16.5px; line-height: 1.55; color: #6B5A43">Three homes, one story from the landing page: E-Cells and incubators hatch startups, founders grow their shell chamber by chamber, and investors see the brightest few first. Every login comes in light and dark, with its own signature card that opens its profile.</p>
<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 24px; align-items: start">{cols}</div>
<section style="margin-top: 28px; padding: 26px 30px; border-radius: 26px; background: #FFFDF8; border: 1px solid #EADCC2">
<h2 style="margin: 0 0 18px; {SERIF}; font-size: 22px">Shared by all three</h2>
<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 20px 32px">{shared}</div>
</section>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":1200}}}}'>
class Component extends DCLogic {{
  renderVals() {{
    return {{}};
  }}
}}
</script>
</body>
</html>
'''
open('/home/claude/venova-app/project/Features.dc.html', 'w').write(html)
print(len(html))

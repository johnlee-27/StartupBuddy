"""Shared building blocks for the three Venova role apps (light and dark via CSS variables)."""
from icons import ic, CAL, SHIELD

SERIF = "font-family: Fraunces, Georgia, serif; font-weight: 600"
SANS = "font-family: 'Plus Jakarta Sans', system-ui, sans-serif"

HELMET = """<helmet>
<style>
body{margin:0}
.vx{--bg:#FBF6EC;--side:#F6EFE3;--panel:#FFFDF8;--soft:#F6EBD3;--line:#EADCC2;--line2:#F1E3C8;--ink:#2E2315;--sub:#6B5A43;--acc:#F2A33A;--acc-ink:#B35A00;--yolk:#F6C453;--chip:#F3DC85;--chip-ink:#2E2315;--btn:#2E2315;--btn-ink:#FFFDF8;--track:#EFE0C2;--pearl1:#FFFEFA;--pearl2:#FBEBD8;--pearl3:#EFCDA6;--shadow:0 24px 48px -40px rgba(107,90,67,.6);--sigF:linear-gradient(150deg,#FFFEFA 0%,#FBEBD8 55%,#EFCDA6 135%);--sigI:radial-gradient(circle at 92% 6%,rgba(246,196,83,.62) 0,rgba(246,196,83,.2) 30%,rgba(246,196,83,0) 58%),#FFFDF8;--sigE:repeating-linear-gradient(45deg,rgba(181,138,85,.14) 0 1.5px,transparent 1.5px 8px),repeating-linear-gradient(-45deg,rgba(181,138,85,.14) 0 1.5px,transparent 1.5px 8px),#FBF3E2;--tile:rgba(255,253,248,.66);--straw1:#E9CF9B;--straw2:#C9A46B;--straw3:#9C7A4C;--lead:#CDB68C;--say:#5C4C36;--hero:radial-gradient(ellipse at 78% 40%,rgba(246,196,83,.22),rgba(246,196,83,0) 60%);color-scheme:light}
.vx[data-theme="dark"]{--bg:#17110A;--side:#120D07;--panel:#211810;--soft:#2C2116;--line:rgba(243,220,133,.17);--line2:rgba(243,220,133,.1);--ink:#FFFDF8;--sub:#CDBFA4;--acc:#F2A33A;--acc-ink:#F6C453;--yolk:#F6C453;--chip:rgba(246,196,83,.2);--chip-ink:#F6C453;--btn:#F6C453;--btn-ink:#2E2315;--track:rgba(243,220,133,.16);--pearl1:#FFF6E6;--pearl2:#E9CFA8;--pearl3:#B98C55;--shadow:0 24px 48px -36px rgba(0,0,0,.8);--sigF:linear-gradient(150deg,#3D2D1B 0%,#2A1F13 55%,#4E3721 135%);--sigI:radial-gradient(circle at 92% 6%,rgba(246,196,83,.4) 0,rgba(246,196,83,.12) 30%,rgba(246,196,83,0) 58%),#211810;--sigE:repeating-linear-gradient(45deg,rgba(243,220,133,.08) 0 1.5px,transparent 1.5px 8px),repeating-linear-gradient(-45deg,rgba(243,220,133,.08) 0 1.5px,transparent 1.5px 8px),#241A10;--tile:rgba(0,0,0,.22);--straw1:#6E5432;--straw2:#9C7A4C;--straw3:#C9A46B;--lead:rgba(243,220,133,.36);--say:#D9CCB2;--hero:radial-gradient(ellipse at 78% 40%,rgba(246,196,83,.12),rgba(246,196,83,0) 60%);color-scheme:dark}
.vx a{color:var(--acc-ink)}.vx a:hover{color:var(--ink)}
.vx-nav{display:flex;align-items:center;gap:12px;width:100%;min-height:44px;padding:0 14px;border:0;border-radius:14px;background:transparent;color:var(--ink);font:inherit;font-size:14.5px;font-weight:600;text-align:left;cursor:pointer}
.vx-nav:hover{background:var(--soft)}.vx-nav[aria-current="page"]{background:var(--chip);color:var(--chip-ink);font-weight:700}
.vx-card{background:var(--panel);border:1px solid var(--line);border-radius:22px;box-shadow:var(--shadow)}
.vx-b{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:44px;padding:0 20px;border-radius:999px;border:1.5px solid transparent;font:inherit;font-size:14px;font-weight:700;text-decoration:none;cursor:pointer;transition:transform .2s,background-color .2s,border-color .2s}
.vx-b:hover{transform:translateY(-1px)}.vx-b:disabled{opacity:.45;cursor:not-allowed;transform:none}
.vx-p{background:var(--btn);color:var(--btn-ink)}.vx-a{background:var(--acc);color:#2E2315}.vx-g{background:transparent;border-color:var(--line);color:var(--ink)}.vx-g:hover{border-color:var(--acc)}
.vx-s{min-height:36px;padding:0 14px;font-size:13px}
.vx-chip{display:inline-flex;align-items:center;gap:6px;min-height:34px;padding:0 13px;border-radius:999px;border:1.5px solid var(--line);background:transparent;color:var(--ink);font:inherit;font-size:13px;font-weight:600;cursor:pointer}
.vx-chip[aria-pressed="true"]{background:var(--chip);border-color:var(--acc);color:var(--chip-ink)}
.vx-chip:disabled{opacity:.4;cursor:not-allowed}
.vx-opt{display:flex;flex-direction:column;align-items:flex-start;gap:3px;width:100%;box-sizing:border-box;min-height:64px;padding:12px 14px;border:1.5px solid var(--line);border-radius:16px;background:var(--panel);color:var(--ink);font:inherit;text-align:left;cursor:pointer;transition:border-color .15s,background-color .15s,transform .15s}
.vx-opt:hover{border-color:var(--acc);transform:translateY(-1px)}
.vx-opt[aria-pressed="true"]{border-color:var(--acc);background:var(--chip);box-shadow:inset 0 0 0 1px var(--acc)}
.vx-opt:focus-visible{outline:2px solid var(--acc);outline-offset:2px}
.vx-code{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace!important;letter-spacing:.3em;text-transform:uppercase;font-size:22px!important;font-weight:700;text-align:center}
.vx-code::placeholder{letter-spacing:.12em;font-size:15px;font-weight:600;color:var(--sub);opacity:.8}
.vx-lbl{margin:0;font-size:13.5px;font-weight:700}
.vx-hint{margin:0;font-size:12.5px;line-height:1.5;color:var(--sub)}
.vx-step{display:flex;align-items:center;gap:8px;padding:0;border:0;background:transparent;color:var(--sub);font:inherit;font-size:12.5px;font-weight:700;cursor:pointer}
.vx-step:disabled{cursor:default}
.vx-step[aria-current="step"]{color:var(--ink)}
.vx-row{transition:background-color .2s}.vx-row:hover{background:var(--soft)}
.vx-in{box-sizing:border-box;width:100%;min-height:44px;padding:0 14px;border:1.5px solid var(--line);border-radius:12px;background:var(--panel);color:var(--ink);font:inherit;font-size:14.5px}
.vx-in:focus-visible,.vx-b:focus-visible,.vx-nav:focus-visible,.vx-chip:focus-visible{outline:2px solid var(--acc);outline-offset:2px}
textarea.vx-in{min-height:96px;padding:12px 14px;resize:vertical;line-height:1.5}
.vx-sw{position:relative;width:46px;height:28px;flex-shrink:0;border:0;border-radius:999px;background:var(--track);cursor:pointer;transition:background-color .2s}
.vx-sw::after{content:'';position:absolute;left:3px;top:3px;width:22px;height:22px;border-radius:50%;background:var(--panel);box-shadow:0 1px 3px rgba(0,0,0,.25);transition:transform .2s}
.vx-sw[aria-checked="true"]{background:var(--acc)}.vx-sw[aria-checked="true"]::after{transform:translateX(18px)}
.vx-tab{min-height:40px;padding:0 16px;border:0;border-radius:999px;background:transparent;color:var(--sub);font:inherit;font-size:14px;font-weight:700;cursor:pointer}
.vx-tab[aria-pressed="true"]{background:var(--panel);color:var(--ink);box-shadow:0 2px 8px -4px rgba(0,0,0,.3)}
.vx-id{position:relative;overflow:hidden;display:flex;flex-direction:column;gap:12px;width:100%;box-sizing:border-box;padding:16px;border:1px solid var(--line);border-radius:22px;color:var(--ink);font:inherit;text-align:left;cursor:pointer;transition:border-color .2s,transform .2s}
.vx-id:hover{border-color:var(--acc);transform:translateY(-1px)}.vx-id:focus-visible,.vx-id[aria-current="page"]{outline:2px solid var(--acc);outline-offset:2px}
.vx-led{display:flex;flex-direction:column;gap:7px;font-size:13.5px;line-height:1.35}
.vx-lr{display:flex;align-items:baseline;gap:7px}.vx-lr>span{flex-shrink:0;color:var(--sub);font-weight:500}.vx-lr>i{flex:1;min-width:14px;height:0;border-bottom:2px dotted var(--lead);transform:translateY(-3px)}.vx-lr>b{font-weight:700;color:var(--ink);text-align:right}
.vx-say{margin:0 0 24px;max-width:30em;font-family:Fraunces,Georgia,serif;font-size:32px;line-height:1.28;letter-spacing:-.018em;text-wrap:pretty}
.vx-say h1,.vx-say p{display:inline;margin:0;font:inherit;letter-spacing:inherit}.vx-say h1{font-weight:600}.vx-say p{font-weight:380;color:var(--say)}
.vx-open{margin:10px 0 0;font-family:Fraunces,Georgia,serif;font-size:25px;line-height:1.25;font-weight:600;letter-spacing:-.015em;text-wrap:balance}.vx-open span{font-weight:380;color:var(--say)}
.vx-eggtag{position:relative;display:inline-block;margin:-4px 0 6px;padding:9px 18px 9px 34px;border:1.5px solid var(--straw2);border-radius:5px 12px 12px 5px;background:var(--panel);font-size:14.5px;font-weight:600;line-height:1.35;transform:rotate(-1.6deg);transform-origin:16px 50%}
.vx-eggtag::before{content:'';position:absolute;left:13px;top:50%;width:9px;height:9px;margin-top:-6px;border-radius:50%;background:var(--bg);border:1.5px solid var(--straw2)}
.vx-eggtag::after{content:'';position:absolute;left:18px;bottom:calc(50% + 6px);height:30px;border-left:1.5px solid var(--straw3);transform:rotate(7deg);transform-origin:0 100%;pointer-events:none}
.vx-ch{cursor:pointer;outline:none}.vx-ch path{transition:filter .2s}.vx-ch:hover path{filter:brightness(1.06) saturate(1.2)}.vx-ch:focus-visible path{stroke:var(--acc-ink);stroke-width:3px}
.vx-pb{display:flex;flex-direction:column;align-items:center;gap:10px;padding:0;border:0;background:transparent;color:var(--ink);font:inherit;cursor:pointer;transition:transform .25s}
.vx-pb:hover{transform:translateY(-4px)}.vx-pb:focus-visible{outline:2px solid var(--acc);outline-offset:6px;border-radius:12px}
.vx-egg{cursor:pointer;outline:none}.vx-egg .lift{transition:transform .2s}.vx-egg:hover .lift,.vx-egg[aria-pressed="true"] .lift{transform:translateY(-5px)}.vx-egg:focus-visible .shellp{stroke:var(--acc-ink);stroke-width:2.6}
@keyframes vxp{0%,100%{opacity:.2}50%{opacity:.95}}.vx-pulse{animation:vxp 2.2s ease-in-out infinite}
@media (prefers-reduced-motion: reduce){.vx-pulse{animation:none;opacity:.8}.vx-pb,.vx-id,.vx-b{transition:none}}
.vx{font-variation-settings:'SOFT' 100}
.vx-menu-btn{display:none}
.vx-sm-only{display:none!important}
.vx-drawer{display:flex;flex-direction:column;gap:6px}
.vx-toast{position:fixed;left:50%;bottom:24px;transform:translateX(-50%);z-index:60;max-width:min(92vw,520px);padding:12px 18px;border-radius:14px;background:var(--btn);color:var(--btn-ink);font-size:14px;font-weight:600;line-height:1.45;box-shadow:0 18px 40px -18px rgba(0,0,0,.55)}
.vx-toast[data-bad="true"]{background:#8A2E12;color:#FFFDF8}
.vx-demo{display:flex;flex-wrap:wrap;align-items:center;gap:6px 12px;padding:10px 16px;border-radius:14px;background:var(--chip);color:var(--chip-ink);font-size:13.5px;font-weight:600}
.vx-empty{padding:18px;border-radius:16px;border:1.5px dashed var(--line);color:var(--sub);font-size:14px;line-height:1.55}
select.vx-in{appearance:auto}
.vx-safe{display:flex;align-items:flex-start;gap:10px;padding:11px 14px;border-radius:14px;background:var(--soft);color:var(--ink);font-size:13px;line-height:1.5}
.vx-safe svg{flex-shrink:0;margin-top:1px}
.vx-warn{display:block;margin-top:8px;padding:8px 10px;border-radius:10px;background:#8A2E12;color:#FFFDF8;font-size:12.5px;font-weight:600;line-height:1.45}
.vx-tag{display:inline-flex;align-items:center;gap:5px;padding:4px 10px;border-radius:999px;font-size:12px;font-weight:700;white-space:nowrap}
.vx-link{padding:0;border:0;background:transparent;color:var(--sub);font:inherit;font-size:12.5px;font-weight:700;text-decoration:underline;text-underline-offset:3px;cursor:pointer}
.vx-link:hover{color:var(--ink)}
@media (max-width: 860px){
.vx{flex-direction:column;flex-wrap:nowrap!important}
.vx-aside{position:sticky;top:0;z-index:40;flex:none!important;max-width:none!important;width:100%;padding:10px 14px!important;border-right:0!important;border-bottom:1px solid var(--line)}
.vx-top{padding:0!important}
.vx-menu-btn{display:inline-flex}
.vx-sm-only{display:inline-flex!important}
.vx-head[data-empty="true"]{display:none!important}
.vx-drawer{display:none;max-height:calc(100vh - 70px);overflow:auto;padding:12px 2px 8px}
.vx[data-menu="open"] .vx-drawer{display:flex}
.vx-main{padding:16px 16px 56px!important;gap:18px!important}
.vx-hero{min-height:0!important;margin:0!important;padding:4px 0 8px!important}
.vx-say{font-size:26px;margin-bottom:20px}.vx-open{font-size:22px}
.vx-rq{grid-template-columns:minmax(0,1fr)!important}
.vx-hide-sm{display:none!important}
}
</style>
</helmet>"""

PEARL = 'background: radial-gradient(circle at 36% 34%, #FFF3C4 0%, #F6C453 45%, #E9800E 100%)'
SUN = ic('<circle cx="12" cy="12" r="4.5"></circle><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"></path>')
MOON = ic('<path d="M20 14.5A8.5 8.5 0 1 1 9.5 4a7 7 0 0 0 10.5 10.5z"></path>')


# House style for small text (Dec 2026): no caps label above a headline, no label stacked over a number.
#   say()     a greeting written as one short note, date included, all at one size
#   ledger()  name on the left, dotted leader, figure on the right, like an account book
#   runin()   the label opens the sentence it belongs to
#   opener()  a section heading that finishes its own thought
def say(hello, rest):
    return (f'<div class="vx-say"><h1>{hello}</h1> <p>{rest}</p></div>')


def ledger(rows, extra=''):
    return (f'<span class="vx-led"{(" style=" + chr(34) + extra + chr(34)) if extra else ""}>' +
            ''.join(f'<span class="vx-lr"><span>{k}</span><i aria-hidden="true"></i><b>{v}</b></span>' for k, v in rows) + '</span>')


def runin(lead, text, extra=''):
    return f'<p style="margin: 0; font-size: 14px; line-height: 1.55; white-space: pre-wrap{extra}"><strong>{lead}</strong> {text}</p>'


def opener(title, rest):
    return f'<h2 class="vx-open">{title} <span>{rest}</span></h2>'


def label(t):
    return f'<p style="margin: 0; font-size: 14px; font-weight: 700">{t}</p>'


def h2(t, size=21, extra=''):
    return f'<h2 style="margin: 0; {SERIF}; font-size: {size}px; letter-spacing: -0.01em{extra}">{t}</h2>'


def card(inner, pad='22px 24px', extra='', tag='section', attrs=''):
    a = (' ' + attrs) if attrs else ''
    return f'<{tag} class="vx-card"{a} style="padding: {pad}{extra}">{inner}</{tag}>'


def head(title, link_label=None, onclick=None):
    right = ''
    if link_label:
        right = f'<button type="button" onClick="{{{{{onclick}}}}}" style="border: 0; background: transparent; padding: 6px 0; color: var(--acc-ink); font: inherit; font-size: 13px; font-weight: 700; cursor: pointer">{link_label}</button>'
    return f'<div style="display: flex; align-items: baseline; justify-content: space-between; gap: 12px; margin-bottom: 10px">{h2(title, 19)}{right}</div>'


def ring(score_hole, pct_hole=None, size=46):
    """A match ring. score_hole is a template hole name (string with {{ }}) or a literal number."""
    pct = pct_hole or score_hole
    return (f'<svg aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 46 46" style="flex-shrink: 0">'
            f'<circle cx="23" cy="23" r="19" fill="none" style="stroke: var(--track)" stroke-width="4.5"></circle>'
            f'<circle cx="23" cy="23" r="19" fill="none" style="stroke: var(--acc)" stroke-width="4.5" stroke-linecap="round" pathLength="100" stroke-dasharray="{pct} 100" transform="rotate(-90 23 23)"></circle>'
            f'<text x="23" y="27.5" text-anchor="middle" style="{SERIF}; font-size: 13px; fill: var(--ink)">{score_hole}</text></svg>')


def bar(pct, color='var(--acc)', h=7):
    return (f'<span style="display: block; height: {h}px; border-radius: 999px; background: var(--track)">'
            f'<span style="display: block; width: {pct}%; height: 100%; border-radius: 999px; background: {color}; transition: width .4s"></span></span>')


def pill(text, bg='var(--chip)', fg='var(--chip-ink)'):
    return f'<span style="display: inline-flex; align-items: center; padding: 4px 11px; border-radius: 999px; background: {bg}; color: {fg}; font-size: 12px; font-weight: 700; white-space: nowrap">{text}</span>'


def nav_button(key, icon, label_, badge_hole=None):
    b = ''
    if badge_hole:
        b = (f'<sc-if value="{{{{{badge_hole}}}}}" hint-placeholder-val="{{{{true}}}}"><span style="margin-left: auto; min-width: 22px; height: 22px; padding: 0 7px; box-sizing: border-box; border-radius: 999px; background: var(--btn); color: var(--btn-ink); font-size: 11.5px; font-weight: 700; display: flex; align-items: center; justify-content: center">{{{{{badge_hole}}}}}</span></sc-if>')
    return (f'<button type="button" class="vx-nav" aria-current="{{{{cur.{key}}}}}" onClick="{{{{go.{key}}}}}">{icon}<span>{label_}</span>{b}</button>')


MENU = ic('<path d="M4 7h16M4 12h16M4 17h16"></path>')
CLOSE = ic('<path d="M6 6l12 12M18 6L6 18"></path>')
LOGOUT = ic('<path d="M15 4h3a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2h-3"></path><path d="M10 17l-5-5 5-5"></path><path d="M5 12h11"></path>')


def shell(idcard, nav_html, main_html, title_aria):
    """Sidebar: logo, the signature identity card (opens Profile), nav. On phones the sidebar
    becomes a top bar and the card and nav open as a menu. Main: a slim header, then the page."""
    return f'''<div class="vx" data-theme="{{{{theme}}}}" data-menu="{{{{menuState}}}}" style="min-height: 100vh; display: flex; flex-wrap: wrap; background: var(--bg); color: var(--ink); {SANS}">
<aside class="vx-aside" style="flex: 1 1 256px; max-width: 300px; box-sizing: border-box; padding: 22px 16px; display: flex; flex-direction: column; gap: 6px; background: var(--side); border-right: 1px solid var(--line)">
<div class="vx-top" style="display: flex; align-items: center; gap: 10px; padding: 0 8px 16px">
<a href="/" style="display: flex; align-items: center; gap: 10px; color: var(--ink); text-decoration: none"><span aria-hidden="true" style="width: 26px; height: 26px; border-radius: 50%; {PEARL}"></span>
<span style="{SERIF}; font-size: 22px; letter-spacing: -0.02em">Venova</span></a>
<button type="button" class="vx-sm-only vx-b vx-g vx-s" aria-label="{{{{themeLabel}}}}" onClick="{{{{toggleTheme}}}}" style="margin-left: auto; width: 44px; padding: 0">
<sc-if value="{{{{isLight}}}}" hint-placeholder-val="{{{{true}}}}">{MOON}</sc-if><sc-if value="{{{{isDark}}}}" hint-placeholder-val="{{{{false}}}}">{SUN}</sc-if></button>
<button type="button" class="vx-menu-btn vx-b vx-g vx-s" aria-expanded="{{{{menuOpen}}}}" aria-label="Menu" onClick="{{{{toggleMenu}}}}" style="width: 44px; padding: 0">
<sc-if value="{{{{menuClosed}}}}" hint-placeholder-val="{{{{true}}}}">{MENU}</sc-if><sc-if value="{{{{menuOpenB}}}}" hint-placeholder-val="{{{{false}}}}">{CLOSE}</sc-if></button>
</div>
<div class="vx-drawer">
{idcard}
<nav aria-label="{title_aria}" style="display: flex; flex-direction: column; gap: 4px; margin-top: 16px">
{nav_html}
<button type="button" class="vx-nav" onClick="{{{{logout}}}}" style="margin-top: 10px; color: var(--sub)">{LOGOUT}<span>Log out</span></button>
</nav>
</div>
</aside>
<main class="vx-main" style="flex: 999 1 560px; min-width: 0; box-sizing: border-box; padding: 22px 36px 56px; display: flex; flex-direction: column; gap: 22px">
<sc-if value="{{{{isDemo}}}}" hint-placeholder-val="{{{{false}}}}"><div class="vx-demo" role="note"><span>You are in a demo account. Other visitors share it, and it resets every hour.</span><a href="/signup" style="color: inherit; font-weight: 700">Create your own account</a></div></sc-if>
<header class="vx-head" data-empty="{{{{headEmpty}}}}" style="display: flex; align-items: center; gap: 14px; min-height: 44px">
<div style="flex: 1 1 auto; min-width: 0"><sc-if value="{{{{hasTitle}}}}" hint-placeholder-val="{{{{true}}}}"><h1 style="margin: 0; {SERIF}; font-size: 30px; letter-spacing: -0.02em">{{{{pageTitle}}}}</h1></sc-if></div>
<button type="button" class="vx-b vx-g vx-hide-sm" aria-label="{{{{themeLabel}}}}" onClick="{{{{toggleTheme}}}}" style="width: 44px; padding: 0">
<sc-if value="{{{{isLight}}}}" hint-placeholder-val="{{{{true}}}}">{MOON}</sc-if><sc-if value="{{{{isDark}}}}" hint-placeholder-val="{{{{false}}}}">{SUN}</sc-if>
</button>
</header>
{main_html}
<sc-if value="{{{{toast}}}}" hint-placeholder-val="{{{{false}}}}"><div class="vx-toast" role="status" aria-live="polite" data-bad="{{{{toastBad}}}}">{{{{toast}}}}</div></sc-if>
</main>
</div>'''


def prof_rows(hole, label_w=150):
    """Editable label/value rows driven by rows() in the script."""
    return (f'<sc-for list="{{{{{hole}}}}}" as="r" hint-placeholder-count="4">'
            '<div class="vx-row" style="display: flex; flex-wrap: wrap; align-items: center; gap: 8px 14px; padding: 12px 10px; border-top: 1px solid var(--line2); border-radius: 10px">'
            f'<span style="flex: 0 0 {label_w}px; font-size: 13px; font-weight: 700; color: var(--sub)">{{{{r.k}}}}</span>'
            '<sc-if value="{{r.view}}" hint-placeholder-val="{{true}}"><div style="flex: 1 1 220px; min-width: 0; display: flex; align-items: center; gap: 12px">'
            '<span style="flex: 1; min-width: 0; font-size: 14.5px; line-height: 1.5; overflow-wrap: anywhere; color: {{r.col}}">{{r.shown}}</span>'
            '<button type="button" class="vx-b vx-g vx-s" onClick="{{r.edit}}" aria-label="Edit {{r.k}}">{{r.editLabel}}</button></div></sc-if>'
            '<sc-if value="{{r.editing}}" hint-placeholder-val="{{false}}"><div style="flex: 1 1 220px; min-width: 0; display: flex; flex-wrap: wrap; align-items: center; gap: 8px">'
            '<sc-if value="{{r.isText}}" hint-placeholder-val="{{true}}"><input class="vx-in" type="{{r.inputType}}" value="{{r.draft}}" onChange="{{r.onDraft}}" onKeyDown="{{r.onKey}}" placeholder="{{r.ph}}" aria-label="{{r.k}}" style="flex: 1 1 200px; min-height: 40px"></sc-if>'
            '<sc-if value="{{r.isLong}}" hint-placeholder-val="{{false}}"><textarea class="vx-in" value="{{r.draft}}" onChange="{{r.onDraft}}" placeholder="{{r.ph}}" aria-label="{{r.k}}" style="flex: 1 1 100%; min-height: 84px"></textarea></sc-if>'
            '<sc-if value="{{r.isSelect}}" hint-placeholder-val="{{false}}"><select class="vx-in" value="{{r.draft}}" onChange="{{r.onDraft}}" aria-label="{{r.k}}" style="flex: 1 1 200px; min-height: 40px"><sc-for list="{{r.options}}" as="o" hint-placeholder-count="4"><option value="{{o.v}}">{{o.t}}</option></sc-for></select></sc-if>'
            '<button type="button" class="vx-b vx-p vx-s" onClick="{{r.save}}">Save</button><button type="button" class="vx-b vx-g vx-s" onClick="{{r.cancel}}">Cancel</button></div></sc-if>'
            '</div></sc-for>')


def page(key, inner):
    return f'<sc-if value="{{{{is.{key}}}}}" hint-placeholder-val="{{{{false}}}}">\n<div style="display: flex; flex-direction: column; gap: 22px">{inner}</div>\n</sc-if>'


def doc(title, body, script, preview=(1440, 1000)):
    import re
    body = re.sub(r'minmax\((\d+)px, 1fr\)', lambda m: 'minmax(min(100%, ' + m.group(1) + 'px), 1fr)', body)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
{HELMET}
{body}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{preview[0]},"height":{preview[1]}}}}}'>
{script}
</script>
</body>
</html>
'''


# common JS: navigation + theme
JS_COMMON = r'''
  nav(pages) {
    var self = this, st = this.state || {}, cur = st.page || pages[0][0];
    var go = {}, curm = {}, is = {}, title = '';
    pages.forEach(function (p) {
      go[p[0]] = function () { self.setState({ page: p[0], editing: null, draft: null, menu: false, pe: null, sd: null, leaveOpen: false }); try { window.scrollTo(0, 0); } catch (e) {} };
      curm[p[0]] = p[0] === cur ? 'page' : 'false';
      is[p[0]] = p[0] === cur;
      if (p[0] === cur) title = p[1];
    });
    var theme = st.theme || this.props.initialTheme || 'light';
    var setTheme = function (t) { self.setState({ theme: t }); try { localStorage.setItem('venova-theme', t); } catch (e) {} };
    var menu = !!st.menu;
    return {
      go: go, cur: curm, is: is, pageTitle: title, hasTitle: !!title, headEmpty: title ? 'false' : 'true', theme: theme,
      isLight: theme === 'light', isDark: theme === 'dark',
      themeLabel: theme === 'light' ? 'Switch to dark theme' : 'Switch to light theme',
      toggleTheme: function () { setTheme(((self.state || {}).theme || self.props.initialTheme || 'light') === 'dark' ? 'light' : 'dark'); },
      setLight: function () { setTheme('light'); },
      setDark: function () { setTheme('dark'); },
      lightPressed: theme === 'light' ? 'true' : 'false', darkPressed: theme === 'dark' ? 'true' : 'false',
      menuState: menu ? 'open' : 'closed', menuOpen: menu ? 'true' : 'false', menuClosed: !menu, menuOpenB: menu,
      toggleMenu: function () { self.setState({ menu: !(self.state || {}).menu }); },
      logout: function () { if (self.props.logout) self.props.logout(); },
      toWork: function () { try { var el = document.getElementById('vx-work'); if (el) el.scrollIntoView({ behavior: 'smooth', block: 'start' }); } catch (e) {} },
      toast: st.toast || '', toastBad: st.toastBad ? 'true' : 'false',
      isDemo: !!(this.props.data && this.props.data.me && this.props.data.me.demo)
    };
  }
  run(type, payload, okMsg) {
    var self = this;
    if (!this.props.act) return Promise.resolve({ ok: false });
    return this.props.act(Object.assign({ type: type }, payload || {})).then(function (r) {
      r = r || {};
      var msg = r.ok ? (okMsg != null ? okMsg : r.msg) : (r.error || 'Something went wrong.');
      self.setState({ toast: msg || '', toastBad: !r.ok });
      clearTimeout(self._tt);
      if (msg) self._tt = setTimeout(function () { self.setState({ toast: '' }); }, 4200);
      return r;
    });
  }
  rows(defs) {
    var self = this, st = this.state || {}, ed = st.editing;
    return defs.map(function (d) {
      var val = d.value == null ? '' : String(d.value), on = ed === d.id;
      var kind = d.options ? 'select' : (d.long ? 'long' : 'text');
      var save = function () {
        var s2 = self.state || {}; var nv = s2.draft == null ? val : String(s2.draft);
        self.setState({ editing: null, draft: null });
        if (nv.trim() !== val.trim()) d.save(nv.trim());
      };
      return { k: d.label, shown: val || d.empty || 'Not added yet', col: val ? 'var(--ink)' : 'var(--sub)', editLabel: val ? 'Edit' : 'Add',
        editing: on, view: !on, isText: kind === 'text', isLong: kind === 'long', isSelect: kind === 'select', inputType: d.type || 'text', ph: d.ph || '',
        options: (d.options || []).map(function (o) { return typeof o === 'object' ? o : { v: o, t: o }; }),
        draft: on ? (st.draft != null ? st.draft : (val || (d.options ? (typeof d.options[0] === 'object' ? d.options[0].v : d.options[0]) : ''))) : '',
        edit: function () { self.setState({ editing: d.id, draft: val || (d.options ? (typeof d.options[0] === 'object' ? d.options[0].v : d.options[0]) : '') }); },
        onDraft: function (e) { self.setState({ draft: e.target.value }); },
        onKey: function (e) { if (e.key === 'Enter') { e.preventDefault(); save(); } if (e.key === 'Escape') self.setState({ editing: null, draft: null }); },
        save: save,
        cancel: function () { self.setState({ editing: null, draft: null }); } };
    });
  }
  field(name) {
    var st = this.state || {};
    return { value: (st.f && st.f[name]) || '', on: function (e) { var f = Object.assign({}, (this.state || {}).f || {}); f[name] = e.target.value; this.setState({ f: f }); }.bind(this) };
  }
  clearFields(names) {
    var f = Object.assign({}, (this.state || {}).f || {});
    names.forEach(function (n) { delete f[n]; });
    this.setState({ f: f });
  }
  accountVals() {
    var self = this, st = this.state || {}, f = st.f || {};
    var fv = function (n) { return f[n] || ''; };
    var on = function (n) { return function (e) { var f2 = Object.assign({}, (self.state || {}).f || {}); f2[n] = e.target.value; self.setState({ f: f2 }); }; };
    return {
      pwCur: fv('pwCur'), pwNew: fv('pwNew'), onPwCur: on('pwCur'), onPwNew: on('pwNew'), pwDis: !fv('pwCur') || fv('pwNew').length < 8,
      changePw: function () { self.run('changePassword', { current: fv('pwCur'), next: fv('pwNew') }).then(function (r) { if (r.ok) self.clearFields(['pwCur', 'pwNew']); }); },
      delPw: fv('delPw'), onDelPw: on('delPw'), delOpen: !!st.delOpen, delClosed: !st.delOpen,
      openDel: function () { self.setState({ delOpen: true }); }, closeDel: function () { self.setState({ delOpen: false }); self.clearFields(['delPw']); },
      delDis: !fv('delPw'),
      doDelete: function () { self.run('deleteAccount', { password: fv('delPw') }).then(function (r) { if (r.ok && r.deleted) { try { window.location.href = '/?deleted=1'; } catch (e) {} } }); }
    };
  }
  messageVals(threads, empty, extra, safety) {
    var self = this, st = this.state || {};
    var RR = ['Asked me to pay a fee', 'Not who they say they are', 'Rude or harassing', 'Spam'];
    var T = threads || [];
    var cur = T.filter(function (t) { return t.requestId === st.thread; })[0] || T[0] || null;
    var draft = st.draftMsg || '';
    var send = function () {
      var txt = ((self.state || {}).draftMsg || '').trim();
      if (!txt || !cur) return;
      self.setState({ draftMsg: '' });
      self.run('sendMessage', { requestId: cur.requestId, body: txt }, '');
    };
    return {
      hasThreads: T.length > 0, noThreads: T.length === 0, noThreadText: empty,
      threads: T.map(function (t) { var last = t.messages[t.messages.length - 1]; var on = cur && t.requestId === cur.requestId;
        return { name: t.name, ini: t.ini, last: last ? last.body : t.sub, pressed: on ? 'true' : 'false', bg: on ? 'var(--soft)' : 'transparent', pick: function () { self.setState({ thread: t.requestId }); } }; }),
      th: cur ? Object.assign({ name: cur.name, sub: cur.sub, hasMeeting: !!cur.meeting, meeting: cur.meeting ? (cur.meeting.status === 'move_asked' ? 'Moving: ' : 'Call: ') + cur.meeting.when : '',
        closed: !!cur.closed, open: !cur.closed, canReport: !cur.closed }, extra ? extra(cur) : {}) : {},
      safetyText: safety || 'Never share bank details or send money through Venova. If something feels wrong, report it.',
      rep: {
        on: !!st.repOpen && !!cur && !cur.closed,
        open: function () { self.setState({ repOpen: true, repReason: null }); },
        cancel: function () { self.setState({ repOpen: false, repReason: null }); },
        reasons: RR.map(function (t) { return { t: t, pressed: st.repReason === t ? 'true' : 'false', pick: function () { self.setState({ repReason: t }); } }; }),
        dis: !st.repReason,
        send: function () { var s2 = self.state || {}; if (!cur || !s2.repReason) return; self.setState({ repOpen: false }); self.run('report', { requestId: cur.requestId, reason: s2.repReason }); }
      },
      bubbles: cur ? cur.messages.map(function (m) {
        return { t: m.body, ago: m.ago, jc: m.system ? 'center' : (m.mine ? 'flex-end' : 'flex-start'), bg: m.system ? 'transparent' : (m.mine ? 'var(--chip)' : 'var(--soft)'),
          who: m.system ? 'Venova' : (m.mine ? 'You' : cur.name), fs: m.system ? '13px' : '14px', col: m.system ? 'var(--sub)' : 'var(--ink)', feeWarn: !!m.feeWarn };
      }) : [],
      draftMsg: draft, onDraftMsg: function (e) { self.setState({ draftMsg: e.target.value }); },
      msgKey: function (e) { if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); send(); } },
      msgDis: !draft.trim(), sendMsg: send
    };
  }
  emailVals(cur, mailReady) {
    var self = this, st = this.state || {}, ev = st.ev || {};
    var setEv = function (k, val) { var e2 = Object.assign({}, (self.state || {}).ev || {}); e2[k] = val; self.setState({ ev: e2 }); };
    var verified = !!cur.verified && !ev.redo;
    var demo = !!((this.props.data || {}).me || {}).demo;
    var email = ev.email == null ? (cur.email || '') : ev.email;
    return {
      verified: verified, notVerified: !verified, domain: cur.domain || '', mailOff: !mailReady && !demo,
      askEmail: !ev.sentTo, askCode: !!ev.sentTo, sentTo: ev.sentTo || '',
      email: email, onEmail: function (e) { setEv('email', e.target.value); },
      sendDis: !mailReady || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email.trim()) || !!ev.busy,
      send: function () {
        var em = email.trim(); setEv('busy', true);
        self.run('sendEmailCode', { email: em }).then(function (r) { var e2 = Object.assign({}, (self.state || {}).ev || {}); e2.busy = false; if (r.ok && r.codeSent) { e2.sentTo = em; e2.code = ''; } self.setState({ ev: e2 }); });
      },
      code: ev.code || '', onCode: function (e) { setEv('code', String(e.target.value).replace(/\D/g, '').slice(0, 6)); },
      checkDis: String(ev.code || '').length !== 6,
      check: function () { self.run('checkEmailCode', { code: ev.code }).then(function (r) { if (r.ok) self.setState({ ev: {} }); }); },
      back: function () { self.setState({ ev: { email: email } }); },
      redo: function () { self.setState({ ev: { redo: true, email: '' } }); }
    };
  }
  noticeVals(goMap) {
    var self = this, d = this.props.data || {}, go = goMap || {};
    var list = (d.notices || []).slice(0, 6);
    var unread = list.filter(function (n) { return n.unread; }).length;
    return {
      notices: list.map(function (n) { return { body: n.body, ago: n.ago, dot: n.unread ? 'var(--acc)' : 'transparent', open: go[n.page] || function () {}, hasPage: !!go[n.page] }; }),
      noNotices: list.length === 0, readAllText: unread === 1 ? 'Mark as read' : 'Mark ' + unread + ' as read', hasUnread: unread > 0,
      readAll: function () { self.run('readNotices', {}, ''); }
    };
  }
'''


# ---------------------------------------------------------------- shared cards
def updates_card():
    li = ('<li style="display: flex; gap: 10px; padding: 10px 0; border-top: 1px solid var(--line2)">'
          '<span aria-hidden="true" style="width: 8px; height: 8px; margin-top: 7px; border-radius: 50%; flex-shrink: 0; background: {{n.dot}}"></span>'
          '<div style="flex: 1; min-width: 0"><p style="margin: 0; font-size: 13.5px; line-height: 1.5">{{n.body}}</p>'
          '<p style="margin: 2px 0 0; font-size: 12px; color: var(--sub)">{{n.ago}}'
          '<sc-if value="{{n.hasPage}}" hint-placeholder-val="{{true}}"><button type="button" onClick="{{n.open}}" style="margin-left: 8px; padding: 0; border: 0; background: transparent; color: var(--acc-ink); font: inherit; font-weight: 700; cursor: pointer">Open</button></sc-if></p></div></li>')
    return card(
        '<div style="display: flex; align-items: baseline; justify-content: space-between; gap: 12px; margin-bottom: 6px">' + h2('Updates', 19) +
        '<sc-if value="{{hasUnread}}" hint-placeholder-val="{{true}}"><button type="button" onClick="{{readAll}}" style="border: 0; background: transparent; padding: 6px 0; color: var(--acc-ink); font: inherit; font-size: 13px; font-weight: 700; cursor: pointer">{{readAllText}}</button></sc-if></div>'
        '<ul style="margin: 0; padding: 0; list-style: none"><sc-for list="{{notices}}" as="n" hint-placeholder-count="3">' + li + '</sc-for></ul>'
        '<sc-if value="{{noNotices}}" hint-placeholder-val="{{false}}"><p class="vx-empty" style="margin: 6px 0 0">Nothing new yet. Requests, replies and verifications show up here.</p></sc-if>')


def theme_card():
    seg = ('<div role="group" aria-label="Theme" style="display: flex; gap: 4px; padding: 4px; border-radius: 999px; background: var(--soft)">'
           '<button type="button" class="vx-tab" aria-pressed="{{lightPressed}}" onClick="{{setLight}}">Light</button>'
           '<button type="button" class="vx-tab" aria-pressed="{{darkPressed}}" onClick="{{setDark}}">Dark</button></div>')
    return card(h2('Appearance', 19) + srow('Theme', 'Light or dark. Kept on this device.', seg), pad='20px 24px 8px')


def srow(title, sub, ctrl):
    return (f'<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 10px 16px; padding: 14px 0; border-top: 1px solid var(--line2)">'
            f'<div style="flex: 1 1 200px; min-width: 0"><p style="margin: 0; font-size: 14.5px; font-weight: 700">{title}</p><p style="margin: 3px 0 0; font-size: 13px; color: var(--sub); overflow-wrap: anywhere">{sub}</p></div>{ctrl}</div>')


def account_card():
    pw = ('<div style="padding: 14px 0; border-top: 1px solid var(--line2)"><p style="margin: 0 0 10px; font-size: 14.5px; font-weight: 700">Change password</p>'
          '<div style="display: flex; flex-wrap: wrap; gap: 8px">'
          '<input class="vx-in" type="password" autocomplete="current-password" placeholder="Current password" aria-label="Current password" value="{{pwCur}}" onChange="{{onPwCur}}" style="flex: 1 1 180px">'
          '<input class="vx-in" type="password" autocomplete="new-password" placeholder="New password, 8+ characters" aria-label="New password" value="{{pwNew}}" onChange="{{onPwNew}}" style="flex: 1 1 180px">'
          '<button type="button" class="vx-b vx-g vx-s" onClick="{{changePw}}" disabled="{{pwDis}}" style="min-height: 44px">Change</button></div></div>')
    dele = ('<div style="padding: 14px 0 4px; border-top: 1px solid var(--line2)">'
            '<sc-if value="{{delClosed}}" hint-placeholder-val="{{true}}"><div style="display: flex; flex-wrap: wrap; align-items: center; gap: 10px 16px"><div style="flex: 1 1 200px"><p style="margin: 0; font-size: 14.5px; font-weight: 700">Delete account</p><p style="margin: 3px 0 0; font-size: 13px; color: var(--sub)">Removes your account and everything in it. This cannot be undone.</p></div>'
            '<button type="button" class="vx-b vx-g vx-s" onClick="{{openDel}}">Delete account</button></div></sc-if>'
            '<sc-if value="{{delOpen}}" hint-placeholder-val="{{false}}"><p style="margin: 0 0 10px; font-size: 14px; font-weight: 700">Type your password to delete your account for good.</p>'
            '<div style="display: flex; flex-wrap: wrap; gap: 8px"><input class="vx-in" type="password" autocomplete="current-password" placeholder="Password" aria-label="Password" value="{{delPw}}" onChange="{{onDelPw}}" style="flex: 1 1 200px">'
            '<button type="button" class="vx-b vx-s" onClick="{{doDelete}}" disabled="{{delDis}}" style="min-height: 44px; background: #8A2E12; color: #FFFDF8">Delete for good</button>'
            '<button type="button" class="vx-b vx-g vx-s" onClick="{{closeDel}}" style="min-height: 44px">Cancel</button></div></sc-if></div>')
    return card(h2('Account', 19) + srow('Signed in as', '{{me.email}}', '<button type="button" class="vx-b vx-g vx-s" onClick="{{logout}}">Log out</button>') + pw + dele, pad='20px 24px 14px')


def legal_card():
    return card(h2('Your data', 19) + '<p style="margin: 8px 0 0; font-size: 13.5px; line-height: 1.6; color: var(--sub)">Read how Venova uses your information in the <a href="/privacy">Privacy Policy</a> and the rules in the <a href="/terms">Terms of Use</a>. Questions or a privacy request: <a href="mailto:venova.org@gmail.com">venova.org@gmail.com</a>.</p>', pad='20px 24px')


# ---------------------------------------------------------------- message threads (founder and investor)
thread_btn = ('<button type="button" class="vx-row" aria-pressed="{{t.pressed}}" onClick="{{t.pick}}" style="display: flex; align-items: center; gap: 12px; width: 100%; padding: 12px; border: 0; border-radius: 14px; background: {{t.bg}}; color: var(--ink); font: inherit; text-align: left; cursor: pointer">'
              f'<span aria-hidden="true" style="width: 40px; height: 40px; border-radius: 50%; background: var(--chip); color: var(--chip-ink); display: flex; align-items: center; justify-content: center; {SERIF}; font-size: 14px; flex-shrink: 0">{{{{t.ini}}}}</span>'
              '<span style="flex: 1; min-width: 0"><span style="display: block; font-size: 14px; font-weight: 700">{{t.name}}</span><span style="display: block; margin-top: 2px; font-size: 12.5px; color: var(--sub); white-space: nowrap; overflow: hidden; text-overflow: ellipsis">{{t.last}}</span></span></button>')
bubble = ('<div style="display: flex; justify-content: {{b.jc}}"><p style="margin: 0; max-width: min(80%, 560px); padding: 12px 16px; border-radius: 18px; background: {{b.bg}}; font-size: {{b.fs}}; line-height: 1.55; color: {{b.col}}; white-space: pre-wrap; overflow-wrap: anywhere">{{b.t}}<span style="display: block; margin-top: 4px; font-size: 11.5px; color: var(--sub)">{{b.who}}, {{b.ago}}</span><sc-if value="{{b.feeWarn}}" hint-placeholder-val="{{false}}"><span class="vx-warn" role="note">This mentions money. Investors on Venova never charge founders a fee for anything. If they ask you to pay, report them.</span></sc-if></p></div>')


SHIELD_SM = SHIELD.replace('width="18" height="18"', 'width="16" height="16"')


def email_card(title, sub, who):
    """Verify a work or institute email with a one-time code. Holes come from emailVals()."""
    return card(h2(title, 19) + f'<p style="margin: 6px 0 14px; font-size: 13.5px; line-height: 1.5; color: var(--sub)">{sub}</p>'
        '<sc-if value="{{ev.verified}}" hint-placeholder-val="{{false}}"><div style="display: flex; flex-wrap: wrap; align-items: center; gap: 10px 14px">'
        f'<span class="vx-tag" style="background: var(--chip); color: var(--chip-ink)">{SHIELD_SM} Verified, @{{{{ev.domain}}}}</span>'
        '<button type="button" class="vx-link" onClick="{{ev.redo}}">Use another email</button></div></sc-if>'
        '<sc-if value="{{ev.notVerified}}" hint-placeholder-val="{{true}}">'
        '<sc-if value="{{ev.mailOff}}" hint-placeholder-val="{{false}}"><p class="vx-safe" style="margin: 0 0 12px">' + SHIELD_SM + '<span>Email checks switch on soon. Venova cannot send email yet, so this button waits until it can.</span></p></sc-if>'
        '<sc-if value="{{ev.askEmail}}" hint-placeholder-val="{{true}}"><div style="display: flex; flex-wrap: wrap; gap: 10px">'
        f'<label style="flex: 1 1 220px"><span style="position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0)">{who} email</span><input class="vx-in" type="email" value="{{{{ev.email}}}}" onChange="{{{{ev.onEmail}}}}" placeholder="you@{who.lower()}.com"></label>'
        '<button type="button" class="vx-b vx-p" onClick="{{ev.send}}" disabled="{{ev.sendDis}}">Send a code</button></div>'
        '<p class="vx-hint" style="margin-top: 8px">Personal addresses like Gmail cannot prove where you are, so use the one your organisation gave you.</p></sc-if>'
        '<sc-if value="{{ev.askCode}}" hint-placeholder-val="{{false}}"><p style="margin: 0 0 10px; font-size: 13.5px">We sent a 6-digit code to <strong>{{ev.sentTo}}</strong>.</p><div style="display: flex; flex-wrap: wrap; gap: 10px">'
        '<input class="vx-in vx-code" inputmode="numeric" autocomplete="one-time-code" aria-label="Code from the email" value="{{ev.code}}" onChange="{{ev.onCode}}" maxlength="6" placeholder="000000" style="flex: 1 1 160px; max-width: 220px; min-height: 44px; font-size: 18px !important">'
        '<button type="button" class="vx-b vx-p" onClick="{{ev.check}}" disabled="{{ev.checkDis}}">Verify</button><button type="button" class="vx-b vx-g" onClick="{{ev.back}}">Change email</button></div></sc-if>'
        '</sc-if>')


def messages_page(extra_header=''):
    return page('messages', f'''
<sc-if value="{{{{noThreads}}}}" hint-placeholder-val="{{{{false}}}}"><p class="vx-empty" style="margin: 0">{{{{noThreadText}}}}</p></sc-if>
<sc-if value="{{{{hasThreads}}}}" hint-placeholder-val="{{{{true}}}}">
<div style="display: flex; flex-wrap: wrap; gap: 20px; align-items: stretch">
{card('<sc-for list="{{threads}}" as="t" hint-placeholder-count="2">' + thread_btn + '</sc-for>', pad='10px', extra='; flex: 1 1 260px; display: flex; flex-direction: column; gap: 4px; align-self: flex-start')}
<section class="vx-card" aria-label="Conversation" style="flex: 3 1 380px; min-width: 0; padding: 0; display: flex; flex-direction: column">
<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 10px 16px; padding: 18px 22px; border-bottom: 1px solid var(--line2)"><div style="flex: 1 1 200px; min-width: 0"><h2 style="margin: 0; {SERIF}; font-size: 19px">{{{{th.name}}}}</h2><p style="margin: 3px 0 0; font-size: 12.5px; color: var(--sub)">{{{{th.sub}}}}</p></div>
<sc-if value="{{{{th.hasMeeting}}}}" hint-placeholder-val="{{{{false}}}}"><span style="display: inline-flex; align-items: center; gap: 6px; padding: 6px 12px; border-radius: 999px; background: var(--chip); color: var(--chip-ink); font-size: 12.5px; font-weight: 700">{CAL} {{{{th.meeting}}}}</span></sc-if>{extra_header}
<sc-if value="{{{{th.canReport}}}}" hint-placeholder-val="{{{{true}}}}"><button type="button" class="vx-link" onClick="{{{{rep.open}}}}">Report</button></sc-if></div>
<sc-if value="{{{{rep.on}}}}" hint-placeholder-val="{{{{false}}}}"><div style="padding: 16px 22px; border-bottom: 1px solid var(--line2); background: var(--soft)">
<p style="margin: 0 0 4px; font-size: 14px; font-weight: 700">What happened with {{{{th.name}}}}?</p>
<p style="margin: 0 0 10px; font-size: 12.5px; line-height: 1.5; color: var(--sub)">Reporting closes this conversation for both of you, and Venova's grievance officer looks into it.</p>
<div style="display: flex; flex-wrap: wrap; gap: 8px"><sc-for list="{{{{rep.reasons}}}}" as="c" hint-placeholder-count="4"><button type="button" class="vx-chip" aria-pressed="{{{{c.pressed}}}}" onClick="{{{{c.pick}}}}">{{{{c.t}}}}</button></sc-for></div>
<div style="display: flex; flex-wrap: wrap; gap: 8px; margin-top: 12px"><button type="button" class="vx-b vx-p vx-s" onClick="{{{{rep.send}}}}" disabled="{{{{rep.dis}}}}">Report and close</button><button type="button" class="vx-b vx-g vx-s" onClick="{{{{rep.cancel}}}}">Cancel</button></div></div></sc-if>
<div style="padding: 14px 22px 0"><p class="vx-safe">{SHIELD_SM}<span>{{{{safetyText}}}}</span></p></div>
<div style="padding: 16px 22px 20px; display: flex; flex-direction: column; gap: 12px; min-height: 240px; max-height: 60vh; overflow-y: auto"><sc-for list="{{{{bubbles}}}}" as="b" hint-placeholder-count="3">{bubble}</sc-for></div>
<sc-if value="{{{{th.open}}}}" hint-placeholder-val="{{{{true}}}}"><div style="padding: 14px 18px; border-top: 1px solid var(--line2); display: flex; gap: 10px">
<label style="flex: 1"><span style="position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0)">Message</span><input class="vx-in" type="text" maxlength="2000" value="{{{{draftMsg}}}}" onChange="{{{{onDraftMsg}}}}" onKeyDown="{{{{msgKey}}}}" placeholder="Write a message"></label>
<button type="button" class="vx-b vx-p" onClick="{{{{sendMsg}}}}" disabled="{{{{msgDis}}}}">Send</button>
</div></sc-if>
<sc-if value="{{{{th.closed}}}}" hint-placeholder-val="{{{{false}}}}"><p style="margin: 0; padding: 14px 22px; border-top: 1px solid var(--line2); font-size: 13.5px; color: var(--sub)">This conversation is closed. No new messages can be sent.</p></sc-if>
</section>
</div>
</sc-if>''')



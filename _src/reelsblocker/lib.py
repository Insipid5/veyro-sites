"""Shared layout, icons and phone mockups for the Reelquit site generator."""
import json, html, hashlib, os
_A=os.path.join(os.path.dirname(__file__),"..","..","reelsblocker","assets")
def V(f):
    return hashlib.md5(open(os.path.join(_A,f),"rb").read()).hexdigest()[:8]

SITE = "https://reelsblocker.app"
NAME = "Reelquit"
MAIL = "support@reelsblocker.app"
NOTIFY = "mailto:support@reelsblocker.app?subject=Notify%20me"
DATE = "2026-11-30"
DATE_H = "30 November 2026"
OG = SITE + "/og.png"
# Launch switch: False = Google Play buttons render as "Coming soon on Google Play" (no link to the unpublished
# listing, no Play URLs in schema). On launch day set True and rebuild.
PLAY_LIVE = False
PLAY_ID = "app.reelquit.android"
PLAY_URL = f"https://play.google.com/store/apps/details?id={PLAY_ID}"
# Every "install" line and main button on the English pages follows PLAY_LIVE too.
INSTALL_EN = (f'from <a href="{PLAY_URL}" rel="noopener">Google Play</a>.' if PLAY_LIVE else
              'from Google Play. It\'s coming soon; <a href="mailto:support@reelsblocker.app?subject=Notify%20me">get notified</a> on launch day.')

def esc(s):
    return html.escape(s, quote=True)

# ---------- icons (24px, stroke, currentColor) ----------
def ic(name, cls=""):
    p = {
        "shield": '<path d="M12 3 4.5 6v5.5c0 4.6 3.1 8.4 7.5 9.5 4.4-1.1 7.5-4.9 7.5-9.5V6L12 3Z"/>',
        "shieldok": '<path d="M12 3 4.5 6v5.5c0 4.6 3.1 8.4 7.5 9.5 4.4-1.1 7.5-4.9 7.5-9.5V6L12 3Z" fill="currentColor" stroke="none"/><path d="m8.6 12.2 2.4 2.4 4.6-4.8" stroke="#000" stroke-width="2.2"/>',
        "clock": '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
        "timer": '<circle cx="12" cy="13.5" r="7.5"/><path d="M12 9.5v4M9.5 2.5h5"/>',
        "moon": '<path d="M19.5 14.5A8 8 0 0 1 9.5 4.5a8 8 0 1 0 10 10Z"/>',
        "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M4.6 4.6 6 6M18 18l1.4 1.4M2.5 12h2M19.5 12h2M4.6 19.4 6 18M18 6l1.4-1.4"/>',
        "home": '<path d="M4 10.5 12 4l8 6.5V20h-5v-5.5H9V20H4Z"/>',
        "sliders": '<path d="M4 7h10M18 7h2M4 17h4M12 17h8"/><circle cx="16" cy="7" r="2"/><circle cx="10" cy="17" r="2"/>',
        "person": '<circle cx="12" cy="8.5" r="3.8"/><path d="M4.5 20c.8-3.8 3.8-5.8 7.5-5.8s6.7 2 7.5 5.8"/>',
        "lock": '<rect x="5" y="10.5" width="14" height="10" rx="2.5"/><path d="M8.5 10.5V7.5a3.5 3.5 0 0 1 7 0v3"/>',
        "chart": '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
        "bell": '<path d="M6 16.5V11a6 6 0 0 1 12 0v5.5l1.5 2h-15Z"/><path d="M10 21h4"/>',
        "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
        "mail": '<rect x="3" y="5.5" width="18" height="13" rx="2.5"/><path d="m3.5 7 8.5 6.5L20.5 7"/>',
        "video": '<rect x="6.5" y="2.5" width="11" height="19" rx="2.5"/><path d="m10.5 9.5 4 2.5-4 2.5Z" fill="currentColor"/>',
        "cal": '<rect x="3.5" y="5" width="17" height="15.5" rx="2.5"/><path d="M3.5 10h17M8 3v4M16 3v4"/>',
        "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v5.5M12 7.6v.1"/>',
        "check": '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
    }[name]
    c = f' class="{cls}"' if cls else ""
    return f'<svg{c} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'

# ---------- logo: phone outline cut by a coral stop bar ----------
import sys as _sys
_sys.path.insert(0, os.path.dirname(__file__))
from brand import glyph_svg as _glyph
MARK = _glyph(cls="mk")

def wordmark(cls="wm", label=None):
    return f'<span class="{cls}">{MARK}<span class="wt">reelquit</span></span>'

LOGO = wordmark()

# ---------- phone mockups ----------
def _sb():
    return '<div class="cam"></div><div class="sb"><span>9:41</span><span class="ic"><i></i><i></i></span></div>'

def _tabs(on):
    items = [("home", "Home"), ("sliders", "Limits"), ("timer", "Focus"), ("person", "Profile")]
    out = "".join(f'<span class="{"on" if l == on else ""}">{ic(i)}{l}</span>' for i, l in items)
    return f'<div class="tabbar">{out}</div>'

def phone(inner, tab=None, label=""):
    t = _tabs(tab) if tab else ""
    return (f'<div class="phone" role="img" aria-label="{esc(label)}"><div class="scr">{_sb()}'
            f'<div class="body">{inner}</div>{t}</div></div>')

def ph_home():
    return phone(
        '<div class="ttl sm">Reelquit</div>'
        f'<div class="ac flat"><div class="shield"><span>{ic("shieldok")}</span>Protection is on</div></div>'
        '<div class="mute">Yearly plan · renews in Google Play</div>'
        '<div class="stat2"><div><b>41</b><span>Reels blocked today</span></div><div><b>12 min</b><span>Scroll time left</span></div></div>'
        f'<div class="ac"><div class="ach">{ic("clock")}Scroll time</div><p class="mute" style="margin:.6em 0 0">Up to 20 minutes today, after you press Start.</p></div>'
        '<div class="pill">Open Instagram</div><div class="lnks"><span>Stats</span><span>Settings</span></div>',
        "Home", "Reelquit home screen: Protection is on, 41 Reels blocked today, 12 minutes of scroll time left.")

def ph_limits():
    return phone(
        '<div class="ttl">Limits</div>'
        f'<div class="ac"><div class="ach">{ic("clock")}Scroll time</div><div class="big">20 min a day</div>'
        '<div class="slider"><b style="width:100%"></b><u style="left:100%"></u></div>'
        '<div class="lbls"><span>No Reels</span><span>20 min a day</span></div>'
        '<p class="mute" style="margin:.9em 0 1.2em">Starts only when you press Start. Resets at midnight.</p>'
        '<div class="ach" style="font-size:1.3em;margin-bottom:.7em">Lower slowly</div>'
        '<div class="chips"><span>Off</span><span class="on">7 days</span><span>14 days</span></div></div>'
        f'<div class="ac"><div class="ach">{ic("timer")}App limits</div><p class="mute" style="margin:.5em 0 0">YouTube: 30 min a day</p></div>',
        "Limits", "Reelquit Limits screen: Scroll time set to 20 minutes a day, Lower slowly over 7 days.")

def ph_focus():
    return phone(
        '<div class="ttl">Focus</div>'
        '<div class="ac" style="text-align:center"><div class="ring"><b>18:02</b></div><div class="mute" style="margin-bottom:1em">Focus session: 25 min</div><div class="pill">End early</div></div>'
        f'<div class="ac"><div class="row2"><div class="ach">{ic("moon")}Sleep Mode</div><div class="tog"></div></div>'
        '<div class="times">22:00<i>to</i>07:00</div><div class="mute">Every night. Short videos stay closed while you sleep.</div></div>',
        "Focus", "Reelquit Focus screen: a 25 minute focus session running, Sleep Mode on from 22:00 to 07:00.")

def ph_hard():
    return phone(
        '<div class="ttl">Settings</div>'
        f'<div class="ac"><div class="ach">{ic("lock")}Hard Mode</div><p class="mute" style="margin:.5em 0 .6em">Wait before you can loosen any setting.</p>'
        '<div class="opts"><span>30 seconds</span><span>5 minutes</span><span class="on">1 hour</span><span>Until tomorrow</span></div></div>'
        '<div class="dim"></div>'
        '<div class="sheet" style="position:absolute;left:0;right:0;bottom:0"><div class="ach" style="font-size:1.6em">Raise scroll time?</div>'
        '<p class="mute" style="margin:0">Hard Mode is on. You can make this change in 59 minutes.</p>'
        '<div class="pill">Start the wait</div><div class="pill out">Keep my limit</div></div>',
        None, "Reelquit Hard Mode: a one hour wait before you can raise your scroll time.")

def ph_stats():
    days = ["S", "M", "T", "W", "T", "F", "S"]
    ok = [1, 1, 1, 0, 1, 1, 0]
    week = "".join(f'<span><i class="{"ok" if o else ""}"></i>{d}</span>' for d, o in zip(days, ok))
    miles = [("First block", 1), ("3 days in a row", 1), ("7 days in a row", 0), ("First Focus session", 1), ("14 days in a row", 0), ("30 days in a row", 0)]
    m = "".join(f'<span><i class="{"got" if g else ""}"></i>{n}</span>' for n, g in miles)
    return phone(
        '<div class="ttl">Profile</div>'
        '<div class="alert"><b>Protection stopped</b><p>Android paused Reelquit. Tap to turn blocking back on.</p><em>Turn on</em></div>'
        f'<div class="ac"><div class="ach">{ic("cal")}5 days within limit</div><div class="week">{week}</div></div>'
        f'<div class="ac"><div class="ach" style="margin-bottom:.2em">Milestones</div><div class="miles">{m}</div></div>',
        "Profile", "Reelquit Profile: a protection alert, 5 days within limit this week, and milestones.")

def ph_paywall():
    return phone(
        '<div class="ttl" style="font-size:2.6em;text-align:center;margin-top:1em;line-height:1.1">Get your 192 hours back.</div>'
        '<ul class="chk">' + "".join(f'<li><span>{ic("check")}</span>{x}</li>' for x in ("Block Reels, Shorts and For You", "Daily limits for every app", "Sleep Mode and Focus timer")) + '</ul>'
        '<div class="planrow on"><span class="r"></span><div><b>Yearly</b><br>billed €29.99/year</div><strong>€2.49<small>per month</small></strong></div>'
        '<div class="planrow"><span class="r"></span><div><b>Monthly</b><br>billed monthly</div><strong>€9.99<small>per month</small></strong></div>'
        '<p class="mute" style="text-align:center;margin:0">Cancel anytime in Google Play.</p>'
        '<div class="pill">Start my 7 free days</div>',
        None, "Reelquit subscription screen: yearly plan at €2.49 per month billed €29.99 per year, or monthly €9.99.")

# ---------- layout ----------
NAV = [("/#features", "Features"), ("/pricing/", "Pricing"), ("/guides/", "Guides"), ("/calculator/", "Calculator"), ("/for/parents/", "Parents")]

THEME_JS = "(function(){var t='dark';try{var s=localStorage.getItem('theme');if(s==='dark'||s==='light')t=s}catch(e){}document.documentElement.setAttribute('data-theme',t)})()"

GUIDES = [
    ("/guides/block-instagram-reels-android/", "How to block Instagram Reels on Android (and keep your DMs)"),
    ("/guides/turn-off-youtube-shorts-android/", "How to turn off YouTube Shorts on Android"),
    ("/guides/stop-tiktok-for-you-feed/", "How to stop TikTok's For You feed from taking over"),
    ("/guides/screen-time-limits-vs-blocking/", "Screen-time limits vs. blocking the feed: what actually works"),
    ("/guides/reels-addiction/", "Reels addiction: why you can't stop scrolling, and what helps"),
    ("/guides/sociallite-alternative-android/", "SocialLite alternative for Android: Reelquit vs SocialLite"),
    ("/guides/reelquit-vs-alternatives/", "Reelquit vs SocialLite, Quietfinch, ScrollSafe, ShortBlocker"),
    ("/guides/battery-privacy-bypass/", "Reelquit: battery, privacy and bypass, honestly"),
]

def header(path):
    links = "".join(
        f'<a href="{h}"{" aria-current=page" if path == h or (h != "/#features" and path.startswith(h)) else ""}>{l}</a>' for h, l in NAV)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap">
<a class="brand" href="/" aria-label="Reelquit home">{LOGO}</a>
<nav class="nav" id="nav" aria-label="Main">{links}</nav>
<span class="here" title="Time you have spent on this page instead of on Reels"><b data-here>0:00</b><small>here, not on Reels</small></span>
<button class="icon-btn menu-btn" id="menu" aria-label="Menu" aria-expanded="false" aria-controls="nav">{ic("menu")}</button>
<button class="icon-btn" id="theme" aria-label="Switch colour theme">{ic("sun")}</button>
</div></header>'''

def footer():
    g = "".join(f'<li><a href="{h}">{short}</a></li>'
                for (h, _t), short in zip(GUIDES, ["Block Instagram Reels", "Turn off YouTube Shorts", "Stop TikTok For You", "Limits vs. blocking", "Reels addiction", "SocialLite alternative", "Compare blockers", "Battery, privacy &amp; bypass"]))
    return f'''<footer class="foot"><div class="wrap">
<div class="fgrid">
<div class="fbrand"><a class="brand" href="/" aria-label="Reelquit home">{LOGO}</a><p>Blocks Reels, Shorts and For You on Android. Keeps your messages. Made by Veyro.</p><span class="bigmark" aria-hidden="true">{MARK}</span></div>
<div><h2>Product</h2><ul><li><a href="/#features">Features</a></li><li><a href="/pricing/">Pricing</a></li><li><a href="/calculator/">Screen-time calculator</a></li><li><a href="/for/students/">For students</a></li><li><a href="/for/parents/">For parents</a></li></ul></div>
<div><h2>Guides</h2><ul>{g}<li><a href="/guides/">All guides</a></li></ul></div>
<div><h2>Support</h2><ul><li><a href="/en/support/">Help &amp; FAQ</a></li><li><a href="/contact/">Contact</a></li><li><a href="/refunds/">Refunds</a></li><li><a href="/about/">About Veyro</a></li></ul></div>
<div><h2>Legal</h2><ul><li><a href="/en/privacy/">Privacy Policy</a></li><li><a href="/en/terms/">Terms of Use</a></li><li><a href="/en/privacy/#s12">Delete your data</a></li></ul></div>
</div>
<p class="langs mk-langs">Reelquit in <a href="/en/" hreflang="en" lang="en">English</a><a href="/de/" hreflang="de" lang="de">Deutsch</a><a href="/fr/" hreflang="fr" lang="fr">Français</a><a href="/sv/" hreflang="sv" lang="sv">Svenska</a></p>
<div class="legal-line"><span>© 2026 Veyro. Reelquit is not affiliated with Meta, Google, TikTok or ByteDance. Instagram, YouTube, Facebook and TikTok are trademarks of their owners.</span><span class="langs" aria-label="Legal pages in other languages">Legal pages in <a href="/de/privacy/" hreflang="de" lang="de">Deutsch</a><a href="/sv/privacy/" hreflang="sv" lang="sv">Svenska</a><a href="/fr/privacy/" hreflang="fr" lang="fr">Français</a></span></div>
</div></footer>'''

def org():
    return {"@type": "Organization", "@id": SITE + "/#org", "name": "Veyro", "url": SITE + "/about/",
            "email": MAIL, "logo": {"@type": "ImageObject", "url": SITE + "/assets/brand/reelquit-logo-512.png", "width": 512, "height": 512},
            "address": {"@type": "PostalAddress", "addressLocality": "Belgrade", "addressCountry": "RS"},
            "brand": {"@type": "Brand", "name": "Reelquit"},
            "contactPoint": {"@type": "ContactPoint", "contactType": "customer support", "email": MAIL, "availableLanguage": ["en", "de", "sv", "fr"]}}

def app_ld():
    return {"@type": "MobileApplication", "@id": SITE + "/#app", "name": "Reelquit: Block Reels & Shorts", "alternateName": "Reelquit",
            "operatingSystem": "Android 8.0 or later", "softwareRequirements": "Android 8.0 or later", "applicationCategory": "LifestyleApplication",
            "description": "Blocks Instagram Reels, YouTube Shorts, Facebook Reels and TikTok's For You feed on Android while messages, stories, search and posts from people you follow keep working.",
            **({"downloadUrl": PLAY_URL, "installUrl": PLAY_URL, "sameAs": [PLAY_URL]} if PLAY_LIVE else {}),
            "url": SITE + "/", "image": OG, "publisher": {"@id": SITE + "/#org"},
            "screenshot": [SITE + f"/assets/shots/{n}-3.webp" for n in ("rq-apps", "ig-reels-off", "yt-shorts-off", "rq-limits", "rq-focus", "rq-stats")],
            "offers": [
                {"@type": "Offer", "name": "Yearly", "price": "29.99", "priceCurrency": "EUR", "category": "subscription",
                 "priceSpecification": {"@type": "UnitPriceSpecification", "price": "29.99", "priceCurrency": "EUR", "billingDuration": "P1Y", "unitCode": "ANN"}},
                {"@type": "Offer", "name": "Monthly", "price": "9.99", "priceCurrency": "EUR", "category": "subscription",
                 "priceSpecification": {"@type": "UnitPriceSpecification", "price": "9.99", "priceCurrency": "EUR", "billingDuration": "P1M", "unitCode": "MON"}}]}

def faq_ld(faqs):
    import re
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a in faqs]}

def crumbs_ld(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(items)]}

def crumbs_html(items):
    lis = "".join(f'<li><a href="{u}">{esc(n)}</a></li>' if i < len(items) - 1 else f'<li aria-current="page">{esc(n)}</li>'
                  for i, (n, u) in enumerate(items))
    return f'<nav class="crumbs" aria-label="Breadcrumb"><ol>{lis}</ol></nav>'

def faq_html(faqs):
    return '<div class="faq">' + "".join(f'<details><summary>{esc(q)}</summary><div><p>{a}</p></div></details>' for q, a in faqs) + '</div>'

def smart(body):
    import re
    parts = re.split(r'(<[^>]+>)', body)
    for i in range(0, len(parts), 2):
        t = parts[i].replace('&#x27;', "'").replace('&quot;', '"')
        t = re.sub(r'(^|[\s(\[>])"', '\\1\u201c', t)
        t = t.replace('"', '\u201d').replace("'", '\u2019')
        parts[i] = t
    return "".join(parts)

def page(path, title, desc, body, ld=None, og_type="website", home=False, lang="en", head_extra="", hdr=None, ftr=None, extra_css=None, quotes=True):
    HOMECSS = f'<link rel="stylesheet" href="/assets/home.css?v={V("home.css")}">'
    HOMEJS = f'<script src="/assets/home.js?v={V("home.js")}" defer></script>'
    body = smart(body) if quotes else body
    url = SITE + path
    graph = [org()] + (ld or [])
    ldj = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">{head_extra}{'' if 'og:locale' in head_extra else f'{chr(10)}<meta property="og:locale" content="{ {"en": "en_US", "de": "de_DE", "fr": "fr_FR", "sv": "sv_SE"}[lang] }">'}
<meta name="theme-color" content="#000000">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Reelquit">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{OG}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Reelquit: quit the feed, keep your friends.">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{OG}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">
<link rel="icon" href="/favicon-16.png" sizes="16x16" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preload" href="/assets/fonts/archivo-black.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/dmsans.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css?v={V('site.css')}">{HOMECSS if home else ''}{f'<link rel="stylesheet" href="/assets/{extra_css}?v={V(extra_css)}">' if extra_css else ''}
<script>{THEME_JS}</script>
<script type="application/ld+json">{ldj}</script>
</head>
<body{' class="home"' if home else ''}>
<!--email_off-->
{hdr if hdr is not None else header(path)}
<main id="main">
{body}
</main>
{ftr if ftr is not None else footer()}
<!--/email_off-->
<script src="/assets/site.js?v={V('site.js')}" defer></script>{HOMEJS if home else ''}
</body>
</html>
'''

def cta_box(title="Get Reelquit when it lands on Google Play", text="€29.99 a year or €9.99 a month. No account needed. One email when it is live, nothing else."):
    if PLAY_LIVE:
        if title.startswith("Get Reelquit when"):
            title, text = "Get Reelquit on Google Play", "€29.99 a year or €9.99 a month. No account needed. Cancel anytime in Google Play."
        return f'<aside class="cta-box"><p class="d3">{esc(title)}</p><p>{esc(text)}</p><a class="btn" href="{PLAY_URL}" rel="noopener">Get it on Google Play</a></aside>'
    return f'<aside class="cta-box"><p class="d3">{esc(title)}</p><p>{esc(text)}</p><a class="btn" href="{NOTIFY}">{ic("mail")}Get notified</a></aside>'

def store_badge():
    if PLAY_LIVE:
        return f'<a class="store-badge" href="https://play.google.com/store/apps/details?id={PLAY_ID}" rel="noopener"><span>Get it on</span><b>Google Play</b></a>'
    return '<span class="store-badge" aria-label="Coming soon on Google Play"><span>Coming soon</span><b>on Google Play</b></span>'

def calc_widget(full=False, start=45):
    extra = ""
    if full:
        extra = ('<div><dt>Share of your waking hours</dt><dd data-o="pct"></dd></div>'
                 '<div><dt>Full-time work weeks a year</dt><dd data-o="weeks"></dd></div>')
    share = ""
    if full:
        share = ('<div class="share"><label for="share-text">Your result, ready to share</label>'
                 '<textarea id="share-text" data-o="share" readonly rows="3"></textarea>'
                 '<button class="btn ghost" type="button" data-copy>Copy result</button></div>')
    presets = "".join(f'<button type="button" data-m="{m}">{m} min</button>' for m in (15, 30, 45, 60, 90, 120))
    return f'''<div class="calc{' full' if full else ''}" data-calc>
<div><label for="mins-{int(full)}">Minutes a day on Reels, Shorts and For You</label>
<div class="mins" aria-hidden="true"><span data-o="min">{start}</span><small>min a day</small></div>
<input id="mins-{int(full)}" type="range" min="5" max="240" step="5" value="{start}">
<div class="presets" aria-label="Quick picks">{presets}</div></div>
<div><dl class="out" aria-live="polite">
<div><dt>Hours a year</dt><dd data-o="hours">{round(start*365/60)} h</dd></div>
<div><dt>Full days over 10 years</dt><dd data-o="days">{round(start*3650/1440)} days</dd></div>
{extra}</dl>{share}</div>
</div>'''


# ---------------- iPhone waitlist (POST /api/waitlist, Cloudflare Pages Function in /functions) ----------------
WL = {
    "en": dict(h="Get Reelquit for iPhone: join the waitlist",
               p="Reelquit is Android-only for now. Leave your email and we'll write to you once, when the iPhone version is ready. No newsletter.",
               label="Email address", btn="Join the waitlist",
               consent='I agree that Veyro stores my email address to tell me when Reelquit is on iPhone. I can ask for it to be deleted anytime at support@reelsblocker.app. More in the <a href="/en/privacy/#s8">Privacy Policy</a>.',
               ok="You're on the list. We'll email you once, when Reelquit is on iPhone.", err="Something went wrong. Please try again or email support@reelsblocker.app."),
    "de": dict(h="Reelquit fürs iPhone: trag dich in die Warteliste ein",
               p="Reelquit gibt es vorerst nur für Android. Hinterlass deine E-Mail-Adresse, dann schreiben wir dir einmal, wenn die iPhone-Version fertig ist. Kein Newsletter.",
               label="E-Mail-Adresse", btn="Auf die Warteliste",
               consent='Ich bin einverstanden, dass Veyro meine E-Mail-Adresse speichert, um mir zu sagen, wenn Reelquit fürs iPhone da ist. Ich kann die Löschung jederzeit unter support@reelsblocker.app verlangen. Mehr in der <a href="/de/privacy/#s8">Datenschutzerklärung</a>.',
               ok="Du stehst auf der Liste. Wir schreiben dir einmal, wenn Reelquit fürs iPhone da ist.", err="Das hat nicht geklappt. Bitte versuch es noch mal oder schreib an support@reelsblocker.app."),
    "fr": dict(h="Reelquit pour iPhone : rejoins la liste d’attente",
               p="Reelquit est pour l’instant réservé à Android. Laisse ton e-mail et on t’écrira une seule fois, quand la version iPhone sera prête. Pas de newsletter.",
               label="Adresse e-mail", btn="Rejoindre la liste",
               consent='J’accepte que Veyro conserve mon adresse e-mail pour me prévenir quand Reelquit sera disponible sur iPhone. Je peux demander sa suppression à tout moment à support@reelsblocker.app. Plus d’infos dans la <a href="/fr/privacy/#s8">politique de confidentialité</a>.',
               ok="C’est noté. On t’écrit une seule fois, quand Reelquit arrive sur iPhone.", err="Ça n’a pas marché. Réessaie ou écris à support@reelsblocker.app."),
    "sv": dict(h="Reelquit för iPhone: ställ dig på väntelistan",
               p="Reelquit finns bara för Android än så länge. Lämna din e-post så mejlar vi dig en gång, när iPhone-versionen är klar. Inget nyhetsbrev.",
               label="E-postadress", btn="Ställ mig på listan",
               consent='Jag godkänner att Veyro sparar min e-postadress för att meddela mig när Reelquit finns för iPhone. Jag kan när som helst be om radering via support@reelsblocker.app. Mer i <a href="/sv/privacy/#s8">integritetspolicyn</a>.',
               ok="Du står på listan. Vi mejlar dig en gång, när Reelquit finns för iPhone.", err="Något gick fel. Försök igen eller mejla support@reelsblocker.app."),
}

def waitlist(lang="en", source="/"):
    t = WL[lang]
    return f'''<section class="wl" id="iphone" aria-labelledby="wl-h"><div class="wl-in">
<h2 class="d2" id="wl-h">{t["h"]}</h2><p class="wl-p">{t["p"]}</p>
<form class="wl-form" method="post" action="/api/waitlist" data-waitlist data-ok="{esc(t["ok"])}" data-err="{esc(t["err"])}">
<input type="hidden" name="locale" value="{lang}"><input type="hidden" name="source" value="{esc(source)}">
<div class="hp" aria-hidden="true"><label>Website <input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
<div class="wl-row"><label class="sr" for="wl-email-{lang}">{t["label"]}</label>
<input id="wl-email-{lang}" type="email" name="email" required maxlength="254" autocomplete="email" inputmode="email" placeholder="{t["label"]}">
<button class="btn" type="submit">{t["btn"]}</button></div>
<label class="wl-consent"><input type="checkbox" name="consent" value="yes" required> <span>{t["consent"]}</span></label>
<p class="wl-msg" role="status" aria-live="polite"></p>
</form></div></section>'''

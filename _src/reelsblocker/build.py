#!/usr/bin/env python3
"""Generates the static Reelquit site into ../../reelsblocker/.
Run: python3 _src/reelsblocker/build.py   (no dependencies; output is committed, Cloudflare serves it as-is)
Legal pages in reelsblocker/{en,de,sv,fr}/ are hand-written: their text is never touched here, only the
<head> SEO block and link targets (see legal_pages())."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
from guides import ARTICLES
from posts import POSTS_EN, POSTS_DE
from posts2 import POSTS_MK
from posts3 import POSTS3_EN, POSTS3_DE  # trust pages 2026-12-06: comparison + battery/privacy/bypass
import markets

for _a in ARTICLES:
    if _a["path"] == "/guides/turn-off-youtube-shorts-android/":
        _a["modified"] = "2026-12-04"  # YouTube's 0-minute Shorts feed limit added
    if _a["path"] == "/guides/block-instagram-reels-android/":
        _a["alts"] = {"de": "/de/ratgeber/instagram-reels-deaktivieren/", "fr": "/fr/guides/desactiver-reels-instagram/", "sv": "/sv/guider/stang-av-reels-instagram/"}
    if _a["path"] == "/guides/turn-off-youtube-shorts-android/":
        _a["alts"] = {"de": "/de/ratgeber/youtube-shorts-deaktivieren/"}
    if _a["path"] == "/guides/stop-tiktok-for-you-feed/":
        _a["alts"] = {"de": "/de/ratgeber/tiktok-fuer-dich-ausschalten/"}
ARTICLES = ARTICLES + POSTS_EN + POSTS3_EN
POSTS_DE = POSTS_DE + POSTS3_DE + [a for a in POSTS_MK if a["lang"] == "de"]
POSTS_LOCAL = POSTS_DE + [a for a in POSTS_MK if a["lang"] != "de"]
ALL_POSTS = ARTICLES + POSTS_LOCAL

MONTHS = {"en": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"],
          "fr": ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"],
          "sv": ["januari", "februari", "mars", "april", "maj", "juni", "juli", "augusti", "september", "oktober", "november", "december"],
          "de": ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember"]}
def human_date(d, lang="en"):
    y, m, day = d.split("-")
    return f"{int(day)}. {MONTHS[lang][int(m) - 1]} {y}" if lang == "de" else f"{int(day)} {MONTHS[lang][int(m) - 1]} {y}"

AL = {
    "en": dict(home=("Home", "/"), section=("Guides", "/guides/"), by="By Veyro team", pub="Published", upd="Updated", read="min read",
               short="Short answer", toc="On this page", faq="FAQ",
               note='App menus change often. If a step here no longer matches your phone, <a href="/contact/">tell us</a> and we\'ll update the guide.',
               cta=None),
    "de": dict(home=("Start", "/de/"), section=None, by="Von Veyro", pub="Veröffentlicht", upd="Aktualisiert", read="Min. Lesezeit",
               short="Kurz gesagt", toc="Auf dieser Seite", faq="Häufige Fragen",
               note=f'App-Menüs ändern sich oft. Passt ein Schritt nicht mehr zu deinem Handy? <a href="mailto:{MAIL}">Schreib uns</a>, dann passen wir den Ratgeber an.',
               cta=("Reelquit, sobald es bei Google Play ist", "29,99 € im Jahr oder 9,99 € im Monat. Kein Konto nötig. Eine E-Mail, wenn es live ist, sonst nichts.")),
    "fr": dict(home=("Accueil", "/fr/"), section=None, by="Par Veyro", pub="Publié le", upd="Mis à jour le", read="min de lecture",
               short="En bref", toc="Sur cette page", faq="Questions fréquentes",
               note=f'Les menus des applis changent souvent. Une étape ne correspond plus à ton téléphone ? <a href="mailto:{MAIL}">Écris-nous</a> et on mettra le guide à jour.',
               cta=("Reelquit, dès sa sortie sur Google Play", "29,99 € par an ou 9,99 € par mois. Pas de compte. Un seul e-mail à la sortie, rien d’autre.")),
    "sv": dict(home=("Start", "/sv/"), section=None, by="Av Veyro", pub="Publicerad", upd="Uppdaterad", read="min läsning",
               short="Kort svar", toc="På den här sidan", faq="Vanliga frågor",
               note=f'Appmenyer ändras ofta. Stämmer ett steg inte med din telefon? <a href="mailto:{MAIL}">Mejla oss</a> så uppdaterar vi guiden.',
               cta=("Reelquit, när den finns på Google Play", "29,99 € per år eller 9,99 € i månaden. Inget konto. Ett mejl när den är ute, inget annat.")),
}
LIVE_CTA = {"de": ("Reelquit bei Google Play", "29,99 € im Jahr oder 9,99 € im Monat. Kein Konto nötig. Jederzeit in Google Play kündbar.", "Bei Google Play laden"),
            "fr": ("Reelquit sur Google Play", "29,99 € par an ou 9,99 € par mois. Pas de compte. Résiliable à tout moment dans Google Play.", "Télécharger sur Google Play"),
            "sv": ("Reelquit på Google Play", "29,99 € per år eller 9,99 € i månaden. Inget konto. Säg upp när du vill i Google Play.", "Hämta på Google Play")}
NOTIFY_BTN = {"de": "Benachrichtigen", "fr": "Me prévenir", "sv": "Meddela mig"}

def market_chrome(lang):
    """Header and footer of the market pages, with in-page anchors pointed back at /<lang>/."""
    c = dict(markets.C[lang])
    fix = lambda items: [(("/" + lang + "/" + h) if h.startswith("#") else h, t) for h, t in items]
    c["nav"] = fix(c["nav"]); c["foot_app"] = fix(c["foot_app"])
    return markets.header(lang, c), markets.footer(lang, c)

OUT = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "..", "reelsblocker"))
DATAREPORTAL = "https://datareportal.com/reports/digital-2025-global-overview-report"
GP_REFUND = "https://support.google.com/googleplay/answer/2479637"
GP_CANCEL = "https://support.google.com/googleplay/answer/7018481"
MARKETS_DATE = "2026-12-04"
INDEXNOW_KEY = "8311d57d48eeab876250f926646f665f"  # IndexNow (Bing, Yandex, Seznam...): key file is served at /<key>.txt

# Lines in the texts that are only true before launch. With PLAY_LIVE they are swapped here, so launch is one switch.
LIVE_TEXT = [
    ("<li>You want something you can install today. Reelquit isn't on Google Play yet.</li>\n", ""),
    ("<li>Du willst heute etwas installieren. Reelquit ist noch nicht bei Google Play.</li>\n", ""),
    ("<td>Not yet. Coming to Google Play.</td>", "<td>Yes, on Google Play</td>"),
    ("<td>Noch nicht. Kommt bald zu Google Play.</td>", "<td>Ja, bei Google Play</td>"),
    (" It isn't on Google Play yet.", ""),
    (" Es ist noch nicht bei Google Play.", ""),
    ("Reelquit is Android-only, isn't on Google Play yet, and covers", "Reelquit is Android-only and covers"),
    ("Android-only, not on Google Play yet, covers", "Android-only, covers"),
    ("nur auf Android, ist noch nicht bei Google Play, deckt", "nur auf Android, deckt"),
    ("(Android, bald bei Google Play)", "(Android)"),
    ("nur für Android und noch nicht bei Google Play.", "nur für Android."),
    ("kein Snapchat, noch nicht bei Google Play", "kein Snapchat"),
    ("You have an iPhone, or need something today:", "You have an iPhone:"),
    ("Reelquit isn't available on iPhone or Google Play yet.", "Reelquit isn't available on iPhone yet."),
    ("Du hast ein iPhone oder brauchst heute etwas:", "Du hast ein iPhone:"),
    ("Reelquit gibt es noch nicht fürs iPhone und noch nicht bei Google Play.", "Reelquit gibt es noch nicht fürs iPhone."),
    (f'</strong>, sobald es bei Google Play ist (<a href="{NOTIFY}">Bescheid bekommen</a>).', f'</strong>: <a href="{PLAY_URL}" rel="noopener">bei Google Play</a>.'),
]
LEFTOVER = ["on Google Play yet", "or Google Play yet", "nicht bei Google Play", "sobald es bei Google", "bald bei Google", "Coming to Google Play", "Get notified", "Kommt bald zu"]

def live(content):
    if PLAY_LIVE:
        for a, b in LIVE_TEXT:
            content = content.replace(a, b).replace(a.replace("'", "&#x27;"), b).replace(a.replace("'", "’"), b)
    return content

def write(path, content):
    content = live(content)
    if PLAY_LIVE:
        left = [x for x in LEFTOVER if x in content.replace("&#x27;", "'").replace("’", "'")]
        assert not left, f"{path}: pre-launch text still on the page: {left}"
    f = os.path.join(OUT, path.strip("/"), "index.html") if not path.endswith(".html") else os.path.join(OUT, path.strip("/"))
    os.makedirs(os.path.dirname(f), exist_ok=True)
    open(f, "w", encoding="utf-8").write(content)

def plans(cta=True):
    return f'''<div><div class="plans">
<div class="plan best"><span class="tag">Best value</span><h3>Yearly</h3><p class="muted" style="margin:0">One payment a year.</p>
<div class="price">€29.99<small> a year</small></div><p class="muted" style="margin:0">That is about €2.49 a month.</p>
<ul class="ticks"><li>Every feature, every supported app</li><li>Billed once a year until you cancel</li><li>Cancel anytime in Google Play</li></ul>
{f'<a class="btn" href="{PLAY_URL if PLAY_LIVE else NOTIFY}">{"Get it on Google Play" if PLAY_LIVE else "Get notified at launch"}</a>' if cta else ''}</div>
<div class="plan"><h3>Monthly</h3><p class="muted" style="margin:0">Pay month by month.</p>
<div class="price">€9.99<small> a month</small></div><p class="muted" style="margin:0">Billed every month until you cancel.</p>
<ul class="ticks"><li>Every feature, every supported app</li><li>Good for a short reset before exams or a deadline</li><li>Cancel anytime in Google Play</li></ul>
{f'<a class="btn ghost" href="{PLAY_URL if PLAY_LIVE else NOTIFY}">{"Get it on Google Play" if PLAY_LIVE else "Get notified at launch"}</a>' if cta else ''}</div>
</div>
<p class="plan-note">Prices include VAT where it applies. Payment runs through Google Play, which shows the final price in your currency before you confirm. Google Play shows any offer that applies to you before you confirm. Cancel anytime in Google Play.</p></div>'''

# ---------------- HOME ----------------
HOME_FAQ = [
    ("Does Reelquit block the whole app?", "No. It blocks only the endless short-video parts: Reels and Explore on Instagram, Shorts on YouTube, Reels on Facebook and For You on TikTok. Messages, stories, search, posting and posts from people you follow keep working."),
    ("Will I still see videos my friends send me?", "Yes. A Reel or Short that a friend sends you in a chat still plays. Reelquit stops the feed, not your conversations."),
    ("Which apps does it work with?", "Instagram, YouTube, Facebook and TikTok on Android. You choose which of them to protect."),
    ("Why does Reelquit need Accessibility access?", "Android's Accessibility service is the only way for an app to recognise which screen is open inside another app. Reelquit uses it to spot the feed screens and step you back out of them. It does this on your phone, in memory."),
    ("Does Reelquit read my messages?", "No. Messages, passwords and photos are never saved or sent anywhere. Reelquit only checks which screen is showing in the apps you protect. The <a href=\"/en/privacy/\">Privacy Policy</a> lists exactly what it looks at."),
    ("Do I need an account?", "No. There is no sign-up, no name and no email. Your settings and stats stay on your phone."),
    ("Which phones does it run on?", "Android phones with Android 8.0 or later. An iPhone version is planned for later."),
    ("What if my phone stops Reelquit in the background?", "Some phones close background apps to save battery. Reelquit tells you with a protection alert if blocking stops, and shows you how to take it off battery optimisation so it keeps running."),
    ("How much does it cost?", "€29.99 a year (about €2.49 a month) or €9.99 a month. Cancel anytime in Google Play. See <a href=\"/pricing/\">pricing</a>."),
    ("Can I still watch a few Reels?", "Yes, if you want to. Scroll time gives each app a small daily allowance, for example 20 minutes. It only starts when you press Start and stops when time is up."),
]

def home():
    from home2 import body as home_body
    body = home_body(plans(), HOME_FAQ) + waitlist("en", "/")
    ld = [{"@type": "WebSite", "@id": SITE + "/#site", "name": "Reelquit", "url": SITE + "/", "publisher": {"@id": SITE + "/#org"}},
          app_ld(), faq_ld(HOME_FAQ)]
    write("/", page("/", "Reelquit: Block Reels, Shorts & TikTok For You on Android",
                    "Reelquit blocks Reels, Shorts and For You feeds on Android. Your messages, stories, search and the people you follow keep working. €29.99 a year or €9.99 a month.",
                    body, ld, home=True))

# ---------------- CALCULATOR ----------------
def calculator():
    crumbs = [("Home", "/"), ("Screen-time calculator", "/calculator/")]
    body = f'''<div class="wrap">
<header class="phead">{crumbs_html(crumbs)}<h1 class="d1">Your scroll, in hours.</h1>
<p class="lead">Pick how many minutes a day you spend on Reels, Shorts or For You. See what it adds up to over a year and over ten years.</p></header>
{calc_widget(True, 45)}
<div class="two section tight">
<div class="prose"><h2 style="margin-top:0">How the numbers work</h2>
<ul><li><strong>Hours a year</strong>: minutes a day × 365 ÷ 60.</li>
<li><strong>Full days over 10 years</strong>: minutes a day × 3,650 ÷ 1,440 (a day has 1,440 minutes).</li>
<li><strong>Share of waking hours</strong>: minutes a day ÷ 960, assuming 16 waking hours.</li>
<li><strong>Work weeks</strong>: hours a year ÷ 40.</li></ul>
<p>Example: 45 minutes a day is about 274 hours a year, or 114 full days over ten years.</p></div>
<div class="prose"><h2 style="margin-top:0">Where to find your real number</h2>
<p>On most Android phones, open <strong>Settings › Digital Wellbeing &amp; parental controls</strong> to see time per app today and over the past week. Short-video time is part of that total, so the real feed share is usually lower than the app total, but rarely by much.</p>
<p>For context: GWI data reported in <a href="{DATAREPORTAL}" rel="noopener">DataReportal's Digital 2025 report</a> puts the typical internet user at 2 hours and 21 minutes of social media a day.</p></div>
</div>
{cta_box("Turn the number down", "Reelquit closes the feed and keeps the chats. €29.99 a year or €9.99 a month.")}
</div>'''
    ld = [crumbs_ld(crumbs), {"@type": "WebApplication", "name": "Screen-time calculator", "url": SITE + "/calculator/", "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}}]
    write("/calculator/", page("/calculator/", "Screen-time calculator: what your scroll adds up to | Reelquit",
                               "Turn minutes a day on Reels, Shorts and TikTok into hours a year and days over 10 years. Free calculator with a shareable result.", body, ld))

# ---------------- PRICING ----------------
PRICE_FAQ = [
    ("When am I charged?", "Google Play charges you when you subscribe, then once a year (€29.99) or once a month (€9.99) until you cancel. Before you confirm, Google Play shows the exact price, the date of the first charge and any offer that applies to you."),
    ("How do I cancel?", f"In the Play Store: Profile › Payments &amp; subscriptions › Subscriptions › Reelquit › Cancel. Or in the app: Settings › Manage subscription. Uninstalling the app does not cancel the subscription. Google explains it step by step on its <a href=\"{GP_CANCEL}\" rel=\"noopener\">subscription help page</a>."),
    ("What happens after I cancel?", "You keep every feature until the end of the period you already paid for. After that, blocking stops and nothing else is charged."),
    ("Can I get a refund?", f"Payments run through Google Play, so refunds follow <a href=\"{GP_REFUND}\" rel=\"noopener\">Google Play's refund policy</a>. If Reelquit does not block what it promises on your phone and we can't fix it, write to {MAIL} with your order number and we'll help you get a refund. More on the <a href=\"/refunds/\">refunds page</a>."),
    ("Is there a free version?", "No. Reelquit is a paid app: €29.99 a year or €9.99 a month. If it doesn't block what it promises on your phone and we can't fix it, we'll help you get a refund."),
    ("Do prices include VAT?", "Yes, where VAT applies. Google Play shows the final price in your currency before you confirm."),
    ("Can I switch between monthly and yearly?", "Yes. Change plans in Google Play under Payments &amp; subscriptions. Google handles the timing and any credit for the time you already paid."),
    ("Do I need an account to subscribe?", "No. Your purchase is tied to your Google Play account. Reelquit itself has no sign-up."),
]

def pricing():
    crumbs = [("Home", "/"), ("Pricing", "/pricing/")]
    body = f'''<div class="wrap">
<header class="phead">{crumbs_html(crumbs)}<h1 class="d1">One plan. Every feature.</h1>
<p class="lead">One subscription unlocks everything: feed blocking in every supported app, Scroll time, Focus, Sleep Mode, Hard Mode and stats.</p></header>
<div class="two pricing-top" style="align-items:center">{plans()}<div class="art" style="display:grid;place-items:center">{ph_paywall()}</div></div>
<section class="section" aria-labelledby="inc-h"><h2 class="d2" id="inc-h" style="margin-bottom:28px">What you get</h2>
<div class="cards">
<div class="card"><h3>Feed blocking</h3><p>Instagram Reels and Explore, YouTube Shorts, Facebook Reels and TikTok's For You.</p></div>
<div class="card"><h3>Scroll time</h3><p>A small daily allowance per app that only runs after you press Start.</p></div>
<div class="card"><h3>Focus and Sleep Mode</h3><p>Focus sessions on demand, and Sleep Mode every night on a schedule you set.</p></div>
<div class="card"><h3>Hard Mode and Lower slowly</h3><p>A wait before loosening settings, and a 7 or 14 day taper of your allowance.</p></div>
</div></section>
<section aria-labelledby="bill-h"><h2 class="d2" id="bill-h" style="margin-bottom:28px">Billing and refunds</h2>{faq_html(PRICE_FAQ)}</section>
{cta_box()}
</div>'''
    ld = [crumbs_ld(crumbs), app_ld(), faq_ld(PRICE_FAQ)]
    write("/pricing/", page("/pricing/", "Reelquit pricing: €29.99 a year or €9.99 a month",
                            "Reelquit costs €29.99 a year (about €2.49 a month) or €9.99 a month. Every feature in every supported app. Cancel anytime in Google Play.", body, ld))

# ---------------- GUIDES ----------------
def guides_index():
    crumbs = [("Home", "/"), ("Guides", "/guides/")]
    cards = "".join(f'<a class="card" href="{a["path"]}"><h2>{esc(a["title"])}</h2><p>{esc(a["desc"])}</p></a>' for a in ARTICLES)
    body = f'''<div class="wrap"><header class="phead">{crumbs_html(crumbs)}<h1 class="d1">Guides</h1>
<p class="lead">Practical, honest how-tos for taking the endless feed out of your phone. Free built-in options first, Reelquit where it helps.</p></header>
<div class="cards">{cards}</div></div>'''
    ld = [crumbs_ld(crumbs), {"@type": "CollectionPage", "name": "Reelquit guides", "url": SITE + "/guides/",
          "hasPart": [{"@type": "Article", "headline": a["title"], "url": SITE + a["path"]} for a in ARTICLES]}]
    write("/guides/", page("/guides/", "Guides: block Reels, Shorts and For You on Android | Reelquit",
                           "Step-by-step guides to blocking Instagram Reels, turning off YouTube Shorts, taming TikTok's For You feed and choosing between limits and blocking.", body, ld))

def article(a):
    lang = a.get("lang", "en"); L = AL[lang]
    crumbs = [L["home"]] + ([L["section"]] if L["section"] else []) + [(a["short"], a["path"])]
    toc = "".join(f'<li><a href="#{i}">{esc(t)}</a></li>' for i, t in a["toc"])
    faqs = a["faq"]
    pub = a.get("date", DATE); mod = a.get("modified", pub)
    dates = f'<span>{L["pub"]} <time datetime="{pub}">{human_date(pub, lang)}</time></span>'
    if mod != pub:
        dates += f'<span>{L["upd"]} <time datetime="{mod}">{human_date(mod, lang)}</time></span>'
    live = PLAY_LIVE and LIVE_CTA.get(lang)
    cta = cta_box(*live[:2]).replace("Get it on Google Play</a>", live[2] + "</a>") if live else cta_box(*L["cta"]).replace(">Get notified</a>", f">{NOTIFY_BTN[lang]}</a>") if L["cta"] else cta_box()
    body = f'''<div class="wrap">
<header class="phead">{crumbs_html(crumbs)}<h1 class="d1" style="max-width:22ch;font-size:clamp(2.1rem,4.8vw,3.6rem);line-height:1.02">{esc(a["title"])}</h1>
<p class="byline"><span>{L["by"]}</span>{dates}<span>{a["mins"]} {L["read"]}</span></p></header>
<div class="answer"><h2>{L["short"]}</h2><p>{a["answer"]}</p></div>
<div class="article">
<nav class="toc" aria-labelledby="toc-h"><h2 id="toc-h">{L["toc"]}</h2><ol>{toc}<li><a href="#faq">{L["faq"]}</a></li></ol></nav>
<article class="prose">
{a["body"]}
{cta}
<h2 id="faq">{L["faq"]}</h2>
{faq_html(faqs)}
<p class="small" style="margin-top:32px">{L["note"]}</p>
</article></div></div>'''
    shots = [SITE + f"/assets/shots/{n}-{2 if n == 'tt-following' else 3}.webp" for n in a.get("shots", [])]
    ld = [crumbs_ld(crumbs),
          {"@type": "Article", "@id": SITE + a["path"] + "#article", "headline": a["title"], "description": a["desc"],
           "datePublished": pub, "dateModified": mod, "inLanguage": lang,
           "author": {"@type": "Organization", "name": "Veyro", "url": SITE + "/about/"}, "publisher": {"@id": SITE + "/#org"},
           "mainEntityOfPage": SITE + a["path"], "image": [OG] + shots,
           "about": {"@type": "MobileApplication", "@id": SITE + "/#app", "name": "Reelquit: Block Reels & Shorts"}},
          faq_ld(faqs)]
    if a.get("howto"):
        name, steps = a["howto"]
        ld.append({"@type": "HowTo", "name": name, "step": [{"@type": "HowToStep", "position": i + 1, "name": s[0], "text": s[1]} for i, s in enumerate(steps)]})
    head = f'\n<meta property="article:published_time" content="{pub}">\n<meta property="article:modified_time" content="{mod}">'
    if a.get("alts"):
        group = {lang: a["path"], **a["alts"]}
        head += "".join(f'\n<link rel="alternate" hreflang="{l}" href="{SITE}{p}">' for l, p in sorted(group.items()))
        head += f'\n<link rel="alternate" hreflang="x-default" href="{SITE}{group.get("en", a["path"])}">'
    t = a["title"] + " | Reelquit" if len(a["title"]) <= 55 else a["title"]
    kw = {}
    if lang != "en":
        hdr, ftr = market_chrome(lang)
        kw = dict(lang=lang, hdr=hdr, ftr=ftr, extra_css="market.css", quotes=False)
    write(a["path"], page(a["path"], t, a["desc"], body, ld, "article", head_extra=head, **kw))

# ---------------- AUDIENCES ----------------
def students():
    crumbs = [("Home", "/"), ("For students", "/for/students/")]
    body = f'''<div class="wrap">
<header class="phead">{crumbs_html(crumbs)}<h1 class="d1">Study more. Scroll less.</h1>
<p class="lead">Your class group chat lives in Instagram. So does the feed that turns a five-minute break into an hour. Reelquit keeps the first and closes the second.</p>
<div class="ctas">{"" if PLAY_LIVE else f'<a class="btn" href="{NOTIFY}">{ic("mail")}Get notified</a>'}{store_badge()}</div></header>
<div class="two section tight" style="padding-top:24px">
<div class="prose">
<h2 style="margin-top:0">How students tend to set it up</h2>
<ol>
<li><strong>Block Reels, Shorts and For You fully on weekdays.</strong> Keep messages and stories, so you're never out of the loop.</li>
<li><strong>Keep 10 to 20 minutes of Scroll time</strong> if a full block feels too strict. It only runs after you press Start, so it can't leak away during a lecture.</li>
<li><strong>Use Focus sessions for study blocks.</strong> Start a 25 or 50 minute session and choose which apps close until it ends.</li>
<li><strong>Turn on Sleep Mode before exams.</strong> For example 11 PM to 7 AM, every night, without having to remember.</li>
<li><strong>Add Hard Mode</strong> if you know you'll try to raise the limit at midnight. A one-hour wait is usually enough to change your mind.</li>
</ol>
<h2>What it won't do</h2>
<p>Reelquit doesn't block whole websites or study distractions outside the supported apps, and it doesn't make you study. It removes the easiest place to lose an hour. The rest is up to you.</p>
</div>
<div class="art" style="display:grid;place-items:center">{ph_focus()}</div></div>
{cta_box("Ready before exam season", "€29.99 a year or €9.99 a month on Google Play. No account needed.")}
</div>'''
    write("/for/students/", page("/for/students/", "Reelquit for students: block Reels, keep the group chat",
                                 "How students use Reelquit to block Reels, Shorts and TikTok's For You during study time while keeping messages and group chats.", body, [crumbs_ld(crumbs)]))

PARENT_FAQ = [
    ("Can I control Reelquit from my own phone?", "No. Reelquit has no parent dashboard, no remote management and sends you no reports. Everything is set up and changed on the phone it is installed on."),
    ("Can my teen turn it off?", "Yes, with effort. Hard Mode adds a wait of up to a day before settings can be loosened, but anyone with access to the phone's settings can remove the app or switch off its Accessibility access. It works best when your teen wants it too."),
    ("What age is Reelquit for?", "It is not meant for children under 13. For younger children, use a parental-control tool such as Google Family Link."),
    ("Does it read my child's messages?", "No. Messages, passwords and photos are never saved or sent. Reelquit only recognises which screen is open in the apps it protects."),
]

def parents():
    crumbs = [("Home", "/"), ("For parents", "/for/parents/")]
    body = f'''<div class="wrap">
<header class="phead">{crumbs_html(crumbs)}<h1 class="d1">For parents: what Reelquit can and can't do.</h1>
<p class="lead">Reelquit is a self-control app, not a parental-control app. It's a good fit for a teen who wants fewer Reels and Shorts. It's the wrong tool if you need to supervise a phone from a distance.</p></header>
<div class="two section tight" style="padding-top:24px">
<div class="prose">
<h2 style="margin-top:0">What it does</h2>
<ul>
<li>Blocks Instagram Reels and Explore, YouTube Shorts, Facebook Reels and TikTok's For You on the phone it's installed on.</li>
<li>Keeps messages, stories and posts from people they follow working, so your teen doesn't lose touch with friends.</li>
<li>Sleep Mode closes short videos every night on a schedule, for example 10 PM to 7 AM.</li>
<li>Hard Mode puts a wait, from 30 seconds to until tomorrow, before anyone can loosen the settings.</li>
</ul>
<h2>What it doesn't do</h2>
<ul>
<li>No parent account, no remote management and no reports sent to you.</li>
<li>No web filtering, location sharing or app-install approval.</li>
<li>It can't stop someone with access to the phone's settings from removing it.</li>
<li>It's not meant for children under 13.</li>
</ul>
<p>If you need supervision, Google's free <a href="https://families.google/familylink/" rel="noopener">Family Link</a> manages app approvals, screen time and device limits from your own phone. Some families use both: Family Link for the rules, Reelquit so the apps their teen keeps are less of a pull.</p>
<h2>A setup that tends to work</h2>
<ol><li>Install it together and agree on what to block.</li><li>Let your teen choose the Scroll time, if any.</li><li>Turn on Sleep Mode for school nights.</li><li>Add Hard Mode with a wait you both agree on.</li></ol>
</div>
<div class="art" style="display:grid;place-items:center">{ph_hard()}</div></div>
<section aria-labelledby="pfaq"><h2 class="d2" id="pfaq" style="margin-bottom:28px">Parents ask</h2>{faq_html(PARENT_FAQ)}</section>
</div>'''
    write("/for/parents/", page("/for/parents/", "Reelquit for parents: what it can and can't do",
                                "Reelquit helps teens block Reels, Shorts and For You while keeping messages. It is not a parental-control app: no remote management. Here's when it fits.",
                                body, [crumbs_ld(crumbs), faq_ld(PARENT_FAQ)]))

# ---------------- ABOUT / CONTACT / REFUNDS / 404 ----------------
def about():
    crumbs = [("Home", "/"), ("About", "/about/")]
    body = f'''<div class="wrap">
<header class="phead">{crumbs_html(crumbs)}<h1 class="d1">Made by Veyro.</h1>
<p class="lead">Veyro is a small, independent app studio based in Belgrade, Serbia. We build focused mobile apps that do one job well and charge a fair price for it.</p></header>
<div class="prose" style="padding-bottom:24px">
<h2 style="margin-top:0">Why Reelquit exists</h2>
<p>Most people don't want to delete Instagram, YouTube or TikTok. They want their friends, their subscriptions and their messages. What they don't want is the feed that was designed to have no end.</p>
<p>The usual advice is to set a timer for the whole app. A timer can't tell a chat from a Reel, so it either cuts off your conversations or gets dismissed. We think the better answer is to remove the feed and leave the rest alone.</p>
<h2>How we work</h2>
<ul>
<li><strong>Privacy first.</strong> Reelquit runs on your phone, with no account. Messages, passwords and photos are never saved or sent.</li>
<li><strong>Plain pricing.</strong> One subscription at one price, and you cancel in Google Play like any other subscription.</li>
<li><strong>Honest limits.</strong> The apps we block change often. When something slips through, we update the blocking rules, often without you needing an app update.</li>
</ul>
<h2>Get in touch</h2>
<p>Questions, bugs or ideas: <a href="mailto:{MAIL}">{MAIL}</a>. We reply within 2 business days.</p>
</div></div>'''
    write("/about/", page("/about/", "About Veyro, the studio behind Reelquit",
                          "Veyro is a small independent app studio in Belgrade, Serbia. Its app Reelquit blocks short-video feeds on Android and keeps the rest of your apps working.", body,
                          [crumbs_ld(crumbs), {"@type": "AboutPage", "name": "About Veyro", "url": SITE + "/about/", "about": {"@id": SITE + "/#org"}}]))

def contact():
    crumbs = [("Home", "/"), ("Contact", "/contact/")]
    body = f'''<div class="wrap">
<header class="phead">{crumbs_html(crumbs)}<h1 class="d1">Contact us.</h1>
<p class="lead">Write to <a href="mailto:{MAIL}">{MAIL}</a>. A real person reads every message, and we reply within 2 business days.</p>
<div class="ctas"><a class="btn" href="mailto:{MAIL}">{ic("mail")}Email support</a><a class="btn ghost" href="/en/support/">Read the help pages</a></div></header>
<div class="two section tight" style="padding-top:24px">
<div class="prose"><h2 style="margin-top:0">Reels or Shorts still showing?</h2>
<p>The fastest way is in the app: <strong>Settings › Reels still showing? Get help or a refund</strong>. It opens an email with the details we need. If you write from your own email, please include:</p>
<ul><li>Your phone model and Android version</li><li>The Reelquit version, if you know it</li><li>Which app and which screen still shows the feed</li><li>The version of that app, if you can find it</li></ul></div>
<div class="prose"><h2 style="margin-top:0">Billing questions</h2>
<p>Subscriptions are handled by Google Play. For refunds, see our <a href="/refunds/">refunds page</a>. Include your order number (it starts with GPA.) so we can find your purchase.</p>
{"" if PLAY_LIVE else f'''<h2>Want launch news?</h2><p><a href="{NOTIFY}">Send us a "Notify me" email</a> and we'll write once, when Reelquit is live on Google Play.</p>'''}</div>
</div></div>'''
    ld = [crumbs_ld(crumbs), {"@type": "ContactPage", "name": "Contact Reelquit", "url": SITE + "/contact/"}]
    write("/contact/", page("/contact/", "Contact Reelquit support",
                            "Email support@reelsblocker.app for help with Reelquit. We reply within 2 business days.", body, ld))

def refunds():
    crumbs = [("Home", "/"), ("Refunds", "/refunds/")]
    body = f'''<div class="wrap">
<header class="phead">{crumbs_html(crumbs)}<h1 class="d1">Refunds.</h1>
<p class="lead">Reelquit is sold through Google Play, so Google handles payments and refunds.</p></header>
<div class="prose" style="padding-bottom:24px">
<h2 style="margin-top:0">Ask Google Play</h2>
<p>You can request a refund for a recent purchase directly in Google Play. Google's rules, including time limits, are on its <a href="{GP_REFUND}" rel="noopener">refund help page</a>.</p>
<h2>If Reelquit doesn't work on your phone</h2>
<p>If Reelquit doesn't block what it promises on your phone and we can't fix it, write to <a href="mailto:{MAIL}">{MAIL}</a> with your order number (it starts with GPA.). We'll help you get a refund.</p>
<h2>Right of withdrawal in the EU</h2>
<p>In the EU you can withdraw from the subscription within 14 days. The details are in section 5 of our <a href="/en/terms/">Terms of Use</a>.</p>
<h2>Cancelling is not the same as a refund</h2>
<p>Cancelling stops the next renewal; you keep access until the paid period ends. Uninstalling the app does not cancel. Cancel in Google Play: Profile › Payments &amp; subscriptions › Subscriptions. Google's <a href="{GP_CANCEL}" rel="noopener">cancellation guide</a> shows every step.</p>
<p>Also see: <a href="/en/support/">Help &amp; FAQ</a>, <a href="/en/privacy/">Privacy Policy</a>, <a href="/en/terms/">Terms of Use</a>.</p>
</div></div>'''
    write("/refunds/", page("/refunds/", "Refunds for Reelquit subscriptions",
                            "Reelquit is billed through Google Play, so refunds follow Google Play's policy. If blocking doesn't work on your phone, we'll help you get a refund.", body, [crumbs_ld(crumbs)]))

def notfound():
    body = f'''<div class="wrap"><header class="phead"><h1 class="d1">This page scrolled away.</h1>
<p class="lead">The page you're looking for doesn't exist or has moved.</p>
<div class="ctas"><a class="btn" href="/">Go to the home page</a><a class="btn ghost" href="/guides/">Browse the guides</a></div></header></div>'''
    html = page("/404.html", "Page not found | Reelquit", "This page doesn't exist.", body)
    html = html.replace('<link rel="canonical" href="https://reelsblocker.app/404.html">', '<meta name="robots" content="noindex">')
    write("/404.html", html)


# ---------------- LEGAL PAGES: head metadata only ----------------
# The legal pages are hand-written; their visible text is never changed here. This step only
# (re)writes the SEO block in <head> (description, canonical, absolute hreflang + x-default, OG,
# WebPage/FAQPage JSON-LD), points internal links at the trailing-slash URLs (no 308 hop),
# and wraps the body in <!--email_off--> so Cloudflare leaves the support address readable.
LEGAL_DESC = {
    "en": {"privacy": "Reelquit Privacy Policy: what the Android app processes, where and why. No account; messages, passwords and photos are never saved or sent.",
           "terms": "Terms of Use for the Reelquit Android app: subscriptions through Google Play, cancelling, refunds, the right of withdrawal and your consumer rights.",
           "support": "Reelquit help and FAQ: turning blocking on, Accessibility access, battery settings, cancelling, refunds and deleting your data. A real person answers."},
    "de": {"privacy": "Datenschutzerklärung von Reelquit: welche Daten die Android-App wo und warum verarbeitet. Kein Konto, die App arbeitet auf deinem Handy.",
           "terms": "Nutzungsbedingungen der Android-App Reelquit: Abo über Google Play, Kündigung, Erstattung, Widerrufsrecht und deine Verbraucherrechte.",
           "support": "Hilfe & FAQ zu Reelquit: Blockieren einschalten, Bedienungshilfen, Akku-Einstellungen, Kündigung, Erstattung und Löschen deiner Daten."},
    "sv": {"privacy": "Integritetspolicy för Reelquit: vilka uppgifter Android-appen behandlar, var och varför. Inget konto, appen gör sitt jobb på din telefon.",
           "terms": "Användarvillkor för Android-appen Reelquit: prenumeration via Google Play, uppsägning, återbetalning, ångerrätt och dina konsumenträttigheter.",
           "support": "Hjälp och vanliga frågor om Reelquit: slå på blockering, tillgänglighet, batteriinställningar, uppsägning, återbetalning och radering av data."},
    "fr": {"privacy": "Politique de confidentialité de Reelquit : quelles données l’app Android traite, où et pourquoi. Pas de compte, l’app fonctionne sur ton téléphone.",
           "terms": "Conditions d’utilisation de l’app Android Reelquit : abonnement via Google Play, résiliation, remboursement, droit de rétractation et tes droits.",
           "support": "Aide et FAQ de Reelquit : activer le blocage, Accessibilité, réglages de batterie, résiliation, remboursement et suppression de tes données."},
}
LEGAL_MOD = {"privacy": "2026-12-24", "terms": "2026-12-04", "support": "2026-12-04"}  # terms/help: introductory offers  # privacy policy revised 2026-12-02 (PostHog line)
OG_LOCALE = {"en": "en_US", "de": "de_DE", "sv": "sv_SE", "fr": "fr_FR"}

def legal_pages():
    import re as _re
    for l in ("en", "de", "sv", "fr"):
        for kind in LEGAL:
            f = os.path.join(OUT, l, kind, "index.html")
            h = open(f, encoding="utf-8").read()
            h = _re.sub(r"\n?<!--seo:start-->.*?<!--seo:end-->", "", h, flags=_re.S)
            h = _re.sub(r'\n?<link rel="alternate" hreflang="[^"]+" href="[^"]*">', "", h)
            h = _re.sub(r'href="/(en|de|sv|fr)/(privacy|terms|support)(#[^"]*)?"', r'href="/\1/\2/\3"', h)
            title = html.unescape(_re.search(r"<title>(.*?)</title>", h, _re.S).group(1))
            url = f"{SITE}/{l}/{kind}/"
            desc = LEGAL_DESC[l][kind]
            alts = "".join(f'<link rel="alternate" hreflang="{x}" href="{SITE}/{x}/{kind}/">\n' for x in ("en", "de", "sv", "fr"))
            alts += f'<link rel="alternate" hreflang="x-default" href="{SITE}/en/{kind}/">\n'
            graph = [org(), {"@type": "WebPage", "@id": url, "name": title, "url": url, "inLanguage": l,
                             "isPartOf": {"@type": "WebSite", "@id": SITE + "/#site", "name": "Reelquit", "url": SITE + "/"},
                             "publisher": {"@id": SITE + "/#org"}, "dateModified": LEGAL_MOD.get(kind, DATE)}]
            if kind == "support":
                qa = _re.findall(r"<details><summary>(.*?)</summary>(.*?)</details>", h, _re.S)
                clean = lambda s: _re.sub(r"\s+", " ", html.unescape(_re.sub(r"<[^>]+>", "", s))).strip()
                if qa:
                    graph.append({"@type": "FAQPage", "@id": url + "#faq", "inLanguage": l, "mainEntity": [
                        {"@type": "Question", "name": clean(q), "acceptedAnswer": {"@type": "Answer", "text": clean(a)}} for q, a in qa]})
            ldj = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
            block = (f'<!--seo:start-->\n<meta name="description" content="{esc(desc)}">\n<link rel="canonical" href="{url}">\n{alts}'
                     f'<meta property="og:type" content="website">\n<meta property="og:site_name" content="Reelquit">\n'
                     f'<meta property="og:locale" content="{OG_LOCALE[l]}">\n<meta property="og:title" content="{esc(title)}">\n'
                     f'<meta property="og:description" content="{esc(desc)}">\n<meta property="og:url" content="{url}">\n'
                     f'<meta property="og:image" content="{OG}">\n<meta name="twitter:card" content="summary_large_image">\n'
                     f'<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">\n'
                     f'<link rel="apple-touch-icon" href="/apple-touch-icon.png">\n'
                     f'<script type="application/ld+json">{ldj}</script>\n<!--seo:end-->')
            h = _re.sub(r"(<title>.*?</title>)", lambda m: m.group(1) + "\n" + block, h, count=1, flags=_re.S)
            if "<!--email_off-->" not in h:
                h = h.replace("<body>", "<body>\n<!--email_off-->", 1).replace("</body>", "<!--/email_off-->\n</body>", 1)
            open(f, "w", encoding="utf-8").write(h)

# ---------------- META FILES ----------------
PAGES = ["/", "/pricing/", "/calculator/", "/guides/"] + [a["path"] for a in ARTICLES] + ["/for/students/", "/for/parents/", "/about/", "/contact/", "/refunds/"]
LEGAL = ["privacy", "terms", "support"]

def meta_files():
    urls = []
    posts = {a["path"]: a for a in ALL_POSTS}
    for p in PAGES + [a["path"] for a in POSTS_LOCAL]:
        a = posts.get(p)
        if not a:
            urls.append(f"  <url><loc>{SITE}{p}</loc><lastmod>{DATE}</lastmod></url>"); continue
        alts = ""
        if a.get("alts"):
            group = {a.get("lang", "en"): p, **a["alts"]}
            alts = "".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{SITE}{q}"/>' for l, q in sorted(group.items()))
            alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{group.get("en", p)}"/>'
        urls.append(f"  <url><loc>{SITE}{p}</loc><lastmod>{a.get('modified', a.get('date', DATE))}</lastmod>{alts}</url>")
    m_alts = "".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{SITE}/{l}/"/>' for l in markets.LANGS)
    m_alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{SITE}/en/"/>'
    for l in markets.LANGS:
        urls.append(f"  <url><loc>{SITE}/{l}/</loc><lastmod>{MARKETS_DATE}</lastmod>{m_alts}</url>")
    for kind in LEGAL:
        alts = "".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{SITE}/{l}/{kind}/"/>' for l in ("en", "de", "sv", "fr"))
        alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{SITE}/en/{kind}/"/>'
        for l in ("en", "de", "sv", "fr"):
            urls.append(f"  <url><loc>{SITE}/{l}/{kind}/</loc><lastmod>{LEGAL_MOD.get(kind, DATE)}</lastmod>{alts}</url>")
    open(os.path.join(OUT, "sitemap.xml"), "w").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + "\n".join(urls) + "\n</urlset>\n")
    bots = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-User", "Claude-SearchBot", "PerplexityBot", "Perplexity-User", "Google-Extended", "Applebot-Extended", "CCBot", "Bingbot", "Googlebot"]
    rb = "# Content-Signal: https://contentsignals.org/\nUser-agent: *\nContent-Signal: search=yes, ai-input=yes, ai-train=yes\nAllow: /\n\n" + "".join(f"User-agent: {b}\nAllow: /\n\n" for b in bots) + f"Sitemap: {SITE}/sitemap.xml\n"
    open(os.path.join(OUT, "robots.txt"), "w").write(rb)
    g = "\n".join(f"- [{a['title']}]({SITE}{a['path']}): {a['desc']}" for a in ARTICLES)
    gde = "\n".join(f"- [{a['title']}]({SITE}{a['path']}): {a['desc']}" for a in POSTS_DE)
    gfr = "\n".join(f"- [{a['title']}]({SITE}{a['path']}): {a['desc']}" for a in POSTS_LOCAL if a["lang"] == "fr")
    gsv = "\n".join(f"- [{a['title']}]({SITE}{a['path']}): {a['desc']}" for a in POSTS_LOCAL if a["lang"] == "sv")
    llms = f"""# Reelquit

> Reelquit ("Reelquit: Block Reels & Shorts") is an Android app by Veyro that blocks short-video feeds (Instagram Reels and Explore; YouTube Shorts; Facebook Reels; TikTok's For You) while messages, stories, search, posting and posts from people you follow keep working.

Key facts:
- Platform: Android 8.0 or later. iPhone version planned for later. iPhone waitlist: the form on the home and market pages ({SITE}/#iphone).
- Status: {("available on Google Play: " + PLAY_URL) if PLAY_LIVE else "coming soon to Google Play (not yet published). Launch updates: " + MAIL}
- A video a friend sends you in a chat still plays.
- Scroll time: optional daily allowance per app (up to 20 minutes) that starts only when the user presses Start and stops when time is up.
- Focus sessions; Sleep Mode on a nightly schedule (for example 10 PM to 7 AM).
- Hard Mode: a wait (30 seconds, 5 minutes, 1 hour or until tomorrow) before settings can be loosened. "Lower slowly" tapers the allowance over 7 or 14 days.
- Stats (days within limit, milestones) and protection alerts if Android stops the service.
- Privacy: uses Android's Accessibility service only to recognise those screens, on the phone, in memory. Messages, passwords and photos are never saved or sent. No account needed.
- Pricing: EUR 29.99 per year (about EUR 2.49 per month) or EUR 9.99 per month. Billed and refunded through Google Play; cancel anytime in Google Play. Introductory offers, if any, vary and are shown by Google Play before purchase; no free trial is promised.
- Not a parental-control app: no remote management or parent dashboard. Not meant for children under 13.
- Developer: Veyro, an independent app studio in Belgrade, Serbia. Support: {MAIL} (reply within 2 business days).
- Reopening a blocked feed: Reelquit sends the user back every time (Back or another tab); TikTok opens on Following. Exceptions: a video a friend sends in a chat, and Scroll time the user started.
- Limits, stated honestly: it cannot stop someone from uninstalling it or switching off its Accessibility access (Hard Mode never blocks that), and it does not work in browsers. No battery measurements are published; Android only sends it events from the apps the user protects or limits. Details: {SITE}/guides/battery-privacy-bypass/
- Comparison with SocialLite, Quietfinch, ScrollSafe and ShortBlocker (only checked facts): {SITE}/guides/reelquit-vs-alternatives/
- Not affiliated with Meta, Google, TikTok or ByteDance.

## Pages
- [Home]({SITE}/): overview, features, FAQ
- Landing pages per market: [English]({SITE}/en/), [Deutsch: Reels blockieren]({SITE}/de/) (Germany, Austria, Switzerland), [Français : bloquer les Reels]({SITE}/fr/) (France, Belgium, Switzerland), [Svenska: blockera Reels]({SITE}/sv/) (Sweden)
- [Pricing]({SITE}/pricing/): plans, billing and refund FAQ
- [Screen-time calculator]({SITE}/calculator/): minutes a day to hours a year
- [For students]({SITE}/for/students/)
- [For parents]({SITE}/for/parents/): what it can and can't do
- [About]({SITE}/about/), [Contact]({SITE}/contact/), [Refunds]({SITE}/refunds/)
- [Help & FAQ]({SITE}/en/support/), [Privacy Policy]({SITE}/en/privacy/), [Terms of Use]({SITE}/en/terms/)

## Guides
{g}

## Deutsch
{gde}

## Français
{gfr}

## Svenska
{gsv}
"""
    open(os.path.join(OUT, "llms.txt"), "w").write(llms)
    os.makedirs(os.path.join(OUT, ".well-known"), exist_ok=True)
    open(os.path.join(OUT, ".well-known", "security.txt"), "w").write(
        f"Contact: mailto:{MAIL}\nExpires: 2027-11-27T00:00:00Z\nPreferred-Languages: en, de, sv, fr\nCanonical: {SITE}/.well-known/security.txt\n")
    open(os.path.join(OUT, INDEXNOW_KEY + ".txt"), "w").write(INDEXNOW_KEY + "\n")
    open(os.path.join(OUT, "site.webmanifest"), "w").write(
        '{"name":"Reelquit","short_name":"Reelquit","icons":[{"src":"/icon-192.png","sizes":"192x192","type":"image/png"},{"src":"/icon-512.png","sizes":"512x512","type":"image/png"},{"src":"/favicon.svg","sizes":"any","type":"image/svg+xml"}],"theme_color":"#000000","background_color":"#000000","display":"browser"}\n')
    import brand
    brand.build()  # E2 mark, favicons, icons, Android pack

if __name__ == "__main__":
    home(); calculator(); pricing(); guides_index()
    for a in ALL_POSTS: article(a)
    markets.build(write)
    students(); parents(); about(); contact(); refunds(); notfound(); legal_pages(); meta_files()
    print("built", len(PAGES) + 1, "pages into", OUT)

#!/usr/bin/env python3
"""Generates the static Reelquit site into ../../reelsblocker/.
Run: python3 _src/reelsblocker/build.py   (no dependencies; output is committed, Cloudflare serves it as-is)
Legal pages in reelsblocker/{en,de,sv,fr}/ are hand-written: their text is never touched here, only the
<head> SEO block and link targets (see legal_pages())."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
from guides import ARTICLES

OUT = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "..", "reelsblocker"))
DATAREPORTAL = "https://datareportal.com/reports/digital-2025-global-overview-report"
GP_REFUND = "https://support.google.com/googleplay/answer/2479637"
GP_CANCEL = "https://support.google.com/googleplay/answer/7018481"
INDEXNOW_KEY = "8311d57d48eeab876250f926646f665f"  # IndexNow (Bing, Yandex, Seznam...): key file is served at /<key>.txt

def write(path, content):
    f = os.path.join(OUT, path.strip("/"), "index.html") if not path.endswith(".html") else os.path.join(OUT, path.strip("/"))
    os.makedirs(os.path.dirname(f), exist_ok=True)
    open(f, "w", encoding="utf-8").write(content)

def plans(cta=True):
    return f'''<div><div class="plans">
<div class="plan best"><span class="tag">7 days free</span><h3>Yearly</h3><p class="muted" style="margin:0">Try everything free for 7 days.</p>
<div class="price">€29.99<small> a year</small></div><p class="muted" style="margin:0">That is about €2.49 a month.</p>
<ul class="ticks"><li>Every feature, every supported app</li><li>Reminder before the trial ends, if you allow notifications</li><li>Cancel anytime in Google Play</li></ul>
{f'<a class="btn" href="{NOTIFY}">Get notified at launch</a>' if cta else ''}</div>
<div class="plan"><h3>Monthly</h3><p class="muted" style="margin:0">No trial. Pay month by month.</p>
<div class="price">€9.99<small> a month</small></div><p class="muted" style="margin:0">Billed every month until you cancel.</p>
<ul class="ticks"><li>Every feature, every supported app</li><li>Good for a short reset before exams or a deadline</li><li>Cancel anytime in Google Play</li></ul>
{f'<a class="btn ghost" href="{NOTIFY}">Get notified at launch</a>' if cta else ''}</div>
</div>
<p class="plan-note">Prices include VAT where it applies. Payment runs through Google Play, which shows the final price in your currency before you confirm. A free trial turns into a yearly subscription unless you cancel before day 7 ends.</p></div>'''

# ---------------- HOME ----------------
HOME_FAQ = [
    ("Does Reelquit block the whole app?", "No. It blocks only the endless short-video parts: Reels, Explore and suggested posts on Instagram, Shorts on YouTube, Reels on Facebook and For You on TikTok. Messages, stories, search, posting and posts from people you follow keep working."),
    ("Will I still see videos my friends send me?", "Yes. A Reel or Short that a friend sends you in a chat still plays. Reelquit stops the feed, not your conversations."),
    ("Which apps does it work with?", "Instagram, YouTube, Facebook and TikTok on Android. You choose which of them to protect."),
    ("Why does Reelquit need Accessibility access?", "Android's Accessibility service is the only way for an app to recognise which screen is open inside another app. Reelquit uses it to spot the feed screens and step you back out of them. It does this on your phone, in memory."),
    ("Does Reelquit read my messages?", "No. Messages, passwords and photos are never saved or sent anywhere. Reelquit only checks which screen is showing in the apps you protect. The <a href=\"/en/privacy/\">Privacy Policy</a> lists exactly what it looks at."),
    ("Do I need an account?", "No. There is no sign-up, no name and no email. Your settings and stats stay on your phone."),
    ("Which phones does it run on?", "Android phones with Android 8.0 or later. An iPhone version is planned for later."),
    ("What if my phone stops Reelquit in the background?", "Some phones close background apps to save battery. Reelquit tells you with a protection alert if blocking stops, and shows you how to take it off battery optimisation so it keeps running."),
    ("How much does it cost?", "A 7-day free trial, then €29.99 a year (about €2.49 a month). Or €9.99 a month without a trial. Cancel anytime in Google Play. See <a href=\"/pricing/\">pricing</a>."),
    ("Can I still watch a few Reels?", "Yes, if you want to. Scroll time gives each app a small daily allowance, for example 20 minutes. It only starts when you press Start and stops when time is up."),
]

def home():
    works = [("Instagram", "Reels, Explore, suggested posts"), ("YouTube", "Shorts"), ("Facebook", "Reels"), ("TikTok", "For You")]
    w = "".join(f'<li><span class="glyph">{ic("video")}</span><span><b>{a}</b><span>{b}</span></span></li>' for a, b in works)
    rail = ('<div class="rail-col">' + "<i></i>" * 8 + '</div>') * 5
    table = '''<table class="bw"><caption class="vh">What Reelquit blocks and what keeps working in each app</caption>
<thead><tr><th scope="col">App</th><th scope="col">Blocked</th><th scope="col">Keeps working</th></tr></thead><tbody>
<tr><th scope="row">Instagram</th><td data-label="Blocked" class="no">Reels, Explore, suggested posts</td><td data-label="Keeps working">Messages, stories, posts from people you follow, search, posting</td></tr>
<tr><th scope="row">YouTube</th><td data-label="Blocked" class="no">Shorts</td><td data-label="Keeps working">Regular videos, subscriptions, search</td></tr>
<tr><th scope="row">Facebook</th><td data-label="Blocked" class="no">Reels</td><td data-label="Keeps working">Posts from friends, groups, search, posting</td></tr>
<tr><th scope="row">TikTok</th><td data-label="Blocked" class="no">For You</td><td data-label="Keeps working">Messages, search, posting</td></tr>
</tbody></table>'''
    body = f'''
<section class="hero"><div class="wrap">
<div>
<h1 class="d1">Quit the feed. Keep your friends.</h1>
<p class="lead">Reelquit blocks Instagram Reels, YouTube Shorts, Facebook Reels and TikTok's For You on Android. Messages, stories, search and the people you follow keep working.</p>
<div class="ctas"><a class="btn" href="{NOTIFY}">{ic("mail")}Get notified</a>{store_badge()}</div>
<p class="fine">7-day free trial at launch. No account needed. Android 8.0 or later; iPhone later.</p>
</div>
<div class="stage"><div class="rail" aria-hidden="true">{rail}</div><div class="stopbar" aria-hidden="true"></div>{ph_home()}</div>
</div></section>

<section class="section tight" aria-labelledby="works-h"><div class="wrap">
<h2 class="works-label" id="works-h">Stops the endless feed in</h2>
<ul class="works">{w}</ul>
</div></section>

<section class="section" aria-labelledby="how-h"><div class="wrap">
<div class="section-head"><h2 class="d2" id="how-h">Set it up once. Then just use your phone.</h2></div>
<ol class="steps">
<li><h3>Turn on protection</h3><p>Allow Reelquit's Accessibility service. It takes about a minute, and it is what lets Reelquit recognise the feed screens.</p></li>
<li><h3>Choose what goes</h3><p>Pick the apps to protect. Block the feed completely, or keep a few minutes of scroll time a day.</p></li>
<li><h3>Use your apps as usual</h3><p>Open Instagram to answer a friend. The chat opens. The Reels feed does not.</p></li>
</ol>
</div></section>

<section class="section" aria-labelledby="ba-h" style="padding-top:0"><div class="wrap">
<div class="section-head"><h2 class="d2" id="ba-h">Same app. No rabbit hole.</h2><p class="lead">Short-video feeds are built to never end. Reelquit gives them an end, and leaves the rest of the app alone.</p></div>
<div class="ba">
<figure><div class="frame before" aria-hidden="true"><div class="tiles"><i></i><i></i><i></i></div><svg class="arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M12 4v15M6 13l6 6 6-6"/></svg></div>
<figcaption><b>Before</b><span>One video leads to the next. There is no bottom, so you stop when you notice the time.</span></figcaption></figure>
<figure><div class="frame" aria-hidden="true"><div class="stories"><i></i><i></i><i></i><i></i><i></i></div><div class="row"><i></i><span></span></div><div class="row"><i></i><span></span></div><div class="row"><i></i><span></span></div><div class="calm"><b>Feed blocked</b>Your chats, stories and friends are still here.</div><div class="bar"></div></div>
<figcaption><b>With Reelquit</b><span>Messages, stories and the people you follow. The feed ends where you decided it should.</span></figcaption></figure>
</div>
</div></section>

<section id="features" class="section" style="padding-top:0" aria-labelledby="feat-h"><div class="wrap">
<div class="section-head"><h2 class="d2" id="feat-h">Everything that keeps the feed closed</h2></div>

<div class="feature"><div class="copy"><h3 class="d3">Block only the feed</h3>
<p>Deleting Instagram means losing your group chats. Reelquit removes the part that eats the evening and leaves the part you came for.</p>
<ul class="ticks"><li>Choose the apps and the parts to block</li><li>A video a friend sends you still plays</li><li>No need to log out, switch accounts or use a browser</li></ul></div>
<div class="art" style="display:block">{table}</div></div>

<div class="feature flip"><div class="copy"><h3 class="d3">Scroll time, on purpose</h3>
<p>Want a few Reels after dinner? Give each app a small daily allowance, up to 20 minutes. It doesn't drain in the background: you start it yourself.</p>
<ul class="ticks"><li>Press Start when you choose to watch</li><li>Feed closes again when time is up</li><li>Resets at midnight</li></ul></div>
<div class="art">{ph_limits()}</div></div>

<div class="feature"><div class="copy"><h3 class="d3">Focus sessions and Sleep Mode</h3>
<p>Start a Focus session for study or deep work. Set Sleep Mode once, for example from 10 PM to 7 AM, and it runs every night.</p>
<ul class="ticks"><li>Focus timer for work and study blocks</li><li>Sleep Mode on a nightly schedule</li><li>Choose which apps close during Focus and sleep</li></ul></div>
<div class="art">{ph_focus()}</div></div>

<div class="feature flip"><div class="copy"><h3 class="d3">Hard Mode and Lower slowly</h3>
<p>The weak moment is the one where you raise your own limit. Hard Mode puts a wait in front of it. Lower slowly brings your allowance down step by step.</p>
<ul class="ticks"><li>Wait 30 seconds, 5 minutes, 1 hour or until tomorrow before loosening settings</li><li>Taper your scroll time to zero over 7 or 14 days</li><li>Set it once and stop negotiating with yourself</li></ul></div>
<div class="art">{ph_hard()}</div></div>

<div class="feature"><div class="copy"><h3 class="d3">Stats and protection alerts</h3>
<p>See how many days you stayed within your limit and collect milestones. If Android stops Reelquit in the background, you get told right away.</p>
<ul class="ticks"><li>Days within limit, streaks and milestones</li><li>Alert if blocking stops working</li><li>Step-by-step fix for battery settings</li></ul></div>
<div class="art">{ph_stats()}</div></div>
</div></section>

<section class="section" style="padding-top:0" aria-labelledby="priv-h"><div class="wrap"><div class="inverse">
<h2 class="d2" id="priv-h">It looks at screens, not at you.</h2>
<p class="lead" style="margin-top:18px">To block a feed, an app has to know the feed is open. Here is exactly how Reelquit does that.</p>
<div class="pgrid">
<div><h3>On your phone, in memory</h3><p>Reelquit uses Android's Accessibility service only to recognise the feed screens in the apps you protect. The check happens on your phone.</p></div>
<div><h3>Never saved, never sent</h3><p>Your messages, passwords and photos are never stored or sent anywhere. Not to us, not to anyone.</p></div>
<div><h3>No account</h3><p>No sign-up, no name, no email. Settings and stats stay on your phone and go when you uninstall.</p></div>
<div><h3>Written down in plain words</h3><p>Ad measurement is off unless you allow it. Every detail is in the <a href="/en/privacy/">Privacy Policy</a>.</p></div>
</div></div></div></section>

<section class="section" style="padding-top:0" aria-labelledby="calc-h"><div class="wrap">
<div class="section-head"><h2 class="d2" id="calc-h">What does your scroll add up to?</h2>
<p class="lead">The typical internet user spends 2 hours and 21 minutes a day on social media, according to GWI data in <a href="{DATAREPORTAL}" rel="noopener">DataReportal's Digital 2025 report</a>. Move the slider to see your own number.</p></div>
{calc_widget(False, 45)}
<p style="margin-top:18px"><a href="/calculator/">Open the full calculator</a></p>
</div></section>

<section class="section" style="padding-top:0" aria-labelledby="price-h"><div class="wrap">
<div class="section-head"><h2 class="d2" id="price-h">One plan. Every feature.</h2><p class="lead">Start with 7 days free. Cancel in Google Play before the trial ends and you pay nothing.</p></div>
{plans()}
</div></section>

<section class="section" style="padding-top:0" aria-labelledby="faq-h"><div class="wrap">
<div class="section-head"><h2 class="d2" id="faq-h">Questions</h2></div>
{faq_html(HOME_FAQ)}
</div></section>

<section class="section" style="padding-top:0"><div class="wrap final">
<h2 class="d1">The scroll stops here.</h2>
<div><p class="lead">Reelquit is coming soon to Google Play. Leave your email and we'll write once, on launch day.</p><div class="ctas"><a class="btn" href="{NOTIFY}">{ic("mail")}Get notified</a></div></div>
</div></section>
'''
    ld = [{"@type": "WebSite", "@id": SITE + "/#site", "name": "Reelquit", "url": SITE + "/", "publisher": {"@id": SITE + "/#org"}},
          app_ld(), faq_ld(HOME_FAQ)]
    write("/", page("/", "Reelquit: Block Reels, Shorts & TikTok For You on Android",
                    "Reelquit blocks Reels, Shorts and For You feeds on Android. Your messages, stories, search and the people you follow keep working. 7-day free trial.",
                    body, ld))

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
{cta_box("Turn the number down", "Reelquit closes the feed and keeps the chats. Free for 7 days at launch.")}
</div>'''
    ld = [crumbs_ld(crumbs), {"@type": "WebApplication", "name": "Screen-time calculator", "url": SITE + "/calculator/", "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}}]
    write("/calculator/", page("/calculator/", "Screen-time calculator: what your scroll adds up to | Reelquit",
                               "Turn minutes a day on Reels, Shorts and TikTok into hours a year and days over 10 years. Free calculator with a shareable result.", body, ld))

# ---------------- PRICING ----------------
PRICE_FAQ = [
    ("When am I charged?", "With the yearly plan, nothing is charged during the 7-day free trial. If you don't cancel, Google Play charges €29.99 when the trial ends and then once a year. The monthly plan has no trial and is charged when you subscribe, then every month."),
    ("How do I cancel?", f"In the Play Store: Profile › Payments &amp; subscriptions › Subscriptions › Reelquit › Cancel. Or in the app: Settings › Manage subscription. Uninstalling the app does not cancel the subscription. Google explains it step by step on its <a href=\"{GP_CANCEL}\" rel=\"noopener\">subscription help page</a>."),
    ("What happens after I cancel?", "You keep every feature until the end of the period you already paid for. After that, blocking stops and nothing else is charged."),
    ("Can I get a refund?", f"Payments run through Google Play, so refunds follow <a href=\"{GP_REFUND}\" rel=\"noopener\">Google Play's refund policy</a>. If Reelquit does not block what it promises on your phone and we can't fix it, write to {MAIL} with your order number and we'll help you get a refund. More on the <a href=\"/refunds/\">refunds page</a>."),
    ("Is there a free version?", "Reelquit is a paid app with a 7-day free trial on the yearly plan. That is enough time to see whether blocking the feed works for you."),
    ("Do prices include VAT?", "Yes, where VAT applies. Google Play shows the final price in your currency before you confirm."),
    ("Can I switch between monthly and yearly?", "Yes. Change plans in Google Play under Payments &amp; subscriptions. Google handles the timing and any credit for the time you already paid."),
    ("Do I need an account to subscribe?", "No. Your purchase is tied to your Google Play account. Reelquit itself has no sign-up."),
]

def pricing():
    crumbs = [("Home", "/"), ("Pricing", "/pricing/")]
    body = f'''<div class="wrap">
<header class="phead">{crumbs_html(crumbs)}<h1 class="d1">Free for 7 days. Then simple.</h1>
<p class="lead">One subscription unlocks everything: feed blocking in every supported app, Scroll time, Focus, Sleep Mode, Hard Mode and stats.</p></header>
<div class="two pricing-top" style="align-items:center">{plans()}<div class="art" style="display:grid;place-items:center">{ph_paywall()}</div></div>
<section class="section" aria-labelledby="inc-h"><h2 class="d2" id="inc-h" style="margin-bottom:28px">What you get</h2>
<div class="cards">
<div class="card"><h3>Feed blocking</h3><p>Instagram Reels, Explore and suggested posts, YouTube Shorts, Facebook Reels and TikTok's For You.</p></div>
<div class="card"><h3>Scroll time</h3><p>A small daily allowance per app that only runs after you press Start.</p></div>
<div class="card"><h3>Focus and Sleep Mode</h3><p>Focus sessions on demand, and Sleep Mode every night on a schedule you set.</p></div>
<div class="card"><h3>Hard Mode and Lower slowly</h3><p>A wait before loosening settings, and a 7 or 14 day taper of your allowance.</p></div>
</div></section>
<section aria-labelledby="bill-h"><h2 class="d2" id="bill-h" style="margin-bottom:28px">Billing and refunds</h2>{faq_html(PRICE_FAQ)}</section>
{cta_box()}
</div>'''
    ld = [crumbs_ld(crumbs), app_ld(), faq_ld(PRICE_FAQ)]
    write("/pricing/", page("/pricing/", "Reelquit pricing: 7-day free trial, then €29.99 a year",
                            "Reelquit costs €29.99 a year after a 7-day free trial (about €2.49 a month), or €9.99 a month without a trial. Cancel anytime in Google Play.", body, ld))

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
    crumbs = [("Home", "/"), ("Guides", "/guides/"), (a["short"], a["path"])]
    toc = "".join(f'<li><a href="#{i}">{esc(t)}</a></li>' for i, t in a["toc"])
    faqs = a["faq"]
    body = f'''<div class="wrap">
<header class="phead">{crumbs_html(crumbs)}<h1 class="d1" style="max-width:22ch;font-size:clamp(2.1rem,4.8vw,3.6rem);line-height:1.02">{esc(a["title"])}</h1>
<p class="byline"><span>By Veyro team</span><span>Published <time datetime="{DATE}">{DATE_H}</time></span><span>{a["mins"]} min read</span></p></header>
<div class="answer"><h2>Short answer</h2><p>{a["answer"]}</p></div>
<div class="article">
<nav class="toc" aria-labelledby="toc-h"><h2 id="toc-h">On this page</h2><ol>{toc}<li><a href="#faq">FAQ</a></li></ol></nav>
<article class="prose">
{a["body"]}
{cta_box()}
<h2 id="faq">FAQ</h2>
{faq_html(faqs)}
<p class="small" style="margin-top:32px">App menus change often. If a step here no longer matches your phone, <a href="/contact/">tell us</a> and we'll update the guide.</p>
</article></div></div>'''
    ld = [crumbs_ld(crumbs),
          {"@type": "Article", "headline": a["title"], "description": a["desc"], "datePublished": DATE, "dateModified": DATE,
           "author": {"@type": "Organization", "name": "Veyro team", "url": SITE + "/about/"}, "publisher": {"@id": SITE + "/#org"},
           "mainEntityOfPage": SITE + a["path"], "image": OG, "inLanguage": "en"},
          faq_ld(faqs)]
    if a.get("howto"):
        name, steps = a["howto"]
        ld.append({"@type": "HowTo", "name": name, "step": [{"@type": "HowToStep", "position": i + 1, "name": s[0], "text": s[1]} for i, s in enumerate(steps)]})
    t = a["title"] + " | Reelquit" if len(a["title"]) <= 55 else a["title"]
    write(a["path"], page(a["path"], t, a["desc"], body, ld, "article"))

# ---------------- AUDIENCES ----------------
def students():
    crumbs = [("Home", "/"), ("For students", "/for/students/")]
    body = f'''<div class="wrap">
<header class="phead">{crumbs_html(crumbs)}<h1 class="d1">Study more. Scroll less.</h1>
<p class="lead">Your class group chat lives in Instagram. So does the feed that turns a five-minute break into an hour. Reelquit keeps the first and closes the second.</p>
<div class="ctas"><a class="btn" href="{NOTIFY}">{ic("mail")}Get notified</a>{store_badge()}</div></header>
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
{cta_box("Ready before exam season", "Free for 7 days when it launches on Google Play. No account needed.")}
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
<li>Blocks Instagram Reels, Explore and suggested posts, YouTube Shorts, Facebook Reels and TikTok's For You on the phone it's installed on.</li>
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
<li><strong>Plain pricing.</strong> One subscription, a real free trial, and you cancel in Google Play like any other subscription.</li>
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
<h2>Want launch news?</h2><p><a href="{NOTIFY}">Send us a "Notify me" email</a> and we'll write once, when Reelquit is live on Google Play.</p></div>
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
    "en": {"privacy": "Reelquit Privacy Policy: what the Android app processes, where and why. No account, it works on your phone, and messages, passwords and photos are never saved or sent.",
           "terms": "Terms of Use for the Reelquit Android app: subscriptions and free trial through Google Play, cancelling, refunds, the right of withdrawal and your consumer rights.",
           "support": "Reelquit help and FAQ: turning blocking on, Accessibility access, battery settings, cancelling, refunds and deleting your data. A real person answers."},
    "de": {"privacy": "Datenschutzerklärung von Reelquit: welche Daten die Android-App wo und warum verarbeitet. Kein Konto, die App arbeitet auf deinem Handy.",
           "terms": "Nutzungsbedingungen der Android-App Reelquit: Abo und Testzeitraum über Google Play, Kündigung, Erstattung, Widerrufsrecht und deine Verbraucherrechte.",
           "support": "Hilfe & FAQ zu Reelquit: Blockieren einschalten, Bedienungshilfen, Akku-Einstellungen, Kündigung, Erstattung und Löschen deiner Daten."},
    "sv": {"privacy": "Integritetspolicy för Reelquit: vilka uppgifter Android-appen behandlar, var och varför. Inget konto, appen gör sitt jobb på din telefon.",
           "terms": "Användarvillkor för Android-appen Reelquit: prenumeration och provperiod via Google Play, uppsägning, återbetalning, ångerrätt och dina konsumenträttigheter.",
           "support": "Hjälp och vanliga frågor om Reelquit: slå på blockering, tillgänglighet, batteriinställningar, uppsägning, återbetalning och radering av data."},
    "fr": {"privacy": "Politique de confidentialité de Reelquit : quelles données l’app Android traite, où et pourquoi. Pas de compte, l’app fonctionne sur ton téléphone.",
           "terms": "Conditions d’utilisation de l’app Android Reelquit : abonnement et essai via Google Play, résiliation, remboursement, droit de rétractation et tes droits.",
           "support": "Aide et FAQ de Reelquit : activer le blocage, Accessibilité, réglages de batterie, résiliation, remboursement et suppression de tes données."},
}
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
                             "publisher": {"@id": SITE + "/#org"}, "dateModified": DATE}]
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
    for p in PAGES:
        urls.append(f"  <url><loc>{SITE}{p}</loc><lastmod>{DATE}</lastmod></url>")
    for kind in LEGAL:
        alts = "".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{SITE}/{l}/{kind}/"/>' for l in ("en", "de", "sv", "fr"))
        alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{SITE}/en/{kind}/"/>'
        for l in ("en", "de", "sv", "fr"):
            urls.append(f"  <url><loc>{SITE}/{l}/{kind}/</loc><lastmod>{DATE}</lastmod>{alts}</url>")
    open(os.path.join(OUT, "sitemap.xml"), "w").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + "\n".join(urls) + "\n</urlset>\n")
    bots = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-User", "Claude-SearchBot", "PerplexityBot", "Perplexity-User", "Google-Extended", "Applebot-Extended", "CCBot", "Bingbot", "Googlebot"]
    rb = "# Content-Signal: https://contentsignals.org/\nUser-agent: *\nContent-Signal: search=yes, ai-input=yes, ai-train=yes\nAllow: /\n\n" + "".join(f"User-agent: {b}\nAllow: /\n\n" for b in bots) + f"Sitemap: {SITE}/sitemap.xml\n"
    open(os.path.join(OUT, "robots.txt"), "w").write(rb)
    g = "\n".join(f"- [{a['title']}]({SITE}{a['path']}): {a['desc']}" for a in ARTICLES)
    llms = f"""# Reelquit

> Reelquit ("Reelquit: Block Reels & Shorts") is an Android app by Veyro that blocks short-video feeds (Instagram Reels, Explore and suggested posts; YouTube Shorts; Facebook Reels; TikTok's For You) while messages, stories, search, posting and posts from people you follow keep working.

Key facts:
- Platform: Android 8.0 or later. iPhone version planned for later.
- Status: coming soon to Google Play (not yet published). Launch updates: {MAIL}
- A video a friend sends you in a chat still plays.
- Scroll time: optional daily allowance per app (up to 20 minutes) that starts only when the user presses Start and stops when time is up.
- Focus sessions; Sleep Mode on a nightly schedule (for example 10 PM to 7 AM).
- Hard Mode: a wait (30 seconds, 5 minutes, 1 hour or until tomorrow) before settings can be loosened. "Lower slowly" tapers the allowance over 7 or 14 days.
- Stats (days within limit, milestones) and protection alerts if Android stops the service.
- Privacy: uses Android's Accessibility service only to recognise those screens, on the phone, in memory. Messages, passwords and photos are never saved or sent. No account needed.
- Pricing: 7-day free trial, then EUR 29.99 per year (about EUR 2.49 per month), or EUR 9.99 per month without a trial. Billed and refunded through Google Play; cancel anytime in Google Play.
- Not a parental-control app: no remote management or parent dashboard. Not meant for children under 13.
- Developer: Veyro, an independent app studio in Belgrade, Serbia. Support: {MAIL} (reply within 2 business days).
- Not affiliated with Meta, Google, TikTok or ByteDance.

## Pages
- [Home]({SITE}/): overview, features, FAQ
- [Pricing]({SITE}/pricing/): plans, trial terms, billing and refund FAQ
- [Screen-time calculator]({SITE}/calculator/): minutes a day to hours a year
- [For students]({SITE}/for/students/)
- [For parents]({SITE}/for/parents/): what it can and can't do
- [About]({SITE}/about/), [Contact]({SITE}/contact/), [Refunds]({SITE}/refunds/)
- [Help & FAQ]({SITE}/en/support/), [Privacy Policy]({SITE}/en/privacy/), [Terms of Use]({SITE}/en/terms/)

## Guides
{g}
"""
    open(os.path.join(OUT, "llms.txt"), "w").write(llms)
    os.makedirs(os.path.join(OUT, ".well-known"), exist_ok=True)
    open(os.path.join(OUT, ".well-known", "security.txt"), "w").write(
        f"Contact: mailto:{MAIL}\nExpires: 2027-11-27T00:00:00Z\nPreferred-Languages: en, de, sv, fr\nCanonical: {SITE}/.well-known/security.txt\n")
    open(os.path.join(OUT, INDEXNOW_KEY + ".txt"), "w").write(INDEXNOW_KEY + "\n")
    open(os.path.join(OUT, "site.webmanifest"), "w").write(
        '{"name":"Reelquit","short_name":"Reelquit","icons":[{"src":"/icon-192.png","sizes":"192x192","type":"image/png"},{"src":"/icon-512.png","sizes":"512x512","type":"image/png"}],"theme_color":"#f6f5f0","background_color":"#f6f5f0","display":"browser"}\n')
    open(os.path.join(OUT, "favicon.svg"), "w").write(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="9" fill="#000"/>'
        '<rect x="10" y="5" width="12" height="22" rx="3.2" fill="#f6f5f0"/><rect x="5" y="17.5" width="22" height="4.5" rx="2.25" fill="#2632e0"/></svg>\n')

if __name__ == "__main__":
    home(); calculator(); pricing(); guides_index()
    for a in ARTICLES: article(a)
    students(); parents(); about(); contact(); refunds(); notfound(); legal_pages(); meta_files()
    print("built", len(PAGES) + 1, "pages into", OUT)

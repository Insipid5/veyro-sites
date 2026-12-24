"""Reelquit home page body (dark, scroll-driven). See SCROLL-MAP.md for the step map.
Third-party logos appear only unaltered, to name the apps Reelquit works with."""
from lib import ic, NOTIFY, PLAY_LIVE, PLAY_URL, faq_html, calc_widget

def _get():
    if PLAY_LIVE:
        return f'<a class="btn-w" href="{PLAY_URL}" rel="noopener">Get it on Google Play</a>'
    return f'<a class="btn-w" href="{NOTIFY}">{ic("mail")}Get notified</a><span class="pill-o"><small>Coming soon</small><b>to Google Play</b></span>'


# ---------- real app logos (Simple Icons, CC0), unaltered, with a separate "off" badge ----------
LOGOS = {'instagram': 'M7.0301.084c-1.2768.0602-2.1487.264-2.911.5634-.7888.3075-1.4575.72-2.1228 1.3877-.6652.6677-1.075 1.3368-1.3802 2.127-.2954.7638-.4956 1.6365-.552 2.914-.0564 1.2775-.0689 1.6882-.0626 4.947.0062 3.2586.0206 3.6671.0825 4.9473.061 1.2765.264 2.1482.5635 2.9107.308.7889.72 1.4573 1.388 2.1228.6679.6655 1.3365 1.0743 2.1285 1.38.7632.295 1.6361.4961 2.9134.552 1.2773.056 1.6884.069 4.9462.0627 3.2578-.0062 3.668-.0207 4.9478-.0814 1.28-.0607 2.147-.2652 2.9098-.5633.7889-.3086 1.4578-.72 2.1228-1.3881.665-.6682 1.0745-1.3378 1.3795-2.1284.2957-.7632.4966-1.636.552-2.9124.056-1.2809.0692-1.6898.063-4.948-.0063-3.2583-.021-3.6668-.0817-4.9465-.0607-1.2797-.264-2.1487-.5633-2.9117-.3084-.7889-.72-1.4568-1.3876-2.1228C21.2982 1.33 20.628.9208 19.8378.6165 19.074.321 18.2017.1197 16.9244.0645 15.6471.0093 15.236-.005 11.977.0014 8.718.0076 8.31.0215 7.0301.0839m.1402 21.6932c-1.17-.0509-1.8053-.2453-2.2287-.408-.5606-.216-.96-.4771-1.3819-.895-.422-.4178-.6811-.8186-.9-1.378-.1644-.4234-.3624-1.058-.4171-2.228-.0595-1.2645-.072-1.6442-.079-4.848-.007-3.2037.0053-3.583.0607-4.848.05-1.169.2456-1.805.408-2.2282.216-.5613.4762-.96.895-1.3816.4188-.4217.8184-.6814 1.3783-.9003.423-.1651 1.0575-.3614 2.227-.4171 1.2655-.06 1.6447-.072 4.848-.079 3.2033-.007 3.5835.005 4.8495.0608 1.169.0508 1.8053.2445 2.228.408.5608.216.96.4754 1.3816.895.4217.4194.6816.8176.9005 1.3787.1653.4217.3617 1.056.4169 2.2263.0602 1.2655.0739 1.645.0796 4.848.0058 3.203-.0055 3.5834-.061 4.848-.051 1.17-.245 1.8055-.408 2.2294-.216.5604-.4763.96-.8954 1.3814-.419.4215-.8181.6811-1.3783.9-.4224.1649-1.0577.3617-2.2262.4174-1.2656.0595-1.6448.072-4.8493.079-3.2045.007-3.5825-.006-4.848-.0608M16.953 5.5864A1.44 1.44 0 1 0 18.39 4.144a1.44 1.44 0 0 0-1.437 1.4424M5.8385 12.012c.0067 3.4032 2.7706 6.1557 6.173 6.1493 3.4026-.0065 6.157-2.7701 6.1506-6.1733-.0065-3.4032-2.771-6.1565-6.174-6.1498-3.403.0067-6.156 2.771-6.1496 6.1738M8 12.0077a4 4 0 1 1 4.008 3.9921A3.9996 3.9996 0 0 1 8 12.0077', 'youtubeshorts': 'm18.931 9.99-1.441-.601 1.717-.913a4.48 4.48 0 0 0 1.874-6.078 4.506 4.506 0 0 0-6.09-1.874L4.792 5.929a4.504 4.504 0 0 0-2.402 4.193 4.521 4.521 0 0 0 2.666 3.904c.036.012 1.442.6 1.442.6l-1.706.901a4.51 4.51 0 0 0-2.369 3.967A4.528 4.528 0 0 0 6.93 24c.725 0 1.437-.174 2.08-.508l10.21-5.406a4.494 4.494 0 0 0 2.39-4.192 4.525 4.525 0 0 0-2.678-3.904ZM9.597 15.19V8.824l6.007 3.184z', 'tiktok': 'M12.525.02c1.31-.02 2.61-.01 3.91-.02.08 1.53.63 3.09 1.75 4.17 1.12 1.11 2.7 1.62 4.24 1.79v4.03c-1.44-.05-2.89-.35-4.2-.97-.57-.26-1.1-.59-1.62-.93-.01 2.92.01 5.84-.02 8.75-.08 1.4-.54 2.79-1.35 3.94-1.31 1.92-3.58 3.17-5.91 3.21-1.43.08-2.86-.31-4.08-1.03-2.02-1.19-3.44-3.37-3.65-5.71-.02-.5-.03-1-.01-1.49.18-1.9 1.12-3.72 2.58-4.96 1.66-1.44 3.98-2.13 6.15-1.72.02 1.48-.04 2.96-.04 4.44-.99-.32-2.15-.23-3.02.37-.63.41-1.11 1.04-1.36 1.75-.21.51-.15 1.07-.14 1.61.24 1.64 1.82 3.02 3.5 2.87 1.12-.01 2.19-.66 2.77-1.61.19-.33.4-.67.41-1.06.1-1.79.06-3.57.07-5.36.01-4.03-.01-8.05.02-12.07z', 'facebook': 'M9.101 23.691v-7.98H6.627v-3.667h2.474v-1.58c0-4.085 1.848-5.978 5.858-5.978.401 0 .955.042 1.468.103a8.68 8.68 0 0 1 1.141.195v3.325a8.623 8.623 0 0 0-.653-.036 26.805 26.805 0 0 0-.733-.009c-.707 0-1.259.096-1.675.309a1.686 1.686 0 0 0-.679.622c-.258.42-.374.995-.374 1.752v1.297h3.919l-.386 2.103-.287 1.564h-3.246v8.245C19.396 23.238 24 18.179 24 12.044c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.628 3.874 10.35 9.101 11.647Z'}
LOGO_BG = {"instagram": "url(#gIG{uid})", "youtubeshorts": "#ff0033", "tiktok": "#161616", "facebook": "#0866ff"}

def tile(kind, uid):
    bg = LOGO_BG[kind].replace("{uid}", uid)
    ig = (f'<defs><radialGradient id="gIG{uid}" cx=".3" cy="1.07" r="1.3"><stop offset="0" stop-color="#ffd776"/><stop offset=".25" stop-color="#f3a554"/>'
          f'<stop offset=".5" stop-color="#e1306c"/><stop offset=".8" stop-color="#9b36b7"/><stop offset="1" stop-color="#515ecf"/></radialGradient></defs>') if kind == "instagram" else ""
    tt = (f'<g transform="translate(15.8 16.2) scale(1.25)"><path d="{LOGOS[kind]}" fill="#25f4ee"/></g><g transform="translate(18.2 17.8) scale(1.25)"><path d="{LOGOS[kind]}" fill="#fe2c55"/></g>') if kind == "tiktok" else ""
    # The logo itself is never altered (no strike-through, no recolouring): brand guidelines of
    # Meta, Google and TikTok forbid modified marks. "Off" is a separate badge beside the tile.
    return (f'<svg class="tile" viewBox="0 0 72 72" aria-hidden="true">{ig}<g transform="translate(-2 -2)"><rect x="4" y="4" width="52" height="52" rx="14" fill="{bg}" stroke="#ffffff22" stroke-width="1.5"/>'
            f'<g transform="scale(.9286)">{tt}<g transform="translate(17 17) scale(1.25)"><path d="{LOGOS[kind]}" fill="#fff"/></g></g></g>'
            f'<circle cx="61" cy="61" r="10" fill="#ff4f2e" stroke="#000" stroke-width="2"/><path d="M56 61h10" stroke="#fff" stroke-width="3" stroke-linecap="round"/></svg>')

FLOAT = [("instagram", "9%", "18%", -8, -1), ("tiktok", "11%", "62%", 6, -1),
         ("youtubeshorts", "85%", "20%", 8, 1), ("facebook", "83%", "64%", -6, 1)]

def shot(name, alt):
    return (f'<img src="/assets/shots/{name}-405.webp" srcset="/assets/shots/{name}-405.webp 405w, /assets/shots/{name}.webp 810w" '
            f'sizes="(max-width:720px) 60vw, 290px" alt="{alt}" width="810" height="1800" loading="lazy" decoding="async">')

def _dev(cls, inner, tabs="", extra=""):
    return f'<div class="dev {cls}"{extra}><div class="notch"></div><div class="scr">{inner}{tabs}</div></div>'

def _tabs(gone=None, n=5):
    return '<div class="sx-tabs">' + "".join(f'<i class="{"gone" if i == gone else ""}"></i>' for i in range(n)) + '</div>'

def scr_chat():
    chats = "".join('<div class="sx-chat"><i></i><span><div class="sx-line"></div><div class="sx-line s"></div></span></div>' for _ in range(6))
    return '<div class="sx-h">Messages<span>✎</span></div><div class="sx-st"><i></i><i></i><i></i><i></i></div>' + chats

def scr_home():
    return ('<div class="sx-h">Reelquit<span style="font-size:.7em;background:#222;border-radius:99px;padding:3px 9px">On</span></div>'
            '<div class="sx-big"><span style="color:#8d8c85">Reels blocked today</span><b>41</b></div>'
            '<div class="sx-card">Instagram Reels<i class="sx-tog"></i></div><div class="sx-card">YouTube Shorts<i class="sx-tog"></i></div>'
            '<div class="sx-card">TikTok For You<i class="sx-tog"></i></div><div class="sx-card">Scroll time: 12 min left</div>')

def scr_video():
    return ('<div class="sx-h">Home<span>⌕</span></div><div class="sx-vid"></div><div class="sx-line"></div><div class="sx-line s"></div>'
            '<div class="sx-vid b"></div><div class="sx-line"></div><div class="sx-line s"></div><div class="sx-vid c"></div>')

def scr_feed(kind):
    top = '<div class="sx-st"><i></i><i></i><i></i><i></i></div>'
    p = '<div class="sx-post"></div><div class="sx-line"></div><div class="sx-line s"></div>'
    pb = '<div class="sx-post b"></div><div class="sx-line"></div>'
    if kind == "video":
        return scr_video()
    return top + p + pb

def ring(pos):
    left, top, width = (*pos, 30)[:3]
    return (f'<svg class="ring" style="left:{left}%;top:{top}%;bottom:auto;width:{width}%;height:7%;transform:translate(-50%,-50%) rotate(-4deg)" viewBox="0 0 100 30" preserveAspectRatio="none">'
            '<path d="M8 18C10 5 80 2 92 12 99 20 70 29 40 28 15 27 2 20 12 8"/></svg>')

REMOVES = [  # word, colour (g = gradient), screenshot, alt, ring (left %, top %)
    ("Reels", "g", "ig-reels-off-3", "Instagram on Android with Reelquit on: a “Reels blocked” note at the top of the feed", (50, 8.9, 46)),
    ("Shorts", "#ff3b3b", "yt-shorts-off-3", "YouTube on Android with Reelquit on: a “Shorts blocked” note at the top of the search results", (50, 8.9, 46)),
    ("For You", "#14e0d8", "tt-following-2", "TikTok on Android with Reelquit on: it opens on Following instead of For You", (75, 6.4)),
]

IDEAS = [  # what ~2h21m a day back could be (worked out, not testimonials)
    ("About 20 books a year, at 40 pages an hour.", "~860 hours a year"),
    ("A 5 km run every day, with an hour to spare.", "2h 21m a day"),
    ("A weekly call home that never gets skipped.", "Sundays, back"),
    ("A new language to conversation level in about a year.", "~860 hours"),
    ("Sleep that starts before midnight.", "Sleep Mode on"),
    ("Dinner without a phone face-up on the table.", "Every night"),
    ("Finishing the side project instead of watching others finish theirs.", "Your call"),
]

def body(plans_html, faq):
    fl = "".join(f'<span class="fl" style="left:{x};top:{y};--r:{r}deg;--dx:{d*260};animation-delay:-{i*0.8}s">{tile(k, "f"+str(i))}</span>'
                 for i, (k, x, y, r, d) in enumerate(FLOAT))
    more = "".join(f'<span style="transition-delay:{i*.12}s">{tile(k, "m"+str(i))}</span>' for i, k in enumerate(["instagram", "youtubeshorts", "tiktok", "facebook"]))
    rem_phones = "".join(
        _dev("shot", shot(s, alt) + ring(pos), extra=f' data-i="{i}" data-s="{"in" if i == 0 else "next"}"')
        for i, (w, c, s, alt, pos) in enumerate(REMOVES))
    rem_words = "|".join(f"{w}~{c}" for w, c, *_ in REMOVES)
    keep = ["Messages", "Stories", "Search", "Posting", "Friends' posts", "Group chats", "Subscriptions", "Comments", "Notifications", "Profiles"]
    where = ["Instagram", "YouTube", "Facebook", "TikTok", "Android 8+", "iPhone later"]
    lane = lambda xs: "".join(f"<span>{x}</span>" for x in xs * 2)
    quotes = "".join(f'<div class="q">“{t}”<b>{s}</b></div>' for t, s in IDEAS)
    words = ("The average person spends 2 h 21 min a day on social media. That is |36 full days| a year. Do you want them back?")
    lit = ""
    for part in words.split("|"):
        if part.startswith("36"):
            lit += ('<span class="hl wd">36 full days<svg class="ul" viewBox="0 0 200 12" preserveAspectRatio="none">'
                    '<path d="M2 8C50 2 120 3 198 7"/></svg></span> ')
        else:
            lit += "".join(f'<span class="wd">{w}</span> ' for w in part.split())
    return f'''
<section class="hx" data-hero>
<div class="floaters" aria-hidden="true">{fl}</div>
<div>
<h1 class="h-dis">Keep the chats.<br><span class="grad2">Lose the scroll.</span></h1>
<div class="ctas">{_get()}</div>
<div class="facts"><span><b>€29.99</b>a year</span><span><b>0</b>accounts needed</span><span><b>4</b>apps covered</span></div>
<p class="explore">Scroll to explore <span>↓</span></p>
</div>
</section>

<section class="fan" data-sticky="fan" aria-label="Reelquit on three screens">
<div class="stick"><div class="row">
{_dev("l shot", shot("ig-reels-off-3", "Instagram with the Reels tab blocked by Reelquit"))}
{_dev("c shot", shot("tt-following-2", "TikTok on Android with Reelquit on: it opens on Following instead of For You"))}
{_dev("r shot", shot("yt-shorts-off-3", "YouTube with Shorts turned off by Reelquit"))}
</div>
<svg class="arc" viewBox="0 0 1200 260" aria-hidden="true"><path id="arcp" d="M60 220 Q600 40 1140 220" fill="none"/><text text-anchor="middle"><textPath href="#arcp" startOffset="50%">Stop the scroll</textPath></text></svg>
<h2 class="vh">Stop the scroll</h2>
</div></section>

<section class="rem" id="features" data-sticky="rem" data-words="{rem_words}" aria-labelledby="rem-h">
<div class="stick">
<h2 class="h-dis" id="rem-h">Reelquit removes <span class="w">Reels</span></h2>
<div class="stage">{rem_phones}</div>
</div></section>

<section class="more" data-reveal>
<h2 class="h-dis">One switch for every feed</h2>
<div class="grid" aria-hidden="true">{more}</div>
<p class="sub">Instagram, YouTube, TikTok and Facebook. Minus the endless part.</p>
</section>


<section class="inside" aria-labelledby="in-h"><div class="wrap">
<h2 class="h-dis" id="in-h">Inside Reelquit</h2>
<p class="sub">Real screens from the app on Android.</p>
<div class="irow">
<figure>{_dev("shot", shot("rq-limits-3", "Reelquit Limits: daily Reels allowance set to No Reels, Lower slowly, app limits"))}<figcaption><b>Limits</b>No Reels, or a few minutes a day you start yourself.</figcaption></figure>
<figure>{_dev("shot", shot("rq-focus-3", "Reelquit Focus: a 30 minute focus session ready to start"))}<figcaption><b>Focus</b>Block the apps you pick for 15 to 60 minutes.</figcaption></figure>
<figure>{_dev("shot", shot("rq-stats-3", "Reelquit Stats: Reels attempts blocked today, time saved, streak"))}<figcaption><b>Stats</b>Reels blocked and time saved.</figcaption></figure>
<figure>{_dev("shot", shot("rq-profile-3", "Reelquit Profile: days within limit this week and milestones"))}<figcaption><b>Profile</b>Days within your limit and milestones.</figcaption></figure>
</div></div></section>

<section class="mq" aria-labelledby="mq-h">
<h2 id="mq-h">Everything you actually opened the app for<br>keeps working.</h2>
<div class="lane"><div class="run">{lane(keep)}</div></div>
<div class="lane b"><div class="run">{lane(where)}</div></div>
</section>

<section class="lit" data-sticky="lit" aria-label="How much time the feed takes">
<div class="stick"><div>
<p class="big">{lit}</p>
<div class="bar"><i></i></div>
<p class="src">Based on GWI data in DataReportal's Digital 2025 report. <a href="/calculator/">See your own number.</a></p>
</div></div></section>


<section class="blk facts2" aria-labelledby="bk-h"><div class="wrap">
<div class="section-head"><h2 class="d2" id="bk-h">What Reelquit blocks, and what keeps working</h2>
<p class="lead">Reelquit is an Android app that blocks the endless short-video feeds inside Instagram, YouTube, TikTok and Facebook. The rest of each app keeps working.</p></div>
<table class="bw"><caption class="vh">What Reelquit blocks and what keeps working in each app</caption>
<thead><tr><th scope="col">App</th><th scope="col">Blocked</th><th scope="col">Keeps working</th></tr></thead><tbody>
<tr><th scope="row">Instagram</th><td data-label="Blocked" class="no">Reels, Explore</td><td data-label="Keeps working">Messages, stories, posts from people you follow, search, posting</td></tr>
<tr><th scope="row">YouTube</th><td data-label="Blocked" class="no">Shorts</td><td data-label="Keeps working">Regular videos, subscriptions, search</td></tr>
<tr><th scope="row">TikTok</th><td data-label="Blocked" class="no">For You</td><td data-label="Keeps working">Following, messages, search, posting</td></tr>
<tr><th scope="row">Facebook</th><td data-label="Blocked" class="no">Reels</td><td data-label="Keeps working">Posts from friends, groups, search, posting</td></tr>
</tbody></table>
</div></section>

<section class="blk" aria-labelledby="how-h"><div class="wrap">
<div class="section-head"><h2 class="d2" id="how-h">Set it up once. Then just use your phone.</h2></div>
<ol class="steps">
<li><h3>Turn on protection</h3><p>Allow Reelquit's Accessibility service. It takes about a minute, and it is what lets Reelquit recognise the feed screens.</p></li>
<li><h3>Choose what goes</h3><p>Pick the apps to protect. Block the feed completely, or keep a few minutes of scroll time a day that you start yourself.</p></li>
<li><h3>Use your apps as usual</h3><p>Open Instagram to answer a friend. The chat opens. The Reels feed does not. A video a friend sends you still plays.</p></li>
</ol>
</div></section>

<section class="blk" aria-labelledby="priv-h"><div class="wrap">
<div class="section-head"><h2 class="d2" id="priv-h">It looks at screens, not at you.</h2></div>
<div class="pgrid">
<div><h3>On your phone, in memory</h3><p>Reelquit uses Android's Accessibility service only to recognise the feed screens in the apps you protect. The check happens on your phone.</p></div>
<div><h3>Never saved, never sent</h3><p>Your messages, passwords and photos are never stored or sent anywhere.</p></div>
<div><h3>No account</h3><p>No sign-up, no name, no email. Settings and stats stay on your phone.</p></div>
<div><h3>In plain words</h3><p>Every detail is in the <a href="/en/privacy/">Privacy Policy</a>.</p></div>
</div></div></section>

<section class="blk" id="calc" aria-labelledby="calc-h"><div class="wrap">
<div class="section-head"><h2 class="d2" id="calc-h">What does your scroll add up to?</h2></div>
{calc_widget(False, 45)}
</div></section>

<section class="blk" aria-labelledby="price-h"><div class="wrap">
<div class="section-head"><h2 class="d2" id="price-h">One plan. Every feature.</h2><p class="lead">€29.99 a year or €9.99 a month. Cancel anytime in Google Play.</p></div>
{plans_html}
</div></section>

<section class="blk" aria-labelledby="faq-h"><div class="wrap">
<div class="section-head"><h2 class="d2" id="faq-h">Questions</h2></div>
{faq_html(faq)}
</div></section>

<section class="end" data-reveal aria-labelledby="end-h">
<svg class="chalk" viewBox="0 0 300 200" aria-hidden="true">
<circle cx="150" cy="120" r="48"/>
<path d="M150 50v-26M100 70 84 52M200 70l16-18M80 120H52M220 120h28"/>
<path d="M10 170C60 120 110 150 150 140s100-40 140 10"/><path d="M10 190c70-30 150-20 280-8"/>
<path class="hatch" d="M118 110l20-20M126 126l34-34M140 138l32-32M160 140l18-18"/>
</svg>
<h2 class="h-dis" id="end-h">Less feed.<br><span class="grad2">More life.</span></h2>
<div class="ctas" style="display:flex;gap:12px;justify-content:center;flex-wrap:wrap">{_get()}</div>
<div class="carousel" aria-label="What 2 hours a day back could be">{quotes}</div>
</section>
'''

"""Reelquit home page body (dark, scroll-driven). See SCROLL-MAP.md for the step map.
All art here is drawn by us: no third-party logos."""
from lib import ic, NOTIFY, faq_html, calc_widget

# ---------- our own art tiles (no brand logos) ----------
TILES = {
    "reel":   ("#ff9a3d", "#ff3d7f", '<rect x="15" y="15" width="34" height="34" rx="9" fill="none" stroke="#fff" stroke-width="4"/><path d="M15 25h34M24 15l5 10M35 15l5 10" stroke="#fff" stroke-width="3.5"/><path d="M28 31v11l9-5.5z" fill="#fff"/>'),
    "short":  ("#ff4040", "#c80f2e", '<path d="M36 12 22 30h10l-4 22 15-21H33z" fill="#fff"/>'),
    "foryou": ("#14e0d8", "#ff2f74", '<path d="M38 14v22a8 8 0 1 1-6-7.7V14c2 5 6 7 10 7" fill="none" stroke="#fff" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>'),
    "loop":   ("#4d6bff", "#8f4dff", '<path d="M20 32a12 12 0 0 1 20-9l4-4v12H32l4-4a7 7 0 1 0 1.8 7" fill="none" stroke="#fff" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>'),
    "auto":   ("#ffd23d", "#ff8a1f", '<circle cx="32" cy="32" r="15" fill="none" stroke="#fff" stroke-width="4"/><path d="M28 25v14l11-7z" fill="#fff"/>'),
    "swipe":  ("#2a2a2a", "#555", '<rect x="21" y="11" width="22" height="42" rx="6" fill="none" stroke="#fff" stroke-width="4"/><path d="M32 40V22m-6 6 6-6 6 6" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'),
}

def tile(kind, uid):
    a, b, g = TILES[kind]
    return (f'<svg class="tile" viewBox="0 0 64 64" aria-hidden="true"><defs><linearGradient id="g{uid}" x1="0" y1="0" x2="1" y2="1">'
            f'<stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs>'
            f'<rect x="4" y="4" width="56" height="56" rx="16" fill="url(#g{uid})"/>{g}'
            f'<path d="M8 56 56 8" stroke="#000" stroke-width="9" stroke-linecap="round" opacity=".55"/>'
            f'<path d="M8 56 56 8" stroke="#ff4f2e" stroke-width="5" stroke-linecap="round"/></svg>')

FLOAT = [("reel", "9%", "14%", -8, -1), ("auto", "6%", "44%", 6, -1), ("loop", "12%", "72%", -4, -1),
         ("short", "86%", "15%", 8, 1), ("foryou", "88%", "45%", -6, 1), ("swipe", "83%", "73%", 5, 1)]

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

def ring(t, n=5):
    left = (t + .5) / n * 100
    return (f'<svg class="ring" style="left:{left:.0f}%;width:34%" viewBox="0 0 100 30" preserveAspectRatio="none">'
            '<path d="M8 18C10 5 80 2 92 12 99 20 70 29 40 28 15 27 2 20 12 8"/></svg>')

REMOVES = [  # word, css (colour or g=gradient), screen, which tab gets circled
    ("Reels", "g", "feed", 1),
    ("Shorts", "#ff3b3b", "video", 1),
    ("For You", "#14e0d8", "feed", 0),
    ("Facebook Reels", "#4d7bff", "feed", 2),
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
    more = "".join(f'<span style="transition-delay:{i*.12}s">{tile(k, "m"+str(i))}</span>' for i, k in enumerate(["reel", "short", "auto", "foryou", "loop", "swipe"]))
    rem_phones = "".join(
        _dev("", scr_feed(s) + _tabs(t) + ring(t), extra=f' data-i="{i}" data-s="{"in" if i == 0 else "next"}"')
        for i, (w, c, s, t) in enumerate(REMOVES))
    rem_words = "|".join(f"{w}~{c}" for w, c, _s, _t in REMOVES)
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
<div class="ctas"><a class="btn-w" href="{NOTIFY}">{ic("mail")}Get notified</a><span class="pill-o"><small>Coming soon</small><b>to Google Play</b></span></div>
<div class="facts"><span><b>7 days</b>free trial</span><span><b>0</b>accounts needed</span><span><b>4</b>apps covered</span></div>
<p class="explore">Scroll to explore <span>↓</span></p>
</div>
</section>

<section class="fan" data-sticky="fan" aria-label="Reelquit on three screens">
<div class="stick"><div class="row">
{_dev("l", scr_chat() + _tabs())}
{_dev("c", scr_home() + _tabs(None, 4))}
{_dev("r", scr_video() + _tabs(1))}
</div>
<svg class="arc" viewBox="0 0 1200 260" aria-hidden="true"><path id="arcp" d="M60 220 Q600 40 1140 220" fill="none"/><text text-anchor="middle"><textPath href="#arcp" startOffset="50%">Stop the scroll</textPath></text></svg>
<h2 class="vh">Stop the scroll</h2>
</div></section>

<section class="pix" data-sticky="pix" aria-label="The feed has an end now">
<div class="stick"><div class="card"><canvas width="320" height="180" data-pix></canvas><span class="mute">No sound needed</span></div></div>
</section>

<section class="rem" data-sticky="rem" data-words="{rem_words}" aria-labelledby="rem-h">
<div class="stick">
<h2 class="h-dis" id="rem-h">Reelquit removes <span class="w">Reels</span></h2>
<div class="stage">{rem_phones}</div>
</div></section>

<section class="more" data-reveal>
<h2 class="h-dis">And whatever they invent next</h2>
<div class="grid" aria-hidden="true">{more}</div>
<p class="sub">Your apps. Minus the endless part.</p>
</section>

<section class="feed" data-sticky="feed" aria-label="Your feed, your rules">
<div class="stick"><div class="card">
<div class="say"><span>Your <em>feed</em>,<br>your rules</span></div>
<div class="ph"><div class="reel"><div class="sw"></div><div class="side"><i></i><i></i><i></i></div></div>
<div class="clean"><div class="sx-st"><i></i><i></i><i></i><i></i></div><div class="sx-chat"><i></i><span><div class="sx-line"></div><div class="sx-line s"></div></span></div><div class="sx-post b" style="height:12em"></div><div class="sx-line"></div><div class="sx-line s"></div><div class="sx-chat"><i></i><span><div class="sx-line"></div></span></div></div></div>
<div class="togs"><div class="tg" data-k="1">Block Reels<i></i></div><div class="tg" data-k="2">Block Explore<i></i></div><div class="tg" data-k="3">Block suggested posts<i></i></div></div>
<div class="blob"></div>
</div></div></section>

<section class="mq" aria-labelledby="mq-h">
<h2 id="mq-h">Everything you actually opened the app for<br>keeps working.</h2>
<div class="lane"><div class="run">{lane(keep)}</div></div>
<div class="lane b"><div class="run">{lane(where)}</div></div>
</section>

<section class="flip" data-sticky="flip" aria-labelledby="flip-h">
<div class="stick">
<h2 class="h-dis" id="flip-h">Reelquit is coming<br><span class="grad2">to iPhone.</span></h2>
<p>Android first. The iPhone version is in the works, with the same blocking, scroll time and Sleep Mode.</p>
<div class="dev"><div class="back"><span class="cam"></span></div><div class="face"><div class="scr" style="inset:5px">{scr_home()}</div></div></div>
<span class="btn-soon">Coming soon</span>
</div></section>

<section class="lit" data-sticky="lit" aria-label="How much time the feed takes">
<div class="stick"><div>
<p class="big">{lit}</p>
<div class="bar"><i></i></div>
<p class="src">Based on GWI data in DataReportal's Digital 2025 report. <a href="/calculator/">See your own number.</a></p>
</div></div></section>

<section class="blk" id="features" aria-labelledby="calc-h"><div class="wrap">
<div class="section-head"><h2 class="d2" id="calc-h">What does your scroll add up to?</h2></div>
{calc_widget(False, 45)}
</div></section>

<section class="blk" aria-labelledby="price-h"><div class="wrap">
<div class="section-head"><h2 class="d2" id="price-h">One plan. Every feature.</h2><p class="lead">Start with 7 days free. Cancel in Google Play before the trial ends and you pay nothing.</p></div>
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
<div class="ctas" style="display:flex;gap:12px;justify-content:center;flex-wrap:wrap"><a class="btn-w" href="{NOTIFY}">{ic("mail")}Get notified</a><span class="pill-o"><small>Coming soon</small><b>to Google Play</b></span></div>
<div class="carousel" aria-label="What 2 hours a day back could be">{quotes}</div>
</section>
'''

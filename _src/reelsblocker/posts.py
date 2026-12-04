"""SEO posts added 2026-12-04 (branch seo-1): comparison, problem and how-to pages, EN first, DE for the top 2.
Same dict shape as guides.py ARTICLES, plus: lang, date, alts (lang -> path of the same page in another language),
shots (screenshots used on the page, also listed in the Article schema). Facts about SocialLite come only from its
own site and App Store listing, checked on SL_CHECKED; prices there are US reference prices and can change."""

SL_HOME = "https://sociallite.app/"
SL_PRICING = "https://sociallite.app/pricing"
SL_IOS = "https://apps.apple.com/us/app/socialliteapp/id6757661674"
SL_CHECKED = "4 December 2026"
SL_CHECKED_DE = "4. Dezember 2026"
YT0 = "https://9to5google.com/2026/04/15/youtube-shorts-turn-off-zero-minute-timer-setting/"
PB = "https://doi.org/10.1037/bul0000498"  # Psychological Bulletin review of 71 studies on short-form video use
DR = "https://datareportal.com/reports/digital-2025-global-overview-report"
DW = "https://support.google.com/android/answer/9346420"
FB_AA = "https://www.androidauthority.com/how-to-hide-all-reels-on-facebook-3288788"
NOTIFY = "mailto:support@reelsblocker.app?subject=Notify%20me"

SHOT_ALT = {
    "rq-apps": ("Reelquit home screen on Android: protection check all good, with Instagram, YouTube, TikTok and Facebook in the app list",
                "Reelquit-Startbildschirm auf Android: Schutzprüfung in Ordnung, mit Instagram, YouTube, TikTok und Facebook in der App-Liste"),
    "ig-reels-off": ("Instagram on Android with Reelquit on: the Reels tab is crossed out and a pill says Reels are off",
                     "Instagram auf Android mit Reelquit: Der Reels-Tab ist durchgestrichen, ein Hinweis zeigt, dass Reels aus sind"),
    "yt-shorts-off": ("YouTube on Android with Reelquit on: the Shorts tab is crossed out",
                      "YouTube auf Android mit Reelquit: Der Shorts-Tab ist durchgestrichen"),
    "rq-limits": ("Reelquit Limits screen: daily Reels allowance set to No Reels, with Lower slowly over 7 or 14 days",
                  "Reelquit-Limits: tägliches Reels-Kontingent auf „Keine Reels“, mit langsamem Senken über 7 oder 14 Tage"),
    "rq-stats": ("Reelquit Stats screen: Reels attempts blocked today, suggested posts hidden and time saved",
                 "Reelquit-Statistik: heute blockierte Reels-Versuche, ausgeblendete vorgeschlagene Beiträge und gesparte Zeit"),
    "tt-following": ("TikTok on Android with Reelquit on: it opens on Following instead of For You",
                     "TikTok auf Android mit Reelquit: Die App öffnet auf „Folge ich“ statt „Für dich“"),
    "rq-focus": ("Reelquit Focus screen: a focus session ready to start",
                 "Reelquit-Fokus: eine Fokus-Sitzung, bereit zum Start"),
}

SHOT_H = {"rq-apps": 1160}  # cropped below the plan line

SHOT_ALT_FS = {
    "ig-reels-off": ("Instagram sur Android avec Reelquit : l’onglet Reels est barré, les messages restent", "Instagram på Android med Reelquit: Reels-fliken är överstruken, meddelandena finns kvar"),
    "rq-limits": ("Écran Limites de Reelquit : zéro Reel par jour, avec baisse progressive sur 7 ou 14 jours", "Reelquits Gränser: inga Reels per dag, med gradvis sänkning över 7 eller 14 dagar"),
    "rq-stats": ("Écran Stats de Reelquit : Reels bloqués aujourd’hui, publications masquées, temps gagné", "Reelquits Statistik: blockerade Reels i dag, dolda inlägg och sparad tid"),
}

def fig(name, cap, lang="en"):
    alt = SHOT_ALT[name][0] if lang == "en" else SHOT_ALT[name][1] if lang == "de" else SHOT_ALT_FS[name][0 if lang == "fr" else 1]
    return (f'<figure class="shot"><img src="/assets/shots/{name}-2-405.webp" srcset="/assets/shots/{name}-2-405.webp 405w, '
            f'/assets/shots/{name}-2.webp 810w" sizes="(max-width:720px) 70vw, 260px" alt="{alt}" width="810" height="{SHOT_H.get(name, 1800)}" '
            f'loading="lazy" decoding="async"><figcaption>{cap}</figcaption></figure>')

def figs(*items, lang="en"):
    return '<div class="shots">' + "".join(fig(n, c, lang) for n, c in items) + "</div>"


# =============================================================== 1. SocialLite alternative (EN)
SL_EN_BODY = f"""
<p>SocialLite is one of the better-known apps for taking Reels and Shorts out of your phone. If you're looking at it, or already use it and want something else, this page puts it next to Reelquit. We make Reelquit, so read it with that in mind. Every fact about SocialLite below comes from <a href="{SL_HOME}" rel="noopener">its own website</a>, its <a href="{SL_PRICING}" rel="noopener">pricing page</a> or its <a href="{SL_IOS}" rel="noopener">App Store listing</a>, checked on {SL_CHECKED}.</p>

<h2 id="same">What both apps do</h2>
<p>Both apps solve the same problem in the same way. They don't block Instagram or YouTube as a whole. They remove the endless short-video feed and leave the parts you need. SocialLite's site says it keeps "DMs, Stories and search". Reelquit keeps messages, stories, search, posting and posts from people you follow.</p>
<p>Both also handle the video a friend sends you the same way. You can watch that one video. SocialLite's App Store listing says you "can't scroll to the next one". With Reelquit, a Reel or Short sent in a chat plays, and the feed behind it stays closed.</p>

<h2 id="table">Side by side</h2>
<div class="tablewrap"><table>
<thead><tr><th scope="col"></th><th scope="col">Reelquit</th><th scope="col">SocialLite</th></tr></thead>
<tbody>
<tr><th scope="row">Phones</th><td>Android 8.0 or later. iPhone planned.</td><td>iPhone and Android. A Chrome extension is listed as coming soon.</td></tr>
<tr><th scope="row">Apps it names</th><td>Instagram, YouTube, Facebook, TikTok</td><td>Instagram, YouTube, Snapchat</td></tr>
<tr><th scope="row">What it removes</th><td>Instagram Reels, Explore and suggested posts; YouTube Shorts; Facebook Reels; TikTok's For You</td><td>Instagram Reels, YouTube Shorts, Snapchat Spotlight. The App Store listing also names explore pages, live streams, shopping tabs and ads.</td></tr>
<tr><th scope="row">Messages and stories</th><td>Keep working</td><td>Keep working</td></tr>
<tr><th scope="row">Price</th><td>€9.99 a month or €29.99 a year</td><td>US reference price $9.99 a month or $29.99 a year</td></tr>
<tr><th scope="row">Free trial</th><td>Not promised; Google Play shows any offer before you pay</td><td>Depends on eligibility, plan, platform and region</td></tr>
<tr><th scope="row">Family or parent plan</th><td>No. It's a self-control app.</td><td>Family and Parent plans "where available"</td></tr>
<tr><th scope="row">Account</th><td>None needed</td><td>Not stated on the pages we checked</td></tr>
<tr><th scope="row">Available today</th><td>Not yet. Coming to Google Play.</td><td>Yes, App Store and Google Play</td></tr>
</tbody></table></div>
<p class="small">SocialLite facts checked on {SL_CHECKED}. Prices and features change, so check <a href="{SL_PRICING}" rel="noopener">SocialLite's pricing page</a> before you decide.</p>

<h2 id="differences">Where they differ</h2>
<h3>Phones</h3>
<p>This is the biggest difference. SocialLite runs on iPhone and Android. Reelquit is Android-only for now. If you have an iPhone, Reelquit can't help you yet.</p>
<h3>Apps covered</h3>
<p>SocialLite names Snapchat Spotlight. Reelquit doesn't cover Snapchat. Reelquit names Facebook Reels and TikTok's For You feed, which SocialLite's home page doesn't list by name. On Instagram, Reelquit also blocks Explore and the suggested posts mixed into your home feed, so the feed you see is the people you chose to follow.</p>
<h3>Ways to loosen or tighten it</h3>
<p>Reelquit has a few controls for people who don't want an all-or-nothing block:</p>
<ul>
<li><strong>Scroll time</strong>: up to 20 minutes a day per app that only starts when you press Start.</li>
<li><strong>Lower slowly</strong>: tapers that allowance to zero over 7 or 14 days.</li>
<li><strong>Hard Mode</strong>: a wait, from 30 seconds to until tomorrow, before you can loosen any setting.</li>
<li><strong>Sleep Mode and Focus</strong>: a nightly schedule and on-demand focus sessions.</li>
</ul>
<p>SocialLite's home page mentions time spent per app and controls for what is blocked. We haven't tested its settings in depth, so we won't compare them point by point.</p>
{figs(("ig-reels-off", "Instagram with Reelquit on: chats work, the Reels tab doesn't."), ("rq-limits", "Limits: no Reels, or a small daily allowance that tapers."))}
<h3>Price</h3>
<p>The list prices are almost the same: about 10 a month or 30 a year. SocialLite quotes US dollars as a reference, Reelquit charges in euros. Google Play and the App Store show the final price in your currency before you pay.</p>

<h2 id="pick-sociallite">When SocialLite is the better choice</h2>
<ul>
<li>You have an iPhone.</li>
<li>Snapchat Spotlight is your main problem.</li>
<li>You want something you can install today. Reelquit isn't on Google Play yet.</li>
<li>You need a family or parent plan.</li>
</ul>

<h2 id="pick-reelquit">When Reelquit is the better choice</h2>
<ul>
<li>You're on Android and lose time to Facebook Reels or TikTok's For You as well as Instagram and YouTube.</li>
<li>You want Explore and suggested posts gone too, not only the Reels tab.</li>
<li>You'd rather taper down than quit at once, or you want a wait before you can undo your own settings.</li>
<li>You don't want an account. Reelquit has no sign-up, and messages, passwords and photos are never saved or sent.</li>
</ul>

<h2 id="free">Try the free options first</h2>
<p>Neither app is free. Before you pay for either, check what the apps themselves now offer:</p>
<ul>
<li><strong>YouTube</strong> lets you set the Shorts feed limit to 0 minutes. It takes Shorts off the home page but not out of Subscriptions. Our <a href="/guides/turn-off-youtube-shorts-android/">YouTube Shorts guide</a> shows where.</li>
<li><strong>Instagram</strong> has a Following feed and can snooze suggested posts. Neither removes Reels. See <a href="/guides/block-instagram-reels-android/">how to block Instagram Reels on Android</a>.</li>
<li><strong>Android's Digital Wellbeing</strong> can pause a whole app after a time limit. That also cuts off your messages, which is why many people end up with a feed blocker. <a href="/guides/screen-time-limits-vs-blocking/">Limits vs. blocking</a> explains the trade-off.</li>
</ul>

<h2 id="method">How we compared</h2>
<p>We read SocialLite's <a href="{SL_HOME}" rel="noopener">home page</a>, <a href="{SL_PRICING}" rel="noopener">pricing page</a> and <a href="{SL_IOS}" rel="noopener">App Store listing</a> on {SL_CHECKED} and only used what they state. Where they don't say something, the table says so. Reelquit facts are from our own app. SocialLite is a product of Sociallite LLC and is not affiliated with Reelquit or Veyro. If anything here is out of date, <a href="/contact/">tell us</a> and we'll correct it.</p>
"""

SL_EN = {
    "lang": "en", "date": "2026-12-04",
    "path": "/guides/sociallite-alternative-android/",
    "title": "SocialLite alternative for Android: Reelquit vs SocialLite",
    "short": "SocialLite alternative",
    "desc": "Reelquit and SocialLite both remove Reels and Shorts and keep your DMs. A fair comparison of apps covered, phones, price and plans, using each app's own facts.",
    "mins": 5,
    "answer": "SocialLite and Reelquit both remove short-video feeds and keep your messages. SocialLite is available now on iPhone and Android, covers Snapchat Spotlight, and lists a US reference price of $9.99 a month or $29.99 a year. Reelquit is Android-only, covers Instagram (Reels, Explore, suggested posts), YouTube Shorts, Facebook Reels and TikTok's For You, needs no account, and costs €29.99 a year or €9.99 a month, cancel anytime in Google Play. It isn't on Google Play yet.",
    "body": SL_EN_BODY,
    "shots": ["ig-reels-off", "rq-limits"],
    "alts": {"de": "/de/ratgeber/sociallite-alternative/"},
    "faq": [
        ("Is Reelquit the same as SocialLite?", "No. They are separate apps from separate companies that solve the same problem: removing Reels and Shorts while keeping messages. Reelquit is made by Veyro and has no connection to Sociallite LLC."),
        ("Is there a free SocialLite alternative?", "Not one that removes only the feed reliably. YouTube's 0-minute Shorts limit is free and helps with Shorts on the home page. Android's Digital Wellbeing timers are free but pause the whole app, messages included."),
        ("Does Reelquit work on iPhone?", "Not yet. Reelquit runs on Android 8.0 or later. An iPhone version is planned. On iPhone today, SocialLite is one of the apps that does this job."),
        ("Does Reelquit block Snapchat Spotlight?", "No. Reelquit covers Instagram, YouTube, Facebook and TikTok."),
        ("Can I move my settings from SocialLite to Reelquit?", "There's nothing to move. Install Reelquit, allow its Accessibility service, pick the apps to protect and set your limits. It takes a couple of minutes. Cancel the old subscription in your app store, since uninstalling doesn't cancel it."),
    ],
}

# =============================================================== 1b. SocialLite-Alternative (DE)
SL_DE_BODY = f"""
<p>SocialLite ist eine der bekannteren Apps, um Reels und Shorts vom Handy zu bekommen. Wenn du sie gerade anschaust oder schon nutzt und etwas anderes suchst, stellt diese Seite sie neben Reelquit. Reelquit ist unsere App, das solltest du beim Lesen wissen. Alle Angaben zu SocialLite stammen von <a href="{SL_HOME}" rel="noopener">der eigenen Website</a>, der <a href="{SL_PRICING}" rel="noopener">Preisseite</a> und dem <a href="{SL_IOS}" rel="noopener">App-Store-Eintrag</a>, geprüft am {SL_CHECKED_DE}.</p>

<h2 id="gleich">Was beide Apps machen</h2>
<p>Beide lösen dasselbe Problem auf dieselbe Art. Sie sperren nicht Instagram oder YouTube als Ganzes, sondern nur den endlosen Kurzvideo-Feed. SocialLite schreibt, dass „DMs, Stories and search“ erhalten bleiben. Bei Reelquit funktionieren Nachrichten, Storys, Suche, Posten und Beiträge von Leuten, denen du folgst.</p>
<p>Auch ein Video, das dir jemand schickt, behandeln beide gleich: Dieses eine Video kannst du ansehen. Laut App-Store-Eintrag kannst du bei SocialLite danach nicht zum nächsten weiterwischen. Bei Reelquit läuft ein Reel oder Short aus dem Chat, der Feed dahinter bleibt zu.</p>

<h2 id="tabelle">Im direkten Vergleich</h2>
<div class="tablewrap"><table>
<thead><tr><th scope="col"></th><th scope="col">Reelquit</th><th scope="col">SocialLite</th></tr></thead>
<tbody>
<tr><th scope="row">Handys</th><td>Android 8.0 oder neuer. iPhone geplant.</td><td>iPhone und Android. Eine Chrome-Erweiterung ist als „coming soon“ angekündigt.</td></tr>
<tr><th scope="row">Genannte Apps</th><td>Instagram, YouTube, Facebook, TikTok</td><td>Instagram, YouTube, Snapchat</td></tr>
<tr><th scope="row">Was wegfällt</th><td>Instagram Reels, Entdecken und vorgeschlagene Beiträge; YouTube Shorts; Facebook Reels; „Für dich“ bei TikTok</td><td>Instagram Reels, YouTube Shorts, Snapchat Spotlight. Der App-Store-Eintrag nennt außerdem Explore-Seiten, Livestreams, Shopping-Tabs und Werbung.</td></tr>
<tr><th scope="row">Nachrichten und Storys</th><td>Funktionieren weiter</td><td>Funktionieren weiter</td></tr>
<tr><th scope="row">Preis</th><td>9,99 € im Monat oder 29,99 € im Jahr</td><td>US-Referenzpreis 9,99 $ im Monat oder 29,99 $ im Jahr</td></tr>
<tr><th scope="row">Kostenlos testen</th><td>Nicht zugesagt; Google Play zeigt vor dem Kauf, ob es ein Angebot gibt</td><td>Je nach Berechtigung, Abo, Plattform und Region</td></tr>
<tr><th scope="row">Familien- oder Eltern-Abo</th><td>Nein, Reelquit ist eine App zur Selbstkontrolle.</td><td>Family- und Parent-Abos „where available“</td></tr>
<tr><th scope="row">Konto</th><td>Nicht nötig</td><td>Auf den geprüften Seiten nicht angegeben</td></tr>
<tr><th scope="row">Heute erhältlich</th><td>Noch nicht. Kommt bald zu Google Play.</td><td>Ja, im App Store und bei Google Play</td></tr>
</tbody></table></div>
<p class="small">Angaben zu SocialLite geprüft am {SL_CHECKED_DE}. Preise und Funktionen ändern sich, schau vor deiner Entscheidung auf <a href="{SL_PRICING}" rel="noopener">SocialLites Preisseite</a>.</p>

<h2 id="unterschiede">Wo sie sich unterscheiden</h2>
<h3>Handys</h3>
<p>Das ist der größte Unterschied. SocialLite läuft auf iPhone und Android, Reelquit vorerst nur auf Android. Mit einem iPhone hilft dir Reelquit noch nicht.</p>
<h3>Abgedeckte Apps</h3>
<p>SocialLite nennt Snapchat Spotlight, Reelquit deckt Snapchat nicht ab. Reelquit nennt dafür Facebook Reels und „Für dich“ bei TikTok, die auf SocialLites Startseite nicht namentlich auftauchen. Bei Instagram blockiert Reelquit zusätzlich Entdecken und die vorgeschlagenen Beiträge im Home-Feed. Übrig bleiben die Leute, denen du selbst folgst.</p>
<h3>Lockern oder verschärfen</h3>
<p>Reelquit hat ein paar Regler für alle, die nicht alles oder nichts wollen:</p>
<ul>
<li><strong>Scroll-Zeit</strong>: bis zu 20 Minuten am Tag pro App, die erst laufen, wenn du auf Start tippst.</li>
<li><strong>Langsam senken</strong>: bringt dieses Kontingent über 7 oder 14 Tage auf null.</li>
<li><strong>Hard Mode</strong>: eine Wartezeit von 30 Sekunden bis „morgen“, bevor du Einstellungen lockern kannst.</li>
<li><strong>Schlafmodus und Fokus</strong>: ein fester Zeitplan für die Nacht und Fokus-Sitzungen auf Knopfdruck.</li>
</ul>
<p>SocialLites Startseite erwähnt die Zeit pro App und Einstellungen dazu, was gesperrt wird. Wir haben die Einstellungen nicht im Detail getestet und vergleichen sie deshalb nicht Punkt für Punkt.</p>
{figs(("ig-reels-off", "Instagram mit Reelquit: Chats gehen, der Reels-Tab nicht."), ("rq-limits", "Limits: keine Reels oder ein kleines Tageskontingent, das langsam sinkt."), lang="de")}
<h3>Preis</h3>
<p>Die Listenpreise sind fast gleich: etwa 10 im Monat oder 30 im Jahr. SocialLite nennt US-Dollar als Referenz, Reelquit rechnet in Euro ab. Google Play und der App Store zeigen dir vor dem Kauf den Endpreis in deiner Währung.</p>

<h2 id="sociallite">Wann SocialLite besser passt</h2>
<ul>
<li>Du hast ein iPhone.</li>
<li>Dein Hauptproblem ist Snapchat Spotlight.</li>
<li>Du willst heute etwas installieren. Reelquit ist noch nicht bei Google Play.</li>
<li>Du brauchst ein Familien- oder Eltern-Abo.</li>
</ul>

<h2 id="reelquit">Wann Reelquit besser passt</h2>
<ul>
<li>Du hast Android und verlierst Zeit auch an Facebook Reels oder „Für dich“ bei TikTok, nicht nur an Instagram und YouTube.</li>
<li>Du willst auch Entdecken und vorgeschlagene Beiträge loswerden, nicht nur den Reels-Tab.</li>
<li>Du willst lieber langsam runterfahren als sofort aufhören, oder eine Wartezeit, bevor du deine eigenen Regeln aufweichen kannst.</li>
<li>Du willst kein Konto. Reelquit hat keine Anmeldung, Nachrichten, Passwörter und Fotos werden nie gespeichert oder gesendet.</li>
</ul>

<h2 id="gratis">Erst die Gratis-Optionen testen</h2>
<p>Beide Apps kosten Geld. Schau vorher, was die Apps selbst inzwischen können:</p>
<ul>
<li><strong>YouTube</strong> lässt dich das Shorts-Feed-Limit auf 0 Minuten stellen (Profilbild › Einstellungen › Zeitmanagement). Shorts verschwinden dann von der Startseite, aber nicht aus den Abos.</li>
<li><strong>Instagram</strong> hat einen „Gefolgt“-Feed und kann vorgeschlagene Beiträge pausieren. Reels entfernt beides nicht.</li>
<li><strong>Android Digital Wellbeing</strong> pausiert eine ganze App nach einem Zeitlimit. Dann sind auch deine Nachrichten weg, deshalb landen viele am Ende bei einem Feed-Blocker. Mehr dazu in unserem Ratgeber zur <a href="/de/ratgeber/reels-sucht/">Reels-Sucht</a>.</li>
</ul>

<h2 id="methode">So haben wir verglichen</h2>
<p>Wir haben SocialLites <a href="{SL_HOME}" rel="noopener">Startseite</a>, <a href="{SL_PRICING}" rel="noopener">Preisseite</a> und den <a href="{SL_IOS}" rel="noopener">App-Store-Eintrag</a> am {SL_CHECKED_DE} gelesen und nur verwendet, was dort steht. Wo nichts steht, sagt die Tabelle das. Angaben zu Reelquit stammen aus unserer eigenen App. SocialLite ist ein Produkt der Sociallite LLC und hat nichts mit Reelquit oder Veyro zu tun. Ist etwas veraltet? <a href="mailto:support@reelsblocker.app">Schreib uns</a>, wir korrigieren es.</p>
"""

SL_DE = {
    "lang": "de", "date": "2026-12-04",
    "path": "/de/ratgeber/sociallite-alternative/",
    "title": "SocialLite-Alternative für Android: Reelquit im Vergleich",
    "short": "SocialLite-Alternative",
    "desc": "Reelquit und SocialLite entfernen beide Reels und Shorts und lassen deine DMs in Ruhe. Ein fairer Vergleich: Apps, Handys, Preis und Abos.",
    "mins": 5,
    "answer": "SocialLite und Reelquit entfernen beide Kurzvideo-Feeds und lassen deine Nachrichten in Ruhe. SocialLite gibt es schon für iPhone und Android, es deckt Snapchat Spotlight ab und nennt als US-Referenzpreis 9,99 $ im Monat oder 29,99 $ im Jahr. Reelquit läuft nur auf Android, deckt Instagram (Reels, Entdecken, vorgeschlagene Beiträge), YouTube Shorts, Facebook Reels und „Für dich“ bei TikTok ab, braucht kein Konto und kostet 29,99 € im Jahr oder 9,99 € im Monat, jederzeit in Google Play kündbar. Es ist noch nicht bei Google Play.",
    "body": SL_DE_BODY,
    "shots": ["ig-reels-off", "rq-limits"],
    "alts": {"en": "/guides/sociallite-alternative-android/"},
    "faq": [
        ("Ist Reelquit dasselbe wie SocialLite?", "Nein. Es sind zwei Apps von zwei Firmen, die dasselbe Problem lösen: Reels und Shorts weg, Nachrichten bleiben. Reelquit kommt von Veyro und hat keine Verbindung zur Sociallite LLC."),
        ("Gibt es eine kostenlose SocialLite-Alternative?", "Keine, die zuverlässig nur den Feed entfernt. YouTubes 0-Minuten-Limit für Shorts ist gratis und hilft gegen Shorts auf der Startseite. Die Timer von Digital Wellbeing sind gratis, pausieren aber die ganze App samt Nachrichten."),
        ("Läuft Reelquit auf dem iPhone?", "Noch nicht. Reelquit läuft auf Android 8.0 oder neuer, eine iPhone-Version ist geplant. Auf dem iPhone ist SocialLite heute eine der Apps, die diesen Job machen."),
        ("Blockiert Reelquit Snapchat Spotlight?", "Nein. Reelquit deckt Instagram, YouTube, Facebook und TikTok ab."),
        ("Kann ich meine Einstellungen von SocialLite übernehmen?", "Es gibt nichts zu übernehmen. Reelquit installieren, Bedienungshilfe erlauben, Apps auswählen, Limits setzen: Das dauert ein paar Minuten. Kündige das alte Abo im App Store oder bei Google Play, denn Deinstallieren kündigt nicht."),
    ],
}

# =============================================================== 2. Reels addiction (EN)
ADD_EN_BODY = f"""
<p>You open Instagram to answer one message. Forty minutes later you're still watching Reels, and you couldn't say what any of them were about. If that sounds familiar, it doesn't mean you lack willpower. Short-video feeds are built to be hard to stop. In our experience the fix that lasts is changing what the app shows you, because trying harder tends to last about a week.</p>

<h2 id="real">Is Reels addiction real?</h2>
<p>"Reels addiction" isn't a medical diagnosis. Doctors don't diagnose it the way they diagnose gambling disorder. But plenty of people use the phrase for something real: they watch more than they want to, feel worse afterwards and find it hard to cut down.</p>
<p>The research backs up the worry, with caveats. A review of 71 studies with 98,299 participants, published in <a href="{PB}" rel="noopener">Psychological Bulletin</a> in 2025, found that heavier short-form video use went with poorer attention and weaker inhibitory control (the ability to stop yourself). It also found small links with anxiety, depression, stress and poorer sleep. Studies that measured compulsive use found stronger links than studies that measured time alone.</p>
<p>Most of those studies were snapshots, so they can't prove the videos cause the problems. People who are already stressed may scroll more. What they do show is that compulsive scrolling and feeling worse tend to go together.</p>

<h2 id="why">Why one more Reel turns into an hour</h2>
<ul>
<li><strong>There's no end.</strong> A magazine runs out of pages. A feed doesn't, so there is never a natural place to stop.</li>
<li><strong>The next clip is already playing.</strong> You don't choose to watch the next video. You'd have to choose to stop, which is harder.</li>
<li><strong>The rewards are unpredictable.</strong> Most clips are fine, some are great. Not knowing which one is next keeps you swiping, the same pull a slot machine uses.</li>
<li><strong>Each clip is short.</strong> "Just one more" costs 20 seconds, so it never feels like a decision. Two hundred of them is an hour.</li>
<li><strong>The feed learns you.</strong> The more you watch, the better it gets at picking what keeps you there.</li>
<li><strong>It sits next to things you need.</strong> Your messages are one tap away from Reels. Every time you reply to a friend, you walk past the feed.</li>
</ul>

<h2 id="signs">Signs it's more than a habit</h2>
<p>There's no official test. These questions are a reasonable self-check:</p>
<ul>
<li>Do you often watch much longer than you meant to?</li>
<li>Have you tried to cut down and gone back within days?</li>
<li>Do you reach for the feed automatically when you're bored, anxious or avoiding something?</li>
<li>Is it eating into sleep, work, study or time with people?</li>
<li>Do you feel flat or irritable after a long session?</li>
</ul>
<p>If you answer yes to several, the feed has more control than you'd like. That's common and fixable.</p>

<h2 id="measure">Step 1: Get your real number</h2>
<p>Open <strong>Settings › Digital Wellbeing &amp; parental controls</strong> on Android and look at the past week for Instagram, YouTube, TikTok and Facebook (<a href="{DW}" rel="noopener">Google's help page</a> shows where). Then put it into our <a href="/calculator/">screen-time calculator</a>. For context, GWI data in <a href="{DR}" rel="noopener">DataReportal's Digital 2025 report</a> puts the typical internet user at 2 hours 21 minutes of social media a day. Not all of that is short video, but a lot of it is.</p>

<h2 id="remove">Step 2: Remove the feed, keep the people</h2>
<p>Most people who try to quit delete the app, last a week, and reinstall it because their friends are there. Blocking the whole app fails for the same reason: you need it for messages.</p>
<p>What works better is taking away the feed only. Some apps now help a little. YouTube lets you set the Shorts feed limit to 0 minutes (<a href="/guides/turn-off-youtube-shorts-android/">here's how</a>). Instagram and Facebook have no off switch for Reels. On Android, Reelquit blocks Instagram Reels, Explore and suggested posts, YouTube Shorts, Facebook Reels and TikTok's For You, while messages, stories and posts from people you follow keep working.</p>
{figs(("rq-limits", "Set Reels to zero, or allow a few minutes a day that taper off."), ("rq-stats", "Stats count the times the feed was blocked and the time you got back."))}

<h2 id="night">Step 3: Protect the night</h2>
<p>Late evening is when the pull is strongest and willpower is lowest. Charge your phone outside the bedroom if you can. If not, schedule it: Android's Bedtime mode turns the screen grey and quiet, and Reelquit's Sleep Mode closes short-video feeds every night, for example from 11 PM to 7 AM.</p>

<h2 id="replace">Step 4: Decide what replaces it</h2>
<p>Scrolling fills gaps: the commute, the queue, the five minutes before a meeting. If you remove it and leave the gap empty, you'll drift back. Pick something small and specific for each gap. A podcast for the commute. A book on your phone for the queue. A walk after lunch. It doesn't have to be productive, as long as you picked it rather than the algorithm.</p>

<h2 id="taper">Step 5: Taper if quitting at once is too much</h2>
<p>Going from two hours to zero overnight works for some people. Others rebound. If you're one of them, keep a small daily allowance and lower it over a week or two. In Reelquit, Scroll time gives you up to 20 minutes a day that only start when you press Start, and Lower slowly brings it down to zero over 7 or 14 days.</p>

<h2 id="help">When to get help</h2>
<p>If scrolling is tied to low mood, anxiety or sleep problems that don't improve when you cut back, talk to a doctor or a mental-health professional. An app can remove a trigger. It can't treat what's underneath. This page is general information, not medical advice.</p>
"""

ADD_EN = {
    "lang": "en", "date": "2026-12-04",
    "path": "/guides/reels-addiction/",
    "title": "Reels addiction: why you can't stop scrolling, and what helps",
    "short": "Reels addiction",
    "desc": "Why short-video feeds are so hard to put down, what a 2025 review of 71 studies found, and five practical steps to stop scrolling Reels and Shorts.",
    "mins": 7,
    "answer": "\"Reels addiction\" isn't a medical diagnosis, but the pull is real. Short-video feeds never end, play the next clip on their own and learn what keeps you watching. A 2025 review of 71 studies in Psychological Bulletin linked heavier short-video use with poorer attention and self-control and small increases in anxiety, stress and sleep problems, though most studies can't prove cause. What helps most is removing the feed itself while keeping your messages, protecting the night, and filling the gaps you used to scroll in.",
    "body": ADD_EN_BODY,
    "shots": ["rq-limits", "rq-stats"],
    "alts": {"de": "/de/ratgeber/reels-sucht/"},
    "faq": [
        ("Is Reels addiction a real addiction?", "It isn't an official diagnosis. Researchers usually call it problematic or compulsive short-video use. The experience is real: watching much more than you intend and finding it hard to cut down."),
        ("How long does it take to break the habit?", "Most people find the first few days hardest, when the reflex to open the feed is strongest. After a week or two, the urge usually fades if the feed isn't there to reward it."),
        ("Is deleting Instagram the best way to stop?", "It works for some people, but many reinstall it within days because their friends and messages are there. Removing only the feed keeps the useful part of the app and takes away the part that eats time."),
        ("Are Reels bad for your brain?", "A 2025 review of 71 studies found heavier short-video use linked with poorer attention and inhibitory control. Most of the studies were cross-sectional, so they show a link, not proof that Reels cause it."),
        ("Can I keep watching a few Reels?", "Yes. If a full block feels too strict, give yourself a small daily allowance that only starts when you choose, and lower it over time."),
    ],
}

# =============================================================== 2b. Reels-Sucht (DE)
ADD_DE_BODY = f"""
<p>Du öffnest Instagram, um auf eine Nachricht zu antworten. Vierzig Minuten später schaust du immer noch Reels und weißt nicht mehr, worum es in einem davon ging. Wenn dir das bekannt vorkommt: Das heißt nicht, dass dir Willenskraft fehlt. Kurzvideo-Feeds sind so gebaut, dass man schwer aufhört. Nach unserer Erfahrung hält am längsten, was die App selbst verändert. Sich mehr anstrengen hält meistens etwa eine Woche.</p>

<h2 id="echt">Gibt es Reels-Sucht wirklich?</h2>
<p>„Reels-Sucht“ ist keine medizinische Diagnose, anders als etwa die Glücksspielstörung. Viele meinen damit aber etwas sehr Reales: mehr schauen als gewollt, sich danach schlechter fühlen und es kaum schaffen, weniger zu schauen.</p>
<p>Die Forschung stützt die Sorge, mit Einschränkungen. Eine Übersichtsarbeit über 71 Studien mit 98.299 Teilnehmenden, 2025 in <a href="{PB}" rel="noopener">Psychological Bulletin</a> erschienen, fand: Wer mehr Kurzvideos schaut, hat im Schnitt eine schwächere Aufmerksamkeit und schlechtere Impulskontrolle. Dazu kamen kleine Zusammenhänge mit Angst, Depression, Stress und schlechterem Schlaf. Studien, die zwanghafte Nutzung gemessen haben, fanden stärkere Zusammenhänge als Studien, die nur die Zeit gemessen haben.</p>
<p>Die meisten Studien waren Momentaufnahmen. Sie beweisen also nicht, dass die Videos die Probleme verursachen, denn wer schon gestresst ist, scrollt vielleicht einfach mehr. Sie zeigen aber: Zwanghaftes Scrollen und Sich-schlechter-Fühlen treten oft zusammen auf.</p>

<h2 id="warum">Warum aus „noch ein Reel“ eine Stunde wird</h2>
<ul>
<li><strong>Es gibt kein Ende.</strong> Eine Zeitschrift hat eine letzte Seite. Ein Feed nicht, also gibt es nie einen natürlichen Punkt zum Aufhören.</li>
<li><strong>Der nächste Clip läuft schon.</strong> Du entscheidest dich nicht für das nächste Video. Du müsstest dich fürs Aufhören entscheiden, und das ist schwerer.</li>
<li><strong>Die Belohnung ist unberechenbar.</strong> Die meisten Clips sind okay, manche richtig gut. Weil du nie weißt, welcher als Nächstes kommt, wischst du weiter. Spielautomaten funktionieren genauso.</li>
<li><strong>Jeder Clip ist kurz.</strong> „Nur noch einer“ kostet 20 Sekunden und fühlt sich nie wie eine Entscheidung an. Zweihundert davon sind eine Stunde.</li>
<li><strong>Der Feed lernt dich kennen.</strong> Je mehr du schaust, desto besser weiß er, was dich hält.</li>
<li><strong>Er liegt direkt neben dem, was du brauchst.</strong> Deine Nachrichten sind einen Tipp von den Reels entfernt. Jedes Mal, wenn du einer Freundin antwortest, läufst du am Feed vorbei.</li>
</ul>

<h2 id="anzeichen">Anzeichen, dass es mehr als eine Gewohnheit ist</h2>
<p>Einen offiziellen Test gibt es nicht. Diese Fragen sind ein brauchbarer Selbstcheck:</p>
<ul>
<li>Schaust du oft viel länger als geplant?</li>
<li>Hast du schon versucht, weniger zu schauen, und warst nach ein paar Tagen wieder drin?</li>
<li>Greifst du automatisch zum Feed, wenn dir langweilig ist, du nervös bist oder etwas aufschiebst?</li>
<li>Geht es auf Kosten von Schlaf, Arbeit, Lernen oder Zeit mit anderen?</li>
<li>Fühlst du dich nach einer langen Runde leer oder gereizt?</li>
</ul>
<p>Wenn du mehrmals Ja sagst, hat der Feed mehr Kontrolle, als dir lieb ist. Das ist häufig, und es lässt sich ändern.</p>

<h2 id="messen">Schritt 1: Deine echte Zahl</h2>
<p>Öffne auf Android <strong>Einstellungen › Digital Wellbeing und Jugendschutzeinstellungen</strong> und schau dir die letzte Woche für Instagram, YouTube, TikTok und Facebook an (<a href="{DW}" rel="noopener">Googles Hilfeseite</a> zeigt, wo). Zum Vergleich: Laut GWI-Daten im <a href="{DR}" rel="noopener">Digital-2025-Report von DataReportal</a> verbringt der typische Internetnutzer 2 Stunden 21 Minuten am Tag in sozialen Medien. Nicht alles davon sind Kurzvideos, aber ein großer Teil.</p>

<h2 id="feed">Schritt 2: Den Feed entfernen, die Leute behalten</h2>
<p>Die meisten, die aufhören wollen, löschen die App, halten eine Woche durch und installieren sie wieder, weil ihre Freunde dort sind. Die ganze App zu sperren scheitert aus demselben Grund: Du brauchst sie für Nachrichten.</p>
<p>Besser funktioniert es, nur den Feed wegzunehmen. Manche Apps helfen inzwischen ein wenig: YouTube lässt dich das Shorts-Feed-Limit auf 0 Minuten stellen (Profilbild › Einstellungen › Zeitmanagement). Instagram und Facebook haben keinen Aus-Schalter für Reels. Auf Android blockiert Reelquit Instagram Reels, Entdecken und vorgeschlagene Beiträge, YouTube Shorts, Facebook Reels und „Für dich“ bei TikTok. Nachrichten, Storys und Beiträge von Leuten, denen du folgst, funktionieren weiter. Wie sich Reelquit von anderen Apps unterscheidet, steht im <a href="/de/ratgeber/sociallite-alternative/">Vergleich mit SocialLite</a>.</p>
{figs(("rq-limits", "Reels auf null, oder ein paar Minuten am Tag, die langsam weniger werden."), ("rq-stats", "Die Statistik zählt blockierte Versuche und die Zeit, die du zurückbekommst."), lang="de")}

<h2 id="nacht">Schritt 3: Die Nacht schützen</h2>
<p>Am späten Abend ist der Sog am stärksten und die Willenskraft am schwächsten. Lade das Handy außerhalb des Schlafzimmers, wenn es geht. Wenn nicht, plane es ein: Der Schlafenszeitmodus von Android macht den Bildschirm grau und leise, und der Schlafmodus von Reelquit schließt die Kurzvideo-Feeds jede Nacht, zum Beispiel von 23 bis 7 Uhr.</p>

<h2 id="ersatz">Schritt 4: Entscheide, was stattdessen kommt</h2>
<p>Scrollen füllt Lücken: den Arbeitsweg, die Schlange an der Kasse, die fünf Minuten vor einem Termin. Wenn du es wegnimmst und die Lücke leer lässt, rutschst du zurück. Such dir für jede Lücke etwas Kleines und Konkretes aus: einen Podcast für die Bahn, ein Buch auf dem Handy für die Schlange, einen Spaziergang nach dem Mittagessen. Es muss nicht produktiv sein, solange du es ausgesucht hast und nicht der Algorithmus.</p>

<h2 id="langsam">Schritt 5: Langsam runter, wenn sofort zu viel ist</h2>
<p>Von zwei Stunden auf null über Nacht klappt bei manchen. Andere fallen zurück. Wenn du dazugehörst, behalte ein kleines Tageskontingent und senke es über ein, zwei Wochen. In Reelquit gibt dir die Scroll-Zeit bis zu 20 Minuten am Tag, die erst laufen, wenn du auf Start tippst. „Langsam senken“ bringt sie über 7 oder 14 Tage auf null.</p>

<h2 id="hilfe">Wann du dir Hilfe holen solltest</h2>
<p>Wenn das Scrollen mit gedrückter Stimmung, Angst oder Schlafproblemen zusammenhängt, die nicht besser werden, wenn du weniger schaust, sprich mit einer Ärztin, einem Arzt oder einer psychotherapeutischen Praxis. Eine App kann einen Auslöser wegnehmen, aber nicht behandeln, was dahinter steckt. Diese Seite ist eine allgemeine Information und keine medizinische Beratung.</p>
"""

ADD_DE = {
    "lang": "de", "date": "2026-12-04",
    "path": "/de/ratgeber/reels-sucht/",
    "title": "Reels-Sucht: Warum du nicht aufhören kannst und was hilft",
    "short": "Reels-Sucht",
    "desc": "Warum Kurzvideo-Feeds so schwer wegzulegen sind, was eine Übersicht über 71 Studien zeigt und fünf Schritte, mit denen du weniger Reels und Shorts schaust.",
    "mins": 7,
    "answer": "„Reels-Sucht“ ist keine medizinische Diagnose, aber der Sog ist echt. Kurzvideo-Feeds enden nie, spielen den nächsten Clip von selbst ab und lernen, was dich hält. Eine Übersichtsarbeit über 71 Studien (Psychological Bulletin, 2025) fand, dass mehr Kurzvideo-Konsum mit schwächerer Aufmerksamkeit und Impulskontrolle sowie etwas mehr Angst, Stress und Schlafproblemen einhergeht, ohne dass die meisten Studien eine Ursache beweisen. Am meisten hilft es, den Feed selbst zu entfernen und die Nachrichten zu behalten, die Nacht zu schützen und die Lücken bewusst zu füllen.",
    "body": ADD_DE_BODY,
    "shots": ["rq-limits", "rq-stats"],
    "alts": {"en": "/guides/reels-addiction/"},
    "faq": [
        ("Ist Reels-Sucht eine echte Sucht?", "Es ist keine offizielle Diagnose. In der Forschung spricht man meist von problematischer oder zwanghafter Kurzvideo-Nutzung. Das Erleben ist aber real: viel mehr schauen als gewollt und es kaum schaffen, weniger zu schauen."),
        ("Wie lange dauert es, die Gewohnheit loszuwerden?", "Die ersten Tage sind meistens am schwersten, weil der Griff zum Feed noch automatisch kommt. Nach ein bis zwei Wochen lässt der Drang meist nach, wenn der Feed ihn nicht mehr belohnt."),
        ("Ist Instagram löschen der beste Weg?", "Bei manchen klappt es. Viele installieren die App aber nach ein paar Tagen wieder, weil Freunde und Nachrichten dort sind. Nur den Feed zu entfernen behält den nützlichen Teil und nimmt den Teil weg, der Zeit frisst."),
        ("Sind Reels schlecht fürs Gehirn?", "Eine Übersichtsarbeit über 71 Studien von 2025 fand einen Zusammenhang zwischen mehr Kurzvideo-Konsum und schwächerer Aufmerksamkeit und Impulskontrolle. Die meisten Studien waren Querschnittstudien, sie zeigen also einen Zusammenhang, keinen Beweis für die Ursache."),
        ("Kann ich trotzdem ein paar Reels schauen?", "Ja. Wenn dir eine komplette Sperre zu streng ist, gib dir ein kleines Tageskontingent, das erst läuft, wenn du es startest, und senke es mit der Zeit."),
    ],
}

# =============================================================== 3. Facebook Reels (EN)
FB_EN_BODY = f"""
<p>Facebook used to be the app for keeping up with family and the groups you're in. Now the home feed mixes in Reels from pages you've never heard of, and the Video tab is a full short-video feed of its own. If you open Facebook for a group chat or a marketplace message and leave half an hour later, this guide is for you.</p>

<h2 id="why">Can you turn off Reels on Facebook?</h2>
<p>No. The Facebook app has no setting that removes Reels. You can tell it to show fewer, stop videos from playing on their own and unfollow the pages that post them, but Reels stay in the feed and the Video tab. Removing them completely on Android takes a blocker.</p>

<h2 id="free-facebook">Option 1: Free settings inside Facebook</h2>
<h3>Hide a Reel</h3>
<p>On a Reel in your feed, tap the <strong>three dots</strong> and choose <strong>Hide reel</strong> (or a similar "show less" option). Facebook takes this as a sign to show you fewer Reels. It doesn't remove them, and you have to keep doing it (<a href="{FB_AA}" rel="noopener">Android Authority</a> walks through the same steps).</p>
<h3>Stop videos playing on their own</h3>
<p>Tap the <strong>menu</strong>, then <strong>Settings &amp; privacy › Settings</strong>, open <strong>Media</strong> and set autoplay to <strong>Never autoplay videos</strong>. Reels in your feed then wait for a tap instead of starting the moment you scroll past. It's a small change that takes away the easiest way in.</p>
<h3>Unfollow pages, keep friends</h3>
<p>If most of the Reels come from a few pages, open each page, tap the <strong>three dots</strong> and choose <strong>Unfollow</strong>. You stay in the groups and keep your friends; that page's posts just stop reaching your feed.</p>
<div class="note-box"><p><strong>Menus move.</strong> Facebook renames and reorders its settings often. If a step doesn't match your phone, search Settings for "autoplay" or "video".</p></div>

<h2 id="free-android">Option 2: Free tools built into Android</h2>
<p><strong>Digital Wellbeing</strong> can set a daily <strong>app timer</strong> for Facebook: <strong>Settings › Digital Wellbeing &amp; parental controls</strong>, then tap Facebook (<a href="{DW}" rel="noopener">Google's help page</a>). When time runs out, Facebook is paused until midnight. The timer counts all of Facebook, so a long group discussion uses up the same time as Reels, and when it ends you lose groups and Marketplace too.</p>
<p>Messenger is a separate app, so a Facebook timer doesn't stop your chats. That makes the timer more usable on Facebook than on Instagram, where messages live inside the same app.</p>

<h2 id="reelquit">Option 3: Block Facebook Reels with Reelquit</h2>
<p>Reelquit blocks <strong>Reels on Facebook</strong> on Android. When a Reels screen opens, it recognises it on your phone and steps you back out or covers that part of the screen. Your feed, groups, Marketplace and profile keep working. Reelquit doesn't log into your account and never saves or sends what you see.</p>
{figs(("rq-apps", "Pick the apps to protect. Facebook sits next to Instagram, YouTube and TikTok."), ("rq-stats", "Stats show how often the feed was blocked."))}
<h3>Step by step</h3>
<ol>
<li><strong>Install Reelquit</strong> from Google Play. It's coming soon; <a href="{NOTIFY}">get notified</a> on launch day.</li>
<li><strong>Allow the Accessibility service</strong> when the app asks. Reelquit explains each step.</li>
<li><strong>Add Facebook</strong> to your apps and switch on Reels blocking.</li>
<li><strong>Set Scroll time</strong> to zero for a full block, or allow a few minutes a day that only start when you press Start.</li>
<li><strong>Take Reelquit off battery optimisation</strong> if it suggests it, so Android doesn't stop it in the background.</li>
<li><strong>Open Facebook and test it.</strong> Groups and your feed open; Reels take you back.</li>
</ol>

<h2 id="compare">Which option should you use?</h2>
<div class="tablewrap"><table>
<thead><tr><th scope="col">Option</th><th scope="col">Effect on Reels</th><th scope="col">Groups and feed</th><th scope="col">Cost</th></tr></thead>
<tbody>
<tr><td>Hide reel</td><td>Fewer for a while</td><td>Unaffected</td><td>Free</td></tr>
<tr><td>Autoplay off</td><td>Don't start on their own</td><td>Unaffected</td><td>Free</td></tr>
<tr><td>Unfollow pages</td><td>Fewer from those pages</td><td>Unaffected</td><td>Free</td></tr>
<tr><td>Digital Wellbeing timer</td><td>Pauses all of Facebook</td><td>Paused too</td><td>Free</td></tr>
<tr><td>Reelquit</td><td>Blocked</td><td>Work as usual</td><td>€29.99/year or €9.99/month</td></tr>
</tbody></table></div>
<p>Start with autoplay off and a few unfollows. If you still end up in the Video tab every evening, block the feed.</p>

<h2 id="more">If you use Instagram too</h2>
<p>Facebook and Instagram are both Meta apps, and many Reels posted on Instagram are shared to Facebook too. If you're cutting Reels on Facebook, do the same on Instagram, or the habit just moves. Our <a href="/guides/block-instagram-reels-android/">Instagram Reels guide</a> covers it, and <a href="/guides/reels-addiction/">why Reels are so hard to stop</a> explains what's going on.</p>
"""

FB_EN = {
    "lang": "en", "date": "2026-12-04",
    "path": "/guides/hide-facebook-reels-android/",
    "title": "How to hide Reels on Facebook for Android",
    "short": "Hide Facebook Reels",
    "desc": "Facebook has no setting to turn off Reels. Here's how to see fewer for free, stop autoplay, and block Facebook Reels on Android while groups keep working.",
    "mins": 5,
    "answer": "Facebook has no setting that turns Reels off. For free you can tap Hide reel to see fewer, set autoplay to Never in Settings › Media, and unfollow pages that post them, or pause all of Facebook with an Android Digital Wellbeing timer. To block Facebook Reels on Android while your feed, groups and Marketplace keep working, use a feed blocker such as Reelquit.",
    "body": FB_EN_BODY,
    "shots": ["rq-apps", "rq-stats"],
    "faq": [
        ("Can I remove the Video tab from Facebook?", "Not with Facebook's own settings. On Android, a blocker like Reelquit stops Reels screens from opening, so the tab takes you back instead of into the feed."),
        ("Will blocking Reels affect Messenger?", "No. Messenger is a separate app and isn't touched."),
        ("Does turning off autoplay remove Reels?", "No. Reels stay in the feed, but they don't start playing until you tap them, which makes it easier to scroll past."),
        ("Can I still watch a video a friend posts?", "With Reelquit, posts from friends stay in your feed. Only the Reels feed is blocked."),
        ("Does this work on iPhone?", "The Facebook settings above work on iPhone too. Reelquit is Android-only for now."),
    ],
}

# =============================================================== 4. Digital minimalism (EN)
DM_EN_BODY = f"""
<p>Digital minimalism is the idea that you should use a small number of tools on purpose, for things you care about, and let go of the rest. The writer Cal Newport made the term popular with his 2019 book <em>Digital Minimalism</em>. You don't need a dumb phone to practise it. An ordinary Android phone can get most of the way there with a few settings and one evening of setup.</p>

<h2 id="what">What digital minimalism means in practice</h2>
<p>The goal is a phone where every app has earned its place, which is different from using it as little as possible. Messages to your family have earned it. So have maps. A feed that picks videos for you and never ends usually hasn't. Newport suggests a 30-day "digital declutter": step away from optional apps for a month, then bring back only the ones that clearly add something.</p>
<p>On a phone, that turns into four questions: what's on it, what can interrupt you, what can you scroll forever, and what happens at night.</p>

<h2 id="audit">Step 1: See where your time goes</h2>
<p>Open <strong>Settings › Digital Wellbeing &amp; parental controls</strong> and look at the last seven days (<a href="{DW}" rel="noopener">Google's help page</a>). Sort apps into three groups:</p>
<ul>
<li><strong>Tools</strong>: things you open with a goal and close when it's done. Maps, banking, the camera.</li>
<li><strong>People</strong>: messages, calls, group chats.</li>
<li><strong>Feeds</strong>: anything that serves you an endless stream someone else picked.</li>
</ul>
<p>Most people find that one or two feeds account for most of their screen time. Our <a href="/calculator/">screen-time calculator</a> shows what that adds up to over a year.</p>

<h2 id="home">Step 2: A quiet home screen</h2>
<ul>
<li>Keep one home screen with tools and people only. Move everything else to the app drawer.</li>
<li>Take feed apps off the dock. Opening them from the drawer adds a second of thought.</li>
<li>Remove widgets that show news or social content.</li>
<li>Uninstall apps you haven't opened in a month. You can always reinstall.</li>
</ul>

<h2 id="notifications">Step 3: Notifications only from people</h2>
<p>Long-press any notification and turn off that category, or go to <strong>Settings › Notifications › App notifications</strong>. A simple rule: a person can notify you, an algorithm can't. Keep messages and calls. Turn off "suggested for you", "trending", "you might like" and most app promotions. In Instagram, YouTube and Facebook, the in-app notification settings let you keep messages and switch off the rest.</p>

<h2 id="feeds">Step 4: Keep the apps, drop the feeds</h2>
<p>This is where most people get stuck. Instagram has your friends, YouTube has your tutorials, Facebook has your groups. Deleting them is a big step and often doesn't last. The minimalist move is to keep the part you chose and remove the part that chooses for you:</p>
<ul>
<li><strong>YouTube</strong>: set the Shorts feed limit to 0 minutes (<a href="/guides/turn-off-youtube-shorts-android/">how to</a>), search instead of browsing the home page, and save videos to Watch Later.</li>
<li><strong>Instagram</strong>: switch the home feed to Following. Instagram has no setting to remove Reels or Explore (<a href="/guides/block-instagram-reels-android/">your options</a>).</li>
<li><strong>Facebook</strong>: turn off autoplay and unfollow pages (<a href="/guides/hide-facebook-reels-android/">how to</a>).</li>
<li><strong>TikTok</strong>: start on Following and set a daily limit (<a href="/guides/stop-tiktok-for-you-feed/">how to</a>).</li>
</ul>
<p>If the built-in settings don't hold, Reelquit blocks Instagram Reels, Explore and suggested posts, YouTube Shorts, Facebook Reels and TikTok's For You on Android while messages and posts from people you follow keep working.</p>
{figs(("rq-apps", "One switch per app: the feeds go, the apps stay."), ("rq-focus", "Focus closes chosen apps for a set time."))}

<h2 id="night">Step 5: A phone that goes to sleep</h2>
<p>In Digital Wellbeing, turn on <strong>Bedtime mode</strong> on a schedule. It can switch the screen to greyscale and silence notifications. Greyscale sounds trivial, but colour is a lot of what makes feeds appealing. If you use Reelquit, Sleep Mode closes the short-video feeds on the same schedule.</p>

<h2 id="setup">A sample minimalist Android setup</h2>
<div class="tablewrap"><table>
<thead><tr><th scope="col">Area</th><th scope="col">Setting</th><th scope="col">Why</th></tr></thead>
<tbody>
<tr><td>Home screen</td><td>Tools and people only</td><td>The first thing you see isn't a feed</td></tr>
<tr><td>Notifications</td><td>Messages and calls only</td><td>Nothing pulls you in on its own</td></tr>
<tr><td>YouTube</td><td>Shorts limit 0, search first</td><td>Keep the tutorials, lose the scroll</td></tr>
<tr><td>Instagram, Facebook, TikTok</td><td>Feeds blocked, chats on</td><td>Stay in touch without the endless part</td></tr>
<tr><td>Night</td><td>Bedtime mode with greyscale, 11 PM to 7 AM</td><td>The hardest hour to stop has no feed</td></tr>
<tr><td>Weekly</td><td>Check Digital Wellbeing on Sunday</td><td>Catch new habits early</td></tr>
</tbody></table></div>

<h2 id="stick">Making it stick</h2>
<p>Pick a start date and tell someone. Expect the first week to feel odd. You'll pick up the phone out of habit and find nothing to scroll, and that reflex fades faster than you'd think. After 30 days, look at the numbers again and decide what, if anything, comes back. If a full cut is too much, our guide on <a href="/guides/screen-time-limits-vs-blocking/">limits vs. blocking</a> covers gentler ways in.</p>
"""

DM_EN = {
    "lang": "en", "date": "2026-12-04",
    "path": "/guides/digital-minimalism-android/",
    "title": "Digital minimalism on Android: a practical setup",
    "short": "Digital minimalism on Android",
    "desc": "Digital minimalism without a dumb phone: a step-by-step Android setup for a quiet home screen, people-only notifications, no endless feeds and calmer nights.",
    "mins": 6,
    "answer": "Digital minimalism means using a few tools on purpose and dropping the rest, an idea Cal Newport popularised in his 2019 book. On Android you can do it without a dumb phone: check Digital Wellbeing to see where your time goes, keep only tools and people on the home screen, allow notifications only from people, remove the endless feeds inside Instagram, YouTube, Facebook and TikTok while keeping messages, and put the phone to sleep with Bedtime mode.",
    "body": DM_EN_BODY,
    "shots": ["rq-apps", "rq-focus"],
    "faq": [
        ("Do I need a dumb phone for digital minimalism?", "No. A dumb phone is one way to do it, but most people need maps, banking and messaging. A smartphone with a quiet setup and no endless feeds gets you most of the benefit."),
        ("What is a digital declutter?", "Cal Newport's suggestion in Digital Minimalism: take a 30-day break from optional technology, then bring back only the tools that clearly support something you value."),
        ("Should I delete social media?", "Only if it adds nothing for you. Many people keep the apps for messages and groups and remove only the feeds, which keeps the useful part."),
        ("Does greyscale really help?", "For many people it makes feeds less appealing, especially at night. It's free in Android's Bedtime mode, so it's easy to try for a week."),
    ],
}

POSTS_EN = [SL_EN, ADD_EN, FB_EN, DM_EN]
POSTS_DE = [SL_DE, ADD_DE]

import re as _re
for _a in POSTS_EN + POSTS_DE:
    _a["toc"] = _re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', _a["body"])

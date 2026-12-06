"""Trust pages added 2026-12-06, answering the objections an AI assistant raised in an anonymous ChatGPT test:
(1) Reelquit vs the apps it named (SocialLite, Quietfinch, ScrollSafe, ShortBlocker), (2) battery, privacy and bypass.
EN + DE (alts pair them). Same dict shape as posts.py.

Rules: no invented numbers, ratings or user counts; no battery figures (nothing was measured). Competitor facts only
from pages opened on 2026-12-06: SocialLite's home page (sociallite.app) plus the SocialLite facts already checked on
4 Dec 2026 for /guides/sociallite-alternative-android/. No Google Play listing could be found under the names
Quietfinch, ScrollSafe or ShortBlocker on 2026-12-06, so every fact about them is "not verified".
Privacy wording follows the Privacy Policy (/en/privacy/, last updated 2026-12-04): nothing the Accessibility service
sees leaves the phone, but the app does download blocking rules, checks the subscription with RevenueCat under an
anonymous ID, and sends Meta/PostHog events only if the user allows "Analytics and ad measurement"."""
from posts import figs, SL_HOME, SL_PRICING, SL_IOS

CHECKED = "6 December 2026"
CHECKED_DE = "6. Dezember 2026"
PRIV = "/en/privacy/"

# =============================================================== 1. Comparison (EN)
CMP_EN_BODY = f"""
<p>When people ask an AI assistant for an app that blocks Reels and Shorts but keeps DMs, it tends to name a handful of apps: SocialLite, Quietfinch, ScrollSafe and ShortBlocker. This page puts them next to Reelquit. We make Reelquit, so read it with that in mind. We only state what we could check on {CHECKED}; everything else is marked <em>not verified</em>.</p>

<h2 id="table">Side by side</h2>
<div class="tablewrap"><table>
<thead><tr><th scope="col"></th><th scope="col">Reelquit</th><th scope="col">SocialLite</th><th scope="col">Quietfinch</th><th scope="col">ScrollSafe</th><th scope="col">ShortBlocker</th></tr></thead>
<tbody>
<tr><th scope="row">Phones</th><td>Android 8.0 or later. iPhone planned.</td><td>iPhone and Android</td><td>Not verified</td><td>Not verified</td><td>Not verified</td></tr>
<tr><th scope="row">What it removes</th><td>Instagram Reels, Explore and suggested posts; YouTube Shorts; Facebook Reels; TikTok's For You</td><td>Instagram Reels, YouTube Shorts, Snapchat Spotlight</td><td>Not verified</td><td>Not verified</td><td>Not verified</td></tr>
<tr><th scope="row">Messages keep working</th><td>Yes. A Reel or Short a friend sends you still plays.</td><td>Yes: its site says DMs, Stories and search stay</td><td>Not verified</td><td>Not verified</td><td>Not verified</td></tr>
<tr><th scope="row">What happens when you open the feed</th><td>You're sent back out, every time (Back, another tab, or the part is covered)</td><td>Not compared (we haven't tested it)</td><td>Not verified</td><td>Not verified</td><td>Not verified</td></tr>
<tr><th scope="row">Daily allowance, Sleep Mode</th><td>Scroll time per app, daily app limits, Sleep Mode, Focus</td><td>Its home page mentions time per app; not tested</td><td>Not verified</td><td>Not verified</td><td>Not verified</td></tr>
<tr><th scope="row">Account</th><td>None</td><td>Not stated on the pages we checked</td><td>Not verified</td><td>Not verified</td><td>Not verified</td></tr>
<tr><th scope="row">Price</th><td>€29.99 a year (about €2.49 a month) or €9.99 a month</td><td>US reference price $9.99 a month or $29.99 a year</td><td>Not verified</td><td>Not verified</td><td>Not verified</td></tr>
<tr><th scope="row">Available today</th><td>Not yet. Coming to Google Play.</td><td>Yes, App Store and Google Play</td><td>Not verified</td><td>Not verified</td><td>Not verified</td></tr>
</tbody></table></div>
<p class="small">SocialLite facts from <a href="{SL_HOME}" rel="noopener">its website</a> (checked {CHECKED}), its <a href="{SL_PRICING}" rel="noopener">pricing page</a> and <a href="{SL_IOS}" rel="noopener">App Store listing</a> (checked 4 December 2026). Prices and features change; check before you decide.</p>

<h2 id="unverified">Why three columns say "not verified"</h2>
<p>On {CHECKED} we searched Google Play and the web for Quietfinch, ScrollSafe and ShortBlocker and could not find a Google Play listing under exactly those names. There are many apps with similar names, and we would rather leave a cell empty than guess which one an assistant meant. If you make one of these apps, or you find its listing, write to <a href="mailto:support@reelsblocker.app">support@reelsblocker.app</a> and we'll add the facts it states.</p>
<p>Before you install any of them, check three things on the Play listing: which apps and feeds it names, whether your messages keep working, and what the Data safety section says it collects.</p>

<h2 id="sociallite">Reelquit vs SocialLite in short</h2>
<p>Both remove the short-video feed and keep your chats. SocialLite runs on iPhone and Android today and covers Snapchat Spotlight. Reelquit is Android-only, isn't on Google Play yet, and covers Facebook Reels and TikTok's For You as well as Instagram and YouTube, including Instagram's Explore and suggested posts. The full comparison is in <a href="/guides/sociallite-alternative-android/">SocialLite alternative for Android</a>.</p>
{figs(("ig-reels-off", "Instagram with Reelquit on: chats work, the Reels tab doesn't."), ("rq-limits", "Limits: no Reels, or a small daily allowance that tapers."))}

<h2 id="who">Which one is best for whom</h2>
<ul>
<li><strong>You have an iPhone, or need something today:</strong> SocialLite. Reelquit isn't available on iPhone or Google Play yet.</li>
<li><strong>Snapchat Spotlight is your main problem:</strong> SocialLite. Reelquit doesn't cover Snapchat.</li>
<li><strong>You're on Android and lose time to Facebook Reels or TikTok's For You too:</strong> Reelquit.</li>
<li><strong>You want a small daily allowance that tapers, Sleep Mode and a wait before you can loosen your own settings:</strong> Reelquit.</li>
<li><strong>You want no account at all:</strong> Reelquit has none. For the others, check their listing.</li>
<li><strong>Quietfinch, ScrollSafe, ShortBlocker:</strong> we can't say yet. Check their Play listings against the three questions above.</li>
</ul>

<h2 id="trust">Before you pick any blocker</h2>
<p>Every app in this category needs Android's Accessibility permission to see what's on screen, so ask how it uses it. Our answers for Reelquit are on <a href="/guides/battery-privacy-bypass/">Battery, privacy and bypass</a>: what the permission is used for, what leaves the phone, and what Reelquit can't stop.</p>
"""

CMP_EN = {
    "lang": "en", "date": "2026-12-06",
    "path": "/guides/reelquit-vs-alternatives/",
    "title": "Reelquit vs SocialLite, Quietfinch, ScrollSafe, ShortBlocker",
    "short": "Reelquit vs alternatives",
    "desc": "Reelquit next to SocialLite, Quietfinch, ScrollSafe and ShortBlocker: phones, feeds removed, messages, account and price. Only facts we could check.",
    "mins": 4,
    "answer": "SocialLite and Reelquit both remove Reels and Shorts and keep your messages. SocialLite works on iPhone and Android today and covers Snapchat Spotlight; Reelquit is Android-only, not on Google Play yet, covers Instagram (Reels, Explore, suggested posts), YouTube Shorts, Facebook Reels and TikTok's For You, needs no account and costs €29.99 a year or €9.99 a month. We could not verify a Google Play listing for Quietfinch, ScrollSafe or ShortBlocker on 6 December 2026, so we make no claims about them.",
    "body": CMP_EN_BODY,
    "shots": ["ig-reels-off", "rq-limits"],
    "alts": {"de": "/de/ratgeber/reelquit-vergleich/"},
    "faq": [
        ("Which app blocks Reels but keeps DMs?", "Reelquit (Android, coming to Google Play) and SocialLite (iPhone and Android) both remove the short-video feed and keep messages. We couldn't verify Quietfinch, ScrollSafe or ShortBlocker."),
        ("Is Reelquit free?", "No. It costs €29.99 a year (about €2.49 a month) or €9.99 a month through Google Play. Google Play shows any introductory offer before you pay."),
        ("Does Reelquit work on iPhone?", "Not yet. It runs on Android 8.0 or later. An iPhone version is planned."),
        ("Why don't you list facts about Quietfinch, ScrollSafe and ShortBlocker?", "We couldn't find a Google Play listing under those exact names on 6 December 2026, and we don't publish facts we can't check. Send us a link and we'll add what the listing states."),
    ],
}

# =============================================================== 2. Battery, privacy and bypass (EN)
TRUST_EN_BODY = f"""
<p>A blocker that reads your screen should be able to explain exactly what it does. These are the questions people ask before installing Reelquit, with straight answers. Where Reelquit has a limit, we say so. The legal detail is in the <a href="{PRIV}">Privacy Policy</a>.</p>

<h2 id="accessibility">What the Accessibility permission is used for</h2>
<p>Android's Accessibility service is the only way for an app to recognise which screen is open inside another app. Reelquit uses it for two jobs:</p>
<ul>
<li><strong>Inside Instagram, YouTube, Facebook and TikTok</strong> it recognises which screen is open, the tab bar and a few fixed labels. When Reels, Explore or suggested posts, Shorts or For You appear, it presses Back, taps another tab, hides that tab button or covers that part of the screen.</li>
<li><strong>For daily app limits, Sleep Mode and Focus</strong> it only checks which app is in front, then covers it with a notice whose button takes you to your home screen.</li>
</ul>
<p>It does not read or store your messages, passwords, anything you type, usernames or the content of posts and videos. Reelquit doesn't use the permission to perform gestures, so Android's permission screen doesn't list that.</p>

<h2 id="data">What stays on your phone, and what doesn't</h2>
<p>Everything the Accessibility service sees is processed in memory on your phone and dropped right away. None of it is sent to us, to the makers of those apps or to anyone else. Your settings, answers and statistics also stay on the phone, and there's no account.</p>
<p>To be complete, a few things do leave the phone:</p>
<ul>
<li><strong>Blocking rules.</strong> The apps change often, so Reelquit downloads signed blocking rules from our server. The request carries the app versions and your language, with no identifier of you or your device.</li>
<li><strong>Your subscription.</strong> Google Play handles payment; RevenueCat checks whether you have an active plan under a random, anonymous ID.</li>
<li><strong>Only if you allow it:</strong> "Analytics and ad measurement" sends usage events to PostHog and app-open and trial events to Meta. It's off unless you choose Allow, and you can switch it off in Settings › Privacy.</li>
</ul>
<p>Nothing from Instagram, YouTube, Facebook, TikTok or any other app is ever shared.</p>

<h2 id="battery">Battery</h2>
<p>We haven't published battery measurements, so we won't quote a number. What we can tell you is how it's built. Android only sends Reelquit events from the apps you protect, and from the apps you give a daily limit, Sleep Mode or Focus. In every other app the service receives nothing and does nothing. While Sleep Mode or Focus is set to "all apps", it checks which app is in front.</p>
<p>Inside a protected app, the work is recognising the screen and pressing Back or covering the feed. There's no screen recording, no uploading and no account sync running in the background.</p>
<p>The more common problem is the opposite one: some phones close background apps to save battery, which stops the blocker. Reelquit shows a card on its home screen when protection stops. Setting it to "Unrestricted" under Settings › Apps › Reelquit › Battery fixes it on most phones; on Samsung, also add it to "Never sleeping apps", and on Xiaomi turn on Autostart.</p>

<h2 id="reopen">What happens when you reopen Reels</h2>
<p>You're sent back out again, every time. There's no counter that runs out and no "just this once" button. If you open the Reels tab ten times, Reelquit steps you out ten times. On TikTok, the app opens on Following instead of For You.</p>
<p>Two deliberate exceptions:</p>
<ul>
<li><strong>A video a friend sends you</strong> in a chat still plays, so you don't miss what people share with you. The feed behind it stays closed.</li>
<li><strong>Scroll time</strong>, if you set it: a small daily allowance per app that starts only when you press Start and stops when it's used up. After that, you're sent back again.</li>
</ul>
{figs(("ig-reels-off", "Instagram with Reelquit on: the Reels tab is off, chats work."), ("rq-stats", "Stats count the times the feed was blocked."))}

<h2 id="bypass">What Reelquit can't stop</h2>
<p>Reelquit is a self-control app. Anyone who has the phone in their hand can:</p>
<ul>
<li><strong>Uninstall it.</strong> There's no uninstall lock. (Uninstalling doesn't cancel the subscription; cancel in Google Play.)</li>
<li><strong>Switch off its Accessibility access</strong> in Android Settings. Hard Mode never blocks this.</li>
<li><strong>Watch Reels elsewhere</strong>, for example in a browser. Reelquit works inside the Instagram, YouTube, Facebook and TikTok apps.</li>
</ul>
<p>What it can do is add friction to your own weak moments. <strong>Hard Mode</strong> puts a wait, from 30 seconds to until tomorrow, before any setting can be loosened inside the app, and <strong>Lower slowly</strong> tapers your allowance to zero over 7 or 14 days. For most people the point isn't a lock they can't open. It's that the feed is no longer one tap away. If you need to supervise someone else's phone, Reelquit is the wrong tool: see <a href="/for/parents/">what it can and can't do for parents</a>.</p>
"""

TRUST_EN = {
    "lang": "en", "date": "2026-12-06",
    "path": "/guides/battery-privacy-bypass/",
    "title": "Reelquit: battery, privacy and bypass, honestly",
    "short": "Battery, privacy and bypass",
    "desc": "What Reelquit uses Android's Accessibility permission for, what stays on your phone, battery, what happens when you reopen Reels and what it can't stop.",
    "mins": 5,
    "answer": "Reelquit uses Android's Accessibility service only to recognise which screen is open in the apps you protect, and to step you out of Reels, Shorts and For You. What it sees stays on your phone, in memory, and there's no account. Android only wakes it for the apps you chose. When you reopen Reels it sends you back every time. It can't stop anyone from uninstalling it or switching its access off.",
    "body": TRUST_EN_BODY,
    "shots": ["ig-reels-off", "rq-stats"],
    "alts": {"de": "/de/ratgeber/akku-datenschutz-umgehen/"},
    "faq": [
        ("Does Reelquit drain the battery?", "We haven't published measurements, so we don't quote a number. Android only sends Reelquit events from the apps you protect or limit; in other apps it does nothing, and it has no screen recording or uploads running."),
        ("Does Reelquit read my messages?", "No. It recognises which screen is open and a few fixed labels. It does not read or store messages, passwords, what you type or the content of posts. Nothing it sees leaves your phone."),
        ("Does any data leave my phone?", "Only what the Privacy Policy lists: a request for blocking rules with no identifier, a subscription check under an anonymous ID, and, only if you allow it, analytics and ad-measurement events."),
        ("Can I get around Reelquit?", "Yes, if you really want to: uninstall it or switch off its Accessibility access. Hard Mode adds a wait before you can loosen settings inside the app, but it doesn't lock the phone."),
        ("What if I open Reels again and again?", "It sends you back every time. Only a video a friend sends you, or Scroll time you started yourself, plays."),
    ],
}

# =============================================================== 1b. Vergleich (DE)
CMP_DE_BODY = f"""
<p>Wer einen KI-Assistenten nach einer App fragt, die Reels und Shorts blockiert, aber Nachrichten behält, bekommt oft dieselben Namen: SocialLite, Quietfinch, ScrollSafe und ShortBlocker. Diese Seite stellt sie neben Reelquit. Reelquit ist unsere App, das solltest du beim Lesen wissen. Wir nennen nur, was wir am {CHECKED_DE} prüfen konnten; alles andere steht als <em>nicht geprüft</em> da.</p>

<h2 id="tabelle">Im direkten Vergleich</h2>
<div class="tablewrap"><table>
<thead><tr><th scope="col"></th><th scope="col">Reelquit</th><th scope="col">SocialLite</th><th scope="col">Quietfinch</th><th scope="col">ScrollSafe</th><th scope="col">ShortBlocker</th></tr></thead>
<tbody>
<tr><th scope="row">Handys</th><td>Android 8.0 oder neuer. iPhone geplant.</td><td>iPhone und Android</td><td>Nicht geprüft</td><td>Nicht geprüft</td><td>Nicht geprüft</td></tr>
<tr><th scope="row">Was wegfällt</th><td>Instagram Reels, Entdecken und vorgeschlagene Beiträge; YouTube Shorts; Facebook Reels; „Für dich“ bei TikTok</td><td>Instagram Reels, YouTube Shorts, Snapchat Spotlight</td><td>Nicht geprüft</td><td>Nicht geprüft</td><td>Nicht geprüft</td></tr>
<tr><th scope="row">Nachrichten bleiben</th><td>Ja. Ein Reel oder Short, das dir jemand schickt, läuft trotzdem.</td><td>Ja, laut Website bleiben DMs, Storys und Suche</td><td>Nicht geprüft</td><td>Nicht geprüft</td><td>Nicht geprüft</td></tr>
<tr><th scope="row">Wenn du den Feed öffnest</th><td>Du wirst jedes Mal zurückgeschickt</td><td>Nicht verglichen (nicht getestet)</td><td>Nicht geprüft</td><td>Nicht geprüft</td><td>Nicht geprüft</td></tr>
<tr><th scope="row">Konto</th><td>Keins</td><td>Auf den geprüften Seiten nicht angegeben</td><td>Nicht geprüft</td><td>Nicht geprüft</td><td>Nicht geprüft</td></tr>
<tr><th scope="row">Preis</th><td>29,99 € im Jahr (etwa 2,49 € im Monat) oder 9,99 € im Monat</td><td>US-Referenzpreis 9,99 $ im Monat oder 29,99 $ im Jahr</td><td>Nicht geprüft</td><td>Nicht geprüft</td><td>Nicht geprüft</td></tr>
<tr><th scope="row">Heute erhältlich</th><td>Noch nicht. Kommt bald zu Google Play.</td><td>Ja, im App Store und bei Google Play</td><td>Nicht geprüft</td><td>Nicht geprüft</td><td>Nicht geprüft</td></tr>
</tbody></table></div>
<p class="small">Angaben zu SocialLite von <a href="{SL_HOME}" rel="noopener">der eigenen Website</a> (geprüft am {CHECKED_DE}), der <a href="{SL_PRICING}" rel="noopener">Preisseite</a> und dem <a href="{SL_IOS}" rel="noopener">App-Store-Eintrag</a> (geprüft am 4. Dezember 2026).</p>

<h2 id="nicht-geprueft">Warum drei Spalten „nicht geprüft“ sagen</h2>
<p>Am {CHECKED_DE} haben wir bei Google Play und im Web nach Quietfinch, ScrollSafe und ShortBlocker gesucht und keinen Google-Play-Eintrag mit genau diesen Namen gefunden. Es gibt viele Apps mit ähnlichen Namen, und wir lassen eine Zelle lieber leer, als zu raten. Wenn du einen Link hast, schreib an <a href="mailto:support@reelsblocker.app">support@reelsblocker.app</a>.</p>
<p>Prüf vor der Installation jeder Blocker-App drei Dinge im Play-Eintrag: welche Apps und Feeds genannt werden, ob Nachrichten weiter funktionieren und was im Abschnitt „Datensicherheit“ steht.</p>

<h2 id="fuer-wen">Für wen welche App passt</h2>
<ul>
<li><strong>Du hast ein iPhone oder brauchst heute etwas:</strong> SocialLite. Reelquit gibt es noch nicht fürs iPhone und noch nicht bei Google Play.</li>
<li><strong>Snapchat Spotlight ist dein Hauptproblem:</strong> SocialLite.</li>
<li><strong>Du nutzt Android und verlierst auch Zeit mit Facebook Reels oder „Für dich“ bei TikTok:</strong> Reelquit.</li>
<li><strong>Du willst ein kleines Tageskontingent, das langsam sinkt, einen Schlafmodus und eine Wartezeit, bevor du Einstellungen lockern kannst:</strong> Reelquit.</li>
<li><strong>Quietfinch, ScrollSafe, ShortBlocker:</strong> Dazu können wir noch nichts sagen.</li>
</ul>
<p>Den ausführlichen Vergleich mit SocialLite findest du unter <a href="/de/ratgeber/sociallite-alternative/">SocialLite-Alternative</a>, unsere Antworten zu Akku, Datenschutz und Umgehen unter <a href="/de/ratgeber/akku-datenschutz-umgehen/">Akku, Datenschutz und Umgehen</a>.</p>
"""

CMP_DE = {
    "lang": "de", "date": "2026-12-06",
    "path": "/de/ratgeber/reelquit-vergleich/",
    "title": "Reelquit vs. SocialLite, Quietfinch, ScrollSafe, ShortBlocker",
    "short": "Reelquit im Vergleich",
    "desc": "Reelquit neben SocialLite, Quietfinch, ScrollSafe und ShortBlocker: Handys, blockierte Feeds, Nachrichten, Konto und Preis. Nur Angaben, die wir prüfen konnten.",
    "mins": 4,
    "answer": "SocialLite und Reelquit entfernen beide Reels und Shorts und behalten deine Nachrichten. SocialLite läuft heute auf iPhone und Android und deckt Snapchat Spotlight ab; Reelquit läuft nur auf Android, ist noch nicht bei Google Play, deckt Instagram (Reels, Entdecken, vorgeschlagene Beiträge), YouTube Shorts, Facebook Reels und „Für dich“ bei TikTok ab, braucht kein Konto und kostet 29,99 € im Jahr oder 9,99 € im Monat. Zu Quietfinch, ScrollSafe und ShortBlocker konnten wir am 6. Dezember 2026 keinen Google-Play-Eintrag prüfen.",
    "body": CMP_DE_BODY,
    "shots": [],
    "alts": {"en": "/guides/reelquit-vs-alternatives/"},
    "faq": [
        ("Welche App blockiert Reels, aber nicht die Nachrichten?", "Reelquit (Android, bald bei Google Play) und SocialLite (iPhone und Android) entfernen beide den Kurzvideo-Feed und behalten Nachrichten. Quietfinch, ScrollSafe und ShortBlocker konnten wir nicht prüfen."),
        ("Ist Reelquit kostenlos?", "Nein. Es kostet 29,99 € im Jahr (etwa 2,49 € im Monat) oder 9,99 € im Monat über Google Play. Google Play zeigt vor dem Kauf, ob es ein Einführungsangebot gibt."),
        ("Warum fehlen Angaben zu Quietfinch, ScrollSafe und ShortBlocker?", "Wir haben am 6. Dezember 2026 keinen Google-Play-Eintrag mit genau diesen Namen gefunden und veröffentlichen nichts, was wir nicht prüfen können."),
    ],
}

# =============================================================== 2b. Akku, Datenschutz, Umgehen (DE)
TRUST_DE_BODY = f"""
<p>Eine App, die deinen Bildschirm liest, sollte genau erklären können, was sie tut. Hier sind die Fragen, die vor der Installation von Reelquit gestellt werden, mit klaren Antworten, auch dort, wo Reelquit Grenzen hat. Die rechtlichen Details stehen in der <a href="/de/privacy/">Datenschutzerklärung</a>.</p>

<h2 id="bedienungshilfe">Wofür Reelquit die Bedienungshilfe nutzt</h2>
<p>Die Bedienungshilfe (Accessibility-Dienst) von Android ist der einzige Weg, wie eine App erkennen kann, welcher Bildschirm in einer anderen App offen ist. Reelquit nutzt sie für zwei Aufgaben:</p>
<ul>
<li><strong>In Instagram, YouTube, Facebook und TikTok</strong> erkennt sie, welcher Bildschirm offen ist, die Tab-Leiste und ein paar feste Beschriftungen. Erscheinen Reels, Entdecken oder vorgeschlagene Beiträge, Shorts oder „Für dich“, drückt sie Zurück, tippt auf einen anderen Tab, blendet den Tab aus oder deckt den Bereich ab.</li>
<li><strong>Für Tageslimits, Schlafmodus und Fokus</strong> prüft sie nur, welche App im Vordergrund ist, und legt einen Hinweis darüber, dessen Knopf dich zum Startbildschirm bringt.</li>
</ul>
<p>Sie liest oder speichert keine Nachrichten, Passwörter, Eingaben, Nutzernamen und keine Inhalte von Beiträgen oder Videos.</p>

<h2 id="daten">Was auf dem Handy bleibt und was nicht</h2>
<p>Alles, was die Bedienungshilfe sieht, wird im Arbeitsspeicher auf deinem Handy verarbeitet und sofort verworfen. Nichts davon geht an uns, an die Hersteller dieser Apps oder an andere. Auch Einstellungen, Antworten und Statistiken bleiben auf dem Handy, ein Konto gibt es nicht.</p>
<p>Der Vollständigkeit halber, was das Handy verlässt:</p>
<ul>
<li><strong>Blockier-Regeln:</strong> Die Apps ändern sich oft, deshalb lädt Reelquit signierte Regeln von unserem Server. Die Anfrage enthält App-Versionen und deine Sprache, aber nichts, das dich oder dein Gerät erkennt.</li>
<li><strong>Dein Abo:</strong> Google Play wickelt die Zahlung ab, RevenueCat prüft unter einer zufälligen, anonymen ID, ob dein Abo aktiv ist.</li>
<li><strong>Nur wenn du zustimmst:</strong> „Analyse und Werbemessung“ sendet Nutzungsereignisse an PostHog und App-Start- und Testphasen-Ereignisse an Meta. Das ist aus, solange du nicht zustimmst, und lässt sich unter Einstellungen › Datenschutz abschalten.</li>
</ul>

<h2 id="akku">Akku</h2>
<p>Wir haben keine Akku-Messungen veröffentlicht und nennen deshalb keine Zahl. Zur Bauweise: Android schickt Reelquit nur Ereignisse aus den Apps, die du schützt oder für die du ein Tageslimit, den Schlafmodus oder Fokus eingestellt hast. In allen anderen Apps bekommt der Dienst nichts und tut nichts. Steht Schlafmodus oder Fokus auf „alle Apps“, prüft er, welche App im Vordergrund ist. Es läuft keine Bildschirmaufnahme und kein Upload im Hintergrund.</p>
<p>Häufiger ist das umgekehrte Problem: Manche Handys beenden Hintergrund-Apps, um Akku zu sparen, und damit stoppt der Blocker. Reelquit zeigt dann eine Karte auf seinem Startbildschirm. Abhilfe schafft meist Einstellungen › Apps › Reelquit › Akku › „Uneingeschränkt“.</p>

<h2 id="wieder-oeffnen">Was passiert, wenn du Reels wieder öffnest</h2>
<p>Du wirst wieder zurückgeschickt, jedes Mal. Es gibt keinen Zähler, der abläuft, und keinen „nur dieses eine Mal“-Knopf. TikTok öffnet auf „Folge ich“ statt „Für dich“.</p>
<p>Zwei bewusste Ausnahmen: Ein Video, das dir jemand im Chat schickt, läuft trotzdem, der Feed dahinter bleibt zu. Und wenn du Scroll-Zeit eingestellt hast, läuft dieses kleine Tageskontingent erst, wenn du auf Start tippst, und endet, wenn es aufgebraucht ist.</p>

<h2 id="umgehen">Was Reelquit nicht verhindern kann</h2>
<p>Reelquit ist eine App zur Selbstkontrolle. Wer das Handy in der Hand hat, kann:</p>
<ul>
<li><strong>die App deinstallieren.</strong> Eine Deinstallations-Sperre gibt es nicht. (Deinstallieren kündigt das Abo nicht; kündige bei Google Play.)</li>
<li><strong>die Bedienungshilfe in den Android-Einstellungen ausschalten.</strong> Hard Mode blockiert das nie.</li>
<li><strong>Reels woanders ansehen,</strong> etwa im Browser. Reelquit wirkt in den Apps von Instagram, YouTube, Facebook und TikTok.</li>
</ul>
<p>Was Reelquit kann: deinen schwachen Momenten Reibung entgegensetzen. <strong>Hard Mode</strong> legt eine Wartezeit von 30 Sekunden bis „morgen“ vor jede Lockerung in der App, und <strong>Langsam senken</strong> bringt dein Kontingent über 7 oder 14 Tage auf null. Für die meisten geht es nicht um ein Schloss, das sich nicht öffnen lässt, sondern darum, dass der Feed nicht mehr einen Tipp entfernt ist.</p>
"""

TRUST_DE = {
    "lang": "de", "date": "2026-12-06",
    "path": "/de/ratgeber/akku-datenschutz-umgehen/",
    "title": "Reelquit: Akku, Datenschutz und Umgehen, ehrlich erklärt",
    "short": "Akku, Datenschutz, Umgehen",
    "desc": "Wofür Reelquit die Bedienungshilfe nutzt, was auf dem Handy bleibt, was zum Akku gilt, was beim erneuten Öffnen von Reels passiert und was es nicht kann.",
    "mins": 5,
    "answer": "Reelquit nutzt die Android-Bedienungshilfe nur, um in den geschützten Apps zu erkennen, welcher Bildschirm offen ist, und dich aus Reels, Shorts und „Für dich“ zurückzuschicken. Was sie sieht, bleibt im Arbeitsspeicher deines Handys, ein Konto gibt es nicht. Android weckt den Dienst nur für die Apps, die du ausgewählt hast. Öffnest du Reels erneut, wirst du jedes Mal zurückgeschickt. Deinstallieren oder das Ausschalten der Bedienungshilfe kann Reelquit nicht verhindern.",
    "body": TRUST_DE_BODY,
    "shots": [],
    "alts": {"en": "/guides/battery-privacy-bypass/"},
    "faq": [
        ("Verbraucht Reelquit viel Akku?", "Wir haben keine Messungen veröffentlicht und nennen keine Zahl. Android schickt Reelquit nur Ereignisse aus den Apps, die du schützt oder begrenzt; in anderen Apps tut der Dienst nichts."),
        ("Liest Reelquit meine Nachrichten?", "Nein. Es erkennt nur, welcher Bildschirm offen ist, und ein paar feste Beschriftungen. Nachrichten, Passwörter und Eingaben werden weder gelesen noch gespeichert, und nichts davon verlässt dein Handy."),
        ("Kann ich Reelquit umgehen?", "Ja, wenn du es wirklich willst: deinstallieren oder die Bedienungshilfe ausschalten. Hard Mode setzt eine Wartezeit vor Lockerungen in der App, sperrt aber nicht das Handy."),
        ("Was passiert, wenn ich Reels immer wieder öffne?", "Du wirst jedes Mal zurückgeschickt. Nur ein Video aus dem Chat oder selbst gestartete Scroll-Zeit läuft."),
    ],
}

POSTS3_EN = [CMP_EN, TRUST_EN]
POSTS3_DE = [CMP_DE, TRUST_DE]

import re as _re
for _a in POSTS3_EN + POSTS3_DE:
    _a["toc"] = _re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', _a["body"])

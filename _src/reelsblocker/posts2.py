"""Competitor-gap pages, 2026-12-04 (branch seo-1): local-language how-tos for DE (4), FR (1) and SV (1), written for the
phrases people there actually search ("Instagram Reels deaktivieren", "YouTube Shorts deaktivieren", "TikTok Für dich
ausschalten", "Reels Blocker App", "désactiver les Reels Instagram", "stänga av Reels på Instagram"). Same dict shape as
posts.py. App facts match the market pages (markets.py C[lang]["tbl"], ["how"], ["priv"])."""
from posts import figs, YT0, DW

HE = "https://heise.de/-11259997"
CLUBIC = "https://www.clubic.com/actualite-609247-youtube-laisse-enfin-desactiver-les-shorts-voici-le-reglage-qui-fait-disparaitre-le-fil.html"
SCROLLLESS = "https://play.google.com/store/apps/details?id=com.scrolless.app"
DW_DE = "https://support.google.com/android/answer/9346420?hl=de"
DW_FR = "https://support.google.com/android/answer/9346420?hl=fr"
DW_SV = "https://support.google.com/android/answer/9346420?hl=sv"
NOTIFY = "mailto:support@reelsblocker.app?subject=Notify%20me"

# =============================================================== DE 1: Instagram Reels deaktivieren
DE_IG_BODY = f"""
<p>Die kurze Antwort vorweg: In Instagram selbst kannst du Reels nicht abschalten. Es gibt keinen Schalter, der den Reels-Tab, die Reels im Feed oder die Entdecken-Seite entfernt. Was es gibt, sind Einstellungen, die Reels seltener machen, und Wege, nur den Reels-Teil zu sperren, während deine Nachrichten weiter funktionieren. Diese Seite zeigt beides für Android.</p>

<h2 id="geht-das">Kann man Reels in Instagram deaktivieren?</h2>
<p>Nein. Reels sind fester Teil der App und kommen mit jedem Update wieder, auch wenn du Instagram neu installierst, den Cache leerst oder eine alte Version suchst. Viele Anleitungen versprechen „Reels ausschalten in 2 Minuten“ und zeigen dann, wie man eigene Reels löscht. Das ist etwas anderes.</p>
<p>Realistisch hast du drei Wege: Reels mit Instagrams eigenen Einstellungen seltener machen, die ganze App mit Android begrenzen oder nur den Feed blockieren.</p>

<h2 id="instagram">Weg 1: Einstellungen in Instagram (kostenlos)</h2>
<h3>Feed auf „Gefolgt“ umstellen</h3>
<p>Tippe oben im Home-Feed auf das <strong>Instagram-Logo</strong> und wähle <strong>Gefolgt</strong>. Du siehst dann nur Beiträge von Accounts, denen du folgst, neueste zuerst. Beim nächsten Öffnen springt Instagram aber wieder auf „Für dich“ zurück, und der Reels-Tab bleibt einen Tipp entfernt.</p>
<h3>Vorgeschlagene Beiträge pausieren</h3>
<p>Bei einem vorgeschlagenen Beitrag auf die <strong>drei Punkte</strong> oder das <strong>X</strong> tippen. Instagram bietet an, vorgeschlagene Beiträge für 30 Tage zu pausieren. Hilft, muss aber immer wieder gemacht werden und betrifft weder Reels-Tab noch Entdecken.</p>
<h3>Tageslimit in Instagram</h3>
<p>Im Profil über das <strong>Menü</strong> (drei Striche) zu <strong>Zeitmanagement</strong> oder <strong>Verbrachte Zeit</strong>. Dort stellst du ein Tageslimit ein. Ist es erreicht, zeigt Instagram einen Hinweis, den du wegklicken kannst. Eine Erinnerung, keine Sperre.</p>
<div class="note-box"><p><strong>Menüs ändern sich.</strong> Instagram benennt Einstellungen oft um. Findest du etwas nicht, such in den Einstellungen nach „Zeit“ oder „vorgeschlagen“.</p></div>

<h2 id="android">Weg 2: Digital Wellbeing (kostenlos)</h2>
<p>Unter <strong>Einstellungen › Digital Wellbeing und Jugendschutzeinstellungen</strong> kannst du für Instagram einen <strong>App-Timer</strong> setzen (<a href="{DW_DE}" rel="noopener">Googles Hilfe</a>). Ist die Zeit um, wird die App bis Mitternacht pausiert. Das Problem: Der Timer zählt die ganze App. Zehn Minuten Chatten kosten genauso viel wie zehn Minuten Reels, und wenn er abläuft, sind auch deine DMs weg. Darum stellen viele den Timer nach ein paar Tagen höher oder ganz ab.</p>

<h2 id="blocker">Weg 3: Nur Reels sperren, DMs behalten</h2>
<p>Ein Feed-Blocker sperrt den Teil von Instagram, der kein Ende hat, und lässt den Rest in Ruhe. Reelquit macht das auf Android in der echten Instagram-App: Reels, Entdecken und vorgeschlagene Beiträge sind zu. Nachrichten, Storys, Suche, Posten und Beiträge von Leuten, denen du folgst, funktionieren weiter. Ein Reel, das dir jemand im Chat schickt, läuft trotzdem.</p>
<p>Du meldest dich bei Reelquit nirgends an und gibst dein Instagram-Passwort nicht ein. Die App nutzt die Bedienungshilfen von Android, erkennt damit den Reels-Bildschirm direkt auf deinem Handy und holt dich dort raus. Nachrichten, Passwörter und Fotos werden weder gespeichert noch gesendet.</p>
{figs(("ig-reels-off", "Instagram mit Reelquit: Der Chat geht auf, der Reels-Tab nicht."), ("rq-limits", "Gar keine Reels, oder ein paar Minuten am Tag, die du selbst startest."), lang="de")}
<h3>So richtest du es ein</h3>
<ol>
<li><strong>Reelquit installieren</strong>, sobald es bei Google Play ist (<a href="{NOTIFY}">Bescheid bekommen</a>).</li>
<li><strong>Bedienungshilfe erlauben</strong>, wenn die App fragt. Das dauert etwa eine Minute.</li>
<li><strong>Instagram auswählen</strong> und Reels, Entdecken und vorgeschlagene Beiträge eingeschaltet lassen.</li>
<li><strong>Scroll-Zeit festlegen</strong>: null für eine volle Sperre, oder bis zu 20 Minuten am Tag, die erst laufen, wenn du auf Start tippst.</li>
<li><strong>Akku-Optimierung für Reelquit ausschalten</strong>, wenn die App es vorschlägt, damit Android sie nicht im Hintergrund beendet.</li>
</ol>

<h2 id="vergleich">Welcher Weg passt zu dir?</h2>
<div class="tablewrap"><table>
<thead><tr><th scope="col">Weg</th><th scope="col">Reels weg?</th><th scope="col">DMs bleiben?</th><th scope="col">Kosten</th></tr></thead>
<tbody>
<tr><td>„Gefolgt“-Feed + Vorschläge pausieren</td><td>Nein, nur seltener</td><td>Ja</td><td>Kostenlos</td></tr>
<tr><td>Instagram-Tageslimit</td><td>Nein, nur ein Hinweis</td><td>Ja</td><td>Kostenlos</td></tr>
<tr><td>Digital-Wellbeing-Timer</td><td>Pausiert die ganze App</td><td>Nein, wenn die Zeit um ist</td><td>Kostenlos</td></tr>
<tr><td>Reelquit</td><td>Ja, dazu Entdecken und Vorschläge</td><td>Ja</td><td>29,99 € im Jahr oder 9,99 € im Monat</td></tr>
</tbody></table></div>
<p>Wenn du Reels nur selten öffnest, reichen vielleicht die Gratis-Einstellungen. Wenn du Instagram öffnest, um jemandem zu antworten, und eine halbe Stunde später noch scrollst, liegt das Problem im Feed selbst. Mehr dazu, warum das so ist, steht im Ratgeber zur <a href="/de/ratgeber/reels-sucht/">Reels-Sucht</a>.</p>
"""

DE_IG = {
    "lang": "de", "date": "2026-12-04",
    "path": "/de/ratgeber/instagram-reels-deaktivieren/",
    "title": "Instagram Reels deaktivieren: Was auf Android wirklich geht",
    "short": "Instagram Reels deaktivieren",
    "desc": "Instagram hat keinen Schalter gegen Reels. Was die Einstellungen wirklich bringen, was Digital Wellbeing kann und wie du nur Reels sperrst und DMs behältst.",
    "mins": 5,
    "answer": "In Instagram selbst lassen sich Reels nicht deaktivieren. Du kannst sie seltener machen (Feed auf „Gefolgt“, vorgeschlagene Beiträge 30 Tage pausieren, Tageslimit) oder Instagram mit Digital Wellbeing ganz pausieren, dann sind aber auch deine Nachrichten weg. Um nur Reels, Entdecken und vorgeschlagene Beiträge zu sperren und DMs zu behalten, brauchst du auf Android einen Feed-Blocker wie Reelquit.",
    "body": DE_IG_BODY,
    "shots": ["ig-reels-off", "rq-limits"],
    "alts": {"en": "/guides/block-instagram-reels-android/", "fr": "/fr/guides/desactiver-reels-instagram/", "sv": "/sv/guider/stang-av-reels-instagram/"},
    "faq": [
        ("Kann ich den Reels-Tab aus Instagram entfernen?", "Nicht mit Instagrams Einstellungen. Ein Blocker wie Reelquit sorgt auf Android dafür, dass der Reels-Tab dich zurückschickt, statt den Feed zu öffnen."),
        ("Hilft es, Instagram neu zu installieren?", "Nein. Reels sind in jeder aktuellen Version enthalten und kommen nach jeder Neuinstallation und jedem Update wieder."),
        ("Sehe ich noch Reels, die mir Freunde schicken?", "Ja. Mit Reelquit läuft ein Reel aus dem Chat ganz normal. Gesperrt ist nur der Feed."),
        ("Merkt Instagram, dass ich Reels blockiere?", "Nein. Reelquit arbeitet auf deinem Handy, meldet sich nicht bei Instagram an und ändert nichts an deinem Account."),
        ("Brauche ich ein Konto?", "Nein. Reelquit hat keine Registrierung. Einstellungen und Statistik bleiben auf deinem Handy."),
    ],
}

# =============================================================== DE 2: YouTube Shorts deaktivieren
DE_YT_BODY = f"""
<p>Seit April 2026 gibt es zum ersten Mal einen offiziellen Weg: In der YouTube-App kannst du das Limit für den Shorts-Feed auf 0 Minuten setzen. Das hilft viel, schaltet Shorts aber nicht komplett ab. Hier steht, wie es geht, was danach noch durchrutscht und was du dagegen tun kannst.</p>

<h2 id="null-minuten">Shorts-Limit auf 0 Minuten stellen</h2>
<ol>
<li>Tippe in der YouTube-App auf dein <strong>Profilbild</strong> und dann auf das <strong>Zahnrad</strong> für die Einstellungen.</li>
<li>Öffne <strong>Zeitmanagement</strong> (je nach Version anders benannt) und such das <strong>Limit für den Shorts-Feed</strong>.</li>
<li>Wähle <strong>0 Minuten</strong> und starte YouTube neu.</li>
</ol>
<p>Laut <a href="{HE}" rel="noopener">heise online</a> lag das kleinste Limit vorher bei 15 Minuten. YouTube hat die Option zuerst für betreute Konten freigeschaltet und dann für alle ausgerollt, sie kann also auf manchen Handys noch fehlen. Auf der Website und in der TV-App gibt es sie nicht.</p>

<h2 id="was-bleibt">Was das 0-Minuten-Limit nicht abdeckt</h2>
<ul>
<li><strong>Shorts im Abo-Feed.</strong> Kanäle, die du abonniert hast, zeigen ihre Shorts weiter unter „Abos“ (<a href="{YT0}" rel="noopener">9to5Google</a>).</li>
<li><strong>Einzelne Shorts.</strong> Tippst du auf ein Short, etwa in der Suche, öffnet es sich trotzdem.</li>
<li><strong>Das Limit selbst.</strong> Es ist eine Einstellung. Wer abends müde ist, stellt sie in drei Tipps wieder hoch.</li>
</ul>
<p>Für viele reicht das 0-Minuten-Limit. Wenn nicht, gibt es zwei weitere Wege.</p>

<h2 id="android">Digital Wellbeing: YouTube ganz begrenzen</h2>
<p>Unter <strong>Einstellungen › Digital Wellbeing und Jugendschutzeinstellungen</strong> setzt du einen <strong>App-Timer</strong> für YouTube (<a href="{DW_DE}" rel="noopener">Googles Hilfe</a>). Ein Timer unterscheidet aber nicht zwischen einem Short und einem Vortrag. Wer YouTube zum Lernen, Arbeiten oder für Musik nutzt, wird von einem knappen Timer ausgebremst, und ein großzügiger hält die Shorts nicht auf.</p>

<h2 id="blocker">Shorts komplett sperren, YouTube behalten</h2>
<p>Reelquit sperrt auf Android den Shorts-Tab und den Shorts-Player. Normale Videos, Abos und Suche funktionieren wie immer. Öffnet sich ein Shorts-Bildschirm, erkennt Reelquit ihn direkt auf deinem Handy, holt dich zurück und schaltet ein laufendes Short stumm. Was du schaust, wird nirgends gespeichert oder hingeschickt, und du brauchst kein Konto.</p>
<p>Weil Reelquit auch Instagram Reels, Facebook Reels und „Für dich“ bei TikTok abdeckt, musst du nicht für jede App eine eigene Lösung suchen.</p>
{figs(("rq-limits", "Shorts auf null, oder ein paar Minuten am Tag, die langsam weniger werden."), ("rq-stats", "Die Statistik zählt blockierte Versuche und die gesparte Zeit."), lang="de")}

<h2 id="vergleich">Die Wege im Vergleich</h2>
<div class="tablewrap"><table>
<thead><tr><th scope="col">Weg</th><th scope="col">Shorts</th><th scope="col">Lange Videos</th><th scope="col">Kosten</th></tr></thead>
<tbody>
<tr><td>Shorts-Limit 0 Minuten</td><td>Weg von der Startseite, bleiben in Abos</td><td>Nicht betroffen</td><td>Kostenlos</td></tr>
<tr><td>Digital-Wellbeing-Timer</td><td>Pausiert ganz YouTube</td><td>Auch pausiert</td><td>Kostenlos</td></tr>
<tr><td>Reelquit</td><td>Tab und Player gesperrt</td><td>Laufen normal</td><td>29,99 € im Jahr oder 9,99 € im Monat</td></tr>
</tbody></table></div>
<p>Unser Tipp: Stell zuerst das Limit auf 0 Minuten. Wenn du nach einer Woche merkst, dass du über die Abos oder die Suche doch wieder in Shorts landest, sperr den Feed.</p>
"""

DE_YT = {
    "lang": "de", "date": "2026-12-04",
    "path": "/de/ratgeber/youtube-shorts-deaktivieren/",
    "title": "YouTube Shorts deaktivieren: 0-Minuten-Limit und was bleibt",
    "short": "YouTube Shorts deaktivieren",
    "desc": "So stellst du das Shorts-Limit in YouTube auf 0 Minuten, was es nicht abdeckt (Abos, einzelne Shorts) und wie du Shorts auf Android ganz sperrst.",
    "mins": 4,
    "answer": "Seit April 2026 kannst du in der YouTube-App das Limit für den Shorts-Feed auf 0 Minuten setzen (Profilbild › Einstellungen › Zeitmanagement). Shorts verschwinden dann von der Startseite, bleiben aber im Abo-Feed, einzelne Shorts öffnen sich weiter und das Limit lässt sich jederzeit wieder hochsetzen. Um Shorts-Tab und Shorts-Player auf Android ganz zu sperren und normale Videos zu behalten, hilft ein Blocker wie Reelquit.",
    "body": DE_YT_BODY,
    "shots": ["rq-limits", "rq-stats"],
    "alts": {"en": "/guides/turn-off-youtube-shorts-android/"},
    "faq": [
        ("Kann man YouTube Shorts dauerhaft ausschalten?", "Nicht ganz. Das 0-Minuten-Limit nimmt Shorts von der Startseite, aber nicht aus dem Abo-Feed, und es lässt sich wieder ändern. Ein Blocker wie Reelquit sperrt Tab und Player auf Android."),
        ("Warum finde ich das 0-Minuten-Limit nicht?", "YouTube hat die Option schrittweise ausgerollt. Aktualisiere die App und such in den Einstellungen nach „Zeit“ oder „Shorts“."),
        ("Entfernt YouTube Premium die Shorts?", "Nein. Premium entfernt Werbung und bringt Hintergrundwiedergabe und Downloads, Shorts bleiben."),
        ("Kann ich ein Short ansehen, das mir jemand schickt?", "Ja. Ein Video, das dir jemand schickt, läuft auch mit Reelquit."),
        ("Funktioniert das auch am Fernseher oder im Browser?", "Das 0-Minuten-Limit gibt es nur in den Handy-Apps. Reelquit läuft ebenfalls nur auf Android-Handys."),
    ],
}

# =============================================================== DE 3: TikTok Für dich ausschalten
DE_TT_BODY = f"""
<p>„Für dich“ ist die Seite, auf der TikTok startet, und sie ist darauf gebaut, dass du weiterwischst. Viele nutzen TikTok aber eigentlich für ein paar Creator, für Nachrichten an Freunde oder um eigene Videos zu posten. Für sie ist „Für dich“ genau der Teil, der zu viel Zeit frisst.</p>

<h2 id="geht-das">Kann man „Für dich“ in TikTok ausschalten?</h2>
<p>Nein. „Für dich“ ist TikToks Haupt-Feed und öffnet sich immer zuerst. Es gibt keine Einstellung, die ihn ausblendet oder TikTok auf „Folge ich“ starten lässt. TikTok bietet nur Wege, den Feed zu verändern und die Zeit in der App zu begrenzen.</p>

<h2 id="tiktok">Was TikTok selbst anbietet</h2>
<h3>Auf „Folge ich“ wechseln</h3>
<p>Oben auf dem Startbildschirm auf <strong>Folge ich</strong> tippen. Du siehst dann nur Videos von Accounts, denen du folgst. Beim nächsten Öffnen startet TikTok aber wieder auf „Für dich“.</p>
<h3>Tägliche Bildschirmzeit</h3>
<p>Unter <strong>Profil › Menü › Einstellungen und Datenschutz › Bildschirmzeit</strong> (je nach Version auch „Digital Wellbeing“) stellst du ein Tageslimit ein. Ist es erreicht, fragt TikTok nach einem Code, um weiterzuschauen. Den Code kennst du selbst, die Hürde ist also klein.</p>
<h3>Feed zurücksetzen</h3>
<p>Unter <strong>Inhaltseinstellungen</strong> kannst du den „Für dich“-Feed aktualisieren, also die Empfehlungen neu starten, und Stichwörter filtern. Das ändert, was im Feed kommt, aber nicht, wie lange du drinbleibst.</p>
<div class="note-box"><p><strong>Menüs ändern sich.</strong> TikToks Einstellungen unterscheiden sich je nach Version und Land. Such unter „Einstellungen und Datenschutz“ nach „Bildschirmzeit“ oder „Inhalt“.</p></div>

<h2 id="android">Digital Wellbeing</h2>
<p>Ein App-Timer in <strong>Einstellungen › Digital Wellbeing und Jugendschutzeinstellungen</strong> pausiert TikTok bis Mitternacht, wenn die Zeit um ist (<a href="{DW_DE}" rel="noopener">Googles Hilfe</a>). Anders als TikToks eigenes Limit lässt er sich nicht mit einem Code wegklicken. Dafür sind dann auch Nachrichten und Posten gesperrt.</p>

<h2 id="blocker">„Für dich“ sperren, den Rest behalten</h2>
<p>Reelquit sperrt auf Android den „Für dich“-Feed von TikTok. „Folge ich“, Nachrichten, Suche und Posten funktionieren weiter. Öffnet TikTok „Für dich“, erkennt Reelquit das direkt auf deinem Handy, wechselt weg oder deckt den Feed ab und schaltet das laufende Video stumm. Du brauchst kein Konto, und nichts von dem, was du siehst, wird gespeichert oder gesendet.</p>
<p>Manche Blocker im Play Store schließen TikTok einfach komplett. Wenn du TikTok für Nachrichten oder eigene Videos brauchst, ist das zu viel.</p>
<figure class="shot"><img src="/assets/shots/tt-following-2-405.webp" srcset="/assets/shots/tt-following-2-405.webp 405w, /assets/shots/tt-following-2.webp 810w" sizes="(max-width:720px) 70vw, 260px" alt="TikTok auf Android mit Reelquit: Die App öffnet auf „Folge ich“ statt „Für dich“" width="810" height="1800" loading="lazy" decoding="async"><figcaption>TikTok mit Reelquit: Die App bleibt auf „Folge ich“.</figcaption></figure>

<h2 id="vergleich">Die Wege im Vergleich</h2>
<div class="tablewrap"><table>
<thead><tr><th scope="col">Weg</th><th scope="col">„Für dich“</th><th scope="col">Nachrichten und Posten</th><th scope="col">Kosten</th></tr></thead>
<tbody>
<tr><td>„Folge ich“ antippen</td><td>Bis zum nächsten Öffnen</td><td>Gehen</td><td>Kostenlos</td></tr>
<tr><td>TikTok-Bildschirmzeit</td><td>Code-Abfrage nach dem Limit</td><td>Gehen bis zum Limit</td><td>Kostenlos</td></tr>
<tr><td>Digital-Wellbeing-Timer</td><td>Ganze App pausiert</td><td>Auch pausiert</td><td>Kostenlos</td></tr>
<tr><td>Reelquit</td><td>Gesperrt</td><td>Gehen</td><td>29,99 € im Jahr oder 9,99 € im Monat</td></tr>
</tbody></table></div>
"""

DE_TT = {
    "lang": "de", "date": "2026-12-04",
    "path": "/de/ratgeber/tiktok-fuer-dich-ausschalten/",
    "title": "TikTok „Für dich“ ausschalten: Was geht und was nicht",
    "short": "TikTok „Für dich“ ausschalten",
    "desc": "TikTok hat keinen Schalter gegen den „Für dich“-Feed. Was die Einstellungen bringen, was Android kann und wie du „Für dich“ sperrst, ohne TikTok zu löschen.",
    "mins": 4,
    "answer": "In TikTok lässt sich „Für dich“ nicht ausschalten, die App startet immer dort. Du kannst auf „Folge ich“ wechseln (bis zum nächsten Öffnen), eine tägliche Bildschirmzeit mit Code-Abfrage setzen oder den Feed zurücksetzen. Ein Digital-Wellbeing-Timer pausiert die ganze App. Um nur „Für dich“ zu sperren und Nachrichten, Suche und Posten zu behalten, gibt es auf Android Feed-Blocker wie Reelquit.",
    "body": DE_TT_BODY,
    "shots": ["tt-following"],
    "alts": {"en": "/guides/stop-tiktok-for-you-feed/"},
    "faq": [
        ("Kann TikTok direkt auf „Folge ich“ starten?", "Nein, TikTok öffnet immer „Für dich“. Mit Reelquit auf Android landest du stattdessen auf „Folge ich“."),
        ("Hilft es, den „Für dich“-Feed zurückzusetzen?", "Es ändert, welche Videos kommen, für eine Weile. Wie lange du schaust, ändert es nicht. Der Feed lernt dich schnell wieder kennen."),
        ("Kann ich TikTok-Nachrichten weiter nutzen?", "Ja. Reelquit sperrt nur „Für dich“. Nachrichten, Suche, Posten und „Folge ich“ funktionieren."),
        ("Gibt es Reelquit für das iPhone?", "Noch nicht. Reelquit läuft auf Android 8.0 oder neuer. Für die iPhone-Version gibt es eine Warteliste auf der Startseite."),
    ],
}

# =============================================================== DE 4: Reels-Blocker-App Android
DE_APP_BODY = f"""
<p>Wer „Reels Blocker“ im Play Store sucht, findet Dutzende Apps mit fast gleichen Namen. Die meisten sind klein und neu, und die Beschreibungen sagen oft nicht klar, was sie wirklich sperren. Diese Checkliste hilft dir, eine App zu finden, die zu deinem Alltag passt. Reelquit ist unsere App, sie kommt am Ende vor. Die Fragen gelten aber für jede App.</p>

<h2 id="frage-1">1. Sperrt die App nur den Feed oder die ganze App?</h2>
<p>Das ist die wichtigste Frage. Einige Blocker schließen Instagram oder TikTok komplett, sobald du sie öffnest. Dann sind auch deine Nachrichten weg, und nach ein paar Tagen schaltest du den Blocker wieder ab. Achte darauf, dass in der Beschreibung steht, dass Nachrichten, Storys und Suche weiter funktionieren.</p>

<h2 id="frage-2">2. Welche Apps deckt sie ab?</h2>
<p>Viele Blocker kümmern sich nur um Instagram Reels und YouTube Shorts. Wenn du auch bei Facebook Reels oder „Für dich“ bei TikTok hängen bleibst, brauchst du eine App, die diese ausdrücklich nennt. Sonst wandert die Gewohnheit einfach in die nächste App.</p>

<h2 id="frage-3">3. Läuft sie in der echten App?</h2>
<p>Auf Android arbeiten die meisten Feed-Blocker mit den <strong>Bedienungshilfen</strong>. Sie erkennen den Reels-Bildschirm in der echten Instagram-App und holen dich dort raus. Andere Apps zeigen Instagram als Webseite in ihrer eigenen App. Dann meldest du dich dort mit deinem Instagram-Passwort an, und manche Funktionen fehlen. Lies nach, welchen Weg die App geht.</p>

<h2 id="frage-4">4. Brauchst du ein Konto, und was passiert mit deinen Daten?</h2>
<p>Ein Feed-Blocker muss nicht wissen, wer du bist. Gute Apps funktionieren ohne Registrierung und speichern nichts von dem, was du liest. Die Datenschutzerklärung sollte klar sagen, wofür die Bedienungshilfen genutzt werden und dass Nachrichten nicht gespeichert werden.</p>

<h2 id="frage-5">5. Wie leicht lässt sie sich austricksen?</h2>
<p>Ein Blocker, den du abends mit zwei Tipps abschaltest, hilft wenig. Achte auf eine Wartezeit vor dem Lockern der Einstellungen, einen Schlafmodus mit festem Zeitplan und eine Warnung, wenn Android die App im Hintergrund beendet.</p>

<h2 id="frage-6">6. Was kostet sie wirklich?</h2>
<p>Manche Apps sind kostenlos und zeigen Werbung, andere kosten ein Abo. Schau auf den Preis nach einem eventuellen Angebot und darauf, wo du kündigst. Bei Abos über Google Play kündigst du dort, Deinstallieren allein beendet das Abo nicht.</p>

<h2 id="reelquit">Wie Reelquit diese Fragen beantwortet</h2>
<div class="tablewrap"><table>
<thead><tr><th scope="col">Frage</th><th scope="col">Reelquit</th></tr></thead>
<tbody>
<tr><td>Nur Feed oder ganze App?</td><td>Nur der Feed. Nachrichten, Storys, Suche, Posten und Beiträge von Leuten, denen du folgst, bleiben.</td></tr>
<tr><td>Welche Apps?</td><td>Instagram (Reels, Entdecken, vorgeschlagene Beiträge), YouTube Shorts, Facebook Reels, TikTok „Für dich“</td></tr>
<tr><td>Echte App?</td><td>Ja, über die Bedienungshilfen. Kein Instagram-Login in Reelquit.</td></tr>
<tr><td>Konto und Daten?</td><td>Kein Konto. Nachrichten, Passwörter und Fotos werden nie gespeichert oder gesendet.</td></tr>
<tr><td>Schwer auszutricksen?</td><td>Hard Mode (Wartezeit von 30 Sekunden bis „morgen“), Schlafmodus, Warnung, wenn der Schutz ausfällt</td></tr>
<tr><td>Preis?</td><td>29,99 € im Jahr oder 9,99 € im Monat, jederzeit in Google Play kündbar</td></tr>
<tr><td>Was fehlt?</td><td>Kein iPhone (Warteliste), kein Snapchat, noch nicht bei Google Play</td></tr>
</tbody></table></div>
{figs(("ig-reels-off", "Instagram mit Reelquit: Chats gehen, Reels nicht."), ("rq-limits", "Limits: keine Reels oder ein kleines Tageskontingent."), lang="de")}
<p>Es gibt andere Android-Apps, die Ähnliches versprechen, zum Beispiel <a href="{SCROLLLESS}" rel="noopener">Scrolless</a>, das laut Play-Store-Eintrag ohne Konto auskommt und auch Snapchat nennt. Probier aus, was zu dir passt. Wenn du vergleichen willst, wie sich Reelquit von SocialLite unterscheidet, lies den <a href="/de/ratgeber/sociallite-alternative/">Vergleich</a>.</p>
"""

DE_APP = {
    "lang": "de", "date": "2026-12-04",
    "path": "/de/ratgeber/reels-blocker-app-android/",
    "title": "Reels-Blocker-App für Android: 6 Fragen vor dem Download",
    "short": "Reels-Blocker-App für Android",
    "desc": "Woran du eine gute Reels-Blocker-App für Android erkennst: nur Feed statt ganze App, welche Apps, echte App statt Webansicht, kein Konto, fairer Preis.",
    "mins": 5,
    "answer": "Eine gute Reels-Blocker-App für Android sperrt nur den Feed und lässt Nachrichten, Storys und Suche in Ruhe, nennt alle Apps, in denen du hängen bleibst (Instagram, YouTube, TikTok, Facebook), läuft in der echten App statt in einer Webansicht, braucht kein Konto und lässt sich nicht mit zwei Tipps abschalten. Reelquit erfüllt diese Punkte, gibt es aber nur für Android und noch nicht bei Google Play.",
    "body": DE_APP_BODY,
    "shots": ["ig-reels-off", "rq-limits"],
    "faq": [
        ("Gibt es eine kostenlose Reels-Blocker-App?", "Ja, einige kostenlose Apps mit Werbung. Prüf genau, ob sie nur den Feed sperren oder die ganze App, und was mit deinen Daten passiert."),
        ("Warum brauchen Reels-Blocker die Bedienungshilfen?", "Nur so kann eine Android-App erkennen, welcher Bildschirm in einer anderen App offen ist. Seriöse Apps nutzen das nur dafür und erklären es in der Datenschutzerklärung."),
        ("Funktioniert ein Reels-Blocker auch auf dem iPhone?", "iPhone-Apps arbeiten anders, weil iOS keine Bedienungshilfen für andere Apps freigibt. Reelquit gibt es nur für Android, für das iPhone gibt es eine Warteliste."),
        ("Kann Instagram mein Konto sperren, wenn ich einen Blocker nutze?", "Ein Blocker, der in der echten App arbeitet und sich nicht bei Instagram anmeldet, ändert nichts an deinem Konto. Bei Apps, in denen du dich mit deinem Instagram-Passwort anmeldest, ist das anders."),
    ],
}

# =============================================================== FR: Désactiver les Reels Instagram
FR_IG_BODY = f"""
<p>Réponse courte : Instagram ne permet pas de désactiver les Reels. Aucun réglage ne retire l’onglet Reels, les Reels du fil ou la page Explorer. On peut en voir moins, ou bloquer seulement la partie Reels tout en gardant ses messages. Voici ce qui marche vraiment sur Android.</p>

<h2 id="possible">Peut-on désactiver les Reels sur Instagram ?</h2>
<p>Non. Les Reels font partie de l’appli et reviennent à chaque mise à jour, même après une réinstallation ou en vidant le cache. Beaucoup de tutos promettent de « supprimer les Reels » et montrent en fait comment supprimer ses propres Reels publiés. Ce n’est pas la même chose.</p>

<h2 id="reglages">Option 1 : les réglages d’Instagram (gratuit)</h2>
<h3>Passer le fil sur « Abonnements »</h3>
<p>Touche le <strong>logo Instagram</strong> en haut du fil et choisis <strong>Abonnements</strong>. Tu ne vois que les comptes que tu suis, du plus récent au plus ancien. Mais Instagram revient au fil « Pour toi » à chaque ouverture, et l’onglet Reels reste à un clic.</p>
<h3>Mettre en pause les publications suggérées</h3>
<p>Sur une publication suggérée, touche les <strong>trois points</strong> ou le <strong>X</strong>. Instagram propose de mettre les suggestions en pause pendant 30 jours. Utile, mais à refaire, et ça ne touche ni l’onglet Reels ni Explorer.</p>
<h3>Limite quotidienne</h3>
<p>Dans ton profil, ouvre le <strong>menu</strong> puis <strong>Gestion du temps</strong> (ou « Temps passé »). Une fois la limite atteinte, Instagram affiche un rappel que tu peux fermer. C’est un rappel, pas un blocage.</p>
<div class="note-box"><p><strong>Les menus changent.</strong> Instagram renomme souvent ses réglages. Si tu ne trouves pas, cherche « temps » ou « suggéré » dans les paramètres.</p></div>

<h2 id="android">Option 2 : Bien-être numérique (gratuit)</h2>
<p>Dans <strong>Paramètres › Bien-être numérique et contrôle parental</strong>, tu peux mettre un <strong>minuteur</strong> sur Instagram (<a href="{DW_FR}" rel="noopener">aide Google</a>). Quand le temps est écoulé, l’appli est en pause jusqu’à minuit. Le problème : le minuteur compte toute l’appli. Dix minutes de discussion coûtent autant que dix minutes de Reels, et une fois le temps écoulé, tes messages sont bloqués aussi.</p>

<h2 id="bloqueur">Option 3 : bloquer les Reels, garder les messages</h2>
<p>Reelquit bloque sur Android les Reels, Explorer et les publications suggérées, directement dans la vraie appli Instagram. Les messages, les stories, la recherche, la publication et les posts des comptes que tu suis continuent de marcher. Un Reel qu’un ami t’envoie se lit quand même.</p>
<p>Pas de compte à créer, et tu ne tapes jamais ton mot de passe Instagram dans Reelquit. L’appli utilise l’Accessibilité d’Android pour reconnaître l’écran Reels sur ton téléphone et t’en faire sortir. Tes messages, mots de passe et photos ne sont jamais enregistrés ni envoyés. Reelquit bloque aussi les Shorts YouTube, les Reels Facebook et « Pour toi » sur TikTok.</p>
{figs(("ig-reels-off", "Instagram avec Reelquit : la discussion s’ouvre, l’onglet Reels non."), ("rq-limits", "Zéro Reel, ou quelques minutes par jour que tu lances toi-même."), lang="fr")}

<h2 id="comparatif">Quelle option choisir ?</h2>
<div class="tablewrap"><table>
<thead><tr><th scope="col">Option</th><th scope="col">Plus de Reels ?</th><th scope="col">Messages gardés ?</th><th scope="col">Prix</th></tr></thead>
<tbody>
<tr><td>Fil « Abonnements » + pause des suggestions</td><td>Non, moins souvent</td><td>Oui</td><td>Gratuit</td></tr>
<tr><td>Limite Instagram</td><td>Non, rappel seulement</td><td>Oui</td><td>Gratuit</td></tr>
<tr><td>Minuteur Bien-être numérique</td><td>Toute l’appli en pause</td><td>Non, une fois le temps écoulé</td><td>Gratuit</td></tr>
<tr><td>Reelquit</td><td>Oui, avec Explorer et suggestions</td><td>Oui</td><td>29,99 € par an ou 9,99 € par mois</td></tr>
</tbody></table></div>
<p>Si tu ouvres les Reels de temps en temps, les réglages gratuits peuvent suffire. Si tu ouvres Instagram pour répondre à quelqu’un et que tu scrolles encore une demi-heure plus tard, le problème vient du fil lui-même.</p>
"""

FR_IG = {
    "lang": "fr", "date": "2026-12-04",
    "path": "/fr/guides/desactiver-reels-instagram/",
    "title": "Désactiver les Reels Instagram sur Android : ce qui marche",
    "short": "Désactiver les Reels Instagram",
    "desc": "Instagram ne permet pas de désactiver les Reels. Ce que font vraiment les réglages et Bien-être numérique, et comment bloquer les Reels en gardant tes messages.",
    "mins": 5,
    "answer": "Instagram ne permet pas de désactiver les Reels. Tu peux en voir moins (fil « Abonnements », pause des publications suggérées pendant 30 jours, limite quotidienne) ou mettre toute l’appli en pause avec Bien-être numérique, mais tes messages sont alors bloqués aussi. Pour bloquer seulement les Reels, Explorer et les suggestions en gardant tes messages, il faut sur Android un bloqueur de fil comme Reelquit.",
    "body": FR_IG_BODY,
    "shots": ["ig-reels-off", "rq-limits"],
    "alts": {"en": "/guides/block-instagram-reels-android/", "de": "/de/ratgeber/instagram-reels-deaktivieren/", "sv": "/sv/guider/stang-av-reels-instagram/"},
    "faq": [
        ("Peut-on supprimer l’onglet Reels d’Instagram ?", "Pas avec les réglages d’Instagram. Sur Android, un bloqueur comme Reelquit fait que l’onglet Reels te renvoie en arrière au lieu d’ouvrir le fil."),
        ("Réinstaller Instagram enlève-t-il les Reels ?", "Non. Les Reels sont dans toutes les versions actuelles et reviennent après chaque réinstallation ou mise à jour."),
        ("Je vois encore les Reels qu’on m’envoie ?", "Oui. Avec Reelquit, un Reel reçu dans une discussion se lit normalement. Seul le fil est bloqué."),
        ("Faut-il créer un compte ?", "Non. Reelquit n’a pas d’inscription. Réglages et stats restent sur ton téléphone."),
        ("Ça marche sur iPhone ?", "Pas encore. Reelquit fonctionne sur Android 8.0 ou plus récent. Une liste d’attente iPhone est ouverte sur la page d’accueil."),
    ],
}

# =============================================================== SV: Stänga av Reels på Instagram
SV_IG_BODY = f"""
<p>Kort svar: det går inte att stänga av Reels i Instagram. Det finns ingen inställning som tar bort Reels-fliken, Reels i flödet eller Utforska. Men du kan se färre, eller blockera bara Reels-delen och behålla dina meddelanden. Så här fungerar det på Android.</p>

<h2 id="gar-det">Kan man stänga av Reels på Instagram?</h2>
<p>Nej. Reels är en fast del av appen och kommer tillbaka med varje uppdatering, även om du installerar om Instagram eller rensar cacheminnet. Många guider lovar att du kan ”ta bort Reels” men visar sedan hur du raderar dina egna Reels. Det är inte samma sak.</p>

<h2 id="instagram">Alternativ 1: Instagrams egna inställningar (gratis)</h2>
<h3>Byt flödet till Följer</h3>
<p>Tryck på <strong>Instagram-loggan</strong> högst upp i flödet och välj <strong>Följer</strong>. Då ser du bara inlägg från konton du följer, nyast först. Men nästa gång du öppnar appen är du tillbaka i ”För dig”, och Reels-fliken är ett tryck bort.</p>
<h3>Pausa föreslagna inlägg</h3>
<p>Tryck på de <strong>tre prickarna</strong> eller <strong>X</strong> på ett föreslaget inlägg. Instagram erbjuder att pausa förslag i 30 dagar. Bra, men det måste göras om och påverkar varken Reels-fliken eller Utforska.</p>
<h3>Daglig gräns</h3>
<p>Öppna <strong>menyn</strong> i din profil och leta efter <strong>Tidshantering</strong> eller ”Tid du lagt”. När gränsen nås visar Instagram en påminnelse som du kan stänga. Det är en knuff, inte ett lås.</p>
<div class="note-box"><p><strong>Menyerna flyttar.</strong> Instagram byter ofta namn på inställningar. Sök efter ”tid” eller ”föreslagna” i inställningarna om du inte hittar.</p></div>

<h2 id="android">Alternativ 2: Digitalt välmående (gratis)</h2>
<p>Under <strong>Inställningar › Digitalt välmående och föräldrakontroll</strong> kan du sätta en <strong>apptimer</strong> för Instagram (<a href="{DW_SV}" rel="noopener">Googles hjälp</a>). När tiden är slut pausas appen till midnatt. Problemet är att timern räknar hela appen. Tio minuter i chatten kostar lika mycket som tio minuter Reels, och när tiden är slut försvinner dina meddelanden också.</p>

<h2 id="blockerare">Alternativ 3: Blockera Reels, behåll meddelandena</h2>
<p>Reelquit blockerar Reels, Utforska och föreslagna inlägg på Android, direkt i den riktiga Instagram-appen. Meddelanden, stories, sök, att lägga upp och inlägg från dem du följer fungerar som vanligt. En Reel som en kompis skickar spelas ändå.</p>
<p>Du skapar inget konto och skriver aldrig in ditt Instagram-lösenord i Reelquit. Appen använder Androids tillgänglighetstjänst för att känna igen Reels-skärmen på telefonen och ta dig därifrån. Meddelanden, lösenord och bilder sparas aldrig och skickas ingenstans. Reelquit blockerar också YouTube Shorts, Facebook Reels och ”För dig” på TikTok.</p>
{figs(("ig-reels-off", "Instagram med Reelquit: chatten öppnas, Reels-fliken inte."), ("rq-limits", "Inga Reels, eller några minuter om dagen som du startar själv."), lang="sv")}

<h2 id="jamforelse">Vilket alternativ passar dig?</h2>
<div class="tablewrap"><table>
<thead><tr><th scope="col">Alternativ</th><th scope="col">Reels borta?</th><th scope="col">Meddelanden kvar?</th><th scope="col">Pris</th></tr></thead>
<tbody>
<tr><td>Följer-flödet + pausa förslag</td><td>Nej, bara färre</td><td>Ja</td><td>Gratis</td></tr>
<tr><td>Instagrams dagliga gräns</td><td>Nej, bara en påminnelse</td><td>Ja</td><td>Gratis</td></tr>
<tr><td>Apptimer i Digitalt välmående</td><td>Hela appen pausas</td><td>Nej, när tiden är slut</td><td>Gratis</td></tr>
<tr><td>Reelquit</td><td>Ja, plus Utforska och förslag</td><td>Ja</td><td>29,99 € per år eller 9,99 € i månaden</td></tr>
</tbody></table></div>
<p>Google Play visar priset i kronor innan du betalar. Öppnar du Reels bara ibland räcker kanske de gratis inställningarna. Öppnar du Instagram för att svara någon och scrollar fortfarande en halvtimme senare, är det flödet som är problemet.</p>
"""

SV_IG = {
    "lang": "sv", "date": "2026-12-04",
    "path": "/sv/guider/stang-av-reels-instagram/",
    "title": "Stänga av Reels på Instagram (Android): så fungerar det",
    "short": "Stänga av Reels på Instagram",
    "desc": "Det går inte att stänga av Reels i Instagram. Vad inställningarna faktiskt gör, vad Digitalt välmående kan och hur du blockerar Reels men behåller meddelandena.",
    "mins": 5,
    "answer": "Det går inte att stänga av Reels i Instagram. Du kan se färre (Följer-flödet, pausa föreslagna inlägg i 30 dagar, daglig gräns) eller pausa hela appen med Digitalt välmående, men då försvinner även dina meddelanden. För att blockera bara Reels, Utforska och förslag och behålla meddelandena behöver du på Android en flödesblockerare som Reelquit.",
    "body": SV_IG_BODY,
    "shots": ["ig-reels-off", "rq-limits"],
    "alts": {"en": "/guides/block-instagram-reels-android/", "de": "/de/ratgeber/instagram-reels-deaktivieren/", "fr": "/fr/guides/desactiver-reels-instagram/"},
    "faq": [
        ("Kan jag ta bort Reels-fliken?", "Inte med Instagrams inställningar. På Android gör en blockerare som Reelquit att Reels-fliken skickar dig tillbaka i stället för att öppna flödet."),
        ("Försvinner Reels om jag installerar om Instagram?", "Nej. Reels finns i alla aktuella versioner och kommer tillbaka efter varje ominstallation och uppdatering."),
        ("Ser jag fortfarande Reels som kompisar skickar?", "Ja. Med Reelquit spelas en Reel från en chatt som vanligt. Bara flödet är blockerat."),
        ("Behöver jag ett konto?", "Nej. Reelquit har ingen registrering. Inställningar och statistik stannar på telefonen."),
        ("Fungerar det på iPhone?", "Inte än. Reelquit fungerar på Android 8.0 eller senare. Det finns en väntelista för iPhone på startsidan."),
    ],
}

import re as _re
POSTS_MK = [DE_IG, DE_YT, DE_TT, DE_APP, FR_IG, SV_IG]
for _a in POSTS_MK:
    _a["toc"] = _re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', _a["body"])

"""Per-market landing pages: /en/ (global English), /de/ (DE, AT, CH), /fr/ (FR, BE, CH), /sv/ (SE).
Same dark scroll-driven house style as the home page (home.css/home.js), copy written per market,
own H1 on the local search keyword, Google Play button with a UTM-tagged link, hreflang cluster."""
import json
from lib import SITE, OG, MAIL, LOGO, MARK, ic, esc, page, org, PLAY_LIVE, waitlist
from home2 import tile, shot, _dev, ring, FLOAT

LANGS = ["en", "de", "fr", "sv"]
NAMES = {"en": "English", "de": "Deutsch", "fr": "Français", "sv": "Svenska"}
OG_LOCALE = {"en": "en_US", "de": "de_DE", "fr": "fr_FR", "sv": "sv_SE"}
APP_ID = "app.reelquit.android"
DATAREPORTAL = "https://datareportal.com/reports/digital-2025-global-overview-report"
GP_ICON = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M22.018 13.298l-3.919 2.218-3.515-3.493 3.543-3.521 3.891 2.202a1.49 1.49 0 0 1 0 2.594zM1.337.924a1.486 1.486 0 0 0-.112.568v21.017c0 .217.045.419.124.6l11.155-11.087L1.337.924zm12.207 10.065l3.258-3.238L3.45.195a1.466 1.466 0 0 0-.946-.179l11.04 10.973zm0 2.067l-11 10.933c.298.036.612-.016.906-.183l13.324-7.54-3.23-3.21z"/></svg>')


def play_url(lang):
    return (f"https://play.google.com/store/apps/details?id={APP_ID}&hl={lang}&utm_source=site&utm_campaign={lang}"
            f"&referrer=utm_source%3Dsite%26utm_campaign%3D{lang}")


def url(lang):
    return f"{SITE}/{lang}/"


# --------------------------------------------------------------------------------------------
# Copy per market. Not translations of each other: each is written for how people there search
# and talk (DE "Reels blockieren", FR "bloquer les Reels", SV "blockera Reels"). App terms match
# the app's own strings (Fokus, Schlafmodus, Mode Sommeil, Sovläge, Für dich, Pour toi, För dig).
# Trial: an A/B test runs on the paywall (some users get no trial), so no trial is promised anywhere.
# --------------------------------------------------------------------------------------------
C = {}

C["en"] = dict(
    title="Block Reels & Shorts on Android, keep your DMs | Reelquit",
    desc="Reelquit blocks Instagram Reels, YouTube Shorts, Facebook Reels and TikTok’s For You feed on Android. Your DMs, stories and friends’ posts keep working.",
    h1=("Block Reels.", "Keep your DMs."),
    lead="Reelquit is an Android app that shuts the endless video feeds inside Instagram, YouTube, Facebook and TikTok. Your chats, stories and the people you follow stay exactly where they were.",
    gp=("GET IT ON", "Google Play"), trial=("Yearly plan", "€29.99 a year"),
    facts=[("4", "apps covered"), ("0", "accounts needed"), ("8.0+", "Android")],
    explore="Scroll to see it", skip="Skip to content", menu="Menu", theme="Switch colour theme",
    here="here, not on Reels", here_t="Time you have spent on this page instead of on Reels",
    nav=[("#features", "Features"), ("#how", "How it works"), ("#pricing", "Pricing"), ("#faq", "FAQ")],
    fan_label="Reelquit on three screens", arc="Stop the scroll",
    alt_ig="Instagram on Android with Reelquit on: the Reels tab is crossed out and a pill says Reels are off",
    alt_yt="YouTube on Android with Reelquit on: the Shorts tab is crossed out and a pill says Shorts are off",
    alt_tt="TikTok on Android with Reelquit on: it opens on Following instead of For You",
    alt_home="Reelquit home screen on Android: protection is on",
    rem="Reelquit removes", words=("Reels", "Shorts", "For You"),
    inside="Inside Reelquit", inside_sub="Real screens from the app on Android.",
    caps=[("Limits", "No Reels, or a few minutes a day that you start yourself.", "Reelquit Limits: daily Reels allowance and Lower slowly"),
          ("Focus", "Close the apps you pick for 15 to 60 minutes.", "Reelquit Focus: a focus session ready to start"),
          ("Stats", "Reels blocked, posts hidden, time saved.", "Reelquit Stats: Reels blocked today, suggested posts hidden, time saved"),
          ("Profile", "Days within your limit and milestones.", "Reelquit Profile: days within limit this week and milestones")],
    mq="Everything you actually open the app for<br>keeps working.",
    keep=["Messages", "Stories", "Search", "Posting", "Friends’ posts", "Group chats", "Subscriptions", "Comments", "Notifications"],
    where=["Instagram", "YouTube", "Facebook", "TikTok", "Android 8+"],
    lit="The average person spends 2 h 21 min a day on social media. That is |36 full days| a year. Want them back?",
    lit_label="How much time the feed takes",
    src=f'Based on GWI data in <a href="{DATAREPORTAL}" rel="noopener">DataReportal’s Digital 2025 report</a>.',
    tbl_h="What gets blocked, and what keeps working",
    tbl_lead="Reelquit blocks the short-video feeds inside four apps. Everything else in those apps works as usual.",
    tbl_cols=("App", "Blocked", "Keeps working"),
    tbl=[("Instagram", "Reels, Explore, suggested posts", "DMs, stories, posts from people you follow, search, posting"),
         ("YouTube", "Shorts", "Regular videos, subscriptions, search"),
         ("TikTok", "For You", "Following, messages, search, posting"),
         ("Facebook", "Reels", "Friends’ posts, groups, search, posting")],
    how_h="Set it up once. Then just use your phone.",
    how=[("Turn on protection", "Allow Reelquit’s Accessibility service. It takes about a minute, and it is how Reelquit recognises the feed screens."),
         ("Pick what goes", "Choose the apps. Block the feed completely, or keep a few minutes of Reels a day that only start when you press Start."),
         ("Use your apps as usual", "Open Instagram to answer a friend. The chat opens. The Reels feed does not. A video someone sends you still plays.")],
    priv_h="It looks at screens, not at you.",
    priv=[("On your phone", "Reelquit uses Android’s Accessibility service only to recognise the feed screens in the apps you protect. The check runs on your device."),
          ("Never saved, never sent", "Your messages, passwords and photos are never stored or sent anywhere."),
          ("No account", "No sign-up, no name, no email. Settings and stats stay on your phone."),
          ("Written down", 'Every detail is in the <a href="/en/privacy/">Privacy Policy</a>.')],
    price_h="Two plans. Every feature.",
    price_lead="€29.99 a year or €9.99 a month. Cancel anytime in Google Play. Google Play shows you the exact terms before you confirm anything.",
    better="Better value",
    yearly=("Yearly", "€29.99", " a year", "About €2.50 a month.", "Billed once a year, cancel anytime"),
    monthly=("Monthly", "€9.99", " a month", "Billed every month.", "Good for a short reset before exams or a deadline"),
    both=["Every feature, every supported app", "Cancel anytime in Google Play"],
    price_note="Prices include VAT where it applies. Google Play shows the final price in your currency before you confirm.",
    faq_h="Questions",
    faq=[("Does Reelquit block the whole Instagram app?", "No. It blocks only the endless short-video parts: Reels, Explore and suggested posts on Instagram, Shorts on YouTube, Reels on Facebook and For You on TikTok. DMs, stories and posts from people you follow keep working."),
         ("Can’t I just turn Reels off in Instagram?", "Instagram has no switch for that. You can set a daily limit for the whole app, in Instagram or in Android’s Digital Wellbeing, but a timer can’t tell a chat from a Reel, so it cuts off your DMs too. Reelquit closes only the feed."),
         ("How much does it cost?", "€29.99 a year (about €2.50 a month) or €9.99 a month. Billing runs through Google Play and you can cancel there anytime."),
         ("Why does it need Accessibility access?", "It is the only way for an Android app to see which screen is open inside another app. Reelquit uses it to spot the feed screens and step you back out of them, on your phone. Messages, passwords and photos are never saved or sent."),
         ("Do I need an account?", "No. There is no sign-up. Your purchase is tied to your Google Play account, and your settings stay on your phone."),
         ("Is there an iPhone version?", "Not yet. Reelquit runs on Android phones with Android 8.0 or later."),
         ("How do I cancel?", "In the Play Store: Profile › Payments &amp; subscriptions › Subscriptions › Reelquit › Cancel. Uninstalling the app does not cancel the subscription.")],
    end=("Less feed.", "More life."),
    foot_line="Blocks Reels, Shorts and For You on Android. Keeps your messages. Made by Veyro.",
    foot_cols=("App", "Help", "Legal", "Languages"),
    foot_app=[("#features", "Features"), ("#pricing", "Pricing"), ("#faq", "FAQ"), ("/guides/", "Guides")],
    foot_help=[("/en/support/", "Help &amp; FAQ"), ("/guides/battery-privacy-bypass/", "Battery, privacy &amp; bypass"), ("/guides/reelquit-vs-alternatives/", "Compare blockers"), ("/contact/", "Contact"), ("/refunds/", "Refunds")],
    foot_legal=[("/en/privacy/", "Privacy Policy"), ("/en/terms/", "Terms of Use")],
    disclaimer="© 2026 Veyro. Reelquit is not affiliated with Meta, Google, TikTok or ByteDance. Instagram, YouTube, Facebook and TikTok are trademarks of their owners. Google Play and the Google Play logo are trademarks of Google LLC.",
    lang_nav="Language",
    app_desc="Android app that blocks Instagram Reels, YouTube Shorts, Facebook Reels and TikTok’s For You feed while DMs, stories and posts from people you follow keep working.",
)

C["de"] = dict(
    title="Reels blockieren auf Android, Chats behalten | Reelquit",
    desc="Reelquit blockiert Instagram Reels, YouTube Shorts, Facebook Reels und „Für dich“ bei TikTok. Chats, Storys und Beiträge deiner Freunde bleiben.",
    h1=("Reels blockieren.", "Chats behalten."),
    lead="Reelquit ist eine Android-App, die die endlosen Video-Feeds in Instagram, YouTube, Facebook und TikTok dichtmacht. Deine Nachrichten, Storys und die Leute, denen du folgst, bleiben genau da, wo sie sind.",
    gp=("JETZT BEI", "Google Play"), trial=("Jahresabo", "29,99 € im Jahr"),
    facts=[("4", "Apps abgedeckt"), ("0", "Konten nötig"), ("8.0+", "Android")],
    explore="Scroll weiter", skip="Zum Inhalt springen", menu="Menü", theme="Farbschema wechseln",
    here="hier, nicht auf Reels", here_t="Zeit auf dieser Seite statt auf Reels",
    nav=[("#features", "Funktionen"), ("#how", "So geht’s"), ("#pricing", "Preise"), ("#faq", "FAQ")],
    fan_label="Reelquit auf drei Bildschirmen", arc="Schluss damit",
    alt_ig="Instagram auf Android mit Reelquit: der Reels-Tab ist durchgestrichen, ein Hinweis zeigt, dass Reels aus sind",
    alt_yt="YouTube auf Android mit Reelquit: der Shorts-Tab ist durchgestrichen, ein Hinweis zeigt, dass Shorts aus sind",
    alt_tt="TikTok auf Android mit Reelquit: die App öffnet bei Folge ich statt bei Für dich",
    alt_home="Startbildschirm von Reelquit auf Android: der Schutz ist an",
    rem="Reelquit blockiert", words=("Reels", "Shorts", "Für dich"),
    inside="So sieht Reelquit aus", inside_sub="Echte Screenshots aus der App. Die App selbst gibt es auch auf Deutsch.",
    caps=[("Limits", "Gar keine Reels, oder ein paar Minuten am Tag, die du selbst startest.", "Reelquit Limits: tägliche Reels-Zeit und langsames Reduzieren"),
          ("Fokus", "Die Apps deiner Wahl bleiben 15 bis 60 Minuten zu.", "Reelquit Fokus: eine Fokuszeit startbereit"),
          ("Statistik", "Blockierte Reels, ausgeblendete Beiträge, gesparte Zeit.", "Reelquit Statistik: heute blockierte Reels, ausgeblendete Beiträge, gesparte Zeit"),
          ("Profil", "Tage im Limit und deine Meilensteine.", "Reelquit Profil: Tage im Limit diese Woche und Meilensteine")],
    mq="Alles, wofür du die App eigentlich öffnest,<br>funktioniert weiter.",
    keep=["Nachrichten", "Storys", "Suche", "Posten", "Beiträge von Freunden", "Gruppenchats", "Abos", "Kommentare", "Mitteilungen"],
    where=["Instagram", "YouTube", "Facebook", "TikTok", "Android 8+"],
    lit="Im Schnitt verbringen Menschen 2 Std. 21 Min. am Tag in sozialen Medien. Das sind |36 volle Tage| im Jahr. Willst du sie zurück?",
    lit_label="Wie viel Zeit der Feed kostet",
    src=f'Laut GWI-Daten im <a href="{DATAREPORTAL}" rel="noopener">Report Digital 2025 von DataReportal</a>.',
    tbl_h="Was blockiert wird, und was weiter funktioniert",
    tbl_lead="Reelquit macht die Kurzvideo-Feeds in vier Apps zu. Alles andere in diesen Apps läuft ganz normal.",
    tbl_cols=("App", "Blockiert", "Funktioniert weiter"),
    tbl=[("Instagram", "Reels, Entdecken, vorgeschlagene Beiträge", "Nachrichten, Storys, Beiträge von Leuten, denen du folgst, Suche, Posten"),
         ("YouTube", "Shorts", "Normale Videos, Abos, Suche"),
         ("TikTok", "Für dich", "Folge ich, Nachrichten, Suche, Posten"),
         ("Facebook", "Reels", "Beiträge von Freunden, Gruppen, Suche, Posten")],
    how_h="Einmal einrichten. Dann einfach dein Handy benutzen.",
    how=[("Schutz einschalten", "Erlaube Reelquit in den Bedienungshilfen. Das dauert etwa eine Minute und sorgt dafür, dass Reelquit die Feed-Bildschirme erkennt."),
         ("Auswählen, was weg soll", "Wähle die Apps aus. Blockier den Feed komplett, oder behalte ein paar Minuten Reels am Tag, die erst laufen, wenn du auf Start tippst."),
         ("Apps ganz normal nutzen", "Du öffnest Instagram, um einer Freundin zu antworten. Der Chat geht auf, der Reels-Feed nicht. Ein Video, das dir jemand schickt, läuft trotzdem.")],
    priv_h="Reelquit schaut auf Bildschirme, nicht auf dich.",
    priv=[("Auf deinem Handy", "Reelquit nutzt die Bedienungshilfen nur, um die Feed-Bildschirme in den Apps zu erkennen, die du schützt. Das passiert auf deinem Gerät."),
          ("Nichts gespeichert, nichts gesendet", "Nachrichten, Passwörter und Fotos werden weder gespeichert noch irgendwohin geschickt."),
          ("Kein Konto", "Keine Registrierung, kein Name, keine E-Mail. Einstellungen und Statistik bleiben auf deinem Handy."),
          ("Schwarz auf weiß", 'Jedes Detail steht in der <a href="/de/privacy/">Datenschutzerklärung</a>.')],
    price_h="Zwei Abos. Alle Funktionen.",
    price_lead="29,99 € im Jahr oder 9,99 € im Monat. Jederzeit in Google Play kündbar. Google Play zeigt dir die genauen Bedingungen, bevor du etwas bestätigst.",
    better="Günstiger",
    yearly=("Jährlich", "29,99 €", " im Jahr", "Rund 2,50 € im Monat.", "Einmal im Jahr abgerechnet, jederzeit kündbar"),
    monthly=("Monatlich", "9,99 €", " im Monat", "Monatlich abgerechnet.", "Gut für eine kurze Pause vor Prüfungen oder einer Deadline"),
    both=["Alle Funktionen, alle unterstützten Apps", "Jederzeit in Google Play kündbar"],
    price_note="Preise inkl. MwSt., wo sie anfällt. Google Play zeigt dir vor dem Bestätigen den Endpreis in deiner Währung, in der Schweiz also in Franken.",
    faq_h="Fragen",
    faq=[("Blockiert Reelquit die ganze Instagram-App?", "Nein. Nur die endlosen Kurzvideo-Teile: Reels, Entdecken und vorgeschlagene Beiträge bei Instagram, Shorts bei YouTube, Reels bei Facebook und „Für dich“ bei TikTok. Nachrichten, Storys und Beiträge von Leuten, denen du folgst, funktionieren weiter."),
         ("Kann ich Reels nicht einfach in Instagram abschalten?", "Dafür gibt es in Instagram keinen Schalter. Du kannst ein Tageslimit für die ganze App setzen, in Instagram oder im Digital Wellbeing von Android. Ein Timer unterscheidet aber nicht zwischen Chat und Reel, er sperrt also auch deine Nachrichten. Reelquit macht nur den Feed zu."),
         ("Was kostet Reelquit?", "29,99 € im Jahr (rund 2,50 € im Monat) oder 9,99 € im Monat. Abgerechnet wird über Google Play, dort kannst du jederzeit kündigen."),
         ("Warum braucht Reelquit die Bedienungshilfen?", "Nur so kann eine Android-App erkennen, welcher Bildschirm in einer anderen App offen ist. Reelquit erkennt damit die Feed-Bildschirme und holt dich dort raus, direkt auf deinem Handy. Nachrichten, Passwörter und Fotos werden nie gespeichert oder gesendet."),
         ("Gibt es Reelquit auch in Österreich und der Schweiz?", "Ja. Die App ist auf Deutsch und kommt über Google Play. In der Schweiz zeigt Google Play den Preis in Franken an."),
         ("Gibt es eine iPhone-Version?", "Noch nicht. Reelquit läuft auf Android-Handys ab Android 8.0."),
         ("Wie kündige ich?", "Im Play Store: Profil › Zahlungen &amp; Abos › Abos › Reelquit › Kündigen. Die App zu deinstallieren kündigt das Abo nicht.")],
    end=("Weniger Feed.", "Mehr Leben."),
    foot_line="Blockiert Reels, Shorts und „Für dich“ auf Android. Deine Nachrichten bleiben. Von Veyro.",
    foot_cols=("App", "Hilfe", "Rechtliches", "Sprachen"),
    foot_app=[("#features", "Funktionen"), ("#pricing", "Preise"), ("#faq", "FAQ")],
    foot_help=[("/de/support/", "Hilfe &amp; FAQ"), ("/de/ratgeber/instagram-reels-deaktivieren/", "Instagram Reels deaktivieren"), ("/de/ratgeber/youtube-shorts-deaktivieren/", "YouTube Shorts deaktivieren"), ("/de/ratgeber/reels-sucht/", "Ratgeber: Reels-Sucht"), ("/de/ratgeber/sociallite-alternative/", "SocialLite-Alternative"), ("/de/ratgeber/reelquit-vergleich/", "Reelquit im Vergleich"), ("/de/ratgeber/akku-datenschutz-umgehen/", "Akku, Datenschutz, Umgehen"), (f"mailto:{MAIL}", "Kontakt")],
    foot_legal=[("/de/privacy/", "Datenschutz"), ("/de/terms/", "Nutzungsbedingungen")],
    disclaimer="© 2026 Veyro. Reelquit steht in keiner Verbindung zu Meta, Google, TikTok oder ByteDance. Instagram, YouTube, Facebook und TikTok sind Marken ihrer Inhaber. Google Play und das Google Play-Logo sind Marken von Google LLC.",
    lang_nav="Sprache",
    app_desc="Android-App, die Instagram Reels, YouTube Shorts, Facebook Reels und „Für dich“ bei TikTok blockiert. Nachrichten, Storys und Beiträge von Leuten, denen du folgst, funktionieren weiter.",
)

C["fr"] = dict(
    title="Bloquer les Reels et les Shorts sur Android | Reelquit",
    desc="Reelquit bloque les Reels Instagram, les Shorts YouTube, les Reels Facebook et « Pour toi » sur TikTok. Tes messages, stories et posts d’amis restent là.",
    h1=("Bloquer les Reels.", "Garder les messages."),
    lead="Reelquit est une appli Android qui ferme les fils de vidéos sans fin d’Instagram, YouTube, Facebook et TikTok. Tes messages, tes stories et les gens que tu suis restent exactement où ils sont.",
    gp=("DISPONIBLE SUR", "Google Play"), trial=("Abonnement annuel", "29,99 € par an"),
    facts=[("4", "applis couvertes"), ("0", "compte à créer"), ("8.0+", "Android")],
    explore="Fais défiler", skip="Aller au contenu", menu="Menu", theme="Changer de thème",
    here="ici, pas sur les Reels", here_t="Temps passé sur cette page au lieu des Reels",
    nav=[("#features", "Fonctions"), ("#how", "Comment ça marche"), ("#pricing", "Prix"), ("#faq", "FAQ")],
    fan_label="Reelquit sur trois écrans", arc="Stop au scroll",
    alt_ig="Instagram sur Android avec Reelquit : l’onglet Reels est barré et un badge indique que les Reels sont coupés",
    alt_yt="YouTube sur Android avec Reelquit : l’onglet Shorts est barré et un badge indique que les Shorts sont coupés",
    alt_tt="TikTok sur Android avec Reelquit : l’appli s’ouvre sur Abonnements au lieu de Pour toi",
    alt_home="Écran d’accueil de Reelquit sur Android : la protection est activée",
    rem="Reelquit coupe", words=("Reels", "Shorts", "Pour toi"),
    inside="Dans Reelquit", inside_sub="De vraies captures de l’appli sur Android. L’appli existe aussi en français.",
    caps=[("Limites", "Zéro Reel, ou quelques minutes par jour que tu lances toi-même.", "Reelquit Limites : temps de Reels quotidien et baisse progressive"),
          ("Focus", "Les applis de ton choix restent fermées de 15 à 60 minutes.", "Reelquit Focus : une session prête à démarrer"),
          ("Stats", "Reels bloqués, publications masquées, temps gagné.", "Reelquit Stats : Reels bloqués aujourd’hui, publications masquées, temps gagné"),
          ("Profil", "Tes jours dans la limite et tes étapes.", "Reelquit Profil : jours dans la limite cette semaine et étapes")],
    mq="Tout ce pour quoi tu ouvres l’appli<br>continue de marcher.",
    keep=["Messages", "Stories", "Recherche", "Publier", "Posts d’amis", "Groupes", "Abonnements", "Commentaires", "Notifications"],
    where=["Instagram", "YouTube", "Facebook", "TikTok", "Android 8+"],
    lit="En moyenne, on passe 2 h 21 par jour sur les réseaux sociaux. Ça fait |36 jours entiers| par an. Tu veux les récupérer ?",
    lit_label="Le temps que prend le fil",
    src=f'D’après les données GWI du <a href="{DATAREPORTAL}" rel="noopener">rapport Digital 2025 de DataReportal</a>.',
    tbl_h="Ce qui est bloqué, et ce qui continue de marcher",
    tbl_lead="Reelquit ferme les fils de vidéos courtes dans quatre applis. Tout le reste fonctionne comme d’habitude.",
    tbl_cols=("Appli", "Bloqué", "Continue de marcher"),
    tbl=[("Instagram", "Reels, Explorer, publications suggérées", "Messages, stories, posts des comptes que tu suis, recherche, publier"),
         ("YouTube", "Shorts", "Vidéos classiques, abonnements, recherche"),
         ("TikTok", "Pour toi", "Abonnements, messages, recherche, publier"),
         ("Facebook", "Reels", "Posts d’amis, groupes, recherche, publier")],
    how_h="Tu règles une fois. Ensuite, tu oublies.",
    how=[("Active la protection", "Autorise Reelquit dans les réglages d’Accessibilité. Ça prend une minute, et c’est ce qui lui permet de reconnaître les écrans du fil."),
         ("Choisis ce qui part", "Sélectionne les applis. Bloque le fil complètement, ou garde quelques minutes de Reels par jour, qui ne démarrent que quand tu appuies sur Démarrer."),
         ("Utilise tes applis normalement", "Tu ouvres Instagram pour répondre à un ami : la discussion s’ouvre, le fil Reels non. Une vidéo qu’on t’envoie se lit quand même.")],
    priv_h="Reelquit regarde les écrans, pas toi.",
    priv=[("Sur ton téléphone", "Reelquit utilise l’Accessibilité d’Android uniquement pour reconnaître les écrans du fil dans les applis que tu protèges. Tout se passe sur ton appareil."),
          ("Rien d’enregistré, rien d’envoyé", "Tes messages, mots de passe et photos ne sont jamais enregistrés ni envoyés nulle part."),
          ("Pas de compte", "Pas d’inscription, pas de nom, pas d’e-mail. Réglages et stats restent sur ton téléphone."),
          ("Noir sur blanc", 'Tous les détails sont dans la <a href="/fr/privacy/">politique de confidentialité</a>.')],
    price_h="Deux formules. Toutes les fonctions.",
    price_lead="29,99 € par an ou 9,99 € par mois. Résiliable à tout moment dans Google Play. Google Play t’affiche les conditions exactes avant que tu confirmes quoi que ce soit.",
    better="Plus avantageux",
    yearly=("Annuel", "29,99 €", " par an", "Environ 2,50 € par mois.", "Facturé une fois par an, résiliable à tout moment"),
    monthly=("Mensuel", "9,99 €", " par mois", "Facturé chaque mois.", "Pratique pour une courte pause avant les examens ou une deadline"),
    both=["Toutes les fonctions, toutes les applis prises en charge", "Résiliable à tout moment dans Google Play"],
    price_note="Prix TTC là où la TVA s’applique. Google Play affiche le prix final dans ta devise avant la confirmation, en francs suisses si tu es en Suisse.",
    faq_h="Questions",
    faq=[("Reelquit bloque-t-il tout Instagram ?", "Non. Seulement les parties de vidéos courtes sans fin : Reels, Explorer et publications suggérées sur Instagram, Shorts sur YouTube, Reels sur Facebook et « Pour toi » sur TikTok. Messages, stories et posts des comptes que tu suis continuent de marcher."),
         ("On ne peut pas désactiver les Reels dans Instagram ?", "Instagram n’a pas d’option pour ça. Tu peux fixer une limite quotidienne pour toute l’appli, dans Instagram ou dans le Bien-être numérique d’Android, mais un minuteur ne fait pas la différence entre une discussion et un Reel : il coupe aussi tes messages. Reelquit ne ferme que le fil."),
         ("Combien ça coûte ?", "29,99 € par an (environ 2,50 € par mois) ou 9,99 € par mois. Le paiement passe par Google Play, où tu peux résilier à tout moment."),
         ("Pourquoi l’accès Accessibilité ?", "C’est la seule façon pour une appli Android de savoir quel écran est ouvert dans une autre appli. Reelquit s’en sert pour repérer les écrans du fil et t’en faire sortir, sur ton téléphone. Messages, mots de passe et photos ne sont jamais enregistrés ni envoyés."),
         ("L’appli est-elle en français ? Et en Belgique ou en Suisse ?", "Oui, l’appli est en français et s’installe depuis Google Play. En Suisse, Google Play affiche le prix en francs."),
         ("Et sur iPhone ?", "Pas encore. Reelquit fonctionne sur les téléphones Android à partir d’Android 8.0."),
         ("Comment résilier ?", "Dans le Play Store : Profil › Paiements et abonnements › Abonnements › Reelquit › Résilier. Désinstaller l’appli ne résilie pas l’abonnement.")],
    end=("Moins de fil.", "Plus de vie."),
    foot_line="Bloque les Reels, les Shorts et « Pour toi » sur Android. Tes messages restent. Par Veyro.",
    foot_cols=("Appli", "Aide", "Mentions légales", "Langues"),
    foot_app=[("#features", "Fonctions"), ("#pricing", "Prix"), ("#faq", "FAQ")],
    foot_help=[("/fr/support/", "Aide et FAQ"), ("/fr/guides/desactiver-reels-instagram/", "Désactiver les Reels Instagram"), (f"mailto:{MAIL}", "Contact")],
    foot_legal=[("/fr/privacy/", "Confidentialité"), ("/fr/terms/", "Conditions d’utilisation")],
    disclaimer="© 2026 Veyro. Reelquit n’est pas affilié à Meta, Google, TikTok ou ByteDance. Instagram, YouTube, Facebook et TikTok sont des marques de leurs propriétaires. Google Play et le logo Google Play sont des marques de Google LLC.",
    lang_nav="Langue",
    app_desc="Appli Android qui bloque les Reels Instagram, les Shorts YouTube, les Reels Facebook et « Pour toi » sur TikTok, tandis que messages, stories et posts des comptes suivis continuent de marcher.",
)

C["sv"] = dict(
    title="Blockera Reels och Shorts på Android | Reelquit",
    desc="Reelquit blockerar Instagram Reels, YouTube Shorts, Facebook Reels och För dig på TikTok. Chattar, stories och vänners inlägg fungerar som vanligt.",
    h1=("Blockera Reels.", "Behåll chattarna."),
    lead="Reelquit är en Android-app som stänger de oändliga videoflödena i Instagram, YouTube, Facebook och TikTok. Dina meddelanden, stories och de du följer finns kvar precis där de var.",
    gp=("LADDA NED PÅ", "Google Play"), trial=("Årsabonnemang", "29,99 € per år"),
    facts=[("4", "appar"), ("0", "konton behövs"), ("8.0+", "Android")],
    explore="Scrolla vidare", skip="Hoppa till innehållet", menu="Meny", theme="Byt färgtema",
    here="här, inte på Reels", here_t="Tid på den här sidan i stället för på Reels",
    nav=[("#features", "Funktioner"), ("#how", "Så funkar det"), ("#pricing", "Pris"), ("#faq", "Frågor")],
    fan_label="Reelquit på tre skärmar", arc="Sluta scrolla",
    alt_ig="Instagram på Android med Reelquit: Reels-fliken är överstruken och en etikett visar att Reels är av",
    alt_yt="YouTube på Android med Reelquit: Shorts-fliken är överstruken och en etikett visar att Shorts är av",
    alt_tt="TikTok på Android med Reelquit: appen öppnar på Följer i stället för För dig",
    alt_home="Reelquits startskärm på Android: skyddet är på",
    rem="Reelquit stänger", words=("Reels", "Shorts", "För dig"),
    inside="Inuti Reelquit", inside_sub="Riktiga skärmbilder från appen på Android. Appen finns också på svenska.",
    caps=[("Gränser", "Inga Reels alls, eller några minuter om dagen som du startar själv.", "Reelquit Gränser: daglig Reels-tid och gradvis sänkning"),
          ("Fokus", "Apparna du väljer är stängda i 15 till 60 minuter.", "Reelquit Fokus: ett fokuspass redo att starta"),
          ("Statistik", "Blockerade Reels, dolda inlägg, sparad tid.", "Reelquit Statistik: blockerade Reels i dag, dolda inlägg, sparad tid"),
          ("Profil", "Dagar inom gränsen och dina milstolpar.", "Reelquit Profil: dagar inom gränsen den här veckan och milstolpar")],
    mq="Allt du faktiskt öppnar appen för<br>fungerar som vanligt.",
    keep=["Meddelanden", "Stories", "Sök", "Lägga upp", "Vänners inlägg", "Gruppchattar", "Prenumerationer", "Kommentarer", "Aviseringar"],
    where=["Instagram", "YouTube", "Facebook", "TikTok", "Android 8+"],
    lit="En genomsnittlig person lägger 2 tim 21 min om dagen på sociala medier. Det blir |36 hela dagar| om året. Vill du ha tillbaka dem?",
    lit_label="Hur mycket tid flödet tar",
    src=f'Baserat på GWI-data i <a href="{DATAREPORTAL}" rel="noopener">DataReportals rapport Digital 2025</a>.',
    tbl_h="Vad som blockeras, och vad som fungerar som vanligt",
    tbl_lead="Reelquit stänger kortvideoflödena i fyra appar. Allt annat i apparna fungerar precis som förut.",
    tbl_cols=("App", "Blockeras", "Fungerar som vanligt"),
    tbl=[("Instagram", "Reels, Utforska, föreslagna inlägg", "Meddelanden, stories, inlägg från dem du följer, sök, lägga upp"),
         ("YouTube", "Shorts", "Vanliga videor, prenumerationer, sök"),
         ("TikTok", "För dig", "Följer, meddelanden, sök, lägga upp"),
         ("Facebook", "Reels", "Vänners inlägg, grupper, sök, lägga upp")],
    how_h="Ställ in en gång. Sen använder du telefonen som vanligt.",
    how=[("Slå på skyddet", "Tillåt Reelquit under Tillgänglighet. Det tar ungefär en minut, och det är så Reelquit känner igen flödesskärmarna."),
         ("Välj vad som ska bort", "Välj apparna. Blockera flödet helt, eller behåll några minuter Reels om dagen som bara startar när du trycker på Start."),
         ("Använd apparna som vanligt", "Du öppnar Instagram för att svara en kompis. Chatten öppnas, Reels-flödet gör det inte. En video som någon skickar till dig spelas ändå.")],
    priv_h="Reelquit tittar på skärmar, inte på dig.",
    priv=[("På din telefon", "Reelquit använder Androids tillgänglighetstjänst bara för att känna igen flödesskärmarna i apparna du skyddar. Det sker på din enhet."),
          ("Inget sparas, inget skickas", "Dina meddelanden, lösenord och bilder sparas aldrig och skickas ingenstans."),
          ("Inget konto", "Ingen registrering, inget namn, ingen e-post. Inställningar och statistik stannar på telefonen."),
          ("Svart på vitt", 'Alla detaljer står i <a href="/sv/privacy/">integritetspolicyn</a>.')],
    price_h="Två planer. Alla funktioner.",
    price_lead="29,99 € per år eller 9,99 € i månaden. Säg upp när du vill i Google Play. Google Play visar exakta villkor innan du bekräftar något.",
    better="Mest prisvärd",
    yearly=("Årsvis", "29,99 €", " per år", "Ungefär 2,50 € i månaden.", "Debiteras en gång per år, säg upp när du vill"),
    monthly=("Månadsvis", "9,99 €", " i månaden", "Debiteras varje månad.", "Bra för en kort paus inför tentor eller en deadline"),
    both=["Alla funktioner, alla appar som stöds", "Säg upp när du vill i Google Play"],
    price_note="Priserna inkluderar moms där den gäller. Google Play visar slutpriset i kronor innan du bekräftar.",
    faq_h="Frågor",
    faq=[("Blockerar Reelquit hela Instagram?", "Nej. Bara de oändliga kortvideodelarna: Reels, Utforska och föreslagna inlägg på Instagram, Shorts på YouTube, Reels på Facebook och För dig på TikTok. Meddelanden, stories och inlägg från dem du följer fungerar som vanligt."),
         ("Kan jag inte bara stänga av Reels i Instagram?", "Det finns ingen sådan inställning i Instagram. Du kan sätta en daglig gräns för hela appen, i Instagram eller i Androids Digitalt välmående, men en timer kan inte skilja en chatt från en Reel, så den stänger dina meddelanden också. Reelquit stänger bara flödet."),
         ("Vad kostar det?", "29,99 € per år (ungefär 2,50 € i månaden) eller 9,99 € i månaden. Betalningen går via Google Play, som visar priset i kronor, och där säger du upp när du vill."),
         ("Varför behöver Reelquit Tillgänglighet?", "Det är det enda sättet för en Android-app att se vilken skärm som är öppen i en annan app. Reelquit använder det för att hitta flödesskärmarna och ta dig ut ur dem, på din telefon. Meddelanden, lösenord och bilder sparas eller skickas aldrig."),
         ("Finns appen på svenska?", "Ja. Appen finns på svenska och du laddar ned den från Google Play."),
         ("Fungerar det på iPhone?", "Inte än. Reelquit fungerar på Android-telefoner med Android 8.0 eller senare."),
         ("Hur säger jag upp?", "I Play Butik: Profil › Betalningar och prenumerationer › Prenumerationer › Reelquit › Säg upp. Att avinstallera appen säger inte upp prenumerationen.")],
    end=("Mindre flöde.", "Mer liv."),
    foot_line="Blockerar Reels, Shorts och För dig på Android. Dina meddelanden finns kvar. Från Veyro.",
    foot_cols=("App", "Hjälp", "Juridik", "Språk"),
    foot_app=[("#features", "Funktioner"), ("#pricing", "Pris"), ("#faq", "Frågor")],
    foot_help=[("/sv/support/", "Hjälp och frågor"), ("/sv/guider/stang-av-reels-instagram/", "Stänga av Reels på Instagram"), (f"mailto:{MAIL}", "Kontakt")],
    foot_legal=[("/sv/privacy/", "Integritetspolicy"), ("/sv/terms/", "Användarvillkor")],
    disclaimer="© 2026 Veyro. Reelquit har ingen koppling till Meta, Google, TikTok eller ByteDance. Instagram, YouTube, Facebook och TikTok är varumärken som tillhör sina ägare. Google Play och Google Play-logotypen är varumärken som tillhör Google LLC.",
    lang_nav="Språk",
    app_desc="Android-app som blockerar Instagram Reels, YouTube Shorts, Facebook Reels och För dig på TikTok, medan meddelanden, stories och inlägg från dem du följer fungerar som vanligt.",
)


def _fr_typo(x):
    """French spacing: narrow no-break space before ? ! ; and no-break space before : and inside « »."""
    if isinstance(x, str):
        for a, b in ((" ?", " ?"), (" !", " !"), (" ;", " ;"), (" :", " :"), ("« ", "« "), (" »", " »")):
            x = x.replace(a, b)
        return x
    if isinstance(x, (list, tuple)):
        return type(x)(_fr_typo(i) for i in x)
    if isinstance(x, dict):
        return {k: _fr_typo(v) for k, v in x.items()}
    return x

C["fr"] = _fr_typo(C["fr"])


# --------------------------------------------------------------------------------------------
SOON = {"en": "COMING SOON ON", "de": "BALD BEI", "fr": "BIENTÔT SUR", "sv": "SNART PÅ"}

def gp_button(lang, c, cls="gp"):
    small, big = c["gp"]
    if not PLAY_LIVE:
        return (f'<span class="{cls} soon" role="img" aria-label="{SOON[lang].capitalize()} Google Play">{GP_ICON}'
                f'<span><small>{SOON[lang]}</small><b>{big}</b></span></span>')
    return (f'<a class="{cls}" href="{esc(play_url(lang))}" rel="noopener" data-gp="{lang}">{GP_ICON}'
            f'<span><small>{small}</small><b>{big}</b></span></a>')


def header(lang, c):
    links = "".join(f'<a href="{h}">{t}</a>' for h, t in c["nav"])
    sw = "".join(f'<a href="/{l}/" hreflang="{l}" lang="{l}"{" aria-current=page" if l == lang else ""}>{l.upper()}</a>' for l in LANGS)
    return f'''<a class="skip" href="#main">{c["skip"]}</a>
<header class="top"><div class="wrap">
<a class="brand" href="/{lang}/" aria-label="Reelquit">{LOGO}</a>
<nav class="nav" id="nav" aria-label="Reelquit">{links}<span class="lsw" role="group" aria-label="{c["lang_nav"]}">{sw}</span></nav>
<span class="here" title="{esc(c["here_t"])}"><b data-here>0:00</b><small>{c["here"]}</small></span>
<button class="icon-btn menu-btn" id="menu" aria-label="{c["menu"]}" aria-expanded="false" aria-controls="nav">{ic("menu")}</button>
<button class="icon-btn" id="theme" aria-label="{c["theme"]}">{ic("sun")}</button>
</div></header>'''


def footer(lang, c):
    col = lambda items: "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in items)
    langs = "".join(f'<li><a href="/{l}/" hreflang="{l}" lang="{l}">{NAMES[l]}</a></li>' for l in LANGS)
    a, h, lg, ln = c["foot_cols"]
    return f'''<footer class="foot"><div class="wrap">
<div class="fgrid">
<div class="fbrand"><a class="brand" href="/{lang}/" aria-label="Reelquit">{LOGO}</a><p>{c["foot_line"]}</p><span class="bigmark" aria-hidden="true">{MARK}</span></div>
<div><h2>{a}</h2><ul>{col(c["foot_app"])}</ul></div>
<div><h2>{h}</h2><ul>{col(c["foot_help"])}</ul></div>
<div><h2>{lg}</h2><ul>{col(c["foot_legal"])}</ul></div>
<div><h2>{ln}</h2><ul>{langs}</ul></div>
</div>
<div class="legal-line"><span>{c["disclaimer"]}</span><span>{MAIL}</span></div>
</div></footer>'''


def plans(c):
    def card(p, best):
        name, price, per, sub, extra = p
        tag = f'<span class="tag">{c["better"]}</span>' if best else ""
        ticks = "".join(f"<li>{t}</li>" for t in [extra] + c["both"])
        return (f'<div class="plan{" best" if best else ""}">{tag}<h3>{name}</h3>'
                f'<div class="price">{price}<small>{per}</small></div><p class="muted" style="margin:0">{sub}</p>'
                f'<ul class="ticks">{ticks}</ul></div>')
    return f'<div><div class="plans">{card(c["yearly"], True)}{card(c["monthly"], False)}</div><p class="plan-note">{c["price_note"]}</p></div>'


def body(lang, c):
    fl = "".join(f'<span class="fl" style="left:{x};top:{y};--r:{r}deg;--dx:{d*260};animation-delay:-{i*0.8}s">{tile(k, "f"+str(i))}</span>'
                 for i, (k, x, y, r, d) in enumerate(FLOAT))
    shots = [("ig-reels-off-2", c["alt_ig"], (30, 95)), ("yt-shorts-off-2", c["alt_yt"], (37.5, 95.5)), ("tt-following-2", c["alt_tt"], (75, 6.4))]
    colours = ["g", "#ff3b3b", "#14e0d8"]
    rem_phones = "".join(_dev("shot", shot(s, esc(alt)) + ring(pos), extra=f' data-i="{i}" data-s="{"in" if i == 0 else "next"}"')
                         for i, (s, alt, pos) in enumerate(shots))
    rem_words = "|".join(f"{w}~{col}" for w, col in zip(c["words"], colours))
    figs = "".join(f'<figure>{_dev("shot", shot(n, esc(alt)))}<figcaption><b>{t}</b>{cap}</figcaption></figure>'
                   for n, (t, cap, alt) in zip(["rq-limits-2", "rq-focus-2", "rq-stats-2", "rq-profile-2"], c["caps"]))
    lane = lambda xs: "".join(f"<span>{x}</span>" for x in xs * 2)
    lit = ""
    for i, part in enumerate(c["lit"].split("|")):
        if i == 1:
            lit += (f'<span class="hl wd">{part}<svg class="ul" viewBox="0 0 200 12" preserveAspectRatio="none">'
                    '<path d="M2 8C50 2 120 3 198 7"/></svg></span> ')
        else:
            lit += "".join(f'<span class="wd">{w}</span> ' for w in part.split())
    facts = "".join(f"<span><b>{a}</b>{b}</span>" for a, b in c["facts"])
    trows = "".join(f'<tr><th scope="row">{a}</th><td data-label="{c["tbl_cols"][1]}" class="no">{b}</td><td data-label="{c["tbl_cols"][2]}">{k}</td></tr>'
                    for a, b, k in c["tbl"])
    steps = "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in c["how"])
    priv = "".join(f"<div><h3>{a}</h3><p>{b}</p></div>" for a, b in c["priv"])
    faq = '<div class="faq">' + "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in c["faq"]) + "</div>"
    t1, t2 = c["trial"]
    return f'''
<section class="hx mk-hero" data-hero>
<div class="floaters" aria-hidden="true">{fl}</div>
<div>
<h1 class="h-dis">{c["h1"][0]}<br><span class="grad2">{c["h1"][1]}</span></h1>
<p class="mk-lead">{c["lead"]}</p>
<div class="ctas">{gp_button(lang, c)}<a class="pill-o" href="#pricing"><small>{t1}</small><b>{t2}</b></a></div>
<div class="facts">{facts}</div>
<p class="explore">{c["explore"]} <span>↓</span></p>
</div>
</section>

<section class="fan" data-sticky="fan" aria-label="{c["fan_label"]}">
<div class="stick"><div class="row">
{_dev("l shot", shot("ig-reels-off-2", esc(c["alt_ig"])))}
{_dev("c shot", shot("tt-following-2", esc(c["alt_tt"])))}
{_dev("r shot", shot("yt-shorts-off-2", esc(c["alt_yt"])))}
</div>
<svg class="arc" viewBox="0 0 1200 260" aria-hidden="true"><path id="arcp" d="M60 220 Q600 40 1140 220" fill="none"/><text text-anchor="middle"><textPath href="#arcp" startOffset="50%">{c["arc"]}</textPath></text></svg>
<p class="vh">{c["arc"]}</p>
</div></section>

<section class="rem" id="features" data-sticky="rem" data-words="{rem_words}" aria-labelledby="rem-h">
<div class="stick">
<h2 class="h-dis" id="rem-h">{c["rem"]} <span class="w g">{c["words"][0]}</span></h2>
<div class="stage">{rem_phones}</div>
</div></section>

<section class="inside" aria-labelledby="in-h"><div class="wrap">
<h2 class="h-dis" id="in-h">{c["inside"]}</h2>
<p class="sub">{c["inside_sub"]}</p>
<div class="irow">{figs}</div></div></section>

<section class="mq" aria-labelledby="mq-h">
<h2 id="mq-h">{c["mq"]}</h2>
<div class="lane"><div class="run">{lane(c["keep"])}</div></div>
<div class="lane b"><div class="run">{lane(c["where"])}</div></div>
</section>

<section class="lit" data-sticky="lit" aria-label="{c["lit_label"]}">
<div class="stick"><div>
<p class="big">{lit}</p>
<div class="bar"><i></i></div>
<p class="src">{c["src"]}</p>
</div></div></section>

<section class="blk facts2" aria-labelledby="bk-h"><div class="wrap">
<div class="section-head"><h2 class="d2" id="bk-h">{c["tbl_h"]}</h2><p class="lead">{c["tbl_lead"]}</p></div>
<table class="bw"><thead><tr>{"".join(f'<th scope="col">{x}</th>' for x in c["tbl_cols"])}</tr></thead><tbody>{trows}</tbody></table>
</div></section>

<section class="blk" id="how" aria-labelledby="how-h"><div class="wrap">
<div class="section-head"><h2 class="d2" id="how-h">{c["how_h"]}</h2></div>
<ol class="steps">{steps}</ol>
</div></section>

<section class="blk" aria-labelledby="priv-h"><div class="wrap">
<div class="section-head"><h2 class="d2" id="priv-h">{c["priv_h"]}</h2></div>
<div class="pgrid">{priv}</div></div></section>

<section class="blk" id="pricing" aria-labelledby="price-h"><div class="wrap">
<div class="section-head"><h2 class="d2" id="price-h">{c["price_h"]}</h2><p class="lead">{c["price_lead"]}</p></div>
{plans(c)}
<div class="ctas mk-center">{gp_button(lang, c)}</div>
</div></section>

<section class="blk" id="faq" aria-labelledby="faq-h"><div class="wrap">
<div class="section-head"><h2 class="d2" id="faq-h">{c["faq_h"]}</h2></div>
{faq}
</div></section>

<section class="end" data-reveal aria-labelledby="end-h">
<svg class="chalk" viewBox="0 0 300 200" aria-hidden="true">
<circle cx="150" cy="120" r="48"/>
<path d="M150 50v-26M100 70 84 52M200 70l16-18M80 120H52M220 120h28"/>
<path d="M10 170C60 120 110 150 150 140s100-40 140 10"/><path d="M10 190c70-30 150-20 280-8"/>
<path class="hatch" d="M118 110l20-20M126 126l34-34M140 138l32-32M160 140l18-18"/>
</svg>
<h2 class="h-dis" id="end-h">{c["end"][0]}<br><span class="grad2">{c["end"][1]}</span></h2>
<div class="ctas mk-center">{gp_button(lang, c)}</div>
</section>
'''


def strip_tags(s):
    import re, html as _h
    return _h.unescape(re.sub(r"<[^>]+>", "", s))


def ld(lang, c):
    u = url(lang)
    shots = [SITE + f"/assets/shots/{n}-2.webp" for n in ("rq-apps", "ig-reels-off", "yt-shorts-off", "tt-following", "rq-limits", "rq-focus", "rq-stats")]
    offer = lambda name, price, dur, unit: {"@type": "Offer", "name": name, "price": price, "priceCurrency": "EUR", "category": "subscription", **({"url": play_url(lang)} if PLAY_LIVE else {}),
                                            "priceSpecification": {"@type": "UnitPriceSpecification", "price": price, "priceCurrency": "EUR", "billingDuration": dur, "unitCode": unit}}
    return [
        {"@type": "WebPage", "@id": u, "url": u, "name": c["title"], "description": c["desc"], "inLanguage": lang,
         "isPartOf": {"@type": "WebSite", "@id": SITE + "/#site", "name": "Reelquit", "url": SITE + "/"}, "about": {"@id": u + "#app"},
         "publisher": {"@id": SITE + "/#org"}},
        {"@type": "SoftwareApplication", "@id": u + "#app", "name": "Reelquit: Block Reels & Shorts", "alternateName": "Reelquit",
         "description": c["app_desc"], "inLanguage": lang, "url": u, "image": OG, "screenshot": shots,
         "operatingSystem": "Android 8.0 or later", "applicationCategory": "LifestyleApplication",
         **({"downloadUrl": play_url(lang), "installUrl": play_url(lang)} if PLAY_LIVE else {}), "publisher": {"@id": SITE + "/#org"},
         "offers": [offer(c["yearly"][0], "29.99", "P1Y", "ANN"), offer(c["monthly"][0], "9.99", "P1M", "MON")]},
        {"@type": "FAQPage", "@id": u + "#faq", "inLanguage": lang, "mainEntity": [
            {"@type": "Question", "name": strip_tags(q), "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}} for q, a in c["faq"]]},
    ]


def build(write):
    alts = "".join(f'\n<link rel="alternate" hreflang="{l}" href="{url(l)}">' for l in LANGS)
    alts += f'\n<link rel="alternate" hreflang="x-default" href="{url("en")}">'
    for lang in LANGS:
        c = C[lang]
        assert len(c["title"]) <= 65, (lang, len(c["title"]))
        assert 110 <= len(c["desc"]) <= 160, (lang, len(c["desc"]))
        og = f'\n<meta property="og:locale" content="{OG_LOCALE[lang]}">' + "".join(
            f'\n<meta property="og:locale:alternate" content="{OG_LOCALE[l]}">' for l in LANGS if l != lang)
        html_ = page(f"/{lang}/", c["title"], c["desc"], body(lang, c) + waitlist(lang, f"/{lang}/"), ld(lang, c), home=True, lang=lang,
                     head_extra=alts + og, hdr=header(lang, c), ftr=footer(lang, c), extra_css="market.css", quotes=False)
        write(f"/{lang}/", html_)

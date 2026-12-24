"""Guide articles. Plain HTML bodies; headings carry ids used for the table of contents."""
from posts import figs
from lib import INSTALL_EN as INSTALL

DR = "https://datareportal.com/reports/digital-2025-global-overview-report"
DW = "https://support.google.com/android/answer/9346420"

def _toc(body):
    import re
    return re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body)

YA = "https://about.instagram.com/blog/announcements/reels-algorithm-control"

IG_BODY = f"""
<p>Instagram is two apps in one. One part is your friends: messages, stories, the posts of people you chose to follow. The other part is a feed of short videos from strangers that never runs out. Most people who want to "quit Instagram" want to quit the second part and keep the first.</p>
<p>We make Reelquit, one of the blockers on this page. The free options come first, and we say where they are enough.</p>

<h2 id="turn-off">Can you turn off Reels on Instagram?</h2>
<p>No. As of December 2026 Instagram has no setting that disables Reels, removes the Reels tab or takes Reels out of Explore. You have three real options on Android:</p>
<ul>
<li><strong>See fewer Reels</strong> with Instagram's own settings. Free, and your messages keep working.</li>
<li><strong>Pause all of Instagram</strong> with Android's app timer. Free, but your messages stop too.</li>
<li><strong>Block only the Reels screen</strong> with a blocker app. Your messages keep working.</li>
</ul>

<h2 id="compare">The options side by side</h2>
<div class="tablewrap"><table>
<thead><tr><th scope="col">Option</th><th scope="col">Stops Reels?</th><th scope="col">Keeps DMs?</th><th scope="col">Cost</th></tr></thead>
<tbody>
<tr><td>Following feed</td><td>No, the Reels tab stays</td><td>Yes</td><td>Free</td></tr>
<tr><td>Your Algorithm</td><td>No, changes which Reels you get</td><td>Yes</td><td>Free</td></tr>
<tr><td>Instagram's daily limit</td><td>No, a reminder you can close</td><td>Yes</td><td>Free</td></tr>
<tr><td>Digital Wellbeing app timer</td><td>Yes, by pausing the whole app</td><td>No, once time is up</td><td>Free</td></tr>
<tr><td>A Reels blocker app</td><td>Yes</td><td>Yes, in most of them</td><td>Free or paid. Reelquit: €29.99/year or €9.99/month</td></tr>
</tbody></table></div>

<h2 id="free-instagram">Option 1: See fewer Reels with Instagram's settings</h2>
<h3>Switch your home feed to Following</h3>
<p>Tap the <strong>Instagram logo</strong> at the top of the home screen and choose <strong>Following</strong>. You'll see posts only from accounts you follow, newest first. Instagram goes back to the default feed the next time you open the app, and the Reels tab is still one tap away.</p>
<h3>Tell Your Algorithm what you don't want</h3>
<p>Open Reels or Explore and tap the icon in the <strong>upper right corner</strong> (two lines with hearts). Instagram shows the topics it thinks you like, and you can ask for less of each one. Since June 2026 the choice applies to your feed, Reels and Explore together, in English (<a href="{YA}" rel="noopener">Instagram's announcement</a>). It changes which Reels you get. It doesn't reduce how many there are.</p>
<h3>Snooze suggested posts</h3>
<p>On a suggested post in your feed, tap the <strong>three dots</strong> or the <strong>X</strong>. Instagram offers to hide that post or to snooze suggested posts for 30 days. You have to repeat it, and it doesn't touch the Reels tab or Explore.</p>
<h3>Set Instagram's daily limit</h3>
<p>Open your profile, tap the <strong>menu</strong> (three lines) and look for <strong>Time management</strong> or <strong>Time spent</strong>. When you reach the limit, Instagram shows a reminder that you can dismiss.</p>
<div class="note-box"><p><strong>Menus move.</strong> Instagram renames these settings often. If you can't find one, search the settings for "time" or "suggested".</p></div>

<h2 id="free-android">Option 2: Pause Instagram with Digital Wellbeing</h2>
<p>Open <strong>Settings › Digital Wellbeing &amp; parental controls</strong>, tap the dashboard, choose <strong>Instagram</strong> and set an <strong>app timer</strong>. When time is up, the app is paused until midnight (<a href="{DW}" rel="noopener">Google's help page</a>).</p>
<p>The timer counts the whole app. Ten minutes answering messages uses up the same budget as ten minutes of Reels, and when it ends your DMs are paused too. That's why many people raise the timer after a few days. <strong>Focus mode</strong>, in the same menu, also pauses the whole app, which suits study or work hours.</p>

<h2 id="blockers">Option 3: Block only Reels and keep your DMs</h2>
<p>A Reels blocker for Android uses the Accessibility service to notice when the Reels screen opens, then takes you back out. The rest of Instagram stays as it is. There are several, and some are free, for example <a href="https://dam-it.io/guides/block-instagram-reels-android" rel="noopener">Dam It!</a> and <a href="https://fluidfriction.app/blog/how-to-block-instagram-reels-android" rel="noopener">Fluid Friction</a> (free for Instagram Reels according to their own sites in December 2026; we haven't tested them).</p>
<h3>What to check before you install one</h3>
<ul>
<li><strong>Does it need your Instagram login?</strong> A blocker that works inside the real app doesn't.</li>
<li><strong>What does it say about Accessibility?</strong> It's a powerful permission. The privacy policy should say what the app reads and whether anything leaves your phone.</li>
<li><strong>Can you still open a Reel a friend sends?</strong> If not, you'll switch the blocker off sooner.</li>
<li><strong>Does it tell you when Android stops it?</strong> Battery savers close background apps, and then nothing is blocked.</li>
</ul>

<h2 id="reelquit">How to block Reels with Reelquit</h2>
<p>Reelquit blocks <strong>Reels and Explore</strong> in the Instagram app. Messages, stories, search, posting and your home feed keep working. A Reel a friend sends you plays once; swipe to the next one and you're taken back. It also covers YouTube Shorts, Facebook Reels and TikTok's For You.</p>
<p>It doesn't log into your account and never saves or sends your messages. You can read <a href="/guides/battery-privacy-bypass/">what it reads and how it can be bypassed</a>.</p>
{figs(("rq-apps", "Reelquit home: the apps you protect, checked and working."), ("rq-limits", "Limits: no Reels, or up to 20 minutes a day that you start yourself."))}
<ol>
<li><strong>Install Reelquit</strong> {INSTALL}</li>
<li><strong>Allow the Accessibility service</strong> when the app asks. Reelquit explains each step.</li>
<li><strong>Choose Instagram</strong> and keep Reels and Explore switched on.</li>
<li><strong>Decide on Scroll time.</strong> Leave it at zero for a full block, or allow up to 20 minutes a day that only starts when you press Start.</li>
<li><strong>Take Reelquit off battery optimisation</strong> if the app suggests it, so Android doesn't stop it in the background.</li>
<li><strong>Open Instagram and test it.</strong> Your chats open as usual. Tapping the Reels tab takes you back.</li>
</ol>

<h2 id="doesnt-work">What doesn't work, or isn't worth the risk</h2>
<ul>
<li><strong>Reinstalling Instagram or clearing its cache.</strong> Reels are part of every current version.</li>
<li><strong>Installing an old version.</strong> You lose security fixes, and Instagram eventually asks you to update.</li>
<li><strong>Modified Instagram apps.</strong> They can remove Reels, but they aren't made by Instagram, you log into your account through them, and they may break its terms.</li>
<li><strong>Guides that promise "disable Reels in 2 minutes".</strong> Many only show how to delete Reels you posted yourself.</li>
</ul>

<h2 id="which">Which one should you pick?</h2>
<p>If you only want fewer suggestions, use the Following feed and Your Algorithm. If Instagram as a whole takes too much time, use the app timer. If you open Instagram to answer someone and look up half an hour later, block the Reels screen, because that's the part that keeps you there. Our page on <a href="/guides/reels-addiction/">why it's hard to stop scrolling Reels</a> explains why.</p>
"""

IG = {
    "path": "/guides/block-instagram-reels-android/",
    "title": "How to block or turn off Instagram Reels on Android",
    "short": "Block Instagram Reels",
    "desc": "Can you turn off Reels on Instagram? Not in the settings. See what the free options really do and how to block Reels on Android while your DMs keep working.",
    "mins": 6,
    "modified": "2026-12-24",
    "shots": ["rq-apps", "rq-limits"],
    "answer": "You can't turn off Reels in Instagram's settings. For free, you can see fewer of them (Following feed, Your Algorithm, daily limit) or pause all of Instagram with Android's Digital Wellbeing timer, which also pauses your DMs. To block only Reels and keep your messages, use a Reels blocker app for Android. Some are free; ours, Reelquit, costs €29.99 a year or €9.99 a month and also blocks Explore.",
    "body": IG_BODY,
    "faq": [
        ("Can you disable Reels on Instagram?", "No. Instagram has no setting that disables Reels or removes the Reels tab. On Android, a blocker app can take you back out whenever the Reels screen opens."),
        ("Is there a way to block Reels on Instagram but keep messages?", "Yes, on Android. A blocker that works inside the Instagram app closes only the Reels screen, so your DMs, stories and search keep working. An app timer pauses your DMs as well."),
        ("Is there a free way to block Reels?", "Yes. Digital Wellbeing's app timer is free but pauses all of Instagram. Some Reels blocker apps for Android are also free. Check what each one says about the Accessibility permission before you install it."),
        ("Will I still see Reels my friends send me?", "With Reelquit, yes. A Reel sent to you in a chat plays once. Swiping on to the next one takes you back."),
        ("Can blocking Reels get my account banned?", "Reelquit doesn't log into Instagram or change the app. It only presses Back or switches tab on your phone, and nothing is posted or sent to Instagram. Modified Instagram apps are different, because you log in through them."),
        ("How do I remove suggested Reels from my home feed?", "Switch the home feed to Following, or snooze suggested posts for 30 days from the three dots on a suggested post. Reelquit doesn't change your home feed."),
        ("Does this work on iPhone?", "The Digital Wellbeing steps and Reelquit are for Android. The Instagram settings are the same on iPhone, and Apple's Screen Time can limit the whole app."),
    ],
    "howto": ("Block Instagram Reels on Android with Reelquit", [
        ("Install Reelquit", "Install Reelquit from Google Play."),
        ("Allow the Accessibility service", "Allow Reelquit's Accessibility service so it can recognise the Reels screen."),
        ("Choose Instagram", "Choose Instagram and keep Reels and Explore switched on."),
        ("Set Scroll time", "Leave Scroll time at zero for a full block, or allow up to 20 minutes a day that starts when you press Start."),
        ("Turn off battery optimisation", "Take Reelquit off battery optimisation so Android doesn't stop it."),
        ("Test it", "Open Instagram: messages open as usual and the Reels tab takes you back."),
    ]),
}

YT_BODY = f"""
<p>YouTube is still one of the best places on the internet to learn something. It is also home to Shorts, a vertical feed that plays one short clip after another. For a lot of people, the problem isn't YouTube. It's that a search for a tutorial ends in 40 minutes of Shorts.</p>
<p>Here's what you can do on Android, starting with the free options.</p>

<h2 id="why">Can you turn off Shorts in YouTube's settings?</h2>
<p>Partly. Since April 2026 YouTube lets you set the <strong>Shorts feed limit to 0 minutes</strong> in the Android and iPhone apps. Before that, the lowest limit was 15 minutes. With the limit at zero, Shorts leave the home page and scrolling the Shorts feed stops at a "you've reached your Shorts limit" screen (<a href="https://9to5google.com/2026/04/15/youtube-shorts-turn-off-zero-minute-timer-setting/" rel="noopener">9to5Google</a>, <a href="https://heise.de/-11259997" rel="noopener">heise online</a>).</p>
<p>It isn't a full off switch. Shorts still appear in your Subscriptions feed, a single Short still opens when you tap one, and the limit is a setting you can raise again in a few taps. YouTube said the option was live for supervised accounts and rolling out to everyone, so it may not be on every phone yet. The website and TV apps don't have it.</p>
<h3>How to set the Shorts limit to zero</h3>
<ol>
<li>Tap your <strong>profile picture</strong>, then the <strong>settings</strong> gear.</li>
<li>Open <strong>Time management</strong> and find the <strong>Shorts feed limit</strong>.</li>
<li>Choose <strong>0 minutes</strong>, then close and reopen YouTube.</li>
</ol>
<p>If your app has this setting, start here. It's free and it covers most of the problem. The rest of this guide is for when it isn't enough: Shorts in Subscriptions, a limit you keep raising, or a phone that doesn't have the option yet.</p>

<h2 id="free-youtube">Option 1: Free settings inside YouTube</h2>
<h3>Tell YouTube you want fewer Shorts</h3>
<p>On the home page, find a Shorts shelf and tap the <strong>three dots</strong> or the <strong>X</strong> next to it. Choose the option to see fewer Shorts or mark them as not interested. The shelf usually disappears from your home page for a while, often around 30 days, and then returns. The Shorts tab stays.</p>
<h3>Pause or turn off watch history</h3>
<p>In <strong>Settings › Manage all history</strong> (or <strong>History &amp; privacy</strong>), you can pause or turn off YouTube watch history. With history off, YouTube shows far fewer personalised recommendations on the home page, which some people find calmer. The trade-off is that you lose recommendations you might want, and the Shorts tab still works.</p>
<h3>Use YouTube's reminders</h3>
<p>Under <strong>Settings › General</strong>, YouTube has <strong>Remind me to take a break</strong> and <strong>Remind me when it's bedtime</strong>. They show a reminder over the video after the time you choose. You can dismiss it, so it works best as a nudge.</p>
<div class="note-box"><p><strong>Menus move.</strong> YouTube changes setting names from time to time. If a path doesn't match, open Settings and look under General or History &amp; privacy.</p></div>

<h2 id="free-android">Option 2: Free tools built into Android</h2>
<p>Android's <strong>Digital Wellbeing</strong> lets you set an <strong>app timer</strong> for YouTube (<strong>Settings › Digital Wellbeing &amp; parental controls</strong>, then tap YouTube in the dashboard). When the timer runs out, YouTube is paused for the rest of the day. <a href="{DW}" rel="noopener">Google's help page</a> covers the details.</p>
<p>A timer can't tell a Short from a 20-minute lecture. If you use YouTube for work, study or music, a tight timer gets in the way, and a loose one doesn't stop the Shorts habit. <strong>Focus mode</strong> in the same menu pauses YouTube completely during set hours, which is useful for study blocks.</p>
<h3>What about using YouTube in a browser?</h3>
<p>The mobile website also shows Shorts, and it's easy to switch back to the app. It's not a real fix on Android.</p>

<h2 id="reelquit">Option 3: Block Shorts and keep YouTube with Reelquit</h2>
<p>Reelquit blocks <strong>YouTube Shorts</strong> on Android while regular videos, subscriptions and search keep working. When the Shorts player or tab opens, Reelquit recognises it on your phone and steps you back out. Nothing you watch is saved or sent anywhere.</p>
{figs(("yt-shorts-off", "YouTube with Reelquit on: Shorts are off, everything else works."), ("rq-apps", "Reelquit home: your protected apps, checked and working."))}
<h3>Step by step</h3>
<ol>
<li><strong>Install Reelquit</strong> {INSTALL}</li>
<li><strong>Allow the Accessibility service</strong> when the app asks.</li>
<li><strong>Choose YouTube</strong> and switch on Shorts blocking.</li>
<li><strong>Optional: set Scroll time.</strong> Allow a few minutes of Shorts a day that only start when you press Start.</li>
<li><strong>Optional: add an app limit</strong> for YouTube as a whole if long videos are also a problem.</li>
<li><strong>Open YouTube and test it.</strong> Search and long videos work; the Shorts tab takes you back.</li>
</ol>

<h2 id="compare">Comparing the options</h2>
<div class="tablewrap"><table>
<thead><tr><th scope="col">Option</th><th scope="col">Effect on Shorts</th><th scope="col">Long videos</th><th scope="col">Cost</th></tr></thead>
<tbody>
<tr><td>Shorts feed limit at 0 minutes</td><td>Off the home page; still in Subscriptions</td><td>Unaffected</td><td>Free</td></tr>
<tr><td>"Fewer Shorts" on a shelf</td><td>Hides a shelf for a while</td><td>Unaffected</td><td>Free</td></tr>
<tr><td>Watch history off</td><td>Fewer recommendations, tab stays</td><td>Fewer recommendations</td><td>Free</td></tr>
<tr><td>Break and bedtime reminders</td><td>Reminder only</td><td>Reminder only</td><td>Free</td></tr>
<tr><td>Digital Wellbeing timer</td><td>Pauses all of YouTube</td><td>Paused too</td><td>Free</td></tr>
<tr><td>Reelquit</td><td>Blocked</td><td>Work as usual</td><td>€29.99/year or €9.99/month</td></tr>
</tbody></table></div>


<h2 id="troubleshoot">If Shorts still show up</h2>
<p>YouTube updates often, and an update can change how a screen is built. If something slips through Reelquit, work through this list:</p>
<ul>
<li><strong>Check Home in Reelquit.</strong> It should say "Protection is on". If it doesn't, turn the Accessibility service back on.</li>
<li><strong>Update both apps.</strong> Install the latest YouTube and the latest Reelquit from Google Play.</li>
<li><strong>Turn off battery optimisation for Reelquit.</strong> Some phones stop background services to save power. Reelquit shows a protection alert when that happens.</li>
<li><strong>Tell us.</strong> In Reelquit, open Settings and choose "Reels still showing? Get help or a refund". It opens an email with the details we need to fix the blocking rules.</li>
</ul>

<h2 id="habits">Habits that help</h2>
<ul>
<li><strong>Search, don't browse.</strong> Open YouTube with a goal: type what you need instead of starting from the home page.</li>
<li><strong>Use playlists and Watch Later.</strong> Save videos when you find them and watch them at a set time.</li>
<li><strong>Keep the phone out of bed.</strong> Short clips are hardest to stop at night. Sleep Mode in Reelquit, or Bedtime mode in Android, closes the door on schedule.</li>
<li><strong>Taper if you need to.</strong> If going from an hour of Shorts to none feels like too much, start with 20 minutes of Scroll time and let Lower slowly bring it down over 7 or 14 days.</li>
</ul>
"""

YT = {
    "path": "/guides/turn-off-youtube-shorts-android/",
    "title": "How to turn off YouTube Shorts on Android",
    "short": "Turn off YouTube Shorts",
    "desc": "YouTube now lets you set the Shorts feed limit to 0 minutes. Here is how, what it still lets through, and how to block Shorts fully while keeping regular YouTube.",
    "mins": 6,
    "answer": "Partly. Since April 2026 the YouTube app lets you set the Shorts feed limit to 0 minutes (profile picture › Settings › Time management). That takes Shorts off the home page, but they still show in Subscriptions, a tapped Short still plays and the limit can be raised again. To block the Shorts tab and player completely while regular videos, subscriptions and search keep working, use a blocker such as Reelquit.",
    "body": YT_BODY,
    "faq": [
        ("Is there a setting to disable YouTube Shorts permanently?", "Not completely. Setting the Shorts feed limit to 0 minutes under Time management takes Shorts off the home page, but they still appear in Subscriptions and the limit can be changed back. A blocker like Reelquit stops the Shorts tab and player from opening on Android."),
        ("Does turning off watch history remove Shorts?", "It reduces personalised recommendations on the home page, but the Shorts tab and Shorts in search still work."),
        ("Will blocking Shorts affect long YouTube videos?", "Not with Reelquit. Regular videos, subscriptions and search work as usual; only Shorts are blocked."),
        ("Can I still watch a Short someone sends me?", "Yes. A video a friend sends you still plays."),
        ("Does YouTube Premium remove Shorts?", "No. Premium removes ads and adds background play and downloads, but Shorts are still there."),
    ],
    "howto": ("Block YouTube Shorts on Android with Reelquit", [
        ("Install Reelquit", "Install Reelquit from Google Play."),
        ("Allow the Accessibility service", "Allow Reelquit's Accessibility service."),
        ("Choose YouTube", "Choose YouTube and switch on Shorts blocking."),
        ("Set Scroll time", "Optionally allow a few minutes of Shorts a day that start when you press Start."),
        ("Test it", "Open YouTube: search and long videos work, and the Shorts tab takes you back."),
    ]),
}

TT_BODY = f"""
<p>TikTok is built around one screen: For You. It's the first thing you see when the app opens, and it's tuned to keep you swiping. Some people use TikTok mostly to message friends, check a few creators or post their own videos. For them, For You is the part that takes over.</p>
<p>This guide covers what TikTok itself lets you change, what Android offers, and how to block the For You feed while the rest of the app keeps working.</p>

<h2 id="why">Can you turn off For You in TikTok?</h2>
<p>No. For You is TikTok's main feed and opens by default. There's no setting to hide it or to make the app open on another tab. What TikTok does offer are ways to shape the feed and limit time in the app.</p>


<h2 id="hard">Why For You is hard to put down</h2>
<p>Most entertainment has a natural stopping point: the end of an episode, the last page of a chapter. For You has none. It opens straight into a full-screen video that plays by itself, and every swipe brings a new one you didn't pick. Each video is short, so stopping always feels like it can wait one more.</p>
<p>That's why "I'll just check one thing" so often turns into half an hour. It isn't a lack of willpower; the feed has no end on purpose. The fix that tends to work is to change the screen you land on, not to try harder while you're on it.</p>

<h2 id="free-tiktok">Option 1: Free settings inside TikTok</h2>
<h3>Switch to Following</h3>
<p>At the top of the home screen, tap <strong>Following</strong> to see videos only from accounts you follow. It's a smaller, slower feed. TikTok still opens on For You next time, so this depends on remembering every time.</p>
<h3>Set a daily screen time limit</h3>
<p>Open <strong>Profile › menu › Settings and privacy › Screen time</strong> (named <strong>Digital Wellbeing</strong> in some versions) and set a <strong>daily screen time</strong> limit. When you reach it, TikTok asks for a passcode to keep watching. TikTok has said that accounts of users under 18 get a 60-minute daily limit by default. The same menu has break reminders and, in many versions, sleep reminders.</p>
<h3>Reset or tune the feed</h3>
<p>Under <strong>Settings and privacy › Content preferences</strong>, you can <strong>refresh your For You feed</strong> (start recommendations from scratch), <strong>filter keywords</strong> you don't want to see, and in some regions adjust topics. Long-press a video and tap <strong>Not interested</strong> to push similar videos down. These change what's in the feed, not how much of it you watch.</p>
<div class="note-box"><p><strong>Menus move.</strong> TikTok's settings differ between versions and countries. If a step doesn't match, search inside Settings and privacy for "screen time" or "content".</p></div>

<h2 id="free-android">Option 2: Free tools built into Android</h2>
<p>In <strong>Settings › Digital Wellbeing &amp; parental controls</strong>, set an <strong>app timer</strong> for TikTok, or add it to <strong>Focus mode</strong> to pause it during work or study hours (<a href="{DW}" rel="noopener">Google's guide</a>). Unlike TikTok's own limit, Android's timer really pauses the app until midnight unless you change the setting. The downside is the same as with every app timer: messages and posting stop too.</p>

<h2 id="reelquit">Option 3: Block For You with Reelquit</h2>
<p>Reelquit blocks TikTok's <strong>For You</strong> feed on Android. Messages, search and posting keep working, so you can still reply to friends and share your own videos. When For You opens, Reelquit recognises it on your phone and moves you away from it or covers it, and mutes the video playing underneath.</p>
{figs(("tt-following", "TikTok with Reelquit on: it opens on Following instead of For You."), ("rq-stats", "Stats: blocked attempts and time saved."))}
<h3>Step by step</h3>
<ol>
<li><strong>Install Reelquit</strong> {INSTALL}</li>
<li><strong>Allow the Accessibility service</strong> when asked.</li>
<li><strong>Choose TikTok</strong> and switch on For You blocking.</li>
<li><strong>Set Scroll time</strong> if you want some For You each day. It only starts when you press Start, and stops when time is up.</li>
<li><strong>Turn on Sleep Mode</strong>, for example 10 PM to 7 AM, if late-night swiping is the main problem.</li>
<li><strong>Open TikTok and test it.</strong> Your inbox opens; For You doesn't.</li>
</ol>

<h2 id="compare">Comparing the options</h2>
<div class="tablewrap"><table>
<thead><tr><th scope="col">Option</th><th scope="col">Effect on For You</th><th scope="col">Messages and posting</th><th scope="col">Cost</th></tr></thead>
<tbody>
<tr><td>Following tab</td><td>Avoided while you remember</td><td>Work</td><td>Free</td></tr>
<tr><td>TikTok screen time limit</td><td>Passcode prompt after the limit</td><td>Prompt applies to the whole app</td><td>Free</td></tr>
<tr><td>Refresh feed, keywords, Not interested</td><td>Changes content, not time</td><td>Work</td><td>Free</td></tr>
<tr><td>Digital Wellbeing timer</td><td>Pauses all of TikTok</td><td>Paused too</td><td>Free</td></tr>
<tr><td>Reelquit</td><td>Blocked</td><td>Work</td><td>€29.99/year or €9.99/month</td></tr>
</tbody></table></div>


<h2 id="troubleshoot">If For You videos still show up</h2>
<p>TikTok updates often, and an update can change how a screen is built. If something slips through Reelquit, work through this list:</p>
<ul>
<li><strong>Check Home in Reelquit.</strong> It should say "Protection is on". If it doesn't, turn the Accessibility service back on.</li>
<li><strong>Update both apps.</strong> Install the latest TikTok and the latest Reelquit from Google Play.</li>
<li><strong>Turn off battery optimisation for Reelquit.</strong> Some phones stop background services to save power. Reelquit shows a protection alert when that happens.</li>
<li><strong>Tell us.</strong> In Reelquit, open Settings and choose "Reels still showing? Get help or a refund". It opens an email with the details we need to fix the blocking rules.</li>
</ul>

<h2 id="habits">Making it stick</h2>
<ul>
<li><strong>Know your trigger times.</strong> For most people it's the first minutes after waking and the last hour before sleep. Cover those first.</li>
<li><strong>Use Hard Mode for the weak moment.</strong> In Reelquit, Hard Mode adds a wait (30 seconds up to until tomorrow) before you can loosen your settings. Most late-night "just five minutes" urges pass during the wait.</li>
<li><strong>Keep what you value.</strong> If TikTok is where a few creators you love post, follow them and watch them in Following. You don't have to lose them to lose the feed.</li>
<li><strong>Do the maths once.</strong> Our <a href="/calculator/">screen-time calculator</a> shows what your daily minutes add up to over a year.</li>
</ul>
"""

TT = {
    "path": "/guides/stop-tiktok-for-you-feed/",
    "title": "How to stop TikTok's For You feed from taking over",
    "short": "Stop TikTok For You",
    "desc": "TikTok has no setting to turn off For You. Here's what TikTok's own limits, feed resets and Android's tools can do, and how to block For You while keeping messages.",
    "mins": 6,
    "answer": "TikTok doesn't let you turn off the For You feed. For free, you can use the Following tab, set TikTok's daily screen time limit, refresh or filter your feed, or pause the whole app with Android's Digital Wellbeing timer. To block For You while messages, search and posting keep working, use a blocker such as Reelquit.",
    "body": TT_BODY,
    "faq": [
        ("Can I make TikTok open on the Following tab?", "No. TikTok opens on For You by default and there's no setting to change that. You can tap Following each time, or block For You with a tool like Reelquit."),
        ("Does refreshing the For You feed reduce my screen time?", "Not by itself. It resets which videos are recommended, but the feed stays endless."),
        ("Is TikTok's daily limit a hard stop?", "No. When you reach it, TikTok asks for a passcode, and you can choose to keep watching. Android's Digital Wellbeing timer is stricter but pauses the whole app."),
        ("Can I still send and receive TikTok messages with Reelquit?", "Yes. Reelquit blocks For You; messages, search and posting keep working."),
        ("Does Reelquit work on iPhone?", "Not yet. Reelquit is for Android 8.0 and later; an iPhone version is planned."),
    ],
    "howto": ("Block TikTok's For You feed on Android with Reelquit", [
        ("Install Reelquit", "Install Reelquit from Google Play."),
        ("Allow the Accessibility service", "Allow Reelquit's Accessibility service."),
        ("Choose TikTok", "Choose TikTok and switch on For You blocking."),
        ("Set Scroll time and Sleep Mode", "Optionally allow a daily Scroll time and turn on Sleep Mode for the night."),
        ("Test it", "Open TikTok: messages open, For You does not."),
    ]),
}

CMP_BODY = f"""
<p>There are two ways to use less of an app on your phone. You can cap the time you spend in it, or you can remove the part that keeps you there. Android, iPhone and most social apps push the first approach. This guide explains how the two differ, where each one fails, and how to combine them.</p>
<p>For scale: GWI data reported in <a href="{DR}" rel="noopener">DataReportal's Digital 2025 report</a> puts the typical internet user at 2 hours and 21 minutes of social media a day. Even a part of that adds up fast; 45 minutes a day is about 274 hours a year.</p>

<h2 id="definitions">What each approach does</h2>
<p><strong>A screen-time limit</strong> counts minutes in an app and does something when you reach a number: shows a reminder, asks for a passcode or pauses the app. Examples are Android's Digital Wellbeing app timers, Instagram's time management reminder and TikTok's daily screen time limit.</p>
<p><strong>Blocking the feed</strong> leaves the app open but removes one part of it: the endless short-video feed. You can still message, post and look up a profile. Reelquit does this for Instagram Reels and Explore, YouTube Shorts, Facebook Reels and TikTok's For You.</p>

<h2 id="why-limits-leak">Why limits often leak</h2>
<h3>They count the useful minutes too</h3>
<p>A timer can't tell a chat from a Reel. If you spend 15 minutes replying to friends, that comes out of the same budget as 15 minutes of scrolling. People either set the limit high enough to cover messages, which leaves plenty of room for the feed, or set it low and lose their messages by noon.</p>
<h3>They ask you to decide at the worst moment</h3>
<p>Most limits end with a choice: dismiss, enter a passcode or change the setting. That choice arrives when you're deep in the feed and least likely to stop. Reminders that are one tap from "ignore" tend to become background noise.</p>
<h3>They don't change what's waiting inside</h3>
<p>The first minutes under a limit are spent the same way as before: open the app, land in the feed. The limit only shortens the session; the pull is still there next time.</p>

<h2 id="why-blocking-works">Why blocking the feed tends to work</h2>
<ul>
<li><strong>It removes the trigger.</strong> If the feed doesn't open, there's no first video and no "one more". You don't need to stop; you never start.</li>
<li><strong>It keeps the reason you opened the app.</strong> You still get your messages and your friends' posts, so there's no reason to turn the blocker off to talk to someone.</li>
<li><strong>The decision happens once, when you're calm.</strong> You choose what to block while setting it up, not at 1 AM in the middle of a video.</li>
</ul>
<p>Blocking isn't magic. You can still spend a long time in the parts that remain, and if a whole app is the problem, removing one feed won't fix it. It works best when the feed, not the app, is what you want to give up.</p>

<h2 id="when-limits">When a limit is the better tool</h2>
<ul>
<li><strong>Apps with no part you need.</strong> If a game or app is all feed, a timer or simply uninstalling it is cleaner.</li>
<li><strong>Total phone time.</strong> Digital Wellbeing's dashboard and Bedtime mode help with your overall day, not just one feed.</li>
<li><strong>Long videos.</strong> Blocking Shorts won't stop a three-hour YouTube evening. A YouTube app limit will.</li>
<li><strong>Younger children.</strong> Parental-control tools such as Google Family Link set limits a child can't change. Reelquit is a self-control app and isn't meant for children under 13.</li>
</ul>

<h2 id="compare">Side by side</h2>
<div class="tablewrap"><table>
<thead><tr><th scope="col"></th><th scope="col">Screen-time limit</th><th scope="col">Feed blocking</th></tr></thead>
<tbody>
<tr><th scope="row">What it targets</th><td>All time in the app</td><td>The short-video feed only</td></tr>
<tr><th scope="row">Messages</th><td>Count against the limit; paused when time is up</td><td>Keep working</td></tr>
<tr><th scope="row">When you decide</th><td>When the limit hits</td><td>Once, at setup</td></tr>
<tr><th scope="row">Easy to override</th><td>Usually one or two taps</td><td>Needs a settings change; Hard Mode can add a wait</td></tr>
<tr><th scope="row">Best for</th><td>Apps with no useful part, total phone time</td><td>Apps you need for people, feeds you want gone</td></tr>
</tbody></table></div>

<h2 id="combine">A setup that combines both</h2>
<ol>
<li><strong>Block the feeds</strong> in the apps you use for people: Reels and Explore in Instagram, Shorts in YouTube, For You in TikTok, Reels in Facebook.</li>
<li><strong>Keep a little Scroll time if a full block feels harsh.</strong> In Reelquit it's a daily allowance per app that starts only when you press Start.</li>
<li><strong>Put an app limit on whole apps that are pure time-sinks.</strong> Use Digital Wellbeing or Reelquit's app limits.</li>
<li><strong>Schedule quiet hours.</strong> Sleep Mode every night, Focus sessions for work or study.</li>
<li><strong>Protect your settings from yourself.</strong> Hard Mode adds a wait of 30 seconds, 5 minutes, 1 hour or until tomorrow before you can loosen anything.</li>
<li><strong>Taper instead of quitting cold.</strong> Lower slowly reduces your allowance over 7 or 14 days.</li>
</ol>

<h2 id="free-setup">How to set up the free Android tools</h2>
<p>Open <strong>Settings › Digital Wellbeing &amp; parental controls</strong>. Tap the dashboard to see time per app and set an <strong>app timer</strong> for any app. Use <strong>Focus mode</strong> to pause chosen apps on a schedule, and <strong>Bedtime mode</strong> to quiet the phone at night. Google's <a href="{DW}" rel="noopener">Digital Wellbeing help page</a> has the details for your phone.</p>
"""

CMP = {
    "path": "/guides/screen-time-limits-vs-blocking/",
    "title": "Screen-time limits vs. blocking the feed: what actually works",
    "short": "Limits vs. blocking",
    "desc": "Screen-time limits cap a whole app; feed blocking removes only the endless scroll. How they differ, why limits often leak, and how to combine both on Android.",
    "mins": 6,
    "answer": "Screen-time limits cap all time in an app, so they also cut off messages and are easy to dismiss in the moment. Blocking the feed removes only the endless short-video part and keeps the rest of the app, so the decision is made once, at setup. For apps you use to talk to people, blocking the feed usually works better; for apps with no useful part, a limit or uninstalling is simpler.",
    "body": CMP_BODY,
    "faq": [
        ("Are screen-time limits useless?", "No. They're useful for total phone time, for apps with no part you need, and for long-form video. They're weaker for feeds inside apps you also use for messages."),
        ("Is blocking the feed too strict?", "It doesn't have to be. Reelquit's Scroll time lets you keep a small daily allowance that only starts when you press Start."),
        ("Can I use Digital Wellbeing and Reelquit together?", "Yes. Many people block the feeds with Reelquit and use Digital Wellbeing's Bedtime mode or app timers for the rest of the phone."),
        ("How much time does short video really take?", "It varies a lot. GWI data in DataReportal's Digital 2025 report puts typical social media use at 2 hours and 21 minutes a day. Check your own number in Digital Wellbeing, then try the calculator."),
    ],
}

ARTICLES = []
for a in (IG, YT, TT, CMP):
    a["toc"] = _toc(a["body"])
    ARTICLES.append(a)

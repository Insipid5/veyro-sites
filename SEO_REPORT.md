# reelsblocker.app: SEO and AI-visibility audit (2026-12-04)

Scope: the live site https://reelsblocker.app (branch `main`) and the built pages of branch `markets-1` (PR #1), then the fixes and new pages on branch `seo-1`. Method: crawl of all 30 built HTML pages (titles, descriptions, H1s, canonicals, hreflang, JSON-LD, alt text, internal links), live HTTP headers, robots.txt, sitemap.xml and llms.txt, web searches for keywords, competitors and brand presence, and Playwright screenshots at 1440 px and 390 px.

Limits: no keyword-volume tool (no DataForSEO, GSC or Ahrefs data), so difficulty and intent are judged from the live search results, not measured. Core Web Vitals were not measured (the site is static HTML on Cloudflare with preloaded fonts and lazy images, so we expect them to be fine). The claude-seo script runtime was not set up in this environment, so the checks were run with a small local script instead.

## Scores (heuristic, 0 to 100)

| Area | Before | After | Notes |
|---|---|---|---|
| Technical | 88 | 92 | Static, HTTPS, HSTS, clean canonicals, sitemap, IndexNow key. Legacy `/privacy` `/terms` `/support` redirected with 302; now 301. |
| On-page | 85 | 90 | Good titles and descriptions, one H1 each, answer boxes. Missing `og:locale` on non-market pages; added. |
| Content | 72 | 85 | 4 solid guides, but the YouTube guide was out of date (see fix 1). No comparison, problem or Facebook pages. 6 new pages added. |
| Schema | 78 | 86 | Organization, WebSite, MobileApplication, FAQPage, Article, BreadcrumbList are valid. Article had no `inLanguage`, `about` or screenshots; added. HowTo is kept on the old guides but gives no rich result (retired 2023); not used on new pages. FAQPage no longer gives Google rich results but still helps AI answers. |
| GEO / AI citability | 62 | 74 | Raw HTML, all AI search bots allowed, llms.txt present, short-answer blocks on every guide. Brand has no presence off-site yet (expected before launch). |
| Images | 85 | 92 | All alt text present. Guides had no images; now each guide shows 2 real app screenshots. |
| **Weighted total** | **79** | **87** | Performance excluded (not measured). |

## GEO and AI-citability check

- Crawler access (robots.txt): OAI-SearchBot (ChatGPT search), Claude-SearchBot, PerplexityBot, Googlebot and Bingbot are allowed. Training bots (GPTBot, ClaudeBot, Google-Extended, CCBot, Applebot-Extended) are also allowed; that's a licensing choice, not a visibility one.
- llms.txt: present, factual, now also lists the 6 new pages and a German section. Google ignores llms.txt; other assistants may use it.
- Rendering: every page is plain server HTML, so crawlers that don't run JavaScript see everything.
- Quotable answers: every guide opens with a 60 to 90 word "Short answer" box. The new pages follow the same pattern.
- Entity clarity: "Reelquit", "Reelquit: Block Reels & Shorts", the developer Veyro and the package `app.reelquit.android` are stated the same way on the site, in JSON-LD and in llms.txt.
- Search and entity check (WebSearch, 2026-12-04): a search for "Reelquit app block reels" returns no Reelquit result. Category searches ("best app to block reels and shorts android 2026", "SocialLite alternative") return store listings, Product Hunt and listicles such as habitdoom.com's "SocialLite Alternatives". Assistants can't cite Reelquit until it is indexed and mentioned elsewhere. Recheck on 2027-01-04, or 30 days after launch.

## Content and accuracy findings

1. **The YouTube guide was wrong.** It said YouTube has no way to turn off Shorts. Since April 2026 the app lets you set the Shorts feed limit to 0 minutes (9to5Google, 15 April 2026; heise online). Shorts still show in Subscriptions. This is the kind of outdated claim that AI answers penalise. Fixed: new section, steps, table row, short answer, FAQ and "Updated 4 December 2026".
2. Trial wording (fixed 2026-12-04). The paywall A/B test gives some users no trial and some a paid 7-day intro offer, so no page promises a free trial. Site copy, schema offers, FAQ answers and llms.txt say "€29.99 a year or €9.99 a month. Cancel anytime in Google Play." (DE/FR/SV too). Terms section 3 and the Help "How do I cancel?" answer (4 languages) now cover a possible free trial, paid introductory period or discounted first year, with the exact price, length and renewal shown on the Google Play purchase screen. The home-screen screenshot with the trial line is no longer used: pages use an unedited crop of the real screen below that line (`rq-apps-*`), and the hero centre phone is the real TikTok "Following" screen.
3. `/` and `/en/` are both English home pages, each with its own canonical. They are written differently enough not to be duplicates, but `/` isn't in the hreflang group. Fine for now; if `/en/` turns out to be the main English landing page, point the `x-default` at `/` or 301 `/en/` to `/`.
4. Market pages link to the Play listing, which returns 404 until the app is public. That's fine, because the site goes live together with the app.

## The 10 highest-impact fixes

| # | Fix | Status |
|---|---|---|
| 1 | Correct the YouTube Shorts guide (0-minute Shorts limit) | Done |
| 2 | SocialLite alternative page, EN + DE, facts cited from SocialLite's own site and App Store listing | Done |
| 3 | Reels addiction problem page, EN + DE, with the Psychological Bulletin 2025 review | Done |
| 4 | Facebook Reels how-to (only feed with no guide yet) | Done |
| 5 | Digital minimalism on Android page | Done |
| 6 | Real app screenshots in every guide, also listed in the Article schema | Done |
| 7 | Article schema: `inLanguage`, `@id`, `about` the app, `dateModified`, screenshot images; `article:published_time` / `modified_time`; `og:locale` on every page | Done |
| 8 | hreflang pairs (EN/DE, plus x-default) for translated posts in the page head and in sitemap.xml; DE posts linked from the DE footer; new EN posts in the footer, guides index and llms.txt | Done |
| 9 | Legacy `/privacy` `/terms` `/support` redirects changed from 302 to 301; generator no longer resets the privacy policy's `dateModified` | Done |
| 10 | Off-site entity: add `sameAs` (Play listing, any social profiles) to the Organization and app schema once they exist, and get Reelquit listed on the "SocialLite alternatives" and "best Reels blocker" lists and on Reddit threads | **Owner, after launch** |

## Keyword and content plan

Ranked by intent (how close to installing) and how beatable the current results look. Volumes weren't measured.

| # | Page | Main queries | Intent | Difficulty | Status |
|---|---|---|---|---|---|
| 1 | SocialLite alternative for Android (EN), SocialLite-Alternative (DE) | sociallite alternative, apps like sociallite, sociallite android | Buying | Low: one listicle and store pages rank | **Written** |
| 2 | Reels addiction (EN), Reels-Sucht (DE) | reels addiction, how to stop scrolling reels, Reels Sucht, doomscrolling stoppen | Problem, early | Medium: news sites and Medium posts, mostly thin | **Written** |
| 3 | How to hide Reels on Facebook for Android | hide facebook reels, remove reels from facebook, Facebook Reels ausblenden | How-to | Low to medium: 2024 articles, browser add-ons | **Written** |
| 4 | Digital minimalism on Android | digital minimalism android, minimalist phone setup | Interest | Medium | **Written** |
| 5 | German, French and Swedish versions of the Instagram Reels guide | Instagram Reels deaktivieren, désactiver les Reels Instagram, stänga av Reels Instagram | How-to, high volume | Medium: EaseUS, GIGA, CapCut rank with weak answers | Next |
| 6 | Best apps to block Reels and Shorts on Android (fair list incl. Scrolless, Focsy, Decafly, SocialLite) | best reels blocker android, youtube shorts blocker app | Buying | Medium | Next, after launch so Reelquit can be tested side by side |
| 7 | "How to remove Reels from Instagram" | how to remove reels from instagram, disable reels | How-to | Medium | Covered by the existing Instagram guide; add the phrase to its intro and FAQ if GSC shows impressions |
| 8 | YouTube Shorts blocker (DE/FR) | YouTube Shorts blockieren, bloquer les Shorts YouTube | How-to | Medium | Next |
| 9 | TikTok For You blocker | tiktok for you blocker, block fyp | How-to | Low | Covered by the existing TikTok guide |
| 10 | Studying without your phone (students) | stop scrolling while studying | Problem | Low | Later, extends /for/students/ |

## Pages written on this branch

- `/guides/sociallite-alternative-android/` (EN) and `/de/ratgeber/sociallite-alternative/` (DE): side-by-side table, when each app is the better pick, free options, method. SocialLite facts come only from sociallite.app, sociallite.app/pricing and its App Store listing (checked 2026-12-04). No logos, no ratings, no criticism. It says plainly where SocialLite fits better (iPhone, Snapchat, available today, family plans).
- `/guides/reels-addiction/` (EN) and `/de/ratgeber/reels-sucht/` (DE): cites the 2025 Psychological Bulletin review (doi:10.1037/bul0000498) and its limits, plus a medical disclaimer.
- `/guides/hide-facebook-reels-android/` (EN)
- `/guides/digital-minimalism-android/` (EN)
- Each has a short answer, contents list, 2 real screenshots, FAQ, Article + FAQPage + BreadcrumbList JSON-LD, internal links, sitemap and llms.txt entries, and hreflang where translated. The copy was checked for AI-writing patterns and rewritten where needed.
- Checked in Chromium at 1440 px and 390 px: no horizontal overflow, no console errors, tables fit on mobile, screenshots load. (Lazy images show as empty frames in a full-page capture. Scrolled to, they load.)

## What Filip should do at launch

1. Merge this PR together with PR #1 when the app is public, then in Google Search Console and Bing Webmaster Tools resubmit `https://reelsblocker.app/sitemap.xml` and request indexing for the 6 new URLs and the updated YouTube guide.
2. Launch day: set `PLAY_LIVE = True` in `_src/reelsblocker/lib.py`, run `python3 _src/reelsblocker/build.py`, commit. Play buttons then link to the listing and the schema gets download URLs.
3. Once the Play listing is live, add it as `sameAs` and `downloadUrl` on the home page app schema.
4. After launch, test the app next to SocialLite on Android and update the comparison table. Recheck SocialLite's prices every few months; the page says when they were checked.
5. Get mentioned: reply in Reddit threads about blocking Reels on Android, and ask habitdoom.com and similar "SocialLite alternatives" lists to include Reelquit.

## iPhone waitlist and Play launch switch (added 2026-12-04)

- **Launch switch**: `PLAY_LIVE = False` in `_src/reelsblocker/lib.py`. While it is False, every Google Play button reads "Coming soon on Google Play" (BALD BEI / BIENTÔT SUR / SNART PÅ) and is not a link, and no Play URL is in the schema. Set it to True and rebuild on launch day.
- **Waitlist form**: "Get Reelquit for iPhone: join the waitlist" on `/` and `/en/ /de/ /fr/ /sv/`, with a required consent box linking to the privacy policy. Works without JavaScript (plain POST, then back to the page with `?waitlist=ok`).
- **Backend**: `functions/api/waitlist.js` (Cloudflare Pages Function). Checks the email and consent, has a hidden honeypot field, rate-limits to 5 sign-ups per hour per hashed IP (the IP itself is never stored), and stores `email:<sha256>` → `{email, locale, source, created, status: "pending", list: "iphone"}` in KV. No third-party calls. If the KV binding is missing it answers 503 "waitlist not open yet". It has been tested locally with a mocked KV: valid, invalid, no consent, honeypot, missing binding, no-JS redirect and rate limit.
- **Privacy**: section 8 of the privacy policy (EN/DE/FR/SV) now covers the waitlist: purpose, Cloudflare Workers KV, consent basis, hashed IP for 1 hour, deletion after the launch email or within 24 months at the latest, deletion on request via support@reelsblocker.app.
- **Double opt-in**: no confirmation email is sent yet, because the site has no email-sending service. Entries are stored as `status: "pending"`. If you want true double opt-in, add a sender (for example Cloudflare Email Routing → Workers send, or Resend) and a `/api/waitlist/confirm` link. The form copy promises only "one email when the iPhone version is ready".

### Owner steps (Cloudflare dashboard, about 3 minutes; there's no Cloudflare API access from here)
1. Cloudflare dashboard → **Storage & Databases → KV → Create namespace**, name it `reelquit-waitlist`.
2. **Workers & Pages → the reelsblocker.app Pages project → Settings → Bindings → Add → KV namespace**: variable name `WAITLIST`, namespace `reelquit-waitlist`. Add it to **Production** (and Preview if you want to test on preview URLs).
3. Optional: **Settings → Variables and Secrets → Add** a secret `WAITLIST_SALT` (any random string) for the IP hash.
4. Check that the project's **Root directory** (Settings → Build) is the repository root, so Pages finds `/functions`. The build output directory stays `reelsblocker`. If the root directory is `reelsblocker`, move `functions/` into `reelsblocker/functions/`.
5. Redeploy. Test: open the site, join with your own email, then in KV look for a key starting with `email:`.
6. Export the list later in KV (or with `wrangler kv key list --binding WAITLIST`) and send the launch email from support@reelsblocker.app. Delete the entries after that email, as the privacy policy promises.

## Keyword & competitor map (DE first, then FR and SV)

**What competitors do.** Android Reels and Shorts blockers on Google Play are small. Scrolless lists 1K+ downloads and no account (Instagram, YouTube, TikTok, Facebook, Snapchat). Focsy and "Reels Blocker: Block Shorts" list 100+ downloads; the latter closes TikTok completely and contains ads. SocialLite is the big brand (iPhone first; App Store listing, 20K ratings). A competitor's review of SocialLite on iPhone (habitdoom.com, 25 Nov 2026) reports Instagram shown as a website inside the app with your Instagram login, paywalled features and blocks that are easy to undo. None of these apps has local-language content in DE, FR or SV. Searches in those languages are answered by tool-vendor content farms (EaseUS, CapCut, Filmora, AirDroid), tech news about YouTube's 0-minute setting (heise, mobiflip, netzwelt, clubic, journaldugeek), TikTok's help pages and Firefox add-on listings. None of those pages helps a reader who wants to keep Instagram but lose the Reels.

**Our verified advantages** (from the app's own market-page copy and Privacy Policy): Android; covers Instagram (Reels, Explore, suggested posts), YouTube Shorts, Facebook Reels and TikTok For You; DMs, stories, search and posting keep working; works inside the real apps via Accessibility (no Instagram login); no account; nothing read is stored or sent. Not unique on every point: Scrolless also covers TikTok and Facebook without an account. So the pages lead with "keep your DMs" and honest how-tos, not with "only app that…".

| Market | Query (local phrasing) | Intent | Who ranks now (WebSearch, 2026-12-04) | Our page | Why we can win |
|---|---|---|---|---|---|
| DE | Instagram Reels deaktivieren / ausschalten | How-to, high volume | EaseUS, GIGA, CapCut, lilachbullock | /de/ratgeber/instagram-reels-deaktivieren/ | Top results answer "delete your own Reels" or pad with tool ads; ours answers the real question, in German, with DM-keeping options compared |
| DE | YouTube Shorts deaktivieren | How-to, news-driven | heise, mobiflip, netzwelt, winfuture, filmora, airdroid | /de/ratgeber/youtube-shorts-deaktivieren/ | News pages explain the 0-minute limit but not what it misses (Subscriptions, single Shorts); evergreen guide + table |
| DE | TikTok „Für dich“ ausschalten | How-to | TikTok support pages, Vodafone (feed reset), redact.dev | /de/ratgeber/tiktok-fuer-dich-ausschalten/ | Almost no editorial answer in German; TikTok's own pages don't say "it can't be turned off" |
| DE | Reels Blocker App Android / Instagram ohne Reels App | Buying | Play listings, Firefox add-ons, App Store pages | /de/ratgeber/reels-blocker-app-android/ | No German buyer's guide exists; checklist ranks for "worauf achten" plus app-name queries |
| DE | Reels Sucht / doomscrolling stoppen | Problem | News and lifestyle articles | /de/ratgeber/reels-sucht/ (earlier commit) | Research-backed, practical, links into the how-tos |
| DE | SocialLite Alternative | Buying | habitdoom (EN), App Store | /de/ratgeber/sociallite-alternative/ (earlier commit) | Only German comparison; fair, sourced |
| FR | désactiver les Reels Instagram / supprimer les Reels | How-to | CapCut FR, Spanish pages, App Store, Firefox add-ons | /fr/guides/desactiver-reels-instagram/ | French results barely answer the question; no French Android guide |
| FR | désactiver les Shorts YouTube | How-to, news | clubic, journaldugeek, blogdumoderateur, phonandroid | (next: FR YouTube page) | News is strong here; do it after the IG page gains traction |
| SV | stänga av Reels Instagram | How-to | CapCut SV, Firefox add-ons, English pages | /sv/guider/stang-av-reels-instagram/ | Practically no Swedish answer; first useful page can rank quickly |
| SV | blockera YouTube Shorts | How-to | heise (DE), FlashGet Kids, App Store | (next: SV YouTube page) | Same gap as Instagram; reuse structure |
| EN | sociallite alternative, block instagram reels android | Buying / how-to | habitdoom, store listings, Product Hunt | /guides/sociallite-alternative-android/, /guides/block-instagram-reels-android/ | English is crowded; win the long tail ("keep DMs", "android") and build links |

All six new local pages have an answer box, FAQ, Article + FAQPage + BreadcrumbList JSON-LD, real screenshots, hreflang (the Instagram guide is now an EN/DE/FR/SV cluster; the YouTube and TikTok guides are EN/DE pairs), sitemap and llms.txt entries, and footer links from their market page. All were checked at 1440 and 390 px (no overflow, no console errors).

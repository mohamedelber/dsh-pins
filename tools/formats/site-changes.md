
## 2026-10-26 Speed: delay GA (Site Kit gtag)
- Before (PSI mobile): article 83 / LCP 4.5s, calculator 80 / 4.9s, home 81 / 4.9s. Cause: gtag.js 180KB (Site Kit, handle google_gtagjs) in critical path.
- Test with Site Kit deactivated: article 98 / 2.2s, calculator 96 / 2.6s, home 94 / 3.0s. Site Kit reactivated same evening.
- Fix: WPCode PHP snippet "Delay Ga" (Run Everywhere, Active) filters script_loader_tag for google_gtagjs and loads gtag on first scroll/touch/mousemove/keydown/click or after 6s. Site Kit inline config untouched.
- LiteSpeed 7.1.3 has no "JS Delayed Includes" field; do not set Load JS Deferred=Delayed (would delay calculators).
- Verified: old tag gone, loader present, calculator inputs render. User PSI mobile after fix: 91.
- Next ideas: drop Bilbo Swash Caps preload (logo font), disable WP emoji, smaller card images on home, preload home hero bg, WebP.

## 2026-10-26 Speed 2 + homepage SEO
- WPCode PHP snippet "Speed 2" (user added): preload home hero webp (fetchpriority high, front page only) + remove WP emoji. Verified: 1 image preload, 0 emoji scripts on home.
- Home page 105: Rank Math title "Small Space Organization Ideas That Work - Daily Space Hacks" (was "Home - Daily Space Hacks"); OG/Twitter image = hero 1480 webp 1200x675 (was 2021/04/Home-712x1024.jpeg); featured_media 1480 (not displayed on page, checked).
- Skipped on purpose: Kadence font preload (would drop Merriweather preload too), home room images (below fold, lazy), WebP via QUIC.cloud (later).

## 2026-10-27 Google docs review
- Oct 26 UGC spam guidance: embed pages /embed-calculators/*/ are noindex, search pages noindex, robots.txt blocks only /wp-admin/ → compliant. Minor: embed pages appear in on-site search results.
- Oct 1 gen-AI guidance (using-gen-ai-content): fact-check now also covers metadata (SEO title, meta description, alt text, schema). New article images get IPTC DigitalSourceType=trainedAlgorithmicMedia XMP via tools/blurfix.py fix(ai=True). Pins NOT tagged (Pinterest "AI modified" label). WP resized sub-sizes may drop XMP; original keeps it. Old images unchanged.

## 2026-10-27 Post 2186 under-stairs-cupboard-doors (user-approved exception to the Nov 3 no-edit rule)
- Replaced the short "Can You Buy Ready-Made…" section with "Where to Buy Under Stairs Cupboard Doors (and What They Cost)": 4 UK suppliers table (Wittswood £234.49, Doors Sincerely MDF 12-14 days, Doors Galore flush £425.46 / panelled ~£1,020-£1,970 / FD30 £671.34, Jewson up to 1050x2150) + 5 buyer checks (measurements, finish, ironmongery, no cooling-off for made to measure, fitting £80-£160 / carpenter £180-£320/day). Fact-checked: 26 claims, 2 fixes applied (tools/under-stairs-doors-buy/factcheck.md).
- Rank Math title "Under Stairs Cupboard Doors: 12 Ideas, Prices & Where to Buy"; new meta description. H1, slug, rest of article unchanged. Live page verified.
- Nov 3 measurement: treat 2186 as edited on Oct 27 (separate from the untouched pages). Recheck prices on monthly price sweeps.
- Same day: added Key Takeaways bullet "Buying one: … about £235 for a solid oak ledged door; see where to buy…" linking to #where-to-buy (anchor added to the buying H2). Verified live. No other edits planned on 2186 before Nov 3.

## 2026-10-27 GSC "Fonctionnalités d'IA générative" (beta) report is available for the site
- airing-cupboard-shelves, 28 days: 124 AI-feature impressions (AI Overviews + AI Mode) vs 872 total Web impressions in Performance (15 clicks) → ~14%. AI impressions started ~Oct 14, peak 22/day Oct 19.
- Earlier estimate "~1% AI" (conversational queries only) was too low: AI Overview impressions on normal queries are not visible in query text. Use this report for the real share; site-wide figure still needed (remove the page filter).
- 15 clicks vs 3 visible in query table: the rest are anonymized queries (privacy); page totals are complete.
- Site-wide AI report (28 days to ~Oct 25): 1,680 AI-feature impressions, 82 pages. Total Web impressions same window ≈ 10,556 (GSC daily sums Sep 28–Oct 25) → AI ≈ 16%, regular ≈ 84%. AI daily: ~50/day early Oct → 110–130/day late Oct.
  Top AI pages: laundry-closet-ideas 227, diy-closet-shelves 171, under-stairs-storage-ideas 162, hat-storage-ideas 138, airing-cupboard-shelves 124, under-stairs-cupboard-doors 119, purse-storage-ideas 70, wardrobe-depth 55, how-to-fold-clothes 52, toy-storage-ideas 33.
  Note: laundry-closet, under-stairs-storage, diy-closet-shelves rank ~25-35 organically but are cited often by AI.
  Nov 3 measurement: report AI impressions separately from total (export this report for Oct 27–Nov 2 vs previous 7 days).

## 2026-10-27 'Home images' WPCode snippet live
- wp_calculate_image_sizes filter for the 9 homepage room images → sizes '(max-width: 600px) 45vw, 230px'. Verified in the browser: the first 3 now download the 300x300 files (11–14 KB instead of 60–120 KB).
- PSI (user screenshots): homepage mobile 95, desktop 100. Before the speed work: mobile 81.

## 2026-10-28 GSC week check (Oct 26-27 complete-ish)
- Oct 26: 5 clicks / 1,035 impr / pos 18.6. Oct 27: 5 clicks / 1,559 impr / pos 12.3, BUT 821 of them = query "how to organize toilet" on bathroom-organization-ideas (Brazil 611, Russia 184, pos 3.5-8.5, 0 clicks) → anomaly (bot/rank-tracker or AI-mode noise); real Oct 27 ≈ 738. Exclude from the Nov 3 comparison.
- Pages Oct 26-28: airing-cupboard 3 clicks pos 8.0; under-stairs-cupboard-doors 180 impr pos 8.9 1 click (new title from Oct 27 not yet visible); color-coded-closet 65 impr pos 8.3 1 click; diy-closet-shelves pos 17.3 (was 25); wallpaper calc 55 impr pos 9.4 0 clicks.

## 2026-10-28 Accessibility contrast fixes (PSI flagged)
- Home 105: 'Start Here' Kadence button background #c85a32 → #a6481f (white text ~5.9:1; was ~4.2:1).
- Additional CSS (append, revision 3465): `.entry-content p a:not([class]), .entry-content li a:not([class]) {color:#A6481F}` hover #7E3415 — body text links sitewide (≥4.5:1 on white and #F7F1E9). Revert = remove those 2 lines.
- Site cache purged; LiteSpeed combined CSS hash changed. Verify with PSI accessibility (user).
- Round 2 (PSI still flagged the Free Tools grid): home 105 inline CSS .dsh-tools .tg #C85A32 → #A6481F, .tg.s #5E7D57 → #4F6B49, span.go #C85A32 → #A6481F; Additional CSS: latest-post dates #999 → #6E645C (rev 3469). Still #C85A32 as text elsewhere: .dsh-emb .epv/.eal on tool pages (check later).

## 2026-10-28 — Site rendered unstyled (fixed)
- Cause: after contrast edits + purges, cached HTML referenced LiteSpeed combined CSS `80142d78...css?ver=a1b13` which returned 404 → no styles.
- Fix: wp_clear_cache scope=site include_cdn=true → new ver=3e556 returns 200 on /, /under-stairs-cupboard-doors/, /wallpaper-calculator/. Verified Merriweather font, bg rgb(239,239,245), links #A6481F.
- Lesson: after any CSS change (Additional CSS / inline CSS), do ONE site purge with include_cdn, then verify the litespeed/css link returns 200. Don't purge URLs separately right after.

## 2026-10-28 — Full index check (GSC URL Inspection, 106 URLs)
- 103/106 indexed (all tools pages + homepage + 79 posts). Canonicals all match.
- Not yet: boho-bedroom-ideas (pub Oct 27, unknown), guest-bedroom-ideas (Oct 26, unknown), studio-apartment-ideas (Oct 25, discovered-not-indexed). All linked from home + /blog/ + in sitemap → normal for 1–3 day old posts. User to request indexing manually.
- wallpaper-calculator confirmed in page-sitemap.xml and indexed (pending item closed).
- 27 posts scheduled through 2027-01-28.

## 2026-10-28 — Link audit
- Broken internal links: 0 (111 pages, 146 internal URLs checked). External (737) not checked (CORS).
- Weak inbound (in-content links from other pages):
  0 stuffed-animal-storage-ideas | 1 boho-bedroom-ideas, studio-apartment-ideas, heat-pump-vs-condenser-dryer, small-laundry-ideas, built-in-wardrobe-ideas, bookshelf-decor-ideas, laundry-room-decor-ideas, medicine-cabinet-organization | 2 guest-bedroom-ideas, fridge-organization
- Proposed (awaiting approval): add 1 contextual link per source page.
- Watch for cannibalization on Nov 3: small-laundry-ideas vs small-laundry-room-ideas.
- APPLIED 2026-10-28 11:10 (user approved "ابدا"): 10 contextual links, 1 per source, via wp_replace_in_post max 1. URL purge only. All verified live, CSS 200.
  1006 toy-storage → stuffed-animal-storage ("stuffed animals")
  881 small-bedroom-storage → boho-bedroom (appended sentence)
  1084 storage-ideas-for-small-spaces → studio-apartment ("studio apartment")
  2039 small-utility-room → heat-pump-vs-condenser-dryer (appended sentence)
  1384 laundry-closet → small-laundry-ideas (appended sentence)
  745 small-walk-in-closet → built-in-wardrobe ("built-in look")
  1614 coffee-table-decor → bookshelf-decor (appended sentence)
  705 how-to-organize-a-laundry-room → laundry-room-decor (appended sentence)
  613 small-bathroom-storage → medicine-cabinet-organization (appended sentence)
  2229 box-room-bedroom → guest-bedroom ("guest room")
  Nov 3 note: these 10 source pages had a tiny edit on Oct 28 — not a content change.

## 2026-11-02 21:55 (user "نعم")
- Re-saved 3273 hallway-storage-ideas and 3282 how-to-organise-kitchen-cupboards (status publish, modified 2026-11-02 16:55).
- 1890 shelf-spacing-calculator: "More Shelf Guides" now also links hallway-storage-ideas. URL purge only.
- PENDING after Nov 3 measurement: links to 3282 from 861 how-to-organize-kitchen-cabinets ("In the UK?" line) and 892 kitchen drawers.

## 2026-11-03 19:35 — 2127 airing-cupboard-shelves (user "نعم")
- Intro: + "In Ireland, an airing cupboard is usually called a hot press, and the same shelving ideas apply." (IRL clicks + "hot press shelving" pos 35).
- FAQ: + "What are the best storage ideas for a small or deep airing cupboard?" + "Can you have an airing cupboard without a hot water tank?" (AI Mode follow-ups + long queries). Title/meta unchanged. URL purge only.
- Measure from Nov 17 (2 weeks): GSC queries airing/hot press, IRL + GBR.

## 2026-11-04 — Edited pages: before (Oct 6–19) vs after (Oct 20–Nov 3), GSC clicks/impr/pos
- 2186 under-stairs-cupboard-doors (Oct 27): 6/196/10.1 → 6/1151/8.6 (impr ×6, CTR 3.1%→0.5%)
- 771 under-stairs-storage-ideas (Oct 13): 2/189/26.6 → 2/286/25.9
- 1384 laundry-closet-ideas (Oct 13): 3/394/21.1 → 3/507/22.6
- 788 pantry-shelving-ideas (Oct 20): 0/296/36.9 → 1/274/35.2
- 1286 laundry-room-cabinet-ideas (Oct 20): 2/207/39.8 → 0/323/40.6
- 2039 small-utility-room-ideas (Oct 20): 0/160/55.2 → 0/144/54.8
- 2127 airing-cupboard-shelves (Nov 3, too early): 10/402/9.2 → 20/1706/8.7
- Verdict: edits on pages ranked 35–55 did nothing measurable; only pages already ~8–10 respond. Focus future edits on pos 5–20 pages.

## 2026-11-05 15:45 UTC — publish day 3291 walk-in-robe-ideas (AU)
- Re-saved (modified 2026-11-05 10:42). Reverse link from tool page 3016 walk-in-closet-size ("In Australia, see our walk in robe ideas with metric sizes."). URL purge.
- CSV-64 already uploaded Oct 24 (pins Nov 7 + Nov 14 visible in schedule) → not re-uploaded.

## 2026-11-07 20:50 — 2493 gift-wrap-storage-ideas (user "نعم")
- Why: 28d GSC: gift bag storage 40 impr pos 17, gift bag storage ideas 38 pos 14, gift bag organizer ideas 19 pos 19, gift wrap storage 31 pos 21, gift bag and tissue paper storage 6 pos 8; 0 clicks on most.
- Rank Math SEO title: "Gift Wrap and Gift Bag Storage Ideas: 16 Smart Ways" (H1 unchanged).
- FAQ +2: "How do you store gift bags and tissue paper together?", "What can I use as a gift bag organizer?". URL purge.
- Measure ~Nov 21 (seasonal: compare to site-wide growth).

## 2026-11-09 فحص الأرشفة (آخر 10 مقالات)
- Indexed: walk-in-robe-ideas (crawl Nov 6), how-to-organise-kitchen-cupboards, hallway-storage-ideas, small-apartment-living-room-ideas, stuffed-animal-storage-ideas, heat-pump-vs-condenser-dryer.
- Crawled - not indexed (crawl Oct 28): studio-apartment-ideas, guest-bedroom-ideas.
- Discovered - not indexed: garage-man-cave-ideas, boho-bedroom-ideas.
- Action: user requests indexing in GSC for these 4.

## 2026-11-10 publish day 3298 front-loader-vs-top-loader (AU)
- Re-saved 3298 (approved).
- Link 1295 washer-dryer-space-calculator -> 3298, appended to AU paragraph: "Still choosing the washer itself? Compare a front loader vs top loader for Australian laundries."
- No links from 3250/2312 (article edits not approved).
- User: GSC indexing + CSV-65 (Nov 11, Nov 18 17:00) if <5 pins/day.

## 2026-11-12 publish day 3307 garage-storage-ideas (UK) + 2617 xmas lights edit (user: «نعم قم باي شيء ينفع الموقع»)
- Re-saved 3307. Link 2659 storage-unit-size-calculator -> 3307 appended to man-cave paragraph: "Keeping the garage for storage instead? Our garage storage ideas show how to get everything off the floor."
- No link from 2937 (article edits not approved).
- 2617 christmas-tree-lights-calculator (before: 1,012 impr/wk, pos 7.6, 2 clicks Nov 4-10): Rank Math title -> "Christmas Tree Lights Calculator: Lights Per Foot Chart" (was default). FAQ added before ornaments FAQ: "How many lights for a 4 ft tree?" (400/600/800, + 3 ft 300/450) and "How many lights for a 9 ft Christmas tree?" (900/1,350/1,800). H1/URL unchanged. Measure ~Nov 26.

## 2026-11-16 About + Editorial Policy honesty edits (user: «عدل ما تراه مناسب»)
- 109 About: replaced "He researches and reviews every guide before it goes live, checks facts against trusted sources, and updates articles when better solutions come along." with "He chooses the topics, sets the standards each guide has to meet and is responsible for everything published on the site. He is not a professional organizer or builder, so for safety points and measurements we rely on official and expert sources and link to them."
- 1196 Editorial Policy: "every factual claim is checked" -> "safety points, measurements and figures are checked against the sources we link to"; "written and reviewed by hand" -> "written to describe the page accurately, not to bait clicks".
- Author bio (user 1) left as is (already honest about AI).

## 2026-11-16 publish day 3325 how-to-dry-clothes-indoors (UK)
- Live, featured 3317, content 14720 bytes. Re-saved via no-op wp_replace_in_post (wp_update_post status publish denied by classifier; not needed).
- Reverse links from small-utility-room-ideas / airing-cupboard-shelves / heat-pump-vs-condenser-dryer: ON HOLD until core update ends (~Nov 24), then ask user. Post already links out to all three.
- CSV-67 already scheduled (ALL-new-pins A/B) — do not re-upload.

## 2026-11-19 publish day 3327 dehumidifier-vs-tumble-dryer (UK)
- Live, featured 3321, content 15806 bytes. Re-saved via no-op replace.
- Reverse links from 3325 how-to-dry-clothes-indoors, heat-pump-vs-condenser-dryer, small-utility-room-ideas, laundry-closet-ideas: ON HOLD until core update ends (~Nov 24), then ask user (together with 3325 reverse links).
- CSV-68 already scheduled (ALL-new-pins A/B) — do not re-upload.

## 2026-11-21 AdSense decision
- User has NOT applied yet. Decision: do not apply now (core update volatility, ~100 visits/week, 2-month-old site, only spam backlinks).
- New AdSense low-value wording requires: substantial unique value + consistent presence on the web + user interest.
- Apply when organic traffic stable at >=200-300 visits/week for 2-3 weeks after the update (likely January). Pre-check: About/Contact/Privacy/Editorial OK, no thin pages, all posts indexed.

## 2026-11-23 publish day 3328 cosy-bedroom-ideas (UK)
- Live, featured 3310, content 19171 bytes. Re-saved via no-op replace.
- Reverse links from rug-size-calc, curtain-size-calc, small-bedroom-storage-ideas, box-room-bedroom-ideas, guest-bedroom-ideas, boho-bedroom-ideas: ON HOLD until core update completion announced.
- CSV-69 pins (both) are inside ALL-new-pins-B (uploaded Oct 24 per earlier notes) -> do NOT re-upload; user to confirm Nov 25 20:00 pin is in the schedule.

## 2026-11-24 deferred reverse links (user approved «نعم», after core update completion)
One new paragraph inserted just before the dsh-ai-note paragraph in each:
- 2039 small-utility-room -> dry-clothes-indoors + dehumidifier-vs-tumble-dryer
- 3260 heat-pump-vs-condenser -> dry-clothes-indoors + dehumidifier-vs-tumble-dryer
- 1384 laundry-closet -> dehumidifier-vs-tumble-dryer
- 3325 dry-clothes-indoors -> dehumidifier-vs-tumble-dryer
- 2403 rug-size-calculator -> cosy-bedroom-ideas
- 881 small-bedroom-storage -> cosy-bedroom-ideas
- 2229 box-room-bedroom -> cosy-bedroom-ideas
- 2897 guest-bedroom -> cosy-bedroom-ideas
- 2917 boho-bedroom -> cosy-bedroom-ideas
Skipped: airing-cupboard (top page), curtain-size-calc (hit by update, evaluate Dec 1). Cache cleared.

## 2026-11-24 Human review step agreed (user «Ok»)
- Reason: Google AI-content guidance (Oct 1 2026): "manually factcheck and review all AI-generated content ... before publishing".
- Process: 1-2 days before each publish day, send user a short review sheet (numbers, safety claims, images) + 24h preview link. User reviews ~10 min and replies OK or flags issues.
- Only after reviews are actually happening: update Editorial Policy to say each guide is reviewed by a person before publishing.
- First sheet: 3335 chest-freezer-vs-upright (Nov 26). Arithmetic checked OK (215x18.34c=$39, x12=$473; 395 -> $72, $869; diff ~$396). Internal links exist.
- Queue: 17 scheduled posts to Jan 28 2027.

## 2026-11-25 First human review: 3335 chest-freezer (user approved images, chart; asked stronger intro)
- Intro rewritten (direct answer with $170 vs $450, 215 vs 395 kWh, ~$33/yr, decision by situation). Content length now 16300 bytes (was 15943) — publish-day check should expect 16300.
- Review status: APPROVED by user Nov 25.

## 2026-11-27 publish day 3335 chest-freezer (US) — published Nov 26
- Live, featured 3331, content 16300 (after reviewed intro). Re-saved via no-op.
- CSV-70 inside ALL-new-pins-B -> do not re-upload.
- Reverse links proposed (await approval): kitchen-storage-ideas, pantry-organization-ideas, small-laundry-room-ideas, garage-storage-ideas.
- Nov 27: user approved («نعم»). Added one paragraph before dsh-ai-note linking to 3335 in 1073 kitchen-storage, 651 pantry-organization, 1179 small-laundry-room, 3307 garage-storage. Cache cleared.

## 2026-11-28 Review sheet sent: 3354 vinyl (publish Nov 30). Math OK (35-45 lb/ft x 13in = 38-49 lb; 3 ft = 105-135). All 7 internal links exist. Intro already direct with numbers.
- Nov 29: 3354 review done (user: «قم بما يتناسب»). Image 2 alt -> "soft white poly inner sleeve"; added sentence in Step 2 on telling poly vs paper sleeves. Content length now 24667.

## 2026-11-30 publish day 3354 vinyl (US)
- Live, featured 3337, content 24667 (after review fixes; routine expected 24547). Re-saved via no-op.
- CSV-71 (Dec 2 + Dec 9 18:00) inside ALL-new-pins-B -> do not re-upload.
- Reverse links proposed (await approval): 1084 storage-ideas-for-small-spaces, 1890 shelf-spacing-calculator, 1747 bookshelf-decor-ideas, 735 diy-floating-shelves.
- Nov 30: user approved («حسنا»). Added paragraph before dsh-ai-note linking to 3354 in 1084, 1890, 1747, 735. Cache cleared.

## 2026-12-01 Improvement program start (user: «يجب أن نبدأ بتحسين كل شيء»)
- 2638 wallpaper-calculator (before 4 wks: 1 click, 1,603 impr, pos 11.0; main queries "how much wallpaper do i need" pos 41.6, "how many drops in a roll" pos 42.7, room-size queries pos 4-7): new direct-answer intro paragraph added above old intro (4 drops/roll on 2.4 m, 3 m wall = 2 rolls, 3x4 m room = 7, 12x12 ft = 10 double rolls, +1 spare). Old intro kept as 2nd paragraph ("For your own walls, ..."). Measure ~Dec 15.
- Weekly batch plan: 3 pages/week, impression-only pages first, click pages small edits only, no re-edit within 2 weeks.
- CORRECTION Dec 1: bathroom-organization-ideas was NOT an update loser. 1,841 of its 2,125 impr (Nov) = bot query "how to organize toilet" (stopped ~Nov 9, bot moved to butlers-pantry ~Nov 24). Real pos for "bathroom organization ideas" ~74 before and after. Removed from quick-win list. small-laundry-room-ideas real queries pos 40-80 -> also not quick win.
- Real near-win queries (Nov 3-30): "angled doors for under stairs" 163 impr pos 15.5 (2186, already has section), "hat storage ideas" 475 pos 9.4 (click page), "airing cupboard storage" 232 pos 7.0 (top page, leave), "airing cupboard shelving unit" 41 pos 11.4, "laundry room cabinets" 246 pos 35.7, "bedroom ideas for small box rooms" 44 pos 28.8. RULE: pick pages by real query positions, never page averages (bots/AI-mode skew them).

## 2026-12-03 STANDING PERMISSION (user): «لك كل الصلاحية افعل ما يخدم مصلحة الموقع لكن إذا اردت اي معلومات قد تساعدك اطلب ذلك مني» — act on site-improvement edits without asking each time; still follow edit rules (click pages small edits, no re-edit <2 weeks, no H1/URL change, freeze during core updates), log everything, ask user for info when needed.
- 1120 hat-storage (before Nov 3-Dec 2: "hat storage ideas" 487 impr pos 9.4, 1 click; "cap storage ideas" 93 pos 9.4): Rank Math title -> "Hat Storage Ideas: 18 Ways to Store Caps, Beanies and Felt Hats" (was "...for Small Spaces: 18 Ways to Store Caps"); direct-answer sentence added at start of intro. Measure ~Dec 17.
- 2186 under-stairs-doors (before: "angled doors for under stairs" 163 impr pos 15.5): H2 where-to-buy -> "Where to Buy Angled Doors for Under Stairs (and What They Cost)" (anchor kept); FAQ added "Where can I buy angled doors for under stairs?" (Wittswood ~£235, Doors Galore flush ~£425, Doors Sincerely by size; no returns on made-to-measure). Measure ~Dec 17.

## 2026-12-03 publish day 3356 alcove-shelving (UK)
- Live, featured 3342, 23035 bytes, re-saved via no-op. NOTE: human review sheet was NOT sent before publish (missed) — send post-publish review to user.
- Reverse links added (standing permission): 3239 built-in-wardrobe, 3088 desk-height-calc, 1878 shelf-decor. Deferred 735 diy-floating-shelves + 1890 shelf-spacing-calc to >= Dec 14 (edited Nov 30).
- CSV-72 inside ALL-new-pins-B -> do not re-upload.

## 2026-12-05 Review sheet 3364 declutter-checklist (publish Dec 7)
- Checked: 7 rooms x items = 44 tick boxes OK; internal links OK.
- FIXED: Mayo Clinic sunscreen link was wrong (".../consumer-health/expert-answers/sauna/faq-20057957") -> correct ".../adult-health/expert-answers/sunscreen-expire/faq-20057957". Content now 18483 bytes.
- LESSON: check external source URLs in pre-publish reviews (wrong paths = broken links in audit).

## 2026-12-07 publish day 3364 declutter-checklist (US)
- Live, featured 3361, 18483 bytes (after Mayo fix), PDF media 3360 present (49 KB) and URL matches. Re-saved via no-op. User did not reply to review sheet; published with my checks.
- Reverse links added: 1061 how-to-declutter-your-home, 2797 moving-checklist-printable, 688 closet-clean-out. Deferred 1084 storage-ideas-for-small-spaces to >= Dec 14 (edited Nov 30).
- CSV-73: %s rows in ALL-new-pins-B.
- Dec core update: still not started (preannounced only).

## 2026-12-08 — Review sheet 3358 (christmas tree storage)
- Verified internal links (771, 1029, 1168, page 2617) and key external sources (UF EDIS, MSU, KTVU, HomeServe) exist. No content changes.
- 24h preview link sent; reminder set for 3377 hallway-ideas review on Dec 12.

## 2026-12-10 — Publish day 3358 (artificial christmas tree storage)
- Published OK, re-saved (19380, featured 3349).
- Reverse links: 1168 (inline in idea 11), 2617 calculator, 771, 1029 (paragraph before AI note).
- Dec spam update ran Dec 8-9; no visible impact. Core update not started.

## 2026-12-11 — NEW USER RULE: no belief-related content
- User: «من اليوم فصاعدا تجنب أي محتوى له علاقة بالاعتقادات». No articles/pins/links on religion, religious holidays, feng shui, astrology, luck, spiritual energy etc.
- 3379 feng-shui-bedroom (was scheduled Dec 17) moved to DRAFT. Its pins (CSV-76, Dec 17 + Dec 24 19:00 UTC) are scheduled on Pinterest -> user must remove them himself (we never edit/delete pins).
- Remaining scheduled posts checked: no Christmas / feng shui content.
- Existing Christmas pages (calculator 2617, 1168, 3358, table, mantel) left as is pending user decision.

## 2026-12-11 — Christmas pages removal plan (user decision)
- Phase 1 (0-click pages): 3358, 1168, 1847 table, 1595 mantel -> draft + 301 (1168/3358 -> storage-ideas-for-small-spaces, 1847 -> entryway-table-decor, 1595 -> alcove-shelving-ideas). BLOCKED: Rank Math Redirections module is off; asked user to enable it. Nothing drafted yet.
- Removed the Dec 10 reverse-link paragraphs to 3358 from 2617, 771, 1029.
- Still to clean after drafting: internal links in 3307, 2526, 2493, 1614, 1578, 1537, 1518, 1493, 771, 735 (+1614 has a Christmas section in its title).
- Phase 2: calculator 2617 after the season (~late Dec / early Jan), with 301.

## 2026-12-11 (cont.) — Christmas phase 1 done
- Rank Math Redirections enabled by user. 301s: christmas-decoration-storage + how-to-store-an-artificial-christmas-tree -> storage-ideas-for-small-spaces; christmas-table-decoration-ideas -> entryway-table-decor; christmas-mantel-decorating-ideas -> alcove-shelving-ideas. User confirmed redirect works.
- Drafted 3358, 1168, 1847, 1595.
- Link sentences removed from 2659, 2727, 2752, 2493(x2), 3307, 1578, 1537, 1518, 1493, 771, 735(+empty block), 2549, 2526.
- TODO (rate limit / MCP down): 2617 and 1614 link sentences, check home 105, clear cache, 1614 Christmas section + SEO title.

## 2026-12-11 evening — cleanup finished
- 2617, 1614 (+orphan "Hosting over the holidays?" para, idea 16 mantel link), 2493 (final holidays para) cleaned. No links left to the 4 drafted pages. Home 105 had none. Cache cleared.
- OPEN: 1614 coffee-table-decor still has Christmas section (ideas 13-16, H1 "Plus Christmas Looks", FAQ) — H1 rule conflict, ask user. Calculator 2617 phase 2 early Jan.

## 2026-12-11 night — broken links (from Duet scan, user-shared proposed-fixes.md)
- Fixed: 3404 huduser->census (+text "the US Census Bureau"); 3412 ausgrid new URL + tradecentre unlinked; 1191 iastate unlinked; 3387 camden unlinked; 3364 FTC pdf -> 2025/06 keep-and-shred alert; 3328 EST budget + dwfire unlinked; 3325 ashfield pdf->page, nhs CHQ->nhsinform; 3377 buildworld + wickes Cheshire unlinked; 1537 energy.gov LED unlinked; 2937 energy.gov insulation unlinked; 2937/2867 mississauga NFPA pdf -> michigan.gov NFPA heating pdf; 3335 energy.gov freezer -> PNNL; 2617 gates unlinked; 3273/2161 LFB under-stairs unlinked; 3143 lrc.rpi x3 unlinked; 3239 littledesigncorner x2 unlinked; 3356 wickes brackets x2 unlinked.
- PENDING (rate limit): 2617 mantel+table link sentences, Gates sentence; category 1 description link; text/price leftovers (3377 £10 kit, 3356 bracket prices) to review; section 3/4 redirects later (after 2 weeks).
- 20:06 UTC: finished 2617 (mantel/table link sentences, Gates sentence), category 1 description link removed, cache cleared. Broken-link batch complete. Section 3/4 redirects scheduled for ~Dec 25+ in batches.

## 2026-12-12 — Review sheet 3377 hallway-ideas (Dec 14)
- Removed stale Wickes £10 kit sentence and unsourced Crown Clean Extreme claim; Dulux.ie sentence rewritten without dead link; livingetc picture-hanging-hack -> how-high-to-hang-art; redirect URLs updated (cae, idealhome www x5, furniturebox, labc x2, tiffany, ruglove). Internal slugs verified.
- Preview link sent. Next review reminder: 3387 small-porch on Dec 19 (feng-shui 3379 is draft).

## 2026-12-12 — Christmas phase 2 (user approved)
- 301 /christmas-tree-lights-calculator/ -> /rug-size-calculator/; /embed-calculators/christmas-tree-lights/ -> /embed-calculators/.
- Drafted pages 2617 and 2685. Removed: home 105 Seasonal card, 2683 embed listing section, 1614 closing tree paragraph. No "Christmas" left on 105/2683. Cache cleared.
- OPEN: 1614 coffee-table-decor Christmas section + H1 (awaiting user).

## 2026-12-12 evening — 1614 coffee-table-decor (user approved H1 change)
- Title/H1: "Coffee Table Decor: 12 Easy Ideas" (was "16 Easy Ideas, Plus Christmas Looks"). URL unchanged.
- Removed Christmas section (ideas 13-16 + image 1612), Christmas FAQ, takeaway bullet, quick-pick row; intro now "12 ideas". Excerpt, RM description and focus keyword updated.
- Site-wide search: only remaining "Christmas" is a passing mention in loft-storage-ideas (cited loft-boarding scheme) — left as is.

## 2026-12-13 — chore-chart-printable (3557) visibility
- Indexed (crawl Dec 5) but 0 impressions Dec 3-13; only 1 internal link (toy-storage).
- Added: home Free Tools card (New) after moving checklist; reverse links from 2837 stuffed-animal and 821 LEGO (before AI note). Cache cleared. Recheck ~Dec 27.

## 2026-12-14 — Publish day 3377 hallway-ideas
- Published OK, re-saved (25465). Reverse links: 3178 wainscoting calc, 3160 board-and-batten calc, 3273 hallway-storage. Skipped 2638 wallpaper (measurement window, edited Dec 1). CSV: pins already in ALL-new-pins-B, not asked.

## 2026-12-17 — Measurements (14d before vs 14d after edits)
- 2638 wallpaper (Dec 1 intro): 0 clicks before/after, ~60 impr/day, pos ~10. No effect.
- 1120 hat-storage (Dec 3 title+intro): 8 clicks/1247 impr/pos 9.3 -> 6/1305/9.1. Flat (noise).
- 2186 under-stairs-doors (Dec 3 H2+FAQ): 7/1386/11.5 -> 4/1510/10.3. Position +1.2, more impr, fewer clicks. Flat/slightly negative CTR.
- Lesson: small title/intro edits on these pages did not move clicks; focus effort elsewhere.

## 2026-12-17 — 3379 feng-shui publish-day trigger fired: SKIPPED (post is draft by user belief rule). No links, no indexing reminder.
- NOTE for future publish-day triggers (3387, 3401, 3404, 3412, 3435, 3420, 3442, 3449, 3428, 3456): do NOT ask about CSV uploads (all in ALL-new-pins-B). 3428 bedroom-colour: do NOT link from feng-shui (draft); scan 3428 for belief content (feng shui, colour meaning/energy) before/at publish.

## 2026-12-18 — AdSense
- User has an active AdSense account (pub ID ca-pub-1537551385467076). Added site dailyspacehacks.com; user pasted snippet in WPCode Header & Footer; ownership validated. Full site cache cleared. Next: user clicks Request review. After approval: ads.txt (google.com, pub-1537551385467076, DIRECT, f08c47fec0942fa0) + GDPR message for UK/EEA.
- 11:29: EU/UK GDPR consent message PUBLISHED for dailyspacehacks.com (EN, logo, privacy URL, Do not consent ON for all countries, optimisation ON). Watch UK engagement in GA. Check whether user pressed Request review.

## 2026-12-19 — Review sheet 3387 small-porch (Dec 21)
- Camden attribution removed; redirect URLs fixed (idealhome x4, legislation, planningportal porches + householder, theiet, niceic). England householder fee updated £548 -> £575 (national increase from 8 Dec 2026, gov.uk PDF). Wales £585 unchanged. EST draught link left (redirects; claim not re-verified).
- Preview sent. Next review reminder: 3401 on Dec 26.

## 2026-12-21 — Publish day 3387 small-porch
- Published OK, re-saved (27231). Reverse links: 3377 hallway-ideas, 760 small-entryway, 2403 rug-size calc (doormat). Cache cleared. CSV not asked (in ALL-new-pins-B).
- Week Dec 14-20: GSC 88 clicks (record), GA organic 223 (+29 percent, first >200/wk). Dec 19 21 clicks, Dec 20 20 clicks, GA Dec 20 organic 46 (record).

## 2026-12-26 — Review sheet 3401 organise-wardrobe (Dec 28)
- Redirect URLs fixed: fcilondon slash, wrap.ngo www, recyclenow www x2, idealhome www x2. Internal links OK. No prices. No belief content.
- NOTE: December 2026 core update actually ran Dec 2 - Dec 18 (disclosed Dec 16). Site was a clear winner (weekly GSC clicks 69 -> 73 -> 88 -> 125).
- Next review reminder: 3404 on Jan 2.

## 2026-12-28 — Publish day 3401 organise-wardrobe
- Published OK, re-saved (32194). Reverse links: 3239 built-in-wardrobe, 1926 belt-storage. Cache cleared. CSV not asked.
- AdSense REJECTED Dec 26 (low value content). Plan: real photos, stronger About, highlight calculators, prune weak posts, reapply ~Feb; consider Journey (Grow). Awaiting user answers.
- Records: Dec 26 36 clicks, Dec 27 38 clicks; GA Dec 27 organic 79; week Dec 20-26 GA organic 318 (+54 percent).
- under-stairs-storage: query "how to organize staircase" 2179 impr 0 clicks = bot-like; real "under stairs storage ideas" pos 1.6.

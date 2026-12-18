# ArtSouthwest handoff

## December 18 afternoon provider checks

The [review guide](../LOOKHERE.md#what-still-needs-attention) and [event source report](EVENT-SOURCES.md) include four new Taos showtimes on both sites. All 52 public entries per site had images, admission, source links and save controls. The local check found all 24 showtimes in the latest venue index. The two hosted readers still received HTTP 403. Four older classes are under the missing-date safeguard. The operator tested a local backup command with a snapshot. It has no automatic schedule.

Production now has a separate managed Neon Auth configuration. Verified the ArtSouthwest display name, exact trusted domain, no localhost, email verification, signup hold and an empty anonymous session. The site remains in guest mode. Render denied the production session-secret write with HTTP 403. Gmail accepted a connection and authentication without a send. See [patron launch controls](ACCESS-NEEDED.md#patron-launch-controls) for sender, account and provider setup. The review sent no email and made no payments.

Render marked the free-service incident resolved. A new practice instance started without a redeploy. The scheduled idle pause remains. WebKit and Chromium touch emulation passed on both sites, including the four new calendar dates. The route, sign-in and staff privacy suites passed 16 cases per configuration. Model ranking and embedded directions still use test responses in these checks. Real devices, native app handoff and live provider calls remain open.

## December 18 full site review

[LOOKHERE.md](../LOOKHERE.md) covers the preceding 48 hours, the practice and production page directory, the journeys for each audience and the test results. It pairs all 136 venues and 48 calendar entries across the sites and links the three practice profiles and seven works. Staff previews, receipts and private records stay behind their respective sign-ins.

Both releases now retain longer routes in the classic planner, number manual map pins correctly, keep a public starting landmark after reload and clear the signed-out notice on login. The practice desk also checks sales and completed delistings before offering a preview. The [practice release](https://dashboard.render.com/web/srv-dcb0lnbrjlhs73bimbd0/deploys/dep-dcipkd6k1f9s73bqu12g) pairs catalog cbef019 with service a06b204. The [production release](https://dashboard.render.com/web/srv-dc3sb8rl550s73ff5fq0/deploys/dep-dcipjhafngtc73efnpvg) pairs catalog 9ca6cd0 with service cb3a621.

Local tests passed 128 cases in practice and 94 in production. The final browser scans covered 220 practice and 210 production pages without reported errors. All 34 available practice previews loaded for staff and denied anonymous access. Two intermittent photo misses and a bookmark timeout passed on repeat checks. The practice service returned 502 again before this review and recovered after a redeploy. The [remaining checks](../LOOKHERE.md#what-still-needs-attention) cover hosting, account configuration, the blocked calendar source, permissions, external services and physical devices.

## December 18 patron routes and discovery

[Saved](https://artsouthwest.com/saved#saved) builds a manual route from bookmarks. [Spark](https://artsouthwest.com/routes) schedules a day from catalog hours, travel estimates, meal requests and eligible calendar entries. [Discover](https://artsouthwest.com/discover) filters swipe cards by the six catalog categories. Both builders save to [My Routes](https://artsouthwest.com/saved#routes), in visit-date order, with a common photo, time, directions and sharing layout. Existing bookmarks and saved records still work. The [specification](website-spec/16-SPARK-AND-ROUTES.md) covers patron journeys, naming, provider setup and a version 3 voice proposal. The voice prototype has been retired. Artwork inquiry and purchase eligibility are unchanged.

- [Rehearsal deployment](https://dashboard.render.com/web/srv-dcb0lnbrjlhs73bimbd0/deploys/dep-dciomvdbedkc73euflfg) pairs [catalog 14d0a4a](https://github.com/Suede0619/sw-arts-website/commit/14d0a4a01e96a103360326a643d00a2b0c3bb1b3) with [intake 4f0b8e1](https://github.com/Suede0619/asw_artist_webform/commit/4f0b8e19f1e1c3bb669e081ae523ece2f539f627). Rehearsal returned 502 again with no running instance before this release. A [redeploy of the previous version](https://dashboard.render.com/web/srv-dcb0lnbrjlhs73bimbd0/deploys/dep-dciol549v7es73c17o1g) restored access. Hosting is unchanged.
- [Production deployment](https://dashboard.render.com/web/srv-dc3sb8rl550s73ff5fq0/deploys/dep-dcionr6tlv9c738hk70g) pairs [catalog ae61415](https://github.com/Suede0619/sw-arts-website/commit/ae61415d3222a2edea35715e6ebc4b6ff42ff69f) with [intake c4cd204](https://github.com/Suede0619/asw_artist_webform/commit/c4cd2049bb335bf9a004bcdf4e15a73e5e906ba3). The [catalog checks](https://github.com/Suede0619/sw-arts-website/actions/runs/50373518224) and [hosted build](https://github.com/Suede0619/asw_artist_webform/actions/runs/50373638811) passed.
- Local suites passed 125 rehearsal and 91 production cases. Both hosted releases passed six-width patron, artist and signed-in staff checks. The December 19 Taos driving example ran from 10 a.m. to 6 p.m. with six pictured stops including lunch at 11:36 a.m. All 48 calendar entries on each site had images and admission information. Neither review queue held pending calendar items. Four feeds refreshed. The [source report](EVENT-SOURCES.md) describes the blocked fifth feed, its 24 retained performances and image permissions.
- Both sites use catalog scheduling and street previews. The OpenAI ranking and Google Maps Embed tests used simulated responses. Both providers still need project keys. Google Maps links work independently. Rehearsal supports patron sign-in. Production saves stay in the browser. Collector payments remain in testing. No purchase, message delivery or live model call was part of verification.

## December 18 rehearsal recovery

The rehearsal catalog, artist portal and curator desk returned HTTP 502 during [Render’s free service incident](https://status.render.com/incidents/lylmjyylqr15). Render showed no running instance. A restart left the service offline. [Redeploying the same release](https://dashboard.render.com/web/srv-dcb0lnbrjlhs73bimbd0/deploys/dep-dcimusd9fdbs73d9tn3g) restored service at 10:38 a.m. Mountain Time. The rehearsal still pairs intake `610b885` with catalog `d0b5988`. Production stayed online.

Browser checks covered Saved, the planner, What’s On, the artist entry page and signed-in staff views. The calendar returned 48 listings. The hosted assets matched the release. Render was still investigating the incident at 10:39 a.m., so a later start after idling could fail again.

## December 18 patron planning, calendar and staff review

[My ArtSouthwest](https://artsouthwest.com/saved) separates saved art and places, dated itineraries, the private collection and account preferences. [Spark](https://artsouthwest.com/discover) offers swipe cards, typed requests, browser dictation and a [Lineup](https://artsouthwest.com/discover?tab=lineup) for calendar listings. The plan builder and the dated stop list both appear under My Itineraries. A visitor can share an itinerary as text. Guest choices stay on the device.

The [rehearsal account](https://artsouthwest-mvp1-rehearsal.onrender.com/saved#account) offers sign-in. Production remains device-only pending its own Neon Auth and email configuration. The [staff Patrons view](https://curator.artsouthwest.com/review?section=patrons) reports aggregate counts and recently shared artwork. Private profiles, preferences, dates, photos and messages stay out of that view. Collector offers and payments remain tests. The release added no live checkout or email campaign. Spark uses the catalog planner on both sites. Neither currently has a model key.

The [source report](EVENT-SOURCES.md) records the five official calendars, admission sources and daily refresh. The first run cleared 17 pending rehearsal imports and 15 production imports. The resulting public calendar showed 42 current or upcoming occurrences in Taos and six in Santa Fe. Program imagery covered 46 dates. Two classes used the presenting museum’s photograph. Source credits accompany the images. Reuse permissions remain open for follow-up, including third-party rights for press photographs.

The hosted calendar refresh reached four of five calendars. Taos Center for the Arts returned HTTP 403 to both production and rehearsal. Its 24 dates came from the separate public calendar check. Monitor changes separately until hosted access is available.

The footer links to [Submit an event](https://artsouthwest.com/submit-event). An organizer’s entry stays private until staff approve it. [Editorial](https://curator.artsouthwest.com/review?section=editorial) includes source checks, filtering, a private preview, revisions, photo replacement and withdrawal. The artist and staff pages share the catalog’s 1,600-pixel frame. Two-column forms and queues stack on small screens.

[Rehearsal](https://dashboard.render.com/web/srv-dcb0lnbrjlhs73bimbd0/deploys/dep-dcidnu3l550s738k58bg) pairs [catalog d0b5988](https://github.com/Suede0619/sw-arts-website/commit/d0b5988eb16b728f8762dd9966313cbaf6b433b4) with [intake 610b885](https://github.com/Suede0619/asw_artist_webform/commit/610b8857bdef87690fff8057aa7e332fa2a599c4). [Production](https://dashboard.render.com/web/srv-dc3sb8rl550s73ff5fq0/deploys/dep-dcidogtbedkc73ehgat0) pairs [catalog d230c94](https://github.com/Suede0619/sw-arts-website/commit/d230c94e8d951657fdc4fee3955ab455002e9945) with [intake f615d4c](https://github.com/Suede0619/asw_artist_webform/commit/f615d4c73add23c4dee1ead09fdcdeff22417066). The two catalogs passed 89 browser tests. The intake services passed 93 automated checks and 16 browser tests. Local checks covered private uploads, sharing, a second collector, test offers and the event approval cycle. Hosted checks covered account and staff pages from 320 to 1,760 pixels, anonymous access restrictions, all 48 event pages and 27 distinct calendar images on each site. Production sign-in, live payments and a new email-code delivery were outside these checks.

## December 17 patron navigation

[My Collection](https://artsouthwest-mvp1-rehearsal.onrender.com/saved), Now, Plan and Art use the homepage header and footer. The Catalog link and account controls sit below the main menu. The four tabs and concierge button scroll with the page above the footer. Your Plan opens Saved, and the header reflects changes to the city and saved items.

[Rehearsal](https://dashboard.render.com/web/srv-dcb0lnbrjlhs73bimbd0/deploys/dep-dcic1brl550s738e5fi0) pairs [catalog 6eab812](https://github.com/Suede0619/sw-arts-website/commit/6eab812a3e792a91c1818bf44f474bedc77bcaaa) with [intake f7174d6](https://github.com/Suede0619/asw_artist_webform/commit/f7174d6b3aa282a36446d007736d74d54364cad2). [Production](https://dashboard.render.com/web/srv-dc3sb8rl550s73ff5fq0/deploys/dep-dcic1gcipgvc738ispug) pairs [catalog d0f8ae4](https://github.com/Suede0619/sw-arts-website/commit/d0f8ae4380669360c70e7959324dd130786db474) with [intake c0848df](https://github.com/Suede0619/asw_artist_webform/commit/c0848dfc55472c5ad8d0e3be2dea232b7dae13cf). Both releases passed catalog, backend and browser tests. Hosted checks compared the menus and footers with the homepage and verified all four tabs at desktop and phone widths.

## December 17 venue address divider

The red dash above venue addresses is now 48 pixels wide and remains two pixels thick. Both cities use the same rule across Galleries, Experiences, Dining and Lodging.

[Rehearsal](https://dashboard.render.com/web/srv-dcb0lnbrjlhs73bimbd0/deploys/dep-dcibj76gekts73effsig) pairs [catalog 0c3af44](https://github.com/Suede0619/sw-arts-website/commit/0c3af44a37ebf247daf6e2f76001c3ea9754fe6a) with [intake 9022df5](https://github.com/Suede0619/asw_artist_webform/commit/9022df5b3740c626ffcb85826f658526a68c4925). [Production](https://dashboard.render.com/web/srv-dc3sb8rl550s73ff5fq0/deploys/dep-dcibjbgn74is73fnv870) pairs [catalog 343abeb](https://github.com/Suede0619/sw-arts-website/commit/343abeb5ed63b901c8adc0ea2a20f321a3f43f90) with [intake d8b9304](https://github.com/Suede0619/asw_artist_webform/commit/d8b9304fe9de736206b946f5ecd7dbb0a1e1d999). Venue layout, backend and browser tests passed. Phone and desktop checks confirmed the dimensions on both sites.

## December 17 visitor sign-in emails

The [rehearsal site](https://artsouthwest-mvp1-rehearsal.onrender.com/) now uses **ArtSouthwest** as the [Neon Auth application name](https://neon.com/docs/reference/api/auth/update-neon-auth-config) for visitor emails. The branch configuration confirms the new capitalization. The sender address and sign-in URL are unchanged. No test email was sent.

## December 17 venue detail pages

Galleries, Experiences, Dining and Lodging now show a red area label above the 48-pixel venue name beside the photo. The title starts the first sentence when the copy opens with that name. A short red rule separates contact details from the description. Catalog breadcrumbs link to the city and, on detail pages, the parent section. The sun and wordmark stay in the header and footer.

[Rehearsal](https://dashboard.render.com/web/srv-dcb0lnbrjlhs73bimbd0/deploys/dep-dcibfdflot8c73a6aln0) pairs [catalog 81755ef](https://github.com/Suede0619/sw-arts-website/commit/81755ef4605dfc81337a60e9c170e818dd7f4347) with [intake d75e8c7](https://github.com/Suede0619/asw_artist_webform/commit/d75e8c7dc50f451b53f4643e978b7464de31bac7). [Production](https://dashboard.render.com/web/srv-dc3sb8rl550s73ff5fq0/deploys/dep-dcibftegekts73ef1rug) pairs [catalog dc92e49](https://github.com/Suede0619/sw-arts-website/commit/dc92e4932cd4224ccf8e40565e947551a24965ba) with [intake dc1014b](https://github.com/Suede0619/asw_artist_webform/commit/dc1014b7ebca5f286950b7fdbb8ca38dfc66233b). Both releases passed catalog, backend and browser tests. Checks covered all 136 venue pages and eight directories. Hosted checks included phone and desktop layouts in both cities. The [directory rotation](#december-17-rehearsal-directory-rotation) remains on rehearsal only.

## December 17 rehearsal directory rotation

[Taos galleries](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/galleries) and [Santa Fe galleries](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/galleries) change the spotlight at midnight, 6 a.m., noon and 6 p.m. Mountain Time. Galleries, Experiences, Dining and Lodging each change their listing order at local midnight. Only galleries feature a spotlight. Pages already open stay in place. The first complete cycle starts December 18. With a stable roster, each venue gets every rank in one pass and each gallery gets every time slot in four passes.

The [rehearsal deployment](https://dashboard.render.com/web/srv-dcb0lnbrjlhs73bimbd0/deploys/dep-dcib8eugekts73ee3vkg) pairs [catalog 7b11c9b](https://github.com/Suede0619/sw-arts-website/commit/7b11c9b29f7239fdc58eb964a584e494b629c3ba) and [intake 1446662](https://github.com/Suede0619/asw_artist_webform/commit/144666293fb863098520fce924d65746315712de). Migration 11 records changes to public venue IDs at startup. Keep IDs stable when editing or relisting. Additions join the remaining turns and removals take effect on the next page load. Restore the [previous pair](#december-17-artist-dashboard-withdrawal-notice) for rollback and retain the history. Production is unchanged.

Node.js 24 passed 42 catalog, 43 backend and seven intake browser tests. Checks covered clock changes, membership edits, restarts, and the initial HTML and search across 136 listings on the hosted rehearsal site.

## December 17 artist dashboard withdrawal notice

The [sandbox dashboard](https://mvp1-artist.artsouthwest.com/apply?manage=1) no longer shows the withdrawal explanation under Updates to your submission. Withdrawal eligibility is unchanged. The [rehearsal deployment](https://dashboard.render.com/web/srv-dcb0lnbrjlhs73bimbd0/deploys/dep-dciafdqvcj2c73ciok30) runs [intake 552aef9](https://github.com/Suede0619/asw_artist_webform/commit/552aef903df81a39f75da19c603cafaa280400c7). All 40 backend and seven browser tests passed. A simulated account verified the hosted Stripe return page at phone and desktop widths. Production and the catalog retain the [previous releases](#december-17-button-padding).

## December 17 button padding

Buttons have one pixel less padding above and below their labels. Standard artist and curator buttons are 34 pixels tall. The dashboard keeps 12 pixels between actions and nearby copy. Square bookmarks and the microphone keep their original size.

[Rehearsal](https://dashboard.render.com/web/srv-dcb0lnbrjlhs73bimbd0/deploys/dep-dci18utg1s2s739u6hdg) pairs [catalog d22cfbc](https://github.com/Suede0619/sw-arts-website/commit/d22cfbc2b9c2f69b62f9721d489746a6775c61d6) with [intake 5d2a668](https://github.com/Suede0619/asw_artist_webform/commit/5d2a668272edc6ad60b12e6208846d7189482cf0). [Production](https://dashboard.render.com/web/srv-dc3sb8rl550s73ff5fq0/deploys/dep-dci196e1egvs73e4rnu0) pairs [catalog cea11c0](https://github.com/Suede0619/sw-arts-website/commit/cea11c02df4b0b1fcc991413e7bd91255683460d) with [intake 3868d94](https://github.com/Suede0619/asw_artist_webform/commit/3868d944e2a61d27ae10f596af499386cb1c31c2). Both releases passed the catalog, backend and intake browser tests. Phone and desktop checks verified the two-pixel reduction on both hosted homepages, planners, artist forms and review desks. The [previous release](#december-17-artist-dashboard-and-sales) remains available for rollback.

## December 17 artist dashboard and sales

The artist dashboard shows the profile name above Reference and Status when supplied. In the sandbox, each sale has a divider, artwork heading, sale channel and status. Off-site sales that share a commission payment still have one payment action for the group.

[Rehearsal](https://dashboard.render.com/web/srv-dcb0lnbrjlhs73bimbd0/deploys/dep-dci15n29lscs73b1b7sg) runs [intake 7e776df](https://github.com/Suede0619/asw_artist_webform/commit/7e776dfb0a3fdb9426c043c841188fa69a9de10b). [Production](https://dashboard.render.com/web/srv-dc3sb8rl550s73ff5fq0/deploys/dep-dci15q59fdbs73cd3i20) runs [intake ca68939](https://github.com/Suede0619/asw_artist_webform/commit/ca68939e1ede95672abf429440a04a56ad7591e2). Both retain the [previous catalog revisions](#december-17-button-typography-and-spacing). Rehearsal passed 40 backend and seven browser tests. Production passed 26 backend and five browser tests. Simulated accounts verified both hosted summaries and the sandbox sales layout at four widths from 320 to 1440 pixels. Payment processing is unchanged.

## December 17 button typography and spacing

Buttons in the catalog, planner, artist dashboard, curator tools and private previews now use regular weight. The artist dashboard leaves 12 pixels between the delisting notice and its action and between the correction button and its explanation. A simulated published account on the hosted rehearsal build verified 36-pixel button height, regular labels and these gaps at 320, 390, 768 and 1440 pixels.

[Rehearsal](https://dashboard.render.com/web/srv-dcb0lnbrjlhs73bimbd0/deploys/dep-dci0s3q9lscs73b08k9g) pairs [catalog ef6f654](https://github.com/Suede0619/sw-arts-website/commit/ef6f654edfb9493ca713bb80ed81d848f3a0c88b) with [intake 4db3fb2](https://github.com/Suede0619/asw_artist_webform/commit/4db3fb2649242471527f500d32d86a75b304ae80). [Production](https://dashboard.render.com/web/srv-dc3sb8rl550s73ff5fq0/deploys/dep-dci0sa29lscs73b09hog) pairs [catalog df3df5f](https://github.com/Suede0619/sw-arts-website/commit/df3df5fb746d88453854dcd6429d08a4c6253701) with [intake 06f8682](https://github.com/Suede0619/asw_artist_webform/commit/06f86828849dbf301a56bf03ac7a4a6d09925e66). Both builds passed the catalog and intake suites. Hosted files matched the builds. The [previous release](#december-16-artist-profiles-and-review-controls) remains available for rollback.

## December 16 artist profiles and review controls

Artist profiles put the portrait at the left edge and the artist’s name above the biography in the adjoining panel. The city and Artists links share the artwork breadcrumb layout. When a biography begins with the full name followed by a lowercase continuation, the heading supplies the name. The saved biography stays intact.

The [review desk](https://mvp1-curator.artsouthwest.com/review) shows a private portrait or initial beside each submission. Review, editorial, intake and seller actions use compact square buttons. The rehearsal preview links still open new tabs. Signed-in checks covered all six profiles and portraits, all four preview actions, the return path and widths from 320 to 1440 pixels. Signed-out requests for the portrait files returned 401.

[Rehearsal](https://dashboard.render.com/web/srv-dcb0lnbrjlhs73bimbd0/deploys/dep-dchk8k0u01pc73bbecog) pairs [catalog 4093e14](https://github.com/Suede0619/sw-arts-website/commit/4093e14eaeab0467e6ef47cf0ac7d3f7071f727a) with [intake 9e522fe](https://github.com/Suede0619/asw_artist_webform/commit/9e522fe508860ed54a9b1b1c5e48c286b4941698). [Production](https://dashboard.render.com/web/srv-dc3sb8rl550s73ff5fq0/deploys/dep-dchk8ot9fdbs73d08ugg) pairs [catalog 8cbf733](https://github.com/Suede0619/sw-arts-website/commit/8cbf7339f96d4eb3354694cdd67c8980ce5db246) with [intake b1cb56f](https://github.com/Suede0619/asw_artist_webform/commit/b1cb56f69a3b9f7209e882dd4dd3ffa01b8a3ffc). Rehearsal passed 28 catalog, 40 backend and seven intake browser tests. Production passed 27 catalog, 26 backend and five intake browser tests. Hosted assets matched both builds. The [previous release](#december-16-curator-toolbar) remains available for rollback.

## December 16 curator toolbar

The [review desk](https://mvp1-curator.artsouthwest.com/review) uses compact square buttons. The selected section stays green. Hover, press and keyboard focus each have a distinct appearance. Refresh and Sign out keep their text labels alongside icons. On phones the controls form two columns.

[Rehearsal](https://dashboard.render.com/web/srv-dcb0lnbrjlhs73bimbd0/deploys/dep-dchk3uc0916s73di76gg) runs [intake 81b19b3](https://github.com/Suede0619/asw_artist_webform/commit/81b19b30a9bd5525c9c4e44eb59e1c54be59d31e). [Production](https://dashboard.render.com/web/srv-dc3sb8rl550s73ff5fq0/deploys/dep-dchk406q1p3s73cr8vf0) runs [intake d2eccf6](https://github.com/Suede0619/asw_artist_webform/commit/d2eccf6d86b883f327aca65c67755a5891293426). Both retain the [previous catalog revisions](#december-16-artwork-navigation). Rehearsal passed 40 backend and six browser tests. Production passed 26 backend and four browser tests. Hosted files matched both builds. Signed-in rehearsal checks covered all six controls and 12 widths from 320 to 1600 pixels.

## December 16 artwork navigation

Each artwork has two [breadcrumb links](website-spec/14-STOREFRONT-AND-STRIPE.md#artwork-pages-and-purchase-options). The city opens its art collection and the artist opens their profile. Curator previews keep both destinations inside the private review area. **Acquire this work** opens checkout when eligible. **Inquire about this work** offers a call when checkout is unavailable. The public site still takes inquiries only.

[Production](https://dashboard.render.com/web/srv-dc3sb8rl550s73ff5fq0/deploys/dep-dchk1i8u01pc73bamidg) pairs [catalog 7a0c4f4](https://github.com/Suede0619/sw-arts-website/commit/7a0c4f48759b5f7cb5b130a0dbdcd5e9de7a4e96) with [intake 9bcc8a9](https://github.com/Suede0619/asw_artist_webform/commit/9bcc8a9fe99c3e7d591f49f02cf2882e49f5995f). [Rehearsal](https://dashboard.render.com/web/srv-dcb0lnbrjlhs73bimbd0/deploys/dep-dchk1eivcj2c73c97ao0) pairs [catalog 622278f](https://github.com/Suede0619/sw-arts-website/commit/622278fadf06ec298e13e6c36c0393f775962275) with [intake 101f162](https://github.com/Suede0619/asw_artist_webform/commit/101f162e34ac77a0ab1d38766485e3021682be9f). Both catalog suites passed, with 26 production and 27 rehearsal browser tests. Intake passed 26 backend and three browser tests in production and 40 backend and five browser tests in rehearsal.

All 18 artwork previews showed the two correct links and the acquisition label at 320, 390 and 1380 px. Browser checks followed 14 links across both cities. The [prototype release](https://github.com/Suede0619/sw-arts-website/actions/runs/49954593599) and [production build](https://github.com/Suede0619/asw_artist_webform/actions/runs/49954672463) passed. Hosted assets matched both catalog builds and the design preview. The [previous pairs](#december-16-seller-agreement-and-commissions) remain available for rollback.

## December 16 seller agreement and commissions

The [artist dashboard](https://mvp1-artist.artsouthwest.com/apply?manage=1) shows each approved work once. The [seller terms](website-spec/12-ARTIST-INVITATION-AND-INTAKE.md#commission-and-rollout) reserve 20% of the artwork price across all channels. Reported sales leave the catalog immediately. Artists can resume unpaid commissions. The 90-day wait applies to unsold works and starts when ArtSouthwest receives the request.

The [rehearsal deployment](https://dashboard.render.com/web/srv-dcb0lnbrjlhs73bimbd0/deploys/dep-dchjtlon74is73a19q10) pairs [intake 8849ca7](https://github.com/Suede0619/asw_artist_webform/commit/8849ca7af5afcf15bb7ab6c4f897aead07d06feb) with [catalog 72c9c5e](https://github.com/Suede0619/sw-arts-website/commit/72c9c5e06c51fc59180fca0b9504f279db21de05). Rehearsal migrations 9 and 10 preserved existing records. All six fictional submissions remain. Separate local fixtures completed hosted Stripe sandbox payments for a taxed purchase and a grouped commission. The [verified amounts](website-spec/14-STOREFRONT-AND-STRIPE.md#money-and-cart-choices) supersede the earlier destination charge test. Live tax responsibility and bank payouts still need verification.

[Production](https://dashboard.render.com/web/srv-dc3sb8rl550s73ff5fq0/deploys/dep-dchjtqt9fdbs73cuv8t0) updates the upload disclosure in [intake 30d15b9](https://github.com/Suede0619/asw_artist_webform/commit/30d15b95862c668e5aac848d623511dff689951c) with catalog 89e36e1 unchanged. Live checkout stays off. Rehearsal passed 39 backend tests, five artist browser tests and 27 catalog tests. Production intake passed 26 backend tests and three browser tests. Hosted asset hashes matched both builds. The hosted dashboard rendered a locally supplied approved record at 320, 390 and 1440 px. The prior releases were aae3f69 with 9882455 in rehearsal and 93f1141 with 89e36e1 in production.

## December 16 artwork pages

The [artwork page](website-spec/14-STOREFRONT-AND-STRIPE.md#artwork-pages-and-purchase-options) puts the title above the artist name and the price below the artwork details. Eligible sandbox listings offer **Purchase now**. Published works without checkout offer **Inquire to purchase**. Call requests go to the private curator desk. Real payments remain off.

[Production](https://dashboard.render.com/web/srv-dc3sb8rl550s73ff5fq0/deploys/dep-dchjbpivcj2c73c6n7c0) pairs [catalog `89e36e1`](https://github.com/Suede0619/sw-arts-website/commit/89e36e1d58e052d7d1a2aa0661e14d4125289a81) with [intake `93f1141`](https://github.com/Suede0619/asw_artist_webform/commit/93f1141e4a1899266abbd8730a87cb21f0bb36ec). [Rehearsal](https://dashboard.render.com/web/srv-dcb0lnbrjlhs73bimbd0/deploys/dep-dchjargu01pc73b8396g) pairs [catalog `9882455`](https://github.com/Suede0619/sw-arts-website/commit/98824550f7d9d3e2d8b43d30243694fc80cf9f98) with [intake `aae3f69`](https://github.com/Suede0619/asw_artist_webform/commit/aae3f69d053cbfada163f45fb00990664bbeef70). Each catalog passed 26 browser tests and the [Pages checks](https://github.com/Suede0619/sw-arts-website/actions/runs/49947703699) passed. Production intake passed 26 API tests and three browser tests. Rehearsal intake passed 32 API tests and four browser tests. A local browser submission reached the private call queue. Checks covered 18 protected works at five widths and six published sandbox works. Production served the verified assets and had no published artworks at the time of testing. Checkout tests used a simulated Stripe response.

## December 16 artist portraits

Artist profiles place the full portrait against the biography panel. The paragraph width stays within 464 pixels. On phones, the biography follows the image and the mobile menu holds the itinerary link. The [artist form](website-spec/12-ARTIST-INVITATION-AND-INTAKE.md#image-requirements) requires the portrait and skips a separate permission question and credit field. The catalog, weekly features and curator desk omit portrait captions, including credits from earlier records. Artwork photos still require credit and permission. The artist still consents to profile publication.

[Production](https://dashboard.render.com/web/srv-dc3sb8rl550s73ff5fq0/deploys/dep-dchj7dt9fdbs73csepag) pairs [catalog `1af0ca2`](https://github.com/Suede0619/sw-arts-website/commit/1af0ca2793747ea443ade26c23f388eab3895baa) with [intake `3589f22`](https://github.com/Suede0619/asw_artist_webform/commit/3589f22e90d7b05a3093bb9f82ea3f3041deb582). [Rehearsal](https://dashboard.render.com/web/srv-dcb0lnbrjlhs73bimbd0/deploys/dep-dchj6smq1p3s73co20j0) pairs [catalog `2090623`](https://github.com/Suede0619/sw-arts-website/commit/20906237efca88bb1ea6d15a63286423e2ef2672) with [intake `140a302`](https://github.com/Suede0619/asw_artist_webform/commit/140a3023e411a7869ca2a4af40c58d67ec1c9b86). Both catalogs passed 24 browser tests and the [GitHub Pages checks](https://github.com/Suede0619/sw-arts-website/actions/runs/49946238334) passed. Production intake passed 25 API and three browser tests. Rehearsal intake passed 31 API and four browser tests. Checks on both hosts covered the artist directories, Photo Credits, public feed, staff sign-in and a simulated saved draft. The six private rehearsal profiles passed checks at five widths from 320 to 1566 pixels. Two published rehearsal profiles also rendered with JavaScript off.

## December 16 ArtSouthwest sun and favicons

[Production](https://dashboard.render.com/web/srv-dc3sb8rl550s73ff5fq0/deploys/dep-dchisign74is739tj1jg) pairs [catalog `1bf77a9`](https://github.com/Suede0619/sw-arts-website/commit/1bf77a99cc2a201cb06303e72a5eeeaddc06bda2) with [intake `d6f8308`](https://github.com/Suede0619/asw_artist_webform/commit/d6f83086dccc95e501b43f5c5cf495c2e423b606). The [rehearsal](https://dashboard.render.com/web/srv-dcb0lnbrjlhs73bimbd0/deploys/dep-dchis19ksfps739a23hg) pairs [catalog `f2e714d`](https://github.com/Suede0619/sw-arts-website/commit/f2e714dc3f30ebf804dfb6895fea9b62ab7d00d5) with [intake `4d27329`](https://github.com/Suede0619/asw_artist_webform/commit/4d273297f69960be9ab45a09c4c8f73e79ebb755). The homepage sun now sits to the left of ArtSouthwest on [saved pages](https://artsouthwest.com/saved#saved), in the planner, on artist invitations and [artist account access](https://mvp1-artist.artsouthwest.com/apply?campaign=taos-artists), and in shared brand links and footers. Artist and staff pages use the same SVG favicon with an ICO fallback.

Each catalog build passed 23 browser tests. The intake builds passed 25 production and 31 rehearsal API tests, plus three and four browser tests respectively. Hosted checks covered 14 routes at 320, 390 and 1380 px in each environment. The signed-in rehearsal review list, submission details and four protected previews also served the correct icon. The [design preview](https://suede0619.github.io/sw-arts-website/) uses the same sun.

## December 16 compact controls

[Production](https://dashboard.render.com/web/srv-dc3sb8rl550s73ff5fq0/deploys/dep-dchhbs6c6qcc73cf8cr0) pairs [catalog `62160bd`](https://github.com/Suede0619/sw-arts-website/commit/62160bdd35460dcfc31c158a2de2028a071bc67f) with [intake `4f82ee8`](https://github.com/Suede0619/asw_artist_webform/commit/4f82ee80659adc651def75874daa0ec4c1d4db65). The [rehearsal](https://dashboard.render.com/web/srv-dcb0lnbrjlhs73bimbd0/deploys/dep-dchhbbutlv9c73f8t3m0) pairs [catalog `d84c8fe`](https://github.com/Suede0619/sw-arts-website/commit/d84c8fe5bc92e75415e95f65fa1303439f22a30e) with [intake `e939284`](https://github.com/Suede0619/asw_artist_webform/commit/e939284b9f57ec52e5cac71fd7814998d2be4428). Both use square buttons and form fields. Vertical padding and typical control heights are 75% of the previous design. The planner’s single-line fields are about 33 px tall. Artist fields measure about 36 px. Narrow gallery features fit the viewport.

Both catalog builds passed 22 browser tests each. Production intake passed 25 API tests and two browser workflows. Rehearsal intake passed 31 API tests and two browser workflows. The [design preview](https://suede0619.github.io/sw-arts-website/) and both hosted releases passed browser checks. The review desk showed six test submissions awaiting approval. No artist decision, campaign or payment change was part of this release.

## December 16 artist account and checkout rehearsal

The [rehearsal deployment](https://dashboard.render.com/web/srv-dcb0lnbrjlhs73bimbd0/deploys/dep-dchh0em1egvs73d62lgg) pairs [intake `a075246`](https://github.com/Suede0619/asw_artist_webform/commit/a075246539ab7bae8399a4333c87039e8f9ef01e) with [catalog `aa9f847`](https://github.com/Suede0619/sw-arts-website/commit/aa9f8470422e6c4f4ddbc576b3e2433f727725a7) on `mvp2/editorial-calendar`. Production remains on the [prior release](#december-16-artwork-terms-and-sandbox-test). The rehearsal has separate data, storage and Stripe test credentials. General sending remains disabled. A temporary local sender delivers only this test group’s mail. No artist campaign went out.

Browser automation submitted three fictional artists per city with three $1 works each. All six await [staff approval](https://mvp1-curator.artsouthwest.com/review). The mail server accepted six sign-in messages, six receipts and six staff alerts. Inbox placement remains unverified. Staff can preview city grids, profiles and artwork pages before publication. All 56 mobile and desktop preview checks passed. The intake passed 31 automated tests and two browser tests. The catalog passed 22 browser tests.

A separate fictional seller completed passwordless sign-in, draft recovery, approval, per-work agreement, Stripe test setup and publication. A guest paid $1 in Stripe sandbox. The receipt stayed private and the work became unavailable. Stripe recorded a pending seller credit of $0.80 and a gross commission of $0.20. The $0.33 processing fee left ArtSouthwest at −$0.13. The temporary listing, uploads, seller account and local order records were removed. A test credit provides no evidence of a bank payout.

After the group finishes testing, withdraw only the recorded applications, revoke access and reconcile reservations before closing matched test accounts and removing uploads. Keep unresolved records private for retry. Before inviting artists into this workflow, verify dependable transactional email and the hosted seller flow, complete production review and approve the agreement and [commerce checks](website-spec/14-STOREFRONT-AND-STRIPE.md#launch-ownership-and-acceptance).

## December 16 artwork terms and sandbox test

The [invitation](https://artist.artsouthwest.com/?campaign=taos-artists) says submission is free. The [artwork step](https://artist.artsouthwest.com/apply?campaign=taos-artists) explains the [listing terms](website-spec/12-ARTIST-INVITATION-AND-INTAKE.md#commission-and-rollout) above each photo upload. ArtSouthwest earns 20% on any sale while listed, including direct sales and sales through a participating gallery. The 90 days begin when the team receives a delisting request. A represented work needs an agreed commission split before listing. This supersedes the website-only disclosure below.

New submissions and revisions record the disclosure version for each work. Earlier submissions retain their original record. Sellers review the agreement separately. The team handles delisting notices manually through dated correction requests. Sold works and withdrawn profiles still come down immediately. The release adds no automatic collection, scheduled takedown or checkout. No campaign was sent.

The [sandbox](https://mvp1-artist.artsouthwest.com/?campaign=taos-artists) has separate data and media storage, outgoing email disabled and Stripe test credentials. On [rehearsal](https://dashboard.render.com/web/srv-dcb0lnbrjlhs73bimbd0/deploys/dep-dchg7p8m7kps73b0q0lg) `b63aa0e`, a fictional mobile submission passed portrait validation, save and resume, three artwork uploads, artist and gallery seller choices, the missing acknowledgment check and final submission. All three versions were present and the test submission was withdrawn without publication. Production intake still uses live mail.

[Catalog `6995aab`](https://github.com/Suede0619/sw-arts-website/commit/6995aabc0be3592be55418a84b1f5af25143cedf) passed the build and 22 browser tests. [Intake `b978182`](https://github.com/Suede0619/asw_artist_webform/commit/b978182587fe809b8d72b256a5977d9be7e118f7) passed the [hosted build](https://github.com/Suede0619/asw_artist_webform/actions/runs/49913771693), 25 API tests and two browser journeys. [Production](https://dashboard.render.com/web/srv-dc3sb8rl550s73ff5fq0/deploys/dep-dchgfq9ksfps73a3s640) and rehearsal matched at five widths from 320 to 1440 pixels. The upload checks used fictional browser data. About, callback, saved return, catalog, staff sign-in and deployed assets passed. The previous pair was catalog `aec7de2` and intake `843d824`.

## December 16 artist invitation

At the earlier release, the [Taos invitation](https://artist.artsouthwest.com/?campaign=taos-artists) and private email draft explained that submission was free and ArtSouthwest charged a 20% commission on completed artwork sales through its website. The invitation keeps the first-edition headline. The checklist covers the artist profile, three to five works for sale, gallery representation, photo credits and permissions. The invitation and upload fields use the same image requirements. The receipt confirms review without promising publication. The release changed no submission rules, commission rates or payment settings. The hosted Mailchimp campaign still needs the revised draft and its own pre-send checks. No campaign or review email was sent.

[Intake `843d824`](https://github.com/Suede0619/asw_artist_webform/commit/843d8249b8203060840146d8e3c53f453d495309) passed the [hosted build](https://github.com/Suede0619/asw_artist_webform/actions/runs/49876967036) with catalog `aec7de2` unchanged. [Rehearsal](https://dashboard.render.com/web/srv-dcb0lnbrjlhs73bimbd0/deploys/dep-dchdqnajnfac739hd9ig) used intake `4c777e4` and kept its separate submission management and checkout tests. Both branches passed 24 backend tests and two browser journeys locally. The [production release](https://dashboard.render.com/web/srv-dc3sb8rl550s73ff5fq0/deploys/dep-dchdrgnlot8c73c3qshg) and rehearsal passed checks at five widths from 320 to 1440 pixels. Checks covered the invitation text, asset hashes, campaign links, saved draft return, callback route, catalog and curator hosts. The prior production intake `3a98565` remains available for rollback.

## December 15 Santa Fe additions and venue review

The [Santa Fe guide](https://artsouthwest.com/santa-fe) now covers 79 places. Of 40 recommendations, 14 already had listings. SITE SANTA FE remains in Experiences. The 26 new entries lead their sections in the supplied order, with eight [galleries](https://artsouthwest.com/santa-fe/galleries), seven [experiences](https://artsouthwest.com/santa-fe/experiences), five [restaurants](https://artsouthwest.com/santa-fe/food) and six [lodging options](https://artsouthwest.com/santa-fe/lodging). The daily gallery spotlight still rotates independently.

[FOMA](https://artsouthwest.com/santa-fe/galleries/foma) links to an artist’s exhibition archive. [Tia Collection](https://artsouthwest.com/santa-fe/experiences/tia-collection) links to a host museum’s exhibition. No verified public phone or walk-in address was available for the private collection. Discovery omits directions for exhibition-only listings. The review also corrected the Taos visitor addresses for R.C. Gorman Navajo Gallery and The Blake. Recheck winter service notices for The Love Apple and Drury Plaza Hotel and the [IAIA renovation schedule](https://iaia.edu/iaia-museum-of-contemporary-native-arts-mocna-temporarily-closes-for-facility-upgrades/). Review the Harwood and Wilder Nightingale links once their own sites are available again.

[Photo Credits](https://artsouthwest.com/photo-credits) covers all 136 venues, including the 57 in Taos. Each listing requires an image, alternative text and a source. The release added 26 images for new places and replaced 27 gallery placeholders. Of those 53 images, two have a documented license or public domain reference. Confirm reuse permission for the other 51 and replace any that cannot stay. The HOUSE of FIRE installation photo is a 360 × 640 preview. A higher resolution original would improve its detail page. Private source records, image hashes and permissions follow-up remain separate from the public repository.

[Catalog `aec7de2`](https://github.com/Suede0619/sw-arts-website/commit/aec7de29a15ae8506e0fa4196baafbc198220675) and [intake `3a98565`](https://github.com/Suede0619/asw_artist_webform/commit/3a985657bd28f1c82c2053420468f5a901c7f76b) passed the [catalog workflow](https://github.com/Suede0619/sw-arts-website/actions/runs/49677696139) and [hosted build](https://github.com/Suede0619/asw_artist_webform/actions/runs/49677701794). Local tests covered 22 catalog cases, 24 backend cases and two intake journeys. The local build, [rehearsal](https://dashboard.render.com/web/srv-dcb0lnbrjlhs73bimbd0/deploys/dep-dcgt3gflot8c7395er4g) and [production](https://dashboard.render.com/web/srv-dc3sb8rl550s73ff5fq0/deploys/dep-dcgt4smtlv9c73f78ea0) each passed browser checks across 168 routes at 390 and 1440 pixels. Checks included every venue detail, listing order, image loading and file hashes, search, navigation and contact links. Some third-party sites blocked automated access. Public visitor guides and exhibition records supplemented venue sources. Rehearsal used intake `d249f3c` with the same catalog. The preceding `cb5da68` and `e9eadd8` pair remains available for rollback.

## December 15 catalog design and image credits

The [homepage](https://artsouthwest.com/) opens the selected city’s planner through **Create an Itinerary**. **Discover Taos** and **Discover Santa Fe** open the swipe deck. The city menu keeps the current section. Dining and Lodging have separate links, and headings and browser titles use the same city names. [Mobile navigation](website-spec/15-MOBILE-DISCOVERY.md) covers the two paths and guest saves. [Our Purpose](https://artsouthwest.com/about) explains how the year-round guide connects artists with visitors and collectors.

[Photo Credits](https://artsouthwest.com/photo-credits) links each of the 83 venue images to its listing and source. The build checks for a source on every venue image. Credit records include eight license or public domain references and 12 further creator or rights notices. The remaining 63 entries identify a source only. Confirm reuse permission separately, especially the third-party restrictions for Santacafé and La Boca. The release changes no venue images. New approvals carry supplied credits with the image. Earlier event or sponsor records missing credit text need fresh review before those credits can appear.

[Catalog `cb5da68`](https://github.com/Suede0619/sw-arts-website/commit/cb5da68c4902806592f8f8c7b1ceff2cbf69e99f) and [intake `e9eadd8`](https://github.com/Suede0619/asw_artist_webform/commit/e9eadd8b992ecf0f961eae02031ef903ca714fd7) passed [catalog checks](https://github.com/Suede0619/sw-arts-website/actions/runs/49674179993) and the [hosted build](https://github.com/Suede0619/asw_artist_webform/actions/runs/49674185366). Local testing covered 22 catalog and prototype cases, 24 backend tests and two intake browser journeys. [Rehearsal](https://dashboard.render.com/web/srv-dcb0lnbrjlhs73bimbd0/deploys/dep-dcgsprijnfac73dtt3ig) used intake `9d4ae09` with the same catalog and retained the separate checkout pilot. [Production](https://dashboard.render.com/web/srv-dc3sb8rl550s73ff5fq0/deploys/dep-dcgsqoeq1p3s73fblmng) passed Chrome checks at widths from 320 to 1440 pixels. Checks covered both city guides, planning, touch gestures, saved routes, credits search, the essay and the artist and curator hosts. All 83 production venue images matched their fingerprints. The December 6 pair remains the rollback reference.

## December 6 mobile swipe discovery and Santa Fe planning

The designer’s demo opens on Now. Before this release the public homepage opened the catalog, its floating action opened the Plan form, and `/discover` redirected home. Both surfaces now link directly to `/discover` through **Swipe to explore**. Now opens with a card, gestures follow the finger, and visitors can review Save and Pass choices and return a card to the top. The fixed tabs keep the handoff’s order. The city stays selected when moving from the deck to Plan, Art or My collection. `/plan#now` and `/plan#art` continue to work.

Approved calendar entries and artwork come from the same sources used by the catalog. Discovery refreshes the calendar when Now is revisited after a short interval. The production queue contained five Taos and six Santa Fe entries awaiting review. The public feed had zero approved events and zero approved artist profiles. The live venue deck can be used while those records are pending.

The same planner now builds starter routes in central Taos and Santa Fe. The Santa Fe set includes the historic Plaza, the New Mexico Museum of Art Plaza Building, the Georgia O’Keeffe Museum and SITE SANTA FE. The release keeps known venue schedules and route constraints server-side. Production has no model-ranking credential. The [mobile handoff](website-spec/15-MOBILE-DISCOVERY.md) links the designer’s prototype, venue sources, account gates and remaining acceptance work.

The exact candidate is [catalog `4286ec0`](https://github.com/Suede0619/sw-arts-website/commit/4286ec019e183032a35a859ee553f78ace30d6a6) and [intake `876aa62`](https://github.com/Suede0619/asw_artist_webform/commit/876aa62a526b8ca870078d463e6187b25ea12867). The release passed 18 catalog browser checks, 23 backend tests and two intake browser journeys. The standalone build ran from a subdirectory with fictional cards in both cities and without calling an API. Hosted staging verified bottom-tab clearance, touch gestures, city-specific calendar data, planning, saved routes and the concierge at 390px. [Hosted staging](https://dashboard.render.com/web/srv-dcb0lnbrjlhs73bimbd0/deploys/dep-dcb191gjo6nc73d1ku1g)

The same pair is on both `main` branches and live on Render. Production testing verified the homepage entry at a 390px viewport, a tap to reveal details, both touch swipe directions, stack review, the Santa Fe route and a saved itinerary. The deployed catalog and both calendars load, and the Art tab has a direct URL. The public discovery deck used approved venue records. The event feed remained empty pending moderation. [Live discovery](https://artsouthwest.com/discover) · [Render deploy](https://dashboard.render.com/web/srv-dc3sb8rl550s73ff5fq0/deploys/dep-dcb1afojo6nc73d1qgdg) · [GitHub checks](https://github.com/Suede0619/asw_artist_webform/actions/runs/47733510067)

The follow-up release preserves Santa Fe when opening Plan from the city homepage, gallery, art and food listings. The exact pair is [catalog `bd3c5ba`](https://github.com/Suede0619/sw-arts-website/commit/bd3c5ba8d98690b7bae01e38f60e12c4b5bec18e) and [intake `baac22c`](https://github.com/Suede0619/asw_artist_webform/commit/baac22ce4c01eb758a0f18b52c97f9b3965ed895). The targeted mobile suite, hosted rehearsal and production checks passed. [Current production deploy](https://dashboard.render.com/web/srv-dc3sb8rl550s73ff5fq0/deploys/dep-dcb1cqjrjlhs73bl5qgg) · [GitHub checks](https://github.com/Suede0619/asw_artist_webform/actions/runs/47734150977)

## December 6 artist storefront and single-artwork checkout

The paired `main` and `mvp2/editorial-calendar` branches contain [catalog `309544c`](https://github.com/Suede0619/sw-arts-website/commit/309544ca0a86a742033c5e000cfc59a74fd6932b) and [intake `3549fda`](https://github.com/Suede0619/asw_artist_webform/commit/3549fda598485d9f61b36453c2cf873dc209117b). The artist dashboard links to the approved gallery and individual works. The curator can open the live gallery from the review record. The first approval queues the artist’s publication notice in the transactional outbox. Artwork pages show approved media, credits, price, medium, size, year and edition when supplied.

The [storefront and Stripe design](website-spec/14-STOREFRONT-AND-STRIPE.md) records which earlier geographic, commerce and demo decisions the release supersedes. One approved direct-seller work per checkout is the pilot design. The sandbox flow supports guest Checkout, a single-work reservation, verified payment status on the artwork page, and a curator order view. A sandbox sale leaves the available gallery and preserves the sold detail page. Guest recovery across devices, real fulfillment, seller settlement, refunds and disputes remain live acceptance work.

The exact pair passed the hosted rehearsal. A fictional artist submitted three works and private photos. Curator approval created the public gallery and detail links. Chrome rendered the approved artwork and its image at 375px and 1440px. Pausing the profile removed its public pages and media. Local verification included 16 catalog browser tests, 22 backend tests and two intake browser journeys. Tests simulated Stripe and exercised a guest order, same-work competition, stale pricing, duplicate webhook deliveries, expiration and sold-state propagation. Staging has Neon Auth but no Stripe test secret or webhook secret. [Staging deploy](https://dashboard.render.com/web/srv-dcb0lnbrjlhs73bimbd0/deploys/dep-dcb109ojo6nc73d0kshg)

Render reports `3549fda` live. Production checks verified nine catalog, planner, calendar and intake routes, the new gallery controls in the deployed bundle and private staff route protection. The public catalog feed contained zero approved profiles after release. The first live artist and inventory require curator approval from a permissioned submission. Public search indexing remains a launch decision. The [owner setup](MVP-LAUNCH.md#owner-actions) covers Stripe keys, independent finance acceptance, account email, Mailchimp and editorial ownership. [Production deploy](https://dashboard.render.com/web/srv-dc3sb8rl550s73ff5fq0/deploys/dep-dcb11mgu01pc73epks0g) · [GitHub release checks](https://github.com/Suede0619/asw_artist_webform/actions/runs/47731479179)

## December 6 mobile concierge, calendar and launch

Both `main` branches and both `mvp2/editorial-calendar` branches contain the same paired release. The intake pins [catalog `2738938`](https://github.com/Suede0619/sw-arts-website/commit/27389388660bbf6af8d7d08e865aba92c386f6bb). Render reports [intake `48d6beb` live](https://dashboard.render.com/web/srv-dc3sb8rl550s73ff5fq0/deploys/dep-dcb0nsgu01pc73eofdgg). The production start command supplies overridable defaults for `EDITORIAL_ENABLED`, `EDITORIAL_JOBS` and `MOBILE_VISIT_ENABLED`. The existing release key could update the start command and deploy but returned HTTP 403 on direct environment writes. Production Neon applied the additive schema migrations through 005.

The live checks covered the mobile concierge in `/plan`, `/saved`, a simulated touch swipe at phone width, typed route refinement, Google Maps directions and an itinerary saved on the device. They also covered both city calendar routes, the event form, weekly archive, newsletter teaser, artist intake, curator desk and staff route isolation. The discovery deck covers both cities. Itinerary routing uses the verified central Taos stop set.

The calendar accepts organizer and contact details, dates, a source link and an optional photo. A curator approves, declines, revises or withdraws submissions. The first live worker pass found 45 dated records and queued five Taos and six Santa Fe candidates. Taos Center for the Arts worked in staging and appeared under sources needing attention in production. The [launch checklist](MVP-LAUNCH.md) records the source coverage and the Tempo feed still needed. New reader subscriptions use the homepage's email-only Mailchimp form when the provider is configured. The live page currently displays the signup teaser.

Hosted staging uses a schema-only Neon branch and a private bucket with the 76 fingerprinted public venue photos. Its Render deploy used the same exact paired commits and passed mobile, account availability, two-city moderator approval and photo isolation checks. The staging discovery rehearsal queued 11 Taos and six Santa Fe candidates. Catalog tests passed 15 browser cases. Intake passed 22 automated cases and two browser journeys. Production holds no staging fixtures. [Staging catalog](https://artsouthwest-mvp1-rehearsal.onrender.com/plan) · [Staging curator desk](https://mvp1-curator.artsouthwest.com/review)

Visitor sign-in has a staging Neon Auth configuration. Real code delivery, a second-device session and production auth remain open. Existing artist intake and curator sign-in continue using their own flows. The Stripe sandbox work adds hosted seller onboarding, one-work checkout with a 20% application fee, and signed Checkout reconciliation. Tests simulated Stripe. Actual sandbox balances, live art purchases, sponsorship payments, Mailchimp signup and weekly sending await provider setup and acceptance. The [launch checklist](MVP-LAUNCH.md) has the actions for the owner and the tests needed before a cohort launch.

Known rollback pair is catalog `bbb73d4` and intake `9a8e5e4`. The previous [Render deploy](https://dashboard.render.com/web/srv-dc3sb8rl550s73ff5fq0/deploys/dep-dcanhaqvcj2c73ailtg0) and the original start command `node scripts/domain-origin.mjs` are available if required.

## December 6 mobile planner and collection preview

The paired `mvp2/editorial-calendar` branches now include the mobile visit experience at `/plan` and `/saved` behind `MOBILE_VISIT_ENABLED`. The catalog builds the Now and Art decks from the approved catalog and editorial feed. The Taos planner uses the existing published-hours route engine with a location or landmark, a numbered map, a timeline and next-day moves. The concierge accepts typed refinements and browser dictation. The static demo uses fictional data and example route times. The previous routes are available with `?classic=1` when the mobile preview is on.

Visitor accounts use ArtSouthwest email-code sign-in through Neon Auth. Account state holds saved cards and itineraries. Collection photos use the existing private media infrastructure, with owner and visibility checks. Test offers use Stripe, Square or PayPal sandbox links and a two-party confirmation. Artist Studio creates private drafts with photos, galleries and editable works. Public artist listings use the existing intake review, and public studio inquiries use the artist’s approved contact link.

The exact pair is [catalog `9d4fae9`](https://github.com/Suede0619/sw-arts-website/commit/9d4fae9bb1f223646ea81a7fadfc3b289af83274) and [intake `51cc04d`](https://github.com/Suede0619/asw_artist_webform/commit/51cc04d84c3d4147188690baa83cad31ce95d729). The catalog passed 15 browser tests and the intake passed 18 automated tests plus two intake browser journeys. The local packaged rehearsal fetched the exact GitHub catalog SHA, applied four Postgres migrations twice and exercised guest planning and saved routes, both city calendars, the weekly archive and curator sign-in. The standalone demo ran at 320 pixels under a project subdirectory without API calls.

The public site still serves MVP1. The available Render service and Neon branch are production resources. Hosted email-code delivery, private Object Storage, physical-device speech and provider checkout need an isolated rehearsal. Local account tests used fixture identities. No production migration or payment was made. [Mobile staging instructions](https://github.com/Suede0619/asw_artist_webform/blob/51cc04d84c3d4147188690baa83cad31ce95d729/MOBILE-VISIT.md)

## December 6 gallery images and daily spotlights

The Taos and Santa Fe gallery indexes now choose one featured gallery per city each day at midnight Mountain Time. The initial HTML contains the selected gallery and its image, so the browser does not swap the spotlight after load. Thumbnails reuse each listing’s detail image when one is available. The Owings listing shows Jozef Bakos’s *Santa Fe Adobe*, with a caption and source credit. The gallery originally published the reproduction. [Wikimedia Commons file record](https://commons.wikimedia.org/wiki/File:Santa_Fe_Adobe_by_Jozef_Bakos_(ca._1919).jpg)

The private review covers all 31 galleries and includes 30 image selections. Three are existing licensed exteriors. The 27 proposed source images, including The Owings Gallery interior, await publication permission. HOUSE of FIRE needs a full-size storefront or interior photo for its Kit Carson Road location.

[Catalog `bbb73d4`](https://github.com/Suede0619/sw-arts-website/commit/bbb73d4bcef9cd1d44a6dd34cc46006034af302a) and [intake `9a8e5e4`](https://github.com/Suede0619/asw_artist_webform/commit/9a8e5e413418da6ce3af7252106f8be02083833b) are live on [Render](https://dashboard.render.com/web/srv-dc3sb8rl550s73ff5fq0/deploys/dep-dcanhaqvcj2c73ailtg0). The hosted build and 11 catalog browser tests passed. Chrome verified both gallery indexes and all 31 live detail pages at widths of 320 and 1,440 pixels with JavaScript disabled. The live Owings image matched its fingerprint. The public catalog, artist form and curator desk all responded.

The paired editorial branches include the same gallery update at [catalog `da106ea`](https://github.com/Suede0619/sw-arts-website/commit/da106eadb31de232e4860f7f3128259e68a6a5f5) and [intake `491d17e`](https://github.com/Suede0619/asw_artist_webform/commit/491d17eec5c489049a278a5035271f787033078f). The intake pin built directly from GitHub. The catalog passed 12 browser tests and intake passed 15 automated tests.

## December 6 calendar and newsletter branch merge

Both `mvp2/editorial-calendar` branches include the latest production changes. [Catalog merge `e3aaaa7`](https://github.com/Suede0619/sw-arts-website/commit/e3aaaa73e85b854b36490616e05792d9ee8a464e) combines the calendar, weekly roundup and saved Taos itineraries with the 110-listing catalog, venue links and photo credits. [Intake merge `f5605c5`](https://github.com/Suede0619/asw_artist_webform/commit/f5605c55f16d52a17d67374a8c674b55f25b77d0) includes the live artist invitation wording and pins the exact merged catalog SHA.

Both builds passed, along with ten catalog browser tests, 15 intake and editorial tests, and two intake browser tests. The exact GitHub catalog pin built through the intake packager. A disposable Postgres database ran all three migrations twice. The packaged app served both city calendars, event detail pages, the weekly archive and signup link, the event submission form and photo credits at phone and desktop widths. Local checks also covered artist intake, curator sign-in and separation of staff and public routes.

At the time of this rehearsal, production served catalog `ca490c2` and intake `6fd9046`. The rehearsal used fictional records with sending and payments off. It verified Object Storage photo references locally. Hosted staging with isolated media and data remains the next production gate. See the [operations checklist](OPERATIONS-CHECKLIST.md#round-1-finish-the-catalog-and-stage-mvp2).

## December 5 photo credit overlays

Catalog [`ca490c2`](https://github.com/Suede0619/sw-arts-website/commit/ca490c2) removes the attribution overlays from venue photos. The catalog footer links to [Photo credits](https://artsouthwest.com/photo-credits), which lists each photograph’s venue, creator, source, and license. The photo files and listing links remain the same. The focused Chrome check covered all seven credited photos, the footer link, and the credits layout on phones and desktop.

Intake [`6fd9046`](https://github.com/Suede0619/asw_artist_webform/commit/6fd9046) pins the catalog revision. All nine Playwright regression tests and the [hosted build](https://github.com/Suede0619/asw_artist_webform/actions/runs/47534653323) passed. [Render](https://dashboard.render.com/web/srv-dc3sb8rl550s73ff5fq0/deploys/dep-dca2j3mk1f9s738iafg0) serves the release. Chrome verified the seven photos and their category pages, the footer link, and the credits page live.

## December 5 venue photographs and external links

Catalog [`f748248`](https://github.com/Suede0619/sw-arts-website/commit/f748248) completes photo coverage for all 79 restaurant, lodging, and experience listings. Each category card and detail page uses the same venue photo. The update adds 13 restaurant photos and refreshes five experience photos. The private manifest records the original source pages, image URLs, credits, and fingerprints. All 18 display files were read back from Object Storage and matched the manifest.

Venue website buttons and planner official-site links open in a new tab. The catalog build checks for a photograph on every food, lodging, and experience record. The static checks, nine browser regression tests, and a targeted browser check of all six category pages and 79 detail pages passed. The targeted check also confirmed separate-tab navigation and phone and desktop layout.

Intake [`12411e8`](https://github.com/Suede0619/asw_artist_webform/commit/12411e8) pins that catalog revision. The [hosted build](https://github.com/Suede0619/asw_artist_webform/actions/runs/47534192815) passed and [Render](https://dashboard.render.com/web/srv-dc3sb8rl550s73ff5fq0/deploys/dep-dca2gsou01pc73bnsjh0) reported the revision live. The catalog, artist invitation, and curator desk returned HTTP 200.

The live browser check matched and decoded the photos on all six category pages and 79 detail pages. The served files matched their fingerprints. The check covered all 79 external venue links, a real new-tab click, the planner’s official-site link, and layouts at 320, 390 and 1,440 pixels.

## December 5 Taos and Santa Fe venue catalog

Catalog [`1bdf180`](https://github.com/Suede0619/sw-arts-website/commit/1bdf180) adds 30 listings for a total of 110. Taos and Santa Fe each have 16 experiences, 10 stays, and a researched gallery and restaurant catalog. The Taos lists place all 29 supplied recommendations first across galleries, restaurants and experiences. The Santa Fe lists place all 24 supplied recommendations first across galleries and restaurants. The existing Santa Fe experience and stay order carries through. All eight categories use the same detail page with two paragraphs, a visitor location, a phone or email link at 14 pixels and a source link.

The Stakeout appears as a restaurant because its current site offers public weekend dinner. The Santa Fe restaurant referred to as Joseph’s Table appears as Joseph’s Culinary Pub. The requested D.H. Lawrence stop is the UNM-managed D.H. Lawrence Ranch. Separate Parsons records identify the Bent Street historic gallery and the Kit Carson Road contemporary gallery.

The release adds six openly licensed Taos experience photos and three openly licensed Santa Fe gallery exteriors. Their captions link the creator and license. Forty-one restaurant and gallery listings still await a venue photo with confirmed reuse permission. The local photo review archive records candidate sources and licensing evidence.

The catalog build, static checks and nine Playwright tests passed. Chrome checked the order of all five priority lists, eight category pages and 110 detail pages, including representative layouts at 320, 390 and 1,440 pixels. Intake [`61b4110`](https://github.com/Suede0619/asw_artist_webform/commit/61b4110) pins the exact catalog revision. The [hosted build](https://github.com/Suede0619/asw_artist_webform/actions/runs/47504804929) passed, and [Render](https://dashboard.render.com/web/srv-dc3sb8rl550s73ff5fq0/deploys/dep-dc9tl497lnhs739o7tdg) reported the release live. The catalog, artist invitation and curator desk responded over HTTPS. A live Chrome check verified all 110 detail pages, eight category pages, five priority sequences and the mobile layout. All 60 existing images responded, and the nine new files matched the catalog fingerprints.

## December 4 Taos venue contact details

The current contact text is 14 px in catalog [`5ec86bc`](https://github.com/Suede0619/sw-arts-website/commit/5ec86bc), pinned by intake [`1c352a6`](https://github.com/Suede0619/asw_artist_webform/commit/1c352a6). The hosted build passed and the 14 px stylesheet was verified on the live Love Apple detail page.

The contact text is set to 15 px in catalog [`d87c2c4`](https://github.com/Suede0619/sw-arts-website/commit/d87c2c4), pinned by intake [`e2eeb0e`](https://github.com/Suede0619/asw_artist_webform/commit/e2eeb0e). The font-size override applies only to contact paragraphs and their links. The catalog and hosted build checks passed, and the stylesheet was verified live on The Love Apple detail page.

The contact layout was simplified in catalog [`7928b43`](https://github.com/Suede0619/sw-arts-website/commit/7928b43), pinned by intake [`2574728`](https://github.com/Suede0619/asw_artist_webform/commit/2574728). It uses the same paragraph style as the description, with address and phone or email on separate lines. Divider rules, bold labels and generic address and phone labels were removed. Local checks covered all 30 pages, with computed text style and wrapping checks at 320 and 1440 pixels. The hosted build passed and the simplified layout was verified live on all 30 detail pages.

Catalog [`42e334b`](https://github.com/Suede0619/sw-arts-website/commit/42e334b) adds visitor locations and verified contact methods to the 30 Taos experience, food and lodging detail pages. The styled contact block sits after the two description paragraphs and before the existing official-site button. Of the 30 entries, 29 have tap-to-call links. Corner Office publishes a contact email, which appears in its place. Trailhead and check-in locations and shared contact numbers have specific labels. Source URLs are stored with the contact records in the catalog dataset.

The production build and all 80 local detail routes passed. Representative desktop and 320-pixel mobile layouts passed after checking the contact block order and text wrapping. The intake pin [`a3e552a`](https://github.com/Suede0619/asw_artist_webform/commit/a3e552a) passed the hosted build check and packages this exact catalog revision.

Render reported `a3e552a` live. A fresh check verified the address and contact action on all 30 affected public detail pages, above the official-site button. Bring both production commits into the paired MVP2 staging branches before promoting editorial.

## December 4 agent instructions refresh

Updated the project, website specification, catalog and intake agent files to reflect the live Render and curator email setup, the paired MVP2 rehearsal, the current invitation and commission wording, and the project lead’s preference for detailed linked instructions when account access is needed. This update is documentation only.

## December 4 artist invitation wording

The live landing page now says “Alongside the artwork, collectors and tourists will discover galleries” in [intake commit `47c5422`](https://github.com/Suede0619/asw_artist_webform/commit/47c5422). The hosted build check passed and the deployed wording was verified. This follow-up applies to the website copy.

The live artist invitation and the private Mailchimp source copy say “collectors and tourists.” Intake commit [`ebd7a22`](https://github.com/Suede0619/asw_artist_webform/commit/ebd7a22) passed the hosted build check. The revised wording was verified in the live invitation bundle. The Mailchimp campaign itself still needs the matching edit before sending.

## December 4 paired MVP2 staging branches

Catalog [PR #1](https://github.com/Suede0619/sw-arts-website/pull/1) merged saved Taos itineraries into `mvp2/editorial-calendar` at `0bc96c4`. The intake staging branch includes the exact live Gmail release `9968984` and pins catalog `0bc96c4` at intake `5504268`. Both production `main` branches retain the existing live pair of catalog `dd7e0ac` and intake `9968984`.

The exact catalog pin built from GitHub. The intake build, 15 automated tests and two browser tests passed. Rehearsed migrations twice on disposable Postgres and verified the two calendar routes, weekly archive, saved planner, artist intake, curator sign-in, and separation of public and staff routes. Newsletter and payment functions stayed off during that rehearsal. Venue media access and real provider delivery were outside the local staging check.

Next build round: rehearse hosted staging with private test storage and event records for both cities, then release the public calendar independently of real newsletter sending and sponsorship. The first permissioned artist profile can be published through the existing live curator flow. After catalog and editorial gates, connect saved art and itineraries to accounts and extend artist onboarding into Artist Studio.

## December 4 saved Taos itineraries

Planner work proceeded while Gmail setup was pending. [Catalog commit `484947b`](https://github.com/Suede0619/sw-arts-website/commit/484947b) lets visitors name, reopen, and remove generated itineraries from the current browser. Saved routes show the original visit date and ask visitors to refresh hours and access before relying on them. Free-form preferences are excluded from the saved request. Account sync remains a later step.

The 80-listing build and ten browser tests passed, including save after swap, reopen after reload, and persistent removal at phone width. Intake integration commit `b6bd643` pins the new catalog and its packager fetched and built that exact SHA without production media credentials. Both candidates remain separate from production.

## December 4 curator email and launch checklist

Artist intake now queues a curator alert per submitted revision. Staff sign-in opens the exact submission from the email. Approve publishes cleared material, while reject returns the submission for corrections. Automated tests verified first submission, deduplication, resubmission, credentials, private access and publication with fictional records. Eight API/unit tests, the production build and both browser journeys passed. [Next steps](NEXT-STEPS.md) is the short project view. The original detailed checklist moved to [OPERATIONS-CHECKLIST.md](OPERATIONS-CHECKLIST.md).

The Gmail SMTP settings are saved and Gmail accepted one internal test message to the curator inbox. No artist submission or invitation was created for that test. Intake PR #1 merged as `9968984`, and the hosted build check on `main` passed. The operator started the Render release with `MAIL_DISABLED=1`. Render returned HTTP 403 on the environment write check, so production mail activation requires a dashboard edit after the release is live. See [the activation steps](ACCESS-NEEDED.md#c-turn-on-production-mail-after-the-curator-release-is-live).

Render confirmed `9968984` live. All three domain health checks returned 200, the curator bundle included the new review actions, and an unauthenticated staff review request returned 401. The subsequent mail-enabled Render deployment is live on the same code. A fictional production submission produced a `curator_review` alert and an artist receipt, both marked `sent` after SMTP acceptance. Verified authenticated access to the exact submission, unauthenticated access returning 401, and unpublished media returning 404. The test submissions, queue rows and private assets were removed. No artwork was published and no invitations were sent.

Source is on [intake PR #1](https://github.com/Suede0619/asw_artist_webform/pull/1), commit `f2e285d`. The [MVP2 integration branch](https://github.com/Suede0619/asw_artist_webform/tree/integration/mvp2-curator-review) at `b775c4a` resolves the catalog pin conflict to catalog `9d6d6b9`. The paired candidate passed 15 automated tests, both browser journeys, the intake build and the 80-listing catalog build. The checkout under `private/worktrees/mvp2-intake` is on the integration branch. Production remains on its prior pair until hosting and delivery can be verified.

## December 4 production checklist

[OPERATIONS-CHECKLIST.md](OPERATIONS-CHECKLIST.md) holds the first-session checklist, copy-ready builder brief, owner tracker, six production rounds, and acceptance evidence. Use it to coordinate the next staging rehearsal and first cleared artist publication. The earlier branch review below remains the code baseline, and the latest meeting summary still needs a readable export.

## December 4 production rounds and branch review

The [production rounds](website-spec/11-MVP-RELEASE-ROADMAP.md#production-rounds--december-4-2026) prioritize staging MVP2, publishing permissioned art, adding accounts and seller tools, and then piloting Stripe art purchases. The [UX specification](website-spec/13-ACCOUNT-STUDIO-AND-CHECKOUT-FLOWS.md) covers guest saves, sign-in, saved art walks, intake claims, artist studio, seller payouts and checkout. The roadmap carries forward earlier sourced meeting findings. The latest meeting summary is pending access.

| Repository | Production `main` | `mvp2/editorial-calendar` |
|---|---|---|
| `Suede0619/sw-arts-website` | `dd7e0ac` has the two-city catalog, approved feed, browser-local saves, Taos planner and verified venue contact fixes. The Pages prototype is a design reference. | `9d6d6b9`, five commits ahead and zero behind. Adds public calendar and event details, weekly roundup/archive, and contributor and sponsor form styling. Includes `dd7e0ac`. |
| `Suede0619/asw_artist_webform` | `ce2667f` packages `dd7e0ac` and serves catalog, intake, staff review, approved feed and private uploads through the Render service. | `bc4d0c9`, six commits ahead and one behind. Adds moderation, source discovery, migrations, Mailchimp issue delivery and reconciliation, and Stripe sponsorship checkout and reconciliation. Pins `9d6d6b9`. |

Keep both `main` branches as the current release baseline until the matched staging rehearsal passes. A read-only three-way comparison found one conflict in intake `catalog-release.txt`. It is a conflict between catalog pins rather than a missing venue fix in the MVP2 catalog. Integrate current intake `main` into the staging candidate, use the exact tested MVP2 catalog SHA and rehearse with separate Render configuration, Neon data and private test storage. Keep jobs, sending and payments off for the first check. Exercise the paired build, migrations, rollback, editor approval and at least one internal unsponsored Mailchimp issue. Run sponsorship in Stripe test mode on its own track. After acceptance, merge the catalog first, then pin its exact merged SHA in the intake build, verify the resulting pair and release calendar, send and sponsorship independently. Preserve the prior known pair and database compatibility for rollback.

GitHub branch comparisons and local refs agreed. All four code worktrees were clean at review. Catalog static checks passed on both branches. Changed editorial modules passed syntax checks. Twelve new local references resolved, and whitespace and private Git exclusion checks passed. Live availability and current catalog counts could not be confirmed independently in this session. The November 26 audit below is the last local runtime verification record. The update is a local plan in the documentation checkout, with no commits or deployments. [Catalog comparison](https://github.com/Suede0619/sw-arts-website/compare/main...mvp2/editorial-calendar), [intake comparison](https://github.com/Suede0619/asw_artist_webform/compare/main...mvp2/editorial-calendar)

## November 26 MVP1 and MVP2 release audit

| Area | Result |
|---|---|
| MVP1 venue catalog | 80 listings. Taos and Santa Fe each have 10 galleries, experiences, food listings and stays. The audit corrected the 192 at The Blake link and added reachable contact options for Café Pasqual’s and the Inger Jirby Gallery. Venue photo permission checks remain open. |
| MVP1 artist catalog and intake | The public feed returned zero approved artists and zero works against the target of 20 artist profiles. Intake, staff review and publication passed with fictional data. The catalog recognizes the approved Taos-area locations and routes gallery-represented works to a matching gallery listing. Private gallery contact details stay in review. |
| MVP1 Taos planner | Added starting landmarks, published and seasonal hours, estimated travel and opening waits, a directions link and individual swaps. The local test rejected past start times and checked closed days, holiday exceptions and model fallback. The live model and transactional artist email require deployment credentials and an internal test. |
| MVP2 calendar | The feature branches have a verified public upload and image review flow, staff schedule corrections, automatic rolling dates and a retained detail page for canceled events. The seed uses the Harwood and SITE SANTA FE sources. |
| MVP2 newsletter and sponsorship | A delivery journal freezes the approved content and reconciles Mailchimp after an interrupted send. Stripe reconciliation recovers expired checkouts and flags missed paid placements for refund review. Local provider simulations passed. The release requires a staging audience and Stripe test credentials before sending or accepting payment. |

The catalog and intake builds passed. Local testing covered 15 tests on the combined MVP2 branch, 11 existing Chrome regressions, and focused planner and calendar browser flows. A disposable Postgres cluster applied all three migrations twice and verified next-day newsletter recovery without a duplicate send. Source checks used the venues’ published visitor information. [Harwood hours](https://harwoodmuseum.org/visit/) · [Fechin House hours](https://www.taosartmuseum.org/admission-tickets.html) · [Couse-Sharp tour and gallery schedule](https://couse-sharp.org/tour)

Render serves intake revision `ce2667f` with catalog revision `dd7e0ac`. All 80 public venue detail pages, their 60 venue photos and the three domain health checks returned HTTP 200. The live planner returned three stops and a map link in suggested mode. Email recovery showed that a sender has yet to be connected. The MVP2 catalog branch is at `9d6d6b9` and the intake branch is at `bc4d0c9`. [GitHub verification](https://github.com/Suede0619/asw_artist_webform/actions/runs/45947726766)

The release also corrected the public privacy copy to reflect the current draft cleanup workflow. Neon backup, restore and retention scheduling remain operational gates. The private Mailchimp invitation draft now points to the live artist form and the designated replies inbox. The campaign requires sender verification and audience permission.

[MVP1 catalog](https://artsouthwest.com/) · [Taos planner](https://artsouthwest.com/plan) · [MVP2 scope and staging checklist](https://github.com/Suede0619/asw_artist_webform/blob/mvp2/editorial-calendar/MVP2-EDITORIAL-SCOPE.md)

## November 26 artist forms and catalog typography

The artist invitation, submission steps, callback, resume, receipt and curator pages share the catalog’s cream palette, forest-green actions and 1,600-pixel content grid. The invitation uses an open split layout with its adobe studio photo. The submission flow uses aligned input groups, more space around photo uploads and a responsive step navigator.

The production catalog sets a 14-pixel minimum for interface text, including captions, location labels, breadcrumbs and navigation. The homepage section links wrap on narrow screens. The MVP2 event and sponsor forms, curator controls and newsletter preview carry the same type minimum on their feature branches.

Render serves the [intake revision `aeb3d67`](https://github.com/Suede0619/asw_artist_webform/commit/aeb3d6780e686ac8f78bf988c9200da279a5cd46) and [catalog revision `3b9a4c4`](https://github.com/Suede0619/sw-arts-website/commit/3b9a4c4e70ec9a6287d3271d4c07b4b577938b3a). Both builds and the intake GitHub workflow passed. Local Chrome verified 337 route and display states at 320, 390 and 1920 pixels, all artist onboarding steps with fictional images, and 15 MVP2 calendar and form states. Chrome also checked 28 live views at 390 and 1440 pixels, matching stylesheet fingerprints and confirming HTTP 200 health checks on all three domains.

## November 26 MVP2 editorial feature branches

The Taos and Santa Fe calendars show seven days of approved exhibitions, openings and events. A daily worker checks Harwood events, Harwood exhibitions and SITE SANTA FE exhibitions. It can rank and summarize candidates with an OpenAI key. The public form and discovery worker feed one curator approval queue. Images stay private through approval. Past events leave the rolling list and retain their detail links.

ArtSouthwest Weekly generates HTML and plain text from approved listings and published artist profiles. Mailchimp handles the opt-in audience, sending and reports. The sponsorship branch flow adds one approved and paid placement per issue, with a private applicant status link, Stripe Checkout and payment status in the curator desk. Provider sending and payments remain gated on the feature branches.

Both builds passed. The intake suite passed 11 tests, the existing browser suites passed 11 tests, and Chrome verified the new form, private photo, approval, published listing and newsletter preview against local SQLite and Postgres. The Postgres migrations ran twice. Mailchimp and Stripe tests used simulated responses. The release gate is a staging rehearsal with separate Neon storage, a connected Mailchimp test audience, test-only Stripe credentials and source coverage in both cities.

The MVP2 calendar, newsletter and sponsorship workflows remain in the feature branches. [Feature scope and staging settings](https://github.com/Suede0619/asw_artist_webform/blob/mvp2/editorial-calendar/MVP2-EDITORIAL-SCOPE.md) · [Public catalog branch](https://github.com/Suede0619/sw-arts-website/tree/mvp2/editorial-calendar) · [Intake and curator branch](https://github.com/Suede0619/asw_artist_webform/tree/mvp2/editorial-calendar)

## November 26 venue photos and detail page spacing

The audit found ten missing lodging photos in Santa Fe and the illustrated visit-planning panel on each city homepage. The release uses property photos on the Santa Fe lodging cards and their detail pages. The homepage panels show the Couse-Sharp garden in Taos and the New Mexico Museum of Art sculpture courtyard in Santa Fe. The private photo audit records the sources and pending permissions.

The shared detail layout adds an eight-pixel gap above the first paragraph after the location label. All 80 gallery, experience, restaurant and lodging detail routes use this layout. Render serves intake revision `b57c831` and [catalog revision `95ad1a6`](https://github.com/Suede0619/sw-arts-website/commit/95ad1a6a563a767aff4d44cca49a70aa8ca403a6). The hosted build packaged 60 venue photos from Neon. The catalog build, static checks and intake GitHub workflow passed.

Production verification covered 69 home, category and venue detail routes and matched all 60 venue photo fingerprints. Chrome checked the updated photos, homepage margins and detail spacing at 1920 and 390 pixels with JavaScript disabled.

## November 26 Taos photos and venue detail copy

The Taos experience, food and lodging grids and detail pages show 30 venue and landscape photographs. The images come from venue websites, visitor sources, a dining review and the Library of Congress. The Taos Pueblo listing uses an archival photograph. The private venue editorial archive records the source URLs, attribution leads and permission status. Each published image has its own listing reference and WebP fingerprint.

All 60 experience, food and lodging detail pages in Taos and Santa Fe have two original paragraphs. The copy covers what distinguishes each place and details that help with a visit. The cards retain shorter descriptions, and the detail pages link to the official sites.

Render serves intake revision `b3e075d` and [catalog revision `40acd10`](https://github.com/Suede0619/sw-arts-website/commit/40acd10a89fef6496e9c6b564b5eaaf288a9ec8a). The hosted build packaged 50 venue photos from Neon Object Storage. The catalog build, nine browser regression tests and intake GitHub workflow passed.

Chrome verified all three live Taos grids and all 60 detail pages at 1920 and 390 pixels with JavaScript disabled. All 30 live Taos photo files matched the reviewed WebP fingerprints. The catalog, artist form and curator desk returned HTTP 200.

## November 25 temporary curator team access

Render serves intake revision `ffc0392`. The curator desk supports temporary team sign-in through a private link paired with a password. Chrome verified sign-in and sign-out on the live curator desk and confirmed that the live artist upload page opens. The catalog and artist hosts do not accept the team credential.

To retire team access, remove `REVIEWER_TEAM_ACCESS` from Render and redeploy. Existing sessions expire within eight hours. See the [intake deployment runbook](https://github.com/Suede0619/asw_artist_webform/blob/main/DEPLOYMENT.md).

## November 25 Santa Fe venue photo release

The private source archive holds ten official Santa Fe experience photos. The selection includes the O’Keeffe Museum exterior, the Plaza Building sculpture garden and Meow Wolf’s refrigerator doorway. The archive records the venue pages, photo sources, credits and permissions.

The live release adds twenty venue photos to the Santa Fe dining and experience pages, their detail pages and featured experiences. It follows the direction to publish without in-page credits while the team confirms permission. The hosted build packages the files from Neon Object Storage. Each photo has a separate listing reference so it can be removed.

Render serves intake revision `899faa7` and catalog revision `8600a8d`. Chrome loaded all twenty photos and detail pages at desktop and phone widths. The live WebP files matched the archived release fingerprints. The artist form and curator desk returned HTTP 200.

## November 25 Santa Fe restaurant photography

The private source archive holds one selected photo from each of the ten Santa Fe restaurant websites. The selection pairs dishes from The Shed, Paper Dosa and La Boca with dining rooms, the Izanami exterior and the Santacafé courtyard. The archive includes originals, web copies, source links, credit evidence and a local preview of the catalog and each detail page. Chrome verified the card layout at desktop and phone widths.

Publication permission remains open for the ten photos. The Santacafé file explicitly restricts third-party reuse. The La Choza gallery photo is 601 pixels wide. Request a larger original when clearing that image. The later venue photo release records the updated publishing decision.

## November 25 full-width catalog backgrounds

The Taos and Santa Fe catalog pages extend the green purpose band, light catalog sections and gray visit-planning band to both browser edges. The visit-planning image now aligns with the experience cards and artist heading in the shared 1600px grid. Render serves [catalog revision `40e5d65`](https://github.com/Suede0619/sw-arts-website/commit/40e5d65991731d8395f418c64e19646863f45a67) after a manual deploy of the GitHub-verified intake revision `d4d56d7`. Both city pages passed desktop and phone checks with JavaScript disabled. The artist form and curator desk returned HTTP 200 after the switch.

## November 25 Render hosting cutover

The catalog, artist form and curator desk now run on the same Render Node service in Ohio. The first deploy used intake revision `c04c807`, which pins catalog revision `267ed92`. Three DNS-only Cloudflare CNAMEs point to Render. Each domain has a verified certificate and returned HTTP 200 from Render. The Mac is available for rollback through the previous tunnel configuration. The [deployment runbook](https://github.com/Suede0619/asw_artist_webform/blob/main/DEPLOYMENT.md#always-on-hosting) records the production setup.

Live verification opened the existing submission and its four private images. It also created a fictional application, four uploads and a callback. The curator published the fictional profile and three artworks, then paused them. The public profile and images came down, and verification removed the test data. One-time browser recovery also passed. Automated receipts and emailed artist links still need sender configuration.

## November 25 approved layouts and hosting preparation

The [live catalog](https://artsouthwest.com/) uses the approved prototype’s split hero, collection grid, mission band, gallery rows, experience cards, hospitality cards and illustrated trip-planning section. Sections share a 1600px outer container. The server sends catalog content in the first HTML response and refreshes published artwork after an approval, sale or withdrawal. Browsing no longer depends on a browser catalog request. Public category and detail URLs support direct navigation. The GitHub Pages design reference remains available.

Desktop and mobile verification covered 1920px, 390px and 320px views, city switching, food and lodging tabs, filtering, saved selections and the Taos planner. All nine home sections were 1600px wide at the 1920px viewport. Desktop browsing worked with JavaScript disabled. A curator pause removed the published page in the test branch, and republishing restored it. Live HTTPS tests preserved the existing submission, checked uploads and recovery, and removed the fictional verification records. Public samples returned their first byte in 0.28 to 0.47 seconds after the switch.

The [hosting runbook](https://github.com/Suede0619/asw_artist_webform/blob/main/DEPLOYMENT.md#always-on-hosting) packages the three domains into one Render Node service and pins the catalog revision from GitHub. The packaged build ran locally with production settings and the private review API.

## November 25 live domains and Neon cutover

The catalog is live at [artsouthwest.com](https://artsouthwest.com/). Artists submit and update work at [artist.artsouthwest.com](https://artist.artsouthwest.com/?campaign=taos-artists). Staff approve submissions and handle callback requests at the [password-protected curator desk](https://curator.artsouthwest.com/). The old campaign link redirects to the artist form. An active session on the old form can transfer through a one-time link. At the Neon cutover, Cloudflare forwarded all three hosts to the Mac’s private Node origin. The later Render cutover moved hosting while keeping the Neon data. The [deployment guide](https://github.com/Suede0619/asw_artist_webform/blob/main/DEPLOYMENT.md) records configuration and verification procedures.

The cutover rotated the database password, took the final private SQLite snapshot and migrated one existing submission, four image records with their originals and previews, and one callback. The live form now writes to Neon Postgres and private Object Storage. The live test verified new intake, callbacks and uploads, role isolation, private previews, and one-time artist recovery. It removed the fictional records and files after checking them. Approval, publication and withdrawal also passed on a separate Neon branch.

Collectors browse the site without accounts. Artists begin in the form and can save a private one-use link to return from another device within 180 days. Keep the same intake for new artwork and updates. Configure a verified transactional sender to support emailed sign-in links and receipts. Add named staff access as the curator group expands. The first campaign uses the artist host with the Taos campaign parameter. The existing letter and campaign artwork live in the ignored artist invitation folder. Send an internal Mailchimp test before the recipient campaign.

## November 25 catalog and intake release work

The approved prototype design carries into a separate production build in the existing catalog repository. It serves at `/discover/` on a configured intake origin, reads approved artists, available works and previews from the catalog API, and includes 80 source-linked place records. The two cities each have ten galleries, ten experiences, ten food listings and ten stays. The place copy uses facts from the individual sites. Venue photo candidates and their source and rights records are in the private archive. The GitHub Pages preview continues to serve the original design prototype.

The Taos planner generates a timed proposal and can revise the route using a fixed list of stops. It flags hours, access and reservations for confirmation. The service can call an AI model for stop selection when the server has a model key. The integrated browser check used the suggested itinerary mode. The concierge’s design and live-model review remain open.

The staff desk shows its storage backend and searches by reference, name or email. Staff can inspect the original submission details and private image previews. Artists can submit an update after publication. The previous version remains public until staff approve the update. The [intake runbook](https://github.com/Suede0619/asw_artist_webform/blob/main/DEPLOYMENT.md) describes the operator’s verification and approval steps.

The live intake continues to accept submissions through the macOS origin and Cloudflare tunnel. The live SQLite database and its image files have a verified private snapshot. A one-day Neon branch verified the SQLite import twice using a fictional record, including byte comparisons of originals and display files. Tests verified the Neon form, staff sign-in, image privacy, approval, withdrawal and catalog display. The production transfer needs the database credential rotation and a short cutover window.

Release order: complete the live migration, verify staff access and transactional email, and onboard the first ten artists per city while editorial clears venue images. Test the model-backed concierge with the interaction designer and confirm managed hosting before inviting the broader audience. The later onboarding agent should submit revisions through the same form API and staff queue. Extend the workflow to galleries, experiences, food and stays after testing the artist version. Tucson follows the two-city release.

## November 25 Neon integration

The intake app can use Neon Postgres and private Object Storage. The CLI deployed the services to the linked production branch. A separate local webform process tested saving drafts, private media access, submission, staff approval, catalog publication and withdrawal with fictional records. The public form still uses the existing SQLite and media store. The database credential needs rotation before moving real submissions. See the [intake source repository](https://github.com/Suede0619/asw_artist_webform) for the runtime and versioned schema.

## November 25 catalog and onboarding direction

The project lead approved the prototype designs for the finished website. The catalog launches with Taos and Santa Fe, with Tucson planned third. The [intake specification](website-spec/12-ARTIST-INVITATION-AND-INTAKE.md#form-and-agent-publication-workflow) records the shared form and agent workflow and human approval gate. The existing intake service produces an approved artist feed. The catalog connection and Neon migration remain pending. The prototype at GitHub Pages and the artist form at the custom domain both responded over HTTPS.

## November 23 direct artist profile

The live artist invitation opens the profile directly. Artists enter email alongside their bio and can save and resume in the same browser. The former start URL redirects to the profile. The local review desk holds submissions and callback requests. Email receipts and cross-device recovery require a transactional sender. Five API tests, two browser tests and desktop and mobile checks at the live address passed. The database upgrade preserved the callback queue. The [intake specification](website-spec/12-ARTIST-INVITATION-AND-INTAKE.md) records the updated flow.

## November 23 live artist webform update

The live artist form uses the Adobe Door photograph, the transparent ArtSouthwest wordmark and the approved invitation, callback and submission copy. The visible privacy links were removed. Artists grant website publication permission before submitting, and the staff desk handles catalog publication.

The preview refreshed at its existing public HTTPS address. The served photo and wordmark match the approved files. Four API tests, two browser tests and desktop and mobile checks at the public address passed. The preview uses sample data and simulates email and callbacks.

The webform serves Lato for body text and controls and Cormorant Garamond for headings. The shorter “Show your work with ArtSouthwest” title uses 70% of the prior type size. Chrome verified the rendered fonts and heading size on both desktop and mobile at the public address.

## November 23 naming update

The project adopted **ArtSouthwest**. Its folder is `ART/ArtSouthwest/`. The independent catalog checkout is `ArtSouthwest-website/`, and the intake service is `artist_webform/`. The plans, both website codebases, campaign copy and ten temporary logo options use the new name. The invitation pack contains the revised logos and the original ten editorial photos.

The public artist form preview serves the new name and wordmark. The [webform README](https://github.com/Suede0619/asw_artist_webform/blob/main/README.md#live-preview) records its temporary address and sample workflow. The catalog uses the existing GitHub Pages deployment workflow. Shared ART links point to the renamed folder. Original source records and the Mailchimp campaign files are in the private archive.

The build, four intake tests, two intake browser tests and nine catalog browser tests passed. Project links, all 61 invitation gallery links and all 20 download entries resolved. The financial model reproduced all three current scenario CSVs.

## November 23 artist intake implementation

The [artist webform repository](https://github.com/Suede0619/asw_artist_webform) contains the React and Express intake service at commit `e97ad2c`. The independent checkout lives at `artist_webform/`. It supports callbacks, private drafts and email links, profile and artwork uploads, consent and commission acknowledgment, editorial corrections and publication, sale reports and withdrawal. The catalog can read approved data at `/api/catalog`. The service creates its SQLite database on startup. Private images and the database share a durable volume. The [intake scope](website-spec/12-ARTIST-INVITATION-AND-INTAKE.md) records the implementation choices.

The production build, four API tests, two desktop and iPhone-sized Chromium journeys, and dependency audit passed. Tests used fictional records and simulated or local-file email. GitHub `main` was verified after pushing the reviewed source. Launch still needs HTTPS hosting, a persistent volume, transactional email credentials and a delivery smoke test. The application was not deployed and no invitation was sent. The existing catalog prototype did not change. The project-level ignore file protects the independent checkout and invitation exports. The ArtSouthwest documentation edits are local.

## Taos artist campaign and intake

The [artist invitation and intake scope](website-spec/12-ARTIST-INVITATION-AND-INTAKE.md) defines the Mailchimp-to-form journey, callback option, upload checks, draft saving and approved catalog publication. The campaign direction sets 20% commission on completed artwork sales through ArtSouthwest. The October zero-commission model remains historical. The local campaign pack contains artist-facing copy and visual options. Launch depends on a confirmed form URL, permissioned audience, callback coverage, approved seller terms and implemented data controls. No invitation, form or checkout was launched. Verification covered the 20 visual assets, logo text, form diagram, local links, archive contents and Git exclusion for the private campaign pack.

## November 21 staged MVP roadmap

The [MVP release roadmap](website-spec/11-MVP-RELEASE-ROADMAP.md) sets six release gates. MVP1 targets 100 artist and place entries across Taos and Santa Fe and a Taos planner with scripted design and bounded AI checkpoints. Later releases cover editorial, visit planning, staffed service, commerce and expansion. The build review needs city shortlists, asset permissions, accepted owners and approval for model testing. The website implementation and cost approvals remain open. Verification covered 24 local links, six release sections, five catalog count rows and Git exclusion for named assignments. Document baseline: `21ea53e`.

## November 21 meetings and confirmed artist intake

The [meeting findings](research/07-Calendar-Editorial-and-Artist-Intake-2026-11-21.md) and [MVP1 scope](website-spec/10-MVP1-WEBSITE-SCOPE.md) prioritize a two-city preview, one scripted Taos itinerary, and a later editorial sample with separate exhibition runs and timed events. The review adds mixed-interest visit needs and shipping questions. The planning modules carry the applicable decisions and evidence limits. Historical budgets and website source retain their existing state.

The project has one artist with documented agreement to appear. The local artist intake holds her draft profile and two original card photos. Work-specific images, rights, availability and seller details remain open. No second consent appears in the accessible project evidence. Document baseline: `21ea53e`.

Verification covered 80 local link targets, all 11 planning modules, both summary snapshots, byte-for-byte comparison of the two supplied originals and Git exclusion of the private records.

## MVP1 two-city website scope

The [MVP1 website scope](website-spec/10-MVP1-WEBSITE-SCOPE.md) sets per-city catalog counts for Taos and Santa Fe and uses the central Taos interactive planner as the first design test. It defines roles, handoffs, content review and release criteria. The baseline and website navigation documents point to the new scope. Named assignments are held in the ignored project archive. Team capacity, real records, publication permissions and the release date remain open.

## November 19 platform scoping update

The [November 18–19 synthesis](research/06-Platform-Scoping-2026-11-19.md) integrates three supplied meeting summaries. It documents a proposed same-day Taos itinerary prototype, catalog and trip-planning entry points, a blog and newsletter, and a cultural review step before publication. The project baseline, foundations, buyer-led service plan, source register and AI specification link the findings where they apply. The project holds the source links and snapshots in its Git-ignored archive.

Next scoping decisions cover workstream owners, data reliability, editorial capacity, brand structure, audience development and launch economics. Taos is the current v1 scope. Zero ArtSouthwest commission on direct-artist website sales remains the policy. The meeting notes supply proposals and preferences. Production, spending, staffing, partner terms and launch timing still require decisions. Document baseline: `57e878e`.

Verification covered eight knowledge-base files, 16 local links and anchors, three source snapshots and four ignored archive files. The update covers planning documents and private source intake only.

## November 19 interactive MVP scope

The [interactive MVP scope](website-spec/09-V1-INTERACTIVE-MVP-SCOPE.md) defines one simulated same-day Taos itinerary, from homepage entry through an editable brief, map and list, stop swap and no-fit recovery. It assigns proposed design, implementation, local arts review and decision responsibilities. November 23–27 is the proposed work window, with review targeted for November 30. Confirm availability and handoffs at the scope discussion. The review covers usability and route logic before a separate decision on live data, AI or wider release.

The document checks cover relative links, example route arithmetic, dates, anonymous wording and staged scope. The independent prototype is the implementation target for a later review build. Document baseline: `2831abc`.

## November 18 European Cellars reference review

Reviewed the public [wine catalog](https://www.europeancellars.com/our-wines/), [producer directory](https://www.europeancellars.com/producers/), one producer profile, one item detail, and the site's public sitemap. Added a [database-driven arts sitemap proposal](website-spec/09-DATABASE-DRIVEN-ARTS-SITEMAP.md) with linked catalog records, search and facets, artist/gallery/work profiles, designed and guided tours, visit planning, and publication safeguards. The proposal adapts information architecture only; it copies no text, images, code, or brand assets. Taos remains the only v1 region. Brand, cultural scope, production, and live services remain open decisions. The prototype and its data did not change.

## November 7 private gallery-content intake

A local intake contains four artist-profile messages and four attached work images. A private working catalog records supplied work metadata and concise editorial notes. One image carries a visible signature that conflicts with the artist named in its email; that association remains on hold. The messages do not document image/profile publication permission, seller authority, current availability, or confirmed buyer-facing pricing and shipping. Originals remain unchanged, and the intake folder is Git-ignored. No material was added to the public prototype.

## October 25 service pivot, audiences and Taos institutions

Start with the [buyer-led collector/visit service proposal](planning/11-Website-Pivot-Collector-and-Visit-Service.md) and [outreach hub](outreach/README.md) for current pitch preparation. The recommendation changes the leading offer from a paid profile to a useful buyer request and funded service. Existing seller records remain authoritative. Hosts could fund service capacity; buyers could pay for separately scoped optional work. All prices, demand, staffing and commercial results remain unvalidated. Zero platform commission on direct-artist website sales and Taos-first scope remain controlling.

The package contains 23 personas, a complete persona/product/pitch/timing matrix, 11 audience-grouped thirty-second scripts with editorial evaluations, an AI trust/environment note and a 117-record [entity roster](outreach/04-Taos-Arts-Entity-Directory-2026-10-25.md) with [CSV evidence fields](data/taos-arts-entities-2026-10-25.csv). Forty-one records have first-party identity evidence, 69 rely on network listings, six are conflicting/historical leads, and one uses supplied business details. These are organizations, sites and programs, not 117 verified active businesses or a complete census. The [source-register addition](research/04-Source-Register-and-Open-Questions.md#october-25-audience-institutions-and-service-pivot-additions) records the focused research.

The [Art as Teacher brief](research/05-Art-as-Teacher-Foundation-2026-10-25.md) documents its website's 2025 founding and planned first events in 2027. Its mission suggests listening about a small artist-approved digital learning encounter. Do not treat it as an agreed funder, lead source or commercial partner. Existing local institutional and hospitality innovation informs the approach.

Social pitches begin with attention to the person and occasion, permission and one relevant topic. Booked discovery precedes a funded rehearsal; regional-show invitations follow local feasibility. Named intake and personal role-boundary drafts stay ignored under shared TEAM. No outreach occurred. The service needs an accepted, funded operator; digital production does not imply sales or concierge work.

Validation covers local document links, all 23 persona/pitch matches, 11 scripts of 56–61 words, 117 unique directory IDs with evidence/source fields, source hashes, publication anonymity and ignored private records. Website source, financial model inputs and generated outputs remain unchanged. The existing live prototype still has scripted assistance and demo commerce. No production AI, inventory integration, live sale or deployment was added. Document baseline: `98b8b18`.

## October 25 prototype and link verification

[The workspace verification record](../WORKSPACE-VALIDATION-2026-10-25.md) confirms that the folder moves preserve document navigation and the prototype. Static checks and all nine browser tests pass from `ArtSouthwest-website/`. All 64 pages render locally and live on desktop and phone, with no broken images, failed site responses, runtime errors or horizontal overflow. All 17 published files match local bytes. The existing successful Pages deployment remains current. This verification requires no source or deployment change. Website source baseline: `6a70379`.

Read the shared [ART instructions](../AGENTS.md), this workflow's [AGENTS.md](AGENTS.md), and [PROJECT-BASELINE.md](PROJECT-BASELINE.md) first. Research remains an **October 19, 2026 snapshot** unless a specific source has a newer check date. This handoff records technical state and decisions without personal project attribution.


## October 25 folder organization

ArtSouthwest shows, research, platform plans and website work now live together in `ART/ArtSouthwest/`. [The folder map](README.md#folder-map) describes planning, research, website specifications, data/model tools, templates and operations. The independent website checkout is now `ART/ArtSouthwest/ArtSouthwest-website/`, with its Git history and origin intact. Local ArtSouthwest sources remain under ignored `private/`. Following the subsequent shared-team clarification, member folders and central operations now live in [TEAM](../TEAM/README.md) across both projects. The central people/activity registers retain their IDs and cross-workflow references.

The Denver Energy Center festival has its own sibling [workflow](../Denver/README.md) and [handoff](../Denver/SESSION_STATE.md). The Denver summaries from this former ART-wide handoff now live there. Shared writing guidance and the October 24 review remain at the ART root. Baseline before organization: `a3f74a3193524b647f089d6f3b12edeaca57e001`. Moving folders does not refresh research or change project decisions. Validation results appear in [the workspace handoff](../SESSION_STATE.md).

## October 24 writing review

The user requested a repository-wide rewrite under [WRITING-GUIDE.md](../WRITING-GUIDE.md). [The review record](../EDITORIAL-REVIEW-2026-10-24.md) describes the scope and checks. Baseline document commit is `bbcf37709c31898f20f87a828ee68ffa8a2c9c2a`.

The revision covers all 111 existing Markdown files, human-readable data fields, generator copy and 101 presentation slides. The generators produce matching reports and slide scripts. PowerPoint and PDF copies contain the revised wording. Numeric model inputs and calculation logic match the baseline. Raw sources, original notes, NDA material and research dates remain intact.

The separate prototype repository also receives a wording review. Its documentation, page copy and research summaries follow the same guide. Keep the public HOUSE of FIRE business association as the only participant-name exception. Prototype commit `3d04b8636507646cddc4aa99bedc5a1a252c9186` is live. [GitHub Actions run 40097912500](https://github.com/Suede0619/sw-arts-website/actions/runs/40097912500) passed validation, all nine browser tests and deployment. Public index.html, app.js and data.json match local files byte for byte. Local review covered all 64 routes with no runtime errors or horizontal overflow, plus desktop and phone visual checks.

Document checks cover 117 Markdown files across both repositories, 437 relative links, ten JSON documents with identical numeric values, forty CSV files with stable schemas, rows, numeric cells, dates, IDs and URLs, and four calculation/validation scripts with identical logic. Regeneration reproduces the edited reports, partner lists and calendars. Package checks cover eight PPTX/PDF pairs, 101 pages, 1,139 text shapes and 97 retained source hashes. Private records remain excluded from both commits.

## October 23 platform and operating-system update

The [current strategy and starter brand brief](planning/10-Platform-First-Strategy-and-Brand-Brief.md) now leads onboarding. The year-round art/destination platform is the proposed core business. Festivals support discovery, relationships and visits. Include contemporary and a full range of art. Taos remains the only v1 region. Denver and regional representatives are hypotheses. Proposed 10% of unspecified “sales” is not agreed and cannot override zero direct-artist commission. The project has no approved brand appointment, budget, ownership or compensation terms.

The [operating method](../TEAM/OPERATING-METHOD.md) establishes one private people register and one central activity/commitment/decision log, linked to source IDs and meeting records. Actual names, contact details, supplied correspondence, the new meeting account, portfolio review and draft sharing packet are local-only in ignored operational/person-material folders. Start with `../TEAM/operations/README.md` if available. The later October 25 clarification placed shared internal member folders directly under ART/TEAM. Named TEAM records remain ignored. Verify exclusion before copying new private material. Public GitHub contains none of these private records. The setup includes no shared private store or backup.

The shared note’s October 21 creation date supports the supplied Wednesday account. The private archive holds the shared document’s summary. Full audio/verbatim transcript was not recovered. The supplied portfolio exists locally and retains its NDA/no-forward restriction. The private catalog records three reference links, accessible snapshots, metadata and evidence limits. A public HTTP source was available where HTTPS failed, and restricted high-resolution photographs were not accessed. Reference contacts are not recruited team members. The notes, repository and prototype sharing packet awaits sending. Group-chat completion, exploratory introductions and reading remain unconfirmed. No email, text, recruitment or sponsor outreach occurred.

The $4,184/month calculation assumes 12 gallery profiles at $150, 8 restaurant profiles at $99 and 8 lodging profiles at $199. Artist profiles are free. No revenue or profit has materialized. Official Naoshima history does not support an oil-company origin. The reviewed sources establish no most-visited-island claim. Local-editor use does not guarantee local AI inference/no transmission. A reported Santa Fe event with 43 international galleries remains unidentified. Source context is in the [focused source-register addition](research/04-Source-Register-and-Open-Questions.md).

The New Mexico Arts conditional advance-review deadline was **rechecked October 23: today at 11:59pm Mountain**. Authorized-applicant eligibility/history is unknown. The project submitted no application. Artist/gallery schedules remain older snapshots. November 1 remains project day one. No launch date has approval.

The public README, baseline, foundations, business plan, roadmap, website index and agent instructions now follow the current brief. Financial model inputs/outputs, financial assumptions and website source were not changed. Baseline before this work: document commit `c61e6ad4c7c5c19e6f87133ba0c1cda9af760111`. The work left parent-workspace files untouched.

Validation: all 242 relative references across 44 public and 14 relevant private Markdown files resolve. Public text anonymity audit passes with only the existing HOUSE of FIRE listing exception. All 39 central-log IDs are unique. Checks covered listing arithmetic, retained hashes, the original NDA PDF checksum and the earlier private source archive checksum. Git exclusions cover named folders and private records. That change staged no financial-model or website source files. `git diff --check` passes.

## Publication standard and current stage

- Public foundations, brainstorming, plans, specifications, research tables, agent instructions and prototype copy are **generic and anonymous**. Do not publish participant names, biographies, dedications, personal circumstances or narratives of who introduced an idea or completed a task. Use accountable role titles.
- Public documents may retain the factual HOUSE of FIRE business association. Independently sourced artists and historical figures remain valid research subjects. Ignored private records may retain original names and provenance. Preserve originals.
- **November 1, 2026 is day one**. Year one ends October 31, 2027. Historical/source dates are not moved to kickoff.
- The separate [sw-arts-website repository](https://github.com/Suede0619/sw-arts-website) publishes the design prototype. The next stage is prototype review before production. A design preview grants no authority for purchases, bookings, seller enrollment, outreach or spending.
- Source stays on GitHub. The prototype uses public GitHub Pages. The user excludes Sites hosting. Before production, choose a GitHub-connected commercial host that supports ecommerce. GitHub Pages prohibits ecommerce business hosting.
- Atomic Audo Copenhagen #11 is the provisional prototype direction, with Aesop #35 an alternative. Final design approval remains open.

## Current document map

| Topic | Entry point |
|---|---|
| Current strategy and brand onboarding | [Platform/brand brief](planning/10-Platform-First-Strategy-and-Brand-Brief.md) |
| People, meetings and commitment tracking | [Operating method](../TEAM/OPERATING-METHOD.md). Actual records are private/local-only |
| Mission, dates, scope and controlling decisions | [PROJECT-BASELINE.md](PROJECT-BASELINE.md) |
| Anonymous foundations and brainstorming | [PROJECT-FOUNDATIONS.md](PROJECT-FOUNDATIONS.md) |
| Website specification and prototype review | [website-spec/README.md](website-spec/README.md) |
| First ninety days and year one | [Roadmap](planning/03-Twelve-Month-Roadmap-and-First-90-Days.md) |
| Zero-commission website economics | [Website commerce](website-spec/05-COMMERCE-PRICING-AND-OPERATIONS.md) |
| Legacy festival financial illustration | [Financial plan](planning/02-Financial-Model-and-Targets.md), [model inputs](data/model-inputs.json) |
| Founder pay, profit sharing and hiring proposals | [Three compensation scenarios](planning/09-Founder-Compensation-and-Hiring-Scenarios.md), standalone commercial illustrations. No approved pay, ownership or hiring commitments |
| Festival history and missing sales evidence | [History](research/01-Taos-Fall-Arts-History-and-Economics.md) |
| International event comparisons and evidence | [Benchmarks](research/02-Global-Festival-Benchmarks.md), [source register](research/04-Source-Register-and-Open-Questions.md) |

## Scope and economics that must remain aligned

The first phases run Nov 1–30, Dec 1–30 and Dec 31–Jan 29. Cash-flow periods run November 2026–October 2027. The legacy model retains its monetary assumptions and is explicitly **not the current website budget or an approved consolidated forecast**. Keep the model’s 20% direct-festival fee separate from direct-artist website sales.

Website scope: Taos-only v1. Ten artist candidates and sixty work records. Twelve gallery businesses/groups. Ten experiences. Eight restaurant/eight lodging targets. Core artist/experience inclusion is free. Direct-artist platform commission is zero. Promising the full art subtotal requires funded processing. Founding profile proposals are $150/$99/$199 monthly. All 28 targets would yield $4,184/month or $25,104 for six paid months on average. No customer has agreed to that revenue. Begin with 12–20 cleared works if that matches actual capacity, then grow toward sixty.

Research has 31 published asking prices, 23 unconfirmed dimension units and 42 unknown art years among sixty work records. No seller has authorized checkout or image reuse. Six Miguel Martinez records have source conflicts. The image manifest contains 98 artwork and place records and 92 reference URLs. It grants no asset licenses. Use original or licensed prototype imagery without attributing fictional work to living artists.

## Fixed external dates from the October 19 research

- **October 23, 2026, 11:59pm Mountain:** New Mexico Arts FY28 advance review if required. The authorized applicant must verify account/history and eligibility. Final deadline **December 18** falls in days 31–60.
- **October 22:** Larry Bell/Michelle Cooke opening at Taos Center for the Arts, and the scheduled close of the Ron Cooper/Arnoldi/Dill exhibition in Santa Fe. Optional research opportunities.
- **October 31:** scheduled end of Michelle Cooke’s Santa Fe solo exhibition. Optional.
- An **October 24** Art as a Teacher launch remains an unverified lead, including its year.

Source links and verification context are in the baseline. Recheck before relying on any date. PASEO’s separately announced Sept 17–18, 2027 dates do not establish Fall Arts dates.

## Evidence and private records

The 2026 festival archive is outstanding. The reviewed sources provide no reliable annual series of aggregate art sales or unique attendance. Organization finances are not art GMV. HeyTaos remains a prospective partner. It has agreed to supply no audience or data. Institutional authority and the festival/website relationship still need confirmation.

Dated source caveats include ended Revolt shows, potentially sold newsletter works, seasonal operations at 192 at The Blake, an Ojo cold plunge described as under construction, and brochure rates that are not live quotes. Refresh sensitive details before production or an actual visit.

Original private planning records and raw sources remain ignored and unchanged. Use the private archive-intake workflow for new records. Publish only cleared aggregates or redacted material. No buyer data, private accounts, personal biographies or raw source archives belong in public Git.

## Prototype implementation and deployment

**Website:** https://suede0619.github.io/sw-arts-website/

**Source:** https://github.com/Suede0619/sw-arts-website

The buildless prototype contains six fictional demo artworks, ten artist research profiles with sixty source-only records, twelve galleries, ten experiences, eight restaurants and eight lodging candidates. Implemented flows include filtering/sorting, zoom/comparison, contextual simulated assistance with filter/undo, simulated viewing/checkout, Arroyo Seco travel origin, experience list/schematic, source-linked practical detail and local saved/shared/downloaded plans.

Original generated imagery and SVG are distinct from actual artist inventory and venues. The prototype connects no live model, payment, email or booking service. The source repository’s `ASSETS.md` records image provenance/prompts. `DEPLOYMENT.md` and `AGENTS.md` describe hosting, verification, rollback and continued work.

Initial publication checks matched source `353de133292bd443adb946a8bd3e6a299acf1f7b`, GitHub Actions run `39334506833` and deployment `7186341042` on October 19. The historical `prototype-v0.1.0` tag preserves that release. It is not the current anonymous publication. The checks below record publication of the October 21 anonymous revision. Existing Git history and tags are not rewritten.

## October 21 anonymous editorial revision

- Replaced the personally framed meeting account with the standalone [foundations and ideas](PROJECT-FOUNDATIONS.md) document. Removed participant biographies, conversation history and personal attribution.
- Replaced named role assignments, approvals and archive references with functional responsibilities. Generalized conflict rules across all affiliated businesses.
- Updated every affected cross-reference, source qualification and publication instruction, including tracked agent files, research CSV and prototype source.
- Removed names from the prototype footer, About page, preview dialog, concierge response and data narrative. Retained only the factual HOUSE of FIRE director association in the gallery listing.
- Project dates, historical numbers, budgets, fee proposals, catalog counts, source dates and production review gates are unchanged. Ignored private records remain intact.

### Verification and published anonymous version

| Check | Result |
|---|---|
| Website source pushed and deployed | `0971c4c9a612885d9e0e87ee40d024a81c922d76` on `main` |
| GitHub Actions | [Run 39634101165](https://github.com/Suede0619/sw-arts-website/actions/runs/39634101165), all nine browser tests and deployment succeeded |
| Pages deployment | `7231224646`, success at the website address above |
| Local editorial audit | 74 public text files and all tracked binary assets checked. Only the permitted HOUSE of FIRE business association remains in the gallery research and website listing |
| Rendered prototype audit | All 64 implemented routes checked, plus preview dialog, concierge response and phone About/footer. No other participant names or browser errors |
| Live verification | Served HTML, script and catalog match the pushed source. Public Home, About, footer, dialog, concierge and phone views are anonymous. Only the HOUSE of FIRE listing retains the permitted business association |
| Documents, data and boundaries | Relative links and whitespace checks pass. Financial model/outputs and catalog facts/counts unchanged. Original ignored planning archive checksum unchanged. No parent-workspace files edited |

The current public files are anonymous. Older commits and tags remain historical records. Continue using the publication standard for every future edit, including agent instructions and technical handoffs.

## Repository boundaries and next work

The October 21 [founder compensation brief](planning/09-Founder-Compensation-and-Hiring-Scenarios.md) adds three anonymous alternatives: a lean paid pilot ($1,500/month gross per founder), an underwritten operation ($4,000), and service-led growth ($6,000). It itemizes revenue/cost assumptions, operating cash buffers, downside cases, example residual-cash sharing and role-specific hiring gates. The scenarios propose monthly operating levels. They establish no demand forecast, salary commitment or ownership agreement. They preserve zero direct-artist platform commission and remain separate from the unchanged legacy model. The growth example fails its single-milestone loss test without extra resilience. A positive base-case budget is not hiring approval. Check arithmetic, relative links and anonymous public wording for this document. No website or private records need changing.

ART is the independent public `taosarts` document repository. The prototype is a second repository at `ART/ArtSouthwest/ArtSouthwest-website/`, ignored by ART. Do not add it as a submodule or embedded repository. Work only inside ART for this task. Do not stage parent-workspace files or private records.

Next: review the prototype, record design revisions, resolve content/seller permissions and processing funding, establish operating capacity, and choose compatible commercial hosting before production. Anonymous planning is not proof of agreements, appointments or board authority. Recheck current facts when their use requires it. Do not repeat the entire research package unnecessarily.

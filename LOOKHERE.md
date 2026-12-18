# ArtSouthwest | Where to look

**December 18, 2026** · Changes from December 16 at 1:25 p.m. through December 18 at 1:25 p.m. Mountain Time, plus the fixes from this review.

[Open the practice site](https://artsouthwest-mvp1-rehearsal.onrender.com/) · [Open artsouthwest.com](https://artsouthwest.com/) · [Personas](#journeys-by-persona) · [What changed](#what-changed) · [Page directory](#page-directory) · [Every listing](#every-listing) · [Test results](#test-results)

**Five defects fixed and released.** The most important check is to save one route by hand and another with Spark, then reopen both after a refresh. [See the fixes](#fixes-from-this-review) and [remaining limits](#what-still-needs-attention).

Use **practice** for editing, account and payment tests. Use **production** to see what a visitor sees. The two sites keep separate records. Production forms can reach real people. The practice artist site uses test payments and has outgoing artist email disabled. Use an existing test artist session if a new email link is unavailable.

## Afternoon check

Both sites now list **52 dates, 46 in Taos and six in Santa Fe**. [Club Kid](https://artsouthwest.com/taos/whats-on/7f36d724-33e1-43fd-a255-c9537787c158) and [Bitter Christmas](https://artsouthwest.com/taos/whats-on/abd704e2-c0a8-4178-a0be-96c348ce473a) gained December 30 showtimes. [Mindful Moves](https://artsouthwest.com/taos/whats-on/cc4103d4-82bc-40ce-b12e-c5686bc40c23) and [Behemoth!](https://artsouthwest.com/taos/whats-on/b22301ab-83db-4994-b61d-621e6d1a90e5) gained December 31 dates. Confirm the December 19, 22, 24 and 26 classes with the [organizer](https://tcataos.org/events/classes-mindful-moves-2/) before planning around them. Those four earlier dates disappeared from the venue calendar.

**Production sign-in remains off.** The production identity service is ready for sender setup. The [access instructions](ArtSouthwest/ACCESS-NEEDED.md#patron-launch-controls) cover Render permissions, sender approval and project keys.

## A weekend in six steps

Start with a weekend in Taos. Stay in the same browser. Each step builds on the previous one.

1. Open [What’s On](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on), choose a date and bookmark a performance. Check that the photo, venue, times and price make the decision easy.
2. Bookmark [HOUSE of FIRE](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/galleries/house-of-fire), [Harwood Museum of Art](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/experiences/harwood-museum-of-art) and [Juliette](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/food/juliette). The bookmark count should follow you across pages.
3. Open [Saved](https://artsouthwest-mvp1-rehearsal.onrender.com/saved#saved). Name a route, set the visit date and add the stops. Drag the museum to the top, change a duration and reload. **The order and visit lengths should stay the same.**
4. Open [Spark](https://artsouthwest-mvp1-rehearsal.onrender.com/routes). Try Taos Plaza, December 19, 2026, 10 a.m., eight hours, driving, Art & Artists and Experiences. Leave Dining unchecked and type “Make sure I get to eat lunch.” Save the result under a different name. For a later review, choose a future date. Opening hours and results can change.
5. Open [My Routes](https://artsouthwest-mvp1-rehearsal.onrender.com/saved#routes). Find both routes by visit date. Compare their source labels. Open each map and match the pin numbers to the photos and stop numbers. Open Share and read the preview before choosing a destination.
6. Visit [Discover](https://artsouthwest-mvp1-rehearsal.onrender.com/discover?tab=galleries). Pass a card, find it in Passed, put it back and save it. Check [Saved](https://artsouthwest-mvp1-rehearsal.onrender.com/saved#saved) again. The bookmark should appear without changing either route.

## How the site fits together

**The catalog answers “What’s here?”** Browse by city and category. Every city uses the same order across the main menu, Saved filters, Discover and Spark interests. Art & Artists contains two views, Works and Artists. A dated performance has its own bookmark even when another showing uses the same image.

**Saved answers “What do I want to keep?”** Bookmarks are the shortlist. Adding the first stop saves a manual route. Removing a stop leaves the original bookmark in place. Select a category again to return to the complete shortlist.

**Spark answers “What fits?”** It uses a smaller set of mapped public places with visit windows, the selected date, travel mode, start and eligible calendar entries. It checks travel and waiting time before proposing up to eight stops. Known meal requests work in catalog mode. Free text has limits. New venues need usable hours and coordinates before Spark can schedule them. A public artist profile never implies access to a private studio.

**Reading a map.** The current street view uses OpenStreetMap tiles. Pins follow the stop numbers. A connecting line shows sequence only. Open Google Maps to follow the streets. Long routes can have several links with a stop in common. An artwork without a public address stays in the list and has no pin.

**My Routes answers “What did we decide?”** Manual and Spark routes share a chronological list, photo layout, maps and sharing controls. Return to Saved to edit a manual day. Open a generated day in Spark and choose Update route to keep one copy. Share sends a snapshot. Later edits do not change a message someone already received.

**My Collection answers “What do I own?”** Saved art is a bookmark. Collection records belong to an account. A collector decides which works to share. The staff Patrons view shows totals and intentionally shared artwork. Private route details, notes, preferences and offer messages stay out of that view.

| Planning choice | Manual in Saved | Spark |
|---|---|---|
| Who chooses the stops? | The visitor selects each bookmark and order. | Spark uses the city, time, interests and request to suggest a sequence. |
| What does the time mean? | Visit lengths only. Change them individually. Check opening hours and travel separately. | Visit lengths, estimated travel, waiting and opening windows. Time available is a ceiling. |
| How long is a visit? | Dining, galleries, art, artist and lodging stops start at one hour. Museums and experiences start at two. An event uses its published length or two hours. | The schedule uses the venue or event’s own duration. Check opening times before leaving. |
| How do I get around? | Map the public addresses in the order chosen. | Choose walking or driving. Use a landmark or allow location access. |
| What can I share? | A preview with dates, photos, stops and public links. | The same preview. The request text and private GPS starting point stay out of it. |

## Journeys by persona

These are review scenarios. They describe what a visitor should be able to do. They do not measure how customers actually behave.

| Who | Where to start and what to do | What a good result looks like |
|---|---|---|
| First-time guest | [Taos](https://artsouthwest-mvp1-rehearsal.onrender.com/taos) → [Galleries](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/galleries) → [Saved](https://artsouthwest-mvp1-rehearsal.onrender.com/saved#saved). Bookmark a gallery and return after closing the tab. | The browser remembers the selection. The guest can start a route without creating an account. Clearing site data removes local saves. |
| Weekend planner | [Taos calendar](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on) → [Dining](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/food) → [Saved](https://artsouthwest-mvp1-rehearsal.onrender.com/saved#saved) → [My Routes](https://artsouthwest-mvp1-rehearsal.onrender.com/saved#routes). Anchor the day to a performance, then add lunch and a museum. | The time and venue stay attached to the event. The planner can reorder the day and share it with a companion. |
| Visitor already in town | [Santa Fe Discover](https://artsouthwest-mvp1-rehearsal.onrender.com/discover?city=santa-fe&tab=experiences) → [Santa Fe Spark](https://artsouthwest-mvp1-rehearsal.onrender.com/routes?city=santa-fe). Choose a two-hour walk from the Plaza. | The route stays in Santa Fe. The visitor can swap a stop, rebuild and open directions. |
| Local looking for tonight | [Swipe What’s On](https://artsouthwest-mvp1-rehearsal.onrender.com/discover?tab=events) → [full calendar](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on). Filter by date, check admission and put back a passed card. | One-time programs are easy to distinguish from long exhibitions. The visitor can save the right performance. |
| Returning art buyer | [Artists](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/artists) → an artist → an artwork → [Saved](https://artsouthwest-mvp1-rehearsal.onrender.com/saved#saved). Check the medium, dimensions, price and purchase action. | The artist link returns to the profile. The inquiry form asks for consent. An inquiry reserves nothing and takes no payment. |
| Collector or potential reseller | [Account](https://artsouthwest-mvp1-rehearsal.onrender.com/saved#account) → [My Collection](https://artsouthwest-mvp1-rehearsal.onrender.com/saved#collection). Add an owned work, leave a note, share just that work, then inspect Other collectors, Offers and Purchases. | A second account sees only shared information. The purchase source and private note remain private. Offers and payments are test features. |
| Returning visitor on another device | [Practice Account](https://artsouthwest-mvp1-rehearsal.onrender.com/saved#account) → sign in → import device saves if offered → change a preference → sign out. | Account choices follow the signed-in visitor. A different visitor cannot see the prior person’s preferences. Test this on practice. Production currently saves to the device. |
| Artist or gallery-represented seller | [Invitation](https://mvp1-artist.artsouthwest.com/?campaign=taos-artists) → [application](https://mvp1-artist.artsouthwest.com/apply?campaign=taos-artists) → [dashboard](https://mvp1-artist.artsouthwest.com/apply?manage=1). Follow the portrait, biography, artwork, credit and permission steps. | A draft can resume. Submission produces a reference. Approval, seller agreement, payout setup and publication are distinct steps in the payment pilot. |
| Event organizer | [Submit an event](https://artsouthwest-mvp1-rehearsal.onrender.com/submit-event) → [Editorial](https://mvp1-curator.artsouthwest.com/review?section=editorial) → [What’s On](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on). Use a permitted image and include price, place and time. | The organizer receives a submission reference. Only staff can see the pending photo and contact email. Approval makes the listing public. Withdrawal removes it. |
| Curator and support staff | [Submissions](https://mvp1-curator.artsouthwest.com/review) → Open → private previews → [Call requests](https://mvp1-curator.artsouthwest.com/review?section=callbacks) → [Email queue](https://mvp1-curator.artsouthwest.com/review?section=mail). | The portrait helps identify the correct revision. Preview links stay private. Check the queue before retrying a delivery. |
| Calendar editor | [Editorial](https://mvp1-curator.artsouthwest.com/review?section=editorial) → source status → filter upcoming items → preview → [public calendar](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on). | The editor can distinguish a failed source from a successful check with no events. An outage leaves previously imported events intact. |
| Publisher or sponsor | [Weekly](https://artsouthwest-mvp1-rehearsal.onrender.com/weekly) → [Advertising](https://artsouthwest-mvp1-rehearsal.onrender.com/advertise) → [Editorial](https://mvp1-curator.artsouthwest.com/review?section=editorial). Review Weekly roundup and Sponsorship in the desk. | Empty and closed states explain availability. No campaign, booking or sponsor payment is required for this review. |

Read the [Spark specification and ten naming alternatives](ArtSouthwest/website-spec/16-SPARK-AND-ROUTES.md) for the detailed route and voice design. The [outreach personas](ArtSouthwest/outreach/01-Personas-and-Decision-Roles.md) cover people the organization contacts, a separate audience.


## What changed

### December 16 · artists, sales and review

- **Application and profile.** The invitation points to the listing terms at upload. The artist supplies three to five works. Each work records the disclosure version, seller and required permissions. Portraits lost the extra caption and credit fields. Artwork still requires the relevant credit and rights. The full portrait sits beside a biography headed by the artist’s name. When the name starts the opening sentence, the heading can supply it. The saved text stays intact. On phones, the biography follows the portrait.
- **Artwork and inquiries.** The title, linked artist, medium, dimensions, price and action sit beside the work. Breadcrumbs lead back to the city’s art catalog and the artist. A direct, available work needs a matching seller agreement, eligible price and payout-ready Stripe setup for practice checkout. Eligible practice works show **Acquire this work**. Other available works can offer **Inquire about this work**. Production supports inquiries only. Upload age has no part in that choice. Call requests go to staff.
- **Seller pilot.** The team tested six fictional submissions with three works each, three artists per city. Separate tests exercised a reservation, payment, private receipt and removal of sold inventory. The current test flow uses a 20% commission on the artwork price, records processing fees separately and includes collected tax in the test artist credit. Grouped off-site commissions use one payment. See the [test amounts and open decisions](ArtSouthwest/website-spec/14-STOREFRONT-AND-STRIPE.md#money-and-cart-choices).
- **Listing terms.** The upload states that the 20% applies while listed, including direct and participating gallery sales. A represented work needs an agreed split. Reporting a sale removes the listing immediately. An unsold delisting request starts the 90-day period on receipt. Automated seller actions are a practice feature. Staff handle production requests. [Artist intake terms](ArtSouthwest/website-spec/12-ARTIST-INVITATION-AND-INTAKE.md#commission-and-rollout)
- **Staff and shared design.** The sun and wordmark, browser icons and square controls align across the catalog and portals. Submission rows gained portraits. Review, navigation and preview actions use compact buttons with hover, pressed, current and keyboard focus states.

### December 17 · browsing and dashboards

- The artist’s name appears above Reference and Status. The practice dashboard separates each sale and payout entry and groups unpaid commissions. The team removed the confusing withdrawal sentence. Eligibility rules stayed in place.
- Button text uses regular weight. Removing one pixel above and below each label brought standard artist and curator buttons to 34 px. Dashboard instructions and notices sit 12 px from their actions.
- Venue breadcrumbs show the city and category. A red area label leads into the 48 px title beside the photograph. Repeated opening names were removed where appropriate. The red address divider is 48 px wide and 2 px thick.
- **Practice rotation** changes gallery spotlights at midnight, 6 a.m., noon and 6 p.m. Mountain Time. The four venue directories change order at midnight. Roster changes preserve turns, new listings join the rotation and withdrawn listings leave on the next page load. Open pages stay still. **Production** changes its gallery feature daily and retains editorial list order. Experiences, Dining and Lodging have no spotlight.
- Patron pages picked up the same header and footer as the catalog. Practice sign-in email branding changed to **ArtSouthwest**. The sender stayed the same. On December 18 the six category tabs above the swipe cards took the place of the earlier bottom navigation.

### December 18 · planning, events and accounts

- **My ArtSouthwest** groups Overview, Saved, My Routes, My Collection and Account. A signed-in visitor can sign out directly. Artist Studio and the Stripe test controls left the patron navigation. Artist, patron and staff pages share a responsive frame up to 1,600 px. Wider forms and queues stack on phones.
- **Discover** moved the six categories above the cards. Cards show details once, group city and decision controls, and offer View Calendar. Pass and Save have equal height. The darker action signals the likely next step. The footer groups four links in two columns and reads “A local guide to art, artists and the places they call home.”
- **Routes** replaced the old itinerary wording and URLs. Existing links still open the relevant page. The shared list uses dates, source labels, left-hand photos, prominent titles, quieter addresses and consistent actions. The share sheet can attach a public image on supported devices. Email, text and clipboard options use formatted text and public links.
- **Spark** replaced the old three-stop limit and early finish with a schedule of up to eight stops. The old notes field relied on an optional model that was offline. The current scheduler recognizes meal requests in catalog mode. It can still leave time open if no suitable stop fits. The old voice dialog was removed. Version 3 is the proposed point for opt-in voice after reliable text edits, interruption handling, privacy checks and cost controls.
- **Calendar and admin.** Staff cleared 17 earlier imports in practice and 15 in production. Trusted imports with the required fields can publish directly. Organizer uploads need staff approval. Staff gained source diagnostics, calendar filters, photo review, publication and withdrawal controls, and a Patrons section for aggregate activity. [Source report and review instructions](ArtSouthwest/EVENT-SOURCES.md)
- **Hosting.** The practice catalog, artist portal and curator desk share one Render service. When it returned 502 with no running instance, redeploying the same revision restored access. This recurred at the start of this review. Production stayed available. The free hosting configuration remains a reliability risk.

### Fixes from this review

| What failed | What changed | How to check |
|---|---|---|
| A five-stop route appeared to save in the older planner but vanished on reload. | The older planner now reloads routes with up to eight stops. | [Older planner](https://artsouthwest-mvp1-rehearsal.onrender.com/routes?classic=1) → Full day → save → refresh → open → remove. |
| Manual map pins treated stop 1 as an extra starting point. | Map numbers use the original stop positions, even when an intermediate stop has no address. | Add Harwood and Juliette. The pins should read 1 and 2. |
| A saved Spark route could lose its starting landmark. | The map recognizes full public landmark names while excluding a private GPS origin. | Start at Fechin House, save, reload and check the Google Maps origin. |
| Signing back in could leave “Signed out” above the page. | A successful sign-in clears the previous notice before loading the new account. | Sign out and back in on the practice account screen. Verify the identity and message agree. |
| A sold work on the practice desk had a preview link that returned 404. | The desk uses current sales and completed delistings when deciding which previews to show. | Open a published submission. Compare sold and available works. Only eligible works should have active previews. |

## Page directory

[Catalog](#catalog) · [Account and routes](#account-and-routes) · [Discover](#discover) · [Calendar and publishing](#calendar-and-publishing) · [Artists](#artists) · [Staff](#staff) · [Detailed listing index](#every-listing)

The catalog, artist portal and curator desk use separate addresses. Start in the same column for each part of a test. A sign-in on one service does not grant access to another.

### Catalog

For a quick visual comparison, open [HOUSE of FIRE](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/galleries/house-of-fire), [San Francisco de Asís Mission Church](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/experiences/san-francisco-de-asis-mission-church), [SUCHNESS](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/food/suchness) and [Hotel Willa](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/lodging/hotel-willa). Check the area label, title, first paragraph and address rule in each category.

| Page | Practice | Production | What to check |
|---|---|---|---|
| Home | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/) | [Production](https://artsouthwest.com/) | Header, city menu, Saved count, route button and footer. |
| Taos | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos) | [Production](https://artsouthwest.com/taos) | City selection and the path back from a listing. |
| Santa Fe | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe) | [Production](https://artsouthwest.com/santa-fe) | Switch cities and check the category links. |
| Our Purpose | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/about) | [Production](https://artsouthwest.com/about) | Story, navigation and footer. |
| Photo Credits | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/photo-credits) | [Production](https://artsouthwest.com/photo-credits) | Search by venue, clear the search and check the image credit. |

#### Taos

| Page | Practice | Production | What to check |
|---|---|---|---|
| Art & Artists · Works | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/art) | [Production](https://artsouthwest.com/taos/art) | Switch to Artists. Open a work in practice. |
| Art & Artists · Artists | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/artists) | [Production](https://artsouthwest.com/taos/artists) | Compare portrait, biography and work links. |
| Galleries | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/galleries) | [Production](https://artsouthwest.com/taos/galleries) | Spotlight, directory, filters and map links. |
| Experiences | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/experiences) | [Production](https://artsouthwest.com/taos/experiences) | Check a museum, opening details and bookmark. |
| What’s On | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on) | [Production](https://artsouthwest.com/taos/whats-on) | Check a date range, admission and venue. |
| Dining | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/food) | [Production](https://artsouthwest.com/taos/food) | Check neighborhood, address, phone and directions. |
| Lodging | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/lodging) | [Production](https://artsouthwest.com/taos/lodging) | Inspect the photo and contact details on a phone. |

#### Santa Fe

| Page | Practice | Production | What to check |
|---|---|---|---|
| Art & Artists · Works | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/art) | [Production](https://artsouthwest.com/santa-fe/art) | Switch to Artists. Open a work in practice. |
| Art & Artists · Artists | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/artists) | [Production](https://artsouthwest.com/santa-fe/artists) | Compare portrait, biography and work links. |
| Galleries | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/galleries) | [Production](https://artsouthwest.com/santa-fe/galleries) | Spotlight, directory, filters and map links. |
| Experiences | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/experiences) | [Production](https://artsouthwest.com/santa-fe/experiences) | Check a museum, opening details and bookmark. |
| What’s On | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/whats-on) | [Production](https://artsouthwest.com/santa-fe/whats-on) | Check a date range, admission and venue. |
| Dining | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/food) | [Production](https://artsouthwest.com/santa-fe/food) | Check neighborhood, address, phone and directions. |
| Lodging | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/lodging) | [Production](https://artsouthwest.com/santa-fe/lodging) | Inspect the photo and contact details on a phone. |

### Account and routes

| Page | Practice | Production | What to check |
|---|---|---|---|
| My ArtSouthwest | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/saved) | [Production](https://artsouthwest.com/saved) | Overview, counts, recent activity and nearby events. |
| Saved | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/saved#saved) | [Production](https://artsouthwest.com/saved#saved) | Filter, create or edit a manual route, reorder stops and change times. |
| My Routes | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/saved#routes) | [Production](https://artsouthwest.com/saved#routes) | Compare dates, source, map, directions, sharing and editing. |
| My Collection | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/saved#collection) | [Production](https://artsouthwest.com/saved#collection) | Private artwork, visibility, other collectors, offers and purchases. |
| Account | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/saved#account) | [Production](https://artsouthwest.com/saved#account) | Check device storage and sign-in availability. |
| Spark in Taos | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/routes?city=taos) | [Production](https://artsouthwest.com/routes?city=taos) | Test the lunch request with two interests. |
| Spark in Santa Fe | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/routes?city=santa-fe) | [Production](https://artsouthwest.com/routes?city=santa-fe) | Choose walking, a short visit and a different starting point. |
| Spark entry | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/routes) | [Production](https://artsouthwest.com/routes) | Check the default city and selected date. |

The collection views and route sharing open inside the account. Choose a route, then **Share** to review the preview. Leave the mail or messaging app without sending. For a private test, use two separate browser profiles and share only a test work.

### Discover

[Open Discover in practice](https://artsouthwest-mvp1-rehearsal.onrender.com/discover) · [Open Discover in production](https://artsouthwest.com/discover)

Each link opens the corresponding swipe deck. Try the buttons and a swipe. Switch cities, restore a passed card and check the Saved count. On What’s On, select a day and follow View Calendar.

| Category | Practice Taos | Live Taos | Practice Santa Fe | Live Santa Fe |
|---|---|---|---|---|
| Art & Artists | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/discover?city=taos&tab=art) | [Production](https://artsouthwest.com/discover?city=taos&tab=art) | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/discover?city=santa-fe&tab=art) | [Production](https://artsouthwest.com/discover?city=santa-fe&tab=art) |
| Galleries | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/discover?city=taos&tab=galleries) | [Production](https://artsouthwest.com/discover?city=taos&tab=galleries) | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/discover?city=santa-fe&tab=galleries) | [Production](https://artsouthwest.com/discover?city=santa-fe&tab=galleries) |
| Experiences | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/discover?city=taos&tab=experiences) | [Production](https://artsouthwest.com/discover?city=taos&tab=experiences) | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/discover?city=santa-fe&tab=experiences) | [Production](https://artsouthwest.com/discover?city=santa-fe&tab=experiences) |
| What’s On | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/discover?city=taos&tab=events) | [Production](https://artsouthwest.com/discover?city=taos&tab=events) | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/discover?city=santa-fe&tab=events) | [Production](https://artsouthwest.com/discover?city=santa-fe&tab=events) |
| Dining | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/discover?city=taos&tab=food) | [Production](https://artsouthwest.com/discover?city=taos&tab=food) | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/discover?city=santa-fe&tab=food) | [Production](https://artsouthwest.com/discover?city=santa-fe&tab=food) |
| Lodging | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/discover?city=taos&tab=lodging) | [Production](https://artsouthwest.com/discover?city=taos&tab=lodging) | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/discover?city=santa-fe&tab=lodging) | [Production](https://artsouthwest.com/discover?city=santa-fe&tab=lodging) |

### Calendar and publishing

| Page | Practice | Production | What to check |
|---|---|---|---|
| Submit an event | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/submit-event) | [Production](https://artsouthwest.com/submit-event) | Check the upload, permission and contact fields. |
| Santa Fe submission | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/submit-event?city=santa-fe) | [Production](https://artsouthwest.com/submit-event?city=santa-fe) | Check the selected city and image preview. |
| Weekly roundup | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/weekly) | [Production](https://artsouthwest.com/weekly) | Check the pre-publication message. |
| Advertising | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/advertise) | [Production](https://artsouthwest.com/advertise) | Check current availability. |
| Sponsorship status | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/advertise/status) | [Production](https://artsouthwest.com/advertise/status) | Check the response without a private sponsorship link. |

Each morning at 5 a.m. Mountain Time, the importer checks five calendars. Harwood supplied 14 programs and four exhibitions. Taos Center for the Arts supplied 24 listings. SITE Santa Fe and the Georgia O’Keeffe Museum supplied three each. The [event source report](ArtSouthwest/EVENT-SOURCES.md) links to each calendar and explains how to correct an entry. Taos News is outside the current import list.

A complete trusted import can go straight to the calendar. A public upload waits for a staff decision. Review the image credit and permission, title, description, venue, date, time and admission. After approval, check the public entry, Discover and Saved. The contact email stays private.

### Artists

| Page | Practice | Production | What to check |
|---|---|---|---|
| Artist home | [Practice](https://mvp1-artist.artsouthwest.com/) | [Production](https://artist.artsouthwest.com/) | Read the offer and review the two ways to begin. |
| Taos invitation | [Practice](https://mvp1-artist.artsouthwest.com/?campaign=taos-artists) | [Production](https://artist.artsouthwest.com/?campaign=taos-artists) | Check campaign wording, terms and call option. |
| Start an application | [Practice](https://mvp1-artist.artsouthwest.com/apply?campaign=taos-artists) | [Production](https://artist.artsouthwest.com/apply?campaign=taos-artists) | Check the portrait, biography, work uploads and permission steps. |
| Manage submission | [Practice](https://mvp1-artist.artsouthwest.com/apply?manage=1) | [Production](https://artist.artsouthwest.com/apply?manage=1) | After authentication, check the artist name, reference, status and available actions. |
| Recover access | [Practice](https://mvp1-artist.artsouthwest.com/resume?recover=1) | [Production](https://artist.artsouthwest.com/resume?recover=1) | Review the recovery form. Do not request a live email during a walkthrough. |
| Request a call | [Practice](https://mvp1-artist.artsouthwest.com/callback) | [Production](https://artist.artsouthwest.com/callback) | Check required fields and consent. |
| Privacy | [Practice](https://mvp1-artist.artsouthwest.com/privacy) | [Production](https://artist.artsouthwest.com/privacy) | Review how the intake uses contact and artwork information. |

Artist dashboards, private receipts and return links require a session or a one-time link. In a practice seller account, inspect the agreement, artwork status, sold and unsold actions, then the separate sales and payout entries. Stop before starting a payment or submitting a change.

### Staff

| Page | Practice | Production | What to check |
|---|---|---|---|
| Submissions | [Practice](https://mvp1-curator.artsouthwest.com/review) | [Production](https://curator.artsouthwest.com/review) | Find an application and open the relevant revision. |
| Call requests | [Practice](https://mvp1-curator.artsouthwest.com/review?section=callbacks) | [Production](https://curator.artsouthwest.com/review?section=callbacks) | Check requests, consent and follow-up controls. |
| Email queue | [Practice](https://mvp1-curator.artsouthwest.com/review?section=mail) | [Production](https://curator.artsouthwest.com/review?section=mail) | Inspect delivery status and retry options. |
| Editorial | [Practice](https://mvp1-curator.artsouthwest.com/review?section=editorial) | [Production](https://curator.artsouthwest.com/review?section=editorial) | Check calendar sources, filters, event photos, Weekly roundup and Sponsorship. |
| Patrons | [Practice](https://mvp1-curator.artsouthwest.com/review?section=patrons) | [Production](https://curator.artsouthwest.com/review?section=patrons) | Review totals, shared art and links back to Saved and Account. |

Sign in to the appropriate desk. Reopen the section link if sign-in returns to Submissions. In practice, use **Open** on an eligible submission to reach the artist, artwork and grid previews. These private links stay inside the desk. For calendar review, inspect the last source check and one photo before considering any edit. Sign out, then use Back to check that staff data is protected.

### Older bookmarks

| Page | Practice | Production | What to check |
|---|---|---|---|
| Previous planner | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/plan) | [Production](https://artsouthwest.com/plan) | Should lead to Spark. |
| Previous route list | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/saved#itineraries) | [Production](https://artsouthwest.com/saved#itineraries) | Should select My Routes. |
| Previous Lineup tab | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/discover?tab=lineup) | [Production](https://artsouthwest.com/discover?tab=lineup) | Should show What’s On. |
| Classic planner | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/routes?classic=1) | [Production](https://artsouthwest.com/routes?classic=1) | Reopen a saved full day. |
| Classic saved items | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/saved?classic=1) | [Production](https://artsouthwest.com/saved?classic=1) | Check older device saves in the original browser. |

## Test results

Before the four additional showtimes, the full browser scans covered **220 practice pages and 210 production pages**. Each scan included the same 136 venue pages, 48 calendar listings and 26 entry, directory and support pages. Practice also had three artist profiles and seven available works. The production art views had no listings during this review. The account, route, swipe, artist and staff workflows had separate interactive checks.

| Automated checks | Practice | Production |
|---|---|---|
| Catalog browser tests | 57 passed | 42 passed |
| Server and application tests | 62 passed | 45 passed |
| Artist and curator browser tests | 9 passed | 7 passed |
| Total per configuration | **128 passed** | **94 passed** |

The 222 results count both configurations. Several scenarios run in both. They include regression tests for the failures above.

### What the browser checks covered

- **Catalog.** Opened the listed pages, decoded visible images, checked headings and breadcrumbs and measured overflow at 320, 390, 768 and 1,440 px. Checked title and address divider styles on venue pages. Filtered and cleared each directory. Checked calendar date ranges, credits search, missing listings and event forms.
- **Calendar.** Opened 42 Taos and six Santa Fe listings per site. All 48 had images and admission details. Matched the two databases by city, title, venue, date and start time. Repeated performances can share a poster. There were 27 distinct images. Two classes use the presenting museum’s photo.
- **Patrons.** Checked 13 screens at six widths from 320 to 1,600 px. Tested both cities and all six swipe categories, pass and restore, bookmarks, dragging, keyboard ordering, changing durations, reloading, sharing options and updating a saved route without duplicating it. The manual map showed Harwood as 1 and Juliette as 2. A saved Spark map retained the Fechin House start.
- **Spark.** The December 19 driving test used the request “finish filling the 8 hours and make sure I get to eat lunch.” The result ran from 10 a.m. to 6 p.m. It included Taos Plaza, Parsons Gallery of the West, La Cueva Café from 11:36 a.m. to 12:36 p.m., the Fechin House, Harwood Museum and R.C. Gorman Navajo Gallery. Each stop had a photo. This was a scheduling test. Confirm actual opening hours with venues.
- **Artists and staff.** Checked the invitation, application and dashboard entry screens and the signed-in desk at 320, 390, 768, 1,024, 1,440 and 1,760 px. The content frame reached 1,600 px on wide screens. Checked submission detail, calls, mail, calendar photo, roundup, sponsorship and patron reporting. All 34 available practice previews from six submissions loaded for staff at 320 and 1,200 px. All 34 denied signed-out requests. The public catalog rejected staff data requests.
- **Isolated tests.** Used test records to check application recovery and uploads, approval, sales and delisting, event submission through withdrawal, sign-in code retry, account sync, private notes, sharing and offers. Simulated identity, payment and provider responses where needed. The review left real customer and editor records alone.
- **Retests.** Two practice photos failed to decode on one pass. One production bookmark missed a five-second assertion. Both pages and both bookmarks passed three more times per site in fresh browser sessions. The final full scans recorded zero page errors. The earlier planner, route list and Lineup links also opened the intended screens on both sites. The cause of the intermittent delays remains unconfirmed.

### Afternoon retest

Both sites passed checks of all 52 public event pages, associated image files, prices and save controls. In WebKit with an iPhone 15 profile and Chromium with a Pixel 7 profile, the four new listings stayed in Saved after reloading. The mobile checks also covered swipe decisions, manual route edits, map pins and the share preview. The two configurations each passed 16 scheduling, account and staff privacy tests. The Maps Embed test used a simulated frame.

### What still needs attention

| Area | Current limit | Next check |
|---|---|---|
| Practice uptime | [Render resolved the incident](https://status.render.com/incidents/lylmjyylqr15). A fresh instance started without a redeploy. | [Free hosting](https://render.com/docs/free) still pauses after 15 idle minutes. Check it ahead of a demonstration. |
| Patron sign-in | The new production identity service accepts an anonymous session check. Render refused the session-secret write. | [Grant the required permission](ArtSouthwest/ACCESS-NEEDED.md#give-the-release-operator-access-to-save-the-session-secret), approve a sender and verify login on two devices. |
| Spark and maps | Both sites use the catalog scheduler and street previews with numbered pins. Open in Google Maps provides directions. Generative ranking and Google Maps Embed are unconfigured. | Test each provider with its own project key and limits. Keep the catalog fallback. Voice remains a later proposal. |
| Imported events | Both hosted readers still get HTTP 403 from Taos Center for the Arts. A separate local check covered the 24 current showtimes. | Recheck the four missing classes after a day. Confirm third-party photo permissions. [Source report](ArtSouthwest/EVENT-SOURCES.md) |
| Sales and delivery | The SMTP server accepted authentication. No test message went out. Collector payments and automated seller tools remain in testing. | Confirm test inboxes before checking delivery. Live payments need seller and financial approval. |
| Devices | The browser checks used desktop and mobile emulation. | Check a physical iPhone and Android phone for camera upload, touch gestures, native sharing, location prompts and navigation app handoff. |

### Release record

| Site | Catalog revision | Portal and service revision | Deployment |
|---|---|---|---|
| Practice | [cbef019](https://github.com/Suede0619/sw-arts-website/commit/cbef019237c83832783d0d317a85c98872c78b6f) | [fb591ff](https://github.com/Suede0619/asw_artist_webform/commit/fb591ffa1ae0b9f49b1c444e1759784712863aab) then [a06b204](https://github.com/Suede0619/asw_artist_webform/commit/a06b2049573a18eb7c5cba751de676899c77ec06) | [Practice release](https://dashboard.render.com/web/srv-dcb0lnbrjlhs73bimbd0/deploys/dep-dcipkd6k1f9s73bqu12g) |
| Production | [9ca6cd0](https://github.com/Suede0619/sw-arts-website/commit/9ca6cd043ac2040c282e3924215b4c254cb7f5b6) | [cb3a621](https://github.com/Suede0619/asw_artist_webform/commit/cb3a6212940348e624c3549aabff276c23263dfd) | [Production release](https://dashboard.render.com/web/srv-dc3sb8rl550s73ff5fq0/deploys/dep-dcipjhafngtc73efnpvg) |

The [production catalog checks](https://github.com/Suede0619/sw-arts-website/actions/runs/50383216010) and [service build](https://github.com/Suede0619/asw_artist_webform/actions/runs/50383666045) passed. Repository and deployment details may require team access. The [project handoff](ArtSouthwest/SESSION_STATE.md) records the earlier releases.

## Every listing

This is the December 18 snapshot. Expand a group to compare pages. The two sites assign different IDs to calendar listings. Each row links to the same performance or exhibition on both sites. Older entries may leave the upcoming calendar as dates pass. A withdrawn or sold listing may no longer open.

[Practice art](#practice-art) · [Taos listings](#taos-listings) · [Santa Fe listings](#santa-fe-listings) · [Back to the page directory](#page-directory)

### Practice art

| Test profile | Profile and works |
|---|---|
| Santa Fe test artist | [Artist](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/artists/artist-c11ffacb-6048-4c1d-aa8a-7e47e9ad8678) · [Fictional Landscape 3](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/artists/artist-c11ffacb-6048-4c1d-aa8a-7e47e9ad8678/02d3bbfa-62d6-49e9-8a86-ef3832b8645b) · [Fictional Landscape 1](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/artists/artist-c11ffacb-6048-4c1d-aa8a-7e47e9ad8678/eafc5b66-3860-48ca-8274-566a02d3b04b) · [Fictional Landscape 2](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/artists/artist-c11ffacb-6048-4c1d-aa8a-7e47e9ad8678/ff843681-1e71-40cc-9a5e-95e9321f219e) |
| Inés Naverra | [Artist](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/artists/artist-2a9e35ef-8555-46bc-88a8-05e8705f0ff0) · [Before the Smell of Rain](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/artists/artist-2a9e35ef-8555-46bc-88a8-05e8705f0ff0/7c3aad28-b215-436d-96c5-d9a97f0be644) |
| Taos test profile | [Artist](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/artists/artist-4bcd9517-d02d-4f03-a76f-51bc22c4e7c7) · [Artwork1](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/artists/artist-4bcd9517-d02d-4f03-a76f-51bc22c4e7c7/2114a52b-ded0-4092-bf03-b87a74cb2978) · [Artwork2](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/artists/artist-4bcd9517-d02d-4f03-a76f-51bc22c4e7c7/6ff10f6c-6b3b-45a9-abce-b86cae31ea9d) · [Artwork 3](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/artists/artist-4bcd9517-d02d-4f03-a76f-51bc22c4e7c7/73b185f0-4792-4c85-831a-31f493c91af2) |

Open **Artwork 3** to review the inquiry path. It lets a buyer ask about availability and arrange a call. A work can appear in the catalog before it qualifies for online checkout. The review left the purchase rules unchanged.

### Taos listings

Dates and times use Mountain Time. Open a multi-day listing for daily hours and exceptions.

<details>
<summary>Galleries (15)</summary>

| Listing | Practice | Production |
|---|---|---|
| 203 Fine Art | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/galleries/203-fine-art) | [Production](https://artsouthwest.com/taos/galleries/203-fine-art) |
| Chimayo Trading Del Norte | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/galleries/chimayo-trading-del-norte) | [Production](https://artsouthwest.com/taos/galleries/chimayo-trading-del-norte) |
| David Anthony Fine Art | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/galleries/david-anthony-fine-art) | [Production](https://artsouthwest.com/taos/galleries/david-anthony-fine-art) |
| Ed Sandoval Gallery | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/galleries/ed-sandoval-gallery) | [Production](https://artsouthwest.com/taos/galleries/ed-sandoval-gallery) |
| HOUSE of FIRE | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/galleries/house-of-fire) | [Production](https://artsouthwest.com/taos/galleries/house-of-fire) |
| Inger Jirby Gallery | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/galleries/inger-jirby-gallery) | [Production](https://artsouthwest.com/taos/galleries/inger-jirby-gallery) |
| Lake Object | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/galleries/lake-object) | [Production](https://artsouthwest.com/taos/galleries/lake-object) |
| Michael Gorman Gallery | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/galleries/michael-gorman-gallery) | [Production](https://artsouthwest.com/taos/galleries/michael-gorman-gallery) |
| MoMo Taos | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/galleries/momo-taos) | [Production](https://artsouthwest.com/taos/galleries/momo-taos) |
| Parsons Gallery of the West | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/galleries/parsons-gallery-of-the-west) | [Production](https://artsouthwest.com/taos/galleries/parsons-gallery-of-the-west) |
| R.C. Gorman Navajo Gallery Taos | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/galleries/r-c-gorman-navajo-gallery-taos) | [Production](https://artsouthwest.com/taos/galleries/r-c-gorman-navajo-gallery-taos) |
| RB Ravens Gallery | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/galleries/rb-ravens-gallery) | [Production](https://artsouthwest.com/taos/galleries/rb-ravens-gallery) |
| Robert L. Parsons Fine Art | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/galleries/parsons-gallery-group) | [Production](https://artsouthwest.com/taos/galleries/parsons-gallery-group) |
| Untitled Fine Art | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/galleries/untitled-fine-art) | [Production](https://artsouthwest.com/taos/galleries/untitled-fine-art) |
| Wilder Nightingale Fine Art | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/galleries/wilder-nightingale) | [Production](https://artsouthwest.com/taos/galleries/wilder-nightingale) |

</details>

<details>
<summary>Experiences (16)</summary>

| Listing | Practice | Production |
|---|---|---|
| Arroyo Seco Village | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/experiences/arroyo-seco-village) | [Production](https://artsouthwest.com/taos/experiences/arroyo-seco-village) |
| Couse-Sharp Historic Site | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/experiences/couse-sharp-historic-site) | [Production](https://artsouthwest.com/taos/experiences/couse-sharp-historic-site) |
| D.H. Lawrence Ranch | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/experiences/dh-lawrence-ranch) | [Production](https://artsouthwest.com/taos/experiences/dh-lawrence-ranch) |
| Earthship Visitor Center | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/experiences/earthship-biotecture) | [Production](https://artsouthwest.com/taos/experiences/earthship-biotecture) |
| Harwood Museum of Art | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/experiences/harwood-museum-of-art) | [Production](https://artsouthwest.com/taos/experiences/harwood-museum-of-art) |
| John Dunn Bridge and Black Rock Hot Springs | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/experiences/john-dunn-bridge-black-rock-hot-springs) | [Production](https://artsouthwest.com/taos/experiences/john-dunn-bridge-black-rock-hot-springs) |
| Millicent Rogers Museum | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/experiences/millicent-rogers-museum) | [Production](https://artsouthwest.com/taos/experiences/millicent-rogers-museum) |
| NM River Adventures Racecourse half-day | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/experiences/nm-river-adventures-racecourse-half-day) | [Production](https://artsouthwest.com/taos/experiences/nm-river-adventures-racecourse-half-day) |
| Ojo Caliente day soaking | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/experiences/ojo-caliente-day-soaking) | [Production](https://artsouthwest.com/taos/experiences/ojo-caliente-day-soaking) |
| Rio Grande Gorge Bridge and West Rim Trail | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/experiences/rio-grande-gorge-overlook-and-west-rim-walk) | [Production](https://artsouthwest.com/taos/experiences/rio-grande-gorge-overlook-and-west-rim-walk) |
| San Francisco de Asís Mission Church | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/experiences/san-francisco-de-asis-mission-church) | [Production](https://artsouthwest.com/taos/experiences/san-francisco-de-asis-mission-church) |
| Taos Art Museum at Fechin House | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/experiences/taos-art-museum-at-fechin-house) | [Production](https://artsouthwest.com/taos/experiences/taos-art-museum-at-fechin-house) |
| Taos Center for the Arts | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/experiences/taos-center-for-the-arts) | [Production](https://artsouthwest.com/taos/experiences/taos-center-for-the-arts) |
| Taos Pueblo | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/experiences/taos-pueblo) | [Production](https://artsouthwest.com/taos/experiences/taos-pueblo) |
| Taos Ski Valley mountain day | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/experiences/taos-ski-valley-mountain-day) | [Production](https://artsouthwest.com/taos/experiences/taos-ski-valley-mountain-day) |
| Williams Lake Trail | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/experiences/williams-lake) | [Production](https://artsouthwest.com/taos/experiences/williams-lake) |

</details>

<details>
<summary>What’s On (46)</summary>

| Program, date and venue | Practice | Production |
|---|---|---|
| **Unearthing Futures / Desenterrando Futuros**<br>Jun 27, 2026 to Feb 28, 2027 · Harwood Museum of Art | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on/3b0875d5-c5f6-4e40-80f5-a6102bd87238) | [Production](https://artsouthwest.com/taos/whats-on/13af3bc6-6cee-4c34-97c7-f17e01160b8d) |
| **Taos Mountain Dance Academy: The Velveteen Rabbit**<br>Dec 18, 2026 · 6:00 pm · Taos Center for the Arts | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on/005ca6ef-4df3-4dc2-bbd5-4e1e236c9217) | [Production](https://artsouthwest.com/taos/whats-on/2e89cbb5-7850-46e5-b0da-f833f9048aa7) |
| **Classes: Mindful Moves** · Confirm with venue<br>Dec 19, 2026 · 8:45 am · Encore Gallery | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on/8e487edd-fc46-46f2-824e-e300e77ba153) | [Production](https://artsouthwest.com/taos/whats-on/ca70f9fd-dfa2-465c-8495-7f1ae95868cb) |
| **Taos Mountain Dance Academy: The Velveteen Rabbit**<br>Dec 19, 2026 · 1:00 pm · Taos Center for the Arts | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on/94355149-cec7-41cd-aff1-f680c29ee13b) | [Production](https://artsouthwest.com/taos/whats-on/2eaa48ed-d369-4534-b3ef-49e652e4ffeb) |
| **Taos Mountain Dance Academy: The Velveteen Rabbit**<br>Dec 19, 2026 · 6:00 pm · Taos Center for the Arts | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on/77cafd2a-dfcc-4840-bca0-273ae739db05) | [Production](https://artsouthwest.com/taos/whats-on/7407ac40-f997-4dba-9840-9923a292d36b) |
| **Movie: The Muppet Christmas Carol**<br>Dec 20, 2026 · 2:00 pm · TCA Theater | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on/afe0696e-0143-406e-b698-26493c0115b8) | [Production](https://artsouthwest.com/taos/whats-on/b8b880d4-29af-481a-9e6e-51117a73ed59) |
| **Movie: The Only Living Pickpocket in New York**<br>Dec 20, 2026 · 4:00 pm · TCA Theater | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on/4caf68e5-1578-47ad-a11f-9e59327d519f) | [Production](https://artsouthwest.com/taos/whats-on/cdcc6632-b899-49dd-9b49-4ab15bdf9c73) |
| **Movie: The Muppet Christmas Carol**<br>Dec 21, 2026 · 5:00 pm · TCA Theater | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on/2c1830bd-8e83-47c6-be7a-d379b7e5fa7d) | [Production](https://artsouthwest.com/taos/whats-on/c4ec06b3-7e98-42eb-b3ce-cf3dbeba1626) |
| **Movies on the Big Screen: Bitter Christmas**<br>Dec 21, 2026 · 7:00 pm · TCA Theater | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on/3380d92e-4efe-4521-bcc5-8d000826419a) | [Production](https://artsouthwest.com/taos/whats-on/04f8bfe2-aa87-4501-8163-a403ff16e434) |
| **Classes: Mindful Moves** · Confirm with venue<br>Dec 22, 2026 · 8:45 am · Encore Gallery | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on/02eb6f3e-057e-4ca0-810f-baada18ec1f4) | [Production](https://artsouthwest.com/taos/whats-on/7c68a334-283d-47de-ae2d-55831ebe8224) |
| **2026 Rita O’Connell’s Christmas Eve Eve Espectacular**<br>Dec 23, 2026 · 5:30 pm · TCA Theater | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on/c9a136d5-4b38-4dee-9b7a-0bbe4aebe9bd) | [Production](https://artsouthwest.com/taos/whats-on/63629e3f-9cef-46b5-8710-cacd034cee56) |
| **2026 Rita O’Connell’s Christmas Eve Eve Espectacular**<br>Dec 23, 2026 · 8:00 pm · TCA Theater | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on/3df587db-00f7-4d7e-88d3-863f05463243) | [Production](https://artsouthwest.com/taos/whats-on/dde9afaf-d0db-4de2-baed-97ce05baa41b) |
| **Classes: Mindful Moves** · Confirm with venue<br>Dec 24, 2026 · 8:45 am · Encore Gallery | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on/cdb813c2-cd6c-48d9-8f38-9d7c07ba4a0d) | [Production](https://artsouthwest.com/taos/whats-on/5659177c-9c92-4e26-9d20-e2823c316a68) |
| **Movies on the Big Screen: Behemoth!**<br>Dec 24, 2026 · 12:00 pm · TCA Theater | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on/d14051a1-f198-4522-81c6-ae64e8d69c84) | [Production](https://artsouthwest.com/taos/whats-on/5fb9e2a0-eabd-4930-9350-0dc079650da9) |
| **Movies on the Big Screen: Club Kid**<br>Dec 24, 2026 · 2:30 pm · TCA Theater | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on/552143d9-e6c4-4216-9e8b-631fd9773890) | [Production](https://artsouthwest.com/taos/whats-on/05e4b0e0-de94-4a88-8c2f-b92d88cef1cd) |
| **Classes: Mindful Moves** · Confirm with venue<br>Dec 26, 2026 · 8:45 am · Encore Gallery | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on/5cd3c572-9653-40c4-9c26-26204a0719a0) | [Production](https://artsouthwest.com/taos/whats-on/7a511666-8057-4655-bfe4-4f9a3a1475c9) |
| **Max Gomez & Friends Winter ‘26 Concert**<br>Dec 26, 2026 · 7:30 pm · TCA Theater | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on/2fe78644-cb33-490c-9438-178c0dd37eed) | [Production](https://artsouthwest.com/taos/whats-on/31f45cd6-0266-4a96-898b-2aef6f5606aa) |
| **Movies on the Big Screen: Behemoth!**<br>Dec 27, 2026 · 1:00 pm · TCA Theater | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on/af2b6053-f5b5-4760-ba17-fe2d77ed8a87) | [Production](https://artsouthwest.com/taos/whats-on/8f60ef27-ad78-4773-9067-87f88162950c) |
| **Movie: The Only Living Pickpocket in New York**<br>Dec 27, 2026 · 3:15 pm · TCA Theater | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on/6dad374a-1788-4abd-a371-9b8cd49ffdbb) | [Production](https://artsouthwest.com/taos/whats-on/6e612cb1-fa74-44f5-a723-79fca4cfae9c) |
| **Movies on the Big Screen: Bitter Christmas**<br>Dec 27, 2026 · 5:00 pm · TCA Theater | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on/c712dcd0-9f8e-4e1d-b83f-56d5f0742dd0) | [Production](https://artsouthwest.com/taos/whats-on/14e36ae7-af67-4a69-9f1d-541edc1d003b) |
| **Mindfulness: The Art of Attention w/ Amani**<br>Dec 28, 2026 · 8:45 am · Encore Gallery | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on/72326ada-c391-464f-b11d-d6c8e23355e3) | [Production](https://artsouthwest.com/taos/whats-on/2745b31b-63c6-45c1-bc8b-51926020b1b0) |
| **Movies on the Big Screen: Bitter Christmas**<br>Dec 28, 2026 · 4:00 pm · TCA Theater | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on/07956c2b-f3da-4997-ad99-858abc7338ee) | [Production](https://artsouthwest.com/taos/whats-on/ae1e3f47-dcb9-4237-8cde-a418274ad90c) |
| **Movies on the Big Screen: Paper Tiger**<br>Dec 28, 2026 · 7:00 pm · TCA Theater | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on/9f6f8624-0164-41f1-b65f-62e4aba72599) | [Production](https://artsouthwest.com/taos/whats-on/23ff8726-3305-4452-ae40-867276bf26b5) |
| **Classes: Mindful Moves**<br>Dec 29, 2026 · 8:45 am · Encore Gallery | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on/5e42f77d-69cd-4293-9b20-2086c4d46378) | [Production](https://artsouthwest.com/taos/whats-on/aeb32eb1-98ee-4d9b-a69b-a08a496f540f) |
| **Movies on the Big Screen: Paper Tiger**<br>Dec 29, 2026 · 7:00 pm · TCA Theater | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on/7feea2c8-b7f1-47cb-abde-37445ef90311) | [Production](https://artsouthwest.com/taos/whats-on/4a28346f-8877-4d0c-bd08-7a4f2a6d470e) |
| **Movies on the Big Screen: Club Kid**<br>Dec 30, 2026 · 4:30 pm · TCA Theater | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on/71db81f3-497f-4568-bb6a-c4f1abfa8547) | [Production](https://artsouthwest.com/taos/whats-on/7f36d724-33e1-43fd-a255-c9537787c158) |
| **Movies on the Big Screen: Bitter Christmas**<br>Dec 30, 2026 · 7:00 pm · TCA Theater | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on/dd443f1c-de4d-4456-9d0d-c3ac6d4d58d5) | [Production](https://artsouthwest.com/taos/whats-on/abd704e2-c0a8-4178-a0be-96c348ce473a) |
| **Classes: Mindful Moves**<br>Dec 31, 2026 · 8:45 am · Encore Gallery | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on/e3ccf9bb-c624-436c-874a-cf1469497682) | [Production](https://artsouthwest.com/taos/whats-on/cc4103d4-82bc-40ce-b12e-c5686bc40c23) |
| **Movies on the Big Screen: Behemoth!**<br>Dec 31, 2026 · 3:00 pm · TCA Theater | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on/1bb6b4e0-e67e-486a-ac44-c28ab0bef75f) | [Production](https://artsouthwest.com/taos/whats-on/b22301ab-83db-4994-b61d-621e6d1a90e5) |
| **Slow Art**<br>Jan 21, 2027 · 12:00 pm · Harwood Museum of Art | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on/ad263c8b-d276-4f06-a3e4-cbc7278bc948) | [Production](https://artsouthwest.com/taos/whats-on/222f7cd7-1b0d-44b8-8ef5-ee570d91a559) |
| **Exhibition Tour**<br>Jan 22, 2027 · 2:00 pm · Harwood Museum of Art | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on/4a6f218b-524c-41f4-9941-6cb5ccbf8bf0) | [Production](https://artsouthwest.com/taos/whats-on/dc7e1601-ebb2-4a7d-8458-43683648ccab) |
| **"Unearthing Futures / Desenterrando Futuros" Book Launch**<br>Jan 23, 2027 · 6:00 pm · Harwood Museum of Art | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on/7b02e4a6-c5c8-4bd8-9b72-5bb069503aec) | [Production](https://artsouthwest.com/taos/whats-on/99ddfa82-2b11-4d04-b922-12ad9f4cc503) |
| **Exhibition Tour**<br>Jan 28, 2027 · 2:00 pm · Harwood Museum of Art | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on/bf10d45f-83ac-4050-a5f1-9580770bd236) | [Production](https://artsouthwest.com/taos/whats-on/f0906d3d-7d82-423b-b156-6011e148249e) |
| **Deborah Lujan in Conversation with Inez Russell Gomez**<br>Feb 11, 2027 · 6:00 pm · Harwood Museum of Art, Arthur Bell Auditorium | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on/15ea204a-3c38-4797-a27d-e7841a0a0008) | [Production](https://artsouthwest.com/taos/whats-on/395180bd-8e63-476a-8380-ad20f60f09d3) |
| **Romantic Valentine**<br>Feb 13, 2027 · 5:30 pm · Harwood Museum of Art | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on/4df22afd-13c6-4b53-ac30-1005358aea14) | [Production](https://artsouthwest.com/taos/whats-on/273cbe1d-51c4-4dbc-a089-798cd97576f7) |
| **Romantic Valentine**<br>Feb 14, 2027 · 3:30 pm · Harwood Museum of Art | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on/7ef9fc80-e026-4d1d-bb0e-481d583039d4) | [Production](https://artsouthwest.com/taos/whats-on/a2febafd-e900-4d7c-9abf-ca086bbe6b51) |
| **Slow Art**<br>Feb 18, 2027 · 12:00 pm · Harwood Museum of Art | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on/ddc870b6-6fe3-448c-8e92-c70c46184445) | [Production](https://artsouthwest.com/taos/whats-on/6d9356d0-3387-47ee-bb29-febe5f566cc5) |
| **Exhibition Tour**<br>Feb 25, 2027 · 2:00 pm · Harwood Museum of Art | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on/c2e49564-cbc6-4a7b-a977-fc9e33972073) | [Production](https://artsouthwest.com/taos/whats-on/1703b0d5-af7b-4a86-bf4d-a7cf94100718) |
| **A Cello Extravaganza**<br>Mar 13, 2027 · 5:30 pm · Harwood Museum of Art | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on/7be457a4-f9ed-48a4-8783-90ec17f4a38e) | [Production](https://artsouthwest.com/taos/whats-on/cca24f24-0ba1-4cf2-be7c-5694d0b525f9) |
| **A Cello Extravaganza**<br>Mar 14, 2027 · 3:30 pm · Harwood Museum of Art | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on/fe80c98d-0b37-4c1c-812e-c5ca5b028aa4) | [Production](https://artsouthwest.com/taos/whats-on/281ac8c7-1cc8-4028-a313-f86e0469998a) |
| **"Ron Cooper: Light Works" Director's Circle and Member Preview**<br>Apr 2, 2027 · 5:00 pm · Harwood Museum of Art | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on/12db56a8-f6b6-4a07-931c-8da8d792061a) | [Production](https://artsouthwest.com/taos/whats-on/10be386d-c112-41e0-8688-3d492ce56611) |
| **"Ron Cooper: Light Works" Community Celebration**<br>Apr 2, 2027 · 6:30 pm · Harwood Museum of Art | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on/d478ef8e-9f1b-4841-9f70-7ad7f54bc192) | [Production](https://artsouthwest.com/taos/whats-on/ef2ca6cd-9ef9-4141-b251-13b3af1e7af6) |
| **Ron Cooper: Light Works**<br>Apr 3, 2027 to Sep 26, 2027 · Harwood Museum of Art | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on/c0a08530-131d-4bbc-ae79-0c00da0fd1ef) | [Production](https://artsouthwest.com/taos/whats-on/18ddeed0-541b-4bb9-afa1-f52fe1f0678d) |
| **Ron Cooper in Conversation with Nicole Dial-Kay**<br>Apr 3, 2027 · 2:00 pm · Harwood Museum of Art, Arthur Bell Auditorium | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on/2fe0d37f-15eb-4fed-8c4f-8c841ea049b7) | [Production](https://artsouthwest.com/taos/whats-on/d3db3e64-4d81-4c2d-917e-f4e2ff7f40e3) |
| **diego medina: blue thunder**<br>Jul 24, 2027 to Jan 30, 2028 · Harwood Museum of Art | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on/b9ec6ecd-1d9e-4a59-8848-18d91bd56929) | [Production](https://artsouthwest.com/taos/whats-on/807d3be7-346f-4faf-99af-d9a91b7969f4) |
| **Esteban Cabeza de Baca: El Fuego de la Tierra**<br>Oct 16, 2027 to Mar 19, 2028 · Harwood Museum of Art | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/whats-on/40a1890c-e699-42c6-bd21-bd431a3b1feb) | [Production](https://artsouthwest.com/taos/whats-on/30fbd41d-fbd3-4996-814f-6fe3ecf41360) |

</details>

<details>
<summary>Dining (16)</summary>

| Listing | Practice | Production |
|---|---|---|
| 192 at The Blake | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/food/192-at-the-blake) | [Production](https://artsouthwest.com/taos/food/192-at-the-blake) |
| ACEQ | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/food/aceq) | [Production](https://artsouthwest.com/taos/food/aceq) |
| Aji Restaurant | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/food/aji) | [Production](https://artsouthwest.com/taos/food/aji) |
| Corner Office | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/food/corner-office) | [Production](https://artsouthwest.com/taos/food/corner-office) |
| Dawn Butterfly | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/food/dawn-butterfly) | [Production](https://artsouthwest.com/taos/food/dawn-butterfly) |
| Doc Martin’s | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/food/doc-martins) | [Production](https://artsouthwest.com/taos/food/doc-martins) |
| Juliette | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/food/juliette) | [Production](https://artsouthwest.com/taos/food/juliette) |
| La Cueva Café | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/food/la-cueva) | [Production](https://artsouthwest.com/taos/food/la-cueva) |
| La Luna Eatery | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/food/la-luna) | [Production](https://artsouthwest.com/taos/food/la-luna) |
| Lambert’s of Taos | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/food/lamberts-of-taos) | [Production](https://artsouthwest.com/taos/food/lamberts-of-taos) |
| medley. | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/food/medley) | [Production](https://artsouthwest.com/taos/food/medley) |
| Orlando’s New Mexican Café | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/food/orlandos) | [Production](https://artsouthwest.com/taos/food/orlandos) |
| SUCHNESS Dining Room | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/food/suchness) | [Production](https://artsouthwest.com/taos/food/suchness) |
| The Love Apple | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/food/the-love-apple) | [Production](https://artsouthwest.com/taos/food/the-love-apple) |
| The Stakeout | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/food/the-stakeout) | [Production](https://artsouthwest.com/taos/food/the-stakeout) |
| Tiwa Kitchen Restaurant & Bakery | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/food/tiwa-kitchen) | [Production](https://artsouthwest.com/taos/food/tiwa-kitchen) |

</details>

<details>
<summary>Lodging (10)</summary>

| Listing | Practice | Production |
|---|---|---|
| Casa Gallina | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/lodging/casa-gallina) | [Production](https://artsouthwest.com/taos/lodging/casa-gallina) |
| El Monte Sagrado | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/lodging/el-monte-sagrado) | [Production](https://artsouthwest.com/taos/lodging/el-monte-sagrado) |
| Hacienda del Sol | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/lodging/hacienda-del-sol) | [Production](https://artsouthwest.com/taos/lodging/hacienda-del-sol) |
| Hotel Luna Mystica | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/lodging/luna-mystica) | [Production](https://artsouthwest.com/taos/lodging/luna-mystica) |
| Hotel Willa | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/lodging/hotel-willa) | [Production](https://artsouthwest.com/taos/lodging/hotel-willa) |
| La Doña Luz | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/lodging/la-do-a-luz) | [Production](https://artsouthwest.com/taos/lodging/la-do-a-luz) |
| Mabel Dodge Luhan House | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/lodging/mabel-dodge-luhan-house) | [Production](https://artsouthwest.com/taos/lodging/mabel-dodge-luhan-house) |
| Palacio de Marquesa | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/lodging/palacio-de-marquesa) | [Production](https://artsouthwest.com/taos/lodging/palacio-de-marquesa) |
| The Blake | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/lodging/the-blake) | [Production](https://artsouthwest.com/taos/lodging/the-blake) |
| The Historic Taos Inn | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/taos/lodging/taos-inn) | [Production](https://artsouthwest.com/taos/lodging/taos-inn) |

</details>

### Santa Fe listings

Dates and times use Mountain Time. Open a multi-day listing for daily hours and exceptions.

<details>
<summary>Galleries (24)</summary>

| Listing | Practice | Production |
|---|---|---|
| Blue Rain Gallery | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/galleries/blue-rain) | [Production](https://artsouthwest.com/santa-fe/galleries/blue-rain) |
| Charlotte Jackson Fine Art | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/galleries/charlotte-jackson) | [Production](https://artsouthwest.com/santa-fe/galleries/charlotte-jackson) |
| Divine West Gallery | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/galleries/divine-west-gallery) | [Production](https://artsouthwest.com/santa-fe/galleries/divine-west-gallery) |
| EVOKE Contemporary | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/galleries/evoke) | [Production](https://artsouthwest.com/santa-fe/galleries/evoke) |
| FaraHNHeight Fine Art | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/galleries/farahnheight) | [Production](https://artsouthwest.com/santa-fe/galleries/farahnheight) |
| Faust Gallery | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/galleries/faust-gallery) | [Production](https://artsouthwest.com/santa-fe/galleries/faust-gallery) |
| FOMA Gallery | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/galleries/foma) | [Production](https://artsouthwest.com/santa-fe/galleries/foma) |
| Gerald Peters Gallery | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/galleries/gerald-peters) | [Production](https://artsouthwest.com/santa-fe/galleries/gerald-peters) |
| Hecho a Mano | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/galleries/hecho-a-mano) | [Production](https://artsouthwest.com/santa-fe/galleries/hecho-a-mano) |
| KEEP Contemporary | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/galleries/keep-contemporary) | [Production](https://artsouthwest.com/santa-fe/galleries/keep-contemporary) |
| King Galleries | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/galleries/king-galleries) | [Production](https://artsouthwest.com/santa-fe/galleries/king-galleries) |
| Kouri + Corrao Gallery | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/galleries/kouri-corrao) | [Production](https://artsouthwest.com/santa-fe/galleries/kouri-corrao) |
| Legacy Gallery | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/galleries/legacy-gallery) | [Production](https://artsouthwest.com/santa-fe/galleries/legacy-gallery) |
| Manitou Galleries | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/galleries/manitou-galleries) | [Production](https://artsouthwest.com/santa-fe/galleries/manitou-galleries) |
| MoMo Santa Fe | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/galleries/momo-santa-fe) | [Production](https://artsouthwest.com/santa-fe/galleries/momo-santa-fe) |
| New Concept Gallery | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/galleries/new-concept) | [Production](https://artsouthwest.com/santa-fe/galleries/new-concept) |
| Nüart Gallery | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/galleries/nuart) | [Production](https://artsouthwest.com/santa-fe/galleries/nuart) |
| Pie Projects Contemporary Art | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/galleries/pie-projects) | [Production](https://artsouthwest.com/santa-fe/galleries/pie-projects) |
| Roux | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/galleries/roux) | [Production](https://artsouthwest.com/santa-fe/galleries/roux) |
| smoke the moon | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/galleries/smoke-the-moon) | [Production](https://artsouthwest.com/santa-fe/galleries/smoke-the-moon) |
| TAI Modern | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/galleries/tai-modern) | [Production](https://artsouthwest.com/santa-fe/galleries/tai-modern) |
| The Owings Gallery | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/galleries/owings) | [Production](https://artsouthwest.com/santa-fe/galleries/owings) |
| Turner Carroll Gallery | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/galleries/turner-carroll) | [Production](https://artsouthwest.com/santa-fe/galleries/turner-carroll) |
| Zane Bennett Contemporary Art | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/galleries/zane-bennett) | [Production](https://artsouthwest.com/santa-fe/galleries/zane-bennett) |

</details>

<details>
<summary>Experiences (17)</summary>

| Listing | Practice | Production |
|---|---|---|
| Artisan Santa Fe | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/experiences/artisan-santa-fe) | [Production](https://artsouthwest.com/santa-fe/experiences/artisan-santa-fe) |
| Center for Contemporary Arts (CCA) | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/experiences/cca) | [Production](https://artsouthwest.com/santa-fe/experiences/cca) |
| Georgia O’Keeffe Museum | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/experiences/okeeffe-museum) | [Production](https://artsouthwest.com/santa-fe/experiences/okeeffe-museum) |
| House of Eternal Return | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/experiences/meow-wolf) | [Production](https://artsouthwest.com/santa-fe/experiences/meow-wolf) |
| IAIA Museum of Contemporary Native Arts (MoCNA) | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/experiences/iaia-mocna) | [Production](https://artsouthwest.com/santa-fe/experiences/iaia-mocna) |
| MAKE Santa Fe | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/experiences/make-santa-fe) | [Production](https://artsouthwest.com/santa-fe/experiences/make-santa-fe) |
| Museum of Indian Arts & Culture | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/experiences/museum-indian-arts) | [Production](https://artsouthwest.com/santa-fe/experiences/museum-indian-arts) |
| New Mexico History Museum | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/experiences/nm-history) | [Production](https://artsouthwest.com/santa-fe/experiences/nm-history) |
| New Mexico Museum of Art | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/experiences/nm-museum-art) | [Production](https://artsouthwest.com/santa-fe/experiences/nm-museum-art) |
| Santa Fe Botanical Garden | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/experiences/santa-fe-botanical) | [Production](https://artsouthwest.com/santa-fe/experiences/santa-fe-botanical) |
| Santa Fe Farmers’ Market | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/experiences/farmers-market) | [Production](https://artsouthwest.com/santa-fe/experiences/farmers-market) |
| SITE SANTA FE | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/experiences/site-santa-fe) | [Production](https://artsouthwest.com/santa-fe/experiences/site-santa-fe) |
| Thoma Collection | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/experiences/thoma-collection) | [Production](https://artsouthwest.com/santa-fe/experiences/thoma-collection) |
| Tia Collection | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/experiences/tia-collection) | [Production](https://artsouthwest.com/santa-fe/experiences/tia-collection) |
| Vital Spaces | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/experiences/vital-spaces) | [Production](https://artsouthwest.com/santa-fe/experiences/vital-spaces) |
| Vladem Contemporary | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/experiences/vladem) | [Production](https://artsouthwest.com/santa-fe/experiences/vladem) |
| Wheelwright Museum of the American Indian | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/experiences/wheelwright) | [Production](https://artsouthwest.com/santa-fe/experiences/wheelwright) |

</details>

<details>
<summary>What’s On (6)</summary>

| Program, date and venue | Practice | Production |
|---|---|---|
| **Larry Bell: Improvisations**<br>Oct 16, 2026 to Jan 11, 2027 · SITE SANTA FE | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/whats-on/b854c5ea-4041-43e6-a2ce-5b18f412b756) | [Production](https://artsouthwest.com/santa-fe/whats-on/4c1b30c7-f7a9-4fa8-916e-db1effc15f50) |
| **Sara Genn: How to Build a Sky**<br>Oct 16, 2026 to Feb 14, 2027 · SITE SANTA FE | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/whats-on/1b6071f4-5770-4a0e-9c4e-35f062a614c5) | [Production](https://artsouthwest.com/santa-fe/whats-on/828982e1-9801-4011-96f3-7dc2146dad5d) |
| **Sayre Gomez: Closed Forever**<br>Oct 16, 2026 to Jan 11, 2027 · SITE SANTA FE | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/whats-on/70dc82f6-7eaa-4d3a-a9e8-29dc9516d919) | [Production](https://artsouthwest.com/santa-fe/whats-on/7e0c7ef2-9bb5-4a2a-96a0-d34886804e72) |
| **MAiR Closing Celebration**<br>Dec 18, 2026 · 5:00 pm · Creativity Studio | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/whats-on/83ec9f3f-61b5-4357-8d54-76967b9480cc) | [Production](https://artsouthwest.com/santa-fe/whats-on/368d9376-8f8d-48e0-acbb-344a6262359d) |
| **In-Person Class: Creative Reset with Intuitive Watercolor**<br>Dec 28, 2026 · 12:00 pm · Santa Fe Creativity Studio | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/whats-on/c7c1338c-e8ca-4520-8b32-d33824a77527) | [Production](https://artsouthwest.com/santa-fe/whats-on/c274c211-404f-42eb-84c4-8c9e35ec8b8a) |
| **In-Person Class: Color Theory for Vibrant Watercolors (2-Day Workshop)**<br>Jan 8, 2027 to Jan 9, 2027 · 12:00 pm · Creativity Studio | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/whats-on/817419e5-55c1-44a2-926a-61130d33d1d3) | [Production](https://artsouthwest.com/santa-fe/whats-on/b5332fa1-fbd3-4f85-93c1-6f1b52eb049e) |

</details>

<details>
<summary>Dining (22)</summary>

| Listing | Practice | Production |
|---|---|---|
| Bella’s Casa Chimayó | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/food/casa-chimayo) | [Production](https://artsouthwest.com/santa-fe/food/casa-chimayo) |
| Cafecito | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/food/cafecito) | [Production](https://artsouthwest.com/santa-fe/food/cafecito) |
| Café Pasqual’s | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/food/pasquals) | [Production](https://artsouthwest.com/santa-fe/food/pasquals) |
| Coyote Café | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/food/coyote-cafe) | [Production](https://artsouthwest.com/santa-fe/food/coyote-cafe) |
| Dolina Bakery & Café | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/food/dolina) | [Production](https://artsouthwest.com/santa-fe/food/dolina) |
| Geronimo | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/food/geronimo) | [Production](https://artsouthwest.com/santa-fe/food/geronimo) |
| Horno | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/food/horno) | [Production](https://artsouthwest.com/santa-fe/food/horno) |
| Izanami | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/food/izanami) | [Production](https://artsouthwest.com/santa-fe/food/izanami) |
| Joseph’s Culinary Pub | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/food/josephs) | [Production](https://artsouthwest.com/santa-fe/food/josephs) |
| La Boca | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/food/la-boca) | [Production](https://artsouthwest.com/santa-fe/food/la-boca) |
| La Choza | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/food/la-choza) | [Production](https://artsouthwest.com/santa-fe/food/la-choza) |
| Market Steer Steakhouse | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/food/market-steer) | [Production](https://artsouthwest.com/santa-fe/food/market-steer) |
| Paloma | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/food/paloma) | [Production](https://artsouthwest.com/santa-fe/food/paloma) |
| Paper Dosa | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/food/paper-dosa) | [Production](https://artsouthwest.com/santa-fe/food/paper-dosa) |
| Rio Chama Prime Steakhouse | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/food/rio-chama) | [Production](https://artsouthwest.com/santa-fe/food/rio-chama) |
| Santa Fe Teahouse & Bistro | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/food/santa-fe-teahouse) | [Production](https://artsouthwest.com/santa-fe/food/santa-fe-teahouse) |
| Santacafé | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/food/santacafe) | [Production](https://artsouthwest.com/santa-fe/food/santacafe) |
| Sazón | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/food/sazon) | [Production](https://artsouthwest.com/santa-fe/food/sazon) |
| SkyFire | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/food/skyfire) | [Production](https://artsouthwest.com/santa-fe/food/skyfire) |
| Solymar Coastal Kitchen | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/food/solymar) | [Production](https://artsouthwest.com/santa-fe/food/solymar) |
| The Compound Restaurant | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/food/the-compound) | [Production](https://artsouthwest.com/santa-fe/food/the-compound) |
| The Shed | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/food/the-shed) | [Production](https://artsouthwest.com/santa-fe/food/the-shed) |

</details>

<details>
<summary>Lodging (16)</summary>

| Listing | Practice | Production |
|---|---|---|
| Bishop’s Lodge | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/lodging/bishops-lodge) | [Production](https://artsouthwest.com/santa-fe/lodging/bishops-lodge) |
| Drury Plaza Hotel in Santa Fe | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/lodging/drury) | [Production](https://artsouthwest.com/santa-fe/lodging/drury) |
| El Rey Court | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/lodging/el-rey) | [Production](https://artsouthwest.com/santa-fe/lodging/el-rey) |
| Eldorado Hotel & Spa | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/lodging/eldorado) | [Production](https://artsouthwest.com/santa-fe/lodging/eldorado) |
| Four Seasons Resort Rancho Encantado Santa Fe | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/lodging/rancho-encantado) | [Production](https://artsouthwest.com/santa-fe/lodging/rancho-encantado) |
| Hotel Santa Fe | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/lodging/hotel-santa-fe) | [Production](https://artsouthwest.com/santa-fe/lodging/hotel-santa-fe) |
| Hotel St. Francis | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/lodging/hotel-st-francis) | [Production](https://artsouthwest.com/santa-fe/lodging/hotel-st-francis) |
| Inn of the Turquoise Bear | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/lodging/turquoise-bear) | [Production](https://artsouthwest.com/santa-fe/lodging/turquoise-bear) |
| Inn on the Alameda | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/lodging/inn-alameda) | [Production](https://artsouthwest.com/santa-fe/lodging/inn-alameda) |
| La Fonda on the Plaza | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/lodging/la-fonda) | [Production](https://artsouthwest.com/santa-fe/lodging/la-fonda) |
| Las Palomas | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/lodging/las-palomas) | [Production](https://artsouthwest.com/santa-fe/lodging/las-palomas) |
| Ojo Santa Fe Spa Resort | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/lodging/ojo-santa-fe) | [Production](https://artsouthwest.com/santa-fe/lodging/ojo-santa-fe) |
| Rosewood Inn of the Anasazi | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/lodging/anasazi) | [Production](https://artsouthwest.com/santa-fe/lodging/anasazi) |
| Ten Thousand Waves | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/lodging/ten-thousand-waves) | [Production](https://artsouthwest.com/santa-fe/lodging/ten-thousand-waves) |
| The Inn of the Five Graces | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/lodging/five-graces) | [Production](https://artsouthwest.com/santa-fe/lodging/five-graces) |
| The Mystic Santa Fe | [Practice](https://artsouthwest-mvp1-rehearsal.onrender.com/santa-fe/lodging/the-mystic) | [Production](https://artsouthwest.com/santa-fe/lodging/the-mystic) |

</details>

[Back to the walkthrough](#a-weekend-in-six-steps) · [Page directory](#page-directory) · [Test results](#test-results)

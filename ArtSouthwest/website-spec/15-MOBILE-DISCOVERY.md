# Mobile discovery and the shared catalog

The [December 18 route specification](16-SPARK-AND-ROUTES.md) supersedes the navigation, voice and planner descriptions below. This page preserves the earlier mobile review.

ArtSouthwest has two visitor experiences. The catalog is the browsable directory of artists, artwork, galleries, experiences, food and lodging. Mobile discovery opens on the Now deck at `/discover`. Both experiences use the catalog’s venue data and Neon’s approved artist, artwork and editorial records. A curator’s approval supplies both surfaces. [Designer handoff repository](https://github.com/vahnp/sw_art_mobile) · [Designer demo](https://vahnp.github.io/sw_art_mobile/)

## Mobile handoff

| Area | Visitor flow and current implementation |
|---|---|
| Entry and navigation | **Create an Itinerary** opens the city planner. **Discover Taos** and **Discover Santa Fe** open the swipe deck. **Explore** switches cities within a catalog section. **Your Plan** opens the saved list in My Collection. The badge counts guest saves from the catalog and swipe deck. The bottom navigation includes Now, Plan, the microphone, Art and My Collection. **Catalog** returns to the active city. Earlier `/plan#now` and `/plan#art` links still work. |
| Now and Art | Touch dragging gives Save or Pass feedback, with matching buttons and keyboard arrows. Tapping opens the details within the card. Save and Pass counts open review panels that can change a decision or put a card back. The Now deck prioritizes approved calendar events and then ranks places from local saves and passes. Artwork cards lead to their approved detail pages. |
| Plans | Taos and Santa Fe use the same route engine. The visitor chooses a landmark or shares a starting location, date, duration and interests. Verified starter venues have regular hours, estimated travel time, a numbered schematic map, a timeline and Google Maps directions. Stops can move earlier, move to tomorrow or return to the first day where they fit. Saved plans retain their city. |
| Concierge | The microphone opens a sheet with typed input, browser dictation, interim words, a timer, a level meter, cancel and spoken replies when supported. It can list approved events for the selected city. With no model credential configured, the live itinerary uses the route engine and the app’s local interpretation of the request. |
| My Collection and accounts | Guest choices and plans use browser storage. The account backend supports private photos, buyer collections and cross-device state. Production email-code sign-in is awaiting delivery and sync acceptance. Neon Auth serves the ArtSouthwest account. The Claude sign-in in the handoff belonged to the artifact environment. |
| Collector offers | Staging contains test offers, threads and sandbox payment confirmation. Marketplace purchases use the later Stripe Connect decision. Live collector messaging and payment require account and provider acceptance. |
| Artist studio | The artist directory reads curator-approved profiles and public contact links. The test studio lets artists draft profiles, attach photos and price works. Nearby ranking and verified studio opening hours for real artists require permissioned visit data. Open-studio badges in the standalone demo use fictional data. Studio addresses stay private. |
| Demo and accessibility | The standalone build opens on Now and uses clearly labeled examples. Keyboard navigation, labeled controls, visible Save and Pass actions, a text timeline and reduced-motion styles remain available. Physical-device dictation and speech still need phone checks. |

## Hours checked for the Santa Fe starter plan

The downtown route includes Santa Fe Plaza, the New Mexico Museum of Art Plaza Building, the Georgia O’Keeffe Museum and SITE SANTA FE. Pins and travel times are estimates. Directions use venue street addresses. Hours follow the published weekly and seasonal schedules checked December 6, 2026. Individual exhibitions, tickets and exceptional closures remain subject to each venue’s current information. [Santa Fe Plaza](https://www.nps.gov/places/santa-fe-plaza.htm) · [New Mexico Museum of Art](https://www.nmartmuseum.dca.nm.gov/visit/) · [Georgia O’Keeffe Museum](https://www.okeeffemuseum.org/hours-and-locations/) · [SITE SANTA FE](https://www.sitesantafe.org/en/plan-your-visit/)

## Publication and launch acceptance

- Review calendar candidates and verify date, time, cancellation status, venue and source before publishing. Now and the catalog calendar read the same approved feed. Sites outside the current automated source list still require an authorized feed or a curator submission.
- If model-ranked itineraries are part of launch, configure `ITINERARY_OPENAI_API_KEY` privately in Render and check that the model selects only from feasible routes. The deterministic route engine keeps existing plans usable during provider outages.
- Approve the first real artist profiles and visitor listings. Test the account code, shared collection on a second phone, private media and studio contact. Verify dictation on the intended browser and device.
- Use the existing Stripe Connect sandbox, curator and owner gates for a real provider test. Verify private status, inventory, offer ownership, the 80/20 split, payout and refunds before live checkout. [MVP owner setup](../MVP-LAUNCH.md) · [Storefront and Stripe design](14-STOREFRONT-AND-STRIPE.md)

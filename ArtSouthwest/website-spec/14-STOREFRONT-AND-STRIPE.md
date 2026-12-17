# Artist storefront and Stripe Connect

Launch checkout with one artwork per order. Collectors can save several works in My collection and return to each artwork when ready to buy. A guest can use Stripe Checkout without creating an ArtSouthwest account. A verified ArtSouthwest account links a seller to their artist intake and gives a signed-in buyer an order history.

## Which decisions control

| Earlier direction | Current decision |
|---|---|
| Show and festival research led the October proposals. | The ongoing product is the ArtSouthwest art and destination platform. Festivals and events support discovery. Denver event economics remain separate. |
| October’s prototype was Taos-first. | The catalog and editorial calendar cover Taos and Santa Fe. The [mobile discovery release](15-MOBILE-DISCOVERY.md) includes starter itineraries in both cities. Tucson remains a later expansion. |
| October’s proposed sales went to the artist or gallery website without an ArtSouthwest commission. | Artwork upload discloses a 20% commission on any sale while listed, including direct and gallery sales. The gallery rate stays at 20%. Unsold works stay listed for 90 days after ArtSouthwest receives the request. The rehearsal collects outside commissions separately in Stripe. |
| The prototype and mobile design used demonstration checkout and test payment links. | Stripe Connect is the purchase system for the marketplace. The paid pilot starts with curator-approved, artist-sold work. A sandbox payment link exchanged in a demo conversation does not settle a marketplace order. |
| Early planning considered multiple purchases in one checkout. | Start with one artwork, one seller and one order. Wait for evidence of repeat multi-piece orders before adding a cart. |

[Project handoff](../SESSION_STATE.md) · [Artist intake scope](12-ARTIST-INVITATION-AND-INTAKE.md) · [Mobile and calendar launch checklist](../MVP-LAUNCH.md)

## Artwork pages and purchase options

The two links above the artwork open the city’s art collection and the artist’s profile. In the curator preview, both stay within the private catalog. The artwork title and artist name open the detail column. The price sits below the medium, dimensions, year and edition. Phones show the artwork first, followed by the same information.

- **Acquire this work** opens Stripe test checkout for an eligible, available work in the sandbox. The private preview shows the button before publication. Once the work appears in the test catalog, the preview links to its listing. The listing checks availability before offering checkout. A returning buyer can resume a reservation.
- **Inquire about this work** opens a call request on the artwork page when online checkout is unavailable. The buyer supplies a name, phone number and consent to a call. Staff can see the request under **Call requests** in the curator desk. The service adds the published title, artist, listing link and gallery when applicable. Staff should check availability and arrange the next step with the seller. A request leaves the work available and collects no payment.
- Sold works and works another buyer has reserved have no purchase action. Production accepts inquiries only. The live payment checks below still apply.

## From intake to delivery

1. The artist supplies a biography, portrait, artwork images, descriptive details, price, seller and publication permissions. The curator reviews those fields and approves an independent public version. Approval renders the artist's gallery and a stable page for each cleared work in its current market. The artist and curator can open the approved links from their dashboards. An email carries the public gallery link when the first publication is approved.
2. The seller verifies the email on their artist submission and signs in to ArtSouthwest with the same address before starting Stripe-hosted Connect onboarding. The site checks the connected account's ability to accept charges and receive payouts. The sandbox buyer action is available only for an approved, priced, artist-sold piece with an eligible connected account. Represented art leads to the gallery when the catalog has its listing.
3. The artwork page shows images, dimensions, medium, edition, price and description. It initiates a server-priced Checkout Session. The app compares the price the buyer saw with the approved record, reserves one work in the database, and uses a Stripe idempotency key tied to the local order. A guest's order access is tied to a private cookie on the device. The guest sees the same artwork on return.
4. The sandbox confirms payment by signed Stripe webhook or an authenticated Checkout Session lookup. It matches the order, currency and amount and applies the state change once. A sold work leaves the available-work grid and keeps its detail URL with a sold state. An expired Stripe session releases the reservation. The curator can see the sandbox order state and commission in the artist record.
5. Before a live purchase, show the pickup or shipping terms and the full cost before payment. After purchase, send the buyer a receipt and fulfillment details. Give the seller an order to fulfill and give staff a queue for delivery, cancellations, refunds and disputes. Match each order to its Stripe charge, fee, connected balance, transfer, and payout.

[Stripe-hosted onboarding](https://docs.stripe.com/connect/hosted-onboarding) · [Stripe Checkout fulfillment](https://docs.stripe.com/checkout/fulfillment)

## Money and cart choices

For a site purchase, the sandbox uses [separate charges and transfers](https://docs.stripe.com/connect/separate-charges-and-transfers). Checkout calculates applicable tax from the billing address using a [New Mexico test registration](https://docs.stripe.com/tax/testing). The service verifies the subtotal, tax and payment before marking the order paid. It waits for the actual processing fee on the charge, then transfers the buyer total less that fee and the 20% artwork commission to the connected artist. The artist dashboard checks the credit against Stripe.

| Verified Taos test | USD |
|---|---:|
| Artwork | $1.00 |
| Tax collected | $0.09 |
| Buyer payment | $1.09 |
| ArtSouthwest commission | $0.20 |
| Stripe processing fee | $0.33 |
| Artist credit including tax | $0.56 |

The rehearsal assigns tax remittance to the artist. Before taking live payments, confirm who must register, report and remit under [New Mexico’s marketplace rules](https://www.tax.newmexico.gov/businesses/wp-content/uploads/sites/4/2021/09/FYI-206.pdf). The test does not settle that question or establish a general tax rate. Shipping remains outside the test.

For outside sales, the artist pays 20% of the artwork price in a separate Stripe checkout. Commissions below [Stripe’s USD minimum](https://docs.stripe.com/currencies#minimum-and-maximum-charge-amounts) accumulate for that artist. Three $1 sales produced one verified $0.60 test payment. Stripe deducted $0.32 from this separate collection, leaving $0.28. Staff must resolve a final balance below $0.50. A seller’s report establishes the sale price in this flow. The site cannot detect an unreported private sale.

| Purchase shape | Stripe design | When to use it |
|---|---|---|
| One piece from one artist | One Checkout Session, one inventory hold and one transfer after fee verification. | First cohort. The buyer, artist and curator can trace one artwork through payment and handoff. |
| Several pieces from one artist | One destination charge can cover multiple line items for the same connected account. Reserve each piece together and track partial refunds per line. | Add when buyers regularly purchase several pieces from the same artist. |
| Several artists in one cart | Use separate charges and transfers to pay multiple connected accounts from a platform charge. Track allocation, shipment and refund for each seller. | Consider once order volume covers the operational work. |

[Stripe multi-seller transfers](https://docs.stripe.com/connect/separate-charges-and-transfers)

## Launch ownership and acceptance

| Audience | Current path | Acceptance still due |
|---|---|---|
| Tourists and collectors | Public browse, moderated calendar, mobile Taos and Santa Fe routes, saved works, profile and artwork links. | Verify voice on real phones and test account sync across devices. |
| Artists | Private intake and draft, curator review, approved public gallery, individual links and publication email. The [artist rehearsal](../SESSION_STATE.md#december-16-artist-account-and-checkout-rehearsal) verified per-work acceptance and publication with a Stripe test account. | Complete manual Stripe-hosted onboarding with test details and verify the approved production journey before outreach. Confirm who can sell each piece and who fulfills it. |
| Curator and operations | Private queues, published links, sandbox order history, daily discovery and approval. | Assign owners for inventory exceptions, shipment, support, refunds, disputes and reconciliation. Connect the audience and verify Mailchimp confirmations and a test issue. |
| Finance | The $1.09 test payment reconciled to a $0.56 artist credit, a $0.33 processing fee and $0.20 for ArtSouthwest. | Verify payouts, refunds and reconciliation for exceptions. Approve seller terms, tax and shipping, the settlement merchant and the refund and dispute process before a live payment. |

Keep a provider-confirmed expiry rule for reservations. If a Checkout Session creation response is lost, recover with the same idempotency key. An unreconciled reservation belongs in staff review. Before live checkout, verify that an external sale or publication withdrawal can close a payable Stripe session, and that the buyer receives a refund when required. Verify cross-device guest order recovery through a verified address before offering it. [Stripe API idempotency](https://docs.stripe.com/api/idempotent_requests) · [Stripe refunds and disputes](https://docs.stripe.com/connect/marketplace/tasks/refunds-disputes)

The [owner setup checklist](../MVP-LAUNCH.md#owner-actions) lists the Stripe and Mailchimp dashboard fields, internal test inboxes and launch decisions.

The live public catalog currently sends `X-Robots-Tag: noindex, nofollow`. Decide when to open public discovery pages to search after the first permissioned artist catalog is published. Keep private intake and curator pages outside search. The production catalog API returned zero published artists when checked on December 6, 2026.

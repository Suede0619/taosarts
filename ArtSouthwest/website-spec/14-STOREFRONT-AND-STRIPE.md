# Artist storefront and Stripe Connect

Launch checkout with one artwork per order. Collectors can save several works in My collection and return to each artwork when ready to buy. A guest can use Stripe Checkout without creating an ArtSouthwest account. A verified ArtSouthwest account links a seller to their artist intake and gives a signed-in buyer an order history.

## Which decisions control

| Earlier direction | Current decision |
|---|---|
| Show and festival research led the October proposals. | The ongoing product is the ArtSouthwest art and destination platform. Festivals and events support discovery. Denver event economics remain separate. |
| October’s prototype was Taos-first. | The catalog and editorial calendar cover Taos and Santa Fe. The [mobile discovery release](15-MOBILE-DISCOVERY.md) includes starter itineraries in both cities. Tucson remains a later expansion. |
| October’s proposed sales went to the artist or gallery website without an ArtSouthwest commission. | Artwork upload discloses a 20% commission on any sale while listed, including direct and gallery sales. Delisting requires 90 days’ notice. Agree on gallery splits before listing. Stripe handles only transactions processed through checkout. |
| The prototype and mobile design used demonstration checkout and test payment links. | Stripe Connect is the purchase system for the marketplace. The paid pilot starts with curator-approved, artist-sold work. A sandbox payment link exchanged in a demo conversation does not settle a marketplace order. |
| Early planning considered multiple purchases in one checkout. | Start with one artwork, one seller and one order. Wait for evidence of repeat multi-piece orders before adding a cart. |

[Project handoff](../SESSION_STATE.md) · [Artist intake scope](12-ARTIST-INVITATION-AND-INTAKE.md) · [Mobile and calendar launch checklist](../MVP-LAUNCH.md)

## Artwork pages and purchase options

The artwork title and artist name open the detail column. The price sits below the medium, dimensions, year and edition. Phones show the artwork first, followed by the same information.

- **Purchase now** opens Stripe test checkout for an eligible, available work in the sandbox. The private preview shows the button before publication. Once the work appears in the test catalog, the preview links to its listing. The listing checks availability before offering checkout. A returning buyer can resume a reservation.
- **Inquire to purchase** opens a call request on the artwork page when online checkout is unavailable. The buyer supplies a name, phone number and consent to a call. Staff can see the request under **Call requests** in the curator desk. The service adds the published title, artist, listing link and gallery when applicable. Staff should check availability and arrange the next step with the seller. A request leaves the work available and collects no payment.
- Sold works and works another buyer has reserved have no purchase action. Production accepts inquiries only. The live payment checks below still apply.

## From intake to delivery

1. The artist supplies a biography, portrait, artwork images, descriptive details, price, seller and publication permissions. The curator reviews those fields and approves an independent public version. Approval renders the artist's gallery and a stable page for each cleared work in its current market. The artist and curator can open the approved links from their dashboards. An email carries the public gallery link when the first publication is approved.
2. The seller verifies the email on their artist submission and signs in to ArtSouthwest with the same address before starting Stripe-hosted Connect onboarding. The site checks the connected account's ability to accept charges and receive payouts. The sandbox buyer action is available only for an approved, priced, artist-sold piece with an eligible connected account. Represented art leads to the gallery when the catalog has its listing.
3. The artwork page shows images, dimensions, medium, edition, price and description. It initiates a server-priced Checkout Session. The app compares the price the buyer saw with the approved record, reserves one work in the database, and uses a Stripe idempotency key tied to the local order. A guest's order access is tied to a private cookie on the device. The guest sees the same artwork on return.
4. The sandbox confirms payment by signed Stripe webhook or an authenticated Checkout Session lookup. It matches the order, currency and amount and applies the state change once. A sold work leaves the available-work grid and keeps its detail URL with a sold state. An expired Stripe session releases the reservation. The curator can see the sandbox order state and commission in the artist record.
5. Before a live purchase, show the pickup or shipping terms and the full cost before payment. After purchase, send the buyer a receipt and fulfillment details. Give the seller an order to fulfill and give staff a queue for delivery, cancellations, refunds and disputes. Match each order to its Stripe charge, fee, connected balance, transfer, and payout.

[Stripe-hosted onboarding](https://docs.stripe.com/connect/hosted-onboarding) · [Stripe Checkout fulfillment](https://docs.stripe.com/checkout/fulfillment)

## Money and cart choices

Create one Stripe Connect destination charge per launched order. Calculate the application fee from the artwork subtotal in integer cents. A $100.00 artwork allocates $80.00 to the connected artist and $20.00 in gross platform commission. Stripe debits the platform balance for processing fees, refunds and disputes under this charge model. A transfer credits a Stripe balance. A payout moves funds from that balance to a bank account. Reconcile both separately. The sandbox excludes tax and shipping until the pilot terms assign each amount. [Stripe destination charges](https://docs.stripe.com/connect/destination-charges.md?platform=web&ui=stripe-hosted)

| Purchase shape | Stripe design | When to use it |
|---|---|---|
| One piece from one artist | One Checkout Session, one destination charge and one inventory hold. | First cohort. The buyer, artist and curator can trace one artwork through payment and handoff. |
| Several pieces from one artist | One destination charge can cover multiple line items for the same connected account. Reserve each piece together and track partial refunds per line. | Add when buyers regularly purchase several pieces from the same artist. |
| Several artists in one cart | Use separate charges and transfers to pay multiple connected accounts from a platform charge. Track allocation, shipment and refund for each seller. | Consider once order volume covers the operational work. |

[Stripe multi-seller transfers](https://docs.stripe.com/connect/separate-charges-and-transfers)

## Launch ownership and acceptance

| Audience | Current path | Acceptance still due |
|---|---|---|
| Tourists and collectors | Public browse, moderated calendar, mobile Taos and Santa Fe routes, saved works, profile and artwork links. | Verify voice on real phones and test account sync across devices. |
| Artists | Private intake and draft, curator review, approved public gallery, individual links and publication email. The [artist rehearsal](../SESSION_STATE.md#december-16-artist-account-and-checkout-rehearsal) verified per-work acceptance and publication with a Stripe test account. | Complete manual Stripe-hosted onboarding with test details and verify the approved production journey before outreach. Confirm who can sell each piece and who fulfills it. |
| Curator and operations | Private queues, published links, sandbox order history, daily discovery and approval. | Assign owners for inventory exceptions, shipment, support, refunds, disputes and reconciliation. Connect the audience and verify Mailchimp confirmations and a test issue. |
| Finance | Stripe test Checkout confirmed a $1 guest payment, $0.80 artist credit, $0.20 gross commission, $0.33 processing fee and −$0.13 platform net. | Verify payouts, refunds and reconciliation for exceptions. Approve seller terms, tax and shipping, the settlement merchant and the refund and dispute process before a live payment. |

Keep a provider-confirmed expiry rule for reservations. If a Checkout Session creation response is lost, recover with the same idempotency key. An unreconciled reservation belongs in staff review. Before live checkout, verify that an external sale or publication withdrawal can close a payable Stripe session, and that the buyer receives a refund when required. Verify cross-device guest order recovery through a verified address before offering it. [Stripe API idempotency](https://docs.stripe.com/api/idempotent_requests) · [Stripe refunds and disputes](https://docs.stripe.com/connect/marketplace/tasks/refunds-disputes)

The [owner setup checklist](../MVP-LAUNCH.md#owner-actions) lists the Stripe and Mailchimp dashboard fields, internal test inboxes and launch decisions.

The live public catalog currently sends `X-Robots-Tag: noindex, nofollow`. Decide when to open public discovery pages to search after the first permissioned artist catalog is published. Keep private intake and curator pages outside search. The production catalog API returned zero published artists when checked on December 6, 2026.

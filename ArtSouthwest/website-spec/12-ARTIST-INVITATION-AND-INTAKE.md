# Artist invitation and catalog intake

## Executive summary

The first campaign starts with 50 Taos artist prospects. Invite the permissioned audience to submit a profile and three to five available works. A single Mailchimp button takes artists to a branded invitation page. Artists can read how the feature works and choose to submit their work or request a call. Show the commission and delisting terms beside each artwork upload.

Save each completed field and validated asset into a private canonical database as the artist works. The future website reads only approved, published fields from the same database. Automate saving, validation, receipts, routing and publication after approval. Editors approve bios, artwork, rights and publication. A named team member returns calls. The MVP1 catalog can still select ten artists per city from a larger intake pool.

## December 16 rehearsal

The [isolated artist rehearsal](../SESSION_STATE.md#december-16-artist-account-and-checkout-rehearsal) adds a verified email account before intake. Staff approval sends a one-use link to the dashboard. The artist accepts the agreement for each work and completes Stripe test setup before publication. The dashboard shows listed works, sales, commission and Stripe balances. Artists report direct and gallery sales, pay the commission through Stripe and request removal of unsold work from this dashboard. The production journey below remains in place.

## Implementation

The [artist webform repository](https://github.com/Suede0619/asw_artist_webform) implements intake with React, Vite and Express. The [artist form](https://artist.artsouthwest.com/?campaign=taos-artists) stores submissions in Neon Postgres. A private Neon Object Storage bucket holds originals and previews. The [curator desk](https://curator.artsouthwest.com/) requires staff sign-in. The [public catalog](https://artsouthwest.com/) reads approved publications. The application keeps payments and checkout outside intake.

The invitation opens the artist profile directly. The artist enters their email on the same page as the bio. The form checks the address format at final submission. The artist can return in the same browser or save a private link for one use within 180 days. Configure a transactional sender for verified-email sign-in and mailed receipts. Collectors can browse without accounts. The reviewer enables publication after confirming publication consent, artwork permissions, artwork photo credits, seller routing, price and availability. The current rollout supports JPEG, PNG and WebP. Convert HEIC to JPEG for this release.

## Journey

```mermaid
flowchart TD
    A["Mailchimp invitation"] -->|"See the invitation"| B["Branded page with terms and checklist"]
    B -->|"Request a call"| C["Name, phone and permission to call"]
    C --> D["Save callback, queue owner and confirm"]
    B -->|"Start my submission"| E["Artist profile with email, bio and portrait"]
    E --> F["Three to five available artworks"]
    F --> G{"Images and required fields valid?"}
    G -->|"Needs changes"| F
    G -->|"Ready"| H["Review details, permissions and terms"]
    H --> I["Submit and show receipt"]
    E --> J["Save private draft"]
    F --> J
    J -->|"Return in the same browser"| E
    I --> K["Editor and seller review"]
    K -->|"Corrections needed"| J
    K -->|"Approval"| L["Publish cleared catalog fields"]
```

## Invitation page and form behavior

| Step | Presentation | Completion |
|---|---|---|
| 1. Invitation | Explain the art-first guide, the first edition, free submission, materials and what happens after submission. Show **Start my submission** and a quieter **Request a call**. | Record the selected path. No form account is needed to read the invitation. |
| 2. Callback | Ask for name, phone, permission to call, and optional best time or question. | Store the request, display confirmation and assign it once to a monitored queue. A callback grants contact permission for this request. |
| 3. Artist profile | Collect email alongside the bio, contact details and portrait. Show progress and labeled fields. | Create a private draft when the artist opens the profile. Save edits as they work and allow them to continue in the same browser. |
| 4. Work submissions | Use repeatable work cards with one image minimum. Show the listing terms after the seller details and before the photos. Require an acknowledgment for each work. | Between three and five complete, available works with valid images. The artist can add, remove, reorder and edit work cards. |
| 5. Review | Summarize what may appear publicly and what stays private. Let the artist correct each section. | Check the email format at submission. Record acknowledgments and their version. Confirm authority to submit each work and identify any representation or rights restriction. |
| 6. Receipt and editorial review | Show a reference number and send a receipt when email is configured. Let the artist report a sale, correction or withdrawal. | Queue for editorial review with status and owner. An approved catalog record appears only after the publication check. |

Mobile is the primary acceptance surface. Use an ordinary file-picker control, visible field labels, keyboard operation, inline errors and an error summary. Retain completed fields when an upload fails. Support a secure email resume link, expiry, reissue and progress through the draft. The submitting artist can review, reopen an authorized change request or withdraw. Define retention, deletion, backup and who can recover draft data before launch.

## Artist and artwork fields

| Record | Required for submission | Optional or conditional |
|---|---|---|
| Artist | Display name, private email, private phone, public locality and state, short bio and portrait. | Pronouns, website, public contact link, studio visit information if invited and verified. Collect any legal or payout identity later through the seller process. |
| Work | Title or explicit untitled label, short narrative, medium, height and width, depth when applicable, dimensions unit, price, currency, available status, one image, credit, rights declaration, and whether artist or gallery handles the sale. | Year, edition and edition size, framed size, installation notes, additional images, alt-text suggestion, pickup/shipping context, location of work and gallery contact where authorized. |
| Permissions | The artist confirms permission to submit each work and its photos for review. Capture the scope of any proposed public use and who can grant it. Record the version of the disclosure the artist read for each work. | Restrictions, expiration, credit requirements, approvals from galleries or photographers, and separately documented agreement to sell through the site. Marketing opt-in is separate and optional. |

Validate positive prices, allowed currency, units and required depth for three-dimensional work. Keep retail price, availability and last confirmation time on each record. An interested artist can submit without accepting live selling terms. A representing gallery or price conflict goes to review. Collect no payment or banking information in this form.

## Image requirements

The artist uploads a portrait and can replace or remove it while editing. The form assumes the artist can share the portrait and asks for no separate permission or credit. Artist pages, curator previews and weekly features show portraits without captions. The site uses the artist’s name as fallback alt text.

Every image, including the portrait and any additional detail photos, must be **at least 1,080 pixels on the longest side**, measured from the decoded image after orientation. A 1,080 × 720 image qualifies. A 1,079 × 1,079 image does not. A browser check gives quick feedback, and server-side decoding enforces the requirement before acceptance. Never upscale a rejected file to make it qualify.

Support JPEG, PNG and WebP. Support HEIC on iPhone only if the server can decode, validate and create a preview reliably. If the format fails, explain how to upload a JPEG. Set a documented file limit and reject malformed content. Save originals in private object storage. Generate public derivatives with metadata stripped and orientation corrected. Keep photographer credits and permissions with each artwork photo. Show progress, per-file retry and a thumbnail. Use authenticated or short-lived asset URLs for drafts. The public site serves only approved derivatives.

## Database, automation and review

| Data | Purpose | Access pattern |
|---|---|---|
| Application and profile versions | Draft ID, campaign, status, timestamp, private contact, profile fields and changes. | Artist with a browser session or an expiring resume link, and assigned staff. |
| Works and media | Linked work IDs, assets, availability, price, provenance, review status and publication fields. | Draft access for artist and staff. Website reads only approved versions and media. |
| Permissions and decisions | Permission type, scope, version, evidence, reviewer and time. | Staff record approval, restriction, change or withdrawal with an audit history. |
| Callback and notification queue | Contact request, assigned owner, status, receipt and retry record. | Staff queue and transactional delivery only. |
| Public catalog view | Current published profile, work and asset fields. | Read-only access from the future website. Exclude private email, phone, drafts, originals, internal notes and rights evidence. |

Save field updates as the artist progresses through an authenticated draft. Use a stable submission ID, idempotent save and final-submit operations, and version checks for concurrent edits. Show save failures and offer retry without clearing the form. Final submission checks the latest persisted fields and accepted uploads, records the submitted version and queues it for review. Queue one receipt when transactional email is configured. Give automated notifications a retry limit and a staff alert for repeated failures. An editor approves the public snapshot. A later correction creates a reviewed version. An urgent sale or withdrawal can suspend the public entry without deleting the private history.

Automated pipeline for launch. Form to canonical records and private object storage, then review queue, then approved publication state, then site read. The release needs a production-capable backend and access controls. The current static prototype can demonstrate the journey using fictional records. See the [technical specification](06-DATA-TECHNICAL-AND-CONTENT-SPEC.md) for the catalog integration boundary. Use Mailchimp for the permissioned invitation and audience preferences. Use transactional messages for draft links and receipts. Do not push contact details or uploaded assets into a public repository.

## Form and agent publication workflow

The artist form and a future invitation-linked onboarding agent use the same drafts, upload validation, permissions and review queue. The agent guides contributors through required fields and uses the form's upload and consent controls. For an existing listing, the invitation grants edit access to that listing and opens a proposed revision. The contributor reviews the proposed public content before submitting.

Staff approve a specific revision. The service records the decision, exposes approved fields and image derivatives through the public catalog, and refreshes affected pages automatically. Originals and private contact details stay in staff storage. For ordinary edits, the last approved revision remains visible during review. Keep the existing immediate removal controls for sold work and withdrawals.

First connect the approved artist feed and private media to the catalog. Then pilot guided artist and artwork additions and updates. Extend the same review workflow to galleries, experiences, food and lodging with category-specific fields. The visitor concierge reads published catalog records and generates itineraries. Its tools have read access to approved visitor information.

## Release acceptance

- A recipient can reach the branded HTTPS page from a Mailchimp test message, read the offer with images off, and choose either path.
- One callback submission creates one queue item. A repeated send or a refresh does not create a duplicate. The owner can acknowledge, complete or close it.
- An artist can open the profile on a phone, enter email with the bio, replace one failed image and submit three to five works. Save and exit returns to the saved step in the same browser. With email delivery configured, a private link also opens the draft on another device. A second submission click retains one application and one receipt.
- The database records submitted text, assets, commission acknowledgment and permissions against the correct profile and works. A reviewer can request one correction and then approve the new version.
- A public request cannot retrieve a draft, contact field, upload token, original media or unapproved work. A withdrawal or sold status updates public output. Track how long the update takes.
- An operator can review stuck uploads, unprocessed notifications and stale applications without needing a spreadsheet export. A tested backup restores required records and their media references.

## Commission and rollout

ArtSouthwest earns **20% of the artwork sale price** whenever a listed work sells, including when the artist finds the buyer or a gallery closes the sale. Exclude separately stated tax and shipping. A gallery’s own fees do not reduce the commission. Submission is free.

The artist reads the disclosure when uploading each work. The private record preserves the version they saw. After approval, the artist accepts the seller agreement for each work in a single list. The [rehearsal dashboard](../SESSION_STATE.md#december-16-seller-agreement-and-commissions) then shows the inventory and offers two actions per listed work.

- **Delist / Sold** removes the work immediately. The artist reports the actual sale price before gallery fees, reviews the 20% commission and pays through Stripe. Canceling payment leaves the balance due. The artist can resume payment under **Sales and payouts**.
- **Delist / Not sold** starts a 90-day waiting period when ArtSouthwest receives the request. The dashboard shows the removal date. The work stays listed and the 20% commission remains in effect during the wait. Reporting a sale ends the wait. An artist cannot bypass the wait by withdrawing the profile.

The [payment specification](14-STOREFRONT-AND-STRIPE.md#money-and-cart-choices) covers fees, tax, small balances and verification. Public intake records the terms. Staff continue to handle public removal requests and urgent rights issues. The dashboard and payments run only in rehearsal.

1. **Test the experience.** Use three to five fictional works and a callback. Test iPhone, desktop and keyboard; resume a draft; reject a 1,079-pixel image; accept a 1,080-pixel image; and retry an interrupted upload and repeat submit.
2. **Prepare the pilot.** Assign the artist inbox, callback queue, editor and rights reviewer. Confirm terms, permissions, the test URL and a working unsubscribe footer. Seed the catalog with reviewed records only. Verify that private fields and images cannot appear in the public view.
3. **Send to the permissioned audience.** Use the public HTTPS form URL, a campaign-level source tag and documented subscription permission. Avoid placing a recipient’s email or phone in any URL. Use secure resume tokens only from the draft recovery channel. [Mailchimp permission guidance](https://mailchimp.com/help/the-importance-of-permission/).
4. **Measure the two conversions.** Track delivered invitations to unique form visits, then form visits to starts and callbacks. Track starts to completed submissions, valid asset count, callback follow-through and submission-to-approved-profile rate. Use aggregate counts where possible. Treat email opens as secondary and keep contact data out of analytics.
5. **Reuse the intake.** Add gallery and other city workflows after artist intake proves the review queue, permissions and catalog feed. Add live inventory or checkout through the [staged release roadmap](11-MVP-RELEASE-ROADMAP.md).

The catalog builder owns implementation and automated checks. The city lead owns the invitation relationship and approves the callback coverage. Editorial owns content and asset review, and the project lead owns the live release decision.

## How staff verify and publish submissions

The artist receives a reference when submitting. Staff open the private review desk, search by that reference and review the profile, portrait, artwork photos, prices, availability, artwork credits and permissions. Staff confirm clearance and choose **Publish**. The website reads the resulting public version on its next catalog request. Artist email, phone, internal notes and original images remain private. An artist’s sale report or withdrawal removes the affected work or profile from the public catalog.

Neon Postgres holds the submissions and media metadata. Private Neon Object Storage holds the original files and previews. Use the review desk for normal operations. For a technical check, compare `applications`, `assets` and `publications` in Neon Console on the branch the form is using. See the [deployment runbook](https://github.com/Suede0619/asw_artist_webform/blob/main/DEPLOYMENT.md).

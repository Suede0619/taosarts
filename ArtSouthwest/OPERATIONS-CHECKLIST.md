# ArtSouthwest production checklist

Start with the steps below. Track each item as **Ready**, **In progress**, **Blocked**, or **Done**. A step is done when you can point to the evidence in its exit check. A round can have several people working at once. Keep one person accountable for accepting each release.

Use the [release roadmap](website-spec/11-MVP-RELEASE-ROADMAP.md) for priorities, the [branch review](SESSION_STATE.md#december-4-production-rounds-and-branch-review) for the code baseline, and the [UX flows](website-spec/13-ACCOUNT-STUDIO-AND-CHECKOUT-FLOWS.md) for the designs. Keep artist permissions, contact details, credentials, and unredacted meeting notes in the appropriate private records.

## Start now. Your first working session

- [ ] **Open one release tracker.** A private Markdown note or your existing tracker is enough. Make columns for task, owner, next action, status, blocker, and evidence. Add one row each for staging setup, artist clearance, editorial ownership, transactional email, and catalog/intake release. Use the template below.
- [ ] **Confirm who can do the next five things.** Identify the person who can approve the release, the builder with Render and Neon access, the curator who can approve artwork, the editor who can correct calendar listings, and the person who can verify email and Mailchimp settings. One person can cover several roles. List unassigned roles as open.
- [ ] **Capture the current release pair.** Ask the builder to open the production Render deployment and record the intake commit, the bundled catalog commit, and the last successful deploy. Compare them with the November audit pair, intake `ce2667f` and catalog `dd7e0ac`. Record any difference before scheduling a merge.
- [ ] **Pick the first artist to publish.** Start with an artist who has already said yes or whose material is in review. Pick two works whose image rights, ownership, public details, and inquiry route can be confirmed. Choose a second artist or work as a fallback. Track the missing item for each piece and who can supply it. Start with a publishable example while working toward the 10-artist target in each city.
- [ ] **Prepare the first editorial sample.** Select one exhibition and one timed event or opening in each city. Record the venue’s source, local date and time, admission, correct visitor link, image permission, and who will handle changes. Keep the exhibition run and timed opening as separate records.
- [ ] **Hand off the staging request.** Use the short brief below. Ask the builder to return a staging URL for each surface, the exact code pair, and a checklist result. Put a review on your calendar once staging ownership is confirmed.
- [ ] **Retrieve the latest meeting summary.** Export or paste the latest meeting summary into a private project record. For each idea, write the visitor or artist problem it addresses, what was agreed versus suggested, and the smallest test. Put ideas that help approved art, usable visits, or editorial reliability into the first relevant round. Queue new paid offers, partnerships, or extra channels for later evidence and review. The latest linked summary was unavailable during the branch review.

**Builder brief to copy**

> Prepare a paired ArtSouthwest MVP2 staging release from the current `mvp2/editorial-calendar` branches in the catalog and artist intake repositories. Record both full SHAs and the current production pair. Resolve the intake catalog-pin conflict using the exact staging catalog SHA. Use isolated data, private test uploads, and staging hostnames. Start with editorial pages and forms enabled and jobs, actual sending, and payments off. Return the staging URLs, migration and rollback results, and any failed visitor or curator journeys. Schedule production deployment after review.

**Tracker template**

| Task | Owner | Next action | Status | Evidence or blocker |
|---|---|---|---|---|
| Stage the MVP2 pair | Builder | Record current production pair and check staging access | Ready | Full SHAs and URLs go here |
| Publish first artist | Curator | Check permission and inquiry route for two works | Ready | Approved profile and work URLs go here |
| Rehearse the calendar and roundup | Editor | Verify an exhibition and timed event in each city | Ready | Source links and internal issue go here |
| Verify transactional email | Operations | Send a staging recovery message and exercise expiry | Ready | Record result without recovery links or addresses |
| Accept the release | Project lead | Review evidence, risks, and rollback | Ready | Record decision and date |

## Round 1. Finish the catalog and stage MVP2

1. [ ] **Check both independent repositories.** Run the read-only commands below from this folder. Compare local refs with GitHub and inspect any existing changes before switching branches. The audited feature pair was catalog `9d6d6b9` and intake `bc4d0c9`. Use current full SHAs for the rehearsal.

   ```bash
   git -C ArtSouthwest-website status --short --branch
   git -C artist_webform status --short --branch
   git -C ArtSouthwest-website log -1 --oneline mvp2/editorial-calendar
   git -C artist_webform log -1 --oneline mvp2/editorial-calendar
   git -C artist_webform diff main mvp2/editorial-calendar -- catalog-release.txt
   ```

2. [ ] **Create the paired staging candidate.** In a review branch, integrate the latest intake `main` into the editorial change set and resolve `catalog-release.txt` to the full SHA of the tested catalog candidate. The audited catalog branch includes the production venue contact fixes. Verify they are present in the pair you test. Record the previous release as the rollback pair.
3. [ ] **Configure staging isolation.** Use a separate Render environment, Neon branch or project with fictional data, a private test bucket, and staging hostnames for catalog, artist intake and staff review. Set the three origin variables and check the staged catalog pin. Verify the database target and storage before running migrations. Apply the versioned migrations using the intake runbook and rehearse rerunning them and restoring from the staging backup. Record provider settings by name and status only. [MVP2 staging runbook](https://github.com/Suede0619/asw_artist_webform/blob/mvp2/editorial-calendar/MVP2-EDITORIAL-SCOPE.md)
4. [ ] **Check the staged surfaces.** Load `/healthz`, switch cities, open a venue and artist detail, use the Taos planner, start artist intake, and sign in to curator review. Start with `EDITORIAL_ENABLED=1` and leave jobs, newsletter sending, and payment credentials disabled. Check desktop, narrow phone, keyboard navigation, and account and form error messages.
5. [ ] **Rehearse artwork publication.** Submit a fictional artist and two fictional works. Recover the draft by email, reject one image or field, send the submission back for correction, then approve and publish. Check that an anonymous visitor sees only approved content and derivatives. Withdraw a work and verify that the catalog updates. Check actual seller versus gallery representation, permissions and inquiry URL before publishing real work.
6. [ ] **Rehearse calendar corrections.** Submit an event with a permitted photo. Verify that the draft and original photo stay private. Approve, change the time, mark the event canceled, and let a fixture expire. Confirm that expired entries leave the rolling calendar and retained links explain their status. Check source duplicates, both cities, and the date boundary in Mountain Time. Enable staged discovery jobs only once manual review works, and exercise source failure and model fallback.
7. [ ] **Verify recovery and rollback.** Test transactional sender delivery, expired links, resumed drafts, and staff separation. Record how to restore the known code pair. Confirm that migrations are compatible with that rollback or document the tested recovery procedure before release.

**Round 1 exit:** Record the exact tested pair and staging URLs. Demonstrate one complete artist publication or withdrawal, a calendar correction, a delivered recovery email, and a usable restore or rollback path. Keep failures visible in the tracker with an owner.

## Round 2. Release editorial and establish a cadence

1. [ ] **Accept the release as a pair.** Review staging results with the builder and editor. Merge the reviewed catalog change first. Update the intake pin to the exact merged catalog SHA and smoke-test that final bundle before deploying. Verify the deployed pair, three health checks, both city calendars, artist intake and curator access. Use the rollback procedure if a critical route, upload, or review action fails.
2. [ ] **Run the calendar.** Give the editor a review window and a backup. Agree how to verify dates and rights, handle broken sources, and correct cancellations. Run consecutive editorial rehearsals across both cities. Give galleries and venues stable links they can choose to share.
3. [ ] **Test ArtSouthwest Weekly.** Configure a verified sender and an internal Mailchimp test audience. Generate one unsponsored issue from approved records and a cleared artist profile. Review the subject, links, mobile layout, plain-text copy, opt-in and unsubscribe. Test that a failed send or rerun leaves one campaign and one archived issue. Move to public sending after the editor and sender workflows are ready and the audience has consented.
4. [ ] **Create the first audience report.** Record approved artists and works, calendar visits, signups, clicks to works and events, and time spent preparing an issue. Use these measures to decide which stories and routes deserve more effort. Keep sponsor readiness on a separate test checklist.

**Round 2 exit:** The calendar has a named operator and correction path. The team can review, send, and reconcile an unsponsored issue. The project lead has approved the scope of public sending.

## Round 3. Add accounts, saved artwork, itineraries and Artist Studio

1. [ ] **Review five prototype journeys.** Walk through saving an artwork while signed out, signing in from a partially built art walk, reopening a plan on another device, claiming an earlier artist application, and marking a piece sold. Review the result on a phone and using keyboard navigation. Use the [UX flows](website-spec/13-ACCOUNT-STUDIO-AND-CHECKOUT-FLOWS.md) as the screen checklist.
2. [ ] **Prove sign-in in staging.** Confirm whether the existing Neon setup can support managed auth, verify transactional sender delivery, and create two test accounts. Verify code expiry and resend, session restoration, sign-out, origin checks, and server-side access by account and role. Keep current artist recovery and staff sign-in available during the transition.
3. [ ] **Build visitor saves and plans.** Add the heart action, save confirmation and Undo. Sync by stable artwork ID and prompt before importing existing device saves. Create named plans with ordered stops, open/edit/duplicate/delete, and a clear refresh when hours or stops change. Keep a draft through sign-in and return the visitor to it.
4. [ ] **Build artist ownership and inventory tools.** Attach applications to verified accounts through recovery or staffed claim. Offer add, edit, upload, hide, archive, and mark sold. Preserve the approved public version while substantive edits are reviewed. Apply immediate availability updates where needed. Test two artists with separate applications and verify one cannot edit the other’s inventory or view private uploads.
5. [ ] **Add account support.** Define how staff handles sign-in and ownership issues, requests for export and deletion, and profile updates. Verify account deletion or requests affecting old orders with the retention owner before launch. Track sign-in completion, repeat use of saved items, successful claims, and artist time to publish.

**Round 3 exit:** A visitor can save art and a walk, reopen both on a second device, and keep a plan through sign-in. An artist can claim a profile and maintain their own pieces while staff retain publication control.

## Round 4. Make visits and art inquiries useful

1. [ ] **Publish one curated art walk as a reference.** Confirm stop order, hours, visit length, travel time, and known accessibility and practical group details. Link to official venue pages. Label estimates and provide a fallback when a place is closed.
2. [ ] **Test with real visitor tasks.** Ask a visitor to find a work to see in person and a small group to assemble a workable half-day. Watch where they hesitate or leave. Fix misleading hours, navigation, or inquiry links before adding features.
3. [ ] **Rehearse Santa Fe and the human handoff.** Verify a Santa Fe route with the same checks as Taos. Separate saved plans from reservations. Test obtaining a seller-confirmed viewing or quote, including who replies and how long the reply takes. Record what the seller can actually offer for pickup or shipping.

**Round 4 exit:** People can use a route in either city and distinguish opening hours from a confirmed appointment. Staff can handle and track the first seller inquiries.

## Round 5. Pilot art checkout with one seller per order

1. [ ] **Make the seller and finance decisions.** Select a small authorized seller cohort and readily fulfillable pieces. Agree who sells, who handles tax and refunds, who pays Stripe fees, how shipping and damage are handled, and how the current proposed 20% platform commission is calculated and disclosed. Choose the Connect charge configuration after documenting those responsibilities. [Commerce specification](website-spec/05-COMMERCE-PRICING-AND-OPERATIONS.md)
2. [ ] **Build artist payouts.** Add a studio setup action that opens Stripe Connect onboarding. Test completion, resuming an expired link, missing verification, and later payout restrictions. Display the correct status on return. Confirm that gallery-represented and ineligible works retain their proper inquiry paths.
3. [ ] **Build buyer checkout.** Show the actual seller, artwork, pickup or shipping, applicable tax and total before payment. Create the individual order and inventory hold on the server, then open hosted Checkout. Allow guest checkout and optional Link where available. Provide signed-in order history or a verified guest order claim, and permit safe retry after checking order and inventory status.
4. [ ] **Exercise the difficult cases in test mode.** Run two simultaneous attempts on one work, expired holds, failed and canceled payments, late and repeated webhooks, outside sales, refunds, restricted payouts, and checkout completion when the buyer closes the browser. Confirm one paid inventory outcome, matching orders, and a clear buyer and artist status for each case.
5. [ ] **Reconcile and rehearse support.** Walk one order through receipt, pickup or tracked delivery, settlement, and a test refund. Reconcile artwork subtotal, tax, shipping, commission, Stripe fees, refund and artist payout. Confirm who responds to buyer questions and who can pause purchases if a seller or provider is unavailable.
6. [ ] **Approve and open the limited pilot.** Turn on checkout for agreed inventory only after the technical and operational evidence is accepted. Check the first purchases individually, review buyer support effort and artist proceeds, and pause expansion until the pilot is stable.

**Round 5 exit:** Staff can trace an order from availability to payment, delivery and payout, and can resolve a refund with a complete record. Sponsorship has its own terms, Stripe test and release decision.

## Round 6. Decide what to scale

- [ ] Review approved art coverage, repeat visits, useful itineraries, inquiry response time, completed art sales, artist proceeds, refunds and staff hours.
- [ ] Pick one improvement with an owner and an observable result. Options include more artists, a second set of curated walks, one sponsored issue, a tested provider booking link, or another city with local editorial coverage.
- [ ] Record the next test, the cost the team can support, and the result that would justify continuing. Review ideas for paid itineraries, multi-seller checkout, and regional expansion against the core service first.

**Every release review:** Record the decision, exact deployed pair, environment, checks, owner for each follow-up, and rollback or support contact. Put the dated summary in the [session handoff](SESSION_STATE.md).

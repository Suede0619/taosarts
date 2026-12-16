# ArtSouthwest: shows, platform and website

Start with [what’s next](NEXT-STEPS.md). The [operations checklist](OPERATIONS-CHECKLIST.md) holds the working details and release checks, and [access needed](ACCESS-NEEDED.md) lists the account actions for the project lead.

The [artist invitation and intake brief](website-spec/12-ARTIST-INVITATION-AND-INTAKE.md) defines the Taos campaign, participation form and catalog publishing workflow. The [artist webform](https://github.com/Suede0619/asw_artist_webform) implements artist intake as a separate service.

The [public catalog](https://artsouthwest.com/), [artist submission form](https://artist.artsouthwest.com/?campaign=taos-artists) and [curator desk](https://curator.artsouthwest.com/) use the same Neon-backed publishing workflow. The curator desk requires staff sign-in.

The [production rounds](website-spec/11-MVP-RELEASE-ROADMAP.md#production-rounds--december-4-2026) sequence catalog readiness, the calendar, accounts, artist tools, checkout and expansion. See the [branch review](SESSION_STATE.md#december-4-production-rounds-and-branch-review) and [account, studio and checkout design](website-spec/13-ACCOUNT-STUDIO-AND-CHECKOUT-FLOWS.md).

The [release audit](SESSION_STATE.md#november-26-mvp1-and-mvp2-release-audit) records the verified venue counts, artist publishing status, live planner mode and MVP2 staging requirements.

The [November 21 findings](research/07-Calendar-Editorial-and-Artist-Intake-2026-11-21.md) update the two-city plan with calendar and editorial tests, practical studio visit details and the first confirmed artist intake.

A collection of anonymous foundational documents, research, ideas and proposed plans to help Taos artists sell art, remain in the community and reach a wider public. The current direction is a year-round curated art and destination platform as the core business, with festivals and events supporting discovery, relationships and visits. The [MVP1 website scope](website-spec/10-MVP1-WEBSITE-SCOPE.md) pairs Taos and Santa Fe catalogs with a first Taos itinerary prototype. Public documents assign responsibilities by role and omit personal attribution.

**Research prepared October 19, 2026. Strategy/operating alignment October 23. Writing review October 24. Folder organization October 25. Day one: November 1, 2026. Year one: November 1, 2026–October 31, 2027.** These working proposals have no festival approval and promise no sales.

[Current project baseline](PROJECT-BASELINE.md) records the common timeline, pre-kickoff dates, current website decisions and the distinction from older financial illustrations. November 1 starts the project. Launch and billing need separate decisions.

The [November 18–19 meeting synthesis](research/06-Platform-Scoping-2026-11-19.md) describes two proposed ways into the site, a Taos itinerary test, artist education through a blog and newsletter, and open product and business decisions.

**October 25 discussion package:** start with [the buyer-led service pivot](planning/11-Website-Pivot-Collector-and-Visit-Service.md), then [personas, pitches and timing](outreach/README.md). It also includes a broad Taos arts directory, AI/trust guidance and [Art as Teacher Foundation research](research/05-Art-as-Teacher-Foundation-2026-10-25.md). The pivot is a recommendation for review, with existing models and prototype unchanged.

## Folder map

| Folder or document | Contents |
|---|---|
| [PROJECT-BASELINE.md](PROJECT-BASELINE.md), [PROJECT-FOUNDATIONS.md](PROJECT-FOUNDATIONS.md) | Controlling decisions, timeline and anonymous concept foundations. |
| [planning/](planning/01-PRD-and-Business-Plan-2027.md) | ArtSouthwest show and platform business plans, sales, operations, funding, hiring and roadmap. |
| [research/](research/04-Source-Register-and-Open-Questions.md) | Taos arts history, event comparisons, partnerships, source register and open questions. |
| [website-spec/](website-spec/README.md) | Website scope, design, commerce, candidate data and prototype review. |
| `ArtSouthwest-website/` | Local website source checkout. Independent Git repository, ignored by ART. [Source on GitHub](https://github.com/Suede0619/sw-arts-website). |
| `artist_webform/` | Independent checkout for artist intake, curator desk, uploads, the public feed and the Render service. [Source on GitHub](https://github.com/Suede0619/asw_artist_webform). |
| `ArtistsInvitational/` | Local invitation material and exports. |
| [data/](data/README.md), [tools/financial_model.py](tools/financial_model.py) | Public research tables, legacy festival model inputs/outputs and model generator. |
| [templates/](templates/Weekly-Scorecard.md) | Reusable intake, partnership, seller, buyer and reporting forms. |
| Shared [TEAM/](../TEAM/README.md) | Internal member folders and central operations across ArtSouthwest and Denver. The [operating method](../TEAM/OPERATING-METHOD.md) describes the shared records. |
| `private/` | ArtSouthwest source archives. Git excludes the entire folder. |

The separate [Denver Energy Center art festival workflow](../Denver/README.md) holds its own research, Common Altitude proposal, program and pitch decks. [The ART workspace index](../README.md) links both workflows.

## Main documents

| Document | What it provides |
|---|---|
| [Platform strategy and starter brand brief](planning/10-Platform-First-Strategy-and-Brand-Brief.md) | Short current onboarding brief: platform-first direction, inclusive full-spectrum art, Taos v1, correct listing illustration and a brand scope to agree before work. |
| [People, meetings and commitments. Operating method](../TEAM/OPERATING-METHOD.md) | One private people register and central activity log. Public foundations remain anonymous. Named records, correspondence and NDA portfolios are local-only, outside public Git. |
| [ArtSouthwest website. Specification and prototype review](website-spec/README.md) | Two-city release scope, Taos planner, artist intake and the approved design reference. [Catalog source](https://github.com/Suede0619/sw-arts-website) · [Design preview](https://suede0619.github.io/sw-arts-website/) |
| [Foundations and ideas](PROJECT-FOUNDATIONS.md) | Anonymous concept brief covering artist livelihoods, a selective guide, referral networks, education, AI, funding and unresolved decisions. |
| [PRD and business plan](planning/01-PRD-and-Business-Plan-2027.md) | Mission, audiences, offers, business model, outcomes, governance, and launch conditions. |
| [Financial model and targets](planning/02-Financial-Model-and-Targets.md) | $1m / $3m / $5m art-sales scenarios, artist shares, operating budget, break-even and cash risk. |
| [Founder compensation and hiring. Three scenarios](planning/09-Founder-Compensation-and-Hiring-Scenarios.md) | Anonymous proposals for founder pay, ownership/profit sharing, additional revenue, cash buffers and evidence required before hiring. Separate from the legacy festival model. The parties have agreed no compensation or split. |
| [Roadmap and first 90 days](planning/03-Twelve-Month-Roadmap-and-First-90-Days.md) | Dated tasks, proposed owners, decision gates, and a manageable pilot. |
| [History and economics](research/01-Taos-Fall-Arts-History-and-Economics.md) | Taos art history, festival milestones, annual organizational finances, missing sales/attendance evidence, and decline hypotheses. |
| [World benchmarks](research/02-Global-Festival-Benchmarks.md) | Sixteen event models, comparable numbers and their limits, lessons for sales and public enjoyment. |
| [HeyTaos and regional partnerships](research/03-HeyTaos-and-Regional-Partnerships.md) | Corrected identity, published advertising offer, complementary roles, and a measurable pilot proposal. |
| [Sources and open questions](research/04-Source-Register-and-Open-Questions.md) | Source links, evidence quality, unresolved claims, and what the 2026 festival archive needs to answer. |

## Evidence and financial assumptions

Public sources establish the festival's history and an organizational financial record, but **not a reliable annual series of total artwork sales or unique attendance**. Unknowns are left unknown. The outstanding 2026 festival archive could help reconstruct the baseline.

The older commission-bearing financial illustration models **$3m completed art value**, with a proposed **$1.98m artist share before production costs/tax**, **$579,000 operating income**, and **$485,000 operating expenses**. These are assumptions to test. The low case has a deficit. Even an annually profitable case can run short of cash before festival sales arrive. Artist balances cannot finance operations.

The current artist intake discloses a **20% commission on any sale while listed** and 90 days’ notice for delisting at each artwork upload. The live catalog refers inquiries to the approved seller. Checkout, artist payouts and fulfillment need their own release review. Keep the historical illustration separate from the platform budget. [Artist intake scope](website-spec/12-ARTIST-INVITATION-AND-INTAKE.md) · [Commerce scope](website-spec/05-COMMERCE-PRICING-AND-OPERATIONS.md)

**Deadline status as of October 24:** the New Mexico Arts conditional advance-review deadline of **October 23, 2026, 11:59pm Mountain has passed**. Authorized-applicant eligibility and submission status remain unknown. The previously researched FY28 request is $5,000, with eligibility, match, public-program and reimbursement conditions. The published final deadline is December 18. This is separate from Denver funding. [Funding plan and official links](planning/07-Funding-and-Sponsorship-Plan.md).

## Execution modules

- [Collector acquisition and sales](planning/04-Collector-Acquisition-and-Sales-Playbook.md)
- [Festival operations, artist equity, governance](planning/05-Festival-Operations-Artist-Equity-and-Governance.md)
- [Product, data and AI specification](planning/06-Product-Data-and-AI-Specification.md)
- [Funding and sponsorship](planning/07-Funding-and-Sponsorship-Plan.md)
- [Experiments and new ideas](planning/08-Experiments-and-New-Ideas.md)

## Working tools

Use private copies for actual personal, financial, contractual, or donor information:

- [2026 archive intake](templates/2026-Archive-Intake.md)
- [Partnership memorandum outline](templates/Partnership-MOU-Outline.md)
- [Artist/seller agreement checklist](templates/Artist-and-Seller-Agreement-Checklist.md)
- [Buyer brief](templates/Buyer-Brief.md)
- [Weekly scorecard](templates/Weekly-Scorecard.md)
- [Data definitions and downloadable tables](data/README.md)
- [Generated model results](data/model-results.md)

Recalculate the model with Python 3, standard library only, from `ART/ArtSouthwest/`:

```sh
python3 tools/financial_model.py
```

From the ART repository root, use `python3 ArtSouthwest/tools/financial_model.py`.

## Repository and writing rules

Follow [WRITING-GUIDE.md](../WRITING-GUIDE.md) for prose, headings, labels and presentations.

New sessions should begin with the shared [ART instructions](../AGENTS.md), this workflow's [AGENTS.md](AGENTS.md), and the dated [session handoff](SESSION_STATE.md), which record completed work, key assumptions, validation, and unresolved inputs.

This repository is **public**. Ignored `private/source/` preserves the original meeting notes unchanged. Shared member material, team meetings and the central people/activity registers now live under `ART/TEAM/`, with named records excluded by the tracked `.gitignore`. These records and NDA files do not sync through public GitHub. Future confidential project archives belong under `private/` or in an appropriately controlled document store. Public documents contain business contact details supplied for House of Fire, research, planning assumptions, and empty templates. They do not include buyer lists, bank records, or private sales ledgers.

`ART` is an independent Git repository linked to [Suede0619/taosarts](https://github.com/Suede0619/taosarts). The surrounding Taos workspace remains separate. See [contribution and update guidance](../CONTRIBUTING.md) before adding sources or future documents. Third-party images, text, logos, and records require their own permission. Linking a source does not grant reproduction rights.

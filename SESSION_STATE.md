# Arts workspace handoff

## December 6 folder-level agent guidance

The ART instructions now identify the initial research baseline and the boundary with the parent Taos repository. ART remains the entry point for ArtSouthwest, Denver, and TEAM when opened directly. The existing workflow and website agent files retain their project-specific guidance.

## November 23 ArtSouthwest rename

The public project documents live in [ArtSouthwest](ArtSouthwest/README.md). The catalog and artist intake keep their independent GitHub repositories. See the [ArtSouthwest handoff](ArtSouthwest/SESSION_STATE.md#november-23-naming-update) for the checkout paths and preview status.

## October 25 agent-history updates

Added dated project histories to the root [agent instructions](AGENTS.md), [Southwest Arts](ArtSouthwest/AGENTS.md), [Denver](Denver/AGENTS.md), the Common Altitude and summer research instructions, the website specification instructions, and [TEAM](TEAM/AGENTS.md). The histories trace early Taos research, the platform-first strategy and prototype, Denver's separate research and proposal stages, the October 25 workflow split, and shared-team organization. They distinguish historical proposals from current scope and approvals. No models, website source or private records changed. All seven AGENTS files have valid local links; `git diff --check` passes.

## October 25 audience and pitch package

The [Southwest Arts outreach package](ArtSouthwest/outreach/README.md) covers 23 decision roles, product-specific pitches, social and business timing, 11 audience-grouped thirty-second scripts, AI trust/environment questions and a 117-record Taos entity directory. The [recommended service pivot](ArtSouthwest/planning/11-Website-Pivot-Collector-and-Visit-Service.md) makes a buyer's request the leading offer: prepare a useful brief, select permissioned work and arrange a seller-confirmed next step. It tests funded service delivery rather than selling directory positions. This is a proposal, not adopted pricing, a validated business or a production build.

[Art as Teacher](ArtSouthwest/research/05-Art-as-Teacher-Foundation-2026-10-25.md) has a separate first-party brief: founded in 2025, institution building now, first events planned for 2027. A possible contribution begins with its education/art mission and a small approved digital encounter. No funding, endorsement or partnership is established. The roster distinguishes first-party identities from network listings, conflicting/historical leads and supplied details; it is not an exhaustive census of active businesses.

The [Denver outreach package](Denver/outreach/README.md) separately covers 16 roles, readiness/timing and nine audience-grouped short pitches. Site authority, construction compatibility and a bounded feasibility process precede participation or sponsorship offers. Regional Southwest shows and Denver retain separate scope, budgets and approvals.

Named intake, role boundaries and draft conversations remain in ignored TEAM records. Public writing uses anonymous project roles. No messages were sent. Validation covers 157 Markdown files and 713 local references with no broken paths or anchors, persona/pitch coverage, directory IDs/evidence labels, script lengths, 46 source hashes and Git exclusions for 175 private TEAM files. All public local links have targets in the public repository. Financial inputs/outputs and the independent website retain their contents. The previous prototype verification below remains the latest runtime check; no new deployment forms part of this document work. Baseline: `98b8b18`.

Before a real pilot, identify a funded operator, obtain seller and buyer permissions, test demand and effort, and agree scope and continuation criteria. The digital production role does not automatically include selling, curation, guest coordination or event operations.

## Link and prototype verification

The subsequent user request asked for a full link/display check, then add, commit and push. [The verification record](WORKSPACE-VALIDATION-2026-10-25.md) records the results against document baseline `4001f53` and website source `6a70379`. All 627 initial local references resolve, including heading anchors and links needed by a fresh clone. The website's static checks and all nine browser tests pass from its new location. All 64 pages render locally and live at desktop and phone sizes, with no runtime errors, failed site responses, missing images or horizontal overflow. All 17 published files match local bytes. Live desktop/phone screenshots pass visual review.

GitHub file trees match the baseline local repositories. The existing Pages workflow's validation and deployment jobs report success. No software or link repairs were necessary. This update adds verification documentation and handoff/index links only. Detailed local evidence stays ignored under `private/validation-2026-10-25/`. Team records, research/model assumptions, website source and deployment settings retain their prior contents.

## Shared team correction

The user's subsequent October 25 instruction confirms one internal team across both projects. Shared member folders, the people register, central activity log, meetings and drafts now live in [TEAM](TEAM/README.md). [TEAM/AGENTS.md](TEAM/AGENTS.md) and [the operating method](TEAM/OPERATING-METHOD.md) govern that workspace. This supersedes the earlier placement of shared team material under SouthwestArts. Baseline before this correction: `4a65593`.

The existing local member folders moved intact into TEAM, and the existing project-initiator record now has its own local member folder. Named records remain ignored. Only anonymous TEAM guidance belongs in public Git. The single people/activity registers retain their IDs and statuses, with a dated record of the user's clarification. Outside Denver contact dossiers remain in Denver's project-specific evidence archive.

Validation covered 147 active Markdown files and 627 relative links, all resolving. All 1,934 baseline files remain present at their expected paths. All 1,477 original archive files and 1,127 non-document files retain their hashes. Git excludes all 68 private TEAM files. Only the three anonymous TEAM guidance files enter public Git. Project model data, website source and deployment settings remain unchanged. Private member files and operational records require their existing local handling and do not sync through GitHub.

## Two workflows

The user separated ART into two workflows on October 25. [Denver](Denver/README.md) holds the Energy Center art festival and all related research, Common Altitude plans, program, budgets and decks. [SouthwestArts](ArtSouthwest/README.md) holds Southwest Arts shows, platform plans, Taos research and website work.

Start with the matching [Denver instructions](Denver/AGENTS.md) and [handoff](Denver/SESSION_STATE.md), or [Southwest Arts instructions](ArtSouthwest/AGENTS.md) and [handoff](ArtSouthwest/SESSION_STATE.md). ART remains the public `Suede0619/taosarts` repository. Baseline before this reorganization: `a3f74a3193524b647f089d6f3b12edeaca57e001`.

## Folder changes

| Previous ART location | Current ART location |
|---|---|
| Southwest Arts README, session handoff and PROJECT documents | `SouthwestArts/` |
| `planning/`, `research/`, `data/`, `tools/`, `templates/` | Same folder names under `SouthwestArts/` |
| Public `operations/README.md` | Shared `TEAM/OPERATING-METHOD.md` |
| `website-spec/` | `SouthwestArts/website-spec/` |
| Independent `sw-arts-website/` checkout | `SouthwestArts/sw-arts-website/` |
| Local `private/source/` | `SouthwestArts/private/source/` |
| Local shared operational records | `TEAM/operations/` |
| Local internal member folders | Directly under `TEAM/` |

The root README and AGENTS.md now route work to the two workflows. Shared writing/contribution guidance and the October 24 review stay at the root. The shared historical editorial evidence remains ignored at `private/editorial-review/`. Denver retains its existing internal structure and private archives. Cross-workflow references point to the new Southwest Arts paths.

The website checkout retains its own `.git`, origin, branch and history. ART ignores both its current and older local locations. On another computer, pull the public documents and relocate any existing ignored checkout and local private folders separately after checking source and destination. Git does not sync or move those ignored records. Do not overwrite an existing destination or add the website as a submodule.

## Validation and remaining work

Validation covered 143 Markdown files and all 574 relative links, including active private working navigation. All links resolve. All 1,931 baseline files remain present at their expected locations. Hash comparisons preserve 1,477 original archive files, all 53 public CSV/JSON files, all 19 public binary/vector artifacts and all 17 website runtime files. Fifty-three tracked Southwest Arts documents/data/tool files move into the new folder, with a new workflow AGENTS.md.

The Southwest Arts financial model runs from its new path and reproduces the prior CSV outputs and numerical results. Its code changes only the two command-description strings. Website `npm run check` passes from the relocated checkout. Website source, tests, assets and deployment configuration retain their prior contents. Git exclusions cover every relocated private folder and the independent website checkout. Whitespace checks pass.

The separate website documentation commit `6a70379` updates only `AGENTS.md`, `README.md` and `DEPLOYMENT.md` for the new local location and document links. Its Pages workflow excludes these documentation-only paths, so that commit does not publish a new preview. The prior recorded deployment remains the website baseline.

Research dates, model assumptions, project timeline, proposal status and production review requirements remain as documented. The parent TAOS repository's unrelated housing changes remain outside this task. No deployment forms part of the reorganization. Private working navigation stays local and ignored.

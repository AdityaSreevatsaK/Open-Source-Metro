# Open Source Metro | Agent operating contract

Read this file first. These are durable operating rules, not a claim about the current Git state. The owner expects a working, beautiful, reusable product, not a succession of audits or mock-ups.

## 1. Mandatory live-state preflight

Before any substantial task, even one that continues an earlier session:

1. Confirm the canonical repository, remote, default branch, working branch and exact HEAD. With a checkout, run `git status --short --branch`, `git remote -v`, `git log -10 --oneline` and inspect relevant diffs. Preserve uncommitted/untracked user work; never reset, stash or overwrite it without consent. With a connector, inspect remote refs, commit history, open PRs, changed files and exact-head checks instead; local worktree status is unknown.
2. Read [current state](docs/STATUS.md), [roadmap](docs/ROADMAP.md) and the relevant specification(s) below. Treat dates, prior messages, handover records and historical PRs as leads, not live evidence. Inspect current executable code, configuration, test expectations, workflow definitions and latest relevant run logs/artefacts.
3. Determine what is implemented and verified, implemented but unverified, partial, planned, or historical/superseded. Distinguish a merged commit from an open PR, a passing exact-head CI run from a stale run, and a workflow file from successful execution. If docs conflict with code, investigate and correct the docs; owner intent and safety rules still govern changes.
4. Identify concrete remaining work, permissions, acceptance criteria and risks. Reuse existing implementation rather than recreating it. Do not repeat a successful check just to generate a status report; rerun the relevant tests when changes warrant it. If tools cannot establish a fact, label it unknown.
5. Coordinate independent agents through separate branches/PRs and non-overlapping files. Check for competing changes before writing or merging. Proceed with authorised implementation and eligible merges rather than waiting for repeated prompts. Never claim completion from an intended plan.

## 2. Scope and owner decisions

- Canonical: [Open-Source-Metro](https://github.com/AdityaSreevatsaK/Open-Source-Metro), independent public project extracted from [Activity Studio](https://github.com/AdityaSreevatsaK/GitHub-Activity-Studio/tree/concept/open-source-metro). Default branch at last review: `master`; verify live. Other Visualisations Lab concepts and the owner's profile repository are outside scope.
- Calendar first, metro second: a recognisable 53-week Sunday-first calendar (16 weeks for portrait) and readable, source-backed project journeys. The owner rejected squiggly, arbitrary and criss-crossing paths. Do not make up relationships to fill space.
- The integrated network is the README showcase; classic remains the CLI/manual workflow default unless explicitly changed. Original Atlas and Living Network are retained, distinct designs, not obsolete files to delete indiscriminately.
- Keep a concise image-first README, a static fallback and optional animation. Preserve Windows-native operation, offline deterministic rendering, standard-library core and no paid-service requirement.
- Work on scoped branches; respect current branch protection and required reviews. Merge only within owner authorisation, after exact-head CI and relevant acceptance checks. No force pushes, release/tag, PyPI publication, profile installation, scheduled real-account publication, repository settings or cross-repository writes without explicit approval.
- Public repository: no raw personal snapshots, private repository metadata, credentials, protected information or unrelated files. The dated owner-approved images in `assets/owner/` are a specific exception for reviewed rendered images only. This does not authorise future refreshes, raw JSON publication or profile edits.

## 3. Technical invariants

- v1 input, UTC, validated identities and event kinds; preserve the distinction between event records and source units. Deduplicate without changing observed facts. Only demo input may receive synthetic expansion, visibly labelled.
- GraphQL profile-visible day counts and the bounded public REST event ledger are independent. Never add them together or allocate account-level counts to projects. A returned zero is distinct from a missing date. GraphQL mismatch: retry once, preserve both exact totals and explicit reconciliation metadata, show a warning; reject inconsistent metadata/legacy undeclared discrepancies.
- Tracks and stations derive from actual observed weeks. Merge/release markers require corresponding records; shared-week interchanges are not dependencies; a train cannot invent an intermediate activity stop. Atlas uses event-type lanes; Living Network and profile layouts use repository routes.
- Use deterministic render functions (no clock/network/random unseeded state), safe XML/text and script-safe embedded JSON. Validate untrusted inputs, fixed-host no-redirect HTTP, safe GitHub URLs, bounded API work and truthful omissions. The snapshot allowlist is not a comprehensive secret scanner.
- No new mandatory dependency without a documented benefit and approval. Use British English; keep output and instructions actionable.

## 4. Read the right documents

| Document | Owns |
|---|---|
| [README](README.md) | Product entry, actual preview, quick start |
| [Status](docs/STATUS.md) | Dated implementation/operational evidence and limitations |
| [Architecture](docs/ARCHITECTURE.md) | Modules, source flows, runtime boundaries |
| [Data contract](docs/DATA_CONTRACT.md) | Schema, provenance, validation |
| [Collection and CLI](docs/YEAR_HISTORY_AND_SELF_SERVICE.md) | API limits, CLI and manual workflow |
| [Design principles](docs/DESIGN_PRINCIPLES.md), [integrated network](docs/INTEGRATED_NETWORK.md) | Visual rules and chosen preview direction |
| [Development](docs/DEVELOPMENT.md), [security](SECURITY.md), [contributing](CONTRIBUTING.md) | Execution, tests, operations and safe changes |
| [History](docs/PROJECT_HISTORY.md), [migration](docs/MIGRATION_NOTES.md) | Historical rationale, failures, PR chronology |
| [Roadmap](docs/ROADMAP.md), [release checklist](docs/RELEASE_CHECKLIST.md) | Priorities and acceptance gates |
| [Handover](docs/AGENT_HANDOVER.md) | Compact task-entry and troubleshooting map |

## 5. Implementation and verification

- Inspect relevant source and tests first. Add regressions for behaviour changes; cover sparse/dense, boundaries, invalid input, security and both themes/layouts as appropriate.
- Run `python -m pip install -e .` and `python -m unittest discover -s tests -v`. Follow all fixture comparisons in `.github/workflows/ci.yml` for affected legacy outputs. For animation install `.[animation]` and use the network-replay smoke workflow. Do not silently change fixture bytes or compare owner assets to synthetic fixtures.
- Render before/after actual images for visual changes, including desktop and 320–420px display sizes. Verify SVG validity, labels/contrast, accessible title/desc, chronology, GIF bounds and static fallback. Browser features require keyboard/reduced-motion checks; GitHub image proxy is a separate check.
- Ordinary CI must remain synthetic/mock-only with read permissions. Real-account collection/publishing requires approved scope and artefact review. Never automatically rerun a failing workflow without checking its failed step and actual cause. Use bounded retries, not an infinite loop.
- Verify PR head SHA, base state, mergeability, actual job conclusions and post-merge checks. If unavailable, report clearly. Retire temporary workflow files after their purpose; do not erase useful historical run evidence or delete unrelated branches.
- Update the responsible docs and dated STATUS evidence in the same PR as meaningful changes. Record decisions/failures once in PROJECT_HISTORY; update roadmap priorities and release gates as needed. Do not append duplicate milestone summaries everywhere.
- Completion report: actual modifications/PR and commit links; checks run and results; any outstanding live/visual validation, blockers, owner decisions and actions. No claim of background execution or a future result without an actual automation.

## 6. Standing coordination responsibility

After each material project change (architecture, dependency, contract, release/deployment, verified milestone, significant blocker or change in priorities), reconcile the project's dated STATUS and roadmap with actual source and CI evidence. In the same engineering handover, synchronise the matching Open Source Metro project record in the owner's private Engineering Control Centre, when separately authorised access is available. Read its current governance, registry and relevant passport first; inspect overlapping PRs and use a scoped reviewable change. Record exact source SHA/PR/run links, verification state, changed dependencies/boundaries, unresolved risks and next action. Update curated routing fields only when they genuinely change. Distinguish proposed/unmerged work from merged and verified work; record any post-merge checks still pending. Do not copy private coordination contents, credentials, private URLs or raw account snapshots into this public repository or its logs/artefacts. If central access or merge clearance is unavailable, report the pending synchronisation and evidence privately; never pretend it succeeded. This is a completion responsibility for future agents, not a scheduled workflow, runtime integration or additional permission grant.

## 7. GitHub Actions storage and zero-cost housekeeping

Follow [Actions housekeeping](docs/ACTIONS_HOUSEKEEPING.md) before modifying workflows and at material engineering handover. Inventory current workflows, runs, artefacts, caches and retention with authorised read access; distinguish unknown from empty. Keep ordinary CI log-only, synthetic preview uploads explicitly requested (one day), requested user profile deliverables and necessary diagnostics/recovery outputs seven days; document longer exceptions. No persistent dependency cache or paid runners/storage without owner approval. Avoid duplicate installs/runs; cancel superseded PR checks only, preserve required check names and master/manual evidence. Before deleting, verify exact resource IDs, retention, references, recovery needs, current branch/PR use and security/audit significance. Prefer narrowly scoped reviewed housekeeping; preserve linked historical evidence, active/latest successful checks and approved live provenance. Never add broad scheduled deletion, credentials or cross-repo privileges. Report verified before/after counts and bytes, unknowns and failed operations; sync material changes to the private coordination record. No spending or billing changes.

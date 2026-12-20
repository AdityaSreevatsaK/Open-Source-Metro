# AGENTS.md | Open Source Metro

> **Canonical operating instructions for human contributors and AI coding agents.**
> Read this file **first**, then the referenced documents. Treat it as an engineering contract, not as marketing copy.

## 1. Mission and product boundaries

Open Source Metro is a **standalone**, reusable, Python-based visualisation engine that presents **source-backed GitHub event activity** through a recognisable contribution-calendar grid and a coherent transport-map metaphor.

We are building a visually excellent and understandable **open-source product**, not a toy animation or generic contribution badge. The output should make sense to a first-time GitHub visitor without a lengthy explanation.

The *calendar is the foundation*. It has 53 Sunday-to-Saturday weekly columns and seven weekday rows. The *metro* is a second, clearly legible layer. Five distinct types of source events use five **straight, parallel** tracks. Dated roundels denote recorded active weeks; numbered repository terminals identify individual repositories. Never confuse a schematic track with evidence of activity between stations.

**User feedback is binding:** previous freehand, criss-crossing / squiggly transit paths were rejected as confusing. Never reintroduce wandering curves, arbitrarily connected events, or crossing routes merely to make the image look busy. Prioritise beauty **and** semantic clarity.

## 2. Repository scope and governance

- Canonical repository: https://github.com/AdityaSreevatsaK/Open-Source-Metro
- Original exploratory source (reference only): https://github.com/AdityaSreevatsaK/GitHub-Activity-Studio/tree/concept/open-source-metro
- The standalone repository is **not** part of any other GitHub Activity Studio concept.
- Work only inside this repository. Never modify GitHub Activity Studio's other concept branches, the owner's live profile repository, GitHub account metadata or external project repositories.
- Do not publish a release, enable external services, change repository visibility, modify repository administration settings or merge substantial redesigns without explicit owner approval.
- The repository was created as **public**. Assume every committed item can be viewed immediately. Use synthetic, publicly safe data only.
- The default branch is \`master\`. Prefer a purpose-specific feature branch and an evidence-rich PR for substantial work. Direct default-branch changes require owner instruction.
- **No real-account snapshots are committed without explicit approval and a provenance/privacy review.**
- Do not make unsupported claims about what GitHub has verified or about complete contribution history.

## 3. Read in this order

1. [README.md](README.md): identity, current previews, installation and limitations.
2. [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md): modules, transformation pipeline, extension points.
3. [docs/DATA_CONTRACT.md](docs/DATA_CONTRACT.md): strict v1 input semantics, security and provenance.
4. [docs/DESIGN_PRINCIPLES.md](docs/DESIGN_PRINCIPLES.md): visual identity, layout and forbidden design shortcuts.
5. [docs/DEVELOPMENT.md](docs/DEVELOPMENT.md): Windows-first execution, testing and export reproducibility.
6. [docs/ROADMAP.md](docs/ROADMAP.md): prioritised product backlog and decision gates.
7. [docs/RELEASE_CHECKLIST.md](docs/RELEASE_CHECKLIST.md): minimum evidence needed before a public release.
8. [docs/AGENT_HANDOVER.md](docs/AGENT_HANDOVER.md): decisions, current status and next work.
9. [SECURITY.md](SECURITY.md) and [CONTRIBUTING.md](CONTRIBUTING.md).

## 4. Repository layout and ownership

| Path | Responsibility | Key rule |
| --- | --- | --- |
| \`src/open_source_metro/validation.py\` | Input validation, UTC dates, URL hygiene, deterministic source-event normalisation | Never weaken validation to accommodate invalid fixtures |
| \`src/open_source_metro/renderer.py\` | Calendar positioning, five metro tracks, stations, accessible SVGs, CLI | Keep tracks straight and event-based; no hidden network access |
| \`src/open_source_metro/__main__.py\` | \`python -m open_source_metro\` entry point | Stable CLI contract |
| \`examples/demo-activity.json\` | Only shared synthetic v1 sample data | Treat all demo IDs/names as invented |
| \`assets/*.svg\` | Three committed static README-ready examples | Must be byte-for-byte regenerable |
| \`tests/\` | Offline safety, semantic, determinism and export regression tests | Add regression tests for behavioural changes |
| \`.github/workflows/ci.yml\` | No-token Linux/Windows validation | No paid APIs, credentials or private downloads in CI |
| \`docs/\` | Specification, architecture, design, handovers and release gates | Keep docs in sync with code |
| \`pyproject.toml\` | Installable Python project | Standard-library runtime, Python 3.11+ |

Do not migrate the old \`calendar_metro.py\`, \`metro.py\`, old browser prototype, old generator test suite or unrelated concepts without a specific approved reason. The new renderer's only historical dependency was the v1 normaliser, which is now extracted into \`validation.py\`.

## 5. Absolute accuracy and data requirements

- Only \`schema_version: "1"\`, \`source: "demo"|"github"\` and valid UTC timestamps are accepted.
- Event types are exactly \`commit\`, \`pr_opened\`, \`pr_merged\`, \`issue_opened\`, \`release\`. Never collapse them into “commits”.
- Event \`count\` means supplied source-backed units, not necessarily the GitHub contribution total.
- No fabricated real activity, achievements, relationships, repository ownership or dates.
- Blank day means **no observation in the supplied snapshot**, **not** proven zero contributions.
- Synthetic density showcases are allowed **only** with \`source="demo"\` and must retain prominent “synthetic” wording.
- The fixture-only illustration must remain an exact, non-augmented rendering of the supplied sample.
- Source input is untrusted. Escape displayed text, validate and strictly bound IDs, repository metadata and counts; reject conflicting duplicate IDs and invalid Unicode.
- No private data, secrets, tokens or authorisation headers in SVGs, logs, tests, docs or CI outputs.
- If coverage is incomplete, state that explicitly both in output and documentation. Live REST collectors and the independent GraphQL adapter are separate from the offline renderer; changes require privacy and provenance review.

## 6. Visual and accessibility requirements

**Must preserve:** a clearly recognisable 53 × 7 contribution grid; correct months and weekday alignment; five unambiguous, straight service lanes; route-to-event-kind correspondence; roundel-to-week correspondence; source-backed terminal dates; labelled legend; explicit “demo” or “public snapshot” provenance; omission disclosure.

**Must not do:** squiggly/freehand routes, arbitrary curves between unrelated repositories, unreadable intersection spaghetti, fake source URLs, animations that are essential for interpreting the graphic, or replacing the grid with a wholly separate metro map.

Treat the current Metro Atlas as a **design candidate**, not a design approval. The user described earlier iterations as confusing and lacklustre. Improve composition, typography, station meaning, rhythm and mobile readability. Avoid superficial colour-only changes.

Static SVG is the canonical GitHub README asset. The existing interactive browser layer must remain additive, keyboard usable, readable with assistive technology and respect reduced-motion. Provide a faithful light and dark direction with reasonable contrast. Avoid real transit company branding.

## 7. Agent operating procedure

Before code:
1. Read required files and inspect relevant tests.
2. Articulate the precise problem, affected files and expected user-visible effect.
3. Check whether a request belongs to the renderer, source contract, UI, docs, CI or future collector.
4. Identify how the change will affect the demo/real-data boundary and generated SVG reproducibility.

During code:
1. Make small, reviewable commits. Avoid broad mechanical rewrites and avoid breaking CLI import paths.
2. Keep render functions deterministic: no implicit current date, random unseeded state, external fonts or network calls.
3. Prefer standard-library solutions. Additional runtime dependencies need a documented reason.
4. Use British English in documentation and visible strings.
5. Keep fixtures and security cases local and synthetic.
6. Cover normal, empty, one-repository, dense, malicious and boundary inputs where relevant.

Before declaring done:
1. Run \`python -m pip install -e .\` in a clean environment.
2. Run \`python -m unittest discover -s tests -v\`.
3. Run \`python -m open_source_metro --input examples/demo-activity.json --output output\`.
4. Compare all three \`output/*.svg\` files byte-for-byte with the corresponding checked-in \`assets/*.svg\`.
5. Review dark and parchment SVG outputs as actual images, including at roughly 320–420 px viewport width.
6. Verify CI statuses, if available. Never label unrun or unavailable checks as passing.
7. Update docs, known limitations and the release checklist.
8. Provide the user with changed files, precise validation results, caveats and branch/PR links.

## 8. Definition of done for a change

- User-visible goal met, not just described.
- Accurate v1 data/provenance semantics retained.
- Tests added or reasonably updated; local suite and deterministic preview comparisons pass.
- No external network or private-data requirement introduced.
- README and agent documentation remain accurate.
- No unrelated files, branches or repositories touched.
- Accessibility and responsive behaviour considered.
- Unverified claims/metrics are explicitly labelled as unverified.

## 9. Recommended specialisations for parallel AI agents

- **Visual systems agent:** composition, transit grammar, static previews, mobile legibility, visual regression evidence.
- **Data and provenance agent:** contract, validation, event semantics, omissions and future collector design.
- **QA/security agent:** tests, input safety, SVG/XML injection, reproducibility, CI, accessibility.
- **Documentation/product agent:** README, examples, contributor journeys, design rationale, release readiness.

Agents must not race on the same files or independently build conflicting collectors. Coordinate through a PR and this document.

## 10. Product truths that must survive future refactors

The project is not a complete contribution-history API or released production tool. It includes deterministic offline renderers, bounded public REST collectors and an independent GraphQL profile calendar. Keep these datasets separate.

**Optimise for intelligibility before spectacle.**


## Living Network (merged, design candidate)

For Living Network work, read [docs/LIVING_NETWORK_EXPERIMENT.md](docs/LIVING_NETWORK_EXPERIMENT.md) first. For the new compact GitHub profile edition, also read [docs/COMPACT_LIVING_NETWORK.md](docs/COMPACT_LIVING_NETWORK.md). This merged renderer supports repository-specific routes, real milestone stations and a source-backed chronological browser replay. Do not merge its renderer into the current baseline or claim actual GitHub contributions without explicit owner approval. All synthetic events are visibly labelled, and the existing static generator stays untouched.

### Compact edition: agent-specific cautions

- `src/open_source_metro/compact_profile.py` is a **separate, additive** 1360×462 still-SVG profile preset. It uses the same validated `living_network.build_plan()` source semantics. Do not replace or silently alter the full-size renderer.
- `tools/render_compact_gif.py` is optional: CairoSVG/Pillow must never become mandatory dependencies for regular SVG generation or CI tests. It reveals chronological observed-week stops and positions trains at last **observed** stops, not fictional intermediate contributions.
- `assets/living-compact-{showcase,paper,fixture}.svg` are checked byte-for-byte in CI. The committed compact GIF must be a small valid GIF, but exact pixel parity across OSes is intentionally not assumed.
- The synthetic showcase includes **108 invented example events**; real data must never be passed to `demo_story()`. The ten-event fixture view is unaugmented.
- Prefer compact GIF first in draft README, with static SVG for reduced-motion and a full interactive storyboard available for detailed event inspection.
- A dedicated 460px-wide portrait card and a **recent public-events adapter** now exist. Neither is a complete annual GitHub contribution data source or a released/profile-installed product.


## New capabilities: 16-week portrait and public Events API

- Read [docs/MOBILE_PROFILE.md](docs/MOBILE_PROFILE.md). The portrait renderer is **460×808** and intentionally presents a labelled **16-week window**, not a 53-week chart squeezed into a phone.
- Read [docs/PUBLIC_EVENTS_COLLECTOR.md](docs/PUBLIC_EVENTS_COLLECTOR.md). It fetches **only** public events for a named user, at most 300 within the past 30 days; no secrets or private event fetches are permitted.
- Do not call this event stream the full GitHub contribution calendar. Current `PushEvent` payloads have no enumerated commit list, so the adapter drops them rather than making up commit counts.
- Local public snapshots are personal, user-chosen outputs, not fixture assets. Never commit an account-specific snapshot or embed it in README without explicit approval.
- CI tests use mocked HTTP only. Real network collections must not be executed from CI as validation.


## Year-scale public repository history and self-service exports

- Consult [docs/YEAR_HISTORY_AND_SELF_SERVICE.md](docs/YEAR_HISTORY_AND_SELF_SERVICE.md) before altering `src/open_source_metro/year_history.py` or `src/open_source_metro/profile_cli.py`.
- Repo history is constrained to source-backed **public** records, exact UTC windows, 1–20 selected public repositories and 1–5 pages per endpoint; actual completeness is **not guaranteed** even without a pagination cap.
- GitHub commit events require real commit SHAs and a source-author filter on the **current default branch**, not inferred push counts. Only PRs authored by the selected user become authored opening/merge milestones.
- Collectors must never silently treat rate limits, 404/403 transport errors, private repos or oversized responses as an empty activity history.
- `GITHUB_TOKEN` is optional for rate limits and must never appear in output SVG/JSON, logs or tests; use mocked transports for CI.
- Self-service `--featured` must only filter the already validated input, without injecting extra events or replacing the synthetic labels. Never auto-write to a GitHub profile or commit real-user snapshots.
- Keep the existing static/animated demos unchanged, and respect the distinction between the 53-week compact layout and 16-week portrait.


## Manual public-profile GitHub Action

- `.github/workflows/generate-public-profile.yml` is a strictly opt-in `workflow_dispatch`, never an automatic profile updater.
- Use `contents: read`, default GitHub Actions token only as an optional request credential to `api.github.com`, and no profile write permissions.
- All inputs are passed through environment variables to Python, never interpolated directly into shell commands. Validate username/repositories, numeric bounds, theme and layout before requests.
- Generate local artifacts only: bounded source snapshot, static SVGs and a README snippet; upload them with 7-day retention. No source-specific tokens in artifacts and no real-account snapshots committed to the repository.
- Public Actions artifacts may be accessible to other users; warn people that the archive contains data drawn from public repositories and source identifiers.
- No live API calls should be required in routine CI tests. Verify the manual workflow itself after merge with an explicit owner-triggered run; do not claim a successful live account run merely because the YAML exists.


## Renderer coverage and repository selection correction

- **Do not reintroduce the 240-event limit** in Living Network, compact or portrait calendar generation. The snapshot is already bounded by collectors and must remain source-complete within its time scope.
- Draw day-square intensity using **all in-window public source events** from selected/collected repositories, even if only five repository lines are displayed. Hidden rails do not mean hidden calendar observations.
- Routes are only created for repositories with observed events in the displayed window; never display `0w` as an active route.
- Public year-scale collector defaults to ten public repositories and balances recently pushed projects against older repositories; explicit `--repos` overrides this sampling.
- Preserve sampled coverage metadata and show real first/last observed dates. A mostly empty year may be accurate for the selected repositories; do not fill historical dates with invented activity or disguise sparsity.
- The actual GitHub profile is never modified automatically and a selected public history is **not** all official GitHub contributions.


## GitHub profile contribution calendar integration

- Read [src/open_source_metro/contribution_calendar.py](src/open_source_metro/contribution_calendar.py) and [docs/YEAR_HISTORY_AND_SELF_SERVICE.md](docs/YEAR_HISTORY_AND_SELF_SERVICE.md) before modifying the two-layer real-account pipeline.
- `_calendar` is an **optional**, strictly validated GraphQL profile-visible contribution calendar on a `source="github"` v1 source snapshot. Never create it for synthetic `source="demo"` data.
- Annual and mobile **day squares** use the exact returned `date`/`contributionCount` from the GitHub GraphQL calendar when present. Do not merge or add public event-ledger counts into these official daily totals.
- Five coloured **repository routes** continue to rely exclusively on validated public source events (commits, opened/merged PRs, issues and releases) from the independent collector. A route stop is **not** a decomposition of the official GitHub contribution total.
- The GraphQL calendar may reflect anonymous restricted/private contributions if the user chose to show them on their public GitHub profile; never attribute anonymous totals to a particular repository or user-visible event.
- GitHub Actions uses an ephemeral read-only repository token for the public profile calendar, with fixed GraphQL endpoint and no log, SVG or snapshot token storage.
- A date omitted by the GraphQL response is **unqueried**, not necessarily a verified zero. Do not confuse GitHub day counts with source-event coverage or imply an official collection is guaranteed complete for invisible/private work.
- Local `--input` must remain offline, deterministic and token-free. Every validation/error path needs mock-based tests. Do not persist real-account generated previews into this repository by default.

## Release hardening rules

Use the shared profile CLI for manual workflow orchestration. Reject HTTP redirects; use only bounded rate-limit retries. Do not treat missing GraphQL dates as zero: outline unknown dates, omit their numeric count attribute and retain independent REST event counts. Reject inconsistent reconciliation metadata and query windows. A provider discrepancy may be preserved only with both exact totals, explicit mismatch status and visible warning; legacy undeclared mismatches are rejected. Export only documented snapshot fields; still review input and artefacts for sensitive content. The legacy Atlas selects five repositories; the Living Network family includes all collected in-window events in its source-only calendar. No manual public-account dispatch or release without owner approval.

## Owner-approved README snapshot (20 December 2026)

The explicitly approved dated rendered images under `assets/owner/` are an exception to the synthetic-only committed preview rule. Keep their provenance alongside them. Do not commit the underlying account JSON, publish to the profile repository, or automatically refresh real-account images without separate approval. The synthetic gallery and deterministic fixture checks remain intact.

# Project history and decisions

Historical evidence, not current operating instructions. Source: original [Activity Studio concept](https://github.com/AdityaSreevatsaK/GitHub-Activity-Studio/tree/concept/open-source-metro), original [concept PR #4](https://github.com/AdityaSreevatsaK/GitHub-Activity-Studio/pull/4), standalone Git log/PRs, recorded design discussions and workflow results. The older repository is reference-only; the standalone project owns further development.

## Vision and evolution

The original experiment compared calendar-based visualisations of GitHub activity. The owner wanted a beautiful, immediately intelligible contribution-chart-centred metro metaphor, not a generic badge or disconnected transport diagram. Earlier freehand/squiggly routes, crossings and arbitrary links were rejected. Midnight and vintage parchment directions were explored, including a 17-repository synthetic scale test, static SVG, animated SVG and browser previews. GitHub README limitations motivated static-first assets and native GIF rather than depending on inline SVG animation.

Atlas then used five straight event-type services through calendar gutters with numbered repository terminals. The ten-event shared fictional fixture was too sparse to evaluate visual density, so an explicitly invented 188-event showcase was added. This is illustration only; never fill missing real activity with it. Extraction created a standalone Python package, retaining validation, Atlas, tests and fixture, not unrelated concepts or legacy generators. See [Migration notes](MIGRATION_NOTES.md).

The next design, Living Network, made each route a project rather than an event category, with actual observed active-week stops and a local replay. It added a separate 108-event fictional story, compact banner and eventually portrait. The owner preferred independent repos and practical, reusable tools with Windows-native development.

## Decision log

| Date / PR | Decision and outcome |
|---|---|
| 18 Nov 2026, initial extraction | `83cdec3` migrated renderer; 23 tests and three byte-identical SVGs recorded at migration. Not a current test count. |
| [#1](https://github.com/AdityaSreevatsaK/Open-Source-Metro/pull/1) | Living Network full SVG/HTML, compact and replay; retained Atlas. |
| [#2](https://github.com/AdityaSreevatsaK/Open-Source-Metro/pull/2) | 16-week mobile and bounded recent public Events API; pushes without explicit commit list cannot prove a count. |
| [#3](https://github.com/AdityaSreevatsaK/Open-Source-Metro/pull/3) | Year-scale REST history, explicit repo scope and self-service CLI/manual artefact export. |
| [#4](https://github.com/AdityaSreevatsaK/Open-Source-Metro/pull/4) | Real account output was near-empty: recent repos and a 240-event cap biased the map. Removed clipping in profile family, balanced discovery, independently fetched GraphQL profile calendar. Historical feasibility: 1,883 profile contributions / 99 days vs 88 public events on three dates. Different metrics, never combine. |
| 9 Dec, [#5](https://github.com/AdityaSreevatsaK/Open-Source-Metro/pull/5) | Script-safe route JSON, redirect rejection, exported-field allowlist, bounded retry/time budget, source coverage, unknown-vs-zero, shared CLI and removal of remaining Atlas cap. Initial strict aggregate equality later proved too restrictive. |
| 9 Dec, live [run](https://github.com/AdityaSreevatsaK/Open-Source-Metro/actions/runs/48271481302) | One-repo validation: 3,103 profile contributions on 113 days, 21 public events. Owner screenshot exposed sparse routes, wasted space, clipped labels and overlapping legend. Validation success was not aesthetic approval. |
| [#6](https://github.com/AdityaSreevatsaK/Open-Source-Metro/pull/6) | Integrated common-axis design, adaptive height, route names and shared activity markers; opt-in to preserve classic. [Comparison](https://github.com/AdityaSreevatsaK/Open-Source-Metro/actions/runs/48273748032): 12 repos, 1,239 events, 3,104 profile contributions; route history still clustered late in the year. |
| 20 Dec, [#7](https://github.com/AdityaSreevatsaK/Open-Source-Metro/pull/7) | Desktop compression, mobile metric separation, native integrated GIF, four commit time slices with explicit page accounting; real GIF smoke CI. |
| [#8](https://github.com/AdityaSreevatsaK/Open-Source-Metro/pull/8) | [Live failure](https://github.com/AdityaSreevatsaK/Open-Source-Metro/actions/runs/50600867348): provider aggregate differed from daily sum. Fixed by one retry and truthful preservation/disclosure of both totals. [Corrected validation](https://github.com/AdityaSreevatsaK/Open-Source-Metro/actions/runs/50601266927) passed with a two-unit discrepancy, 20 repositories and 1,604 events. Upstream cause unknown. |
| [#9](https://github.com/AdityaSreevatsaK/Open-Source-Metro/pull/9) | Owner requested cleanup and real images, not a long synthetic README. Published only reviewed image files; moved gallery into docs. Retired four one-off workflow files; kept core CI and test fixtures. |
| 23 Dec, animated README | Owner found the README chart hard to read and static, and approved script-free SVG animation, reversing the earlier rule against it. Fixed unsorted percentile ranking, enlarged desktop text and derived animated previews from the committed SVGs, not from new data. Trains ride above the rail so that they never cover a station. |

## Lessons to retain

- Source scope and display scope are distinct. Increasing pagination and sampling does not make public history complete; never claim missing events were zero or invent a route breakdown.
- Real provider fields can disagree without malformed daily records; report discrepancy instead of altering counts or dropping valid evidence.
- A validated SVG/XML or green workflow is not a visual acceptance test. Inspect rendered pixels, mobile widths, typography and animation independently.
- Connector workflow dispatch was unavailable during validation; narrow branch-scoped push workflows were used with owner approval, read-only collection and immutable checkout. For image copy only, a temporary write-enabled job verified hashes and committed four allowlisted files to a review branch. Temporary workflows were removed. Prefer the normal manual workflow where available; do not assume past connector capabilities persist.
- Keep actual operational evidence in [STATUS](STATUS.md), future priorities in [ROADMAP](ROADMAP.md), and durable rules in [AGENTS](../AGENTS.md). Record new decisions here, not duplicated across every guide.

# Project state

**Reviewed 20 December 2026.** Evidence baseline: master `1e0ab396` (PR #9). This is a dated record, not a live dashboard. Start every task with the preflight in [AGENTS](../AGENTS.md); verify newer commits, PRs, jobs and artefacts independently. A passing test does not imply release approval.

## Implementation matrix

| Capability | State | Evidence / qualification |
|---|---|---|
| Python v1 validation and Atlas | Implemented | Original five event-type lanes; synthetic previews maintained |
| Living Network | Implemented | Full-year repository SVG, local interactive HTML, compact GIF; retained alternatives |
| Classic desktop / portrait | Implemented | 53-week 1360×462 and 16-week 460×808 SVG; midnight/paper |
| Integrated network | Implemented | Opt-in 53/16-week SVG with common week axis, wrapped labels, shared markers, adaptive height |
| Native integrated GIF | Implemented; generated live | 27/16 frames by default, observed-stop train, full-window totals, static fallback |
| Animated integrated SVG | Implemented; locally verified | Script-free CSS, 16-second loop, desktop layout only; trains pause only at observed stations; reduced-motion stills |
| Recent public Events API | Implemented, limited | Up to 300 records / 30 days; current pushes without explicit commits omitted |
| Bounded repository history | Implemented, partial | Default branch commits, authored PRs/issues/releases; optional four commit time slices |
| GraphQL profile calendar | Implemented; live validated | Independent profile-visible daily counts; missing/zero distinguished; discrepancy retry and disclosure |
| CLI and manual workflow | Implemented | Classic default; network / replay opt-in; artefacts expire after seven days |
| Real README previews | Implemented | Owner-approved dated snapshot in assets/owner, not raw data; static files from PR #9, shades corrected and animated editions added 23 December 2026 |
| Automated owner refresh | Planned, not authorised | No scheduled workflow or profile write |
| Hosted app / release | Not implemented | No backend, database, Pages deployment, PyPI release or profile installation verified |

## Verified operational evidence

- [Master regression CI](https://github.com/AdityaSreevatsaK/Open-Source-Metro/actions/runs/50601617528) and [GIF smoke](https://github.com/AdityaSreevatsaK/Open-Source-Metro/actions/runs/50601617540) passed on `134fdef`.
- [PR #9 regression CI](https://github.com/AdityaSreevatsaK/Open-Source-Metro/actions/runs/50605431722) passed on `65e26cd`; merged as `1e0ab396`. Verify post-merge CI separately.
- [Corrected live replay validation](https://github.com/AdityaSreevatsaK/Open-Source-Metro/actions/runs/50601266927): 20 public repositories, 1,604 public events, 146 REST requests, 7,985 provider aggregate vs 7,983 daily sum. Per-month public events: Oct 70, Nov 1,073, Dec 461. Possible truncation true. Four SVGs and four GIFs, both themes/layouts, validated. These numbers are snapshot values, not current account totals or proof of full history.
- [Preview publication](https://github.com/AdityaSreevatsaK/Open-Source-Metro/actions/runs/50605338774) copied four reviewed image files from that artefact with SHA-256 verification; publication workflow removed before merge. The three SVGs have since been rebuilt offline from those copies; the GIF is unchanged. See [asset provenance](../assets/owner/README.md).
- Four validation branch workflow files retired; branches/historical runs remain. Permanent workflow files on master: regression, GIF smoke, manual profile generator. Earlier successful runs do not establish present branch protection, visibility or CI status.

## Known limits and unresolved checks

- Public routes cover only selected, bounded public history. Older activity may be private, on other branches, in external repositories, outside pagination, or absent from available history. Do not infer why any particular missing activity occurred. Four time slices improve opportunity, not completeness.
- At most five featured routes. Explicit featured selection filters the source ledger, but does not change the GraphQL calendar. The original Atlas separately limits its ledger to its five selected repos.
- Fixed 23 December 2026: the integrated renderer ranked unsorted counts, which gave 48 of 121 active days the wrong shade in the desktop owner previews (19 of 55 on mobile). A regression test covers it. `metro-replay.gif` still has the old shades and needs the raw snapshot, or an approved alternative, to rebuild.
- The animated SVG was checked in local Chrome only. GitHub's image proxy, its handling of the README media queries, Firefox and Safari are not verified. Desktop text remains too small to read at 360px; use the mobile portrait there.
- Final mobile/desktop typography, GIF header spacing, keyboard/accessibility, GitHub image proxy behaviour and full browser security review are not signed off. Full Living Network ledger shows at most 32 records per week with an omission notice.
- No scheduled refresh, external service or release. Scope/permissions for any future publication require owner approval. See [roadmap](ROADMAP.md).

## Actions storage policy

See [Actions housekeeping](ACTIONS_HOUSEKEEPING.md) for the current retention policy, inventory and evidence. No deployment or paid service has been added. The dated functional and owner-preview evidence above remains authoritative for its reviewed snapshots.

# Roadmap and prioritised engineering backlog

This roadmap separates **design acceptance** from **engineering correctness**. It is deliberately not a promise that the current picture is ready to publish.

## Phase 0: Standalone migration (completed baseline)

- [x] New, self-contained Python package.
- [x] Canonical v1 data validator extracted.
- [x] Retain active straight-rail SVG renderer.
- [x] Preserve original synthetic 10-event fixture.
- [x] Preserve three reproducible SVG previews with honest demo labels.
- [x] Add initial regression tests and no-token CI workflow.
- [x] Document architecture and agent operating conventions.
- [x] Verify the 18 November master CI baseline (7b2fc70); check each subsequent commit separately.

## Phase 1: Design acceptance (highest priority)

**Goal:** visual attractive enough to represent the project, comprehensible to a first-time viewer.

- [ ] Prototype **three materially different, calendar-first** design treatments within this repo (not five new competing projects).
- [ ] Ensure each demonstrates the *same* data semantics; do not invent “journeys” or real-account contributions.
- [ ] Reduce label overload and visually clarify weekly stops versus repository terminals.
- [ ] Prototype compact, desktop and narrow-mobile compositions. Preserve a full 53×7 calendar.
- [ ] Provide side-by-side PNG screenshots and the export SVGs; choose one with owner.
- [ ] Make colour-independent event-type identification clear.
- [ ] Include a rigorous empty/sparse/dense comparison, not just synthetic busy scenes.
- [ ] Improve contrast, legibility and hierarchy without falling back to decorative squiggles.

**Exit:** owner explicitly chooses a treatment; user testing confirms comprehension, then focus on packaging.

## Phase 2: Robust user experience

- [ ] Add \`--mode snapshot\` to generate only selected themes from arbitrary \`source="github"\` without synthesising anything.
- [ ] Provide \`--theme midnight|parchment\` and \`--format\` or named export presets; preserve existing CLI compatibility where possible.
- [ ] Create an optional browser preview with hover, focus, event detail and zoom while keeping static SVG viable.
- [ ] Add screenshot-based image regression and golden-file size tests.
- [ ] Limit memory usage, file sizes and pathological source lists.
- [ ] Improve colour-blind accessibility, keyboard access and reduced-motion behaviour.

**Exit:** complete test suite, reproducible artefacts and legible mobile output.

## Phase 3: Public GitHub data integration (separate review required)

- [ ] Write a dedicated collector design proposal with source endpoint coverage.
- [ ] Distinguish public event coverage from official contribution counting.
- [ ] Support \`GITHUB_TOKEN\` only as optional **read-only** configuration, never bundled.
- [ ] Enforce public-only collection by default; no silently included private repositories.
- [ ] Implement incremental pagination, caching, rate limit recovery, safe timeouts and retries.
- [ ] Preserve a manifest of source URLs, query timestamp, coverage limits and omissions.
- [ ] Add mock-based tests and run CI without network or paid API.

**Exit:** provenance audit; no inflated or invented contributions; owner approval.

## Phase 4: Open-source readiness

- [ ] Verify GitHub README static SVG rendering in both GitHub UI themes.
- [ ] Complete security and accessibility audits.
- [ ] Verify Windows/Linux CI and a clean-clone installation.
- [ ] Finalise public API, error messages, license acknowledgement, docs, examples and contribution guidelines.
- [ ] Create a changelog and release candidate; do not tag stable v1 until explicitly approved.
- [ ] Optionally add a GitHub Action for users to generate their own profile asset, with bounded permissions and opt-in only.

## Success criteria

1. **Understandability:** viewer understands dates, lines and stations without a long text explanation.
2. **Trustworthiness:** real-data mode neither invents nor exaggerates events.
3. **Adoptability:** Python 3.11+, Windows, no WSL, no secrets/paid CI, easy clone/run.
4. **Maintainability:** small modular renderer with testable semantics and deterministic output.
5. **Aesthetics:** memorable, high-quality visual that the owner approves after seeing rendered examples.

## Explicit non-goals at present

- Rendering someone else's private GitHub activity.
- Claiming the chart equals GitHub's official contribution totals.
- A hosted multi-user dashboard or paid account service.
- Artificial activity inflation on public snapshots.
- A reskinned snake animation.
- Developing GitHub Activity Studio's other concepts.


## November 2026 progress: Living Network and source integration

- [x] Living Network PR #1 merged. Repository journeys, interactive 53-week replay, compact 53-week SVG/GIF now on master.
- [x] Dedicated **16-week portrait** renderer, source-backed with distinct midnight/paper themes, proposed in PR #2.
- [x] Bounded **public-only recent Events API** adapter with mock-only tests, proposed in PR #2.
- [ ] Evaluate actual mobile portrait artwork on a 320–420px viewport and refine typography.
- [x] Implement a **separately source-validated, bounded public repository year-scale collector**. The public Events API's 30-day/300-event bound does not supply full-year contribution coverage, and current PushEvent payloads do not provide complete commit counts.
- [x] Add user-selectable featured repositories and local self-service static profile exports.
- [ ] Add richer linked milestones and read-only hosted browser preview.
- [ ] Owner sign-off before an installation on a live GitHub profile or release.


## Year-scale and profile export follow-ups

- [ ] Verify live public history for a chosen GitHub account, keeping the data and token out of committed assets.
- [ ] Document per-endpoint coverage on a real test profile and add rate-limit cache/conditional requests for larger public histories.
- [ ] Evaluate authenticated GraphQL or additional author-search endpoints for a verified, wider GitHub contribution history.
- [ ] Improve self-service UI, choose featured projects interactively and allow a configurable layout without hand-editing flags.
- [ ] Add a manual opt-in Action for profile-asset export, without default write privileges to user profile repositories.


- [x] Add manual opt-in GitHub Action for self-service public profile export and 7-day downloadable artifacts, with no live profile writes.
- [ ] Run a manual GitHub Action against a real public account after merge to validate API delivery, rate-limit behaviour, coverage manifests and actual visuals.


## Real-data display corrections

- [x] Remove the arbitrary 240-event clipping and day-boundary deletion from annual and portrait maps.
- [x] Include activity from unfeatured repositories in calendar intensity while showing only five readable project routes.
- [x] Display actual date span and observed-week count; hide zero-observation project routes.
- [x] Choose a more time-diverse public repository sample by default, rather than only the five most recently pushed projects.
- [ ] Add an optional focused 12-week horizontal banner for accounts with sparse annual public history, without mislabelling it as a complete year.
- [ ] Add broader public authorship discovery across external repositories; the independent GraphQL profile calendar is implemented.


- [x] Verify GitHub profile-visible annual contribution data independently with authenticated read-only GraphQL (1,883 / 99 active-day snapshot on 18 Nov 2026).
- [x] Add separate `_calendar` source for official account-visible day totals, keeping partial public project routes independent.
- [ ] Improve repository-level event coverage for older third-party PRs/organisations without overstating what those routes explain.
- [ ] Compare rendered official daily counts against the GitHub user's visible profile calendar at source timestamps, including boundary days and profile privacy.

## Remaining release work

Controlled manual workflow validation, visual/keyboard acceptance, full browser security review, broader endpoint coverage and conditional caching remain open. No release or profile installation is authorised by passing offline CI.

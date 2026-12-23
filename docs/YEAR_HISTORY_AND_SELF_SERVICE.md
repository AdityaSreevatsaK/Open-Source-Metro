# Public history and self-service profiles

Two independent sources: the public REST ledger determines project routes; GitHub GraphQL contributes profile-visible daily counts. See [data contract](DATA_CONTRACT.md). Neither reveals a complete private contribution history.

## CLI

```sh
python -m pip install -e .
python -m open_source_metro.profile_cli --username YOUR_USERNAME --design network --balanced-history --layout both --output output/profile
python -m open_source_metro.profile_cli --input output/profile/source-snapshot.json --design network --theme paper --output output/paper
```

Set a read-only `GITHUB_TOKEN` in the local environment to retrieve the GraphQL calendar (never commit token values). No token: live local CLI uses incomplete REST-only observations. `--require-calendar` requires live username and token; the manual workflow always sets it. Offline input makes no requests. For GIF install `.[animation]`, add `--animate` with `--design network`. Use `py -3` instead of `python` if needed on Windows.

| Flag | Behaviour |
|---|---|
| --username / --input | Exactly one: live public collection or local v1 JSON |
| --output | Default output/profile |
| --repos | Comma-separated explicit public owner/repo collection scope, live only |
| --featured | 1–5 unique already collected repos, filters source ledger not GraphQL; not discovery |
| --days | REST lookback 30–370, default 365 |
| --max-repos | 1–20, default 10 |
| --pages | 1–5 per endpoint, default 2; 100 rows/page |
| --include-forks | Live only, include owned forks in discovery; explicit repos separately verified public |
| --balanced-history | Live only, four equal commit time slices, each gets page cap; other endpoint limits unchanged |
| --layout | both (default), compact or mobile |
| --theme | midnight (default) or paper |
| --design | classic (default) or network |
| --animate | Animated desktop SVG and integrated network GIFs; the GIFs need optional dependencies |

Output: selected `profile-compact.svg` and/or `profile-mobile.svg`, optional `profile-compact-animated.svg` and matching GIFs, allowlisted `source-snapshot.json`, `README_SNIPPET.md`. Static SVGs remain present with animation. Export locally or download the artefact; manual embed only. `year_history` module also exports source JSON with equivalent live scope flags. `public_events` is a separate recent sampler.

## REST endpoints and limits

Fixed host `api.github.com`, API version defined in public_events.py (2026-03-10 at review). Default discovery uses owned public repos sorted by pushed_at, balances newest and older entries; excludes forks unless opted in. Explicit repo metadata must confirm public visibility and exact identity. No private repository collection.

| Endpoint | Mapping and exclusions |
|---|---|
| /users/{username}/repos | Discovery only, not evidence of events |
| /repos/{owner}/{repo}/commits | author, since/until filter; current default branch only; SHA+repo identity; author date UTC |
| /repos/{owner}/{repo}/pulls | Authored PR opened and merged records, created-desc order may miss older PRs merged recently |
| /repos/{owner}/{repo}/issues | Creator filter, exclude PR objects; issues opened only |
| /repos/{owner}/{repo}/releases | Releases authored by username, published date |

External/org repositories require explicit scope today. No reviews, discussions, comments, deleted repos or all-branch histories. Deduplicate event IDs, normalise timestamps and validate URLs. Four commit slices prevent a busy newest page from consuming the entire allowance; overlap is deduplicated. A full last page is possible truncation, not certainty.

12-second per-request timeout, 3 MB response bound, 600-second collection budget; at most one retry when 403/429 provides a positive integer Retry-After <=5 seconds and time remains. Access/rate failures are errors, not zero activity. Default transports reject redirects. Worst-case event-list requests: repos × pages × 4 normally, ×7 in balanced mode, plus discovery/explicit metadata and possible bounded retries. At 20×2 balanced: up to 280 event-list requests. Inspect `_coverage`: actual requests/retries, discovery cap/exclusions, per-repo fetched/pages/skipped/date bounds, slice windows and possible truncation. Do not treat time limits as a guarantee of full coverage.

## GraphQL calendar

Fixed POST `https://api.github.com/graphql`, read-only token in header, 20-second timeout, 1.5 MB response bound; query username and 365-day interval ending at generation timestamp (independent of REST days). Only login, aggregate and daily dates/counts queried. Some profile-visible counts may be anonymous restricted contributions, not private repository data. Validate identity, unique canonical dates, integer counts, bounds and query errors. One identical retry for aggregate mismatch, then preserve both values and status; no artificial reconciliation. SVG totals use the returned days in each displayed window, not necessarily full aggregate. Missing dates outlined, reported zeros filled blank.

## Manual GitHub Actions

[Run workflow](https://github.com/AdityaSreevatsaK/Open-Source-Metro/actions/workflows/generate-public-profile.yml): select branch, username, optional repos/featured, layout/theme/days/max_repos/pages, balanced_history and design (classic, network, network-replay). The last option installs optional dependencies and passes CLI animation flag. Workflow always requires calendar, has contents read, no push and seven-day artefact retention. Public artefacts can be visible to others; review scope before running. No schedule. If dispatch is unavailable, an owner-approved narrow push-triggered validation branch can exercise equivalent logic, then retire its temporary file; do not claim manual UI dispatch was tested by that run.

Historical validation and lessons are in [status](STATUS.md) and [history](PROJECT_HISTORY.md). Actual coverage remains partial. Future cache/search/discovery proposals belong in [roadmap](ROADMAP.md).

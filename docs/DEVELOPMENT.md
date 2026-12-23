# Development and operations

Python 3.11+; Windows PowerShell first, Linux CI also tested. macOS is expected to work with Python but is not in the CI matrix. Use the standard library for baseline work. No WSL, Node, Docker or token needed offline.

## Setup

```powershell
git clone https://github.com/AdityaSreevatsaK/Open-Source-Metro.git
cd Open-Source-Metro
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e .
python -m unittest discover -s tests -v
```

On Unix: `python3 -m venv .venv`, `. .venv/bin/activate`. If activation is blocked, use the venv interpreter directly. In PyCharm select the venv and install editable package.

## Run locally (synthetic fixtures)

```sh
python -m open_source_metro --input examples/demo-activity.json --output output/atlas
python -m open_source_metro.living_network --input examples/demo-activity.json --output output/living --showcase
python -m open_source_metro.profile_cli --input examples/demo-activity.json --design network --layout both --theme midnight --output output/profile
python -m pip install -e ".[animation]"
python -m open_source_metro.profile_cli --input examples/demo-activity.json --design network --animate --output output/replay
```

Use `--theme paper` on profile/HTML commands for the light theme. Open generated HTML locally, not via GitHub README. The Atlas generate command includes demo expansion; use `renderer.render(raw, theme)` or the profile CLI for real input. Never call synthetic expansion on GitHub data. See [collection guide](YEAR_HISTORY_AND_SELF_SERVICE.md) for live flags.

## CI/CD

| Workflow | Trigger and permissions | Checks / output |
|---|---|---|
| [ci.yml](../.github/workflows/ci.yml) | master push, PR, manual; contents read | Ubuntu/Windows × Python 3.11/3.12; full unittest; byte comparisons of Atlas (3), Living Network (5 SVG/HTML), classic compact (3), mobile (3); classic GIF header/dimensions/size; offline profile provenance |
| [network-replay-ci.yml](../.github/workflows/network-replay-ci.yml) | PR / master push matching source/test/example/package/workflow paths, manual; contents read | Ubuntu Python 3.11, animation extra, actual synthetic desktop/mobile GIF checks (<3 MB, width 850/460, frame count, loop and 2.2s final hold); no routine upload; optional manual synthetic preview, 1-day retention |
| [generate-public-profile.yml](../.github/workflows/generate-public-profile.yml) | manual only, contents read; ephemeral github.token for live APIs | bounded public collection, GraphQL required, chosen SVG/GIF layouts, coverage JSON and embed instructions, 7-day artefact; 12-minute job timeout |

Actions pinned by commit. CI is synthetic/mock-only (dependency installation may use network). There is no deployment pipeline, scheduler, profile write or automated release. Owner preview publication was a reviewed one-off copy; see [history](PROJECT_HISTORY.md). No assumption that a workflow is currently enabled or that the current SHA passed.

## Testing and review

- Full unit suite is authoritative; inspect exact comparison commands in CI, regenerate only affected reviewed synthetic assets from identical inputs and review differences. Do not refresh owner images; after an approved renderer change, rebuild them with `python tools/build_owner_previews.py` (`--check` reports drift). Tests should cover malformed input, escaping, UTC boundaries, duplicate records, unknown dates, discrepancy metadata, pagination and deterministic output.
- Run integrated GIF smoke when animation, layout or dependency behaviour changes. Pixel bytes can differ across environments; check structure, dimensions, size, frame/hold and source-backed chronology.
- For visual changes compare actual dark/light images, sparse/dense inputs and mobile widths. For browser replay open local HTML and check play/pause, speed, restart, week scrubber, repository filter, ledger, keyboard, focus and reduced motion. Verify GitHub image embedding separately.
- Use focused branches/PRs and exact SHA validation per [AGENTS](../AGENTS.md). No release on green tests alone.

## Troubleshooting

| Symptom | Inspect / action |
|---|---|
| Module not found | Active interpreter, editable install |
| CairoSVG import/native Cairo problem | Install animation extra and OS Cairo if needed; static SVG requires neither |
| Almost empty year or short routes | Timestamp, repo discovery, source date ranges, cap/truncation and max-five route selection; do not invent activity |
| GraphQL missing token/rejected | Read-only token, fixed endpoint, identity, provider errors. Local CLI without token is REST-only; manual requires calendar |
| Aggregate differs from daily sum | Check reconciliation metadata and warning; retry once already implemented. Never force equality |
| REST rate limit/time budget | Coverage/request limits, Retry-After, smaller scope; no uncontrolled retries |
| CI drift | Check failing step and exact head; regenerate intended synthetic assets, not a blanket update |
| GIF too large | Use smaller frame count through render_gif, preserve final hold and static fallback |
| Expired artefact | Seven-day retention; rerun only with approved scope or use reviewed committed images |

For run failures, retrieve job/step logs and preserve the first actionable error, redact credentials. [History](PROJECT_HISTORY.md) records prior lessons; [status](STATUS.md) records dated evidence.

See [Actions housekeeping](ACTIONS_HOUSEKEEPING.md) for retention, concurrency, cache and safe deletion policy. Manual profile generation retains its seven-day downloadable deliverable; ordinary CI uploads nothing.

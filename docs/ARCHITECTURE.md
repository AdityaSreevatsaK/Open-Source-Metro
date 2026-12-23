# Architecture

Open Source Metro is a standalone Python 3.11+ src-layout package (`0.1.0.dev0` at review). Standard-library core, setuptools >=68, MIT. Optional `animation` extra: Pillow >=10,<14 and CairoSVG >=2.7,<3; native Cairo may be needed locally. No mandatory Node, database, external font, frontend framework, hosted backend or paid service.

## Data flow

```text
Local v1 JSON OR public REST adapters
                     |
              validate + normalise
                     |
            independent event ledger
                     |
    optional GraphQL calendar (separate)
                     |
     snapshot -> selection -> layout plan
                     |
          SVG / local HTML / optional GIF
                     |
       local output or downloadable CI artefact
```

GraphQL belongs to the profile CLI, not the renderer. It uses the same generation timestamp as REST; no private repository attribution. Static SVGs require no network or script. HTML replay uses embedded local JS. Live profile workflow uses a read-only ephemeral Actions token; it does not publish to profile or owner assets.

## Modules

All package modules under `src/open_source_metro/`.

| Module | Entry points / responsibility |
|---|---|
| validation.py | normalise, utc_timestamp, safe_label, safe_url; strict v1, stable ordering, identity and URL hygiene |
| renderer.py / __main__.py | render, generate, expand_showcase; original Atlas 1440×602, five event-type lanes, selected five repos. Module/console CLI generates demo assets; use render directly for real Atlas |
| living_network.py | build_plan, render_svg, browser_html, demo_story; full-year repo journeys, same-week markers, source ledger and controls |
| compact_profile.py | compact_plan, render_compact; classic 1360×462 53-week card, optional independent GraphQL |
| mobile_profile.py | mobile_plan, render_mobile; classic 460×808 16-week portrait, ranks by in-window activity |
| network_profile.py | render_network; integrated common-axis cards with adaptive height, reuses compact/mobile plans, themes and source stations |
| network_replay.py | frame_svg, render_gif; chronological reveal and observed-stop train, optional rasterisation |
| network_motion.py | correct_shades, enlarge_text, animate; script-free animated desktop SVG derived from a rendered SVG |
| public_events.py | fetch_public_events, convert_events; recent token-free public REST sampler |
| year_history.py | PublicGitHub, collect_year; bounded history, repo selection, dedup, coverage, optional commit slices |
| contribution_calendar.py | fetch_contribution_calendar, parse_calendar, normalise_calendar_for_snapshot, contribution_intensity; fixed GraphQL endpoint, discrepancy reporting |
| http_safety.py | RejectRedirect, no_redirect_open; shared fixed-host transport |
| profile_cli.py | select_repositories, exportable_snapshot, export_profile, main; live or offline export orchestration and provenance |

`tools/render_compact_gif.py` and `tools/render_replay_gif.py` remain optional classic GIF exporters. `tools/build_owner_previews.py` rebuilds the owner SVGs offline from the committed copies. `examples/demo-activity.json` is the ten-event fictional fixture. `assets/` contains reproducible synthetic SVG/HTML and reviewed GIF samples; `assets/owner/` holds separately approved real rendered previews. `tests/` mirrors modules and contracts. `.github/workflows/` contains three permanent workflows; consult [Development](DEVELOPMENT.md).

## Design boundaries

- Display dates derive from the supplied snapshot timestamp, not the host clock. 53 Sunday-first weeks include the current partial week; mobile uses 16. Only in-window events up to the exact generation instant are eligible.
- Atlas uses event-type services and five repository terminals. Its selected-repository ledger differs from the repo-route family. Living Network and profile plans retain all eligible source events from the supplied snapshot, while drawing at most five active routes. Explicit CLI featured filtering changes the supplied ledger.
- Classic and integrated static profile renderers use GraphQL counts when supplied; the full Living Network/Atlas remain source-event views. Do not silently change semantics across presets.
- Integrated replay hides future cells, tracks and stations until their week; tracks reveal on arrival, trains remain at the latest observed station. Its metrics describe the full window, not elapsed frames. Shared weeks are not dependencies.
- Rendering is deterministic for a fixed input and options. Rasterisation/font differences mean GIF pixels are not required to match across OSes. Keep source collection separate from rendering and core dependency-free.
- [Data contract](DATA_CONTRACT.md) governs data; [collection guide](YEAR_HISTORY_AND_SELF_SERVICE.md) governs API/CLI; [design principles](DESIGN_PRINCIPLES.md) governs presentation. [Status](STATUS.md) holds current evidence rather than duplicating it here.

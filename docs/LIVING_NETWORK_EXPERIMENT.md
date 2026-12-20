# Living Network | Retained full-year design

Merged in PR #1 on 18 November 2026, not an open experiment branch. Replaces event-type lanes with repository journeys in this alternative; Atlas remains available. It uses the **public/source event ledger**, not the independent GraphQL calendar. See [history](PROJECT_HISTORY.md) and [architecture](ARCHITECTURE.md).

`build_plan` validates the full v1 input, uses eligible 53-week events up to snapshot cut-off, and selects up to five active projects. No arbitrary 240-event cap remains. Weekly stops derive from records; up to nine shared-week interchange bridges are schematic, not dependencies. Milestone passport is sampled for legibility. HTML provides local play/pause, restart, speed, week selection, repo filters and event ledger (32 displayed weekly records with omission notice); no external scripts or requests. Full browser accessibility acceptance is outstanding.

```sh
python -m open_source_metro.living_network --input examples/demo-activity.json --output output/living --showcase
python -m open_source_metro.living_network --input examples/demo-activity.json --output output/living-fixture
python -m pip install -e ".[animation]"
python tools/render_replay_gif.py --input examples/demo-activity.json --output output/living-replay.gif --showcase --frames 24 --width 760 --duration-ms 180
```

Showcase adds 108 fictional events to the ten-event demo; real sources cannot be expanded. Use `--theme paper` for alternate SVG/HTML. Open generated HTML locally. See [gallery](DESIGN_GALLERY.md), [compact](COMPACT_LIVING_NETWORK.md) and [mobile](MOBILE_PROFILE.md). For current integrated replay use [network](INTEGRATED_NETWORK.md).

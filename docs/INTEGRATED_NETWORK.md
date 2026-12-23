# Integrated Metro network and replay

Current README direction, not a replacement for classic presets or final release approval. Introduced in PR #6; replay and geometry refinements in #7; mismatch handling in #8. See [history](PROJECT_HISTORY.md) for rationale.

- Desktop: 53-week annual, width 1360 SVG units; mobile: 16-week, width 460; height adapts to active route count.
- Common week axis, month guides, separate legend row, wrapped names, colour-coded routes and source-backed merge/release markers. Dotted intervals denote gaps; shared-week bands and markers mean co-activity only.
- Reuses compact/mobile plans and palette, at most five active routes. Independent GraphQL day squares; preserve unknown/zero and mismatch warnings.
- `network_replay.frame_svg` reveals weeks chronologically, hides future segments and stations, and positions trains at last observed stops. `render_gif` rasterises with optional Pillow/CairoSVG, default 27 desktop / 16 mobile sampled frames, 150 ms per frame and 2.2-second final hold, loops, 850/460px width, 3 MB bound. Header metrics remain full-window totals. Static SVG remains the fallback.
- `network_motion.animate` adds a script-free CSS layer to the desktop SVG: a 16-second loop in which numbered, route-coloured trains shuttle along existing tracks and pause only at observed stations (at most eight per route), plus a calendar reading highlight. Movement is illustrative and does not represent activity between stations. `enlarge_text` raises small desktop text for README widths. `--animate` writes `profile-compact-animated.svg`, which needs no optional dependency, before the GIFs.

```sh
python -m pip install -e ".[animation]"
python -m open_source_metro.profile_cli --input examples/demo-activity.json --design network --animate --layout both --theme midnight --output output/network
```

Repeat with paper for light theme. For live usage and balanced-history settings see [collection guide](YEAR_HISTORY_AND_SELF_SERVICE.md). Classic is still the default. Actual reviewed owner preview: [README](../README.md), [provenance](../assets/owner/README.md). Current evidence and outstanding visual checks: [status](STATUS.md).

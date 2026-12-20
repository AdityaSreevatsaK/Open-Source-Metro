# Integrated Metro Network | design candidate

The first owner-authorised live validation on 9 December 2026 succeeded for one public repository. Its screenshot exposed excessive empty route space, a clipped repository label and a calendar legend crossing the final day row.

This additive static profile design shares the same week axis across calendar and project routes. The calendar has a dedicated legend row; the card height follows the actual number of routes. Long names wrap to two lines and retain the full repository identifier in SVG titles. Coloured circles represent observed weeks, merge rings and release diamonds preserve milestone semantics, dotted rails indicate gaps, and shared-week bands/markers only indicate co-activity, never a dependency. Both themes and the 16-week mobile scope remain supported.

The existing classic layout, reviewed synthetic SVGs and GIF exporter are unchanged. Opt in locally:

```sh
python -m open_source_metro.profile_cli --input snapshot.json --design network --layout both --theme midnight --output output/network
```

For a bounded public comparison, use the owner's public username with no explicit repo filter, up to 12 repositories and two pages per endpoint; collect once, render both designs and themes from the exact same source snapshot. No profile installation, release or real-account files committed. Compare rendered files at desktop and mobile sizes before promoting this candidate. Unit tests verify provenance, geometry, escaping and deterministic generation; they do not replace visual acceptance.

## Integrated replay and broader history

The network card now uses separate mobile metric rows and tighter desktop route spacing, while keeping the calendar/route week alignment. Add `--animate` to the network design CLI (install the existing optional `.[animation]` extra first). Both static SVGs remain available; GIFs reveal chronological source-backed stops and keep each train at the latest observed stop. Header totals always refer to the full snapshot. The manual workflow exposes classic, network and network-replay choices; classic remains the default.

For live collection, opt in to `--balanced-history`. Four equal commit time slices each get the requested page allowance; PRs, issues and releases keep their original caps. Shared boundary events are deduplicated. At 20 repositories and two pages, the theoretical cap is 280 event-list requests plus discovery (before any bounded retries); the existing 600-second REST budget remains. The per-slice manifest records pages, rows, time bounds and possible truncation. This improves the chance of finding older public commits, but cannot recover private activity, deleted repositories or uncollected branches. No real records are added from calendar totals.

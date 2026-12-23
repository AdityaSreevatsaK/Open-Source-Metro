# Owner preview provenance

The owner authorised publishing generated images on 20 December 2026. Only the reviewed rendered assets are published here, not the original event snapshot, raw coverage manifest, tokens or private records.

Source: [successful live validation run 50601266927](https://github.com/AdityaSreevatsaK/Open-Source-Metro/actions/runs/50601266927), artefact 17355567548, corrected calendar reconciliation implementation subsequently merged in PR #8.

- Account: AdityaSreevatsaK; snapshot date: 20 December 2026.
- Public sample: 20 repositories, 1,604 events, 146 REST requests; history may be truncated.
- GitHub provider aggregate: 7,985. Returned daily sum: 7,983. Discrepancy disclosed; no counts changed.
- Calendar includes profile-visible counts, potentially anonymous restricted contributions. Routes represent independently observed public repository history.
- These images are a dated snapshot, not a live updating feed. No profile repository or account settings are changed.

## Changes since the validation artefact

The SVGs were first copied byte-for-byte from that artefact. On 23 December 2026 they were rebuilt from those copies by `python tools/build_owner_previews.py`, with owner approval:

- `metro-midnight.svg`, `metro-paper.svg`: 48 of 121 active days recoloured, because the renderer had ranked unsorted counts; small text enlarged; labels and legend moved to fit. These are the reduced-motion stills.
- `metro-mobile.svg`: 19 of 55 active days recoloured for the same reason.
- `metro-midnight-animated.svg`, `metro-paper-animated.svg`: new, derived from the stills. Trains and the calendar highlight are illustrative and represent no activity between stations.
- `metro-replay.gif`: still the original artefact file. Its day shades predate the correction, so the README no longer links to it.

No count, date, station or route changed. `python tools/build_owner_previews.py --check` confirms that the files match the code. The originals remain in Git history at `fb83e0e`.

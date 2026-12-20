# Open Source Metro

Turn GitHub activity into a contribution calendar and animated, source-backed metro network.

## My GitHub activity

<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/owner/metro-paper.svg">
  <img alt="Aditya Sreevatsa K's actual GitHub contribution calendar and public project routes" src="assets/owner/metro-midnight.svg" width="100%">
</picture>

[Animated replay](assets/owner/metro-replay.gif) · [Mobile portrait](assets/owner/metro-mobile.svg)

*Actual account snapshot, 20 December 2026.* Day squares use GitHub's profile-visible daily counts. Coloured routes show independently observed public repository activity; they are not a complete breakdown of those counts. GitHub reported 7,985 contributions, while its daily counts sum to 7,983. The preview preserves the returned daily counts.

## Generate your own

**No installation:** Open [Generate public Metro profile](https://github.com/AdityaSreevatsaK/Open-Source-Metro/actions/workflows/generate-public-profile.yml), select **Run workflow**, enter your username and choose `network-replay` for SVGs and GIFs. Download the generated artefact. Nothing is written to your profile automatically.

**Local:** Python 3.11+.

```sh
python -m pip install -e ".[animation]"
python -m open_source_metro.profile_cli --username YOUR_USERNAME --design network --animate --balanced-history --layout both --output output/profile
```

Set a read-only `GITHUB_TOKEN` in your environment for GitHub's contribution calendar. Without it, the local generator uses bounded public events only. For an offline demonstration, replace `--username YOUR_USERNAME` with `--input examples/demo-activity.json` and omit `--balanced-history`.

## Reading the map

- Calendar squares: reported daily activity; outlined dates are unknown.
- Coloured lines: public projects; circles mark observed weeks, rings indicate merges and diamonds indicate releases.
- Dotted rail: gaps without observed events. Shared-week markers indicate co-activity, not dependencies.

## Documentation

[Design gallery](docs/DESIGN_GALLERY.md) · [Usage and coverage](docs/YEAR_HISTORY_AND_SELF_SERVICE.md) · [Architecture](docs/ARCHITECTURE.md) · [Data contract](docs/DATA_CONTRACT.md) · [Development](docs/DEVELOPMENT.md) · [Status and roadmap](docs/STATUS.md) · [Security](SECURITY.md) · [Agent guide](AGENTS.md)

Python standard-library renderer; optional Pillow/CairoSVG for animation. MIT licence. Pre-alpha; public history is bounded and incomplete.

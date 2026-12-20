# Classic compact profile

Merged in PR #1; retained 1360×462 annual banner with 53 Sunday-first weeks and up to five repository routes. Source events determine stations; profile-visible GraphQL counts replace only day squares when supplied, with unknown/zero and discrepancy labels. Without GraphQL, blanks are unobserved. See [data contract](DATA_CONTRACT.md).

```sh
python -m open_source_metro.compact_profile --input examples/demo-activity.json --output output/compact.svg --showcase
python -m pip install -e ".[animation]"
python tools/render_compact_gif.py --input examples/demo-activity.json --output output/compact.gif --showcase --frames 26 --width 850
```

Omit showcase for fixture fidelity; use paper for light theme. Optional GIF reveals observed stops, train at latest observed week and 2.2s final hold. CI checks reviewed synthetic SVG bytes and committed GIF header, size and dimensions. Raster pixels may vary across environments. [Gallery](DESIGN_GALLERY.md). New integrated adaptive layout and both-layout native replay: [network](INTEGRATED_NETWORK.md).

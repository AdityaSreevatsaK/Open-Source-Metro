# Classic mobile portrait

Merged in PR #2; 460×808 SVG with **16 Sunday-first weeks**, rather than shrinking the annual chart. Up to five active routes ranked by activity within the recent window. Station semantics are identical to classic compact; independently sourced GraphQL day squares when present, otherwise incomplete public observations. Unknown dates differ from returned zeros. Disclose omitted repos/events and window.

```sh
python -m open_source_metro.mobile_profile --input examples/demo-activity.json --output output/mobile.svg --showcase
```

Omit showcase for exact fixture; use paper for light theme. The optional showcase is synthetic only. CI compares all three committed classic mobile SVGs byte-for-byte. The [integrated network](INTEGRATED_NETWORK.md) also provides adaptive portrait and native mobile GIF; use profile CLI to generate either. Final visual verification at 320–420px remains a release gate. [Gallery](DESIGN_GALLERY.md).

# Design principles | Calendar × Metro

## Product intent

A visitor should recognise the contribution calendar and understand the metro metaphor immediately. Build an elegant product, not a generic heatmap with unrelated lines. The owner rejected wandering/squiggly routes and arbitrary crossings. The calendar is the primary coordinate system; align routes to real observed weeks.

## Layout families

- **Atlas (retained):** five straight event-type services, numbered repo terminals, original midnight/parchment samples.
- **Living Network / classic:** separate coloured repository journeys; full-year story and local HTML replay, 53-week compact and 16-week portrait.
- **Integrated:** preferred README showcase, opt-in CLI. Shared week axis and guides, adaptive height, wrapped names, distinct merge/release milestones and same-week co-activity markers. Midnight/paper. See [implementation](INTEGRATED_NETWORK.md).

Avoid unnecessary duplication of headers, wasted space, crowded stations and truncated names where wrapping works. Legends must never overlap calendar cells. Use meaningful typographic hierarchy and a limited route palette; retain labels and shapes as non-colour cues.

## Semantic rules

- REST-only: blank is unobserved; GraphQL: returned zero is a filled blank, missing date is outlined. Disclose mismatch and count source. Never sum REST into GraphQL.
- Station = observed week, ring = recorded merge, diamond = recorded release in repository designs. A dotted gap is unobserved, not fabricated activity. Shared week is co-activity, not dependency.
- Every synthetic showcase is prominently labelled. No adding synthetic events to a real source.
- Trains may rest at the latest observed stop; do not interpolate activity. In the animated SVG, trains may move along an existing track but pause only at observed stations; the image must state that movement is illustrative. Static image must remain sufficient to read the data.

## Acceptance

Inspect actual rendered output at desktop README width and 320–420px mobile width, both themes, sparse and dense real-shaped data. Check readability, bounds, calendar labels, contrast, accessible SVG title/desc and alt text. For full HTML replay verify keyboard controls, focus, filters, reduced motion and absence of remote requests. GitHub README is an image surface, not an executable app. It may use script-free SVG animation (CSS/SMIL) inside an image, provided that the first frame shows the complete map, nothing flashes more than three times a second, and a static SVG is served for reduced motion. Animation is never the only representation; native GIF is optional. Final owner sign-off is separate from passing CI. See [gallery](DESIGN_GALLERY.md) and [release gates](RELEASE_CHECKLIST.md).

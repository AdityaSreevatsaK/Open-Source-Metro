# Roadmap

Priorities are ordered by product value, not historical conversation order. Check [STATUS](STATUS.md) and live repository state before taking an item. Completed capabilities are recorded there rather than maintained in a duplicate checklist.

## P0 | Finish the real preview experience

- Fix/verify integrated heatmap percentile input sorting; compare exact source counts and expected colour ranks.
- Review actual desktop/mobile SVGs and GIFs, especially animation-header spacing, sparse routes, long names, contrast, accessibility and narrow GitHub widths. Retain static fallback.
- Improve time-diverse **route selection** based on observed weeks, not merely recent volume; compare coverage on the same public ledger. Retain truthful max-five route scope and report omissions.
- Improve public historical discovery where demonstrably useful: older public repos, explicitly selected third-party repos, bounded pagination and conditional caching. Do not try to recover private events. Measure latency and actual observed coverage before expanding API work.

## P1 | Make the product easy to adopt

- Owner-approved automated preview refresh design: bounded public scope, minimal permissions, no raw snapshot commits, atomic reviewed image updates, failure-safe last-known-good output, no profile writes; not currently implemented or authorised. Decide cadence, branch policy and whether to update provenance automatically before enabling.
- Verify manual workflow UI path (as distinct from push-triggered equivalent), source/artefact privacy, GitHub image proxy, Windows optional GIF dependencies and full local browser keyboard/reduced-motion behaviour.
- Review performance, file sizes and dependency bounds on realistic dense and sparse inputs. Improve CLI/README if necessary without changing defaults silently.
- Evaluate additional focused layout (e.g. 12-week horizontal) or interactive repository selection only if evidence shows need.

## P2 | Release

- Complete [release checklist](RELEASE_CHECKLIST.md), agree supported design/defaults and version (possible first alpha), packaging and owner approval.
- Release notes should explain partial public history and calendar discrepancy handling. No tag, PyPI publication, hosted service or profile installation unless separately authorised.

## Non-goals

Private event reconstruction, inflated achievements, unverified repository relationships, hosted multi-user platform, paid dependency, changing other visualisation repos, or resurrecting squiggly paths. Do not mistake historical experiments for commitments.

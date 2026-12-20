# Recent public Events API adapter

Retained limited, token-free sampler in public_events.py (PR #2). Fixed GET /users/{username}/events/public, 1–3 pages, 100 rows/page, at most 300 records, 30-day lookback, 12-second timeout, 3 MB response bound, no redirects. Validate username, actor and repo identifiers; convert supported source event kinds with stable IDs, safe URLs, UTC dates and explicit skipped/coverage counts.

PushEvent without explicit commit list is skipped, not assigned invented counts. Older/test payloads with explicit commit SHA lists may produce deduplicated source units. Public events are not a complete contribution history. No private endpoints or token required.

```sh
python -m open_source_metro.public_events YOUR_USERNAME --output output/recent.json --compact-svg output/recent-compact.svg --mobile-svg output/recent-mobile.svg
```

Keep real JSON untracked. Mock transport in normal tests. The preferred year-scale profile CLI uses a separate [repository collector and GraphQL calendar](YEAR_HISTORY_AND_SELF_SERVICE.md); do not conflate these sources or merge them without a deduplication contract.

# Security policy

Experimental pre-alpha software; no stable-version support or response SLA. Report vulnerabilities privately using GitHub private advisory reporting if enabled, or contact the maintainer through a trusted channel. Do not post exploit payloads, secrets or private repository URLs in public issues.

## Trust boundaries

- Local JSON and API responses are untrusted. Validate v1, timestamp, identifiers, counts and duplicates; reject invalid XML/Unicode/bidi controls, validate URLs and escape SVG/HTML. Inline replay JSON uses script-safe escaping for events and routes.
- REST/GraphQL fixed host, redirect rejection, response bounds, page/time limits and bounded retries. Token only in Authorization header, never examples, logs, output or commits. Public repository identity/visibility checked; do not infer restricted/private project information from GraphQL aggregates.
- Profile export allowlists documented fields and sanitises URLs, but it is not a general secret scanner. User-provided values and metadata can still contain sensitive text; inspect any proposed public artefact. No arbitrary external resource loads in static output.
- Ordinary CI uses synthetic/mock inputs and contents read; manual profile collection uses ephemeral read-only GitHub token. Public Actions artefacts can be visible and expire after seven days. Do not expose elevated secrets to PR jobs. No hosted backend or automatic profile writes.
- Only explicitly approved dated rendered owner images in assets/owner are an exception to synthetic-only preview commits. No underlying account JSON, private metadata or credentials. Future publication/refresh must be separately authorised, scoped to image paths and fail safe; prefer no persistent write permissions.
- Keep optional dependencies bounded and review changes. Full browser security/accessibility acceptance is still a release gate.

If a vulnerability is found, stop affected publication, identify versions/artefacts and fix with regression evidence. See [data contract](docs/DATA_CONTRACT.md), [release gates](docs/RELEASE_CHECKLIST.md) and [agent instructions](AGENTS.md).

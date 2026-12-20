# GitHub Actions housekeeping

## Standing policy

Use only standard GitHub-hosted runners and free services; never enable paid compute, storage or larger runners. Inspect billing/quotas using authorised owner controls if available; repository inventory alone does not establish account billing. Do not add a scheduled cleanup workflow merely to keep the inventory tidy.

| Workflow | Output / retention | Trigger and concurrency |
|---|---|---|
| Tests and preview reproducibility | Logs only; no artefacts or persistent caches | PR, master push, manual; cancel superseded PR checks; 15-minute job limit |
| Integrated network GIF smoke | Actual GIF validation always runs when triggered; no routine uploads; optional manual synthetic preview, 1 day | PR/master matching source, tests, example, package or workflow changes; manual; cancel superseded PR checks only |
| Generate public Metro profile | Requested SVG/GIF, source snapshot and instructions, 7 days | Manual; one dependency installation for selected design, no persistent cache; each request independent |

Preserve all matrix jobs, fixture comparisons and animation assertions. Keep check names and permissions; do not skip required tests because of storage failure. Routine checks need logs, not an archive. Necessary diagnostics/recovery/deliverables generally need 7 days; use longer retention only with a documented need and approval. The manual public generator's download is its product, not disposable CI output. Its upload remains mandatory. No production deployment or rollback artefacts currently exist.

## Safe maintenance procedure

1. Confirm current repo, refs, open PRs, protection/rules, workflow files, triggers, exact run IDs and full paginated artefact/cache inventory. Inspect run status, size, expiry, dependencies and references in docs/PRs/coordination evidence. If an API is unavailable, report unknown; do not infer zero.
2. Remove only confirmed redundant or expired artefacts and unused caches; preserve current/latest usable evidence, approved live provenance, security/incident history and recovery materials. Remove old run records only when clearly superseded, not linked as evidence and not needed for current checks. Never delete protected evidence for cosmetic sidebar cleanup.
3. Retire obsolete workflow files where they exist. Historical entries can remain visible even after files are removed; a sidebar entry alone is not active automation. Use exact scoped IDs, verify before and after, do not rewrite history or alter branch protection. If the connector lacks deletion operations, use only an authorised, reviewed one-time repository-local operation with minimal Actions permissions; remove temporary files, no permanent write-enabled cleanup job or extra secrets.
4. Avoid persistent dependency caches for this small package unless a measured benefit justifies storage. Cancel obsolete PR executions without cancelling independent manual requests or master evidence. Use the workflow logs for normal diagnostics; do not repeatedly run jobs merely to poll state.
5. Record confirmed bytes reclaimed separately for artefacts/caches, run counts, retention and blockers. Actual billing recalculation is provider-controlled. Synchronise material changes with the private coordination record; never publish private coordination details.

## Inventory baseline (20 December 2026)

At source master `b36c124`: 85 workflow runs, five non-expired artefacts totalling 6,197,036 bytes (four reproducible synthetic preview archives, 935,181 bytes each; one validated live replay archive, 2,456,312 bytes). The original live archive is referenced in owner-preview provenance and must remain available until its existing expiry. Keep the latest successful synthetic master preview until expiry; earlier routine previews are redundant, even though their ZIP digests differ. All three permanent workflow files are retained. One-off workflow files from earlier validation branches were already retired; preserve their referenced run evidence. Repository-level retention and cache API access were unavailable to the connector; use actual housekeeping results, not assumptions, for any deletion claim.

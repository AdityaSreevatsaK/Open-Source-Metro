# Maintainer / agent handover

No previous chat is required. Start at [AGENTS](../AGENTS.md) and execute its live-state preflight. This page is a navigation aid, not a second operating contract.

## Task routing

| Task | First implementation to inspect | Reference |
|---|---|---|
| Wrong calendar/total/unknown dates | contribution_calendar.py, validation.py, compact/mobile/network renderers | [Data contract](DATA_CONTRACT.md) |
| Missing project history | year_history.py, public_events.py, profile_cli.py, coverage manifest | [Collection guide](YEAR_HISTORY_AND_SELF_SERVICE.md) |
| Visual defect or GIF | network_profile.py, network_replay.py, compact/mobile plans; inspect actual image | [Design](DESIGN_PRINCIPLES.md), [integrated network](INTEGRATED_NETWORK.md) |
| Classic/static/HTML regression | renderer.py, living_network.py, tools/, fixture comparisons | [Architecture](ARCHITECTURE.md), [development](DEVELOPMENT.md) |
| Failed workflow | exact run/job/step logs, current YAML, SHA and artefacts | [Development](DEVELOPMENT.md) |
| README publication / release | assets/owner provenance, approval, current permissions | [Security](../SECURITY.md), [release checklist](RELEASE_CHECKLIST.md) |

## Working method

1. Reconcile [STATUS](STATUS.md) with actual refs, code and recent runs. Read [PROJECT_HISTORY](PROJECT_HISTORY.md) for prior decisions/failures and [ROADMAP](ROADMAP.md) for next priorities.
2. Implement the authorised task on a focused branch, including tests and relevant docs. Verify source semantics separately from visual quality.
3. For live validation, obtain approved account scope, use a bounded read-only workflow and preserve exact artefacts. Do not republish raw snapshots. For CI failures, inspect logs and fix the cause; distinguish transient provider failure from a code defect.
4. Confirm exact-head checks and eligible merges, then record changes, evidence and gaps in the correct documentation. If a check cannot be performed, say so.

Avoid obsolete draft branches, old 240-event clipping, duplicate collectors, fabricated activity, unnecessary additional assessments, or changes to neighbouring concepts. Do not assume a release or scheduled refresh exists.

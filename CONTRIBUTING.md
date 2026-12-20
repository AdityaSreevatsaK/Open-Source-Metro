# Contributing

Open Source Metro is an independent pre-alpha project. Read [AGENTS.md](AGENTS.md) before substantial work, verify the current repository state, then consult [architecture](docs/ARCHITECTURE.md), [data contract](docs/DATA_CONTRACT.md), [design](docs/DESIGN_PRINCIPLES.md) and [development](docs/DEVELOPMENT.md).

Create a focused branch from the verified default branch. Discuss significant design, API, dependency or contract changes before implementing them. Python 3.11+ and standard-library core. Preserve deterministic rendering and source semantics; add regression tests. If reviewed synthetic output changes, regenerate affected fixtures with the same inputs, inspect actual images and include before/after evidence. Do not modify owner previews without approval. Run the full unit suite and relevant workflow checks; report exact SHA, outcomes, limitations and any unrun tests.

Do not commit credentials, raw personal snapshots or private metadata. Use a minimal synthetic example to report defects, with platform, command, expected/actual output and safe screenshot. Follow [SECURITY](SECURITY.md) for vulnerabilities. Keep PRs scoped and documentation updated; merge within owner authorisation only. Contributions are MIT-licensed.

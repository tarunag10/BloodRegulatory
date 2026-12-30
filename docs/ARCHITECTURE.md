# Architecture

- `src/model.blood`: typed JSON input, domain records and result contract.
- `src/engine.blood`: pure deterministic domain calculations; no host services.
- `src/main.blood`: bounded file intake, parsing, CLI and serialisation.
- `src/*_tests.blood`: unit, edge-case and JSON interface tests.
- `examples/input.json`: synthetic end-to-end fixture.

Report schema version is 1. Keep stable identifiers; array order is input order and deterministic. The engine never modifies a document, contacts a remote service, makes a legal determination or executes a transaction. Findings report observable or explicitly supplied facts. Exact matches are not evidence of substantive correctness.

The initial algorithms favour simple auditable comparisons. Pairwise scans and reachability loops can cost quadratic or greater time; measure and improve against real workloads before increasing input limits. No hidden shared repository dependency. Domain adapters should be separate from the pure engine.

## Planned extensions
- Official-source ingestion and source rights
- Commencement/repeal histories and territorial scope
- Versioned regulatory applicability models
- Monitoring with reviewed source snapshots

## v0.2 API

- `advanced`: Provision/version comparisons, linked control impact, supplied effective dates, temporal and jurisdictional applicability screening with explicit unknown facts.
- `mcp`: local stdio; no network server, no tool-side file access, no credentials.
- `package.lock`: release-pinned Blood library sources.

No live source retrieval or determination of current law; users must supply reviewed snapshots, territorial applicability and commencement dates. Rules are screening only, not legal advice.

## v0.3 architecture

Native source-identity and observed-date checks plus provision impact. Opt-in `scripts/monitor.py` snapshots supported official legislation.gov.uk XML, stores exact bytes/SHA-256 and compares provisions. `scripts/poll.py` performs one poll and stores changed revisions; configure your own serialized scheduled invocation and reviewed effective date. Official format: https://www.legislation.gov.uk/developer/formats/xml . Offline fixtures are tested.

Only bounded identified P1 provisions; not full CLML, extents, amendments, commencement or repeal interpretation. Text differences are candidates. Live monitoring not enabled or verified in this environment; date of observation is not legal effective date. One process per state directory; interrupted write may require manual review.

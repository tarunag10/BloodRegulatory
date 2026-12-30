# Changelog

## 0.3.0

Native source-identity and observed-date checks plus provision impact. Opt-in `scripts/monitor.py` snapshots supported official legislation.gov.uk XML, stores exact bytes/SHA-256 and compares provisions. `scripts/poll.py` performs one poll and stores changed revisions; configure your own serialized scheduled invocation and reviewed effective date. Official format: https://www.legislation.gov.uk/developer/formats/xml . Offline fixtures are tested.

- Native and WASI pro entry; local browser interface; SDK and MCP parity.
- Synthetic workflow regression tests, explicit fail-closed bounds and comparative benchmark harness.


## 0.2.0

- Provision/version comparisons, linked control impact, supplied effective dates, temporal and jurisdictional applicability screening with explicit unknown facts.
- Added native MCP stdio, advanced JSON command, fixtures and protocol smoke tests.

## 0.1.0 - initial preview

- Provision graph from explicit references
- Added, removed and modified provisions
- Transitive change impact on linked controls
- Source/revision identity and calendar-date validation
